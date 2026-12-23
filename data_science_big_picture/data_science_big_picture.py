"""
DATA SCIENCE: THE BIG PICTURE - From Raw Data to AI and LLMs
Cinematic Manim animation with synchronized Edge TTS voice-over.

Render each scene (see README / build.py):
    manim -ql data_science_big_picture.py Scene1_Intro
All scenes use VoiceoverScene + EdgeTTSService (en-US-GuyNeural). No silent fallback.

Layout rules that keep every frame clean (16:9, 14.22 x 8.0 units):
  * TITLE slot   : y = +3.35  (one title at a time, replaced, never stacked)
  * CONTENT zone : y = -2.85 .. +2.85
  * CAPTION slot : y = -3.50  (one caption at a time, replaced, never stacked)
  * Every section ends with self.wipe(): everything fades out before the next
    section starts, so text never sits on top of other text.
"""
import numpy as np
from manim import *
from manim_voiceover import VoiceoverScene

from edge_tts_service import EdgeTTSService

# ---------------------------------------------------------------- 16:9 setup
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30

# ------------------------------------------------------------------- palette
BG = "#060A18"
PANEL = "#0F172A"
CYAN = "#22D3EE"      # raw data / data flow
BLUE = "#3B82F6"      # analytics
PURPLE = "#A855F7"    # machine learning
MAGENTA = "#EC4899"   # deep learning
GOLD = "#FBBF24"      # LLMs
GREEN = "#34D399"
RED = "#F87171"
WHITE = "#F8FAFC"
GREY = "#64748B"

config.background_color = BG


# ------------------------------------------------------------------- helpers
def T(s, size=28, color=WHITE, weight=NORMAL, **kw):
    """Text with project defaults."""
    return Text(s, font_size=size, color=color, weight=weight, **kw)


def fit(m, w=12.6, h=None):
    """Scale a mobject down (never up) so it fits inside w x h."""
    if m.width > w:
        m.scale_to_fit_width(w)
    if h is not None and m.height > h:
        m.scale_to_fit_height(h)
    return m


def chip(label, color, w=2.6, h=0.9, size=20, fill=0.18, sub=None, sub_size=15):
    """Rounded label box. '\n' in label makes multiple lines."""
    box = RoundedRectangle(corner_radius=0.18, width=w, height=h,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=fill)
    lines = VGroup(*[T(l, size, WHITE, BOLD) for l in label.split("\n")])
    lines.arrange(DOWN, buff=0.06)
    if sub:
        lines.add(T(sub, sub_size, GREY))
        lines.arrange(DOWN, buff=0.08)
    if lines.width > w - 0.3:
        lines.scale_to_fit_width(w - 0.3)
    if lines.height > h - 0.15:
        lines.scale_to_fit_height(h - 0.15)
    lines.move_to(box)
    return VGroup(box, lines)


def glow(color, r=0.15):
    """A soft glowing dot."""
    return VGroup(*[
        Circle(radius=r * k, stroke_width=0, fill_color=color, fill_opacity=o)
        for k, o in [(3.2, 0.07), (2.2, 0.14), (1.4, 0.3), (0.8, 0.9)]
    ])


def flow_row(labels, colors, w=2.6, h=0.9, gap=0.55, size=18, y=0.0):
    """Row of chips joined by arrows. Returns (chips, arrows)."""
    if isinstance(colors, str):
        colors = [colors] * len(labels)
    chips = VGroup(*[chip(l, c, w, h, size) for l, c in zip(labels, colors)])
    chips.arrange(RIGHT, buff=gap)
    fit(chips, 13.0)
    chips.move_to([0, y, 0])
    arrows = VGroup(*[
        Arrow(a.get_right(), b.get_left(), buff=0.06, stroke_width=4, color=GREY,
              tip_length=0.18, max_tip_length_to_length_ratio=0.6)
        for a, b in zip(chips[:-1], chips[1:])
    ])
    return chips, arrows


def make_stream(n, colors, seed, band=(-2.6, 2.6), opacity=(0.35, 0.9)):
    """Group of drifting dots. Each dot stores .tgt (position) and .op (opacity).
    Dots start invisible at the origin; call burst_stream() to release them."""
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(n):
        d = Dot(radius=float(rng.uniform(0.025, 0.07)), color=colors[i % len(colors)])
        d.tgt = np.array([rng.uniform(-7.2, 7.2), rng.uniform(*band), 0.0])
        d.op = float(rng.uniform(*opacity))
        d.vel = float(rng.uniform(0.8, 2.4))
        d.move_to(ORIGIN)
        d.set_opacity(0)
        g.add(d)
    return g


def stream_updater(group):
    """Continuous left-to-right drift with wrap-around (cheap, no per-dot updaters)."""
    def upd(m, dt):
        for d in m:
            d.shift(RIGHT * d.vel * dt)
            if d.get_x() > 7.4:
                d.set_x(-7.4)
    group.add_updater(upd)


def person(color=CYAN, s=1.0):
    head = Circle(radius=0.17, stroke_width=0, fill_color=color, fill_opacity=1)
    body = Sector(radius=0.3, start_angle=0, angle=PI, stroke_width=0,
                  fill_color=color, fill_opacity=1)
    head.move_to(UP * 0.28)
    body.move_to(DOWN * 0.1)
    return VGroup(head, body).scale(s)


def cart(color=GOLD, s=1.0):
    basket = Polygon(LEFT * 0.4 + UP * 0.25, RIGHT * 0.4 + UP * 0.25,
                     RIGHT * 0.3 + DOWN * 0.15, LEFT * 0.3 + DOWN * 0.15,
                     stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.25)
    handle = Line(LEFT * 0.4 + UP * 0.25, LEFT * 0.55 + UP * 0.42, color=color, stroke_width=4)
    w1 = Circle(radius=0.07, color=color, fill_opacity=1).move_to(LEFT * 0.18 + DOWN * 0.28)
    w2 = Circle(radius=0.07, color=color, fill_opacity=1).move_to(RIGHT * 0.18 + DOWN * 0.28)
    return VGroup(basket, handle, w1, w2).scale(s)


def make_table(headers, rows, col_w, row_h=0.5, size=16, color=CYAN, head_fill=0.35):
    """Table built from rectangles + Text (no LaTeX). Returns VGroup(header, row1, row2...).
    Each row is a VGroup of cells (rect+text) so rows can be animated individually."""
    def make_row(vals, is_head=False):
        cells = VGroup()
        for i, v in enumerate(vals):
            r = Rectangle(width=col_w[i], height=row_h, stroke_color=color, stroke_width=1.5,
                          fill_color=color if is_head else PANEL,
                          fill_opacity=head_fill if is_head else 0.9)
            t = T(str(v), size, WHITE, BOLD if is_head else NORMAL)
            if t.width > col_w[i] - 0.12:
                t.scale_to_fit_width(col_w[i] - 0.12)
            cells.add(VGroup(r, t))
        cells.arrange(RIGHT, buff=0)
        for c in cells:
            c[1].move_to(c[0])
        return cells
    tbl = VGroup(make_row(headers, True), *[make_row(r) for r in rows])
    tbl.arrange(DOWN, buff=0)
    return tbl


def build_sets(s=1.0):
    """The conceptual set diagram (Scene 2 and Scene 7). Returns a dict of parts.
    Unscaled layout fits y in [-3.05, 2.75]; scaled by s about the origin."""
    ds = Ellipse(width=12.6, height=5.8, stroke_color=CYAN, stroke_width=4,
                 fill_color=CYAN, fill_opacity=0.05).move_to(DOWN * 0.15)
    da = Ellipse(width=4.9, height=3.0, stroke_color=BLUE, stroke_width=4,
                 fill_color=BLUE, fill_opacity=0.22).move_to([-2.9, -0.5, 0])
    ml = Ellipse(width=6.8, height=3.8, stroke_color=PURPLE, stroke_width=4,
                 fill_color=PURPLE, fill_opacity=0.18).move_to([2.6, -0.35, 0])
    dl = Ellipse(width=4.4, height=2.2, stroke_color=MAGENTA, stroke_width=4,
                 fill_color=MAGENTA, fill_opacity=0.22).move_to([2.6, -0.95, 0])
    llm = Ellipse(width=2.4, height=1.0, stroke_color=GOLD, stroke_width=4,
                  fill_color=GOLD, fill_opacity=0.3).move_to([2.6, -1.35, 0])
    l_ds = T("DATA SCIENCE", 28, CYAN, BOLD).move_to([0, 2.15, 0])
    l_da = T("DATA\nANALYTICS", 24, BLUE, BOLD, line_spacing=0.9).move_to([-3.5, -0.5, 0])
    l_ml = T("MACHINE LEARNING", 24, PURPLE, BOLD).move_to([2.6, 0.95, 0])
    l_dl = T("DEEP LEARNING", 22, MAGENTA, BOLD).move_to([2.6, -0.35, 0])
    l_llm = T("LLMs", 22, GOLD, BOLD).move_to([2.6, -1.35, 0])
    parts = dict(ds=ds, da=da, ml=ml, dl=dl, llm=llm,
                 l_ds=l_ds, l_da=l_da, l_ml=l_ml, l_dl=l_dl, l_llm=l_llm)
    if s != 1.0:
        for m in parts.values():
            m.scale(s, about_point=ORIGIN)
    return parts


# --------------------------------------------------------------- base scene
class DS(VoiceoverScene):
    """Base class: speech service, caption/title slots, step timing, clean wipes."""

    def begin(self):
        self.set_speech_service(EdgeTTSService())
        self._cap = None
        self._ttl = None

    # -- single-slot caption (replaces the previous one) --------------------
    def cap(self, s, color=WHITE, size=26):
        new = fit(T(s, size, color), 12.4)
        new.move_to(DOWN * 3.5)
        anims = []
        if self._cap is not None:
            anims.append(FadeOut(self._cap, shift=DOWN * 0.1))
        anims.append(FadeIn(new, shift=UP * 0.15))
        self._cap = new
        return AnimationGroup(*anims)

    # -- single-slot title (replaces the previous one) ----------------------
    def ttl(self, s, color=WHITE, size=36):
        new = fit(T(s, size, color, BOLD), 12.4)
        new.move_to(UP * 3.35)
        anims = []
        if self._ttl is not None:
            anims.append(FadeOut(self._ttl, shift=UP * 0.1))
        anims.append(FadeIn(new, shift=DOWN * 0.15))
        self._ttl = new
        return AnimationGroup(*anims)

    # -- spread animations over a narration segment ------------------------
    def go(self, tr, *steps, fill=0.94):
        """Play steps back-to-back across tracker.duration.
        A step is an animation, a list of animations, or (weight, step).
        Empty list = a short visual hold. Leftover time is absorbed by the
        voiceover context (it waits for the audio to finish)."""
        items = []
        for st in steps:
            w = 1.0
            if isinstance(st, tuple) and isinstance(st[0], (int, float)):
                w, st = st
            if not isinstance(st, (list, tuple)):
                st = [st]
            items.append((w, list(st)))
        total = sum(w for w, _ in items)
        for w, anims in items:
            rt = max(0.35, tr.duration * fill * w / total)
            if anims:
                self.play(*anims, run_time=rt)
            else:
                self.wait(rt)

    # -- clean transition: everything out, slots reset ---------------------
    def wipe(self, rt=0.7):
        objs = list(self.mobjects)
        if objs:
            for m in objs:
                m.clear_updaters()
            self.play(FadeOut(Group(*objs)), run_time=rt)
        self._cap = None
        self._ttl = None


