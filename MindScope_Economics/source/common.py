"""Shared look, primitives and the narration-cue timing engine for MindScope."""
import json
import os
import random
from contextlib import contextmanager

import numpy as np
from manim import *

from narration import NARRATION, estimate_seconds

# ---------------------------------------------------------------- palette
BG = "#101B2D"
PANEL = "#18263D"
PANEL_2 = "#21324D"
GOLD = "#D6B45E"
GOLD_DIM = "#8C7843"
BLUE_ = "#3979B8"
BLUE_LT = "#6FA3D8"
WHITE_ = "#F1F0EB"
MUTED = "#8593A8"
RED_ = "#C8504B"
GREEN_ = "#62A97E"  # used only for profit / gains

FONT = "Inter"
config.background_color = BG

CUE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cues")


# ---------------------------------------------------------------- text
def T(s, size=34, color=WHITE_, weight=NORMAL, **kw):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def TB(s, size=34, color=WHITE_, **kw):
    return T(s, size=size, color=color, weight=BOLD, **kw)


def M(tex, size=48, color=WHITE_):
    return MathTex(tex, font_size=size, color=color)


def kicker(s, color=GOLD):
    """Small spaced uppercase label used for chapter headers."""
    return T(" ".join(s.upper()), size=20, color=color, weight=MEDIUM)


def chapter_card(num, title, subtitle):
    k = kicker(f"principle {num}")
    t = TB(title, size=58)
    s = T(subtitle, size=28, color=MUTED)
    g = VGroup(k, t, s).arrange(DOWN, buff=0.35)
    line = Line(LEFT * 1.6, RIGHT * 1.6, color=GOLD, stroke_width=2).next_to(t, DOWN, buff=0.18)
    s.next_to(line, DOWN, buff=0.3)
    return VGroup(k, t, line, s).move_to(ORIGIN)


def panel(w, h, color=PANEL, stroke=GOLD_DIM, r=0.18, sw=1.5, op=1):
    return RoundedRectangle(corner_radius=r, width=w, height=h).set_fill(color, op).set_stroke(stroke, sw)


def pill(s, color=GOLD, size=24, fill=PANEL):
    t = T(s, size=size, color=color, weight=MEDIUM)
    box = RoundedRectangle(corner_radius=0.22, width=t.width + 0.5, height=t.height + 0.32)
    box.set_fill(fill, 1).set_stroke(color, 1.6)
    return VGroup(box, t)


def tag(s, color=WHITE_, size=22):
    return T(s, size=size, color=color)


# ---------------------------------------------------------------- people
def person(body=MUTED, accent=None, scale=1.0, head=WHITE_):
    h = Circle(radius=0.2).set_fill(head, 1).set_stroke(width=0)
    b = RoundedRectangle(corner_radius=0.2, width=0.56, height=0.7).set_fill(body, 1).set_stroke(width=0)
    b.next_to(h, DOWN, buff=0.06)
    g = VGroup(b, h)
    if accent:
        sc = RoundedRectangle(corner_radius=0.05, width=0.44, height=0.1).set_fill(accent, 1).set_stroke(width=0)
        sc.move_to(b.get_top() + DOWN * 0.1)
        g.add(sc)
    return g.scale(scale)


def alex(scale=1.0, label=False):
    """Alex: blue body, gold scarf. Always the same silhouette."""
    a = person(BLUE_, GOLD, scale)
    if label:
        a.add(T("Alex", size=20 * scale, color=GOLD).next_to(a, DOWN, buff=0.1))
    return a


def maya(scale=1.0, label=False):
    m = person("#B07AA1", WHITE_, scale)
    if label:
        m.add(T("Maya", size=20 * scale, color="#D7A6C8").next_to(m, DOWN, buff=0.1))
    return m


