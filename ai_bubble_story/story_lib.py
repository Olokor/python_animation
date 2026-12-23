"""story_lib.py - the "story world" for the explainer style: flat icons, one recurring
character (Alex), a camera that moves, props that change (an oven that cracks and rusts,
a power line, coins that flow). Navy and gold look, like the MindScope economics video.
ASCII only. No LaTeX (Text only).

SRS is the scene base: RS (narration clock, sound cues, stills switch) plus a moving camera.
    frame = self.camera.frame ; self.play(frame.animate.move_to(p).set(width=w))
"""
import numpy as np  # noqa: F401
from manim import MovingCameraScene

from rscene import *  # noqa: F401,F403

# ------------------------------------------------------------------ palette
NAVY = "#101B2D"
NPANEL = "#18263D"
NPANEL2 = "#21324D"
GOLD = "#D6B45E"
GOLD_DIM = "#8C7843"
SBLUE = "#3979B8"
SBLUE_LT = "#6FA3D8"
SWHITE = "#F1F0EB"
SMUTE = "#8593A8"
SRED = "#C8504B"
SGREEN = "#62A97E"
FIRE = "#FF9A3C"
RUST = "#8A4B2A"
STEEL = "#5C6B82"
PURPLE = "#B07AA1"


class SRS(RS, MovingCameraScene):
    """RS with a moving camera and the navy background."""

    def setup(self):
        super().setup()
        self.camera.background_color = NAVY

    def zoom(self, target, width=None, center=None):
        """Animation that moves the camera to a mobject (or point) and sets the frame width."""
        f = self.camera.frame
        p = target.get_center() if hasattr(target, "get_center") else target
        a = f.animate.move_to(p)
        if width is not None:
            a = a.set(width=width)
        return a

    def home(self):
        return self.camera.frame.animate.move_to(ORIGIN).set(width=FW)


# --------------------------------------------------------------------- text
def ST(s, size=34, color=SWHITE, weight=NORMAL, **kw):
    return Text(s, font=SANS, font_size=size, color=color, weight=weight, **kw)


def STB(s, size=34, color=SWHITE, **kw):
    return ST(s, size, color, BOLD, **kw)


def pill(s, color=GOLD, size=24, fill=NPANEL):
    t = ST(s, size, color, MEDIUM)
    box = RoundedRectangle(corner_radius=0.22, width=t.width + 0.5, height=t.height + 0.32)
    box.set_fill(fill, 1).set_stroke(color, 1.6)
    return VGroup(box, t)


def pnl(w, h, fill=NPANEL, stroke=GOLD_DIM, r=0.18, sw=1.5, op=1):
    return RoundedRectangle(corner_radius=r, width=w, height=h).set_fill(fill, op).set_stroke(stroke, sw)


def kick(s, color=GOLD):
    return ST(" ".join(s.upper()), size=20, color=color, weight=MEDIUM)


def chapter(num, title, sub):
    k = kick("question %s" % num)
    t = STB(title, 58)
    line = Line(LEFT * 1.6, RIGHT * 1.6, color=GOLD, stroke_width=2)
    s = ST(sub, 28, SMUTE)
    g = VGroup(k, t, line, s).arrange(DOWN, buff=0.28)
    return g.move_to(ORIGIN)


def bubble(text, size=26, color=SWHITE, edge=GOLD, tail="left"):
    t = ST(text, size, color, MEDIUM)
    box = RoundedRectangle(corner_radius=0.25, width=t.width + 0.6, height=t.height + 0.45).set_fill(NPANEL, 1).set_stroke(edge, 2)
    t.move_to(box)
    tri = Triangle().scale(0.12).set_fill(NPANEL, 1).set_stroke(edge, 2)
    if tail == "left":
        tri.rotate(PI).next_to(box, DOWN, buff=-0.02).shift(LEFT * (box.width / 2 - 0.4))
    else:
        tri.rotate(PI).next_to(box, DOWN, buff=-0.02).shift(RIGHT * (box.width / 2 - 0.4))
    return VGroup(box, tri, t)


# ------------------------------------------------------------------- people
def person(body=SMUTE, accent=None, scale=1.0, head=SWHITE):
    h = Circle(radius=0.2).set_fill(head, 1).set_stroke(width=0)
    b = RoundedRectangle(corner_radius=0.2, width=0.56, height=0.7).set_fill(body, 1).set_stroke(width=0)
    b.next_to(h, DOWN, buff=0.06)
    g = VGroup(b, h)
    if accent:
        sc = RoundedRectangle(corner_radius=0.05, width=0.44, height=0.1).set_fill(accent, 1).set_stroke(width=0)
        sc.move_to(b.get_top() + DOWN * 0.1)
        g.add(sc)
    return g.scale(scale)


