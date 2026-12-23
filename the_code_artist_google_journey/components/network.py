"""Network components: Computer, Router, NetworkPacket, ConnectionLine, DNSNode."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP, Arrow, Circle, DashedLine, Dot, Line, Polygon, RoundedRectangle, VGroup,
)

import theme as T
from components.core import fit_width, glow, mono, panel, text


class Computer(VGroup):
    """Monitor + stand + label. `screen` is the inner area for small content."""

    def __init__(self, label: str = "YOUR COMPUTER", color=T.CYAN, scale: float = 1.0, **kw):
        super().__init__(**kw)
        self.monitor = RoundedRectangle(corner_radius=0.12, width=2.0, height=1.3, stroke_color=color,
                                        stroke_width=3, fill_color=T.BG_PANEL, fill_opacity=1)
        self.screen = RoundedRectangle(corner_radius=0.06, width=1.7, height=1.0, stroke_width=0,
                                       fill_color=color, fill_opacity=0.12).move_to(self.monitor)
        neck = Line(self.monitor.get_bottom(), self.monitor.get_bottom() + DOWN * 0.25, stroke_color=color, stroke_width=4)
        base = Line(LEFT * 0.4, RIGHT * 0.4, stroke_color=color, stroke_width=4).next_to(neck, DOWN, buff=0)
        self.body = VGroup(self.monitor, self.screen, neck, base)
        self.label = text(label, T.SMALL, color=color, weight="BOLD").next_to(self.body, DOWN, buff=0.2)
        self.add(self.body, self.label)
        self.scale(scale)


class Router(VGroup):
    """A circular router node with crossed arrows."""

    def __init__(self, label: str = "", color=T.BLUE, radius: float = 0.38, **kw):
        super().__init__(**kw)
        self.disc = Circle(radius=radius, stroke_color=color, stroke_width=3, fill_color=T.BG_PANEL, fill_opacity=1)
        r = radius * 0.55
        arrows = VGroup(
            Arrow(LEFT * r, RIGHT * r, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.35, color=color).shift(UP * r * 0.35),
            Arrow(RIGHT * r, LEFT * r, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.35, color=color).shift(DOWN * r * 0.35),
        ).move_to(self.disc)
        self.icon = arrows
        self.add(self.disc, arrows)
        self.label = VGroup()
        if label:
            self.label = text(label, T.TINY, color=T.MUTED).next_to(self.disc, DOWN, buff=0.12)
            self.add(self.label)

    @property
    def center_point(self):
        return self.disc.get_center()


class NetworkPacket(VGroup):
    """A glowing parcel. With detailed=True it shows a mini header: number, from, to."""

    def __init__(self, number: int | None = None, src: str = "", dst: str = "", color=T.CYAN,
                 detailed: bool = False, **kw):
        super().__init__(**kw)
        if detailed:
            rows = VGroup(
                mono(f"#{number}", T.TINY + 2, color=color),
                mono(f"from {src}", T.TINY, color=T.MUTED),
                mono(f"to   {dst}", T.TINY, color=T.MUTED),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            self.box = panel(rows.width + 0.35, rows.height + 0.3, color=color, radius=0.1, stroke=2)
            rows.move_to(self.box)
            self.rows = rows
            self.add(glow(self.box, color, layers=3, max_width=12, opacity=0.25), self.box, rows)
        else:
            self.box = RoundedRectangle(corner_radius=0.05, width=0.34, height=0.24, stroke_color=color,
                                        stroke_width=2, fill_color=color, fill_opacity=0.55)
            self.add(glow(self.box, color, layers=3, max_width=12, opacity=0.3), self.box)
            if number is not None:
                n = mono(str(number), 12, color=T.BG).move_to(self.box)
                self.add(n)


class ConnectionLine(VGroup):
    """A luminous link between two points. dashed=True for logical (not physical) links."""

    def __init__(self, start, end, color=T.CYAN, dashed: bool = False, width: float = 2.5, glow_on: bool = True, **kw):
        super().__init__(**kw)
        if dashed:
            self.line = DashedLine(start, end, stroke_color=color, stroke_width=width, dash_length=0.12)
        else:
            self.line = Line(start, end, stroke_color=color, stroke_width=width)
        if glow_on and not dashed:
            self.add(glow(Line(start, end), color, layers=3, max_width=10, opacity=0.15))
        self.add(self.line)


class DNSNode(VGroup):
    """A server card for the DNS hierarchy: icon + title + role line."""

    def __init__(self, title: str, role: str = "", color=T.PURPLE, width: float = 4.4, **kw):
        super().__init__(**kw)
        stack = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=0.5, height=0.14, stroke_color=color, stroke_width=1.5,
                             fill_color=color, fill_opacity=0.15)
            for _ in range(3)
        ]).arrange(DOWN, buff=0.05)
        leds = VGroup(*[Dot(radius=0.025, color=color).move_to(s).shift(RIGHT * 0.17) for s in stack])
        self.icon = VGroup(stack, leds)
        self.title = text(title, T.SMALL + 2, color=T.WHITE, weight="BOLD")
        parts = [self.title]
        if role:
            self.role = text(role, T.TINY, color=T.MUTED)
            parts.append(self.role)
        words = VGroup(*parts).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        fit_width(words, width - 1.1)
        content = VGroup(self.icon, words).arrange(RIGHT, buff=0.3)
        self.card = panel(width, max(0.9, content.height + 0.3), color=color, radius=0.14, stroke=2)
        content.move_to(self.card).align_to(self.card, LEFT).shift(RIGHT * 0.25)
        self.add(self.card, content)

    def highlight_color(self):
        return self.card.get_stroke_color()


def scatter_points(n: int, x_range=(-6, 6), y_range=(-3, 3), min_dist: float = 1.2, seed: int = 7):
    """Deterministic, well spaced random points (for topologies)."""
    rng = np.random.default_rng(seed)
    pts = []
    while len(pts) < n:
        p = np.array([rng.uniform(*x_range), rng.uniform(*y_range), 0.0])
        if all(np.linalg.norm(p - q) >= min_dist for q in pts):
            pts.append(p)
    return pts


def polyline_path(points) -> "VMobject":
    from manim import VMobject
    m = VMobject()
    m.set_points_as_corners([np.array(p) for p in points])
    return m