def crowd(n, cols=None, scale=0.55, colors=(MUTED, "#6B7A90", "#9AA6B8"), buff=0.12, seed=1):
    rnd = random.Random(seed)
    g = VGroup(*[person(rnd.choice(colors), scale=scale) for _ in range(n)])
    if cols:
        g.arrange_in_grid(cols=cols, buff=buff)
    else:
        g.arrange(RIGHT, buff=buff)
    return g


# ---------------------------------------------------------------- objects
def coin(r=0.3, sym="$"):
    c = Circle(radius=r).set_fill(GOLD, 1).set_stroke("#F3DB98", 2)
    inner = Circle(radius=r * 0.78).set_stroke("#A88A3C", 1.5)
    s = T(sym, size=int(r * 70), color="#5B4818", weight=BOLD).move_to(c)
    return VGroup(c, inner, s)


def bottle(h=0.5, color=BLUE_LT):
    body = RoundedRectangle(corner_radius=0.06, width=h * 0.42, height=h * 0.78).set_fill(color, 0.85).set_stroke(WHITE_, 1)
    neck = Rectangle(width=h * 0.18, height=h * 0.2).set_fill(WHITE_, 0.9).set_stroke(width=0)
    neck.next_to(body, UP, buff=0)
    return VGroup(body, neck)


def slice_(s=0.45):
    tri = Polygon([0, s * 0.55, 0], [-s * 0.45, -s * 0.45, 0], [s * 0.45, -s * 0.45, 0])
    tri.set_fill("#E7B95A", 1).set_stroke("#B4772F", 3)
    pep = VGroup(*[Dot(p, radius=s * 0.07, color=RED_) for p in ([0, 0, 0], [-s * 0.15, -s * 0.25, 0], [s * 0.17, -s * 0.22, 0])])
    return VGroup(tri, pep)


def cup(color="#F2D65C", s=0.4):
    c = Polygon([-s * 0.4, s * 0.5, 0], [s * 0.4, s * 0.5, 0], [s * 0.3, -s * 0.5, 0], [-s * 0.3, -s * 0.5, 0])
    c.set_fill(color, 0.9).set_stroke(WHITE_, 1.5)
    return c


def car(w=1.6, color=BLUE_):
    body = RoundedRectangle(corner_radius=0.12, width=w, height=w * 0.28).set_fill(color, 1).set_stroke(width=0)
    top = Polygon([-w * 0.25, 0, 0], [-w * 0.15, w * 0.2, 0], [w * 0.18, w * 0.2, 0], [w * 0.3, 0, 0]).set_fill(color, 0.8).set_stroke(width=0)
    top.next_to(body, UP, buff=0).shift(LEFT * w * 0.03)
    win = Polygon([-w * 0.19, 0.02, 0], [-w * 0.12, w * 0.16, 0], [w * 0.15, w * 0.16, 0], [w * 0.23, 0.02, 0]).set_fill(BG, 0.7).set_stroke(width=0)
    win.move_to(top).shift(DOWN * w * 0.01)
    wheels = VGroup(*[Circle(radius=w * 0.09).set_fill("#0B1220", 1).set_stroke(MUTED, 2).move_to(body.get_bottom() + RIGHT * x * w) for x in (-0.3, 0.3)])
    return VGroup(body, top, win, wheels)


def truck(w=1.8, color=GOLD):
    box = Rectangle(width=w * 0.62, height=w * 0.36).set_fill(PANEL_2, 1).set_stroke(color, 2)
    cab = RoundedRectangle(corner_radius=0.06, width=w * 0.28, height=w * 0.26).set_fill(color, 1).set_stroke(width=0)
    cab.next_to(box, RIGHT, buff=0.04).align_to(box, DOWN)
    wheels = VGroup(*[Circle(radius=w * 0.07).set_fill("#0B1220", 1).set_stroke(MUTED, 2) for _ in range(3)])
    for wh, x in zip(wheels, (box.get_left()[0] + w * 0.12, box.get_right()[0] - w * 0.1, cab.get_center()[0])):
        wh.move_to([x, box.get_bottom()[1], 0])
    return VGroup(box, cab, wheels)