# ============================================================================
# SCENE 1 - THE WORLD GENERATES DATA                           (0:00 - 0:45)
# ============================================================================
class Scene1_Intro(DS):
    def construct(self):
        self.begin()

        # --- hook: one glowing particle becomes a river of data -----------
        core = glow(CYAN)
        stream = make_stream(150, [CYAN, BLUE, WHITE, CYAN], seed=1)
        stream.set_z_index(0)
        self.add(stream)
        with self.voiceover(
            text="Every second, the world creates an enormous amount of data."
        ) as tr:
            burst = LaggedStart(
                *[d.animate.move_to(d.tgt).set_opacity(d.op) for d in stream],
                lag_ratio=0.012)
            self.go(tr,
                    (0.8, FadeIn(core, scale=0.2)),
                    (0.5, Flash(ORIGIN, color=CYAN, flash_radius=0.7, line_length=0.3)),
                    (2.2, [burst, FadeOut(core, scale=3)]))
        stream_updater(stream)

        # --- sources of data ---------------------------------------------
        names = ["Purchases", "Searches", "Social media", "Sensors",
                 "Images", "Audio", "Timestamps", "Site clicks"]
        xs = [-5.4, -1.8, 1.8, 5.4]
        chips = VGroup()
        for i, n in enumerate(names):
            c = chip(n, CYAN, w=3.0, h=0.6, size=20)
            c.move_to([xs[i % 4], 3.05 if i < 4 else -3.05, 0])
            chips.add(c)
        chips.set_z_index(3)
        with self.voiceover(
            text="Purchases, searches, social media posts, sensor readings, "
                 "images, audio, and website interactions."
        ) as tr:
            self.go(tr, LaggedStart(*[FadeIn(c, shift=DOWN * 0.3 if i < 4 else UP * 0.3)
                                      for i, c in enumerate(chips)], lag_ratio=0.25))

        # --- the four phrases dissolve into the stream -------------------
        words = ["EVERY CLICK.", "EVERY PURCHASE.", "EVERY SEARCH.", "EVERY INTERACTION."]
        with self.voiceover(
            text="Every click. Every purchase. Every search. Every interaction."
        ) as tr:
            steps = [(0.5, stream.animate.set_opacity(0.3))]
            for w in words:
                t = T(w, 64, WHITE, BOLD).set_z_index(6)
                steps.append((1.0, FadeIn(t, scale=1.2)))
                steps.append((0.7, FadeOut(t, shift=RIGHT * 3, scale=1.5)))
            self.go(tr, *steps)

        # --- raw data is not knowledge -----------------------------------
        stream.clear_updaters()
        rng = np.random.default_rng(7)
        label = T("RAW DATA  ≠  KNOWLEDGE", 40, CYAN, BOLD).move_to(DOWN * 2.4)
        with self.voiceover(
            text="But raw data alone is not knowledge. A mountain of records "
                 "does not automatically give us better decisions."
        ) as tr:
            gather = LaggedStart(*[
                d.animate.move_to([rng.normal(0, 0.8), rng.normal(0.2, 0.7), 0]).set_opacity(0.9)
                for d in stream], lag_ratio=0.01)
            self.go(tr, (1.0, [FadeOut(chips), gather]), (0.8, Write(label)))

        # --- the question -------------------------------------------------
        q = VGroup(T("How do we turn all this data", 50, WHITE, BOLD),
                   T("into something useful?", 50, GOLD, BOLD)).arrange(DOWN, buff=0.25)
        with self.voiceover(
            text="So here is the question: how do we turn all this data into something useful?"
        ) as tr:
            self.go(tr, (0.6, [FadeOut(stream), FadeOut(label)]), (1.4, Write(q)))

        # --- title ---------------------------------------------------------
        title = T("DATA SCIENCE", 90, WHITE, BOLD)
        title.set_color_by_gradient(CYAN, BLUE)
        sub = T("THE BIG PICTURE", 48, WHITE, BOLD)
        rule = Line(LEFT * 3.2, RIGHT * 3.2, color=CYAN, stroke_width=4)
        tag = T("From Raw Data to AI and LLMs", 28, GOLD)
        block = VGroup(title, sub, rule, tag).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        with self.voiceover(
            text="This is Data Science: the big picture."
        ) as tr:
            self.go(tr, (0.6, FadeOut(q)),
                    (1.0, FadeIn(title, scale=0.85)),
                    (0.6, FadeIn(sub, shift=UP * 0.2)),
                    (0.6, [Create(rule), FadeIn(tag, shift=UP * 0.2)]),
                    (0.8, []))
        self.wipe()


# ============================================================================
# SCENE 2 - THE DATA SCIENCE HIERARCHY                         (0:45 - 1:40)
# ============================================================================
class Scene2_Hierarchy(DS):
    def construct(self):
        self.begin()
        P = build_sets()

        # --- the data cloud reshapes into the outer boundary --------------
        rng = np.random.default_rng(3)
        dots = VGroup(*[Dot(radius=0.05, color=CYAN).move_to(
            [rng.uniform(-6, 6), rng.uniform(-2.5, 2.5), 0]) for _ in range(90)])
        ring_pts = [P["ds"].point_from_proportion(i / 90) for i in range(90)]
        with self.voiceover(
            text="Let's start with a map of the territory. The outer field is Data Science, "
                 "which uses a broad range of methods to extract knowledge and value from data."
        ) as tr:
            self.add(dots)
            self.go(tr,
                    (1.4, [d.animate.move_to(p) for d, p in zip(dots, ring_pts)]),
                    (1.2, [Create(P["ds"]), FadeOut(dots)]),
                    (0.8, [FadeIn(P["l_ds"], scale=1.2), self.cap(
                        "Data Science: knowledge and value from data", CYAN)]))

        with self.voiceover(
            text="Inside this landscape sits Data Analytics. Analysts investigate data "
                 "to answer questions and support decisions."
        ) as tr:
            self.go(tr, (1.5, DrawBorderThenFill(P["da"])),
                    (1.0, [FadeIn(P["l_da"], scale=1.2), self.cap(
                        "Data Analytics: answers questions, supports decisions", BLUE)]))

        with self.voiceover(
            text="Next is Machine Learning, which learns patterns from data "
                 "to make predictions or decisions."
        ) as tr:
            self.go(tr, (1.5, DrawBorderThenFill(P["ml"])),
                    (1.0, [FadeIn(P["l_ml"], scale=1.2), self.cap(
                        "Machine Learning: learns patterns to predict", PURPLE)]))

        with self.voiceover(
            text="Within machine learning is Deep Learning, which uses neural networks "
                 "with many layers."
        ) as tr:
            self.go(tr, (1.4, DrawBorderThenFill(P["dl"])),
                    (1.0, [FadeIn(P["l_dl"], scale=1.2), self.cap(
                        "Deep Learning: neural networks with many layers", MAGENTA)]))

        with self.voiceover(
            text="And inside deep learning are Large Language Models, "
                 "specialized models for working with language."
        ) as tr:
            self.go(tr, (1.4, DrawBorderThenFill(P["llm"])),
                    (1.0, [FadeIn(P["l_llm"], scale=1.2), self.cap(
                        "LLMs: deep learning for language", GOLD)]))

        with self.voiceover(
            text="Notice that analytics and machine learning overlap, because they often "
                 "share the same data and tools. This is a simplified conceptual map, "
                 "not a universal formal classification."
        ) as tr:
            self.go(tr,
                    (1.4, [Indicate(P["da"], color=BLUE, scale_factor=1.04),
                           Indicate(P["ml"], color=PURPLE, scale_factor=1.04)]),
                    (1.0, self.cap("A simplified conceptual map, not a formal classification", GOLD)))

        # --- spotlight analytics, then clear ------------------------------
        others = [P[k] for k in ("ds", "ml", "dl", "llm", "l_ds", "l_ml", "l_dl", "l_llm")]
        with self.voiceover(
            text="Our first stop is Data Analytics, so let's look at it more closely."
        ) as tr:
            self.go(tr, (1.2, [m.animate.set_opacity(0.12) for m in others]
                        + [P["da"].animate.set_stroke(opacity=1).set_fill(BLUE, 0.5),
                           self.cap("Next: Data Analytics", BLUE)]),
                    (0.6, []))
        self.wipe()


# ============================================================================
# SCENE 3 - DATA ANALYTICS: FINDING THE STORY                  (1:40 - 3:25)
# ============================================================================
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
SALES = [2.0, 2.2, 2.4, 2.3, 2.8, 3.0, 3.2, 3.1, 3.5, 4.0, 5.2, 6.0]  # $M, illustrative


