"""
The Art of Writing Better Code: Design Patterns from Zero
Episode 2 - Singleton & Builder (Python + Java)

One continuous scene class, so a single render command gives one final video.
Render:
  manim -qh -r 1920,1080 --fps 30 --media_dir media singleton_builder_video.py SingletonBuilderEpisode
"""
from manim import *
import numpy as np
from manim_voiceover import VoiceoverScene

from edge_tts_service import EdgeTTSService

# ---------------------------------------------------------------- style
FONT = "Arial"
MONO = "Consolas"
BG = "#0F172A"
C_CLIENT = "#3B82F6"
C_ABSTRACT = "#8B5CF6"
C_OBJECT = "#22D3EE"
C_ACTIVE = "#FACC15"
C_GOOD = "#22C55E"
C_BAD = "#EF4444"
C_TEXT = "#E5E7EB"
C_DIM = "#94A3B8"

config.background_color = BG


def make_tts():
    return EdgeTTSService(voice="en-US-GuyNeural", rate="+5%", volume="+0%")


# ---------------------------------------------------------------- helpers
def T(s, fs=24, color=C_TEXT, **kw):
    return Text(s, font=FONT, font_size=fs, color=color, **kw)


def box(label, color=C_CLIENT, w=3.0, h=0.9, fs=22):
    rect = RoundedRectangle(
        corner_radius=0.15, width=w, height=h, stroke_color=color,
        stroke_width=3, fill_color=color, fill_opacity=0.22,
    )
    txt = T(label, fs)
    if txt.width > w - 0.3:
        txt.scale_to_fit_width(w - 0.3)
    txt.move_to(rect)
    return VGroup(rect, txt)


def ball(label=None, r=0.38, color=C_OBJECT, fs=16):
    c = Circle(radius=r, stroke_color=color, stroke_width=3,
               fill_color=color, fill_opacity=0.35)
    g = VGroup(c)
    if label:
        t = T(label, fs)
        t.next_to(c, DOWN, buff=0.1)
        g.add(t)
    g.c = c
    return g


def arr(a, b, color=C_ACTIVE, dashed=False, sw=4):
    if dashed:
        line = DashedLine(a, b, color=color, stroke_width=sw, dash_length=0.12)
        line.add_tip(tip_length=0.2)
        return line
    return Arrow(a, b, buff=0, color=color, stroke_width=sw,
                 max_tip_length_to_length_ratio=0.2,
                 max_stroke_width_to_length_ratio=8)


def bullets(items, fs=20, color=C_TEXT, dot=C_ACTIVE, gap=0.22):
    rows = VGroup()
    for s in items:
        rows.add(VGroup(Dot(radius=0.07, color=dot), T(s, fs, color)).arrange(RIGHT, buff=0.2))
    rows.arrange(DOWN, aligned_edge=LEFT, buff=gap)
    return rows


def edge_pt(m, target):
    """Point where the straight line from box m (VGroup of rect+text) toward
    target leaves the rectangle, so connector lines never cross box text."""
    rect = m[0]
    c = rect.get_center()
    d = np.array(target, dtype=float) - c
    d[2] = 0
    if abs(d[0]) < 1e-6 and abs(d[1]) < 1e-6:
        return c
    tx = (rect.width / 2) / abs(d[0]) if abs(d[0]) > 1e-6 else 1e9
    ty = (rect.height / 2) / abs(d[1]) if abs(d[1]) > 1e-6 else 1e9
    return c + d * min(tx, ty)


def edge_line(a, b, color=C_DIM, sw=3):
    pa = edge_pt(a, b[0].get_center())
    pb = edge_pt(b, a[0].get_center())
    return Line(pa, pb, color=color, stroke_width=sw)


def label_stack(stack, names, fs=15, color=C_DIM, off=0.5, step=0.3):
    """Evenly spaced labels beside a burger stack (bottom to top), each with a
    thin leader line. Avoids the overlap thin layers cause with next_to."""
    cy = stack.get_center()[1]
    xr = stack.get_right()[0]
    out = []
    n = len(names)
    for i, nm in enumerate(names):
        y = cy + (i - (n - 1) / 2) * step
        t = T(nm, fs, color)
        t.move_to([xr + off + 0.15 + t.width / 2, y, 0])
        src = np.array([xr, stack[i].get_center()[1], 0])
        ln = Line(src, [xr + off + 0.08, y, 0], color=C_DIM, stroke_width=1.5)
        out.append(VGroup(ln, t))
    return out


BURGER = {
    "bun_bottom": ("#D99A3D", 0.34), "patty": ("#7A4A2B", 0.34),
    "cheese": ("#FACC15", 0.14), "lettuce": ("#4ADE80", 0.18),
    "tomato": ("#EF4444", 0.18), "sauce": ("#F97316", 0.12),
    "bun_top": ("#E0A64A", 0.50),
}
FULL = ["bun_bottom", "patty", "cheese", "lettuce", "tomato", "sauce", "bun_top"]
FULL_NAMES = ["bottom bun", "patty", "cheese", "lettuce", "tomato", "sauce", "top bun"]


def ingredient(kind, w=2.2):
    col, h = BURGER[kind]
    if kind in ("bun_bottom", "patty", "bun_top", "tomato"):
        shape = RoundedRectangle(corner_radius=min(h / 2 - 0.01, 0.17), width=w, height=h)
    else:
        shape = Rectangle(width=w * (1.08 if kind == "lettuce" else 1.0), height=h)
    shape.set_fill(col, 1).set_stroke(BG, 1.5)
    return shape


def make_burger(kinds, w=2.2):
    return VGroup(*[ingredient(k, w) for k in kinds]).arrange(UP, buff=0.02)


def bubble(txt, w=4.0, h=0.8, fs=18):
    r = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=C_TEXT,
                         stroke_width=2, fill_opacity=0)
    t = T(txt, fs)
    return VGroup(r, t)


class CodePanel(VGroup):
    """Monospace code panel with line-by-line reveal and a moving highlight."""

    def __init__(self, code, fs=20, tag=None, staged=True, color=C_TEXT, **kw):
        super().__init__(**kw)
        cw = Text("M" * 10, font=MONO, font_size=fs).width / 10
        lh = fs / 50.0
        raw = code.strip("\n").split("\n")
        self.rows = VGroup()
        self.blank = []
        self.staged = staged
        for i, ln in enumerate(raw):
            ind = len(ln) - len(ln.lstrip(" "))
            s = ln.strip()
            sx, sy = ind * cw, -i * lh
            strut = Rectangle(width=0.01, height=lh, stroke_width=0, fill_opacity=0)
            strut.move_to([sx, sy, 0])
            if s:
                t = Text(s, font=MONO, font_size=fs, color=color)
                t.move_to([sx + t.width / 2, sy, 0])
                self.blank.append(False)
            else:
                t = Rectangle(width=0.01, height=0.01, stroke_width=0, fill_opacity=0)
                t.move_to([sx, sy, 0])
                self.blank.append(True)
            self.rows.add(VGroup(strut, t))
        self.rows.move_to(ORIGIN)
        self.bg = RoundedRectangle(
            corner_radius=0.15, width=self.rows.width + 0.6, height=self.rows.height + 0.6,
            fill_color="#0B1220", fill_opacity=1, stroke_color=C_DIM, stroke_width=2,
        )
        self.bg.move_to(self.rows)
        self.hl = Rectangle(width=self.bg.width - 0.3, height=lh, stroke_width=0,
                            fill_color=C_ACTIVE, fill_opacity=0)
        self.hl.move_to([self.bg.get_center()[0], self.rows[0][0].get_center()[1], 0])
        self.add(self.bg, self.hl, self.rows)
        if tag:
            self.tag = T(tag, 16, C_DIM)
            self.tag.next_to(self.bg, UP, buff=0.08, aligned_edge=LEFT)
            self.add(self.tag)
        if staged:
            for k, r in enumerate(self.rows):
                if not self.blank[k]:
                    r[1].set_opacity(0)

    def show(self, i, j=None):
        j = i if j is None else j
        if not self.staged:
            return []
        return [self.rows[k][1].animate.set_opacity(1)
                for k in range(i, j + 1) if not self.blank[k]]

    def focus(self, i, j=None):
        j = i if j is None else j
        yt = self.rows[i][0].get_top()[1]
        yb = self.rows[j][0].get_bottom()[1]
        tgt = Rectangle(width=self.bg.width - 0.3, height=yt - yb, stroke_width=0,
                        fill_color=C_ACTIVE, fill_opacity=0.28)
        tgt.move_to([self.bg.get_center()[0], (yt + yb) / 2, 0])
        return Transform(self.hl, tgt)

    def unfocus(self):
        tgt = self.hl.copy()
        tgt.set_fill(C_ACTIVE, 0)
        return Transform(self.hl, tgt)