def ship(w=2.0):
    hull = Polygon([-w / 2, 0, 0], [w / 2, 0, 0], [w * 0.4, -w * 0.15, 0], [-w * 0.42, -w * 0.15, 0]).set_fill(PANEL_2, 1).set_stroke(GOLD, 2)
    cont = VGroup(*[Rectangle(width=w * 0.14, height=w * 0.09).set_fill(c, 1).set_stroke(BG, 1)
                    for c in (BLUE_, GOLD, RED_, BLUE_LT, GOLD)]).arrange(RIGHT, buff=0.02).next_to(hull, UP, buff=0).shift(LEFT * w * 0.08)
    bridge = Rectangle(width=w * 0.1, height=w * 0.16).set_fill(WHITE_, 0.9).set_stroke(width=0).next_to(hull, UP, buff=0).align_to(hull, RIGHT).shift(LEFT * w * 0.12)
    return VGroup(hull, cont, bridge)


def phone(h=2.4):
    body = RoundedRectangle(corner_radius=0.2, width=h * 0.5, height=h).set_fill("#0B1220", 1).set_stroke(GOLD, 3)
    scr = RoundedRectangle(corner_radius=0.12, width=h * 0.42, height=h * 0.82).set_fill(PANEL_2, 1).set_stroke(width=0)
    return VGroup(body, scr)


# ---------------------------------------------------------------- buildings
def _bld(w, h, stroke=GOLD, fill=PANEL):
    return Rectangle(width=w, height=h).set_fill(fill, 1).set_stroke(stroke, 2)


def windows(rect, rows, cols, color=GOLD, op=0.55):
    w, h = rect.width, rect.height
    g = VGroup(*[Square(side_length=min(w / cols, h / rows) * 0.42).set_fill(color, op).set_stroke(width=0)
                 for _ in range(rows * cols)]).arrange_in_grid(rows=rows, cols=cols, buff=min(w / cols, h / rows) * 0.38)
    return g.move_to(rect)