def alex(scale=1.0):
    return person(SBLUE, GOLD, scale)


def chef_hat(p, scale=1.0):
    """Chef hat sitting on the head of person p (head is p[1])."""
    head = p[1]
    s = p.height / 1.18
    band = Rectangle(width=0.34 * s, height=0.12 * s).set_fill(SWHITE, 1).set_stroke(width=0)
    puffs = VGroup(*[Circle(radius=0.11 * s).set_fill(SWHITE, 1).set_stroke(width=0).shift(RIGHT * dx * s) for dx in (-0.11, 0.0, 0.11)])
    puffs[1].shift(UP * 0.07 * s)
    hat = VGroup(puffs, band)
    band.next_to(puffs, DOWN, buff=-0.07 * s)
    hat.move_to(head.get_top() + UP * 0.12 * s)
    return hat


def baker(color=SBLUE, accent=GOLD, scale=1.0):
    p = person(color, accent, scale)
    return VGroup(p, chef_hat(p))


def crowd(n, scale=0.55, cols=None, colors=("#8593A8", "#6B7A90", "#9AA6B8"), buff=0.12, seed=1):
    import random
    rnd = random.Random(seed)
    g = VGroup(*[person(rnd.choice(colors), scale=scale) for _ in range(n)])
    if cols:
        g.arrange_in_grid(cols=cols, buff=buff)
    else:
        g.arrange(RIGHT, buff=buff)
    return g


# ------------------------------------------------------------------- objects
def coin(r=0.3, sym="$"):
    c = Circle(radius=r).set_fill(GOLD, 1).set_stroke("#F3DB98", 2)
    inner = Circle(radius=r * 0.78).set_stroke("#A88A3C", 1.5)
    s = ST(sym, int(r * 70), "#5B4818", BOLD).move_to(c)
    return VGroup(c, inner, s)


def loaf(s=0.5):
    body = Ellipse(width=s * 1.5, height=s).set_fill("#D9A05B", 1).set_stroke("#A96F2E", 2)
    cuts = VGroup(*[Line([-s * 0.1, -s * 0.18, 0], [s * 0.1, s * 0.18, 0], color="#A96F2E", stroke_width=2).shift(RIGHT * dx * s) for dx in (-0.35, 0.0, 0.35)])
    cuts.move_to(body)
    return VGroup(body, cuts)


def chip_icon(s=1.0, color=SBLUE_LT):
    core = Square(s).set_fill(NPANEL2, 1).set_stroke(color, 3)
    inner = Square(s * 0.5).set_fill(color, 0.35).set_stroke(color, 2)
    pins = VGroup()
    for i in range(4):
        off = (i - 1.5) * s * 0.22
        for sgn in (-1, 1):
            pins.add(Line([off, sgn * s / 2, 0], [off, sgn * (s / 2 + s * 0.16), 0], color=color, stroke_width=3))
            pins.add(Line([sgn * s / 2, off, 0], [sgn * (s / 2 + s * 0.16), off, 0], color=color, stroke_width=3))
    return VGroup(pins, core, inner)


def bolt(s=0.5, color=GOLD):
    pts = [[0.1, 1, 0], [-0.45, 0.05, 0], [-0.05, 0.05, 0], [-0.2, -1, 0], [0.45, 0.1, 0], [0.05, 0.1, 0]]
    return Polygon(*[[p[0] * s * 0.5, p[1] * s * 0.5, 0] for p in pts]).set_fill(color, 1).set_stroke(width=0)


