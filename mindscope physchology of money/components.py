"""Reusable visual components: characters, money objects, icons, charts, panels, effects."""
import numpy as np
from manim import *
from theme import *


# ═════════════════════════════════════════════════════════════════════════════
# Characters
# ═════════════════════════════════════════════════════════════════════════════
class Person(VGroup):
    """Minimal geometric character with an expressive mouth and eyes."""

    MOODS = {
        "smile": (PI + 0.55, PI - 1.1),
        "big": (PI + 0.35, PI - 0.7),
        "flat": None,
        "frown": (0.55, PI - 1.1),
        "worry": (0.75, PI - 1.5),
    }

    def __init__(self, color=GOLD, name=None, mood="smile", label_color=None, **kw):
        super().__init__(**kw)
        self.color_ = color
        body_c = interpolate_color(ManimColor(color), ManimColor(DEEP), 0.18)
        self.shadow = Ellipse(width=1.5, height=0.22).set_fill(DEEP, 0.55).set_stroke(width=0)
        self.body = RoundedRectangle(width=1.12, height=1.35, corner_radius=0.56)
        self.body.set_fill(body_c, 1).set_stroke(width=0)
        self.head = Circle(radius=0.42).set_fill(color, 1).set_stroke(width=0)
        self.head.next_to(self.body, UP, buff=0.07)
        self.shadow.move_to(self.body.get_bottom()).shift(0.04 * DOWN)
        self.eyes = VGroup(Dot(radius=0.048), Dot(radius=0.048)).arrange(RIGHT, buff=0.18)
        self.eyes.set_color(DEEP).move_to(self.head).shift(0.05 * UP)
        self.mouth = self._mouth(mood)
        self.add(self.shadow, self.body, self.head, self.eyes, self.mouth)
        self.label = None
        if name:
            self.label = T(name, 26, label_color or color, weight=SEMIBOLD)
            self.label.next_to(self.shadow, DOWN, buff=0.18)
            self.add(self.label)

    def _k(self):
        return self.head.width / 0.84

    def _mouth(self, mood):
        k = self._k()
        c = self.head.get_center() + 0.13 * k * DOWN
        spec = self.MOODS[mood]
        if spec is None:
            m = Line(LEFT * 0.11, RIGHT * 0.11).move_to(c)
        else:
            start, ang = spec
            m = Arc(radius=0.14, start_angle=start, angle=ang)
            m.move_to(c + (0.03 * DOWN if mood in ("smile", "big") else 0.05 * DOWN))
        m.scale(k, about_point=c) if spec is None else m.scale(k)
        m.set_stroke(DEEP, 3.2 * max(k, 0.5))
        return m

    def mood(self, mood):
        new = self._mouth(mood)
        return Transform(self.mouth, new)

    def look(self, direction):
        k = self._k()
        return self.eyes.animate.move_to(self.head.get_center() + k * (0.05 * UP + 0.09 * normalize(direction)))

    def hop(self, height=0.25, run_time=0.5):
        return self.animate(rate_func=there_and_back, run_time=run_time).shift(height * UP)


# ═════════════════════════════════════════════════════════════════════════════
# Money objects
# ═════════════════════════════════════════════════════════════════════════════
def coin(r=0.22, color=GOLD):
    base = Circle(radius=r).set_fill(color, 1).set_stroke(GOLD_DARK, 2.5)
    ring = Circle(radius=r * 0.74).set_stroke(GOLD_DARK, 1.6).set_fill(opacity=0)
    shine = Arc(radius=r * 0.86, start_angle=PI * 0.6, angle=PI * 0.5).set_stroke(GOLD_LIGHT, 2)
    sym = Text("$", font=SANS, weight=BOLD, color=GOLD_DARK).scale_to_fit_height(r * 0.95)
    return VGroup(base, ring, shine, sym.move_to(base))