class Scene3_Analytics(DS):
    def construct(self):
        self.begin()

        # ---- A. a fictional company -------------------------------------
        name = VGroup(T("SHOPSPHERE", 76, WHITE, BOLD),
                      T("a fictional online store  ·  all numbers illustrative", 26, GOLD)
                      ).arrange(DOWN, buff=0.3)
        name[0].set_color_by_gradient(BLUE, CYAN)
        with self.voiceover(
            text="Imagine an online retailer, a fictional company called ShopSphere. "
                 "Every number you will see here is illustrative."
        ) as tr:
            self.go(tr, (1.2, FadeIn(name[0], scale=0.9)), (0.8, FadeIn(name[1], shift=UP * 0.2)),
                    (0.8, []))

        # ---- B. customer journey ----------------------------------------
        cells = VGroup(*[Square(0.28, stroke_width=0, fill_color=c, fill_opacity=0.9)
                         for c in [CYAN, GOLD, PURPLE, GREEN, MAGENTA, BLUE]])
        cells.arrange_in_grid(2, 3, buff=0.12)
        st1 = VGroup(cells, T("BROWSE", 24, CYAN, BOLD)).arrange(DOWN, buff=0.35)
        st2 = VGroup(cart(GOLD, 1.6), T("ADD TO CART", 24, GOLD, BOLD)).arrange(DOWN, buff=0.35)
        check = VMobject(color=GREEN, stroke_width=9).set_points_as_corners(
            [[-0.25, 0, 0], [-0.05, -0.22, 0], [0.32, 0.28, 0]])
        okc = VGroup(Circle(radius=0.5, color=GREEN, stroke_width=5), check)
        st3 = VGroup(okc, T("ORDER PLACED", 24, GREEN, BOLD)).arrange(DOWN, buff=0.35)
        for st, x in zip((st1, st2, st3), (-4.6, 0, 4.6)):
            st.move_to([x, -0.2, 0])
        shopper = person(CYAN, 1.8).move_to([-4.6, 2.1, 0])
        with self.voiceover(
            text="Customers browse products, add items to their carts, and complete orders."
        ) as tr:
            self.go(tr,
                    (0.7, [FadeOut(name), FadeIn(shopper, shift=DOWN * 0.3)]),
                    (1.0, FadeIn(st1, shift=UP * 0.3)),
                    (0.6, shopper.animate.move_to([0, 2.1, 0])),
                    (1.0, FadeIn(st2, shift=UP * 0.3)),
                    (0.6, shopper.animate.move_to([4.6, 2.1, 0])),
                    (1.0, FadeIn(st3, scale=0.7)))

        # ---- C. records pile up: 10,000,000 -----------------------------
        vt = ValueTracker(0)
        counter = always_redraw(lambda: T(f"{int(vt.get_value()):,}", 100, GOLD, BOLD)
                                .move_to([0, 0.7, 0]))
        sub = T("SALES RECORDS", 42, WHITE, BOLD).move_to([0, -0.6, 0])
        docs = VGroup(*[VGroup(
            Rectangle(width=0.4, height=0.5, stroke_color=CYAN, stroke_width=2,
                      fill_color=PANEL, fill_opacity=1),
            Line(LEFT * 0.12, RIGHT * 0.12, color=CYAN, stroke_width=2).shift(UP * 0.08),
            Line(LEFT * 0.12, RIGHT * 0.12, color=CYAN, stroke_width=2).shift(DOWN * 0.08),
        ).move_to([-4.9 + 1.4 * i, -2.3, 0]) for i in range(8)])
        with self.voiceover(
            text="Every completed order creates a transaction record. "
                 "Soon the company has millions of them."
        ) as tr:
            self.add(counter)
            self.go(tr,
                    (0.8, [FadeOut(VGroup(shopper, st1, st2, st3)), FadeIn(sub, shift=UP * 0.2),
                           self.cap("Fictional company  ·  illustrative data", GOLD)]),
                    (3.5, [vt.animate.set_value(10_000_000).set_rate_func(rush_from),
                           LaggedStart(*[FadeIn(d, shift=UP * 0.3) for d in docs], lag_ratio=0.15)]))
        counter.clear_updaters()

        # ---- D. the table -------------------------------------------------
        headers = ["Order_ID", "Date", "Product", "Price", "Quantity", "Region", "Discount"]
        col_w = [1.7, 1.9, 2.1, 1.4, 1.7, 1.6, 1.6]
        rows = [("#100231", "2025-11-24", "Headphones", "$59", "2", "West", "10%"),
                ("#100232", "2025-11-24", "Backpack", "$45", "1", "East", "0%"),
                ("#100233", "2025-11-25", "Desk lamp", "$24", "3", "North", "5%"),
                ("#100234", "2025-11-25", "Notebook", "$6", "10", "South", "0%"),
                ("#100235", "2025-11-26", "Keyboard", "$80", "1", "West", "15%"),
                ("#100236", "2025-11-26", "Water bottle", "$14", "2", "East", "5%")]
        tbl = make_table(headers, rows, col_w, row_h=0.5, size=17, color=CYAN).move_to([0, 0.4, 0])
        with self.voiceover(
            text="Each record is a row in a database table: an order ID, a date, a product, "
                 "a price, a quantity, a region, and a discount."
        ) as tr:
            self.go(tr,
                    (0.8, [FadeOut(Group(counter, sub, docs)),
                           self.cap("Illustrative sales table", GOLD)]),
                    (3.2, LaggedStart(*[FadeIn(r, shift=RIGHT * 0.4) for r in tbl], lag_ratio=0.25)))

        # ---- E. the question ---------------------------------------------
        q = VGroup(T("What influenced sales", 56, WHITE, BOLD),
                   T("the most in 2025?", 56, BLUE, BOLD)).arrange(DOWN, buff=0.25)
        with self.voiceover(
            text="A natural question is: what influenced sales the most in 2025?"
        ) as tr:
            self.go(tr, (0.7, [FadeOut(tbl), FadeOut(self._cap)]), (1.3, Write(q)), (0.8, []))
            self._cap = None
        self.play(FadeOut(q), run_time=0.5)

        # ---- F. the workflow ---------------------------------------------
        names = ["COLLECT", "CLEAN", "EXPLORE", "VISUALIZE", "INTERPRET", "DECIDE"]
        cols = [BLUE, BLUE, BLUE, BLUE, BLUE, GREEN]
        pos = [[-4.5, 1.0], [0, 1.0], [4.5, 1.0], [4.5, -1.5], [0, -1.5], [-4.5, -1.5]]
        wf = VGroup(*[chip(f"{i + 1}\n{n}", c, w=3.4, h=1.3, size=26).move_to([p[0], p[1], 0])
                      for i, (n, c, p) in enumerate(zip(names, cols, pos))])
        wa = VGroup(
            Arrow(wf[0].get_right(), wf[1].get_left(), buff=0.08, color=GREY, stroke_width=4),
            Arrow(wf[1].get_right(), wf[2].get_left(), buff=0.08, color=GREY, stroke_width=4),
            Arrow(wf[2].get_bottom(), wf[3].get_top(), buff=0.08, color=GREY, stroke_width=4),
            Arrow(wf[3].get_left(), wf[4].get_right(), buff=0.08, color=GREY, stroke_width=4),
            Arrow(wf[4].get_left(), wf[5].get_right(), buff=0.08, color=GREY, stroke_width=4))
        with self.voiceover(
            text="Data analysts answer questions like this with a workflow. "
                 "First, collect the data. Then clean it, and explore it."
        ) as tr:
            self.go(tr, (0.6, self.ttl("The analytics workflow", BLUE)),
                    (1.0, FadeIn(wf[0], scale=0.8)), (0.3, Create(wa[0])),
                    (1.0, FadeIn(wf[1], scale=0.8)), (0.3, Create(wa[1])),
                    (1.0, FadeIn(wf[2], scale=0.8)))
        with self.voiceover(
            text="Next, visualize the patterns, interpret the findings, "
                 "and make informed decisions."
        ) as tr:
            self.go(tr, (0.3, Create(wa[2])), (1.0, FadeIn(wf[3], scale=0.8)), (0.3, Create(wa[3])),
                    (1.0, FadeIn(wf[4], scale=0.8)), (0.3, Create(wa[4])),
                    (1.0, [FadeIn(wf[5], scale=0.8), Indicate(wf[5], color=GREEN)]))
        self.wipe()

        # ---- G. cleaning demo --------------------------------------------
        crow = 0.55
        ct = make_table(["Order_ID", "Product", "Price"],
                        [("#101", "Headphones", "$59"), ("#102", "Backpack", "$45"),
                         ("#103", "Desk lamp", "—"), ("#102", "Backpack", "$45"),
                         ("#104", "Notebook", "$6")],
                        [2.2, 3.0, 2.0], row_h=crow, size=22, color=CYAN).move_to([-1.2, 0.3, 0])
        r_missing, r_dup, r_last = ct[3], ct[4], ct[5]
        lab_m = T("MISSING VALUE", 22, RED, BOLD).move_to([5.0, r_missing.get_y(), 0])
        lab_d = T("DUPLICATE ROW", 22, GOLD, BOLD).move_to([5.0, r_dup.get_y(), 0])
        arr_m = Arrow(lab_m.get_left() + LEFT * 0.05, [ct.get_right()[0] + 0.1, r_missing.get_y(), 0],
                      buff=0.05, color=RED, stroke_width=4)
        arr_d = Arrow(lab_d.get_left() + LEFT * 0.05, [ct.get_right()[0] + 0.1, r_dup.get_y(), 0],
                      buff=0.05, color=GOLD, stroke_width=4)
        with self.voiceover(
            text="Real data is messy. It can contain missing values and duplicate rows."
        ) as tr:
            self.go(tr, (0.6, self.ttl("Cleaning the data", BLUE)),
                    (1.0, FadeIn(ct, shift=UP * 0.3)),
                    (1.0, [r_missing[2][0].animate.set_stroke(RED, 4).set_fill(RED, 0.35),
                           FadeIn(lab_m), Create(arr_m)]),
                    (1.0, [*[c[0].animate.set_stroke(GOLD, 4).set_fill(GOLD, 0.25) for c in r_dup],
                           FadeIn(lab_d), Create(arr_d)]))
        fixed = T("$24", 22, GREEN, BOLD).move_to(r_missing[2][1])
        ok = T("✓ CLEAN", 34, GREEN, BOLD).move_to([5.0, 0.3, 0])
        with self.voiceover(
            text="Cleaning repairs these problems, so the charts we build can be trusted."
        ) as tr:
            self.go(tr,
                    (1.0, [FadeOut(r_dup, shift=RIGHT), r_last.animate.shift(UP * crow),
                           FadeOut(lab_d), FadeOut(arr_d)]),
                    (1.0, [Transform(r_missing[2][1], fixed),
                           r_missing[2][0].animate.set_stroke(GREEN, 4).set_fill(GREEN, 0.25),
                           FadeOut(lab_m), FadeOut(arr_m)]),
                    (0.8, FadeIn(ok, scale=0.8)))
        # data flows toward the chart baseline
        flow_dots = VGroup(*[Dot(radius=0.05, color=CYAN).move_to(
            [np.random.default_rng(i).uniform(-3.6, 1.2), np.random.default_rng(i + 99).uniform(-1.0, 1.6), 0])
            for i in range(30)])
        self.add(flow_dots)
        self.play(FadeOut(Group(ct, ok)),
                  LaggedStart(*[d.animate.move_to([-5.0 + 0.35 * i, -2.2, 0]).set_opacity(0)
                                for i, d in enumerate(flow_dots)], lag_ratio=0.03),
                  run_time=1.2)
        self.wipe(0.4)

        # ---- H. monthly sales bar chart ----------------------------------
        y0, scale_v = -2.2, 0.55
        xs = [-4.95 + 0.9 * i for i in range(12)]
        base = Line([-5.6, y0, 0], [5.6, y0, 0], color=GREY, stroke_width=3)
        bars = VGroup(*[Rectangle(width=0.62, height=v * scale_v, stroke_width=0,
                                  fill_color=BLUE, fill_opacity=0.9
                                  ).move_to([x, y0 + v * scale_v / 2, 0])
                        for x, v in zip(xs, SALES)])
        mlabels = VGroup(*[T(m, 17, GREY).move_to([x, y0 - 0.3, 0]) for m, x in zip(MONTHS, xs)])
        vlabels = VGroup(*[T(f"{v:.1f}", 17, WHITE).move_to([x, y0 + v * scale_v + 0.25, 0])
                           for x, v in zip(xs, SALES)])
        with self.voiceover(
            text="Now we visualize the patterns. Here are monthly sales for 2025, "
                 "in millions of dollars."
        ) as tr:
            self.go(tr,
                    (0.8, [self.ttl("Monthly sales, 2025  ($ millions, illustrative)", BLUE, 32),
                           Create(base), FadeIn(mlabels)]),
                    (3.0, LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2)),
                    (1.0, FadeIn(vlabels)))
        hl = SurroundingRectangle(VGroup(bars[10], bars[11], vlabels[11]), color=GOLD,
                                  buff=0.18, corner_radius=0.15, stroke_width=4)
        hl_t = T("HOLIDAY SEASON", 26, GOLD, BOLD).next_to(hl, UP, buff=0.2)
        with self.voiceover(
            text="Sales climb gently through the summer, then jump sharply in November and December."
        ) as tr:
            self.go(tr,
                    (1.2, [bars[10].animate.set_fill(GOLD, 1), bars[11].animate.set_fill(GOLD, 1)]),
                    (1.2, [Create(hl), FadeIn(hl_t, shift=DOWN * 0.2)]),
                    (0.8, []))
        with self.voiceover(
            text="The chart reveals a seasonal pattern. But it does not tell us "
                 "what caused the increase."
        ) as tr:
            self.go(tr, (1.4, [Indicate(hl, color=GOLD, scale_factor=1.06),
                               self.cap("Pattern revealed  ✓     Cause still unknown  ?", WHITE)]),
                    (0.8, []))
        self.wipe()

        # ---- I. possible influences --------------------------------------
        factors = [("Discounts", 0.45), ("Advertising spend", 0.50),
                   ("Holiday periods", 0.82), ("Product availability", 0.35)]
        ys = [1.5, 0.4, -0.7, -1.8]
        bx = -2.6
        rows_i = []
        for (n, v), y in zip(factors, ys):
            lab = T(n, 26, WHITE)
            lab.next_to([bx - 0.15, y, 0], LEFT, buff=0)
            bar = Rectangle(width=v * 7, height=0.55, stroke_width=0, fill_color=BLUE,
                            fill_opacity=0.9).move_to([bx + v * 3.5, y, 0])
            val = T(f"{v:.2f}", 22, WHITE).next_to(bar, RIGHT, buff=0.2)
            rows_i.append(VGroup(lab, bar, val))
        with self.voiceover(
            text="Next we compare possible influences: discounts, advertising spending, "
                 "holiday periods, and product availability."
        ) as tr:
            self.go(tr, (0.7, self.ttl("Possible influences on sales  (illustrative)", BLUE, 32)),
                    (3.0, LaggedStart(*[FadeIn(r, shift=RIGHT * 0.5) for r in rows_i], lag_ratio=0.4)),
                    (0.4, self.cap("Association strength with sales  (0 to 1)", GREY, 24)))
        with self.voiceover(
            text="In this illustrative example, holiday periods show the strongest "
                 "association with sales."
        ) as tr:
            self.go(tr, (1.2, [rows_i[2][1].animate.set_fill(GOLD, 1),
                               *[rows_i[i].animate.set_opacity(0.35) for i in (0, 1, 3)]]),
                    (0.8, Indicate(rows_i[2], color=GOLD)))
        self.play(FadeOut(Group(*rows_i)), FadeOut(self._cap), run_time=0.6)
        self._cap = None

        # correlation vs causation
        c1 = FunctionGraph(lambda x: 0.42 * x + 0.25 * np.sin(2 * x), x_range=[-4, 4],
                           color=CYAN, stroke_width=6).shift(DOWN * 0.5)
        c2 = FunctionGraph(lambda x: 0.42 * x - 0.5 + 0.2 * np.sin(2 * x + 1), x_range=[-4, 4],
                           color=GOLD, stroke_width=6).shift(DOWN * 0.5)
        l1 = T("Sales", 22, CYAN, BOLD).next_to(c1.get_end(), RIGHT, buff=0.15).shift(UP * 0.15)
        l2 = T("Holidays", 22, GOLD, BOLD).next_to(c2.get_end(), RIGHT, buff=0.15).shift(DOWN * 0.2)
        eq = VGroup(T("CORRELATION", 44, CYAN, BOLD), T("≠", 56, WHITE, BOLD),
                    T("CAUSATION", 44, RED, BOLD)).arrange(RIGHT, buff=0.4).move_to([0, 2.55, 0])
        with self.voiceover(
            text="But association is not causation. Two things rising together "
                 "does not prove that one causes the other."
        ) as tr:
            self.go(tr, (0.6, FadeOut(self._ttl)),
                    (1.8, [Create(c1), Create(c2), FadeIn(l1), FadeIn(l2)]),
                    (1.2, FadeIn(eq, shift=DOWN * 0.3)),
                    (0.6, []))
            self._ttl = None
        # insight card
        insight = VGroup(
            T("Holiday periods coincide with higher sales in this example.", 28, WHITE),
            T("Further analysis is needed to separate seasonality from the", 28, WHITE),
            T("effects of discounts and advertising.", 28, WHITE)).arrange(DOWN, buff=0.2)
        fit(insight, 11.6)
        card = RoundedRectangle(corner_radius=0.25, width=insight.width + 0.9,
                                height=insight.height + 1.5, stroke_color=GOLD, stroke_width=4,
                                fill_color=PANEL, fill_opacity=1)
        head = T("HYPOTHETICAL INSIGHT", 24, GOLD, BOLD)
        card_g = VGroup(card, head, insight)
        head.move_to(card.get_top() + DOWN * 0.45)
        insight.move_to(card.get_center() + DOWN * 0.3)
        card_g.move_to(ORIGIN)
        with self.voiceover(
            text="More analysis is needed before we can say what caused the increase."
        ) as tr:
            self.go(tr, (0.8, FadeOut(Group(c1, c2, l1, l2, eq))),
                    (1.6, FadeIn(card_g, scale=0.9)), (0.6, []))
        self.wipe()

        # ---- J. team uses the insight -----------------------------------
        team = VGroup(*[person(c, 1.6) for c in (CYAN, GOLD, GREEN)]).arrange(RIGHT, buff=0.5)
        team_l = T("SALES TEAM", 26, WHITE, BOLD)
        team_g = VGroup(team, team_l).arrange(DOWN, buff=0.35).move_to([-4.3, 0.2, 0])
        a_inv = chip("PLAN INVENTORY", CYAN, w=4.6, h=1.1, size=26).move_to([3.4, 1.3, 0])
        a_mkt = chip("PLAN MARKETING CAMPAIGNS", GOLD, w=4.6, h=1.1, size=22).move_to([3.4, -0.9, 0])
        ar1 = Arrow(team_g.get_right() + UP * 0.2, a_inv.get_left(), buff=0.15, color=GREY, stroke_width=4)
        ar2 = Arrow(team_g.get_right() + DOWN * 0.2, a_mkt.get_left(), buff=0.15, color=GREY, stroke_width=4)
        with self.voiceover(
            text="Even so, the insight is useful. The sales team can use it to plan "
                 "inventory and marketing campaigns."
        ) as tr:
            self.go(tr, (1.0, FadeIn(team_g, shift=UP * 0.3)),
                    (1.2, [Create(ar1), FadeIn(a_inv, shift=LEFT * 0.3)]),
                    (1.2, [Create(ar2), FadeIn(a_mkt, shift=LEFT * 0.3)]))
        self.wipe()

        # ---- K. analytics tools ------------------------------------------
        tools = [("Python", "the language", CYAN), ("Pandas", "data tables", BLUE),
                 ("NumPy", "fast arrays", PURPLE), ("Matplotlib", "charts", GOLD),
                 ("Seaborn", "statistical plots", GREEN), ("Jupyter Notebook", "code + notes", MAGENTA),
                 ("SQL", "database queries", RED)]
        tpos = [[-4.8, 1.0], [-1.6, 1.0], [1.6, 1.0], [4.8, 1.0], [-3.2, -1.2], [0, -1.2], [3.2, -1.2]]
        tc = [chip(n, c, w=3.0, h=1.5, size=26, sub=s, sub_size=20).move_to([p[0], p[1], 0])
              for (n, s, c), p in zip(tools, tpos)]
        with self.voiceover(
            text="Analysts rely on a handful of tools. Python is the programming language "
                 "that ties everything together."
        ) as tr:
            self.go(tr, (0.6, self.ttl("The analytics toolkit", BLUE)),
                    (1.2, FadeIn(tc[0], scale=0.8)))
        with self.voiceover(text="Pandas organizes data into tables.") as tr:
            self.go(tr, FadeIn(tc[1], scale=0.8))
        with self.voiceover(text="NumPy handles fast numerical arrays.") as tr:
            self.go(tr, FadeIn(tc[2], scale=0.8))
        with self.voiceover(
            text="Matplotlib and Seaborn create charts and statistical graphics."
        ) as tr:
            self.go(tr, (1.0, FadeIn(tc[3], scale=0.8)), (1.0, FadeIn(tc[4], scale=0.8)))
        with self.voiceover(
            text="Jupyter Notebook mixes code, charts, and notes in one place."
        ) as tr:
            self.go(tr, FadeIn(tc[5], scale=0.8))
        with self.voiceover(text="And SQL lets us query databases.") as tr:
            self.go(tr, FadeIn(tc[6], scale=0.8))
        self.wipe()