def building(kind, s=1.0, label=True):
    """Simple flat icon buildings. Returns VGroup with optional label underneath."""
    if kind == "supermarket":
        b = _bld(1.6, 0.9)
        aw = VGroup(*[Polygon([0, 0, 0], [0.2, 0, 0], [0.1, -0.18, 0]).set_fill(GOLD if i % 2 else RED_, 1).set_stroke(width=0) for i in range(8)]).arrange(RIGHT, buff=0)
        aw.next_to(b, UP, buff=-0.02)
        roof = Rectangle(width=1.7, height=0.12).set_fill(GOLD, 1).set_stroke(width=0).next_to(aw, UP, buff=0)
        door = Rectangle(width=0.4, height=0.5).set_fill(BLUE_, 0.6).set_stroke(width=0).align_to(b, DOWN)
        g = VGroup(b, aw, roof, door)
        name = "Supermarket"
    elif kind == "factory":
        b = _bld(1.6, 0.7)
        roof = VGroup(*[Polygon([0, 0, 0], [0.4, 0.35, 0], [0.4, 0, 0]).set_fill(PANEL_2, 1).set_stroke(GOLD, 2) for _ in range(4)]).arrange(RIGHT, buff=0).next_to(b, UP, buff=0)
        ch = Rectangle(width=0.2, height=0.7).set_fill(PANEL_2, 1).set_stroke(GOLD, 2).next_to(b, UP, buff=0).align_to(b, RIGHT).shift(LEFT * 0.1)
        smoke = VGroup(*[Circle(radius=r).set_fill(MUTED, 0.4).set_stroke(width=0) for r in (0.08, 0.12, 0.16)])
        for i, c in enumerate(smoke):
            c.move_to(ch.get_top() + UP * (0.15 + 0.22 * i) + RIGHT * 0.12 * i)
        g = VGroup(ch, b, roof, smoke, windows(b, 1, 4))
        name = "Factory"
    elif kind == "bank":
        base = _bld(1.6, 0.14)
        cols = VGroup(*[Rectangle(width=0.14, height=0.7).set_fill(PANEL_2, 1).set_stroke(GOLD, 2) for _ in range(5)]).arrange(RIGHT, buff=0.16).next_to(base, UP, buff=0)
        lint = _bld(1.6, 0.12).next_to(cols, UP, buff=0)
        ped = Polygon([-0.85, 0, 0], [0.85, 0, 0], [0, 0.4, 0]).set_fill(PANEL, 1).set_stroke(GOLD, 2).next_to(lint, UP, buff=0)
        g = VGroup(base, cols, lint, ped, T("$", 22, GOLD, weight=BOLD).move_to(ped).shift(DOWN * 0.04))
        name = "Bank"
    elif kind == "government":
        base = _bld(1.8, 0.8)
        dome = Arc(radius=0.45, start_angle=0, angle=PI).set_fill(PANEL_2, 1).set_stroke(GOLD, 2)
        dome.add(Line(dome.get_start(), dome.get_end(), stroke_width=0))
        dome.next_to(base, UP, buff=0)
        spire = Line(dome.get_top(), dome.get_top() + UP * 0.25, color=GOLD, stroke_width=3)
        cols = VGroup(*[Rectangle(width=0.1, height=0.55).set_fill(GOLD, 0.35).set_stroke(width=0) for _ in range(6)]).arrange(RIGHT, buff=0.16).move_to(base).shift(DOWN * 0.05)
        g = VGroup(base, dome, spire, cols)
        name = "Government"
    elif kind == "house":
        b = _bld(1.0, 0.7)
        roof = Polygon([-0.62, 0, 0], [0.62, 0, 0], [0, 0.5, 0]).set_fill(PANEL_2, 1).set_stroke(GOLD, 2).next_to(b, UP, buff=0)
        door = Rectangle(width=0.24, height=0.38).set_fill(GOLD, 0.6).set_stroke(width=0).align_to(b, DOWN)
        g = VGroup(b, roof, door)
        name = "Home"
    elif kind == "apartment":
        b = _bld(1.0, 1.7)
        g = VGroup(b, windows(b, 5, 3))
        name = "Apartments"
    elif kind == "fuel":
        canopy = Rectangle(width=1.6, height=0.16).set_fill(GOLD, 1).set_stroke(width=0)
        post = VGroup(*[Rectangle(width=0.08, height=0.75).set_fill(MUTED, 1).set_stroke(width=0) for _ in range(2)]).arrange(RIGHT, buff=1.1).next_to(canopy, DOWN, buff=0)
        pump = RoundedRectangle(corner_radius=0.05, width=0.3, height=0.5).set_fill(RED_, 1).set_stroke(width=0).next_to(canopy, DOWN, buff=0.25)
        g = VGroup(canopy, post, pump)
        name = "Fuel Station"
    elif kind == "port":
        water = VGroup(*[Line(LEFT * 0.8, RIGHT * 0.8, color=BLUE_, stroke_width=3).shift(DOWN * 0.12 * i) for i in range(2)])
        mast = Line(ORIGIN, UP * 1.1, color=GOLD, stroke_width=4).shift(LEFT * 0.5 + DOWN * 0.0)
        jib = Line(mast.get_top(), mast.get_top() + RIGHT * 1.1, color=GOLD, stroke_width=4)
        cable = Line(jib.get_end() + LEFT * 0.3, jib.get_end() + LEFT * 0.3 + DOWN * 0.45, color=MUTED, stroke_width=2)
        box = Rectangle(width=0.36, height=0.22).set_fill(BLUE_, 1).set_stroke(width=0).next_to(cable, DOWN, buff=0)
        g = VGroup(water, mast, jib, cable, box)
        name = "Shipping Port"
    elif kind == "farm":
        rows = VGroup(*[Line(LEFT * 0.8, RIGHT * 0.8, color=GREEN_, stroke_width=4).shift(DOWN * 0.13 * i) for i in range(4)])
        barn = _bld(0.55, 0.45, stroke=RED_).next_to(rows, UP, buff=0.05).shift(RIGHT * 0.45)
        broof = Polygon([-0.33, 0, 0], [0.33, 0, 0], [0, 0.28, 0]).set_fill(RED_, 0.8).set_stroke(width=0).next_to(barn, UP, buff=0)
        silo = RoundedRectangle(corner_radius=0.12, width=0.25, height=0.8).set_fill(PANEL_2, 1).set_stroke(GOLD, 2).next_to(rows, UP, buff=0.05).shift(LEFT * 0.35)
        g = VGroup(rows, barn, broof, silo)
        name = "Farm"
    elif kind == "restaurant":
        b = _bld(1.4, 0.85)
        sign = RoundedRectangle(corner_radius=0.08, width=1.0, height=0.28).set_fill(GOLD, 1).set_stroke(width=0).next_to(b, UP, buff=0.06)
        dome = Arc(radius=0.22, start_angle=0, angle=PI, color=BG, stroke_width=3).move_to(sign).shift(DOWN * 0.02)
        g = VGroup(b, sign, dome, windows(b, 1, 3))
        name = "Restaurant"
    elif kind == "shop":
        b = _bld(1.3, 0.85)
        aw = Rectangle(width=1.45, height=0.2).set_fill(GOLD, 1).set_stroke(width=0).next_to(b, UP, buff=0)
        g = VGroup(b, aw, Rectangle(width=0.35, height=0.45).set_fill(BLUE_, 0.6).set_stroke(width=0).align_to(b, DOWN))
        name = "Shop"
    elif kind == "hospital":
        b = _bld(1.4, 1.0)
        cross = VGroup(Rectangle(width=0.36, height=0.11), Rectangle(width=0.11, height=0.36)).set_fill(RED_, 1).set_stroke(width=0).move_to(b)
        g = VGroup(b, cross)
        name = "Hospital"
    elif kind == "school":
        b = _bld(1.5, 0.75)
        roof = Polygon([-0.85, 0, 0], [0.85, 0, 0], [0, 0.35, 0]).set_fill(PANEL_2, 1).set_stroke(GOLD, 2).next_to(b, UP, buff=0)
        bell = Circle(radius=0.08).set_fill(GOLD, 1).set_stroke(width=0).move_to(roof).shift(DOWN * 0.05)
        g = VGroup(b, roof, bell, windows(b, 1, 4))
        name = "School"
    else:
        raise ValueError(kind)
    g.scale(s)
    if label:
        name_t = T(name, size=int(20 * max(s, 0.8)), color=MUTED).next_to(g, DOWN, buff=0.12)
        g = VGroup(g, name_t)
    return g