def coin_stack(n, r=0.22):
    g = VGroup()
    for i in range(n):
        disc = VGroup(
            Ellipse(width=2 * r, height=0.55 * r).set_fill(GOLD_DARK, 1).set_stroke(width=0).shift(0.06 * DOWN),
            Ellipse(width=2 * r, height=0.55 * r).set_fill(GOLD, 1).set_stroke(GOLD_DARK, 1.5),
        )
        disc.shift(i * 0.11 * UP)
        g.add(disc)
    return g


def banknote(w=1.7, label="$", color="#CDB676"):
    h = w * 0.5
    body = RoundedRectangle(width=w, height=h, corner_radius=0.06).set_fill(color, 1).set_stroke("#7C6A35", 2)
    inner = RoundedRectangle(width=w * 0.88, height=h * 0.78, corner_radius=0.04).set_stroke("#8D7A40", 1.4).set_fill(opacity=0)
    seal = Circle(radius=h * 0.27).set_stroke("#7C6A35", 1.6).set_fill("#BBA35F", 1)
    sym = Text(label, font=SANS, weight=BOLD, color="#5F5226").scale_to_fit_height(h * 0.3).move_to(seal)
    return VGroup(body, inner, seal, sym)


def cash_bundle(amount="$1,000", w=1.7):
    notes = VGroup(*[banknote(w).shift(i * 0.07 * UP + i * 0.04 * RIGHT) for i in range(4)])
    band = Rectangle(width=0.32, height=w * 0.5 + 0.04).set_fill(BLUE_DEEP, 1).set_stroke(width=0).move_to(notes[-1])
    lab = T(amount, 30, WHITE_, weight=BOLD).next_to(notes, UP, buff=0.18)
    return VGroup(notes, band, lab)


# ═════════════════════════════════════════════════════════════════════════════
# Icons (simple geometric glyphs, ~1 unit tall)
# ═════════════════════════════════════════════════════════════════════════════
def icon_shield(color=BLUE):
    pts = [[-0.5, 0.45, 0], [0, 0.6, 0], [0.5, 0.45, 0], [0.45, -0.1, 0], [0, -0.6, 0], [-0.45, -0.1, 0]]
    s = Polygon(*pts).set_fill(color, 0.9).set_stroke(WHITE_, 2.5)
    s.round_corners(0.08)
    check = VMobject().set_points_as_corners([[-0.2, 0, 0], [-0.04, -0.17, 0], [0.24, 0.17, 0]]).set_stroke(WHITE_, 5)
    return VGroup(s, check)


def icon_crown(color=GOLD):
    pts = [[-0.6, -0.35, 0], [-0.6, 0.3, 0], [-0.3, 0.0, 0], [0, 0.45, 0], [0.3, 0.0, 0], [0.6, 0.3, 0], [0.6, -0.35, 0]]
    c = Polygon(*pts).set_fill(color, 1).set_stroke(GOLD_DARK, 2.5)
    jewels = VGroup(*[Dot(p, radius=0.07, color=GOLD_LIGHT) for p in ([-0.6, 0.33, 0], [0, 0.5, 0], [0.6, 0.33, 0])])
    base = Rectangle(width=1.2, height=0.14).set_fill(GOLD_DARK, 1).set_stroke(width=0).move_to([0, -0.42, 0])
    return VGroup(c, base, jewels)


def icon_bolt(color=ORANGE):
    pts = [[0.1, 0.65, 0], [-0.35, -0.05, 0], [-0.02, -0.05, 0], [-0.15, -0.65, 0], [0.35, 0.12, 0], [0.03, 0.12, 0]]
    return Polygon(*pts).set_fill(color, 1).set_stroke(WHITE_, 2)


def icon_wings(color=WHITE_):
    """Freedom: a gull in flight."""
    b = VMobject().set_points_smoothly([[-0.8, 0.05, 0], [-0.45, 0.38, 0], [-0.12, 0.12, 0], [0, -0.12, 0],
                                         [0.12, 0.12, 0], [0.45, 0.38, 0], [0.8, 0.05, 0]])
    return b.set_stroke(color, 7)