# ============================================================================
# shared drawing helpers for Scenes 4-7
# ============================================================================
def make_net(layers, width, height, color=MAGENTA, r=0.13):
    """Neural network drawing. Returns a VGroup with .node_layers / .edge_layers."""
    xs = np.linspace(-width / 2, width / 2, len(layers))
    node_layers = []
    for x, n in zip(xs, layers):
        ys = np.linspace(height / 2, -height / 2, n) if n > 1 else [0.0]
        node_layers.append(VGroup(*[
            Circle(radius=r, stroke_color=color, stroke_width=3,
                   fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]) for y in ys]))
    edge_layers = []
    for a, b in zip(node_layers[:-1], node_layers[1:]):
        edge_layers.append(VGroup(*[
            Line(p.get_center(), q.get_center(), stroke_width=1.2, color=color, stroke_opacity=0.35)
            for p in a for q in b]))
    net = VGroup(*edge_layers, *node_layers)
    net.node_layers = node_layers
    net.edge_layers = edge_layers
    return net


def activate(net, color=GOLD):
    """Animations that pass a signal forward through a network, layer by layer."""
    seq = []
    seq.append(AnimationGroup(*[n.animate.set_fill(color, 1) for n in net.node_layers[0]]))
    for i, edges in enumerate(net.edge_layers):
        seq.append(AnimationGroup(
            ShowPassingFlash(edges.copy().set_stroke(color, 3, opacity=1), time_width=0.8),
            *[n.animate.set_fill(color, 0.9) for n in net.node_layers[i + 1]],
            lag_ratio=0.0))
    return seq


def model_box(w=3.2, h=3.2, color=PURPLE):
    box = RoundedRectangle(corner_radius=0.25, width=w, height=h, stroke_color=color,
                           stroke_width=4, fill_color=color, fill_opacity=0.12)
    net = make_net([3, 4, 4, 2], w - 0.9, h - 1.3, color, r=0.09).move_to(box.get_center() + UP * 0.25)
    lab = T("MODEL", 24, WHITE, BOLD).move_to(box.get_bottom() + UP * 0.4)
    return VGroup(box, net, lab)


def dog(kind="beagle", s=1.0, fur=None):
    """Original vector dog faces. Beagle: floppy dark ears, short pale muzzle.
    German Shepherd: upright pointed ears, long dark muzzle."""
    def E(w, h, c, x, y):
        return Ellipse(width=w, height=h, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x, y, 0])
    if kind == "beagle":
        fur = fur or "#C98E4B"
        ears = VGroup(E(0.5, 1.05, "#5B3317", -0.85, -0.12).rotate(0.2),
                      E(0.5, 1.05, "#5B3317", 0.85, -0.12).rotate(-0.2))
        parts = VGroup(ears, E(1.5, 1.4, fur, 0, 0), E(0.28, 0.8, "#F4E7CF", 0, 0.15),
                       E(0.8, 0.55, "#F4E7CF", 0, -0.38), E(0.3, 0.18, "#111111", 0, -0.25),
                       Dot(radius=0.07, color="#111111").move_to([-0.3, 0.12, 0]),
                       Dot(radius=0.07, color="#111111").move_to([0.3, 0.12, 0]))
    else:
        fur = fur or "#B8803D"
        ears = VGroup(*[VGroup(
            Polygon([sx * 0.75, 0.3, 0], [sx * 0.5, 1.15, 0], [sx * 0.12, 0.65, 0],
                    stroke_width=0, fill_color=fur, fill_opacity=1),
            Polygon([sx * 0.62, 0.45, 0], [sx * 0.5, 0.95, 0], [sx * 0.3, 0.65, 0],
                    stroke_width=0, fill_color="#2A2018", fill_opacity=1)) for sx in (-1, 1)])
        parts = VGroup(ears, E(1.3, 1.5, fur, 0, 0), E(0.7, 0.85, "#3B2B1C", 0, -0.42),
                       E(0.3, 0.18, "#000000", 0, -0.12),
                       Dot(radius=0.07, color="#111111").move_to([-0.28, 0.2, 0]),
                       Dot(radius=0.07, color="#111111").move_to([0.28, 0.2, 0]))
    return parts.scale(s)


def feature_vec(rng, color=PURPLE, n=4, sq=0.26):
    v = VGroup(*[Square(sq, stroke_width=0, fill_color=color,
                        fill_opacity=float(rng.uniform(0.35, 1.0))) for _ in range(n)])
    return v.arrange(RIGHT, buff=0.07)


