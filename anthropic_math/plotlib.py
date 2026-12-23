"""plotlib.py - charts and small helpers for data-story videos. No LaTeX needed. ASCII only.

Chart(w, h, xr, yr, xlog, ylog, xticks, yticks)   a chart frame with grid and tick labels
    c.c2p(x, y)        data -> scene point (call after you have positioned the chart)
    c.curve(xs, ys, color)   polyline through data points
    c.dot(x, y, color)       a dot at a data point
counter(tracker, fmt, ...)   big number that follows a ValueTracker (always_redraw)
loop_diagram(labels)         nodes on a circle with arrows between them (feedback loops)
eye_icon, cross_icon, stamp, contract, sec_tag   small shared props
"""
import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from parts import chip, panel  # noqa: F401


class Chart(VGroup):
    def __init__(self, w=8.6, h=4.4, xr=(0, 1), yr=(0, 1), xlog=False, ylog=False,
                 xticks=None, yticks=None, xlabel=None, ylabel=None, grid=True, tick_size=20):
        super().__init__()
        self.w, self.h = w, h
        self.xr, self.yr, self.xlog, self.ylog = xr, yr, xlog, ylog
        self.box = Rectangle(width=w, height=h).set_stroke(width=0).set_fill(opacity=0)
        self.add(self.box)
        o = self.box.get_corner(DL)
        if grid:
            for v, _ in (xticks or []):
                x = o[0] + self._fx(v) * w
                self.add(Line([x, o[1], 0], [x, o[1] + h, 0]).set_stroke(LINE_C, 1.5, opacity=0.6))
            for v, _ in (yticks or []):
                y = o[1] + self._fy(v) * h
                self.add(Line([o[0], y, 0], [o[0] + w, y, 0]).set_stroke(LINE_C, 1.5, opacity=0.6))
        self.add(Line(o, o + RIGHT * w).set_stroke(MUTED, 3))
        self.add(Line(o, o + UP * h).set_stroke(MUTED, 3))
        for v, s in (xticks or []):
            x = o[0] + self._fx(v) * w
            self.add(T(s, tick_size, MUTED).move_to([x, o[1] - 0.3, 0]))
        for v, s in (yticks or []):
            y = o[1] + self._fy(v) * h
            t = T(s, tick_size, MUTED)
            t.move_to([o[0] - 0.12 - t.width / 2.0, y, 0])
            self.add(t)
        if xlabel:
            self.add(T(xlabel, 22, INK).move_to([o[0] + w / 2.0, o[1] - 0.75, 0]))
        if ylabel:
            yl = T(ylabel, 22, INK).rotate(PI / 2)
            yl.move_to([o[0] - 1.0 - (0.0 if not yticks else 0.25), o[1] + h / 2.0, 0])
            self.add(yl)

    def _fx(self, x):
        a, b = self.xr
        if self.xlog:
            x, a, b = np.log10(x), np.log10(a), np.log10(b)
        return (x - a) / float(b - a)

    def _fy(self, y):
        a, b = self.yr
        if self.ylog:
            y, a, b = np.log10(y), np.log10(a), np.log10(b)
        return (y - a) / float(b - a)

    def c2p(self, x, y):
        o = self.box.get_corner(DL)
        return o + np.array([self._fx(x) * self.w, self._fy(y) * self.h, 0.0])

    def curve(self, xs, ys, color=None, width=6):
        pts = [self.c2p(x, y) for x, y in zip(xs, ys)]
        m = VMobject().set_points_as_corners(pts)
        m.set_stroke(color or ACCENT, width).set_fill(opacity=0)
        return m

    def dot(self, x, y, color=None, r=0.11):
        return Dot(self.c2p(x, y), radius=r, color=color or ACCENT)


def counter(tracker, fmt, size=100, color=None, pos=ORIGIN, weight=BOLD):
    """Big number driven by a ValueTracker. Add it with self.add(), do not FadeIn it."""
    return always_redraw(lambda: T(fmt % tracker.get_value(), size, color or C_AMBER, weight=weight).move_to(pos))


def loop_diagram(labels, radius=1.9, color=None, size=22, start=PI / 2):
    """Chips on a circle joined by clockwise arrows. Returns (nodes, arrows)."""
    n = len(labels)
    step = 2 * PI / n
    nodes, arrows = VGroup(), VGroup()
    cols = [C_CYAN, C_AMBER, C_GREEN, C_VIOLET, C_RED]
    for i, s in enumerate(labels):
        a = start - i * step
        c = chip(s, color or cols[i % len(cols)], size)
        c.move_to([radius * 1.45 * np.cos(a), radius * np.sin(a), 0])
        nodes.add(c)
    for i in range(n):
        a = start - i * step
        gap = 0.62 if n <= 4 else 0.5
        arc = Arc(radius=radius, start_angle=a - gap * 0.45, angle=-(step - gap * 0.9))
        arc.stretch(1.45, 0, about_point=ORIGIN)
        arc.set_stroke(MUTED, 4).add_tip(tip_length=0.22)
        arrows.add(arc)
    return nodes, arrows


def eye_icon(s=0.35, slash=False):
    e = Ellipse(width=s * 2, height=s * 1.1).set_stroke(INK, 4).set_fill(opacity=0)
    p = Dot(radius=s * 0.3, color=INK)
    g = VGroup(e, p)
    if slash:
        g.add(Line(DL * s * 1.1, UR * s * 1.1).set_stroke(C_RED, 7))
    return g


def cross_icon(s=0.4, slash=False):
    c = Circle(radius=s).set_stroke(INK, 4).set_fill(opacity=0)
    g = VGroup(c, Line([-s * 1.3, 0, 0], [s * 1.3, 0, 0]).set_stroke(INK, 3), Line([0, -s * 1.3, 0], [0, s * 1.3, 0]).set_stroke(INK, 3))
    if slash:
        g.add(Line(DL * s * 1.2, UR * s * 1.2).set_stroke(C_RED, 7))
    return g


def contract(w=1.8, h=2.2, label="CONTRACT"):
    p = RoundedRectangle(corner_radius=0.08, width=w, height=h).set_fill("#EAD9B5", 1).set_stroke(width=0)
    ls = VGroup(*[Line([-w * 0.35, 0, 0], [w * 0.35, 0, 0]).set_stroke("#8A7650", 3) for _ in range(5)]).arrange(DOWN, buff=0.22)
    ls.move_to(p.get_center() + DOWN * 0.15)
    t = T(label, 16, "#5A4630", weight=BOLD).move_to(p.get_top() + DOWN * 0.3)
    return VGroup(p, ls, t)


def stamp(text, color=C_RED, size=40, angle=0.2):
    t = T(text, size, color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.5, height=t.height + 0.35).set_stroke(color, 6).set_fill(opacity=0)
    return VGroup(box, t).rotate(angle)


def sec_tag(num, text):
    """Small section label for the top-left corner."""
    return VGroup(T("%02d" % num, 26, ACCENT, weight=BOLD), T(text, 26, MUTED, weight=BOLD)).arrange(RIGHT, buff=0.25).to_corner(UL, buff=0.5)


def note(text, size=20, color=None):
    return T(text, size, color or MUTED)