def icon_phone(color=MUTED):
    b = RoundedRectangle(width=0.62, height=1.15, corner_radius=0.1).set_fill(NAVY_2, 1).set_stroke(color, 3)
    sc = RoundedRectangle(width=0.5, height=0.88, corner_radius=0.05).set_fill(BLUE_DEEP, 1).set_stroke(width=0)
    dot = Dot(radius=0.03, color=color).move_to(b.get_bottom() + 0.07 * UP)
    return VGroup(b, sc.shift(0.03 * UP), dot)


def icon_car(color=JORDAN_C):
    body = RoundedRectangle(width=1.6, height=0.42, corner_radius=0.14).set_fill(color, 1).set_stroke(width=0)
    cab = Polygon([-0.45, 0.2, 0], [-0.25, 0.52, 0], [0.35, 0.52, 0], [0.55, 0.2, 0]).set_fill(color, 1).set_stroke(width=0)
    win = Polygon([-0.3, 0.24, 0], [-0.17, 0.45, 0], [0.3, 0.45, 0], [0.42, 0.24, 0]).set_fill(NAVY, 0.85).set_stroke(width=0)
    wheels = VGroup(*[VGroup(Circle(0.17).set_fill(DEEP, 1).set_stroke(GREY_, 3), Dot(radius=0.05, color=GREY_)).move_to([x, -0.22, 0]) for x in (-0.5, 0.5)])
    return VGroup(cab, body, win, wheels)


def icon_house(color=MUTED):
    roof = Polygon([-0.65, 0.1, 0], [0, 0.65, 0], [0.65, 0.1, 0]).set_fill(color, 1).set_stroke(width=0)
    walls = Rectangle(width=1.0, height=0.7).set_fill(NAVY_2, 1).set_stroke(color, 3).move_to([0, -0.25, 0])
    door = Rectangle(width=0.24, height=0.38).set_fill(GOLD, 1).set_stroke(width=0).move_to([0, -0.41, 0])
    return VGroup(walls, roof, door)


def icon_watch(color=GOLD):
    strap = RoundedRectangle(width=0.32, height=1.2, corner_radius=0.1).set_fill(GREY_, 1).set_stroke(width=0)
    face = Circle(0.32).set_fill(NAVY_2, 1).set_stroke(color, 4)
    hands = VGroup(Line(ORIGIN, 0.18 * UP), Line(ORIGIN, 0.14 * RIGHT)).set_stroke(WHITE_, 3)
    return VGroup(strap, face, hands)


def icon_cart(color=MUTED):
    basket = Polygon([-0.45, 0.25, 0], [0.5, 0.25, 0], [0.38, -0.15, 0], [-0.35, -0.15, 0]).set_fill(color, 0.25).set_stroke(color, 4)
    handle = Line([-0.45, 0.25, 0], [-0.62, 0.45, 0]).set_stroke(color, 4)
    wheels = VGroup(Dot([-0.25, -0.32, 0], radius=0.07), Dot([0.28, -0.32, 0], radius=0.07)).set_color(color)
    return VGroup(basket, handle, wheels)


def icon_clock(color=WHITE_):
    c = Circle(0.5).set_stroke(color, 4).set_fill(NAVY_2, 1)
    ticks = VGroup(*[Line(0.4 * np.array([np.cos(a), np.sin(a), 0]), 0.47 * np.array([np.cos(a), np.sin(a), 0])).set_stroke(color, 3)
                     for a in np.linspace(0, TAU, 12, endpoint=False)])
    hands = VGroup(Line(ORIGIN, 0.3 * UP), Line(ORIGIN, 0.22 * RIGHT)).set_stroke(GOLD, 4)
    return VGroup(c, ticks, hands)