# ============================================================================
# SCENE 4 - MACHINE LEARNING                                   (3:25 - 5:20)
# ============================================================================
class Scene4_ML(DS):
    def construct(self):
        self.begin()
        rng = np.random.default_rng(4)

        # ---- A. question + data -> feature vectors -> model --------------
        q = VGroup(T("What if a computer could learn patterns", 46, WHITE, BOLD),
                   T("and make predictions on new data?", 46, PURPLE, BOLD)).arrange(DOWN, buff=0.25)
        with self.voiceover(
            text="Analytics explains what happened. But what if we want a computer to learn "
                 "patterns and make predictions on new data?"
        ) as tr:
            self.go(tr, (2.0, Write(q)), (0.6, []))

        ys = [1.5, 0.5, -0.5, -1.5]
        recs = VGroup(*[VGroup(
            Rectangle(width=1.5, height=0.7, stroke_color=CYAN, stroke_width=2,
                      fill_color=PANEL, fill_opacity=1),
            Line(LEFT * 0.5, RIGHT * 0.5, color=CYAN, stroke_width=2).shift(UP * 0.12),
            Line(LEFT * 0.5, RIGHT * 0.2, color=CYAN, stroke_width=2).shift(DOWN * 0.12),
        ).move_to([-5.8, y, 0]) for y in ys])
        vecs = VGroup(*[feature_vec(rng).move_to([-3.0, y, 0]) for y in ys])
        model = model_box(3.2, 3.2).move_to([1.4, 0, 0])
        l_rec = T("TRAINING DATA", 20, CYAN, BOLD).move_to([-5.8, -2.55, 0])
        l_vec = T("FEATURE VECTORS", 20, PURPLE, BOLD).move_to([-3.0, -2.55, 0])
        with self.voiceover(
            text="That is machine learning. We give the computer training data. Each record "
                 "becomes a list of numbers, called a feature vector, which flows into a model."
        ) as tr:
            self.go(tr,
                    (0.6, FadeOut(q)),
                    (1.2, [LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in recs], lag_ratio=0.2),
                           FadeIn(l_rec)]),
                    (1.6, [LaggedStart(*[ReplacementTransform(r.copy(), v) for r, v in zip(recs, vecs)],
                                       lag_ratio=0.2), FadeIn(l_vec)]),
                    (0.8, FadeIn(model, scale=0.85)),
                    (1.6, [LaggedStart(*[v.animate.move_to(model.get_center()).scale(0.3).set_opacity(0)
                                         for v in vecs], lag_ratio=0.2), Indicate(model, color=PURPLE)]))

        newvec = feature_vec(rng, GOLD).move_to([-3.0, 0, 0])
        out = chip("PREDICTION", GREEN, w=2.4, h=1.0, size=22).move_to([5.5, 0, 0])
        arr_out = Arrow(model.get_right(), out.get_left(), buff=0.1, color=GREY, stroke_width=4)
        with self.voiceover(
            text="Machine learning algorithms find patterns in examples, then use those "
                 "patterns to make predictions or decisions on new examples."
        ) as tr:
            self.go(tr,
                    (0.8, [FadeOut(Group(recs, l_rec, l_vec)), FadeIn(newvec, shift=RIGHT * 0.3),
                           self.cap("A NEW example arrives", GOLD)]),
                    (1.2, newvec.animate.move_to(model.get_center()).scale(0.3).set_opacity(0)),
                    (1.2, [Indicate(model, color=GOLD), Create(arr_out), FadeIn(out, shift=LEFT * 0.3),
                           self.cap("The model predicts", GREEN)]))
        self.wipe()

        # ---- B. dog breed classifier -------------------------------------
        big_b = dog("beagle", 1.3).move_to([-3.2, 0.5, 0])
        big_s = dog("shepherd", 1.3).move_to([3.2, 0.3, 0])
        n_b = T("BEAGLE", 34, CYAN, BOLD).move_to([-3.2, -1.9, 0])
        n_s = T("GERMAN SHEPHERD", 34, GOLD, BOLD).move_to([3.2, -1.9, 0])
        with self.voiceover(
            text="Let's see it with dogs. Suppose we want a model that can tell "
                 "a Beagle from a German Shepherd."
        ) as tr:
            self.go(tr, (1.4, [FadeIn(big_b, scale=0.8), FadeIn(n_b, shift=UP * 0.2)]),
                    (1.4, [FadeIn(big_s, scale=0.8), FadeIn(n_s, shift=UP * 0.2)]))

        furs_b = ["#C98E4B", "#B97B3A", "#D49A57"]
        furs_s = ["#B8803D", "#A56F31", "#C18C4A"]
        row = VGroup(*[dog("beagle", 0.5, f) for f in furs_b], *[dog("shepherd", 0.5, f) for f in furs_s])
        for i, d in enumerate(row):
            d.move_to([-6.0 + 1.3 * i, 1.0, 0])
        g_b = VGroup(T("BEAGLE", 22, CYAN, BOLD), T("floppy ears, short muzzle", 16, WHITE)
                     ).arrange(DOWN, buff=0.1).move_to([-4.7, -0.15, 0])
        g_s = VGroup(T("SHEPHERD", 22, GOLD, BOLD), T("upright ears, long muzzle", 16, WHITE)
                     ).arrange(DOWN, buff=0.1).move_to([-0.8, -0.15, 0])
        mdl = model_box(3.0, 3.0).move_to([4.6, 0.5, 0])
        arr_t = Arrow([1.4, 0.8, 0], mdl.get_left() + UP * 0.3, buff=0.1, color=GREY, stroke_width=4)
        bar_o = Rectangle(width=6.0, height=0.3, stroke_color=PURPLE, stroke_width=3).move_to([-2.75, -1.6, 0])
        bar_f = Rectangle(width=6.0, height=0.3, stroke_width=0, fill_color=PURPLE,
                          fill_opacity=0.9).move_to(bar_o)
        bar_t = T("TRAINING: learning which features go with which label", 20, PURPLE, BOLD
                  ).move_to([-2.75, -2.15, 0])
        with self.voiceover(
            text="We give it labeled training examples. Beagles have long, floppy ears and shorter "
                 "muzzles. Shepherds have upright ears and longer snouts. The model learns which "
                 "features go with which label."
        ) as tr:
            self.go(tr,
                    (0.8, FadeOut(Group(big_b, big_s, n_b, n_s))),
                    (1.6, LaggedStart(*[FadeIn(d, shift=DOWN * 0.3) for d in row], lag_ratio=0.2)),
                    (1.4, [FadeIn(g_b, shift=UP * 0.2), FadeIn(g_s, shift=UP * 0.2)]),
                    (0.8, [FadeIn(mdl, scale=0.85), Create(arr_t)]),
                    (3.0, [Create(bar_o), GrowFromEdge(bar_f, LEFT), FadeIn(bar_t),
                           Indicate(mdl, color=PURPLE)]))

        # ---- inference on an unseen dog ----------------------------------
        new_dog = dog("beagle", 1.1, "#D9A066").move_to([-4.7, 0.5, 0])
        new_l = T("NEW DOG", 26, WHITE, BOLD).move_to([-4.7, -1.1, 0])
        qmark = T("?", 56, GOLD, BOLD).move_to([-4.7, 2.0, 0])
        scan = Line([-5.6, -0.3, 0], [-5.6, 1.4, 0], color=CYAN, stroke_width=6)
        with self.voiceover(
            text="Now an unseen dog arrives. The model compares its features to what it has learned."
        ) as tr:
            self.go(tr,
                    (0.8, FadeOut(Group(row, g_b, g_s, arr_t, bar_o, bar_f, bar_t))),
                    (0.8, mdl.animate.move_to([0.2, 0.5, 0])),
                    (1.0, [FadeIn(new_dog, shift=RIGHT * 0.5), FadeIn(new_l), FadeIn(qmark)]),
                    (1.4, [FadeIn(scan), scan.animate.shift(RIGHT * 1.8)]),
                    (0.6, FadeOut(scan)))
        arr_in = Arrow([-3.2, 0.5, 0], mdl.get_left(), buff=0.1, color=GREY, stroke_width=4)

        card_bg = RoundedRectangle(corner_radius=0.25, width=4.7, height=2.7, stroke_color=GOLD,
                                   stroke_width=4, fill_color=PANEL, fill_opacity=1)
        c_h = T("PREDICTED BREED", 18, GREY, BOLD)
        c_n = T("Beagle", 44, GOLD, BOLD)
        c_o = Rectangle(width=3.6, height=0.28, stroke_color=GREY, stroke_width=2)
        c_f = Rectangle(width=3.6 * 0.87, height=0.28, stroke_width=0, fill_color=GREEN, fill_opacity=0.95)
        c_t = T("87% model confidence", 20, WHITE)
        card = VGroup(card_bg, c_h, c_n, c_o, c_t)
        c_h.move_to(card_bg.get_top() + DOWN * 0.4)
        c_n.move_to(card_bg.get_center() + UP * 0.35)
        c_o.move_to(card_bg.get_center() + DOWN * 0.4)
        c_t.move_to(card_bg.get_bottom() + UP * 0.4)
        card.move_to([4.6, 0.5, 0])
        c_f.move_to(c_o.get_left() + RIGHT * c_f.width / 2)
        arr_card = Arrow(mdl.get_right(), card.get_left(), buff=0.1, color=GREY, stroke_width=4)
        with self.voiceover(
            text="It predicts: Beagle, with eighty-seven percent model confidence. "
                 "This result is hypothetical and illustrative."
        ) as tr:
            self.go(tr,
                    (0.6, [Create(arr_in), FadeOut(qmark)]),
                    (1.0, Indicate(mdl, color=GOLD)),
                    (1.0, [Create(arr_card), FadeIn(card, shift=LEFT * 0.3)]),
                    (1.0, GrowFromEdge(c_f, LEFT)),
                    (0.8, self.cap("Hypothetical and illustrative, not a validated prediction", GOLD, 24)))

        # training vs inference, and errors
        wrong = dog("shepherd", 1.1).move_to([-4.7, 0.5, 0])
        w_n = T("Beagle  ✗", 44, RED, BOLD).move_to(c_n)
        w_t = T("actual: German Shepherd", 20, RED).move_to(c_t)
        with self.voiceover(
            text="Training is the learning phase. Inference is using the trained model on new data. "
                 "And models can make errors, especially when the training data does not "
                 "represent the real world."
        ) as tr:
            self.go(tr,
                    (1.4, self.cap("TRAINING  =  learning from labeled examples", CYAN)),
                    (1.4, self.cap("INFERENCE  =  predicting on new data", GOLD)),
                    (1.0, [FadeOut(new_dog), FadeIn(wrong), Transform(c_n, w_n), Transform(c_t, w_t),
                           c_f.animate.set_fill(RED, 0.95), card_bg.animate.set_stroke(RED)]),
                    (1.6, self.cap("Unrepresentative training data  →  wrong predictions", RED)))
        self.wipe()

        # ---- C. supervised learning --------------------------------------
        chips, arrows = flow_row(["FEATURES\n+ LABELS", "TRAINING\nALGORITHM", "TRAINED\nMODEL", "PREDICTION"],
                                 [CYAN, PURPLE, PURPLE, GREEN], w=2.7, h=1.2, gap=0.6, size=20, y=1.4)
        with self.voiceover(
            text="This setup is called supervised learning. We provide features and known labels, "
                 "a training algorithm builds a model, and the trained model makes predictions."
        ) as tr:
            pulse = Dot(radius=0.12, color=WHITE).move_to(chips[0].get_left())
            self.go(tr, (0.6, self.ttl("Supervised learning", PURPLE)),
                    (0.8, FadeIn(chips[0], scale=0.85)),
                    (0.8, [Create(arrows[0]), FadeIn(chips[1], scale=0.85)]),
                    (0.8, [Create(arrows[1]), FadeIn(chips[2], scale=0.85)]),
                    (0.8, [Create(arrows[2]), FadeIn(chips[3], scale=0.85)]),
                    (1.4, [FadeIn(pulse), pulse.animate.move_to(chips[3].get_right()).set_opacity(0)]))

        # example cards
        def ex_card(title, color, x):
            bg = RoundedRectangle(corner_radius=0.2, width=6.2, height=2.3, stroke_color=color,
                                  stroke_width=3, fill_color=PANEL, fill_opacity=1)
            h = T(title, 22, color, BOLD).move_to(bg.get_top() + DOWN * 0.38)
            return VGroup(bg, h).move_to([x, -1.4, 0])
        c_house = ex_card("HOUSE PRICE  (predict a number)", CYAN, -3.45)
        house = VGroup(Square(0.6, color=CYAN, fill_color=CYAN, fill_opacity=0.25, stroke_width=3),
                       Triangle(color=CYAN, stroke_width=3).scale(0.45).shift(UP * 0.68))
        house.move_to(c_house.get_center() + LEFT * 2.2 + DOWN * 0.25)
        h_t = VGroup(T("3 beds, 1,500 sq ft", 20, WHITE), T("→  $350,000  (illustrative)", 18, GOLD, BOLD)
                     ).arrange(DOWN, buff=0.15).move_to(c_house.get_center() + RIGHT * 0.7 + DOWN * 0.25)
        c_spam = ex_card("SPAM FILTER  (predict a category)", MAGENTA, 3.45)
        env = VGroup(Rectangle(width=0.85, height=0.58, color=MAGENTA, stroke_width=3,
                               fill_color=MAGENTA, fill_opacity=0.25),
                     Line([-0.425, 0.29, 0], [0, 0, 0], color=MAGENTA, stroke_width=3),
                     Line([0.425, 0.29, 0], [0, 0, 0], color=MAGENTA, stroke_width=3))
        env.move_to(c_spam.get_center() + LEFT * 2.2 + DOWN * 0.25)
        s_t = VGroup(T("“You won a prize!”", 20, WHITE), T("→  SPAM", 28, RED, BOLD)
                     ).arrange(DOWN, buff=0.15).move_to(c_spam.get_center() + RIGHT * 0.9 + DOWN * 0.25)
        with self.voiceover(
            text="Predicting a house price from its size and location is one example. "
                 "Flagging spam email is another."
        ) as tr:
            self.go(tr, (1.8, [FadeIn(c_house, shift=UP * 0.3), FadeIn(house), FadeIn(h_t)]),
                    (1.8, [FadeIn(c_spam, shift=UP * 0.3), FadeIn(env), FadeIn(s_t)]))
        self.wipe()

        # ---- D. unsupervised learning ------------------------------------
        centers = [(-3.6, 0.5), (0.4, -1.0), (3.8, 0.9)]
        ccol = [CYAN, GOLD, MAGENTA]
        pts, pcol = VGroup(), []
        for (cx, cy), c in zip(centers, ccol):
            for _ in range(20):
                pts.add(Dot(radius=0.075, color=c).move_to([cx + rng.normal(0, 0.5), cy + rng.normal(0, 0.42), 0]))
                pcol.append(c)
        with self.voiceover(
            text="Now remove the labels. In unsupervised learning, the algorithm looks "
                 "for structure by itself."
        ) as tr:
            self.go(tr, (0.6, self.ttl("Unsupervised learning", PURPLE)),
                    (1.2, [LaggedStart(*[FadeIn(p, scale=0.3) for p in pts], lag_ratio=0.02),
                           self.cap("Data with labels", WHITE)]),
                    (1.4, [p.animate.set_color(GREY) for p in pts] + [self.cap("Labels removed: there is no target to predict", GREY)]))
        ells = VGroup(*[Ellipse(width=2.9, height=2.3, stroke_color=c, stroke_width=4,
                                fill_color=c, fill_opacity=0.08).move_to([cx, cy, 0])
                        for (cx, cy), c in zip(centers, ccol)])
        qs = VGroup(*[T("?", 40, c, BOLD).move_to([cx, cy + 1.55, 0]) for (cx, cy), c in zip(centers, ccol)])
        names = VGroup(*[T(n, 26, c, BOLD).move_to([cx, cy + 1.55, 0])
                         for (cx, cy), c, n in zip(centers, ccol,
                                                   ["Bargain hunters", "Loyal regulars", "Big spenders"])])
        with self.voiceover(
            text="Points that are similar group together. Retailers use this for customer "
                 "segmentation. The algorithm finds the groups, but humans decide what they mean."
        ) as tr:
            self.go(tr,
                    (1.6, [*[p.animate.set_color(c) for p, c in zip(pts, pcol)], FadeIn(ells, scale=0.8),
                           self.cap("Similar customers form groups", WHITE)]),
                    (1.0, FadeIn(qs, shift=DOWN * 0.2)),
                    (1.4, [ReplacementTransform(qs, names),
                           self.cap("Humans decide what each group means", GOLD)]))
        self.wipe()

        # ---- E. six basic models -----------------------------------------
        centers_p = [(-4.6, 1.3), (0, 1.3), (4.6, 1.3), (-4.6, -1.5), (0, -1.5), (4.6, -1.5)]
        titles = ["Linear Regression", "Logistic Regression", "Decision Tree",
                  "Random Forest", "K-Means", "Support Vector Machine"]

        def frame(i):
            cx, cy = centers_p[i]
            fr = RoundedRectangle(corner_radius=0.2, width=4.3, height=2.5, stroke_color=PURPLE,
                                  stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([cx, cy, 0])
            tt = fit(T(titles[i], 18, PURPLE, BOLD), 4.0).move_to([cx, cy + 0.95, 0])
            return VGroup(fr, tt)

        def mini_tree(cx, cy, s=1.0, col=PURPLE):
            nodes = [(0, 0.45), (-0.9, -0.15), (0.9, -0.15)]
            leaves = [(-1.4, -0.7), (-0.4, -0.7), (0.4, -0.7), (1.4, -0.7)]
            g = VGroup()
            for a, b in [(0, 1), (0, 2)]:
                g.add(Line([nodes[a][0], nodes[a][1], 0], [nodes[b][0], nodes[b][1], 0], color=GREY, stroke_width=2))
            for a, ls in [(1, (0, 1)), (2, (2, 3))]:
                for l in ls:
                    g.add(Line([nodes[a][0], nodes[a][1], 0], [leaves[l][0], leaves[l][1], 0], color=GREY, stroke_width=2))
            for x, y in nodes:
                g.add(Circle(radius=0.14, color=col, stroke_width=3, fill_color=col, fill_opacity=0.5).move_to([x, y, 0]))
            for k, (x, y) in enumerate(leaves):
                c = GREEN if k % 2 == 0 else RED
                g.add(Square(0.24, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x, y, 0]))
            return g.scale(s).move_to([cx, cy, 0])

        def demo(i):
            cx, cy = centers_p[i][0], centers_p[i][1] - 0.2
            g = VGroup()
            if i == 0:
                xs_ = np.linspace(-1.5, 1.5, 8)
                noise = [0.15, -0.2, 0.1, -0.05, 0.2, -0.15, 0.1, -0.1]
                for x, n in zip(xs_, noise):
                    g.add(Dot(radius=0.07, color=CYAN).move_to([cx + x, cy + 0.4 * x + n, 0]))
                g.add(Line([cx - 1.7, cy - 0.68, 0], [cx + 1.7, cy + 0.68, 0], color=GOLD, stroke_width=5))
            elif i == 1:
                g.add(FunctionGraph(lambda x: 1.4 / (1 + np.exp(-3.5 * x)) - 0.7, x_range=[-1.7, 1.7],
                                    color=GOLD, stroke_width=5).shift([cx, cy, 0]))
                for x in (-1.5, -1.1, -0.7, -0.3):
                    g.add(Dot(radius=0.07, color=RED).move_to([cx + x, cy - 0.7, 0]))
                for x in (0.3, 0.7, 1.1, 1.5):
                    g.add(Dot(radius=0.07, color=GREEN).move_to([cx + x, cy + 0.7, 0]))
            elif i == 2:
                g.add(mini_tree(cx, cy + 0.1, 1.15))
            elif i == 3:
                for dx in (-1.3, 0, 1.3):
                    g.add(mini_tree(cx + dx, cy + 0.15, 0.4))
                g.add(T("majority vote", 18, GOLD, BOLD).move_to([cx, cy - 0.7, 0]))
            elif i == 4:
                for (px, py), c in [((-0.9, 0.1), CYAN), ((0.9, -0.1), GOLD)]:
                    for k in range(6):
                        g.add(Dot(radius=0.07, color=c).move_to(
                            [cx + px + 0.5 * np.cos(k * 1.1 + px),
                            cy + py + 0.4 * np.sin(k * 1.1 + py), 0]
                        ))
                        # g.add(Dot(radius=0.07, color=c).move_to(
                        #     [cx + px + 0.5 * np.cos(k * 1.1 + px), cy + py + 0.4 * np.sin(k * 1.7)]))
                    g.add(VGroup(Line(LEFT * 0.14, RIGHT * 0.14, color=WHITE, stroke_width=5),
                                 Line(UP * 0.14, DOWN * 0.14, color=WHITE, stroke_width=5)
                                 ).move_to([cx + px, cy + py, 0]))
            else:
                for x, y in [(-1.5, 0.5), (-1.1, -0.2), (-1.4, -0.6), (-0.8, 0.3), (-1.6, 0.0)]:
                    g.add(Dot(radius=0.07, color=RED).move_to([cx + x, cy + y, 0]))
                for x, y in [(1.5, 0.5), (1.1, -0.2), (1.4, -0.6), (0.8, 0.3), (1.6, 0.0)]:
                    g.add(Dot(radius=0.07, color=GREEN).move_to([cx + x, cy + y, 0]))
                g.add(Line([cx, cy - 0.8, 0], [cx, cy + 0.8, 0], color=GOLD, stroke_width=5))
                g.add(DashedLine([cx - 0.5, cy - 0.8, 0], [cx - 0.5, cy + 0.8, 0], color=GREY, stroke_width=3))
                g.add(DashedLine([cx + 0.5, cy - 0.8, 0], [cx + 0.5, cy + 0.8, 0], color=GREY, stroke_width=3))
            return g

        lines = ["Machine learning offers many models. Linear regression fits a line to predict a number.",
                 "Logistic regression estimates the probability of a category.",
                 "Decision trees ask a sequence of yes-or-no questions.",
                 "Random forests combine many trees and let them vote.",
                 "K-means groups data around centers.",
                 "Support vector machines draw the boundary with the widest margin between classes."]
        for i, line in enumerate(lines):
            fr, dm = frame(i), demo(i)
            with self.voiceover(text=line) as tr:
                steps = []
                if i == 0:
                    steps.append((0.5, self.ttl("Common machine learning models", PURPLE)))
                steps.append((0.7, FadeIn(fr, scale=0.9)))
                steps.append((1.2, Create(dm) if i in (0, 1, 5) else FadeIn(dm, scale=0.9)))
                self.go(tr, *steps)

        net_small = make_net([3, 5, 5, 3], 6.0, 2.4, MAGENTA, r=0.16).move_to([0, 0.1, 0])
        with self.voiceover(
            text="These models work well when we choose good features. But for images, speech, "
                 "and language, we need something more powerful."
        ) as tr:
            self.go(tr, (1.0, FadeOut(self._ttl)),
                    (1.0, [FadeOut(Group(*[m for m in self.mobjects if m is not self._cap])),
                           ]),
                    (1.6, FadeIn(net_small, scale=0.9)),
                    (0.8, self.cap("Next: neural networks", MAGENTA)))
        self.wipe()