# ---------------------------------------------------------------- code strings
PY_SINGLETON = '''
class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance
'''
PY_SINGLETON_USE = '''
config1 = AppConfig()
config2 = AppConfig()

print(config1 is config2)
'''
JAVA_SINGLETON = '''
public final class AppConfig {
    private static final AppConfig INSTANCE =
        new AppConfig();

    private AppConfig() {
    }

    public static AppConfig getInstance() {
        return INSTANCE;
    }
}
'''
JAVA_SINGLETON_USE = '''
AppConfig config1 = AppConfig.getInstance();
AppConfig config2 = AppConfig.getInstance();

System.out.println(config1 == config2);
'''
PY_BURGER = '''
class Burger:
    def __init__(
        self,
        bun,
        patty,
        cheese=False,
        lettuce=False,
        tomato=False,
        sauce=None
    ):
        self.bun = bun
        self.patty = patty
        self.cheese = cheese
        self.lettuce = lettuce
        self.tomato = tomato
        self.sauce = sauce
'''
PY_BUILDER_A = '''
class BurgerBuilder:
    def __init__(self):
        self.bun = "sesame"
        self.patty = "beef"
        self.cheese = False
        self.lettuce = False
        self.tomato = False
        self.sauce = None

    def add_cheese(self):
        self.cheese = True
        return self
'''
PY_BUILDER_B = '''
    def add_lettuce(self):
        self.lettuce = True
        return self

    def add_tomato(self):
        self.tomato = True
        return self

    def add_sauce(self, sauce):
        self.sauce = sauce
        return self
'''
PY_BUILDER_C = '''
    def build(self):
        return Burger(
            bun=self.bun,
            patty=self.patty,
            cheese=self.cheese,
            lettuce=self.lettuce,
            tomato=self.tomato,
            sauce=self.sauce
        )
'''
PY_BUILDER_USE = '''
burger = (
    BurgerBuilder()
    .add_cheese()
    .add_lettuce()
    .add_sauce("spicy")
    .build()
)
'''
PY_SIMPLE = '''
simple_burger = BurgerBuilder().build()
'''
JV1 = '''
public class Burger {
    private final String bun;
    private final String patty;
    private final boolean cheese;
    private final boolean lettuce;
    private final boolean tomato;
    private final String sauce;

    private Burger(Builder builder) {
        this.bun = builder.bun;
        this.patty = builder.patty;
        this.cheese = builder.cheese;
        this.lettuce = builder.lettuce;
        this.tomato = builder.tomato;
        this.sauce = builder.sauce;
    }
'''
JV2 = '''
    public static class Builder {
        private String bun = "sesame";
        private String patty = "beef";
        private boolean cheese = false;
        private boolean lettuce = false;
        private boolean tomato = false;
        private String sauce = null;
'''
JV3 = '''
        public Builder cheese(boolean value) {
            this.cheese = value;
            return this;
        }

        public Builder lettuce(boolean value) {
            this.lettuce = value;
            return this;
        }
'''
JV4 = '''
        public Builder tomato(boolean value) {
            this.tomato = value;
            return this;
        }

        public Builder sauce(String value) {
            this.sauce = value;
            return this;
        }
'''
JV5 = '''
        public Burger build() {
            return new Burger(this);
        }
    }
}
'''
JV_USE = '''
Burger burger = new Burger.Builder()
    .cheese(true)
    .lettuce(true)
    .sauce("spicy")
    .build();
'''