def icon_hourglass(color=GOLD):
    top = Polygon([-0.4, 0.55, 0], [0.4, 0.55, 0], [0.05, 0.02, 0], [-0.05, 0.02, 0]).set_stroke(WHITE_, 3).set_fill(opacity=0)
    bot = Polygon([-0.05, -0.02, 0], [0.05, -0.02, 0], [0.4, -0.55, 0], [-0.4, -0.55, 0]).set_stroke(WHITE_, 3).set_fill(opacity=0)
    sand_t = Polygon([-0.22, 0.3, 0], [0.22, 0.3, 0], [0.04, 0.05, 0], [-0.04, 0.05, 0]).set_fill(color, 1).set_stroke(width=0)
    sand_b = Polygon([-0.38, -0.53, 0], [0.38, -0.53, 0], [0.0, -0.22, 0]).set_fill(color, 1).set_stroke(width=0)
    caps = VGroup(Line([-0.5, 0.58, 0], [0.5, 0.58, 0]), Line([-0.5, -0.58, 0], [0.5, -0.58, 0])).set_stroke(WHITE_, 6)
    return VGroup(sand_t, sand_b, top, bot, caps)


def icon_lock(color=GOLD):
    body = RoundedRectangle(width=0.8, height=0.62, corner_radius=0.08).set_fill(color, 1).set_stroke(width=0).shift(0.2 * DOWN)
    shackle = Arc(radius=0.27, start_angle=0, angle=PI).set_stroke(WHITE_, 6).shift(0.12 * UP)
    legs = VGroup(Line([-0.27, 0.12, 0], [-0.27, -0.05, 0]), Line([0.27, 0.12, 0], [0.27, -0.05, 0])).set_stroke(WHITE_, 6)
    hole = Dot(radius=0.07, color=GOLD_DARK).move_to(body)
    return VGroup(shackle, legs, body, hole)


def icon_brain_net(color=GOLD, seed=3):
    """Stylised 'mind': a head outline holding a small glowing network."""
    rng = np.random.default_rng(seed)
    head = VMobject().set_points_smoothly([
        [-0.55, -0.9, 0], [-0.6, -0.2, 0], [-0.75, 0.3, 0], [-0.4, 0.85, 0], [0.25, 0.95, 0],
        [0.7, 0.55, 0], [0.75, 0.05, 0], [0.9, -0.25, 0], [0.65, -0.35, 0], [0.62, -0.7, 0], [0.3, -0.75, 0], [0.3, -0.95, 0],
    ]).set_stroke(MUTED, 4)
    pts = [np.array([rng.uniform(-0.45, 0.5), rng.uniform(-0.1, 0.7), 0]) for _ in range(9)]
    edges = VGroup()
    for i, p in enumerate(pts):
        for j in range(i + 1, len(pts)):
            if np.linalg.norm(p - pts[j]) < 0.55:
                edges.add(Line(p, pts[j]).set_stroke(color, 1.5, 0.6))
    nodes = VGroup(*[Dot(p, radius=0.045, color=color) for p in pts])
    return VGroup(head, edges, nodes)


# ═════════════════════════════════════════════════════════════════════════════
# Layout pieces
# ═════════════════════════════════════════════════════════════════════════════
class Panel(VGroup):
    def __init__(self, width=4, height=3, title=None, accent=GOLD, fill=PANEL, **kw):
        super().__init__(**kw)
        self.box = RoundedRectangle(width=width, height=height, corner_radius=0.18)
        self.box.set_fill(fill, 0.92).set_stroke(PANEL_EDGE, 1.6)
        self.add(self.box)
        self.title = None
        if title:
            self.title = kicker(title, size=18, color=accent)
            self.title.move_to(self.box.get_top() + 0.35 * DOWN)
            if self.title.width > width - 0.5:
                self.title.scale_to_fit_width(width - 0.5)
            self.add(self.title)

    def inner_center(self):
        return self.box.get_center() + (0.18 * DOWN if self.title else ORIGIN)


def pill(text, color=GOLD, size=24, text_color=DEEP, pad=0.28):
    t = T(text, size, text_color, weight=SEMIBOLD)
    r = RoundedRectangle(width=t.width + 2 * pad, height=t.height + 0.32, corner_radius=(t.height + 0.32) / 2)
    r.set_fill(color, 1).set_stroke(width=0)
    t.move_to(r)
    return VGroup(r, t)


