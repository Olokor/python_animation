"""Scene base class, typography, background, ambient dust and shared helpers."""
import numpy as np
from manim import *

from config import *


# ───────────────────────── typography ─────────────────────────
def T(s, size=30, color=WHITE_, weight=MEDIUM, font=FONT, **kw):
    """Text rendered large then scaled down (avoids Pango small-size kerning)."""
    m = Text(s, font=font, weight=weight, color=color, font_size=96, **kw)
    m.scale(size / 96)
    return m


def label(s, size=20, color=GREY_L, weight=MEDIUM):
    return T(s, size, color, weight)


def kicker(s, color=GREEN, size=17):
    """Small spaced-out caps line used above headlines."""
    return T(" ".join(s.upper()) if len(s) < 14 else s.upper(), size, color, BOLD)


def big_number(s, size=110, color=WHITE_):
    return T(s, size, color, BOLD, font=FONT_DISPLAY)


def tag(s, color=GREEN, size=18, fg=None, pad=0.16):
    """Pill label."""
    t = T(s, size, fg or BG, BOLD)
    box = RoundedRectangle(width=t.width + 2.4 * pad, height=t.height + 2 * pad,
                           corner_radius=(t.height + 2 * pad) / 2,
                           fill_color=color, fill_opacity=1, stroke_width=0)
    t.move_to(box)
    return VGroup(box, t)


# ───────────────────────── effects ─────────────────────────
def glow(m, color=GREEN, layers=5, width=26, opacity=0.07):
    """Soft halo built from stacked translucent strokes."""
    g = VGroup()
    for i in range(layers):
        c = m.copy().set_fill(opacity=0).set_stroke(color, width=width * (i + 1) / layers,
                                                    opacity=opacity)
        g.add(c)
    return g


def halo(radius=2.0, color=GREEN, layers=10, opacity=0.035):
    """Soft radial light blob (stacked discs)."""
    return VGroup(*[Circle(radius=radius * (i + 1) / layers, stroke_width=0,
                           fill_color=color, fill_opacity=opacity) for i in range(layers)])


def panel(w, h, r=0.18, fill=PANEL, stroke=LINE, sw=1.5, op=1.0):
    return RoundedRectangle(width=w, height=h, corner_radius=r, fill_color=fill,
                            fill_opacity=op, stroke_color=stroke, stroke_width=sw)


def background():
    base = Rectangle(width=FW + 0.6, height=FH + 0.6, stroke_width=0)
    base.set_fill(color=[BG2, BG, BG], opacity=1)
    base.set_sheen_direction(DOWN)
    grid = VGroup()
    for x in np.arange(-7, 7.01, 1.0):
        grid.add(Line([x, -4.2, 0], [x, 4.2, 0]))
    for y in np.arange(-4, 4.01, 1.0):
        grid.add(Line([-7.3, y, 0], [7.3, y, 0]))
    grid.set_stroke(WHITE_, width=1, opacity=0.035)
    l1 = halo(4.2, GREEN, 9, 0.012).move_to([-5.2, 3.2, 0])
    l2 = halo(3.6, BLUE_, 8, 0.010).move_to([5.6, -3.0, 0])
    return VGroup(base, grid, l1, l2)


def chrome(num, title):
    g = VGroup()
    if 1 <= num <= 9:
        n = T(f"{num:02d}", 15, GREEN, BOLD)
        bar = Line(ORIGIN, RIGHT * 0.35).set_stroke(GREY_D, 1.5)
        t = T(title.upper(), 12, GREY_, MEDIUM)
        row = VGroup(n, bar, t).arrange(RIGHT, buff=0.14)
        row.move_to([-FW / 2 + 0.45, FH / 2 - 0.36, 0], aligned_edge=LEFT)
        g.add(row)
    wm = T("MINDscope", 12, GREY_, BOLD, t2c={"scope": GREEN})
    wm.move_to([FW / 2 - 0.45, -FH / 2 + 0.32, 0], aligned_edge=RIGHT).set_opacity(0.75)
    g.add(wm)
    return g


class Dust(VGroup):
    """Slow drifting motes; position is a function of global film time so cuts are seamless."""

    def __init__(self, scene, t0=0.0, n=26, seed=7):
        super().__init__()
        rng = np.random.default_rng(seed)
        self.scene = scene
        self.t = t0
        self.p0 = np.column_stack([rng.uniform(-FW / 2, FW / 2, n), rng.uniform(-FH / 2, FH / 2, n)])
        self.v = np.column_stack([rng.uniform(0.05, 0.22, n), rng.uniform(-0.05, 0.09, n)])
        self.ph = rng.uniform(0, TAU, n)
        for i in range(n):
            d = Dot(radius=rng.uniform(0.012, 0.03), color=GREEN_L if i % 4 == 0 else WHITE_)
            d.set_opacity(rng.uniform(0.10, 0.32))
            self.add(d)
        self.place()
        self.add_updater(Dust.tick)

    def place(self):
        f = self.scene.camera.frame
        k = f.width / FW
        c = f.get_center()
        for i, d in enumerate(self.submobjects):
            x = (self.p0[i, 0] + self.v[i, 0] * self.t + FW / 2) % FW - FW / 2
            y = (self.p0[i, 1] + self.v[i, 1] * self.t + 0.12 * np.sin(0.4 * self.t + self.ph[i])
                 + FH / 2) % FH - FH / 2
            d.move_to(c + np.array([x * k, y * k, 0]))

    def tick(self, dt):
        self.t += dt
        self.place()