# ---------------------------------------------------------------- the episode
class SingletonBuilderEpisode(VoiceoverScene):

    # ---------- infrastructure
    def beat(self, text, *groups):
        """One narration block. Visual groups are spread across its real duration."""
        groups = [list(g) if isinstance(g, (list, tuple)) else [g] for g in groups]
        groups = [g for g in groups if g]
        with self.voiceover(text=text) as tr:
            d = tr.duration
            n = len(groups)
            if n == 0:
                self.wait(d)
                return
            rt = min(1.2, max(0.25, 0.7 * d / n))
            if rt * n > d:
                rt = d / n
            gap = max(0.0, (d - rt * n) / n)
            for g in groups:
                self.play(*g, run_time=rt)
                if gap > 0.02:
                    self.wait(gap)

    def ask(self, banner_text, narration, pos, pause=3.0):
        bw = min(12.0, max(4.8, 0.16 * len(banner_text) + 0.8))
        b = box(banner_text, C_ACTIVE, bw, 0.8, 22).move_to(pos)
        self.beat(narration, [FadeIn(b, scale=0.8)], [Indicate(b)])
        self.wait(pause)
        return b

    def header(self, text, color=C_TEXT):
        return T(text, 34, color).to_edge(UP, buff=0.35)

    def clear_stage(self):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)

    def put(self, p, x=3.3, y=-0.45, w=7.4, h=5.8, grow=1.5):
        """Fit a panel into the box (x, y, w, h). Shrinks if too big and
        enlarges small panels (up to `grow`) so code stays readable."""
        s = min(w / p.width, h / p.height)
        s = min(s, grow)
        p.scale(s)
        p.move_to([x, y, 0])
        return p

    def room(self, name, x, y=-1.3):
        r = Rectangle(width=3.8, height=2.7, stroke_color=C_CLIENT, stroke_width=3,
                      fill_color=C_CLIENT, fill_opacity=0.12)
        lab = T(name, 20).next_to(r.get_top(), DOWN, buff=0.15)
        g = VGroup(r, lab).move_to([x, y, 0])
        g.r = r
        return g

    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(make_tts())
        scenes = [self.s1, self.s2, self.s3, self.s4, self.s5, self.s6,
                  self.s7, self.s8, self.s9, self.s10, self.s11, self.s12]
        for i, fn in enumerate(scenes):
            fn()
            if i < len(scenes) - 1:
                self.clear_stage()
        self.wait(1.5)

    # ================================================================ SCENE 1
    def s1(self):
        hd = self.header("Episode 1 Recap: Factory Method", C_ABSTRACT)
        y = 0.6
        client = box("Client", C_CLIENT, 2.2).move_to([-5.4, y, 0])
        creator = box("Creator", C_ABSTRACT, 2.2).move_to([-2.2, y, 0])
        fm = box("factory_method()", C_ACTIVE, 3.0, fs=20).move_to([1.4, y, 0])
        prod = ball(None, 0.42).move_to([5.2, y, 0])
        plab = T("Product", 18).next_to(prod, UP, buff=0.15)
        a1 = arr(client.get_right(), creator.get_left())
        a2 = arr(creator.get_right(), fm.get_left())
        a3 = arr(fm.get_right(), prod.c.get_left())

        pts = [prod.c.get_bottom(), np.array([5.2, -1.3, 0]),
               np.array([-5.4, -1.3, 0]), client.get_bottom()]
        vis = VMobject().set_points_as_corners(pts[:3]).set_stroke(C_GOOD, 4)
        tip = arr(pts[2], pts[3], C_GOOD)
        route = VMobject().set_points_as_corners(pts)
        trav = Circle(radius=0.2, color=C_OBJECT, fill_opacity=0.6).move_to(prod.c)
        done = T("Product returned to the client", 22, C_GOOD).move_to([0, -2.1, 0])

        self.beat(
            "Welcome back to The Art of Writing Better Code. In our last episode, we learned how "
            "Factory Method separates object creation from the code that uses the object.",
            [Write(hd)], [FadeIn(client)], [GrowArrow(a1), FadeIn(creator)],
            [GrowArrow(a2), FadeIn(fm)], [GrowArrow(a3), FadeIn(prod), FadeIn(plab)],
        )
        self.beat(
            "The client asks the creator for a product. The factory method decides which one to "
            "create. And the finished product comes back to the client.",
            [FadeIn(trav)], [Create(vis), Create(tip), MoveAlongPath(trav, route)], [FadeIn(done)],
        )
        q1 = box("Need ONE shared instance?", C_ABSTRACT, 5.4, 1.0, 22).move_to([-3.4, 0.3, 0])
        q2 = box("Object needs MANY steps and options?", C_ABSTRACT, 5.8, 1.0, 20).move_to([3.5, 0.3, 0])
        diag = VGroup(client, creator, fm, prod, plab, a1, a2, a3, vis, tip, trav, done)
        self.beat(
            "But two important questions remain. What if an application needs one shared instance "
            "of a particular service? And what if creating an object requires many steps and "
            "optional settings?",
            [FadeOut(diag)], [FadeIn(q1)], [FadeIn(q2)],
        )
        title = T("SINGLETON & BUILDER", 56, C_ACTIVE, weight=BOLD).move_to([0, 2.5, 0])
        sub = T("Two Patterns. Two Real-World Problems.", 28, C_TEXT).move_to([0, 1.6, 0])
        hub = box("AnnouncementSystem", C_CLIENT, 3.6, 0.8, 18).move_to([-3.6, 0.3, 0])
        rms = VGroup(*[box("Room", C_CLIENT, 1.0, 0.6, 14).move_to([x, -1.5, 0])
                       for x in (-5.3, -3.6, -1.9)])
        links = VGroup(*[arr(hub.get_bottom(), r.get_top(), C_ACTIVE, sw=3) for r in rms])
        left = VGroup(hub, rms, links)
        right = make_burger(FULL, 1.8).move_to([3.8, -0.8, 0])
        divider = Line([0, 1.0, 0], [0, -3.3, 0], color=C_DIM)
        self.beat(
            "Today, we are tackling two more creational design patterns: Singleton and Builder.",
            [FadeOut(q1, q2, hd)], [Write(title)], [FadeIn(left), Create(divider)],
            [LaggedStart(*[FadeIn(m, shift=DOWN * 0.6) for m in right], lag_ratio=0.2)],
            [Write(sub)],
        )
        self.wait(0.5)

    # ================================================================ SCENE 2
    def s2(self):
        hd = self.header("Singleton: One Shared Instance", C_ABSTRACT)
        rooms = [self.room(n, x) for n, x in
                 (("Classroom 1", -4.3), ("Classroom 2", 0), ("Classroom 3", 4.3))]
        self.beat(
            "Imagine a school with three classrooms. Each classroom needs to broadcast "
            "announcements: fire drills, assembly times, and the occasional pizza day.",
            [Write(hd)], [FadeIn(r) for r in rooms],
        )
        balls = [ball("AnnouncementSystem", 0.38, C_OBJECT, 15).move_to(r.r.get_center()) for r in rooms]
        self.beat(
            "Now suppose every classroom decides to build its own announcement system. Room one "
            "creates one. Room two creates one. Room three creates one. Three classrooms, three "
            "separate systems.",
            [FadeIn(balls[0], scale=0.3)], [FadeIn(balls[1], scale=0.3)], [FadeIn(balls[2], scale=0.3)],
        )
        msg = T("Assembly at 9!", 20, C_ACTIVE).move_to(rooms[0].r.get_center() + UP * 0.6)
        q2 = T("...?", 28, C_BAD).move_to(rooms[1].r.get_center() + UP * 0.6)
        q3 = T("...?", 28, C_BAD).move_to(rooms[2].r.get_center() + UP * 0.6)
        self.beat(
            "Watch what happens when a teacher in room one makes an announcement. Only room one's "
            "system hears it. The other classrooms hear nothing. Three systems, three different "
            "opinions about what is going on in this school.",
            [Indicate(balls[0].c, color=C_ACTIVE), FadeIn(msg)], [FadeIn(q2), FadeIn(q3)],
        )
        note = T("3 instances = 3 separate states", 24, C_BAD).move_to([0, -3.4, 0])
        self.beat(
            "Each of these circles is an instance. An instance is simply one object created from a "
            "class. When every classroom makes its own, each instance keeps its own state and its "
            "own configuration, and nothing keeps them coordinated.",
            [Indicate(b.c) for b in balls], [FadeIn(note)],
        )
        cbox = box("SchoolAnnouncementSystem", C_CLIENT, 6.0, 1.0, 22)
        circ = ball(None, 0.3).move_to(cbox.get_left() + RIGHT * 0.6)
        central = VGroup(cbox, circ).move_to([0, 1.9, 0])
        one = T("ONE shared instance", 20, C_GOOD).move_to([5.2, 1.9, 0])
        ars = [arr(np.array([xo, 1.4, 0]), r.r.get_top(), C_ACTIVE)
               for xo, r in zip((-0.8, 0, 0.8), rooms)]
        self.beat(
            "What we really want is one shared announcement system that every classroom connects to.",
            [FadeOut(*balls, msg, q2, q3, note)], [FadeIn(central), FadeIn(one)],
            [GrowArrow(a) for a in ars],
        )
        dots = [Dot(color=C_ACTIVE, radius=0.16).move_to([0, 1.4, 0]) for _ in rooms]
        heard = [T("Heard it!", 22, C_GOOD).move_to(r.r.get_center() + DOWN * 0.2) for r in rooms]
        self.beat(
            "Now when one classroom triggers an announcement, the message travels from the single "
            "central system to all three classrooms. Everyone hears the same thing at the same time.",
            [FadeIn(*dots)],
            [d.animate.move_to(r.r.get_top() + DOWN * 0.7) for d, r in zip(dots, rooms)],
            [FadeIn(h) for h in heard],
        )
        defn = T("Singleton: one instance + one access point", 24, C_ACTIVE).move_to([0, -3.5, 0])
        self.beat(
            "This is what the Singleton pattern is designed to guarantee: a class has exactly one "
            "instance, and there is one well-known way to reach it. That is useful for services like "
            "configuration, where everybody should agree on the same settings.",
            [FadeIn(defn)], [Indicate(central)],
        )
        self.clear_stage()
        hd2 = self.header("The Fine Print", C_BAD)
        pa = RoundedRectangle(corner_radius=0.2, width=5.2, height=3.2, stroke_color=C_CLIENT,
                              stroke_width=3, fill_color=C_CLIENT, fill_opacity=0.12).move_to([-3.3, 0.3, 0])
        pb = pa.copy().move_to([3.3, 0.3, 0])
        la = T("Server A (one process)", 20).next_to(pa.get_top(), DOWN, buff=0.2)
        lb = T("Server B (one process)", 20).next_to(pb.get_top(), DOWN, buff=0.2)
        ba = ball("instance", 0.45).move_to(pa.get_center() + DOWN * 0.3)
        bb = ball("instance", 0.45).move_to(pb.get_center() + DOWN * 0.3)
        warn = T("One instance per process, not one per system", 26, C_ACTIVE).move_to([0, -2.3, 0])
        self.beat(
            "One important accuracy note. Singleton generally means one instance inside a defined "
            "application context, usually a single process. It does not automatically guarantee one "
            "instance across multiple servers, containers, or distributed systems. Each running copy "
            "of your application gets its own.",
            [Write(hd2)], [FadeIn(pa), FadeIn(la), FadeIn(ba)], [FadeIn(pb), FadeIn(lb), FadeIn(bb)],
            [FadeIn(warn)],
        )

    # ================================================================ SCENE 3
    def s3(self):
        hd = self.header("Singleton in Python", C_ABSTRACT)
        panel = self.put(CodePanel(PY_SINGLETON, 20, "Python"))
        use = self.put(CodePanel(PY_SINGLETON_USE, 20, "Python", staged=False), y=0.6)
        cls = box("class AppConfig", C_ABSTRACT, 3.6).move_to([-4.2, 2.3, 0])
        slot_t = T("_instance = None", 20, C_ACTIVE)
        slot = VGroup(RoundedRectangle(corner_radius=0.1, width=3.6, height=0.6,
                                       stroke_color=C_ACTIVE, stroke_width=2, fill_opacity=0),
                      slot_t).move_to([-4.2, 1.35, 0])
        v1 = box("config1", C_CLIENT, 1.8, 0.7, 20).move_to([-6.0, -0.9, 0])
        v2 = box("config2", C_CLIENT, 1.8, 0.7, 20).move_to([-6.0, -2.6, 0])
        obj = ball("AppConfig object", 0.5, C_OBJECT, 15).move_to([-3.0, -1.75, 0])
        a_v1 = arr(v1.get_right(), obj.c.get_left())
        a_v2 = arr(v2.get_right(), obj.c.get_left())
        a_slot = arr(slot.get_bottom(), obj.c.get_top(), C_GOOD, dashed=True)

        self.beat(
            "Let's see Singleton in Python, using something practical: application configuration. "
            "Every part of the program should read the same settings, so we want exactly one "
            "AppConfig object. Python has several ways to build a Singleton, and the best choice "
            "depends on your application. We will start with the simplest one for learning.",
            [Write(hd)], [FadeIn(panel)], [FadeIn(cls)],
        )
        self.beat(
            "First, a variable called underscore instance, set to None. This is the shared slot. "
            "It belongs to the class, and it will hold the one and only object.",
            [*panel.show(0, 1), panel.focus(1)], [FadeIn(slot)],
        )
        self.beat(
            "Next comes the dunder new method. In Python, new is the step that actually creates the "
            "object. By overriding it, we control when a new object gets made.",
            [*panel.show(3), panel.focus(3)],
        )
        self.beat(
            "Inside, we ask: is the slot still None? If so, nobody has created the object yet, so we "
            "call super dot new to create one and store it in the slot.",
            [*panel.show(4, 5), panel.focus(4, 5)],
        )
        self.beat(
            "Finally, we return the stored instance. Whether it was just created or already "
            "existed, the caller always gets the same object.",
            [*panel.show(7), panel.focus(7)],
        )
        self.beat(
            "Now let's use it. The first call finds an empty slot, so a new object is born and "
            "stored.",
            [FadeOut(panel), FadeIn(use)], [use.focus(0)], [FadeIn(v1), FadeIn(obj, scale=0.3)],
            [GrowArrow(a_v1), Transform(slot_t, T("_instance = (object)", 20, C_GOOD).move_to(slot_t)),
             Create(a_slot)],
        )
        self.beat(
            "The second call finds the slot already filled, so no new object is created. config2 "
            "simply points at the object that already exists.",
            [use.focus(1)], [FadeIn(v2)], [GrowArrow(a_v2)], [Indicate(obj.c, color=C_GOOD)],
        )
        b = self.ask("Predict: True or False?",
                     "Before we run it, make a prediction. What will this line print: True, or False?",
                     [3.7, -2.6, 0])
        out = self.put(CodePanel("True", 28, "Output", staged=False, color=C_GOOD), y=-2.6, w=2.5)
        self.beat(
            "True. The is operator checks identity: whether two names refer to the exact same "
            "object. config1 and config2 are two variables, but only one object.",
            [use.focus(3)], [FadeOut(b), FadeIn(out)], [Indicate(obj.c, color=C_GOOD)],
        )
        left = VGroup(cls, slot, v1, v2, obj, a_v1, a_v2, a_slot)
        warn = box("Teaching example only", C_BAD, 4.6, 0.8, 22).move_to([-3.8, 2.3, 0])
        bl = bullets(["Thread safety on first creation", "Subclassing behavior",
                      "__init__ runs on every call", "Often simpler: a module-level object",
                      "Or pass one shared instance in (DI)"], 18).move_to([-3.8, -0.2, 0])
        self.beat(
            "A quick but important caveat. This is a teaching example, not a complete production "
            "Singleton. Thread safety during first creation, subclassing, and how init behaves on "
            "repeated calls all need extra design decisions. In many Python programs, a simple "
            "module-level object does the job, or dependency injection passes the same instance "
            "around, with no custom Singleton class at all.",
            [FadeOut(left), FadeOut(out)], [FadeIn(warn)],
            [LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in bl], lag_ratio=0.35)],
        )

    # ================================================================ SCENE 4
    def s4(self):
        hd = self.header("Singleton in Java", C_ABSTRACT)
        panel = self.put(CodePanel(JAVA_SINGLETON, 18, "Java"))
        use = self.put(CodePanel(JAVA_SINGLETON_USE, 18, "Java", staged=False), y=0.6)
        cbox = RoundedRectangle(corner_radius=0.2, width=4.2, height=2.8, stroke_color=C_ABSTRACT,
                                stroke_width=3, fill_color=C_ABSTRACT, fill_opacity=0.18).move_to([-4.2, 1.2, 0])
        clab = T("class AppConfig", 22).next_to(cbox.get_top(), DOWN, buff=0.15)
        inst = ball("INSTANCE", 0.45, C_OBJECT, 15).move_to(cbox.get_center() + DOWN * 0.3)
        outside = box("Other classes", C_CLIENT, 3.6, 0.9, 20).move_to([-4.2, -2.4, 0])
        red = arr(np.array([-5.0, -1.95, 0]), np.array([-5.0, -0.2, 0]), C_BAD)
        red_l = T("new AppConfig()", 16, C_BAD).move_to([-5.9, -1.1, 0])
        red_x = T("X", 34, C_BAD, weight=BOLD).move_to([-5.0, -1.1, 0])
        grn = arr(np.array([-3.4, -1.95, 0]), np.array([-3.4, -0.2, 0]), C_GOOD)
        grn_l = T("getInstance()", 16, C_GOOD).move_to([-2.4, -1.1, 0])

        self.beat(
            "Java can express Singleton with two ingredients: a private constructor, and a shared "
            "static instance. Here is a straightforward version using eager initialization, which "
            "means the object is created as soon as the class is initialized.",
            [Write(hd)], [FadeIn(panel), FadeIn(cbox), FadeIn(clab)], panel.show(0, 0),
        )
        self.beat(
            "The static final field holds the single instance. Static means it belongs to the class "
            "itself, not to any particular object. Final means the reference can never be "
            "reassigned. And because this initializer runs when the class is initialized, exactly "
            "one AppConfig is created.",
            [*panel.show(1, 2), panel.focus(1, 2)], [FadeIn(inst, scale=0.3)], [Indicate(inst.c)],
        )
        self.beat(
            "Now the key part. The constructor is private. No other class can write new AppConfig. "
            "The only object that will ever exist is the one the class made for itself.",
            [*panel.show(4, 5), panel.focus(4, 5)], [FadeIn(outside)],
            [GrowArrow(red), FadeIn(red_l)], [FadeIn(red_x)],
        )
        self.beat(
            "To let other code reach the instance, we provide a public static method, getInstance, "
            "which simply returns it. This is our single, well-known access point.",
            [*panel.show(7, 10), panel.focus(7, 9)], [GrowArrow(grn), FadeIn(grn_l)],
        )
        v1 = box("config1", C_CLIENT, 1.8, 0.7, 20).move_to([-6.0, -2.4, 0])
        v2 = box("config2", C_CLIENT, 1.8, 0.7, 20).move_to([-2.4, -2.4, 0])
        g1 = arr(v1.get_top(), inst.c.get_left() + DOWN * 0.1, C_GOOD)
        g2 = arr(v2.get_top(), inst.c.get_right() + DOWN * 0.1, C_GOOD)
        self.beat(
            "Using it looks like this. Both calls to getInstance return the same object, so "
            "config1 and config2 are two references to one instance.",
            [FadeOut(panel, outside, red, red_l, red_x, grn, grn_l), FadeIn(use)],
            [FadeIn(v1), FadeIn(v2)], [GrowArrow(g1), GrowArrow(g2)],
        )
        out = self.put(CodePanel("true", 28, "Output", staged=False, color=C_GOOD), y=-2.3, w=2.5)
        self.beat(
            "In Java, the double equals operator compares object references, which is exactly what "
            "we want here: do these two variables point at the same object? Yes. The output is true.",
            [use.focus(3)], [FadeIn(out)], [Indicate(inst.c, color=C_GOOD)],
        )
        left = VGroup(cbox, clab, inst, v1, v2, g1, g2)
        chips = VGroup(box("Lazy initialization", C_ABSTRACT, 4.2, 0.8, 20),
                       box("Enum-based Singleton", C_ABSTRACT, 4.2, 0.8, 20),
                       box("DI-managed singleton", C_ABSTRACT, 4.2, 0.8, 20)).arrange(DOWN, buff=0.35)
        chips.move_to([-3.8, 0.3, 0])
        more = T("Other variants", 22, C_DIM).next_to(chips, UP, buff=0.3)
        self.beat(
            "Java's class initialization rules give us the guarantees this basic version needs, so "
            "no extra locking is required. There are other variants: lazy initialization, an "
            "enum-based Singleton, and singletons managed by a dependency injection container. We "
            "will not teach every variant today. The core idea is always the same: control "
            "construction, and expose one access point.",
            [FadeOut(left), FadeOut(out)], [FadeIn(more)],
            [LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in chips], lag_ratio=0.4)],
        )

    # ================================================================ SCENE 5
    def s5(self):
        hd = self.header("Singleton: When It Helps, When It Hurts", C_ABSTRACT)
        cards = []
        for lab, x in (("Shared app configuration", -4.5), ("DI-managed service", 0),
                       ("Shared logger", 4.5)):
            c = box(lab, C_GOOD, 3.8, 1.0, 20).move_to([x, 1.2, 0])
            ok = T("Reasonable use", 18, C_GOOD).next_to(c, DOWN, buff=0.2)
            cards.append(VGroup(c, ok))
        self.beat(
            "So when does Singleton help? Shared application configuration is a classic example. A "
            "service managed by a dependency injection container is another. And a logger is "
            "something many parts of a program legitimately share.",
            [Write(hd)], [FadeIn(c, shift=UP * 0.3) for c in cards],
        )
        center = box("GlobalService", C_BAD, 2.8, 1.0, 22).move_to([-3.3, -0.3, 0])
        names = ["UI", "Database", "Reports", "Payments", "Emails", "Tests"]
        offs = [(-2.3, 1.9), (0, 1.9), (2.3, 1.9), (-2.3, -2.5), (0, -2.5), (2.3, -2.5)]
        nodes = [box(n, C_BAD if n == "Tests" else C_CLIENT, 1.8, 0.7, 18).move_to(
            [-3.3 + dx, -0.3 + dy, 0]) for n, (dx, dy) in zip(names, offs)]
        lines = [edge_line(center, n, C_DIM, 3) for n in nodes]
        self.beat(
            "But Singleton has a dark side. When one object is reachable from everywhere, every part "
            "of the program can quietly depend on it.",
            [FadeOut(*cards)], [FadeIn(center)],
            [*[Create(l) for l in lines], LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.2)],
        )
        bl = bullets(["Shared mutable state hides dependencies", "Global access makes tests harder",
                      "Lifecycle and concurrency need care", "Many processes means many instances"],
                     20, color=C_TEXT, dot=C_BAD).move_to([3.6, -0.3, 0])
        self.beat(
            "Shared mutable state creates hidden dependencies. Global access makes unit tests "
            "harder, because one test can leave behind state that breaks the next. Concurrency and "
            "lifecycle need real attention. And remember, multiple processes or servers still mean "
            "multiple instances.",
            [Indicate(nodes[5], color=C_BAD)], [FadeIn(bl[0])], [FadeIn(bl[1])], [FadeIn(bl[2])],
            [FadeIn(bl[3])],
        )
        self.clear_stage()
        tk = T("One instance is a design decision,\nnot a universal rule.", 44, C_ACTIVE,
               weight=BOLD).move_to([0, 0.8, 0])
        self.beat(
            "So here is the takeaway. One instance is a design decision, not a universal rule. Use "
            "Singleton only when its sharing and lifecycle guarantees are genuinely required.",
            [Write(tk)],
        )
        nxt = T("What if the problem is not how many objects we create,\n"
                "but how complicated it is to build just one?", 28, C_TEXT).move_to([0, -1.8, 0])
        self.beat(
            "But what if the problem is not how many objects we create, but how complicated it is "
            "to build just one?",
            [FadeIn(nxt, shift=UP * 0.3)],
        )

    # ================================================================ SCENE 6
    def s6(self):
        hd = self.header("Builder: The Customized Burger", C_ABSTRACT)
        cust = ball("Customer", 0.42, C_CLIENT, 16).move_to([-5.2, 0.2, 0])
        b1 = bubble("Cheese and spicy sauce, please!", 5.0).move_to([-2.0, 1.9, 0])
        counter = Rectangle(width=10, height=0.18, stroke_width=0, fill_color=C_DIM,
                            fill_opacity=0.6).move_to([0.5, -3.1, 0])
        plate = Ellipse(width=2.9, height=0.3, color=C_TEXT, fill_opacity=0.25).move_to([0.5, -2.8, 0])
        self.beat(
            "Let's switch to a very different problem. A customer walks up to a burger counter and "
            "asks for a customized burger.",
            [Write(hd)], [FadeIn(cust)], [FadeIn(b1)], [FadeIn(counter), FadeIn(plate)],
        )
        stack = make_burger(FULL, 2.2).move_to([0.5, -1.9, 0])
        labs = label_stack(stack, FULL_NAMES, 16, C_DIM, 0.5, 0.3)
        self.beat(
            "The kitchen builds it step by step. Bottom bun. Patty. Cheese. Lettuce. Tomato. Sauce. "
            "And finally, the top bun.",
            *[[FadeIn(stack[i], shift=DOWN * 1.2), FadeIn(labs[i])] for i in range(7)],
        )
        old = VGroup(stack, *labs, cust, b1, plate)
        cx = ball("Customer 2", 0.35, C_CLIENT, 14).move_to([-3.4, 2.4, 0])
        cy = ball("Customer 3", 0.35, C_CLIENT, 14).move_to([3.4, 2.4, 0])
        bx = bubble("Just cheese\nand sauce", 3.2, 1.0).move_to([-3.4, 0.8, 0])
        by = bubble("Extra veg,\nno cheese", 3.2, 1.0).move_to([3.4, 0.8, 0])
        sx = make_burger(["bun_bottom", "patty", "cheese", "sauce", "bun_top"], 2.0).move_to([-3.4, -1.7, 0])
        sy = make_burger(["bun_bottom", "patty", "lettuce", "tomato", "lettuce", "tomato", "bun_top"],
                         2.0).move_to([3.4, -1.7, 0])
        plx = Ellipse(width=2.6, height=0.3, color=C_TEXT, fill_opacity=0.25).move_to([-3.4, -2.8, 0])
        ply = plx.copy().move_to([3.4, -2.8, 0])
        self.beat(
            "Another customer wants only cheese and sauce. Another wants extra vegetables and no "
            "cheese. Same kitchen, same process, different choices.",
            [FadeOut(old)], [FadeIn(cx), FadeIn(bx), FadeIn(plx)],
            [LaggedStart(*[FadeIn(m, shift=DOWN * 0.8) for m in sx], lag_ratio=0.3)],
            [FadeIn(cy), FadeIn(by), FadeIn(ply)],
            [LaggedStart(*[FadeIn(m, shift=DOWN * 0.8) for m in sy], lag_ratio=0.3)],
        )
        self.clear_stage()
        hd2 = self.header("Now Imagine This Order as Code", C_BAD)
        head = Text("burger = Burger(", font=MONO, font_size=30, color=C_ACTIVE).move_to([-4.6, 1.8, 0])
        args = ["True", "False", "True", "True", "False", "True", '"large"', '"spicy"']
        boxes = VGroup(*[box(a, C_CLIENT, 1.15 if a in ("True", "False") else 1.5, 0.8, 20)
                         for a in args]).arrange(RIGHT, buff=0.18).move_to([0, 0.3, 0])
        tail = Text(")", font=MONO, font_size=30, color=C_ACTIVE).move_to([boxes.get_left()[0] + 0.1, -0.9, 0])
        self.beat(
            "Now imagine this order as code. A developer who has not met Builder might write a "
            "constructor call with eight arguments, like this.",
            [Write(hd2)], [FadeIn(head)],
            [LaggedStart(*[FadeIn(b, shift=LEFT * 3) for b in boxes], lag_ratio=0.25)], [FadeIn(tail)],
        )
        qs = [T("?", 34, C_BAD).next_to(b, DOWN, buff=0.25) for b in boxes]
        self.beat(
            "True, False, True, True, False, True, large, spicy. Which one means cheese? Which one "
            "is lettuce? Is that last True a tomato, or extra sauce? Nobody can decode this order.",
            [LaggedStart(*[FadeIn(q) for q in qs], lag_ratio=0.2)],
        )
        ask = self.ask("Can you tell what every True and False means?",
                       "Pause for a second. Can you tell what every True and False means, without "
                       "checking the class definition?", [0, -2.4, 0], pause=3.0)
        tk = box("Instead of one confusing constructor call,\nbuild the object step by step.",
                 C_ACTIVE, 10.0, 1.5, 28).move_to([0, 0.6, 0])
        self.beat(
            "That confusion is exactly what the Builder pattern solves. Builder is useful when "
            "creating an object involves several optional choices, configuration steps, or a "
            "controlled construction process.",
            [FadeOut(boxes, head, tail, ask, *qs)], [FadeIn(tk, scale=0.9)],
        )
        note = T("Simple objects stay simple.", 30, C_GOOD).move_to([0, -1.6, 0])
        self.beat(
            "And to be clear, not every object needs a Builder. A simple object with two fields "
            "should stay simple.",
            [FadeIn(note, shift=UP * 0.3)],
        )

    # ================================================================ SCENE 7
    def s7(self):
        hd = self.header("Builder in Python", C_ABSTRACT)
        P1 = self.put(CodePanel(PY_BURGER, 18, "Python: the product"))
        PA = self.put(CodePanel(PY_BUILDER_A, 18, "Python: BurgerBuilder"))
        PB = self.put(CodePanel(PY_BUILDER_B, 18, "Python: BurgerBuilder, continued"))
        PC = self.put(CodePanel(PY_BUILDER_C, 18, "Python: build()"))
        PU = self.put(CodePanel(PY_BUILDER_USE, 20, "Python: usage"))
        PS = self.put(CodePanel(PY_SIMPLE, 20, "Python: a second order"))

        prod_box = box("Burger (the Product)", C_OBJECT, 4.4).move_to([-3.7, 2.3, 0])
        fields = VGroup(*[box(n, C_OBJECT, 1.9, 0.5, 16)
                          for n in ("bun", "patty", "cheese", "lettuce", "tomato", "sauce")])
        fields.arrange_in_grid(rows=3, cols=2, buff=0.2).move_to([-3.7, 0.2, 0])
        self.beat(
            "Let's build a burger in Python. First, the product. The Burger class simply stores the "
            "ingredients: a bun, a patty, and optional cheese, lettuce, tomato, and sauce. Notice "
            "this is not the Builder. It is just the thing we want to end up with.",
            [Write(hd)], [FadeIn(P1)], P1.show(0, 14), [FadeIn(prod_box)], [FadeIn(fields)],
        )
        bbox_r = RoundedRectangle(corner_radius=0.2, width=2.8, height=4.2, stroke_color=C_ABSTRACT,
                                  stroke_width=3, fill_color=C_ABSTRACT, fill_opacity=0.18)
        bbox_t = T("BurgerBuilder", 20).next_to(bbox_r.get_top(), DOWN, buff=0.15)
        bbox = VGroup(bbox_r, bbox_t).move_to([-5.3, -0.5, 0])
        cnames = ["bun: sesame", "patty: beef", "cheese", "lettuce", "sauce: spicy"]
        chips = [box(n, C_OBJECT, 2.4, 0.45, 15).move_to(
            [bbox_r.get_center()[0], bbox_r.get_top()[1] - 0.95 - 0.55 * i, 0]) for i, n in enumerate(cnames)]
        self.beat(
            "Now we introduce the Builder, a separate class. It holds the choices needed to "
            "construct a burger, starting with sensible defaults: a sesame bun, a beef patty, and "
            "nothing extra.",
            [FadeOut(P1, prod_box, fields)], [FadeIn(PA), FadeIn(bbox)], PA.show(0, 7),
            [FadeIn(chips[0], shift=LEFT * 0.3), FadeIn(chips[1], shift=LEFT * 0.3)],
        )
        loop = CurvedArrow(bbox_r.get_top() + RIGHT * 0.7, bbox_r.get_top() + LEFT * 0.7,
                           angle=TAU / 3, color=C_ACTIVE)
        loop_l = T("returns itself", 16, C_ACTIVE).next_to(loop, UP, buff=0.05)
        self.beat(
            "Each method configures one ingredient. Add cheese switches the cheese on. And pay "
            "attention to this line: return self. Every method hands back the builder itself, so we "
            "can immediately call another method on it. That is method chaining.",
            PA.show(9, 11), [PA.focus(11), Create(loop), FadeIn(loop_l)], [FadeIn(chips[2], shift=LEFT * 0.3)],
        )
        self.beat(
            "The other methods follow the same pattern: add lettuce, add tomato, and add sauce, which "
            "also takes the sauce type. Every one of them ends with return self.",
            [FadeOut(PA), FadeIn(PB)], PB.show(0, 10), [PB.focus(2)], [PB.focus(6)], [PB.focus(10)],
            [FadeIn(chips[3], shift=LEFT * 0.3), FadeIn(chips[4], shift=LEFT * 0.3)],
        )
        ph = box("Burger", C_OBJECT, 1.8, 0.8, 18).move_to([-2.0, -0.5, 0])
        bar = arr(np.array([-3.85, -0.5, 0]), np.array([-2.95, -0.5, 0]), C_GOOD)
        blab = T("build()", 16, C_GOOD).next_to(bar, UP, buff=0.05)
        self.beat(
            "Finally, build creates the finished Burger. It reads everything the builder has "
            "collected and passes it to the Burger constructor. The builder collects the choices. "
            "The burger holds the result. They have separate responsibilities.",
            [FadeOut(PB, loop, loop_l), FadeIn(PC)], PC.show(0, 8), [PC.focus(0, 8)],
            [GrowArrow(bar), FadeIn(blab), FadeIn(ph)],
        )
        stack1 = make_burger(["bun_bottom", "patty", "cheese", "lettuce", "sauce", "bun_top"], 1.8)
        stack1.move_to([-2.0, -0.5, 0])
        self.beat(
            "Now let's see it in action. We start with a fresh builder, which already has its "
            "defaults.",
            [FadeOut(PC, ph, *chips)], [FadeIn(PU)], PU.show(0, 6), [PU.focus(1)],
            [FadeIn(chips[0], shift=LEFT * 0.3), FadeIn(chips[1], shift=LEFT * 0.3)],
        )
        self.beat(
            "Add cheese. Add lettuce. Add the spicy sauce. Each call adds one more ingredient, and "
            "returns the same builder, ready for the next call.",
            [PU.focus(2), FadeIn(chips[2], shift=LEFT * 0.3)],
            [PU.focus(3), FadeIn(chips[3], shift=LEFT * 0.3)],
            [PU.focus(4), FadeIn(chips[4], shift=LEFT * 0.3)],
        )
        lab1 = T("burger", 18, C_TEXT).next_to(stack1, DOWN, buff=0.2)
        self.beat(
            "And now, build. All of the chosen ingredients snap together into the finished burger.",
            [PU.focus(5)], [ReplacementTransform(VGroup(*chips), stack1), FadeIn(lab1)],
        )
        b1g = VGroup(stack1, lab1)
        stack2 = make_burger(["bun_bottom", "patty", "bun_top"], 1.8).move_to([-2.0, -0.8, 0])
        lab2 = T("simple_burger", 18, C_TEXT).next_to(stack2, DOWN, buff=0.2)
        self.beat(
            "A second order, with no extras. Calling build on a fresh builder gives us the default "
            "burger: a sesame bun and a beef patty. Two builds, two different configurations, from "
            "the same builder class.",
            [FadeOut(PU), FadeIn(PS)], PS.show(0, 0), [FadeOut(bbox, bar, blab)],
            [b1g.animate.move_to([-5.0, -0.8, 0])], [FadeIn(stack2), FadeIn(lab2)],
        )
        note = box("Simplified for teaching", C_ACTIVE, 5.0, 0.8, 22).move_to([-3.4, 2.3, 0])
        bl = bullets(["Validate ingredient combinations", "Offer more choices",
                      "Use immutable configuration", "Return a validated object"], 20).move_to([-3.4, 0.2, 0])
        self.beat(
            "One more thing. This is a simplified teaching example. A production Builder might "
            "validate ingredient combinations, offer more choices, use immutable configuration, or "
            "return a validated object.",
            [FadeOut(b1g, stack2, lab2, PS)], [FadeIn(note)],
            [LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in bl], lag_ratio=0.35)],
        )

    # ================================================================ SCENE 8
    def s8(self):
        hd = self.header("Builder in Java", C_ABSTRACT)
        JP = [self.put(CodePanel(c, 17, t)) for c, t in (
            (JV1, "Java: Burger (the product)"), (JV2, "Java: nested Builder"),
            (JV3, "Java: cheese and lettuce"), (JV4, "Java: tomato and sauce"),
            (JV5, "Java: build()"))]
        JU = self.put(CodePanel(JV_USE, 18, "Java: usage"))
        prod_b = box("Burger (product)", C_OBJECT, 2.8, 0.8, 18).move_to([-5.5, 2.5, 0])
        bld_b = box("Burger.Builder (nested)", C_ABSTRACT, 3.4, 0.8, 18).move_to([-2.2, 2.5, 0])
        lock = T("private constructor", 16, C_BAD).next_to(prod_b, DOWN, buff=0.1)
        stack = make_burger(FULL, 2.2).move_to([-4.6, -0.7, 0])
        labs = label_stack(stack, FULL_NAMES, 15, C_DIM, 0.4, 0.3)
        stack.set_opacity(0.2)

        def lit(*idx):
            out = []
            for i in idx:
                out.append(stack[i].animate.set_opacity(1))
                out.append(labs[i].animate.set_color(C_ACTIVE))
            return out

        self.beat(
            "Java usually expresses Builder with a nested static class and method chaining. The "
            "outer class, Burger, is the product. It holds its ingredients in final fields, which "
            "means that once a Burger exists, its configuration cannot be reassigned.",
            [Write(hd)], [FadeIn(JP[0]), FadeIn(prod_b)], [*JP[0].show(0, 7), JP[0].focus(1, 6)],
            [FadeIn(stack), FadeIn(VGroup(*labs))],
        )
        self.beat(
            "Next, the constructor is private, and it takes a Builder. Nobody outside the class can "
            "create a Burger directly. The only way in is through the nested Builder.",
            [*JP[0].show(9, 14), JP[0].focus(9, 14), FadeIn(lock)], [FadeIn(bld_b)],
        )
        self.beat(
            "Inside Burger sits the nested static Builder class. Its fields mirror the product, with "
            "sensible defaults: a sesame bun, a beef patty, and nothing extra.",
            [FadeOut(JP[0]), FadeIn(JP[1])], [*JP[1].show(0, 6), JP[1].focus(1, 2)], lit(0, 1, 6),
        )
        self.beat(
            "Each configuration method stores a value and returns this. That is what makes chaining "
            "possible. Here are cheese, and lettuce.",
            [FadeOut(JP[1]), FadeIn(JP[2])], JP[2].show(0, 8),
            [JP[2].focus(0, 3)] + lit(2), [JP[2].focus(5, 8)] + lit(3),
        )
        self.beat(
            "Tomato, and sauce. Same pattern every time.",
            [FadeOut(JP[2]), FadeIn(JP[3])], JP[3].show(0, 8),
            [JP[3].focus(0, 3)] + lit(4), [JP[3].focus(5, 8)] + lit(5),
        )
        ready = T("Burger ready", 24, C_GOOD).move_to([-4.0, -2.9, 0])
        self.beat(
            "And finally, build creates the Burger by passing this builder into that private "
            "constructor. All the ingredients are in place.",
            [FadeOut(JP[3]), FadeIn(JP[4])], JP[4].show(0, 4), [JP[4].focus(0, 2)],
            [FadeIn(ready)],
        )
        self.beat(
            "Here is the usage. Create a new Burger dot Builder. Set cheese to true, lettuce to "
            "true, and the sauce to spicy. Then call build, and the finished burger is ready.",
            [FadeOut(JP[4]), FadeIn(JU)], JU.show(0, 4), [JU.focus(0)], [JU.focus(1)], [JU.focus(2)],
            [JU.focus(3)], [JU.focus(4)],
        )

    # ================================================================ SCENE 9
    def s9(self):
        hd = self.header("Python vs Java: Same Idea, Different Style", C_ABSTRACT)
        py = self.put(CodePanel("BurgerBuilder().add_cheese().build()", 20, "Python", staged=False),
                      x=-3.5, y=1.8, w=6.4, h=2.0)
        jv = self.put(CodePanel("new Burger.Builder().cheese(true).build();", 20, "Java", staged=False),
                      x=3.5, y=1.8, w=6.4, h=2.0)
        labels = ["Step-by-step configuration", "Construction separated from product",
                  "Optional settings", "Method chaining", "Returns the finished object"]
        chips = [box(s, C_GOOD, 4.0, 0.8, 18) for s in labels]
        r1 = VGroup(*chips[:3]).arrange(RIGHT, buff=0.15)
        r2 = VGroup(*chips[3:]).arrange(RIGHT, buff=0.15)
        grid = VGroup(r1, r2).arrange(DOWN, buff=0.25).move_to([0, -1.1, 0])
        self.beat(
            "Let's compare the two builders side by side. In Python, the call looks like this. In "
            "Java, like this.",
            [Write(hd)], [FadeIn(py)], [FadeIn(jv)],
        )
        self.beat(
            "Both implementations collect configuration step by step, separate construction from the "
            "final product, support optional settings, use method chaining, and return the finished "
            "object.",
            [LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in chips], lag_ratio=0.3)],
        )
        bl = bullets(["Python: compact, fewer declarations",
                      "Java: explicit types and access modifiers",
                      "Java: a nested Builder class is a common convention",
                      "Same principle: build the object step by step"], 22).move_to([0, -1.3, 0])
        self.beat(
            "The differences are about language style. Python gets by with a compact class and "
            "fewer declarations. Java uses explicit types and access modifiers, and a nested Builder "
            "class is a common convention. The underlying principle is identical. And no, not every "
            "Python Builder needs a separate class, and not every Java object should have one.",
            [FadeOut(grid)], [LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in bl], lag_ratio=0.4)],
        )

    # ================================================================ SCENE 10
    def s10(self):
        xs = (-4.6, 0, 4.6)
        heads = [box(n, C_ABSTRACT, 4.0, 0.8, 22).move_to([x, 3.0, 0])
                 for n, x in zip(("Factory Method", "Singleton", "Builder"), xs)]
        qs = [T(q, 20, C_ACTIVE).move_to([x, 1.8, 0]) for q, x in zip(
            ("Which product should\nbe created?", "How can a shared instance\nbe enforced?",
             "How can a complex object be\nconfigured step by step?"), xs)]
        # column 1: creator produces different products
        cr = box("Creator", C_ABSTRACT, 2.0, 0.7, 18).move_to([xs[0], 0.5, 0])
        p1 = ball("PdfExporter", 0.35, C_OBJECT, 14).move_to([xs[0] - 1.0, -1.9, 0])
        p2 = ball("CsvExporter", 0.35, C_OBJECT, 14).move_to([xs[0] + 1.0, -1.9, 0])
        v1 = VGroup(cr, p1, p2,
                    arr(cr.get_bottom(), p1.c.get_top()), arr(cr.get_bottom(), p2.c.get_top()))
        # column 2: many refs, one instance
        refs = [box(n, C_CLIENT, 1.2, 0.6, 14).move_to([xs[1] + dx, 0.3, 0])
                for n, dx in (("client A", -1.4), ("client B", 0), ("client C", 1.4))]
        one = ball("shared instance", 0.4, C_OBJECT, 14).move_to([xs[1], -1.9, 0])
        v2 = VGroup(*refs, one, *[arr(r.get_bottom(), one.c.get_top(), C_GOOD, sw=3) for r in refs])
        # column 3: steps into product
        steps = [box(n, C_CLIENT, 1.2, 0.6, 14).move_to([xs[2] + dx, 0.3, 0])
                 for n, dx in (("step 1", -1.4), ("step 2", 0), ("step 3", 1.4))]
        prod = ball("one product", 0.4, C_OBJECT, 14).move_to([xs[2], -1.9, 0])
        v3 = VGroup(*steps, prod, *[arr(s.get_bottom(), prod.c.get_top(), C_ACTIVE, sw=3) for s in steps])
        self.beat("Let's put the three creational patterns side by side.",
                  [FadeIn(h) for h in heads])
        self.beat(
            "Factory Method asks: which product should be created? A creator decides between "
            "different products.", [FadeIn(qs[0])], [FadeIn(v1)])
        self.beat(
            "Singleton asks: how can we make sure there is one shared instance? Many references, one "
            "object.", [FadeIn(qs[1])], [FadeIn(v2)])
        self.beat(
            "Builder asks: how can we configure a complex object step by step? Many small steps, one "
            "finished product.", [FadeIn(qs[2])], [FadeIn(v3)])
        sm = T("Same family. Different problems.", 28, C_GOOD).move_to([0, -3.4, 0])
        self.beat(
            "All three belong to the creational family, but they solve different problems.",
            [FadeIn(sm)],
        )
        self.clear_stage()
        hd = self.header("Patterns Working Together", C_ABSTRACT)
        app = box("ReportApp", C_CLIENT, 2.6, 1.0, 22).move_to([-5.4, 0, 0])
        rows = [("ExporterFactory (Factory Method)", C_ABSTRACT, 1.9),
                ("ReportBuilder (Builder)", C_ABSTRACT, 0.0),
                ("AppConfig (shared, container-managed)", C_ABSTRACT, -1.9)]
        rbs = [box(n, c, 5.4, 0.9, 20).move_to([0, y, 0]) for n, c, y in rows]
        links = [arr(app.get_right(), r.get_left(), C_ACTIVE, sw=3) for r in rbs]
        o1 = VGroup(ball("PDF", 0.3, C_OBJECT, 14).move_to([4.0, 1.9, 0]),
                    ball("CSV", 0.3, C_OBJECT, 14).move_to([5.5, 1.9, 0]))
        o2 = ball("Report", 0.3, C_OBJECT, 14).move_to([4.7, 0, 0])
        o3 = ball("settings", 0.3, C_OBJECT, 14).move_to([4.7, -1.9, 0])
        outs = [(o1, 0), (o2, 1), (o3, 2)]
        self.beat(
            "Here is how they might coexist in a reporting application. A Factory Method chooses a "
            "PDF or CSV exporter. A Builder configures a complex report. And a shared configuration "
            "service, possibly managed by the application's container, supplies settings. These "
            "patterns can coexist, but you do not need to combine all of them in every application.",
            [Write(hd)], [FadeIn(app)],
            *[[GrowArrow(links[i]), FadeIn(rbs[i]), FadeIn(o)] for o, i in outs],
        )

    # ================================================================ SCENE 11
    def s11(self):
        hd = self.header("Real-World Uses and Common Mistakes", C_ABSTRACT)
        ct = box("Singleton in practice", C_ABSTRACT, 5.6, 0.8, 22).move_to([-3.6, 2.5, 0])
        cb = box("Builder in practice", C_ABSTRACT, 5.6, 0.8, 22).move_to([3.6, 2.5, 0])
        sl = bullets(["Application-wide configuration", "A container-managed service",
                      "A shared service with a controlled lifecycle"], 20).move_to([-3.6, 0.8, 0])
        self.beat(
            "Where do you see these patterns in the real world? For Singleton: application-wide "
            "configuration, a container-managed service, or a shared service whose lifecycle is "
            "deliberately controlled.",
            [Write(hd)], [FadeIn(ct)], [LaggedStart(*[FadeIn(r) for r in sl], lag_ratio=0.4)],
        )
        di = box("DI container: one shared instance,\nno hand-written Singleton", C_GOOD,
                 5.6, 1.1, 18).move_to([-3.6, -1.2, 0])
        self.beat(
            "In fact, dependency injection containers can manage a shared lifecycle for you, so your "
            "services do not each need a hand-written Singleton.", [FadeIn(di, shift=UP * 0.3)])
        bl = bullets(["Complex API request configuration", "Report generation options",
                      "Configuration objects", "Objects with many optional fields"],
                     20).move_to([3.6, 0.5, 0])
        self.beat(
            "For Builder: complex API request configuration, report generation options, "
            "configuration objects, and any object with many optional fields.",
            [FadeIn(cb)], [LaggedStart(*[FadeIn(r) for r in bl], lag_ratio=0.4)],
        )
        self.clear_stage()
        hd2 = self.header("Common Mistakes", C_BAD)
        ms = ["Using Singleton for everything",
              "Sharing mutable state without thinking about concurrency",
              "Adding a Builder to a simple two-field object",
              "Forgetting to validate configuration before building",
              "Assuming build() makes the object immutable"]
        mb = bullets(ms, 26, color=C_TEXT, dot=C_BAD, gap=0.4).move_to([0, 0.3, 0])
        self.beat(
            "Now, the common mistakes. Using Singleton for everything. Sharing mutable state without "
            "thinking about concurrency. Adding a Builder to a two-field object that a simple "
            "constructor handles perfectly. Forgetting to validate the configuration before "
            "building. And assuming that build makes the object immutable, when your implementation "
            "might not enforce that.",
            [Write(hd2)], *[[FadeIn(r, shift=RIGHT * 0.3)] for r in mb],
        )
        rule = box("Choose the simplest design that solves the real problem.", C_ACTIVE,
                   11.0, 1.1, 30).move_to([0, -3.0, 0])
        self.beat(
            "So here is the memorable rule: choose the simplest design that solves the real problem.",
            [FadeIn(rule, scale=0.9)],
        )

    # ================================================================ SCENE 12
    def s12(self):
        hd = self.header("Recap", C_ABSTRACT)
        hs = box("Singleton", C_ABSTRACT, 4.4, 0.8, 24).move_to([-3.6, 2.5, 0])
        hb = box("Builder", C_ABSTRACT, 4.4, 0.8, 24).move_to([3.6, 2.5, 0])
        refs = [box(n, C_CLIENT, 1.3, 0.6, 14).move_to([-3.6 + dx, 0.8, 0])
                for n, dx in (("ref 1", -1.5), ("ref 2", 0), ("ref 3", 1.5))]
        one = ball("one shared instance", 0.4, C_OBJECT, 15).move_to([-3.6, -1.4, 0])
        sing = VGroup(*refs, one, *[arr(r.get_bottom(), one.c.get_top(), C_GOOD, sw=3) for r in refs])
        life = T("Deliberate lifecycle", 20, C_ACTIVE).move_to([-3.6, -3.2, 0])
        ch = [box(n, C_CLIENT, 1.3, 0.55, 14).move_to([3.6 - 1.5 + 1.5 * i, 0.8, 0])
              for i, n in enumerate(("step 1", "step 2", "step 3"))]
        empty = T("empty product", 18, C_DIM).move_to([3.6, 1.7, 0])
        fin = make_burger(["bun_bottom", "patty", "cheese", "sauce", "bun_top"], 1.6).move_to([3.6, -1.5, 0])
        bld = VGroup(*[arr(c.get_bottom(), np.array([3.6, -0.5, 0]), C_ACTIVE, sw=3) for c in ch])
        self.beat(
            "Let's recap. Singleton: one shared instance, many references, and a deliberately "
            "managed lifecycle.",
            [Write(hd)], [FadeIn(hs)], [FadeIn(sing)], [FadeIn(life)],
        )
        self.beat(
            "Builder: start with an empty product, add configuration step by step, then build the "
            "final object.",
            [FadeIn(hb)], [FadeIn(empty)], [FadeIn(c) for c in ch], [FadeIn(bld)],
            [FadeIn(fin, shift=DOWN * 0.4)],
        )
        self.clear_stage()
        hd2 = self.header("Your Challenge", C_ACTIVE)
        task = bullets(["Create a PizzaBuilder in Python and Java", "Choose size, crust, cheese, toppings",
                        "Build two different pizzas", "No confusing constructor call"],
                       22).move_to([-3.6, 0.2, 0])
        cx, cy = 4.0, -0.2
        base = Circle(radius=1.5, fill_color="#D9A441", fill_opacity=1, stroke_color="#8A5A1C", stroke_width=4).move_to([cx, cy, 0])
        sauce = Circle(radius=1.3, fill_color="#DC2626", fill_opacity=0.9, stroke_width=0).move_to([cx, cy, 0])
        cheese = Circle(radius=1.2, fill_color="#FACC15", fill_opacity=0.9, stroke_width=0).move_to([cx, cy, 0])
        tops = []
        for k in range(6):
            a = k * TAU / 6
            p = Circle(radius=0.18, fill_color="#B91C1C", fill_opacity=1, stroke_color="#7F1D1D", stroke_width=2)
            p.move_to([cx + 0.7 * np.cos(a), cy + 0.7 * np.sin(a), 0])
            tops.append(p)
        for k in range(5):
            a = TAU / 12 + k * TAU / 5
            o = Circle(radius=0.1, fill_color="#166534", fill_opacity=1, stroke_width=0)
            o.move_to([cx + 0.35 * np.cos(a), cy + 0.35 * np.sin(a), 0])
            tops.append(o)
        self.beat(
            "Now, a challenge. Create a PizzaBuilder in both Python and Java. Let users choose a "
            "size, crust, cheese, and toppings. Then build two different pizzas, without writing a "
            "confusing constructor call.",
            [Write(hd2)], [LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in task], lag_ratio=0.4)],
        )
        self.beat(
            "Here is a pizza coming together, one ingredient at a time, just like a good builder "
            "should do it.",
            [FadeIn(base, scale=0.8)], [FadeIn(sauce, scale=0.9)], [FadeIn(cheese, scale=0.9)],
            [LaggedStart(*[FadeIn(t, shift=DOWN * 1.5) for t in tops], lag_ratio=0.15)],
        )
        self.beat(
            "Singleton helps control shared instance creation. Builder helps construct complex "
            "objects clearly. In the next episode, we will move beyond creating objects and explore "
            "structural patterns such as Adapter, Decorator, and Facade.",
            [FadeOut(*self.mobjects)],
        )
        t1 = T("The Art of Writing Better Code", 46, C_ACTIVE, weight=BOLD).move_to([0, 1.4, 0])
        t2 = T("Design Patterns from Zero", 30, C_TEXT).move_to([0, 0.4, 0])
        t3 = box("Next: Episode 3 - Adapter, Decorator and Facade", C_ABSTRACT, 9.0, 1.0, 26).move_to([0, -1.4, 0])
        self.beat(
            "Thanks for watching, and I will see you in the next episode.",
            [Write(t1)], [FadeIn(t2)], [FadeIn(t3, shift=UP * 0.3)],
        )
        self.wait(2)