def tag(text, color=MUTED, size=22):
    t = T(text, size, color, weight=MEDIUM)
    r = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.26, corner_radius=0.12)
    r.set_fill(NAVY_2, 0.95).set_stroke(color, 1.5)
    t.move_to(r)
    return VGroup(r, t)


def glow(mob_or_point, color=GOLD, radius=1.0, layers=10, max_opacity=0.35):
    c = mob_or_point.get_center() if isinstance(mob_or_point, Mobject) else mob_or_point
    g = VGroup()
    for i in range(layers):
        r = radius * (1 - i / layers)
        g.add(Circle(radius=r).set_fill(color, max_opacity / layers * 1.6).set_stroke(width=0).move_to(c))
    return g


class Money(VGroup):
    """Dollar counter rendered in Inter: '$' + DecimalNumber. Use .tracker to animate."""

    def __init__(self, value=0, size=48, color=WHITE_, decimals=0, prefix="$", suffix="", **kw):
        super().__init__(**kw)
        self.tracker = ValueTracker(value)
        self.size, self.color_, self.decimals = size, color, decimals
        self.pre = T(prefix, size, color, weight=BOLD) if prefix else VGroup()
        self.num = DecimalNumber(value, num_decimal_places=decimals, mob_class=InterText,
                                 font_size=size, color=color, group_with_commas=True)
        self.suf = T(suffix, size * 0.7, color, weight=SEMIBOLD) if suffix else VGroup()
        self.add(self.pre, self.num, self.suf)
        self._arrange()

        def upd(m):
            m.num.set_value(m.tracker.get_value())
            m.num.set_color(m.color_)
            m._arrange()
        self.add_updater(upd)

    def _arrange(self):
        anchor = self.pre.get_right() if len(self.pre) or isinstance(self.pre, Text) else self.num.get_left()
        if isinstance(self.pre, Text):
            self.num.next_to(self.pre, RIGHT, buff=0.06)
            self.num.align_to(self.pre, DOWN)
        if isinstance(self.suf, Text):
            self.suf.next_to(self.num, RIGHT, buff=0.1).align_to(self.num, DOWN)

    def to(self, v, **kw):
        return self.tracker.animate(**kw).set_value(v)


# ═════════════════════════════════════════════════════════════════════════════
# Charts
# ═════════════════════════════════════════════════════════════════════════════
def fmt_money(v):
    if v >= 1_000_000:
        return f"${v / 1e6:.1f}M"
    if v >= 1000:
        return f"${v / 1000:,.0f}k"
    return f"${v:,.0f}"


class Chart(VGroup):
    """Styled axes with gridlines and Inter tick labels."""

    def __init__(self, x_range, y_range, width=9, height=5, x_labels=None, y_labels=None,
                 x_title=None, y_title=None, y_fmt=fmt_money, label_size=20, grid=True, **kw):
        super().__init__(**kw)
        self.ax = Axes(x_range=x_range, y_range=y_range, x_length=width, y_length=height, tips=False,
                       axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False))
        self.add(self.ax)
        self.grid = VGroup()
        ys = y_labels if y_labels is not None else np.arange(y_range[0], y_range[1] + 1e-9, y_range[2])
        for y in ys:
            if y == y_range[0]:
                continue
            ln = DashedLine(self.ax.c2p(x_range[0], y), self.ax.c2p(x_range[1], y), dash_length=0.06,
                            dashed_ratio=0.4).set_stroke(GRID, 1.5)
            self.grid.add(ln)
        if grid:
            self.add(self.grid)
        self.ylabels = VGroup(*[T(y_fmt(y), label_size, MUTED).next_to(self.ax.c2p(x_range[0], y), LEFT, buff=0.18) for y in ys])
        xs = x_labels if x_labels is not None else np.arange(x_range[0], x_range[1] + 1e-9, x_range[2])
        self.xlabels = VGroup(*[T(f"{x:g}", label_size, MUTED).next_to(self.ax.c2p(x, y_range[0]), DOWN, buff=0.18) for x in xs])
        self.add(self.ylabels, self.xlabels)
        if x_title:
            self.x_title = T(x_title, label_size + 2, MUTED, weight=MEDIUM).next_to(self.xlabels, DOWN, buff=0.18)
            self.add(self.x_title)
        if y_title:
            self.y_title = T(y_title, label_size + 2, MUTED, weight=MEDIUM).next_to(self.ax, UP, buff=0.25).align_to(self.ylabels, LEFT)
            self.add(self.y_title)

    def c2p(self, x, y):
        return self.ax.c2p(x, y)

    def line(self, f, x_range, color=GOLD, width=5, **kw):
        return self.ax.plot(f, x_range=x_range, color=color, stroke_width=width, **kw)

    def area(self, graph, x_range, color=GOLD, opacity=0.18):
        return self.ax.get_area(graph, x_range=x_range, color=color, opacity=opacity)


