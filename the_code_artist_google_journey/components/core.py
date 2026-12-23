"""Small building blocks shared by every component: text, panels, glows, icons."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN, LEFT, ORIGIN, RIGHT, UP, Arc, Circle, Dot, Line, Polygon, Rectangle,
    RoundedRectangle, Square, Text, VGroup, VMobject,
)

import theme as T


def text(s: str, size: float = T.BODY, color=T.WHITE, weight: str = "NORMAL", **kw) -> Text:
    return Text(s, font=T.SANS, font_size=size, color=color, weight=weight, **kw)


def mono(s: str, size: float = T.LABEL, color=T.WHITE, **kw) -> Text:
    return Text(s, font=T.MONO, font_size=size, color=color, **kw)


def fit_width(mob, max_width: float):
    """Shrink (never grow) a mobject so it fits inside max_width."""
    if mob.width > max_width:
        mob.scale_to_fit_width(max_width)
    return mob


def panel(width: float, height: float, color=T.CYAN, fill=T.BG_PANEL, radius: float = 0.18,
          stroke: float = 2.0, fill_opacity: float = 0.92) -> RoundedRectangle:
    return RoundedRectangle(
        corner_radius=radius, width=width, height=height,
        stroke_color=color, stroke_width=stroke, fill_color=fill, fill_opacity=fill_opacity,
    )


def glow(mob: VMobject, color=None, layers: int = 4, max_width: float = 18, opacity: float = 0.18) -> VGroup:
    """Soft halo built from widening, fading stroke copies placed behind `mob`."""
    color = color or mob.get_stroke_color()
    halo = VGroup()
    for i in range(layers, 0, -1):
        c = mob.copy().set_fill(opacity=0)
        c.set_stroke(color=color, width=max_width * i / layers, opacity=opacity * (1 - (i - 1) / layers))
        halo.add(c)
    return halo


def glow_dot(color=T.CYAN, radius: float = 0.09) -> VGroup:
    """A luminous point used for packets and pulses."""
    core = Dot(radius=radius, color=color)
    rings = VGroup(*[
        Dot(radius=radius * k, color=color, fill_opacity=0.5 / k**1.6) for k in (1.8, 2.8, 4.0)
    ])
    return VGroup(rings, core)


def label_box(s: str, color=T.CYAN, size: float = T.SMALL, pad: float = 0.18) -> VGroup:
    t = text(s, size, color=T.WHITE)
    box = panel(t.width + 2 * pad, t.height + 2 * pad, color=color, radius=0.1, stroke=1.5)
    return VGroup(box, t)


def bg_grid(width: float = 32, height: float = 18, step: float = 1.0) -> VGroup:
    """Very faint blueprint grid behind everything."""
    g = VGroup()
    for x in np.arange(-width / 2, width / 2 + 0.01, step):
        g.add(Line([x, -height / 2, 0], [x, height / 2, 0], stroke_width=1, stroke_color=T.GRID, stroke_opacity=0.35))
    for y in np.arange(-height / 2, height / 2 + 0.01, step):
        g.add(Line([-width / 2, y, 0], [width / 2, y, 0], stroke_width=1, stroke_color=T.GRID, stroke_opacity=0.35))
    return g


# ── Icons ────────────────────────────────────────────────────────────────

def padlock(color=T.GREEN, scale: float = 1.0, closed: bool = True) -> VGroup:
    body = RoundedRectangle(corner_radius=0.08, width=0.8, height=0.62, stroke_color=color,
                            stroke_width=3, fill_color=color, fill_opacity=0.18)
    shackle = Arc(radius=0.26, start_angle=0, angle=np.pi, stroke_color=color, stroke_width=5)
    shackle.next_to(body, UP, buff=-0.02)
    if not closed:
        shackle.shift(UP * 0.18 + RIGHT * 0.12)
    hole = Dot(radius=0.06, color=color).move_to(body.get_center() + UP * 0.04)
    slot = Line(hole.get_center(), hole.get_center() + DOWN * 0.16, stroke_color=color, stroke_width=4)
    return VGroup(body, shackle, hole, slot).scale(scale)


def key_icon(color=T.AMBER, scale: float = 1.0) -> VGroup:
    ring = Circle(radius=0.2, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.15)
    shaft = Line(ring.get_right(), ring.get_right() + RIGHT * 0.6, stroke_color=color, stroke_width=5)
    t1 = Line(shaft.get_end() + LEFT * 0.12, shaft.get_end() + LEFT * 0.12 + DOWN * 0.16, stroke_color=color, stroke_width=5)
    t2 = Line(shaft.get_end() + LEFT * 0.3, shaft.get_end() + LEFT * 0.3 + DOWN * 0.12, stroke_color=color, stroke_width=5)
    return VGroup(ring, shaft, t1, t2).scale(scale)


def envelope(color=T.AMBER, width: float = 1.6) -> VGroup:
    h = width * 0.64
    body = RoundedRectangle(corner_radius=0.06, width=width, height=h, stroke_color=color, stroke_width=3,
                            fill_color=T.BG_PANEL_2, fill_opacity=1)
    tl, tr = body.get_corner(UP + LEFT), body.get_corner(UP + RIGHT)
    flap = VMobject(stroke_color=color, stroke_width=3).set_points_as_corners(
        [tl, body.get_center() + DOWN * h * 0.08, tr])
    return VGroup(body, flap)


def person_icon(color=T.CYAN, scale: float = 1.0) -> VGroup:
    head = Circle(radius=0.22, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.2)
    shoulders = Arc(radius=0.42, start_angle=0, angle=np.pi, stroke_color=color, stroke_width=3)
    shoulders.next_to(head, DOWN, buff=0.08)
    return VGroup(head, shoulders).scale(scale)


def check_mark(color=T.GREEN, scale: float = 1.0) -> VMobject:
    m = VMobject(stroke_color=color, stroke_width=6)
    m.set_points_as_corners([LEFT * 0.3 + UP * 0.02, DOWN * 0.22 + LEFT * 0.05, RIGHT * 0.35 + UP * 0.32])
    return m.scale(scale)


def speech_bubble(s: str, color=T.WHITE, size: float = T.BODY, width_pad: float = 0.5) -> VGroup:
    t = text(s, size, color=color)
    box = panel(t.width + width_pad, t.height + 0.45, color=T.MUTED, radius=0.25, stroke=2)
    tail = Polygon(box.get_bottom() + LEFT * 0.35, box.get_bottom() + LEFT * 0.05,
                   box.get_bottom() + LEFT * 0.45 + DOWN * 0.35,
                   stroke_color=T.MUTED, stroke_width=2, fill_color=T.BG_PANEL, fill_opacity=0.92)
    t.move_to(box)
    return VGroup(tail, box, t)


def counter(tracker, fmt: str = "{:.0f}", size: float = T.HEADING, color=T.AMBER, font=None):
    """A live number driven by a ValueTracker. Uses Text, so no LaTeX install is needed."""
    from manim import always_redraw

    def build():
        return Text(fmt.format(tracker.get_value()), font=font or T.MONO, font_size=size, color=color)

    m = always_redraw(build)
    return m