# ───────────────────────── base scene ─────────────────────────
class DocScene(MovingCameraScene):
    SID = ""
    SHOW_CHROME = True
    DRIFT = True

    def setup(self):
        super().setup()
        self.SID = self.SID or type(self).__name__
        self.total = DURATION[self.SID]
        num, title = CHAPTER_OF[self.SID]
        self.bg = background()
        self.chrome = chrome(num, title) if self.SHOW_CHROME else VGroup()
        self.fixed = VGroup(self.bg, self.chrome)
        self.dust = Dust(self, START[self.SID])
        self.add(self.fixed, self.dust)
        self._keep = [self.fixed, self.dust]

    # time helpers
    @property
    def now(self):
        return self.renderer.time

    def until(self, t):
        """Hold (ambient dust keeps moving) until absolute segment time t."""
        d = t - self.now
        if d <= 1.0 / FRAME_RATE:
            return
        if d < 0.9 or not self.DRIFT:
            self.wait(d)
            return
        # slow push-in / pull-back so holds are never frozen
        f = self.camera.frame
        self._drift_dir = -getattr(self, "_drift_dir", -1)
        k = 1.0 + 0.016 * min(d, 4.0)
        zoom = FW / f.width * (k if self._drift_dir > 0 else 1 / k)
        pan = f.get_center() + np.array([0.05 * min(d, 4.0) * self._drift_dir * (f.width / FW), 0, 0])
        self.cam(zoom, pan, d, rate_func=rate_functions.ease_in_out_sine)

    def play(self, *anims, **kw):
        """Long single animations get a gentle camera push so the frame never reads as frozen."""
        if self.DRIFT and not getattr(self, "_cam_busy", False):
            from manim.animation.animation import prepare_animation
            anims = [prepare_animation(a) for a in anims]
            rt = kw.get("run_time", max((a.run_time for a in anims), default=1.0))
            f = self.camera.frame
            if rt >= 2.2 and not any(a.mobject is f for a in anims):
                self._drift_dir = -getattr(self, "_drift_dir", -1)
                k = 1.0 + 0.011 * min(rt, 4.0)
                k = k if self._drift_dir > 0 else 1 / k
                c = f.get_center()
                anims = list(anims) + [f.animate.scale(1 / k), self.fixed.animate.scale(1 / k, about_point=c)]
        super().play(*anims, **kw)

    def at(self, frac):
        self.until(self.total * frac)

    def left(self):
        return self.total - self.now

    # camera
    def cam(self, zoom=1.0, to=ORIGIN, run_time=2.0, rate_func=smooth, extra=()):
        """Move the camera; background/chrome stay glued to the frame."""
        f = self.camera.frame
        w = FW / zoom
        k = w / f.width
        to = np.array(to, dtype=float)
        c = f.get_center()
        self._cam_busy = True
        self.play(f.animate.set(width=w).move_to(to),
                  self.fixed.animate.scale(k, about_point=c).shift(to - c),
                  *extra, run_time=run_time, rate_func=rate_func)
        self._cam_busy = False

    def cam_snap(self, zoom=1.0, to=ORIGIN):
        """Instant camera placement (use right after a wipe, when the stage is empty)."""
        f = self.camera.frame
        w = FW / zoom
        k = w / f.width
        to = np.array(to, dtype=float)
        c = f.get_center()
        f.set(width=w).move_to(to)
        self.fixed.scale(k, about_point=c).shift(to - c)

    def cam_reset(self, run_time=1.5, extra=()):
        self.cam(1.0, ORIGIN, run_time, extra=extra)

    # staging
    def content(self):
        return [m for m in self.mobjects if m not in self._keep]

    def clear_stage(self, run_time=0.6, shift=None, keep=()):
        ms = [m for m in self.content() if m not in keep]
        if not ms:
            return
        for m in ms:
            m.clear_updaters()
        if shift is None:
            self.play(*[FadeOut(m) for m in ms], run_time=run_time)
        else:
            self.play(*[FadeOut(m, shift=shift) for m in ms], run_time=run_time)

    def wipe(self, color=GREEN, run_time=0.7, keep=()):
        """Diagonal light sweep that clears the stage: the film's signature transition."""
        ms = [m for m in self.content() if m not in keep]
        for m in ms:
            m.clear_updaters()
        f = self.camera.frame
        k = f.width / FW
        bar = Rectangle(width=1.6 * k, height=14 * k, stroke_width=0, fill_color=color,
                        fill_opacity=0.5).rotate(-18 * DEGREES)
        bar2 = bar.copy().set_fill(WHITE_, 0.25).stretch(0.25, 0)
        g = VGroup(bar, bar2).move_to(f.get_center() + LEFT * 10 * k)
        self.add(g)
        self.play(g.animate.move_to(f.get_center() + RIGHT * 10 * k),
                  *[FadeOut(m, run_time=run_time * 0.55) for m in ms],
                  run_time=run_time, rate_func=rate_functions.ease_in_out_sine)
        self.remove(g)

    def construct(self):
        self.build()
        self.finish()

    def finish(self):
        tail = 0.45
        if self.left() < tail:
            print(f"[timing] {self.SID} overran by {tail - self.left():.2f}s")
        self.until(self.total - tail)
        f = self.camera.frame
        if abs(f.width - FW) > 1e-3 or np.linalg.norm(f.get_center()) > 1e-3:
            ms = self.content()
            for m in ms:
                m.clear_updaters()
            self.cam(1.0, ORIGIN, tail, extra=[FadeOut(m) for m in ms])
        else:
            self.clear_stage(tail)

    def build(self):
        raise NotImplementedError