class Oven(VGroup):
    """A flat oven. .glow is the fire window, .body the shell. Use age_oven() to wear it out."""

    def __init__(self, w=2.0, shell=NPANEL2, edge=GOLD):
        super().__init__()
        h = w * 0.85
        self.w, self.h = w, h
        chim = Rectangle(width=w * 0.18, height=h * 0.3).set_fill(shell, 1).set_stroke(edge, 3)
        self.body = RoundedRectangle(corner_radius=w * 0.08, width=w, height=h).set_fill(shell, 1).set_stroke(edge, 3)
        chim.next_to(self.body, UP, buff=-0.02).shift(RIGHT * w * 0.28)
        strip = Rectangle(width=w * 0.88, height=h * 0.14).set_fill(NAVY, 0.55).set_stroke(width=0)
        strip.move_to(self.body.get_top() + DOWN * h * 0.14)
        knobs = VGroup(*[Circle(radius=w * 0.04).set_fill(edge, 1).set_stroke(width=0).move_to(strip.get_center() + RIGHT * (i - 1) * w * 0.22) for i in range(3)])
        self.door = RoundedRectangle(corner_radius=0.1, width=w * 0.7, height=h * 0.5).set_fill("#2A1A12", 1).set_stroke(SMUTE, 2)
        self.door.move_to(self.body.get_center() + DOWN * h * 0.12)
        self.glow = RoundedRectangle(corner_radius=0.07, width=w * 0.56, height=h * 0.34).set_fill(FIRE, 0.95).set_stroke(width=0).move_to(self.door)
        self.add(chim, self.body, strip, knobs, self.door, self.glow)

    def crack_lines(self):
        """Jagged cracks over the shell (not part of the group; Create() them when needed)."""
        c = self.body.get_center()
        w, h = self.w, self.h
        defs = [[(-0.38, 0.30), (-0.30, 0.18), (-0.36, 0.08), (-0.27, -0.02)],
                [(0.30, 0.34), (0.38, 0.22), (0.31, 0.12), (0.40, 0.0)],
                [(-0.10, -0.40), (-0.02, -0.32), (-0.08, -0.26), (0.02, -0.18)]]
        out = VGroup()
        for d in defs:
            m = VMobject().set_points_as_corners([c + np.array([x * w, y * h, 0]) for x, y in d]).set_stroke(SRED, 4)
            out.add(m)
        return out

    def rust_spots(self):
        c = self.body.get_center()
        w, h = self.w, self.h
        out = VGroup()
        for x, y, r in ((-0.30, 0.22, 0.09), (0.34, -0.30, 0.10), (0.1, 0.28, 0.06), (-0.36, -0.30, 0.07)):
            out.add(Circle(radius=r * w).set_fill(RUST, 0.85).set_stroke(width=0).move_to(c + np.array([x * w, y * h, 0])))
        return out


def age_oven(oven, run_time=1.5):
    """Animations that wear an oven out: fire dies, shell turns rust brown."""
    return [oven.glow.animate.set_fill("#5A3A28", 0.9), oven.body.animate.set_fill("#4A3A32").set_stroke(RUST, 3)]


# ------------------------------------------------------------------ buildings
def _rect(w, h, stroke=GOLD, fill=NPANEL):
    return Rectangle(width=w, height=h).set_fill(fill, 1).set_stroke(stroke, 2)


def bakery(s=1.0, label=True):
    b = _rect(1.7, 1.0)
    aw = VGroup(*[Polygon([0, 0, 0], [0.21, 0, 0], [0.105, -0.2, 0]).set_fill(GOLD if i % 2 else SWHITE, 1).set_stroke(width=0) for i in range(8)]).arrange(RIGHT, buff=0)
    aw.next_to(b, UP, buff=-0.02)
    roof = Rectangle(width=1.78, height=0.12).set_fill(GOLD_DIM, 1).set_stroke(width=0).next_to(aw, UP, buff=0)
    door = Rectangle(width=0.38, height=0.55).set_fill(SBLUE, 0.6).set_stroke(width=0).align_to(b, DOWN).shift(LEFT * 0.4)
    win = Rectangle(width=0.55, height=0.4).set_fill(FIRE, 0.35).set_stroke(GOLD_DIM, 1.5).move_to(b).shift(RIGHT * 0.4 + UP * 0.05)
    g = VGroup(b, aw, roof, door, win)
    if label:
        g.add(ST("BAKERY", 16, GOLD, BOLD).next_to(roof, UP, buff=0.06))
    return g.scale(s)


def bank_icon(s=1.0):
    base = _rect(1.6, 0.14)
    cols = VGroup(*[Rectangle(width=0.14, height=0.7).set_fill(NPANEL2, 1).set_stroke(GOLD, 2) for _ in range(5)]).arrange(RIGHT, buff=0.16).next_to(base, UP, buff=0)
    lint = _rect(1.6, 0.12).next_to(cols, UP, buff=0)
    ped = Polygon([-0.85, 0, 0], [0.85, 0, 0], [0, 0.4, 0]).set_fill(NPANEL, 1).set_stroke(GOLD, 2).next_to(lint, UP, buff=0)
    return VGroup(base, cols, lint, ped, ST("$", 22, GOLD, BOLD).move_to(ped).shift(DOWN * 0.04)).scale(s)