# ============================================================================
# SCENE 5 - DEEP LEARNING                                      (5:20 - 6:50)
# ============================================================================
class Scene5_Deep(DS):
    def construct(self):
        self.begin()

        # ---- A. why hand-written rules fail ------------------------------
        grid = VGroup()
        for r in range(10):
            for c in range(10):
                inside = (c - 4.5) ** 2 + (r - 5.5) ** 2 < 14
                ear = (r < 2 and c in (2, 7)) or (r == 2 and c in (3, 6))
                v = 0.95 if (inside or ear) else 0.12
                grid.add(Square(0.32, stroke_width=0, fill_color=WHITE, fill_opacity=v))
        grid.arrange_in_grid(10, 10, buff=0).move_to([-4.8, 0.4, 0])
        block = VGroup(*[grid[r * 10 + c] for r in range(4, 7) for c in range(3, 6)])
        box = SurroundingRectangle(block, color=GOLD, buff=0.02, stroke_width=4)
        nums = VGroup(*[T(f"{grid[r * 10 + c].get_fill_opacity():.1f}", 22, GOLD, BOLD)
                        for r in range(4, 7) for c in range(3, 6)]).arrange_in_grid(3, 3, buff=0.35)
        nums.move_to([-1.3, 0.4, 0])
        l_photo = T("A PHOTO", 20, WHITE, BOLD).move_to([-4.8, -1.8, 0])
        l_nums = T("WHAT THE COMPUTER SEES", 18, GOLD, BOLD).move_to([-1.3, -1.5, 0])
        rule_txt = ["IF ears are pointy", "AND whiskers are long", "AND fur is striped…"]
        rules = VGroup(*[T(t, 24, CYAN) for t in rule_txt]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        rules.move_to([4.2, 0.9, 0])
        bad = T("✗  breaks on the next photo", 22, RED, BOLD).move_to([4.2, -1.0, 0])
        with self.voiceover(
            text="Why not just write rules? To a computer, a photo is only a grid of numbers. "
                 "Describing every cat with hand-written rules would be endless, "
                 "and the rules would keep breaking."
        ) as tr:
            self.go(tr,
                    (1.2, [FadeIn(grid, scale=0.9), FadeIn(l_photo)]),
                    (1.4, [Create(box), FadeIn(nums, shift=RIGHT * 0.3), FadeIn(l_nums)]),
                    (1.8, LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in rules], lag_ratio=0.4)),
                    (1.0, FadeIn(bad, scale=0.8)))
        self.wipe()

        # ---- B. simple model -> deep network -----------------------------
        simple = make_net([3, 1], 4.0, 1.8, CYAN, r=0.16).move_to([0, 0.3, 0])
        deep = make_net([4, 6, 6, 6, 3], 9.0, 3.4, MAGENTA, r=0.15).move_to([0, 0.2, 0])
        with self.voiceover(
            text="A simple model maps inputs straight to an output. "
                 "A neural network adds layers in between."
        ) as tr:
            self.go(tr,
                    (0.6, self.ttl("Simple model vs neural network", MAGENTA)),
                    (1.4, [FadeIn(simple, scale=0.9), self.cap("Simple model: inputs go straight to the output", CYAN)]),
                    (0.8, FadeOut(simple)),
                    (2.0, [LaggedStart(*[FadeIn(g, scale=0.9) for g in
                                         [deep.node_layers[0], deep.edge_layers[0], deep.node_layers[1],
                                          deep.edge_layers[1], deep.node_layers[2], deep.edge_layers[2],
                                          deep.node_layers[3], deep.edge_layers[3], deep.node_layers[4]]],
                                       lag_ratio=0.3),
                           self.cap("Neural network: layers in between", MAGENTA)]))
        xs_l = [m.get_center()[0] for m in [deep.node_layers[0][0], deep.node_layers[2][0], deep.node_layers[4][0]]]
        lab_in = T("INPUT LAYER", 22, CYAN, BOLD).move_to([xs_l[0], -2.3, 0])
        lab_hid = T("HIDDEN LAYERS", 22, MAGENTA, BOLD).move_to([xs_l[1], -2.3, 0])
        lab_out = T("OUTPUT LAYER", 22, GOLD, BOLD).move_to([xs_l[2], -2.3, 0])
        with self.voiceover(
            text="An input layer receives the data. Hidden layers transform it step by step. "
                 "An output layer produces the result."
        ) as tr:
            self.go(tr,
                    (1.2, [FadeIn(lab_in), *[n.animate.set_fill(CYAN, 0.9) for n in deep.node_layers[0]]]),
                    (1.2, [FadeIn(lab_hid), *[n.animate.set_fill(MAGENTA, 0.6)
                                              for L in deep.node_layers[1:4] for n in L]]),
                    (1.2, [FadeIn(lab_out), *[n.animate.set_fill(GOLD, 0.9) for n in deep.node_layers[4]]]))
        with self.voiceover(
            text="Each node activates, and signals flow forward through the connections. "
                 "With training, the network learns useful representations of the data."
        ) as tr:
            steps = [(0.6, [FadeOut(Group(lab_in, lab_hid, lab_out)),
                            *[n.animate.set_fill(PANEL, 1) for g in deep.node_layers for n in g]])]
            for st in activate(deep, GOLD):
                steps.append((0.9, st))
            steps.append((1.0, self.cap("Training teaches it useful representations of the data", WHITE)))
            self.go(tr, *steps)
        self.wipe()

        # ---- C. three examples -------------------------------------------
        def panel(x, title, color):
            fr = RoundedRectangle(corner_radius=0.25, width=4.2, height=5.2, stroke_color=color,
                                  stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([x, 0.1, 0])
            tt = T(title, 26, color, BOLD).move_to([x, 2.25, 0])
            return VGroup(fr, tt)

        def rows(x, icons, labels, color):
            g = VGroup()
            ys_ = [1.2, -0.2, -1.6]
            for ic, lb, y in zip(icons, labels, ys_):
                ic.move_to([x - 1.2, y, 0])
                t = T(lb, 18, WHITE, BOLD).next_to(ic, RIGHT, buff=0.3)
                g.add(VGroup(ic, t))
            for y in (0.5, -0.9):
                g.add(Arrow([x - 1.2, y + 0.2, 0], [x - 1.2, y - 0.2, 0], buff=0, color=GREY,
                            stroke_width=3, tip_length=0.12))
            return g

        pix = VGroup(*[Square(0.26, stroke_color=GREY, stroke_width=1, fill_color=WHITE,
                              fill_opacity=o) for o in [.2, .9, .3, .8, .1, .7, .4, .9, .2]]
                     ).arrange_in_grid(3, 3, buff=0)
        edges = VGroup(Line([-0.35, -0.3, 0], [0.0, 0.3, 0], color=CYAN, stroke_width=4),
                       Line([0.0, 0.3, 0], [0.35, -0.3, 0], color=CYAN, stroke_width=4),
                       Line([-0.2, 0.0, 0], [0.2, 0.0, 0], color=CYAN, stroke_width=4))
        catf = VGroup(Circle(radius=0.26, color=GOLD, stroke_width=4),
                      Triangle(color=GOLD, stroke_width=4).scale(0.13).move_to([-0.2, 0.3, 0]),
                      Triangle(color=GOLD, stroke_width=4).scale(0.13).move_to([0.2, 0.3, 0]))
        p1 = VGroup(panel(-4.6, "IMAGES", CYAN), rows(-4.6, [pix, edges, catf],
                                                      ["Pixels", "Edges", "Objects"], CYAN))
        wave = FunctionGraph(lambda x: 0.3 * np.sin(18 * x), x_range=[-0.45, 0.45], color=GOLD, stroke_width=4)
        bars = VGroup(*[Rectangle(width=0.1, height=h, stroke_width=0, fill_color=GOLD, fill_opacity=0.9)
                        for h in (0.2, 0.5, 0.35, 0.65, 0.3)]).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
        word = VGroup(RoundedRectangle(corner_radius=0.1, width=0.95, height=0.45, color=GOLD, stroke_width=3),
                      T("Hello", 18, WHITE, BOLD))
        word[1].move_to(word[0])
        p2 = VGroup(panel(0, "SPEECH", GOLD), rows(0, [wave, bars, word],
                                                  ["Waveform", "Sound patterns", "Words"], GOLD))
        toks = VGroup(*[Rectangle(width=0.22, height=0.3, color=MAGENTA, stroke_width=3) for _ in range(3)]
                      ).arrange(RIGHT, buff=0.06)
        vecs_ = VGroup(*[VGroup(*[Square(0.12, stroke_width=0, fill_color=MAGENTA,
                                         fill_opacity=o) for o in (0.9, 0.4, 0.7)]).arrange(DOWN, buff=0.03)
                         for _ in range(3)]).arrange(RIGHT, buff=0.12)
        ctx_dots = VGroup(*[Dot(radius=0.07, color=MAGENTA).move_to([x, 0, 0]) for x in (-0.3, 0, 0.3)])
        ctx = VGroup(ctx_dots, ArcBetweenPoints([-0.3, 0.05, 0], [0.3, 0.05, 0], angle=-PI / 2,
                                                color=MAGENTA, stroke_width=3))
        p3 = VGroup(panel(4.6, "LANGUAGE", MAGENTA), rows(4.6, [toks, vecs_, ctx],
                                                          ["Tokens", "Vectors", "Context"], MAGENTA))
        with self.voiceover(
            text="Deep learning powers many tasks. In image recognition, early layers detect edges, "
                 "later layers find shapes, and deeper layers recognize whole objects."
        ) as tr:
            self.go(tr, (1.0, FadeIn(p1[0], scale=0.9)),
                    (0.9, FadeIn(p1[1][0])), (0.9, FadeIn(p1[1][3])), (0.9, FadeIn(p1[1][1])),
                    (0.9, FadeIn(p1[1][4])), (0.9, FadeIn(p1[1][2])))
        with self.voiceover(
            text="In speech recognition, a network turns an audio waveform into learned "
                 "sound patterns, and then into words."
        ) as tr:
            self.go(tr, (0.8, FadeIn(p2[0], scale=0.9)),
                    (0.9, FadeIn(p2[1][0])), (0.9, FadeIn(p2[1][3])), (0.9, FadeIn(p2[1][1])),
                    (0.9, FadeIn(p2[1][4])), (0.9, FadeIn(p2[1][2])))
        with self.voiceover(
            text="In language, text becomes tokens, and the network builds contextual "
                 "representations of them. These are simplified teaching illustrations, "
                 "not exact pictures of every network."
        ) as tr:
            self.go(tr, (0.8, FadeIn(p3[0], scale=0.9)),
                    (0.8, FadeIn(p3[1][0])), (0.8, FadeIn(p3[1][3])), (0.8, FadeIn(p3[1][1])),
                    (0.8, FadeIn(p3[1][4])), (0.8, FadeIn(p3[1][2])),
                    (1.2, self.cap("Simplified teaching illustrations, not exact network diagrams", GOLD, 24)))
        self.wipe()

        # ---- D. structured vs unstructured ------------------------------
        tbl = make_table(["Customer_ID", "Age", "Purchases", "Revenue"],
                         [("C-001", "34", "12", "$840"), ("C-002", "27", "5", "$310"),
                          ("C-003", "45", "21", "$1,560")],
                         [1.75, 0.9, 1.5, 1.4], row_h=0.55, size=16, color=CYAN).move_to([-3.6, 0.5, 0])
        h_s = T("STRUCTURED", 28, CYAN, BOLD).move_to([-3.6, 2.5, 0])
        h_u = T("UNSTRUCTURED / COMPLEX", 28, MAGENTA, BOLD).move_to([3.6, 2.5, 0])
        divider = Line([0, 2.9, 0], [0, -2.7, 0], color=GREY, stroke_width=2)

        def tile(cx, cy, label):
            fr = RoundedRectangle(corner_radius=0.15, width=2.8, height=1.8, stroke_color=MAGENTA,
                                  stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([cx, cy, 0])
            lb = T(label, 16, WHITE, BOLD).move_to([cx, cy - 0.7, 0])
            return fr, lb

        fr1, lb1 = tile(2.2, 1.2, "PHOTOGRAPHS")
        ph = VGroup(Polygon([-0.5, -0.2, 0], [-0.1, 0.3, 0], [0.2, -0.2, 0], color=GREEN, fill_opacity=0.6),
                    Polygon([-0.1, -0.2, 0], [0.3, 0.2, 0], [0.6, -0.2, 0], color=GREEN, fill_opacity=0.9),
                    Circle(radius=0.1, color=GOLD, fill_opacity=1).move_to([0.4, 0.35, 0])
                    ).move_to([2.2, 1.35, 0])
        fr2, lb2 = tile(5.0, 1.2, "AUDIO WAVEFORMS")
        aw = FunctionGraph(lambda x: 0.3 * np.sin(16 * x) * np.cos(2 * x), x_range=[-0.8, 0.8],
                           color=GOLD, stroke_width=4).shift([5.0, 1.35, 0])
        fr3, lb3 = tile(2.2, -0.9, "VIDEO FRAMES")
        vf = VGroup(*[Rectangle(width=0.5, height=0.36, color=CYAN, stroke_width=3) for _ in range(3)]
                    ).arrange(RIGHT, buff=0.1).move_to([2.2, -0.75, 0])
        fr4, lb4 = tile(5.0, -0.9, "FREE-FORM TEXT")
        tx = VGroup(*[Line(LEFT * w / 2, RIGHT * w / 2, color=WHITE, stroke_width=3)
                      for w in (1.2, 0.9, 1.1)]).arrange(DOWN, buff=0.14).move_to([5.0, -0.75, 0])
        tiles = [VGroup(fr1, lb1, ph), VGroup(fr2, lb2, aw), VGroup(fr3, lb3, vf), VGroup(fr4, lb4, tx)]
        with self.voiceover(
            text="Data comes in two broad forms. Structured data fits neatly into a table "
                 "with a fixed schema, like customer records."
        ) as tr:
            self.go(tr, (0.8, [FadeIn(h_s), Create(divider)]),
                    (1.8, FadeIn(tbl, shift=UP * 0.3)), (0.6, FadeIn(h_u)))
        with self.voiceover(
            text="Images, audio, video, and free-form text do not naturally fit a simple fixed table. "
                 "They can still be stored in databases, and converted into structured numeric "
                 "representations."
        ) as tr:
            self.go(tr, (3.2, LaggedStart(*[FadeIn(t, scale=0.85) for t in tiles], lag_ratio=0.5)),
                    (1.2, self.cap("Storable in databases and convertible to numbers", WHITE)))
        self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.6)
        self._cap = None

        crit = ["THE TASK", "DATA QUALITY", "DATASET SIZE", "COMPUTE", "PERFORMANCE NEEDS"]
        cpos = [[-4.6, 0.8], [0, 0.8], [4.6, 0.8], [-2.4, -1.3], [2.4, -1.3]]
        cc = [chip(n, GOLD, w=4.0, h=1.2, size=26).move_to([p[0], p[1], 0]) for n, p in zip(crit, cpos)]
        with self.voiceover(
            text="Deep learning can learn useful features from such complex inputs. But it does not "
                 "always beat simpler methods. The best choice depends on the task, data quality, "
                 "dataset size, computing resources, and performance needs."
        ) as tr:
            self.go(tr, (1.0, self.ttl("Deep learning is not always the best choice", MAGENTA, 34)),
                    (0.8, self.cap("The best method depends on:", WHITE)),
                    (4.0, LaggedStart(*[FadeIn(c, scale=0.85) for c in cc], lag_ratio=0.6)))
        self.wipe()

        # ---- E. hand-off to language -------------------------------------
        circles = VGroup(*[glow(GOLD, 0.1).move_to([-5.25 + 1.5 * i, 0, 0]) for i in range(8)])
        with self.voiceover(
            text="And one kind of complex data, language, led to a major breakthrough."
        ) as tr:
            self.go(tr, (2.2, LaggedStart(*[FadeIn(c, scale=0.3) for c in circles], lag_ratio=0.2)),
                    (0.6, []))
        self.wipe()


# ============================================================================
# SCENE 6 - TRANSFORMERS AND LLMs                              (6:50 - 8:15)
# ============================================================================
def token_row(words, size=24, y=0.0, max_w=12.4, color=GOLD):
    toks = VGroup()
    for w in words:
        t = T(w, size, WHITE, BOLD)
        r = RoundedRectangle(corner_radius=0.12, width=t.width + 0.4, height=0.7, stroke_color=color,
                             stroke_width=3, fill_color=color, fill_opacity=0.15)
        t.move_to(r)
        toks.add(VGroup(r, t))
    toks.arrange(RIGHT, buff=0.12)
    fit(toks, max_w)
    return toks.move_to([0, y, 0])


class Scene6_LLM(DS):
    def construct(self):
        self.begin()
        words = ["Data", "science", "helps", "us", "understand", "the", "world", "."]

        # ---- A. sentence -> tokens ---------------------------------------
        sentence = T("Data science helps us understand the world.", 40, WHITE, BOLD)
        fit(sentence, 12.4).move_to([0, 0, 0])
        toks = token_row(words, 24, 0.0)
        circles = VGroup(*[glow(GOLD, 0.1).move_to(t.get_center()) for t in toks])
        with self.voiceover(
            text="Take a simple sentence: Data science helps us understand the world. "
                 "A language model first breaks it into tokens, small pieces of text."
        ) as tr:
            self.go(tr, (1.6, Write(sentence)), (0.8, FadeOut(sentence)),
                    (0.8, LaggedStart(*[FadeIn(c, scale=0.3) for c in circles], lag_ratio=0.1)),
                    (1.4, [FadeTransform(c, t) for c, t in zip(circles, toks)]),
                    (0.6, self.cap("Tokens: small pieces of text", GOLD)))

        # ---- B. into the Transformer -------------------------------------
        blk = RoundedRectangle(corner_radius=0.25, width=9.4, height=2.7, stroke_color=MAGENTA,
                               stroke_width=4, fill_color=MAGENTA, fill_opacity=0.1).move_to([0, 0.35, 0])
        blk_t = T("TRANSFORMER", 24, MAGENTA, BOLD).move_to(blk.get_top() + DOWN * 0.32)
        att = chip("SELF-ATTENTION", GOLD, w=3.8, h=1.0, size=22).move_to(blk.get_center() + LEFT * 2.3 + DOWN * 0.3)
        ffn = chip("FEED-FORWARD", PURPLE, w=3.4, h=1.0, size=22).move_to(blk.get_center() + RIGHT * 2.5 + DOWN * 0.3)
        mid_arrow = Arrow(att.get_right(), ffn.get_left(), buff=0.08, color=GREY, stroke_width=3)
        transformer = VGroup(blk, blk_t, att, ffn, mid_arrow)
        rng = np.random.default_rng(6)
        outs = VGroup(*[feature_vec(rng, c, n=3, sq=0.2).arrange(DOWN, buff=0.04)
                        for c in [CYAN, BLUE, PURPLE, MAGENTA, GOLD, GREEN, CYAN, BLUE]]
                      ).arrange(RIGHT, buff=0.55).move_to([0, 2.75, 0])
        in_arrows = VGroup(*[Arrow([t.get_center()[0], -1.95, 0], [t.get_center()[0], -0.95, 0],
                                   buff=0.05, color=GREY, stroke_width=3, tip_length=0.15)
                             for t in toks])
        with self.voiceover(
            text="These tokens enter a Transformer, a deep learning architecture "
                 "designed for sequences."
        ) as tr:
            self.go(tr, (0.9, [toks.animate.move_to([0, -2.4, 0]), FadeOut(self._cap)]),
                    (1.2, FadeIn(transformer, scale=0.92)),
                    (1.0, LaggedStart(*[GrowArrow(a) for a in in_arrows], lag_ratio=0.1)),
                    (1.2, LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in outs], lag_ratio=0.1)))
            self._cap = None
        with self.voiceover(
            text="Its key idea is attention, a mechanism that helps the model represent "
                 "relationships between tokens."
        ) as tr:
            self.go(tr, (1.4, [Indicate(att, color=GOLD, scale_factor=1.12),
                               self.cap("Attention: relationships between tokens", GOLD)]),
                    (0.8, []))
        self.wipe()

        # ---- C. self-attention in detail ---------------------------------
        toks2 = token_row(words, 24, -0.6)
        focus = 4
        weights = [0.35, 0.9, 0.6, 0.3, 0, 0.25, 0.8, 0.1]
        arcs = VGroup()
        for i, w in enumerate(weights):
            if i == focus:
                continue
            a = toks2[focus].get_top()
            b = toks2[i].get_top()
            h = 0.6 + 0.12 * abs(a[0] - b[0])
            arc = CubicBezier(a, a + UP * h, b + UP * h, b, stroke_color=GOLD,
                              stroke_width=2 + 9 * w, stroke_opacity=0.25 + 0.7 * w)
            arcs.add(arc)
        vecs2 = VGroup(*[feature_vec(rng, BLUE, n=3, sq=0.2).move_to(t.get_center() + DOWN * 1.15)
                         for t in toks2])
        vlab = T("context-free vectors", 18, GREY).move_to([0, -2.9, 0])
        with self.voiceover(
            text="When processing the word understand, attention gives some tokens more weight "
                 "than others. Thicker connections mean stronger relevance, and each token's "
                 "representation is updated using its context."
        ) as tr:
            self.go(tr,
                    (0.9, FadeIn(toks2, shift=UP * 0.2)),
                    (0.9, [toks2[focus][0].animate.set_stroke(GOLD, 6).set_fill(GOLD, 0.45),
                           self.cap("Focus token: “understand”", GOLD)]),
                    (2.4, LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.25)),
                    (0.5, self.cap("Thicker line = more attention weight", WHITE)),
                    (1.0, [FadeIn(vecs2, shift=UP * 0.2), FadeIn(vlab)]),
                    (1.6, [vecs2[focus].animate.set_color_by_gradient(GOLD, CYAN, MAGENTA),
                           Flash(vecs2[focus], color=GOLD, flash_radius=0.7),
                           Transform(vlab, T("updated with context", 18, GOLD, BOLD).move_to(vlab))]))
        with self.voiceover(
            text="Attention weights are a useful picture, but on their own they do not "
                 "fully explain a model's reasoning."
        ) as tr:
            self.go(tr, (1.2, Indicate(arcs, color=GOLD)),
                    (1.2, self.cap("Attention weights alone do not fully explain a model's reasoning", GOLD, 24)))
        self.wipe()

        # ---- D. LLM training pipeline ------------------------------------
        chips, arrows = flow_row(["TEXT\nDATA", "TOKENIZATION", "TRANSFORMER\nTRAINING",
                                  "TRAINED\nLANGUAGE MODEL", "TEXT\nGENERATION"],
                                 [CYAN, GOLD, MAGENTA, PURPLE, GREEN], w=2.25, h=1.3, gap=0.4,
                                 size=17, y=0.2)
        docs = VGroup(*[VGroup(
            Rectangle(width=0.45, height=0.6, stroke_color=CYAN, stroke_width=2, fill_color=PANEL, fill_opacity=1),
            Line(LEFT * 0.13, RIGHT * 0.13, color=CYAN, stroke_width=2).shift(UP * 0.1),
            Line(LEFT * 0.13, RIGHT * 0.13, color=CYAN, stroke_width=2).shift(DOWN * 0.1),
        ).move_to(chips[0].get_center() + UP * 2.0 + RIGHT * dx) for dx in (-0.7, 0, 0.7)])
        with self.voiceover(
            text="To build a large language model, text documents flow into a training pipeline: "
                 "text data, tokenization, Transformer training, and a trained language model "
                 "that can generate text."
        ) as tr:
            self.go(tr, (0.6, self.ttl("How an LLM is built", GOLD)),
                    (1.5, [FadeIn(chips[0], scale=0.85), LaggedStart(*[FadeIn(d) for d in docs], lag_ratio=0.2)]),
                    (1.0, [LaggedStart(*[d.animate.move_to(chips[0].get_center()).set_opacity(0) for d in docs],
                                       lag_ratio=0.2), Create(arrows[0]), FadeIn(chips[1], scale=0.85)]),
                    (1.0, [Create(arrows[1]), FadeIn(chips[2], scale=0.85)]),
                    (1.0, [Create(arrows[2]), FadeIn(chips[3], scale=0.85)]),
                    (1.0, [Create(arrows[3]), FadeIn(chips[4], scale=0.85)]))
        self.wipe()

        # ---- E. next-token prediction ------------------------------------
        left = T("The cat sat on the", 46, WHITE, BOLD)
        blank = Line(LEFT * 0.8, RIGHT * 0.8, color=GOLD, stroke_width=5)
        sent = VGroup(left, blank).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to([0, 2.0, 0])
        cands = [("mat", 0.52), ("floor", 0.21), ("sofa", 0.14), ("roof", 0.08), ("moon", 0.05)]
        crow = VGroup()
        for k, (w, p) in enumerate(cands):
            y = 0.8 - 0.7 * k
            lab = T(w, 26, WHITE, BOLD)
            lab.next_to([-1.5, y, 0], LEFT, buff=0)
            bar = Rectangle(width=p * 8, height=0.45, stroke_width=0, fill_color=MAGENTA,
                            fill_opacity=0.9).move_to([-1.3 + p * 4, y, 0])
            val = T(f"{int(p * 100)}%", 22, WHITE).next_to(bar, RIGHT, buff=0.2)
            crow.add(VGroup(lab, bar, val))
        with self.voiceover(
            text="Many LLMs learn during pretraining by predicting the next token. "
                 "Given the cat sat on the, the model scores possible continuations."
        ) as tr:
            self.go(tr, (1.6, Write(sent)),
                    (3.0, LaggedStart(*[AnimationGroup(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]))
                                        for r in crow], lag_ratio=0.35)),
                    (0.4, self.cap("Illustrative probabilities", GREY, 22)))
        pick = T("mat", 46, GOLD, BOLD).next_to(blank, UP, buff=0.05)
        with self.voiceover(
            text="It picks a likely one, and the sentence continues. "
                 "Exact training methods vary by model."
        ) as tr:
            self.go(tr, (1.0, [crow[0][1].animate.set_fill(GOLD, 1), *[crow[i].animate.set_opacity(0.3) for i in range(1, 5)]]),
                    (1.4, FadeIn(pick, shift=UP * 0.6)),
                    (0.8, self.cap("Pretraining: predict the next token, over and over", WHITE)))
        self.wipe()

        # ---- F. applications ---------------------------------------------
        apps = ["AI assistants", "Summarization", "Translation", "Coding assistance", "Question answering"]
        apos = [[-4.6, 0.9], [0, 0.9], [4.6, 0.9], [-2.4, -1.2], [2.4, -1.2]]
        acs = [chip(n, GOLD, w=4.0, h=1.2, size=26).move_to([p[0], p[1], 0]) for n, p in zip(apps, apos)]
        with self.voiceover(
            text="This simple skill supports applications such as AI assistants, summarization, "
                 "translation, coding assistance, and question answering."
        ) as tr:
            self.go(tr, (0.6, self.ttl("What LLMs are used for", GOLD)),
                    *[(1.0, FadeIn(c, scale=0.85)) for c in acs])
        warn = VGroup(Triangle(color=GOLD, stroke_width=6, fill_color=GOLD, fill_opacity=0.2).scale(0.9),
                      T("!", 52, GOLD, BOLD)).move_to([0, 0.7, 0])
        warn[1].move_to(warn[0].get_center() + DOWN * 0.1)
        warn_t = T("Check the output", 40, WHITE, BOLD).move_to([0, -1.5, 0])
        with self.voiceover(
            text="LLMs can be very useful, but they can also make mistakes or produce unsupported "
                 "claims, so their outputs deserve checking."
        ) as tr:
            self.go(tr, (0.8, [FadeOut(Group(*acs)), FadeOut(self._ttl)]),
                    (1.2, FadeIn(warn, scale=0.7)), (1.0, FadeIn(warn_t, shift=UP * 0.2)),
                    (0.6, Indicate(warn, color=GOLD)))
            self._ttl = None
        self.wipe()

        # ---- G. how LLMs relate to Transformers and deep learning ---------
        dl_e = Ellipse(width=8.6, height=4.0, stroke_color=MAGENTA, stroke_width=4,
                       fill_color=MAGENTA, fill_opacity=0.1).move_to([0, 0.9, 0])
        tr_e = Ellipse(width=4.6, height=2.4, stroke_color=CYAN, stroke_width=4,
                       fill_color=CYAN, fill_opacity=0.15).move_to([-0.8, 0.6, 0])
        ll_e = Ellipse(width=3.2, height=1.6, stroke_color=GOLD, stroke_width=4,
                       fill_color=GOLD, fill_opacity=0.3).move_to([0.3, 0.55, 0])
        l_dl = T("DEEP LEARNING", 24, MAGENTA, BOLD).move_to([0, 2.5, 0])
        l_tr = T("TRANSFORMERS", 20, CYAN, BOLD).move_to([-1.9, 1.35, 0])
        l_ll = T("LLMs", 26, GOLD, BOLD).move_to([0.6, 0.45, 0])
        l_ot = T("other deep\nlearning models", 16, GREY, line_spacing=0.9).move_to([2.9, 0.2, 0])
        s1 = VGroup(T("LLMs are a specialized category of deep learning models,", 26, WHITE),
                    T("often built using Transformer architectures.", 26, WHITE)
                    ).arrange(DOWN, buff=0.12).move_to([0, -1.8, 0])
        s2 = VGroup(T("Not all Transformers are LLMs,", 26, GOLD),
                    T("and not all deep learning models are Transformers.", 26, GOLD)
                    ).arrange(DOWN, buff=0.12).move_to([0, -2.9, 0])
        with self.voiceover(
            text="So remember: LLMs are a specialized category of deep learning models, "
                 "often built using Transformer architectures."
        ) as tr:
            self.go(tr, (1.0, [DrawBorderThenFill(dl_e), FadeIn(l_dl), FadeIn(l_ot)]),
                    (1.0, [DrawBorderThenFill(tr_e), FadeIn(l_tr)]),
                    (1.0, [DrawBorderThenFill(ll_e), FadeIn(l_ll)]),
                    (1.8, FadeIn(s1, shift=UP * 0.2)))
        with self.voiceover(
            text="Not all Transformers are LLMs, and not all deep learning models are Transformers."
        ) as tr:
            self.go(tr, (1.6, [FadeIn(s2, shift=UP * 0.2), Indicate(tr_e, color=CYAN, scale_factor=1.05)]),
                    (1.4, Indicate(l_ot, color=WHITE)))
        self.wipe()