# ───────────────────────── reusable title pieces ─────────────────────────
def headline(text, size=44, color=WHITE_, width=None):
    t = T(text, size, color, BOLD, font=FONT_DISPLAY)
    if width and t.width > width:
        t.scale_to_fit_width(width)
    return t


def title_block(kick, head, sub=None, align=LEFT, size=44):
    g = VGroup(kicker(kick), headline(head, size))
    if sub:
        g.add(T(sub, 22, GREY_L))
    g.arrange(DOWN, buff=0.22, aligned_edge=align)
    return g


def at_left(m, y=2.7, x=-6.35):
    """Pin a block to the left safe margin."""
    return m.move_to([x, y, 0], aligned_edge=LEFT)


def at_right(m, y=2.7, x=6.35):
    return m.move_to([x, y, 0], aligned_edge=RIGHT)


def underline(m, color=GREEN, buff=0.14, width=4):
    return Line(m.get_corner(DL) + DOWN * buff, m.get_corner(DR) + DOWN * buff).set_stroke(color, width)


def chapter_card(scene, num, title):
    """Dramatic chapter reveal: giant outlined numeral, light sweep, title."""
    numeral = T(f"{num:02d}", 330, GREEN, BOLD, font=FONT_DISPLAY)
    numeral.set_fill(opacity=0.0).set_stroke(GREEN, 2.5, opacity=0.55).move_to(LEFT * 3.4)
    fillnum = T(f"{num:02d}", 330, GREEN, BOLD, font=FONT_DISPLAY).move_to(numeral).set_opacity(0.10)
    k = kicker(f"CHAPTER {num}")
    words = title.split()
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) > 20 and cur:
            lines.append(cur.strip()); cur = ""
        cur += w + " "
    lines.append(cur.strip())
    head = VGroup(*[T(l, 54, WHITE_, BOLD, font=FONT_DISPLAY) for l in lines]).arrange(
        DOWN, buff=0.16, aligned_edge=LEFT)
    block = VGroup(k, head).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
    block.move_to(RIGHT * 2.3, aligned_edge=LEFT).shift(LEFT * 2.6)
    rule = Line(block.get_corner(DL) + DOWN * 0.3, block.get_corner(DL) + DOWN * 0.3 + RIGHT * 4.2)
    rule.set_stroke(GREEN, 4)
    ticks = VGroup(*[Line(UP * 0.07, DOWN * 0.07).set_stroke(GREY_D, 2).move_to(
        [-6.2 + i * 0.31, -3.1, 0]) for i in range(41)])
    for i in range(0, 41, 5):
        ticks[i].set_stroke(GREY_, 2).scale(1.8)
    marker = Triangle(fill_color=GREEN, fill_opacity=1, stroke_width=0).scale(0.11).rotate(PI)
    marker.move_to(ticks[0].get_center() + UP * 0.3)

    scene.play(DrawBorderThenFill(numeral, run_time=1.5), FadeIn(fillnum, run_time=1.5),
               LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in ticks], lag_ratio=0.02, run_time=1.2))
    scene.play(FadeIn(k, shift=RIGHT * 0.3), Create(rule),
               LaggedStart(*[FadeIn(l, shift=UP * 0.25) for l in head], lag_ratio=0.25),
               FadeIn(marker), run_time=1.0)
    rest = scene.total - scene.now - 0.5
    scene.play(marker.animate.move_to(ticks[int(40 * num / 9)].get_center() + UP * 0.3),
               numeral.animate.shift(LEFT * 0.25), fillnum.animate.shift(LEFT * 0.12),
               block.animate.shift(RIGHT * 0.12), run_time=max(rest, 0.5), rate_func=smooth)