def factory_icon(s=1.0):
    b = _rect(1.8, 0.8)
    roof = VGroup(*[Polygon([0, 0, 0], [0.45, 0.4, 0], [0.45, 0, 0]).set_fill(NPANEL2, 1).set_stroke(GOLD, 2) for _ in range(4)]).arrange(RIGHT, buff=0).next_to(b, UP, buff=0)
    ch = Rectangle(width=0.22, height=0.8).set_fill(NPANEL2, 1).set_stroke(GOLD, 2).next_to(b, UP, buff=0).align_to(b, RIGHT).shift(LEFT * 0.1)
    smoke = VGroup(*[Circle(radius=r).set_fill(SMUTE, 0.4).set_stroke(width=0) for r in (0.08, 0.12, 0.16)])
    for i, c in enumerate(smoke):
        c.move_to(ch.get_top() + UP * (0.15 + 0.22 * i) + RIGHT * 0.12 * i)
    wins = VGroup(*[Square(0.22).set_fill(FIRE, 0.5).set_stroke(width=0) for _ in range(4)]).arrange(RIGHT, buff=0.25).move_to(b)
    return VGroup(ch, b, roof, smoke, wins).scale(s)


def truck(w=1.8, color=GOLD):
    box = Rectangle(width=w * 0.62, height=w * 0.36).set_fill(NPANEL2, 1).set_stroke(color, 2)
    cab = RoundedRectangle(corner_radius=0.06, width=w * 0.28, height=w * 0.26).set_fill(color, 1).set_stroke(width=0)
    cab.next_to(box, RIGHT, buff=0.04).align_to(box, DOWN)
    wheels = VGroup(*[Circle(radius=w * 0.07).set_fill("#0B1220", 1).set_stroke(SMUTE, 2) for _ in range(3)])
    for wh, x in zip(wheels, (box.get_left()[0] + w * 0.12, box.get_right()[0] - w * 0.1, cab.get_center()[0])):
        wh.move_to([x, box.get_bottom()[1], 0])
    return VGroup(box, cab, wheels)


def tower(w, h, color=GOLD, rows=None, cols=2):
    b = Rectangle(width=w, height=h).set_fill(NPANEL, 1).set_stroke(color, 2)
    rows = rows or max(2, int(h / 0.45))
    ws = VGroup(*[Square(min(w / (cols + 1), 0.18)).set_fill(color, 0.5).set_stroke(width=0) for _ in range(rows * cols)])
    ws.arrange_in_grid(rows=rows, cols=cols, buff=0.12).move_to(b)
    return VGroup(b, ws)


def pole(h=3.0):
    """Power pole. .tl and .tr are the wire attachment points."""
    post = Line([0, -h / 2, 0], [0, h / 2, 0], color="#6B4F36", stroke_width=9)
    bar = Line([-0.7, h / 2 - 0.35, 0], [0.7, h / 2 - 0.35, 0], color="#6B4F36", stroke_width=7)
    ins = VGroup(*[Circle(radius=0.07).set_fill(SMUTE, 1).set_stroke(width=0).move_to([x, h / 2 - 0.35 + 0.1, 0]) for x in (-0.6, 0.6)])
    g = VGroup(post, bar, ins)
    g.tl = np.array([-0.6, h / 2 - 0.25, 0])
    g.tr = np.array([0.6, h / 2 - 0.25, 0])
    return g


def wire(a, b, sag=0.35, color=SMUTE, w=3):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    return CubicBezier(a, a + DOWN * sag + (b - a) * 0.25, b + DOWN * sag - (b - a) * 0.25, b).set_stroke(color, w)


def clock(r=0.6, color=GOLD):
    face = Circle(radius=r).set_fill(NPANEL, 1).set_stroke(color, 3)
    ticks = VGroup(*[Line(UP * r * 0.82, UP * r * 0.95, color=SMUTE, stroke_width=2).rotate(-i * TAU / 12, about_point=ORIGIN) for i in range(12)])
    hand = Line(ORIGIN, UP * r * 0.65, color=SRED, stroke_width=4)
    hub = Dot(radius=0.05, color=color)
    g = VGroup(face, ticks, hand, hub)
    g.hand = hand
    return g


def flow(line, color=GOLD, width=7, run_time=1.2):
    return ShowPassingFlash(line.copy().set_stroke(color, width, 1), time_width=0.35, run_time=run_time)


def glow_line(a, b, color=GOLD, w=2, op=0.55):
    return Line(a, b, color=color, stroke_width=w, stroke_opacity=op)


def life_bar(width=6.0, years=6, color=GOLD):
    """A bar split into year blocks. Returns VGroup of blocks; fill them one by one to age."""
    blocks = VGroup(*[Rectangle(width=width / years, height=0.5).set_fill(NPANEL2, 1).set_stroke(NAVY, 3) for _ in range(years)]).arrange(RIGHT, buff=0)
    return blocks


