"""Animation helpers: money flows, live counters, stamps, iris, page turns."""
import numpy as np
from manim import (
    Animation, VGroup, VMobject, Mobject, ArcBetweenPoints, Line, CubicBezier,
    Annulus, Circle, Rectangle, FadeIn, FadeOut, Succession, AnimationGroup,
    LaggedStart, Transform, GrowFromCenter, rate_functions, config, ORIGIN,
    UP, DOWN, LEFT, RIGHT, DEGREES, Text, ManimColor,
)
from .style import *
from .props import banknote, coin


class Flow(Animation):
    """
    Money moving along a path as a stream of small items.

    One Animation drives every item, so there are no updaters to clean up,
    and the stream removes itself when done (remover=True).
    """

    def __init__(self, path, color=MONEY_IN, n=10, kind="note", size=0.34,
                 spread=0.55, run_time=2.0, fade=0.12, **kwargs):
        self.path = path
        self.n = n
        self.spread = spread  # fraction of the run where new items keep entering
        self.fade = fade
        items = VGroup()
        for _ in range(n):
            if kind == "note":
                it = banknote(size, color)
            elif kind == "coin":
                it = coin(size * 0.45, color)
            else:
                it = Circle(radius=size * 0.18, fill_color=color, fill_opacity=1, stroke_width=0)
            it.move_to(path.point_from_proportion(0))
            items.add(it)
        self.items = items
        super().__init__(items, run_time=run_time, remover=True,
                         rate_func=rate_functions.linear, **kwargs)

    def interpolate_mobject(self, alpha):
        n = self.n
        travel = 1 - self.spread
        for i, it in enumerate(self.items):
            start = self.spread * i / max(n - 1, 1)
            local = (alpha - start) / travel if travel > 0 else 1
            if local <= 0 or local >= 1:
                it.set_opacity(0)
                continue
            p = rate_functions.smooth(local)
            it.move_to(self.path.point_from_proportion(min(max(p, 0), 1)))
            op = min(1.0, local / self.fade, (1 - local) / self.fade)
            it.set_opacity(max(0.0, min(1.0, op)))


def arc_path(a, b, angle=-0.6):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    if np.allclose(a, b):
        b = b + RIGHT * 0.01
    return ArcBetweenPoints(a, b, angle=angle)


def flow(a, b, color=MONEY_IN, n=10, angle=-0.6, run_time=2.0, kind="note", size=0.34, spread=0.55):
    return Flow(arc_path(a, b, angle), color=color, n=n, kind=kind, size=size,
                run_time=run_time, spread=spread)


class CountText(Animation):
    """Counts a Text from start to end, re-typesetting each frame."""

    def __init__(self, mob, start, end, fmt, size=None, color=None, font=MONO,
                 align=ORIGIN, run_time=1.2, **kwargs):
        self.start_v, self.end_v, self.fmt = start, end, fmt
        self.size = size or getattr(mob, "_fs", None) or mob.font_size
        mob._fs = self.size
        self.color = color or mob.get_color()
        self.font = font
        self.align = align
        self.anchor = mob.get_critical_point(align).copy()
        self._last = None
        super().__init__(mob, run_time=run_time, **kwargs)

    def interpolate_mobject(self, alpha):
        v = self.start_v + (self.end_v - self.start_v) * alpha
        s = self.fmt(v)
        if s == self._last:
            return
        self._last = s
        t = Text(s, font=self.font, weight="BOLD", font_size=self.size, color=self.color)
        t.move_to(self.anchor, aligned_edge=self.align)
        self.mobject.become(t)
        self.mobject._fs = self.size


def count(mob, start, end, fmt=lambda v: money(v), run_time=1.2, align=ORIGIN, color=None, **kw):
    return CountText(mob, start, end, fmt, run_time=run_time, align=align, color=color, **kw)


def num_text(v, fmt=lambda v: money(v), size=34, color=TEXT):
    t = Text(fmt(v), font=MONO, weight="BOLD", font_size=size, color=color)
    return t


def stamp_in(mob, run_time=0.45, scale=1.7):
    mob.save_state()
    mob.scale(scale).set_opacity(0)
    return mob.animate(run_time=run_time, rate_func=rate_functions.ease_out_back).restore()


def pop_in(mob, run_time=0.4):
    return GrowFromCenter(mob, run_time=run_time, rate_func=rate_functions.ease_out_back)


class Iris(Animation):
    """Iris wipe. closing=True shrinks a hole to nothing around `center`."""

    def __init__(self, center=ORIGIN, closing=True, max_r=10.0, color=BG_DEEP, run_time=0.9, **kwargs):
        self.center = np.array(center)
        self.closing = closing
        self.max_r = max_r
        self.color = color
        ring = Annulus(inner_radius=max_r if closing else 0.001, outer_radius=max_r + 30,
                       fill_color=color, fill_opacity=1, stroke_width=0).move_to(center)
        ring.set_z_index(500)
        super().__init__(ring, run_time=run_time, remover=not closing, **kwargs)

    def interpolate_mobject(self, alpha):
        a = rate_functions.smooth(alpha)
        r = self.max_r * (1 - a) if self.closing else self.max_r * a
        r = max(r, 0.001)
        new = Annulus(inner_radius=r, outer_radius=self.max_r + 30, fill_color=self.color,
                      fill_opacity=1, stroke_width=0).move_to(self.center)
        self.mobject.become(new)
        self.mobject.set_z_index(500)


class Shake(Animation):
    """Horizontal shake around the start position."""

    def __init__(self, mob, amp=0.08, n=6, run_time=0.5, **kw):
        self.amp, self.n = amp, n
        super().__init__(mob, run_time=run_time, rate_func=rate_functions.linear, **kw)

    def begin(self):
        self._x0 = self.mobject.get_center().copy()
        super().begin()

    def interpolate_mobject(self, alpha):
        off = self.amp * np.sin(alpha * self.n * np.pi) * (1 - alpha)
        self.mobject.move_to(self._x0 + RIGHT * off)


def shake(mob, amp=0.08, n=6, run_time=0.5):
    return Shake(mob, amp=amp, n=n, run_time=run_time)


class Wobble(Animation):
    """Rotational wiggle about the mobject's center (alarm clock, stamps)."""

    def __init__(self, mob, angle=8 * DEGREES, n=6, run_time=0.5, **kw):
        self.angle, self.n = angle, n
        super().__init__(mob, run_time=run_time, rate_func=rate_functions.linear, **kw)

    def begin(self):
        self._prev = 0.0
        super().begin()

    def interpolate_mobject(self, alpha):
        a = self.angle * np.sin(alpha * self.n * np.pi) * (1 - alpha)
        self.mobject.rotate(a - self._prev)
        self._prev = a


def wiggle_rotate(mob, angle=8 * DEGREES, n=6, run_time=0.5):
    return Wobble(mob, angle=angle, n=n, run_time=run_time)
