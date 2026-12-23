"""Episode 2 visual kit: a brighter palette on top of the MindScope style, plus
reusable number, chart and data-field helpers.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from manim import *  # noqa: F401,F403

from . import style as S

# --------------------------------------------------------------- palette ---
CYAN = "#33D6FF"      # neutral data
BLUE = "#3D7BFF"
ORANGE = "#FF8F3D"    # discoveries
YELLOW = "#FFD447"
MAGENTA = "#FF4FD8"   # comparisons, surprises
PURPLE = "#9B6BFF"
RED = "#FF4D61"       # misleading
GREEN = "#4BE3A0"
WHITE = "#F4F7FC"     # conclusions
GREY = S.INK_DIM
FAINT = S.INK_FAINT

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DIGITS = "0123456789%+−=×÷.$"


def num(text, size=96, color=WHITE, weight=HEAVY):
    return Text(text, font=S.FONT_DISPLAY, font_size=size, color=color, weight=weight)


def label(text, size=26, color=WHITE, weight=BOLD):
    return S.T(text, size, color, weight=weight)


def illus_tag(text="ILLUSTRATIVE DATA", color=GREY):
    return S.tag(text, color, 16)


def source_tag(text):
    return S.tag(text, CYAN, 16)


# ------------------------------------------------------- digit effects ---
def digit_cloud(n=60, w=14, h=8, seed=0, size=(18, 46), colors=(CYAN, ORANGE, MAGENTA, YELLOW, PURPLE, WHITE), opacity=(0.25, 0.9)):
    rng = np.random.default_rng(seed)
    g = VGroup()
    for _ in range(n):
        ch = str(rng.choice(list("0123456789%%+=×÷$")))
        t = Text(ch, font=S.FONT, font_size=int(rng.integers(*size)), color=str(rng.choice(colors)), weight=BOLD)
        t.move_to([rng.uniform(-w / 2, w / 2), rng.uniform(-h / 2, h / 2), 0]).set_opacity(rng.uniform(*opacity))
        g.add(t)
    return g


def shatter_pieces(mob, n=160, seed=0, size=14):
    """Tiny digits sampled across a mobject's outline, ready to fly apart."""
    rng = np.random.default_rng(seed)
    pts = np.concatenate([sm.points for sm in mob.family_members_with_points() if len(sm.points)], axis=0)
    idx = rng.choice(len(pts), size=min(n, len(pts)), replace=False)
    col = mob.get_color() if hasattr(mob, "get_color") else WHITE
    pieces = VGroup()
    for i in idx:
        ch = str(rng.choice(list("0123456789%")))
        pieces.add(Text(ch, font=S.FONT, font_size=size, color=col, weight=BOLD).move_to(pts[i]))
    return pieces


def scatter_anim(pieces, seed=1, dist=(2.5, 7.0), run_time=1.4):
    rng = np.random.default_rng(seed)
    anims = []
    c = pieces.get_center()
    for p in pieces:
        v = p.get_center() - c
        if np.linalg.norm(v) < 1e-3:
            v = rng.normal(0, 1, 3)
        v[2] = 0
        v = v / (np.linalg.norm(v) + 1e-9) * rng.uniform(*dist)
        anims.append(p.animate.shift(v).rotate(rng.uniform(-3, 3)).set_opacity(0))
    return LaggedStart(*anims, lag_ratio=0.002, run_time=run_time)


def tunnel_layers(k=6, seed=10):
    return [digit_cloud(40, 13, 7.5, seed=seed + i, size=(24, 64), opacity=(0.5, 1.0)).scale(0.3 + 0.12 * i) for i in range(k)]