# ---------------------------------------------------------------- graphs
def econ_axes(x_len=6.0, y_len=4.2, xl="Quantity", yl="Price", x_max=10, y_max=10):
    ax = Axes(x_range=[0, x_max, 1], y_range=[0, y_max, 1], x_length=x_len, y_length=y_len,
              axis_config={"color": MUTED, "stroke_width": 2, "include_ticks": False, "include_tip": True, "tip_length": 0.18, "tip_width": 0.18})
    xlab = T(xl, size=22, color=MUTED).next_to(ax.x_axis.get_end(), DOWN, buff=0.2).shift(LEFT * 0.5)
    ylab = T(yl, size=22, color=MUTED).next_to(ax.y_axis.get_end(), LEFT, buff=0.15)
    return VGroup(ax, xlab, ylab)


def glow_line(a, b, color=GOLD, w=2, op=0.55):
    return Line(a, b, color=color, stroke_width=w, stroke_opacity=op)


def flow_dots(path, n=3, color=GOLD, r=0.06):
    return VGroup(*[Dot(radius=r, color=color).move_to(path.get_start()) for _ in range(n)])


def pulse_along(line, color=GOLD, width=6, time_width=0.35, run_time=1.2):
    return ShowPassingFlash(line.copy().set_stroke(color, width, 1), time_width=time_width, run_time=run_time)