# =====================================================================
# MOTION PACK (added). Nothing above was removed; these change the feel:
#   1. FadeIn is now a springy pop (scale overshoot + optional slide). Same arguments.
#   2. The camera "breathes" (slow push in and out) so held frames are never frozen.
#   3. Characters bob, oven fire flickers: the screen keeps living between beats.
# Set CA_CALM=1 to switch 2 and 3 off.
# =====================================================================
import os as _os
from manim import FadeIn as _ManimFadeIn  # noqa: F401  (kept, in case you want the old one)
from manim.utils.rate_functions import ease_out_back as _back

_CALM = _os.environ.get("CA_CALM") == "1"


class SpringIn(Animation):
    """Pop in: grows from s0 with a small overshoot, fades up, slides by -shift."""

    def __init__(self, mob, s0=0.7, shift=None, **kw):
        kw.setdefault("rate_func", linear)
        kw.setdefault("run_time", 0.6)
        self.s0 = s0
        self.off = np.array(shift if shift is not None else ORIGIN, dtype=float)
        super().__init__(mob, introducer=True, **kw)

    def begin(self):
        self.start_copy = self.mobject.copy()
        super().begin()

    def interpolate_mobject(self, alpha):
        self.mobject.become(self.start_copy)
        k = self.s0 + (1 - self.s0) * _back(alpha)
        self.mobject.scale(max(0.01, k))
        self.mobject.shift(-self.off * (1 - min(1.0, alpha * 1.4)))
        a = min(1.0, alpha * 2.5)
        if a < 1.0:
            self.mobject.fade(1 - a)


def FadeIn(*mobs, shift=None, scale=None, **kw):  # noqa: N802  (drop-in replacement)
    s0 = 0.7 if scale is None else scale
    anims = [SpringIn(m, s0=s0, shift=shift, **kw) for m in mobs]
    return anims[0] if len(anims) == 1 else AnimationGroup(*anims)


def _bob(m, amp=0.05, speed=2.2, phase=0.0):
    if _CALM:
        return m
    m._bt, m._by = phase, 0.0

    def upd(mm, dt):
        mm._bt += dt
        y = amp * np.sin(speed * mm._bt)
        mm.shift(UP * (y - mm._by))
        mm._by = y
    m.add_updater(upd)
    return m


def _flicker(glow):
    if _CALM:
        return glow
    glow._ft = 0.0

    def upd(g, dt):
        g._ft += dt
        g.set_fill(opacity=0.82 + 0.13 * np.sin(9 * g._ft) * np.sin(2.3 * g._ft))
    glow.add_updater(upd)
    return glow


# wrap the character / oven builders so every one of them is alive
import random as _rnd
_person_plain, _baker_plain, _oven_init = person, baker, Oven.__init__


def baker(color=SBLUE, accent=GOLD, scale=1.0):  # noqa: F811
    return _bob(_baker_plain(color, accent, scale), 0.05, 2.0, _rnd.random() * 6)


def alex(scale=1.0):  # noqa: F811
    return _bob(_person_plain(SBLUE, GOLD, scale), 0.05, 2.0, _rnd.random() * 6)


def crowd(n, scale=0.55, cols=None, colors=("#8593A8", "#6B7A90", "#9AA6B8"), buff=0.12, seed=1):  # noqa: F811
    rnd = _rnd.Random(seed)
    g = VGroup(*[_bob(_person_plain(rnd.choice(colors), scale=scale), 0.04, 2.6, rnd.random() * 6) for _ in range(n)])
    if cols:
        g.arrange_in_grid(cols=cols, buff=buff)
    else:
        g.arrange(RIGHT, buff=buff)
    return g


def _oven_alive(self, *a, **k):
    _oven_init(self, *a, **k)
    _flicker(self.glow)


Oven.__init__ = _oven_alive


# camera breathing, hooked into SRS.setup
_srs_setup = SRS.setup


def _setup_breathe(self):
    _srs_setup(self)
    if _CALM or not getattr(self, "BREATHE", True):
        return
    fr = self.camera.frame
    fr._t, fr._k = 0.0, 1.0

    def breathe(f, dt):
        f._t += dt
        k = 1.0 - 0.015 * (1 - np.cos(TAU * f._t / 9.0))   # 1.0 .. 0.97, 9 s cycle
        f.scale(k / f._k)
        f._k = k
    fr.add_updater(breathe)
    self.add(fr)


SRS.setup = _setup_breathe