# --------------------------------------------------------- bar chart ---
class LiveBars(VGroup):
    """Bar chart whose axis minimum is a ValueTracker, so the chart can
    physically stretch and compress while values stay correct."""

    def __init__(self, values, names, colors, lo, hi, height=4.6, bar_w=1.5, gap=1.4, unit="%", ticks=5, decimals=1, fmt=None, **kw):
        super().__init__(**kw)
        self.values, self.names, self.colors = values, names, colors
        self.lo = ValueTracker(lo)
        self.hi = hi
        self.H = height
        self.bar_w, self.gap = bar_w, gap
        self.unit = unit
        self.ticks = ticks
        self.fmt = fmt or (lambda v: f"{v:g}{unit}")
        n = len(values)
        self.W = n * bar_w + (n + 1) * gap
        self.origin = np.array([-self.W / 2, -height / 2, 0])
        self.body = always_redraw(self._draw)
        self.add(self.body)

    def y_of(self, v):
        lo = self.lo.get_value()
        return (v - lo) / (self.hi - lo) * self.H

    def _draw(self):
        o = self.origin + self.get_shift()
        lo = self.lo.get_value()
        g = VGroup()
        axis_y = Line(o, o + UP * self.H, stroke_color=GREY, stroke_width=3)
        axis_x = Line(o, o + RIGHT * self.W, stroke_color=GREY, stroke_width=3)
        g.add(axis_y, axis_x)
        for k in range(self.ticks + 1):
            v = lo + (self.hi - lo) * k / self.ticks
            y = self.H * k / self.ticks
            g.add(Line(o + UP * y, o + UP * y + RIGHT * self.W, stroke_color=S.LINE, stroke_width=1.2, stroke_opacity=0.7))
            g.add(S.T(f"{v:.1f}".rstrip("0").rstrip(".") + self.unit, 18, GREY).next_to(o + UP * y, LEFT, buff=0.15))
        for i, (v, nm, c) in enumerate(zip(self.values, self.names, self.colors)):
            x = self.gap + i * (self.bar_w + self.gap) + self.bar_w / 2
            h = max(0.01, self.y_of(v))
            bar = Rectangle(width=self.bar_w, height=h, stroke_width=0, fill_color=c, fill_opacity=0.92).move_to(o + RIGHT * x, aligned_edge=DOWN)
            g.add(bar)
            g.add(S.T(self.fmt(v), 30, WHITE, weight=BOLD).next_to(bar, UP, buff=0.12))
            g.add(S.T(nm, 20, GREY).next_to(o + RIGHT * x, DOWN, buff=0.25))
        return g

    def get_shift(self):
        return getattr(self, "_shift", np.zeros(3))

    def place(self, point):
        self._shift = np.array(point) - (self.origin + np.array([self.W / 2, self.H / 2, 0]))
        return self

    def freeze(self):
        self.body.clear_updaters()
        return self


# ------------------------------------------------------- dot fields ---
def dot_grid_image(rows, cols, path, dot_px=6, gap_px=4, color=(110, 120, 140), bg=None):
    """Large uniform dot grids as a single image (thousands of dots, one mobject)."""
    from PIL import Image, ImageDraw

    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        cell = dot_px + gap_px
        W, H = cols * cell, rows * cell
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for r in range(rows):
            for c in range(cols):
                x, y = c * cell + gap_px / 2, r * cell + gap_px / 2
                d.ellipse([x, y, x + dot_px, y + dot_px], fill=color + (255,))
        im.save(path)
    return ImageMobject(str(path))


def dot_field(n=360, w=12, h=6.2, seed=4, colors=(CYAN, BLUE, PURPLE, MAGENTA, ORANGE), r=0.05):
    rng = np.random.default_rng(seed)
    pts = np.column_stack([rng.uniform(-w / 2, w / 2, n), rng.uniform(-h / 2, h / 2, n), np.zeros(n)])
    return VGroup(*[Dot(p, radius=r, color=str(rng.choice(colors))) for p in pts]), pts


def spotlight_mask(center, radius, w=40, h=24, opacity=0.78):
    outer = Rectangle(width=w, height=h).move_to(center)
    hole = Circle(radius=radius).move_to(center)
    m = Difference(outer, hole)
    m.set_stroke(width=0).set_fill(BLACK, opacity)
    ring = Circle(radius=radius, stroke_color=YELLOW, stroke_width=3).move_to(center)
    return VGroup(m, ring)


def regression(pts):
    x, y = pts[:, 0], pts[:, 1]
    b, a = np.polyfit(x, y, 1)
    r = np.corrcoef(x, y)[0, 1]
    return b, a, r


# ----------------------------------------------------------- people ---
def people_row(n, color=CYAN, scale=0.45, buff=0.18):
    return VGroup(*[S.person(color, scale) for _ in range(n)]).arrange(RIGHT, buff=buff)