# ============================================================================
# SCENE 7 - BRINGING THE BIG PICTURE TOGETHER                  (8:15 - 9:00)
# ============================================================================
class Scene7_BigPicture(DS):
    def construct(self):
        self.begin()

        # ---- the map returns, smaller, with one-line summaries ------------
        P = build_sets(0.58)
        diagram = VGroup(*P.values()).shift([-3.2, 0.2, 0])
        items_def = [
            ("ds", "l_ds", "DATA SCIENCE", "Extracts knowledge and value from data", CYAN),
            ("da", "l_da", "DATA ANALYTICS", "Reveals patterns and answers questions", BLUE),
            ("ml", "l_ml", "MACHINE LEARNING", "Learns patterns from data to predict", PURPLE),
            ("dl", "l_dl", "DEEP LEARNING", "Deep networks learn complex patterns", MAGENTA),
            ("llm", "l_llm", "LARGE LANGUAGE MODELS", "Powerful language capabilities", GOLD),
        ]
        items = VGroup()
        for k, (_, _, name, desc, col) in enumerate(items_def):
            n = T(name, 24, col, BOLD)
            d = T(desc, 19, WHITE)
            g = VGroup(n, d).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            fit(g, 5.9)
            g.move_to([0.9 + g.width / 2, 2.2 - 1.1 * k, 0])
            items.add(g)

        with self.voiceover(text="Let's bring it all together.") as tr:
            order = ["ds", "da", "ml", "dl", "llm"]
            self.go(tr, LaggedStart(*[DrawBorderThenFill(P[k]) for k in order], lag_ratio=0.3))
            self.play(LaggedStart(*[FadeIn(P[l], scale=1.2) for l in
                                    ("l_ds", "l_da", "l_ml", "l_dl", "l_llm")], lag_ratio=0.15), run_time=0.8)

        sentences = [
            "Data Science extracts knowledge and value from data.",
            "Data Analytics reveals patterns and answers questions.",
            "Machine Learning learns from those patterns to make predictions.",
            "Deep Learning models complex relationships with many-layered networks.",
            "And Large Language Models bring powerful language capabilities.",
        ]
        for k, (key, lkey, _, _, col) in enumerate(items_def):
            with self.voiceover(text=sentences[k]) as tr:
                self.go(tr, (1.2, [Indicate(P[key], color=col, scale_factor=1.05),
                                   FadeIn(items[k], shift=LEFT * 0.3)]),
                        (0.6, []))

        # ---- the connected ecosystem --------------------------------------
        centre = chip("DATA SCIENCE", CYAN, w=3.4, h=0.95, size=26).move_to([0, 0, 0])
        chart_ic = VGroup(*[Rectangle(width=0.24, height=h, stroke_width=0, fill_color=BLUE, fill_opacity=0.95)
                            for h in (0.3, 0.55, 0.45, 0.85, 1.15)]).arrange(RIGHT, buff=0.1, aligned_edge=DOWN)
        dog_ic = dog("beagle", 0.6)
        net_ic = make_net([2, 3, 3, 2], 2.0, 1.1, MAGENTA, r=0.09)
        tok_ic = VGroup(*[RoundedRectangle(corner_radius=0.08, width=w, height=0.38, stroke_color=GOLD,
                                           stroke_width=3, fill_color=GOLD, fill_opacity=0.25)
                          for w in (0.7, 0.9, 0.6)]).arrange(RIGHT, buff=0.1)
        spots = [[-4.4, 1.6], [4.4, 1.6], [-4.4, -1.5], [4.4, -1.5]]
        icons = [(chart_ic, "Sales chart  ·  Analytics", BLUE), (dog_ic, "Dog classifier  ·  ML", PURPLE),
                 (net_ic, "Neural network  ·  Deep learning", MAGENTA), (tok_ic, "Language tokens  ·  LLMs", GOLD)]
        eco = VGroup()
        links = VGroup()
        for (ic, lab, col), (x, y) in zip(icons, spots):
            ic.move_to([x, y + 0.25, 0])
            lb = fit(T(lab, 20, col, BOLD), 4.2).move_to([x, y - 0.85, 0])
            eco.add(VGroup(ic, lb))
            ln = Line(centre.get_center(), [x, y + 0.25, 0], color=col, stroke_width=3, stroke_opacity=0.6)
            ln.set_z_index(-1)
            links.add(ln)
        with self.voiceover(
            text="The sales chart, the dog classifier, the neural network, and the language tokens "
                 "all belong to one connected ecosystem."
        ) as tr:
            self.go(tr,
                    (1.0, [FadeOut(Group(diagram, items))]),
                    (0.8, FadeIn(centre, scale=0.8)),
                    (2.4, LaggedStart(*[AnimationGroup(Create(l), FadeIn(e, shift=UP * 0.2))
                                        for l, e in zip(links, eco)], lag_ratio=0.5)),
                    (1.6, [LaggedStart(*[ShowPassingFlash(l.copy().set_stroke(WHITE, 6, opacity=1), time_width=0.5)
                                         for l in links], lag_ratio=0.2)]))
        self.wipe()

        # ---- the closing statements --------------------------------------
        lines_def = [("Data is the raw material.", {"Data": CYAN}),
                     ("Analytics reveals patterns.", {"Analytics": BLUE}),
                     ("Machine learning learns from them.", {"Machine learning": PURPLE}),
                     ("Deep learning models complex relationships.", {"Deep learning": MAGENTA}),
                     ("LLMs bring powerful language capabilities into the picture.", {"LLMs": GOLD})]
        lines = VGroup(*[T(t, 30, WHITE, t2c=c) for t, c in lines_def]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        fit(lines, 12.0).move_to([0, 0, 0])
        voices = ["Data is the raw material.", "Analytics reveals patterns.",
                  "Machine learning learns from them.", "Deep learning models complex relationships.",
                  "LLMs bring powerful language capabilities into the picture."]
        for ln, v in zip(lines, voices):
            with self.voiceover(text=v) as tr:
                self.go(tr, (1.0, FadeIn(ln, shift=RIGHT * 0.4)), (0.5, []))

        # ---- final title --------------------------------------------------
        t1 = T("THIS IS THE BIG PICTURE", 58, WHITE, BOLD)
        t2 = T("OF DATA SCIENCE", 80, WHITE, BOLD)
        t2.set_color_by_gradient(CYAN, BLUE, PURPLE, MAGENTA, GOLD)
        fin = VGroup(t1, t2).arrange(DOWN, buff=0.35).move_to([0, 0, 0])
        with self.voiceover(text="This is the big picture of Data Science.") as tr:
            self.go(tr, (0.7, FadeOut(lines)), (1.0, FadeIn(t1, shift=UP * 0.2)),
                    (1.2, FadeIn(t2, scale=0.85)), (1.0, []))
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.5)