def counter(value, fmt="${:,.0f}", size=40, color=GOLD):
    vt = ValueTracker(value)
    m = always_redraw(lambda: T(fmt.format(vt.get_value()), size=size, color=color, weight=BOLD))
    return vt, m


def bar_chart(values, labels, colors, max_v, h=3.0, bw=0.7, buff=0.5):
    bars = VGroup()
    for v, c in zip(values, colors):
        bars.add(Rectangle(width=bw, height=max(0.01, h * v / max_v)).set_fill(c, 1).set_stroke(width=0))
    bars.arrange(RIGHT, buff=buff, aligned_edge=DOWN)
    labs = VGroup(*[T(l, size=20, color=MUTED).next_to(b, DOWN, buff=0.15) for l, b in zip(labels, bars)])
    return bars, labs


# ---------------------------------------------------------------- timing engine
class DocScene(MovingCameraScene):
    """Every narration cue gets a time slot sized from its estimated speech length.

    Use:
        with self.say():               # consumes the next cue
            self.play(...)
    On exit the scene holds until the slot is filled. Start, animation end and
    slot end are logged to cues/<key>.json for the voiceover sync script.
    """

    KEY = "s00"

    def setup(self):
        super().setup()
        self.camera.background_color = BG
        self._cue_iter = list(enumerate(NARRATION[self.KEY], start=1))
        self._ci = 0
        self._log = []

    def now(self):
        return float(self.renderer.time)

    @contextmanager
    def say(self, min_hold=0.0):
        if self._ci >= len(self._cue_iter):
            raise RuntimeError(f"{self.KEY}: more say() blocks than narration cues")
        i, (text, pause) = self._cue_iter[self._ci]
        self._ci += 1
        est = estimate_seconds(text) + pause
        t0 = self.now()
        yield est
        t_anim = self.now()
        remain = max(t0 + est - t_anim, min_hold)
        if remain > 0.02:
            self.wait(remain)
        self._log.append({"id": f"{self.KEY}_{i:02d}", "text": text, "pause": pause,
                          "start": round(t0, 4), "anim_end": round(t_anim, 4), "end": round(self.now(), 4)})

    def wait(self, duration=1.0, *args, **kwargs):
        if duration <= 1e-3:
            return
        return super().wait(duration, *args, **kwargs)

    def gap(self, t):
        """Unnarrated breathing room (transitions)."""
        self.wait(t)

    def tear_down(self):
        super().tear_down()
        if self._ci != len(self._cue_iter):
            raise RuntimeError(f"{self.KEY}: used {self._ci} cues of {len(self._cue_iter)}")
        os.makedirs(CUE_DIR, exist_ok=True)
        with open(os.path.join(CUE_DIR, f"{self.KEY}.json"), "w") as f:
            json.dump({"scene": self.KEY, "duration": round(self.now(), 4), "cues": self._log}, f, indent=1)

    # helpers
    def clear_all(self, run_time=0.8, shift=None):
        mobs = [m for m in self.mobjects]
        if not mobs:
            return
        if shift is not None:
            self.play(*[FadeOut(m, shift=shift) for m in mobs], run_time=run_time)
        else:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def reset_camera(self, run_time=0.01):
        f = self.camera.frame
        if abs(f.width - config.frame_width) > 1e-3 or np.linalg.norm(f.get_center()) > 1e-3:
            self.play(f.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=run_time)