def bar(height, width=0.5, color=GOLD, opacity=1):
    return Rectangle(width=width, height=max(height, 0.001)).set_fill(color, opacity).set_stroke(width=0)


# ═════════════════════════════════════════════════════════════════════════════
# Effects
# ═════════════════════════════════════════════════════════════════════════════
class Embers(VGroup):
    """Slow-drifting particles. Adds an updater; remove when done."""

    def __init__(self, n=40, width=14, height=8, color=GOLD, seed=0, speed=0.18, center=ORIGIN, **kw):
        super().__init__(**kw)
        rng = np.random.default_rng(seed)
        self.w, self.h, self.c = width, height, np.array(center)
        self.vel = []
        for _ in range(n):
            r = rng.uniform(0.012, 0.04)
            d = Dot(radius=r, color=color).set_opacity(rng.uniform(0.15, 0.6))
            d.move_to(self.c + [rng.uniform(-width / 2, width / 2), rng.uniform(-height / 2, height / 2), 0])
            self.add(d)
            self.vel.append(np.array([rng.uniform(-0.05, 0.05), rng.uniform(0.3, 1.0) * speed, 0]))

        def upd(m, dt):
            for d, v in zip(m.submobjects, m.vel):
                d.shift(v * dt)
                if d.get_y() > m.c[1] + m.h / 2:
                    d.shift((m.h) * DOWN)
        self.add_updater(upd)


def burst(center, color=GOLD, n=18, radius=1.2, seed=1):
    """Radial spark burst animation (returns AnimationGroup + mobjects to remove)."""
    rng = np.random.default_rng(seed)
    sparks = VGroup()
    anims = []
    for i in range(n):
        a = TAU * i / n + rng.uniform(-0.1, 0.1)
        d = np.array([np.cos(a), np.sin(a), 0])
        ln = Line(center + 0.15 * d, center + 0.35 * d).set_stroke(color, 3)
        sparks.add(ln)
        anims.append(ln.animate.shift(d * radius * rng.uniform(0.7, 1.1)).set_stroke(opacity=0))
    return sparks, AnimationGroup(*anims)


def ripple(center, color=GOLD, max_r=2.5, n=3):
    rings = VGroup(*[Circle(radius=0.1).set_stroke(color, 3).move_to(center) for _ in range(n)])
    anims = [Succession(Wait(i * 0.25), rings[i].animate(rate_func=rush_from).scale(max_r / 0.1).set_stroke(opacity=0)) for i in range(n)]
    return rings, AnimationGroup(*anims)


def underline(mob, color=GOLD, buff=0.1, width=3):
    return Line(mob.get_corner(DL), mob.get_corner(DR)).shift(buff * DOWN).set_stroke(color, width)


def timeline_axis(labels, width=12, color=GREY_):
    line = Line(LEFT * width / 2, RIGHT * width / 2).set_stroke(color, 2.5)
    ticks = VGroup()
    labs = VGroup()
    for i, l in enumerate(labels):
        x = -width / 2 + width * i / (len(labels) - 1)
        ticks.add(Line([x, -0.1, 0], [x, 0.1, 0]).set_stroke(color, 2.5))
        labs.add(T(l, 20, MUTED).move_to([x, -0.4, 0]))
    return VGroup(line, ticks, labs)