def coin_stack(amount, unit=100, color=YELLOW, w=0.9):
    n = int(round(amount / unit))
    g = VGroup()
    for i in range(n):
        g.add(RoundedRectangle(corner_radius=0.04, width=w, height=0.12, stroke_color=BG_ACCENT, stroke_width=1, fill_color=color, fill_opacity=1).shift(UP * 0.14 * i))
    return g


BG_ACCENT = "#7A5A00"


def money_bar(value, scale=0.004, color=GREEN, w=1.4):
    return Rectangle(width=w, height=max(0.02, value * scale), stroke_width=0, fill_color=color, fill_opacity=0.9)


def checkline(text, color=CYAN, size=26, done=False):
    box = RoundedRectangle(corner_radius=0.06, width=0.42, height=0.42, stroke_color=color, stroke_width=3)
    t = S.T(text, size, WHITE, weight=MEDIUM)
    g = VGroup(box, t).arrange(RIGHT, buff=0.25)
    if done:
        g.add(S.check_mark(GREEN, 0.3).move_to(box))
    return g


def sun(r=0.5, color=YELLOW):
    core = Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=1)
    rays = VGroup(*[Line(UP * (r + 0.12), UP * (r + 0.38), stroke_color=color, stroke_width=5).rotate(a, about_point=ORIGIN) for a in np.linspace(0, TAU, 12, endpoint=False)])
    return VGroup(rays, core)


def plane_icon(color=WHITE, s=1.0):
    body = Polygon([-1.0, 0.08, 0], [0.85, 0.08, 0], [1.05, 0, 0], [0.85, -0.08, 0], [-1.0, -0.08, 0], stroke_width=0, fill_color=color, fill_opacity=1)
    wing = Polygon([-0.1, 0.05, 0], [0.25, 0.05, 0], [-0.35, 0.75, 0], [-0.55, 0.75, 0], stroke_width=0, fill_color=color, fill_opacity=1)
    wing2 = wing.copy().flip(RIGHT, about_point=ORIGIN)
    tail = Polygon([-0.85, 0.05, 0], [-0.7, 0.05, 0], [-0.95, 0.38, 0], [-1.05, 0.38, 0], stroke_width=0, fill_color=color, fill_opacity=1)
    return VGroup(body, wing, wing2, tail).scale(s)


def tv_icon(color=CYAN, s=1.0):
    scr = RoundedRectangle(corner_radius=0.1, width=1.6, height=1.05, stroke_color=color, stroke_width=4, fill_color=S.BG_CARD, fill_opacity=1)
    stand = VGroup(Line(scr.get_bottom(), scr.get_bottom() + DOWN * 0.2, stroke_color=color, stroke_width=4),
                   Line(LEFT * 0.35, RIGHT * 0.35, stroke_color=color, stroke_width=4).move_to(scr.get_bottom() + DOWN * 0.2))
    return VGroup(scr, stand).scale(s)


def house(color=CYAN, s=1.0, apartments=False):
    if apartments:
        b = Rectangle(width=0.7, height=1.3, stroke_color=color, stroke_width=2.5, fill_color=S.BG_CARD, fill_opacity=1)
        wins = VGroup(*[Square(0.12, stroke_width=0, fill_color=color, fill_opacity=0.6) for _ in range(8)]).arrange_in_grid(4, 2, buff=0.14).move_to(b)
        return VGroup(b, wins).scale(s)
    body = Square(0.6, stroke_color=color, stroke_width=2.5, fill_color=S.BG_CARD, fill_opacity=1)
    roof = Polygon(body.get_corner(UL) + LEFT * 0.08, body.get_corner(UR) + RIGHT * 0.08, body.get_top() + UP * 0.35, stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=0.25)
    return VGroup(body, roof).scale(s)


def target(r=1.5):
    rings = VGroup(*[Circle(radius=r * k / 4, stroke_color=c, stroke_width=3) for k, c in zip(range(4, 0, -1), [GREY, GREY, GREY, RED])])
    return VGroup(rings, Dot(radius=0.06, color=RED))


def warp_fn(strength=0.35):
    def f(p):
        x, y, z = p
        return np.array([x + strength * np.sin(y * 1.3), y * (1 + strength * 0.4 * np.sin(x * 0.8)), z])
    return f
