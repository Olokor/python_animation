"""
MINDSCOPE - "THE BATTLE THAT DESTROYS YOU"  (9:16, 1080x1920, 30 fps)

One file does everything: narration, music, sound effects, 7 Manim scenes,
subtitles, thumbnail, and the final mux.

SETUP
    pip install manim numpy edge-tts
    ffmpeg must be on PATH.  No LaTeX needed (only Text is used).
    Linux only: you need the pango/cairo dev packages for manim.

RUN
    python mindscope.py all        # voice -> music -> build -> thumbnail
    python mindscope.py voice      # narration, timeline.json, subtitles.srt
    python mindscope.py music      # audio/music.wav and audio/sfx.wav
    python mindscope.py build      # render 7 scenes, join, mix, mux
    python mindscope.py thumb      # thumbnail.png only
    python mindscope.py voice --offline   # local voice (kokoro-onnx), no internet

QUICK CHECKS (no video is rendered)
    MS_AT=12 manim render -s -r 1080,1920 mindscope.py Scene3
        saves one PNG of Scene3 at 12 seconds into the scene.

OUTPUT (folder: ./out)
    MindScope_Walking_Away.mp4  voiceover.mp3  music.wav  sfx.wav
    subtitles.srt  thumbnail.png   (source = this file)

All animation timing is read from timeline.json, which "voice" writes from the
real length of each narrated sentence. Without it, estimated timings are used.
"""
import os
import sys
import json
import glob
import math
import shutil
import wave
import subprocess
import random as pyrandom

import numpy as np
from manim import *
from manim.utils.rate_functions import ease_in_quad, ease_out_quad

# ---------------------------------------------------------------- settings --
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
AUDIO = os.path.join(HERE, "audio")
MEDIA = os.path.join(HERE, "media")
FPS = 30
SR = 44100

THUMB = os.environ.get("MS_THUMB") == "1"
STILL = os.environ.get("MS_STILL") == "1" or os.environ.get("MS_AT") is not None
STOP_AT = float(os.environ["MS_AT"]) if os.environ.get("MS_AT") else None

BG = "#07080c"
BLOOD = "#c1121f"
STEEL = "#8f9ba8"
CYAN_C = "#4cc9f0"
AMBER_C = "#ffb703"
PANEL = "#121622"
SNAKE_GREEN = "#5fb36a"

if THUMB:
    config.pixel_width, config.pixel_height = 1280, 720
    config.frame_width, config.frame_height = 16.0, 9.0
else:
    config.pixel_width, config.pixel_height = 1080, 1920
    config.frame_width, config.frame_height = 9.0, 16.0
config.frame_rate = FPS
config.background_color = BG

# ------------------------------------------------------------------ script --
SCRIPT = [
    (1, "Imagine a snake attacking a blade."),
    (1, "Every time it bites, it gets hurt."),
    (1, "But instead of stopping, it attacks again."),
    (1, "And again."),
    (1, "Until eventually, the very thing it keeps fighting destroys it."),
    (2, "Now, here's the interesting part."),
    (2, "Humans do something remarkably similar."),
    (2, "We spend hours arguing with people who have no intention of understanding us."),
    (2, "We sacrifice our peace trying to prove a point."),
    (2, "We lose sleep over disrespect, criticism, and opinions that won't matter five years from now."),
    (3, "But why?"),
    (3, "Psychologically, humans have a strong desire to defend their identity."),
    (3, "When someone challenges our intelligence, reputation, or beliefs, our brain can interpret it as a threat."),
    (3, "Suddenly, walking away feels like losing."),
    (4, "We feel compelled to respond, explain, argue, and win."),
    (4, "But here's the trap:"),
    (4, "Not every disagreement deserves a response."),
    (4, "Not every insult deserves your attention."),
    (4, "And not every battle deserves your energy."),
    (5, "Think about it."),
    (5, "Your time is limited."),
    (5, "Your mental energy is limited."),
    (5, "And every minute you spend fighting an unnecessary battle is a minute you cannot get back."),
    (5, "The real question isn't whether you can win an argument."),
    (5, "It's whether winning that argument is worth what it costs you."),
    (6, "Sometimes, silence is wisdom."),
    (6, "Sometimes, walking away is strength."),
    (6, "And sometimes, the greatest victory is refusing to participate."),
    (7, "Remember this:"),
    (7, "Protect your peace. Not every battle deserves you."),
    (7, "This is MindScope."),
    (7, "Explore Ideas. Understand the World."),
]
SCENE_LINES = {k: [i for i, (s, _) in enumerate(SCRIPT) if s == k] for k in range(1, 8)}

EDGE_VOICE = "en-US-ChristopherNeural"
EDGE_RATE = "-6%"
LEAD_IN, GAP_SENT, GAP_SCENE, TAIL = 0.8, 0.45, 1.0, 1.8


# ---------------------------------------------------------------- timeline --
def make_timeline(durs):
    t, prev, lines = LEAD_IN, None, []
    for i, (scene, text) in enumerate(SCRIPT):
        if prev is not None:
            t += GAP_SCENE if scene != prev else GAP_SENT
        lines.append({"i": i, "scene": scene, "text": text,
                      "start": round(t, 3), "end": round(t + durs[i], 3)})
        t += durs[i]
        prev = scene
    return {"total": round(t + TAIL, 3), "lines": lines}


def load_timeline():
    p = os.path.join(HERE, "timeline.json")
    if os.path.exists(p):
        with open(p) as f:
            return json.load(f)
    est = [max(0.9, 0.40 * len(t.split()) + 0.25) for _, t in SCRIPT]
    return make_timeline(est)


TL = load_timeline()


def _q(x):
    return round(x * FPS) / FPS


def _bounds(tl):
    first, last = {}, {}
    for ln in tl["lines"]:
        first.setdefault(ln["scene"], ln["start"])
        last[ln["scene"]] = ln["end"]
    b = {}
    for k in range(1, 8):
        s = 0.0 if k == 1 else _q((last[k - 1] + first[k]) / 2.0)
        e = _q(tl["total"]) if k == 7 else _q((last[k] + first[k + 1]) / 2.0)
        b[k] = (s, e)
    return b


BOUNDS = _bounds(TL)


def ss(k):
    return BOUNDS[k][0]


def sd(k):
    return BOUNDS[k][1] - BOUNDS[k][0]


def LN(k, n):
    return TL["lines"][SCENE_LINES[k][n]]


def lt(k, n):
    """start of the n-th line of scene k, relative to scene start"""
    return LN(k, n)["start"] - ss(k)


def le(k, n):
    return LN(k, n)["end"] - ss(k)


# absolute event times shared by the animation and the sound-effect track
def strike_abs():
    return [LN(1, 1)["start"] + 1.1, LN(1, 2)["start"] + 1.9,
            LN(1, 3)["start"] + 0.45, LN(1, 4)["end"] - 0.7]


def bubble_times2():
    a, b = LN(2, 2)["start"] + 0.3, LN(2, 4)["end"] - 1.2
    return [a + (b - a) * j / 8.0 for j in range(9)]


def brain_hit_abs():
    return LN(3, 2)["start"] + 2.6


def pulse_abs4():
    return [LN(4, 3)["start"] + 0.2, LN(4, 4)["start"] + 0.2]


def tick_abs():
    out, t, step = [], LN(5, 1)["start"], 1.0
    end = LN(5, 3)["end"]
    while t < end:
        out.append(t)
        step = max(0.11, step * 0.9)
        t += step
    return out


# ------------------------------------------------------------------ helpers --
def pick_font():
    try:
        import manimpango
        have = set(manimpango.list_fonts())
        for f in ("Inter", "Montserrat", "Poppins", "DM Sans", "Roboto",
                  "Segoe UI", "Helvetica Neue", "Arial"):
            if f in have:
                return f
    except Exception:
        pass
    return None


FONT = pick_font()


def T(s, size=90, color=WHITE, maxw=7.4, weight=BOLD, buff=0.4, **kw):
    """Text that never leaves the mobile-safe width. '\\n' makes stacked lines."""
    lines = s.split("\n")
    mobs = [Text(l, font=FONT or "", font_size=size, color=color,
                 weight=weight, **kw) for l in lines]
    m = mobs[0] if len(mobs) == 1 else VGroup(*mobs).arrange(DOWN, buff=buff)
    if m.width > maxw:
        m.scale_to_fit_width(maxw)
    return m


def glow(color, radius=2.0, layers=8, opacity=0.5, center=ORIGIN):
    g = VGroup()
    for i in range(layers):
        r = radius * (1.0 - i / float(layers))
        g.add(Circle(radius=r, stroke_width=0, fill_color=color,
                     fill_opacity=opacity * 1.6 / layers))
    return g.move_to(center)


def person(color=GREY_B, scale=1.0):
    head = Circle(radius=0.38, fill_opacity=1, stroke_width=0, fill_color=color)
    body = RoundedRectangle(width=1.5, height=2.0, corner_radius=0.62,
                            fill_opacity=1, stroke_width=0, fill_color=color)
    body.next_to(head, DOWN, buff=0.08)
    return VGroup(head, body).scale(scale)


def bubble(text, color=WHITE, fill="#1b1f2b", size=46, maxw=2.7):
    t = T(text, size=size, color=color, maxw=maxw, weight=BOLD)
    box = RoundedRectangle(width=t.width + 0.6, height=t.height + 0.46,
                           corner_radius=0.32, fill_color=fill, fill_opacity=0.96,
                           stroke_color=color, stroke_width=3)
    g = VGroup(box, t)
    g.age = 0.0
    g.life = 99.0
    return g


def make_blade(cx=2.6, cy=0.0, s=1.0):
    P = lambda x, y: np.array([cx + x, cy + y, 0.0])
    g = glow("#9fd0ff", radius=4.6, opacity=0.22, center=P(0, 0.2))
    blade = Polygon(P(-0.6, -3.4), P(0.6, -3.4), P(0.6, 2.4), P(0.0, 3.8),
                    P(-0.6, 2.4), fill_color=STEEL, fill_opacity=1,
                    stroke_color="#dfe8f1", stroke_width=3)
    fuller = Line(P(0.05, -3.0), P(0.05, 2.3), stroke_color="#5d6874", stroke_width=3)
    edge = Line(P(-0.6, -3.4), P(-0.6, 2.4), stroke_color=WHITE, stroke_width=5)
    guard = RoundedRectangle(width=2.5, height=0.38, corner_radius=0.12,
                             fill_color="#2b2f3a", fill_opacity=1,
                             stroke_color="#596273", stroke_width=2).move_to(P(0, -3.58))
    handle = Rectangle(width=0.55, height=1.5, fill_color="#3a2a22", fill_opacity=1,
                       stroke_color="#5a4638", stroke_width=2).move_to(P(0, -4.5))
    pommel = Circle(radius=0.3, fill_color="#2b2f3a", fill_opacity=1,
                    stroke_color="#596273", stroke_width=2).move_to(P(0, -5.3))
    grp = VGroup(g, blade, fuller, edge, handle, guard, pommel)
    if s != 1.0:
        grp.scale(s, about_point=P(0, 0))
    return grp


def snake_mobs(s, hp, op, drop, clk, tail, rest, hit):
    """Snake built from trackers: s=strike (0 rest, 1 hit), hp=health, op=opacity,
    drop=collapse, clk=slither clock."""

    def ends():
        sv, dp = s.get_value(), drop.get_value()
        h = rest + (hit - rest) * sv + DOWN * dp * 1.6
        t0 = tail + DOWN * dp * 0.4
        return t0, h

    def color():
        return interpolate_color(ManimColor(SNAKE_GREEN), ManimColor("#6b4a4a"),
                                 1.0 - hp.get_value())

    def curve(width, col, extra_op=1.0):
        t0, h = ends()
        v = h - t0
        u = v / np.linalg.norm(v)
        n = np.array([-u[1], u[0], 0.0])
        sv = min(1.0, max(0.0, s.get_value()))
        amp = 0.85 * (1 - 0.65 * sv) * (1 - 0.8 * drop.get_value())
        ph = clk.get_value()
        f = lambda t: t0 + v * t + n * amp * np.sin(2.8 * PI * t - ph) * (1 - t ** 3)
        c = ParametricFunction(f, t_range=[0, 1, 0.025], stroke_color=col,
                               stroke_width=width, stroke_opacity=op.get_value() * extra_op)
        c.set_cap_style(CapStyleType.ROUND)
        return c

    def body():
        col = color()
        dark = interpolate_color(col, ManimColor("#000000"), 0.55)
        light = interpolate_color(col, ManimColor("#ffffff"), 0.35)
        return VGroup(curve(54, dark), curve(42, col), curve(11, light, 0.7))

    def head():
        t0, h = ends()
        u = h - t0
        ang = math.atan2(u[1], u[0])
        col = color()
        o = op.get_value()
        e = Ellipse(width=1.1, height=0.7, fill_color=col, fill_opacity=o,
                    stroke_color=interpolate_color(col, ManimColor("#000000"), 0.55),
                    stroke_width=5, stroke_opacity=o)
        ux = np.array([math.cos(ang), math.sin(ang), 0.0])
        nx = np.array([-ux[1], ux[0], 0.0])
        eyes = VGroup()
        for sgn in (1, -1):
            c = h + ux * 0.17 + nx * 0.19 * sgn
            eyes.add(Circle(radius=0.085, fill_color=AMBER_C, fill_opacity=o,
                            stroke_width=0).move_to(c))
            eyes.add(Circle(radius=0.035, fill_color=BLACK, fill_opacity=o,
                            stroke_width=0).move_to(c + ux * 0.02))
        grp = VGroup(e.rotate(ang).move_to(h), eyes)
        return grp

    return VGroup(always_redraw(body), always_redraw(head))


def spray(origin, n, color, speed, seed, rmin=0.04, rmax=0.09, ang=(100, 260)):
    rng = pyrandom.Random(seed)
    dots, anims = [], []
    for _ in range(n):
        a = math.radians(rng.uniform(*ang))
        v = speed * rng.uniform(0.45, 1.0) * np.array([math.cos(a), math.sin(a), 0.0])
        d = Dot(origin, radius=rng.uniform(rmin, rmax), color=color)
        dots.append(d)
        anims.append(UpdateFromAlphaFunc(
            d, lambda m, a_, v=v, o=origin: m.move_to(o + v * a_ + DOWN * 1.9 * a_ * a_)
            .set_opacity(1 - a_ ** 2)))
    return dots, anims


class StopScene(Exception):
    pass


class MS(MovingCameraScene):
    """Base: dip-to-black in/out, drifting dust, time helper locked to frames."""
    K = 1

    def play(self, *a, **kw):
        if STOP_AT is not None and self.time >= STOP_AT - 1e-6:
            raise StopScene()
        super().play(*a, **kw)

    def at(self, t):
        if STOP_AT is not None:
            t = min(t, STOP_AT)
        d = t - self.time
        if d > 1.0 / FPS:
            self.wait(d)

    def add_dust(self, n=26, color=GREY_B):
        rng = pyrandom.Random(self.K * 7)
        dots = VGroup(*[
            Dot(radius=rng.uniform(0.012, 0.035), color=color)
            .set_opacity(rng.uniform(0.15, 0.5))
            .move_to([rng.uniform(-4.5, 4.5), rng.uniform(-8, 8), 0])
            for _ in range(n)])
        sp = [rng.uniform(0.08, 0.35) for _ in range(n)]

        def upd(m, dt):
            for d, v in zip(m, sp):
                d.shift(UP * v * dt)
                if d.get_y() > 8.2:
                    d.set_y(-8.2)

        dots.add_updater(upd)
        dots.set_z_index(1)
        self.add(dots)

    def construct(self):
        self.dur = sd(self.K)
        self.cover = Rectangle(width=60, height=60, stroke_width=0,
                               fill_color=BLACK, fill_opacity=1).set_z_index(1000)
        self.add(self.cover)
        self.add(self.camera.frame)
        self.add_dust()
        try:
            self.play(self.cover.animate.set_fill(opacity=0), run_time=0.5)
            self.remove(self.cover)
            self.scene()
            self.at(self.dur - 0.5)
            if not STILL:
                self.add(self.cover)
                self.play(self.cover.animate.set_fill(opacity=1), run_time=0.5)
            self.at(self.dur)
        except StopScene:
            return

    def scene(self):
        pass


# ================================================================= SCENE 1 ==
class Scene1(MS):
    K = 1

    def strike(self, th, k, hp_after):
        s, hp = self.s, self.hp
        self.at(th - 0.6)
        wind = max(0.1, min(0.3, th - self.time - 0.25))
        self.play(s.animate.set_value(-0.35), run_time=wind, rate_func=smooth)
        self.play(s.animate.set_value(1.0), run_time=0.25, rate_func=rush_into)
        # impact
        dots, anims = spray(self.hit_pt, 16, BLOOD, 2.6, 100 + k)
        sp_d, sp_a = spray(self.hit_pt, 8, "#ffe9a8", 3.2, 200 + k, 0.02, 0.05, (60, 300))
        self.add(*dots, *sp_d)
        streak = Line(self.hit_pt + RIGHT * 0.03 * k, self.hit_pt + RIGHT * 0.03 * k + DOWN * (0.9 + 0.35 * k),
                      stroke_color=BLOOD, stroke_width=7)
        home = self.blade_home
        shake = UpdateFromAlphaFunc(
            self.blade, lambda m, a: m.move_to(home + RIGHT * 0.14 * math.sin(a * 34) * (1 - a)))
        flash = UpdateFromAlphaFunc(
            self.flash, lambda m, a: m.set_fill(opacity=0.24 * (1 - a)))
        self.play(s.animate.set_value(0.12), hp.animate.set_value(hp_after),
                  Create(streak), shake, flash, *anims, *sp_a,
                  run_time=0.95, rate_func=linear)
        self.remove(*dots, *sp_d)

    def scene(self):
        cx = 2.6
        self.blade = make_blade(cx, 0.0)
        self.blade_home = self.blade.get_center()
        self.hit_pt = np.array([cx - 0.6, 0.25, 0.0])
        self.s, self.hp = ValueTracker(0), ValueTracker(1)
        op, drop, clk = ValueTracker(0), ValueTracker(0), ValueTracker(0)
        self.add(self.s, self.hp, op, drop, clk)
        clk.add_updater(lambda m, dt: m.increment_value(dt * 2.4))
        self.flash = Rectangle(width=60, height=60, stroke_width=0, fill_color=RED,
                               fill_opacity=0).set_z_index(900)
        self.add(self.flash)
        snake = snake_mobs(self.s, self.hp, op, drop, clk,
                           np.array([-3.9, -2.6, 0.0]), np.array([-1.3, 0.9, 0.0]),
                           np.array([cx - 0.95, 0.25, 0.0]))
        title = T("THE BATTLE\nTHAT DESTROYS\nYOU", size=118, t2c={"YOU": RED})
        title.move_to([0, 5.3, 0]).set_z_index(80)
        self.camera.frame.add_updater(lambda f, dt: f.scale(1 - 0.006 * dt))

        t0 = lt(1, 0)
        self.at(t0)
        self.play(FadeIn(title, shift=UP * 0.3), FadeIn(self.blade, shift=UP * 0.4), run_time=0.9)
        self.add(snake)
        self.play(op.animate.set_value(1), run_time=1.0)
        hits = [t - ss(1) for t in strike_abs()]
        self.at(hits[0] - 1.8)
        self.play(FadeOut(title, shift=UP * 0.3), run_time=0.6)
        for k, (th, hpv) in enumerate(zip(hits, [0.76, 0.52, 0.30, 0.10])):
            self.strike(th, k, hpv)
        # the snake gives out
        self.play(self.hp.animate.set_value(0.0), drop.animate.set_value(1.0),
                  self.s.animate.set_value(0.55), op.animate.set_value(0.0),
                  run_time=2.2, rate_func=smooth)


# ================================================================= SCENE 2 ==
class Scene2(MS):
    K = 2

    def scene(self):
        left = person(CYAN_C, 1.15).move_to([-2.5, -1.7, 0])
        right = person(RED, 1.15).move_to([2.5, -1.7, 0])
        ring = Circle(radius=0.2, stroke_color=RED, stroke_width=10).move_to([0, 1.5, 0])
        self.at(lt(2, 0))
        self.play(ring.animate.scale(22).set_stroke(opacity=0), GrowFromCenter(left),
                  GrowFromCenter(right), run_time=1.5, rate_func=ease_out_quad)
        self.remove(ring)

        title = T("HUMANS DO\nTHIS TOO.", size=118).move_to([0, 5.3, 0]).set_z_index(80)
        self.at(lt(2, 1))
        self.play(FadeIn(title, shift=UP * 0.3), run_time=0.7)

        en = ValueTracker(1.0)
        self.add(en)

        def bar():
            e = max(0.001, en.get_value())
            col = interpolate_color(ManimColor(RED), ManimColor(GREEN), min(1, e * 1.3))
            fill = Rectangle(width=2.4 * e, height=0.3, stroke_width=0,
                             fill_color=col, fill_opacity=1)
            fill.move_to([-2.5 - 1.2 + 1.2 * e, 0.55, 0])
            frame = Rectangle(width=2.4, height=0.3, stroke_color=WHITE, stroke_width=3,
                              fill_opacity=0).move_to([-2.5, 0.55, 0])
            return VGroup(fill, frame)

        self.add(always_redraw(bar))

        texts = ["You never listen", "That's not true!", "Typical.", "Prove it.",
                 "Whatever.", "You're wrong", "Seen 2:14 AM", "WHY?!", "..."]
        bt = [t - ss(2) for t in bubble_times2()]
        vig = Rectangle(width=60, height=60, stroke_width=0, fill_color=BLACK,
                        fill_opacity=0).set_z_index(50)
        self.add(vig)
        for j, (tj, tx) in enumerate(zip(bt, texts)):
            self.at(tj)
            side = -1 if j % 2 else 1
            col = RED if side == 1 else CYAN_C
            b = bubble(tx, color=col)
            b.life = 5.2
            b.move_to([side * 1.0, 0.6, 0])
            b.set_z_index(20)

            def rise(m, dt):
                m.age += dt
                m.shift(UP * 0.55 * dt)
                if m.age > m.life - 1.0:
                    m.set_opacity(max(0.0, (m.life - m.age)))

            b.add_updater(rise)
            self.play(FadeIn(b, shift=UP * 0.3, scale=0.7), run_time=0.35)
            if j == 3:
                self.play(en.animate.set_value(0.5), left.animate.stretch(0.93, 1, about_edge=DOWN),
                          run_time=1.2)
            if j == 5:
                badges = VGroup()
                for (x, y, n) in [(-3.6, 0.2, "99+"), (-1.5, 0.3, "12"), (-3.3, -0.5, "7")]:
                    c = Circle(radius=0.38, fill_color=RED, fill_opacity=1, stroke_width=0).move_to([x, y, 0])
                    badges.add(VGroup(c, T(n, size=60, maxw=0.55).move_to(c)))
                badges.set_z_index(30)
                self.play(LaggedStart(*[GrowFromCenter(x) for x in badges], lag_ratio=0.25), run_time=0.9)
            if j == 6:
                moon = Difference(Circle(radius=0.6), Circle(radius=0.5).shift(RIGHT * 0.28),
                                  fill_color="#ffe9a8", fill_opacity=1, stroke_width=0)
                moon.move_to([-3.2, 3.6, 0])
                clock = T("3:07 AM", size=80, color="#ffe9a8", maxw=3.2).move_to([-0.7, 3.6, 0])
                self.play(FadeIn(moon, scale=0.6), FadeIn(clock, shift=RIGHT * 0.3),
                          en.animate.set_value(0.12), left.animate.set_color(GREY_D),
                          vig.animate.set_fill(opacity=0.35), run_time=1.1)


# ================================================================= SCENE 3 ==
class Scene3(MS):
    K = 3

    def build_brain(self):
        def f(t):
            y = 2.05 * math.sin(t) * (1.0 if math.sin(t) > 0 else 0.8)
            return np.array([2.75 * math.cos(t) * (1 + 0.06 * math.sin(7 * t)),
                             y * (1 + 0.05 * math.cos(6 * t)), 0.0])

        outline = ParametricFunction(f, t_range=[0, TAU, 0.02], stroke_color=CYAN_C,
                                     stroke_width=6, fill_color=CYAN_C, fill_opacity=0.08)
        folds = VGroup(Line([0, 1.95, 0], [0, -0.7, 0], stroke_color=CYAN_C, stroke_width=3, stroke_opacity=0.5))
        for (a, b, ang) in [((-2.3, 0.4), (-0.7, 0.9), 0.8), ((-2.0, -0.5), (-0.6, -0.2), -0.7),
                            ((-1.7, 1.3), (-0.5, 1.6), 0.6), ((-2.4, -0.9), (-1.2, -1.2), 0.5)]:
            for sg in (1, -1):
                folds.add(ArcBetweenPoints([sg * a[0], a[1], 0], [sg * b[0], b[1], 0],
                                           angle=ang * sg, stroke_color=CYAN_C,
                                           stroke_width=3, stroke_opacity=0.5))
        rng = pyrandom.Random(5)
        pts = []
        while len(pts) < 26:
            p = np.array([rng.uniform(-2.4, 2.4), rng.uniform(-1.5, 1.7), 0.0])
            if (p[0] / 2.4) ** 2 + (p[1] / 1.75) ** 2 < 1 and all(np.linalg.norm(p - q) > 0.55 for q in pts):
                pts.append(p)
        src = np.array([0.0, -0.9, 0.0])
        pts.append(src)
        nodes = [Dot(p, radius=0.09, color=CYAN_C) for p in pts]
        edges = []
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                if np.linalg.norm(pts[i] - pts[j]) < 1.5:
                    edges.append(Line(pts[i], pts[j], stroke_color=CYAN_C,
                                      stroke_width=1.6, stroke_opacity=0.35))
        nodes[-1].scale(1.8).set_color(AMBER_C)
        grp = VGroup(outline, folds, VGroup(*edges), VGroup(*nodes))
        grp.scale(1.12).move_to([0, 1.3, 0])
        return grp, edges, nodes

    def scene(self):
        title = T("WHY DOES WALKING\nAWAY FEEL\nLIKE LOSING?", size=104, t2c={"LOSING?": RED})
        title.move_to([0, 5.4, 0]).set_z_index(80)
        self.at(lt(3, 0))
        self.play(FadeIn(title, shift=UP * 0.3), run_time=0.8)

        brain, edges, nodes = self.build_brain()
        halo = glow(CYAN_C, radius=4.2, opacity=0.25, center=brain.get_center())
        self.at(lt(3, 1))
        self.play(FadeIn(halo), Create(brain[0]), FadeIn(brain[1]), FadeIn(brain[2]),
                  FadeIn(brain[3]), run_time=2.0)
        label = T("THREAT CENTER", size=48, color=AMBER_C, maxw=3.6)
        src = nodes[-1].get_center()
        label.move_to(brain.get_bottom() + DOWN * 0.45)
        self.play(FadeIn(label), run_time=0.5)

        # an insult flies in and hits the brain
        hit = brain_hit_abs() - ss(3)
        ins = bubble("You're wrong. Again.", color=RED, size=50, maxw=3.6).set_z_index(40)
        ins.move_to([-5.6, 4.0, 0])
        self.at(hit - 1.2)
        self.add(ins)
        self.play(ins.animate.move_to(src + LEFT * 0.4), run_time=1.1, rate_func=rush_into)
        self.play(FadeOut(ins, scale=1.6), run_time=0.3)

        # the threat signal spreads
        order = sorted(range(len(nodes)), key=lambda i: np.linalg.norm(nodes[i].get_center() - src))
        eo = sorted(range(len(edges)), key=lambda i: min(
            np.linalg.norm(edges[i].get_start() - src), np.linalg.norm(edges[i].get_end() - src)))
        self.play(
            LaggedStart(*[nodes[i].animate.set_color(RED).scale(1.5) for i in order], lag_ratio=0.05),
            LaggedStart(*[edges[i].animate.set_stroke(color=RED, opacity=0.9, width=3) for i in eo],
                        lag_ratio=0.012),
            halo.animate.set_color(RED), run_time=2.2)

        names = ["ANGER", "EGO", "DEFENSIVENESS", "THE NEED TO PROVE A POINT"]
        pills = VGroup()
        for n in names:
            t = T(n, size=64, maxw=6.6)
            box = RoundedRectangle(width=t.width + 0.8, height=t.height + 0.5, corner_radius=0.3,
                                   fill_color=RED, fill_opacity=0.2, stroke_color=RED, stroke_width=3)
            pills.add(VGroup(box, t))
        pills.arrange(DOWN, buff=0.28).move_to([0, -4.3, 0])
        self.at(max(self.time, le(3, 2) - 1.2))
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.3, scale=0.85) for p in pills], lag_ratio=0.3),
                  run_time=2.0)
        self.at(lt(3, 3))
        self.play(Indicate(title, color=RED, scale_factor=1.06), run_time=1.2)


# ================================================================= SCENE 4 ==
class Scene4(MS):
    K = 4

    def scene(self):
        ctr = np.array([0.0, -1.3, 0.0])
        me = person(GREY_B, 1.4).move_to(ctr).set_z_index(20)
        rx, ry, orb = ValueTracker(2.5), ValueTracker(4.2), ValueTracker(0)
        dark = Rectangle(width=60, height=60, stroke_width=0, fill_color=BLACK,
                         fill_opacity=0).set_z_index(40)
        self.add(rx, ry, orb, dark)
        orb.add_updater(lambda m, dt: m.increment_value(dt * 0.55))
        rings = VGroup(*[Ellipse(width=2 * 2.5 * f, height=2 * 4.2 * f, stroke_color=RED,
                                 stroke_width=2, stroke_opacity=0.35).move_to(ctr) for f in (1.0, 0.82)])
        words = ["WRONG!", "Prove it.", "Typical.", "Reply now!", "Explain!", "Say sorry!",
                 "Last word?", "You always..."]
        bubs = VGroup()
        for i, w in enumerate(words):
            b = bubble(w, color=RED if i % 2 == 0 else CYAN_C, size=48, maxw=2.3).set_z_index(10)
            b.base = TAU * i / len(words)

            def orbit(m):
                a = m.base + orb.get_value()
                m.move_to(ctr + np.array([rx.get_value() * math.cos(a), ry.get_value() * math.sin(a), 0.0]))

            b.add_updater(orbit)
            bubs.add(b)
        self.at(lt(4, 0))
        self.play(GrowFromCenter(me), FadeIn(rings), LaggedStart(*[FadeIn(b, scale=0.5) for b in bubs],
                                                                   lag_ratio=0.12), run_time=1.8)
        self.at(lt(4, 1))
        self.play(rx.animate.set_value(1.9), ry.animate.set_value(3.3),
                  dark.animate.set_fill(opacity=0.45), rings.animate.scale(0.76), run_time=2.0)
        title = T("NOT EVERY\nDISAGREEMENT\nDESERVES A\nRESPONSE.", size=112,
                  t2c={"RESPONSE.": RED}).move_to([0, 5.6, 0]).set_z_index(80)
        self.at(lt(4, 2))
        self.play(FadeIn(title, shift=UP * 0.3), run_time=0.8)
        for p in pulse_abs4():
            self.at(p - ss(4))
            self.play(LaggedStart(*[Indicate(b, color=RED, scale_factor=1.25) for b in bubs],
                                  lag_ratio=0.08), run_time=1.4)


# ================================================================= SCENE 5 ==
class Scene5(MS):
    K = 5

    def panel(self, y, h, label):
        box = RoundedRectangle(width=8.0, height=h, corner_radius=0.35, fill_color=PANEL,
                               fill_opacity=0.9, stroke_color="#2a3042", stroke_width=2).move_to([0, y, 0])
        lab = T(label, size=76, color=WHITE, maxw=5.5).move_to([0, y + h / 2 - 0.55, 0])
        return VGroup(box, lab)

    def scene(self):
        spd, ck, dy = ValueTracker(0.04), ValueTracker(0), ValueTracker(0)
        bat, chaos, ph = ValueTracker(1.0), ValueTracker(0), ValueTracker(0)
        self.add(spd, ck, dy, bat, chaos, ph)
        ck.add_updater(lambda m, dt: m.increment_value(dt * spd.get_value()))
        dy.add_updater(lambda m, dt: m.increment_value(dt * spd.get_value() * 9))
        ph.add_updater(lambda m, dt: m.increment_value(dt * 2.0))

        # TIME panel (clock + calendar)
        p1 = self.panel(4.7, 4.3, "YOUR TIME")
        cc = np.array([-2.0, 4.1, 0.0])
        face = Circle(radius=1.25, stroke_color=WHITE, stroke_width=6, fill_color="#0b0d14",
                      fill_opacity=1).move_to(cc)
        ticks = VGroup(*[Line(cc + 1.05 * np.array([math.sin(i * TAU / 12), math.cos(i * TAU / 12), 0]),
                              cc + 1.18 * np.array([math.sin(i * TAU / 12), math.cos(i * TAU / 12), 0]),
                              stroke_color=WHITE, stroke_width=4) for i in range(12)])

        def hands():
            a = TAU * ck.get_value()
            m = Line(cc, cc + 0.95 * np.array([math.sin(a), math.cos(a), 0]), stroke_color=WHITE, stroke_width=6)
            h = Line(cc, cc + 0.6 * np.array([math.sin(a / 12), math.cos(a / 12), 0]), stroke_color=AMBER_C, stroke_width=9)
            return VGroup(m, h, Dot(cc, radius=0.08, color=RED))

        cal_c = np.array([2.2, 3.9, 0.0])
        cal = VGroup(
            RoundedRectangle(width=2.5, height=2.7, corner_radius=0.18, fill_color="#e9edf2",
                             fill_opacity=1, stroke_width=0).move_to(cal_c),
            Rectangle(width=2.5, height=0.7, fill_color=RED, fill_opacity=1,
                      stroke_width=0).move_to(cal_c + UP * 1.0))
        months = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

        def caltext():
            v = int(dy.get_value())
            mo = T(months[(v // 30) % 12], size=60, color=WHITE, maxw=1.2).move_to(cal_c + UP * 1.0)
            dn = T(str(v % 30 + 1), size=150, color="#14161d", maxw=1.5).move_to(cal_c + DOWN * 0.3)
            return VGroup(mo, dn)

        self.at(lt(5, 0))
        self.play(FadeIn(p1, shift=UP * 0.2), FadeIn(face), FadeIn(ticks), FadeIn(cal), run_time=1.0)
        self.add(always_redraw(hands), always_redraw(caltext))

        # ENERGY panel (battery)
        p2 = self.panel(-0.4, 3.8, "YOUR ENERGY")
        bc = np.array([-0.15, -1.1, 0.0])
        shell = RoundedRectangle(width=5.4, height=2.0, corner_radius=0.3, stroke_color=WHITE,
                                 stroke_width=7, fill_opacity=0).move_to(bc)
        nub = Rectangle(width=0.3, height=0.8, fill_color=WHITE, fill_opacity=1,
                        stroke_width=0).move_to(bc + RIGHT * 2.85)

        def bars():
            v = bat.get_value() * 5
            col = GREEN if bat.get_value() > 0.5 else (AMBER_C if bat.get_value() > 0.25 else RED)
            g = VGroup()
            for i in range(5):
                f = max(0.0, min(1.0, v - i))
                if f <= 0.02:
                    continue
                w = 0.84 * f
                g.add(Rectangle(width=w, height=1.4, fill_color=col, fill_opacity=1,
                                stroke_width=0).move_to(bc + np.array([-2.15 + i * 0.97 - 0.42 + w / 2, 0, 0])))
            return g

        self.at(lt(5, 2))
        self.play(FadeIn(p2, shift=UP * 0.2), FadeIn(shell), FadeIn(nub), run_time=0.8)
        self.add(always_redraw(bars))
        self.play(bat.animate.set_value(0.6), run_time=max(0.5, le(5, 2) - self.time), rate_func=linear)

        # clock and calendar run away
        self.at(lt(5, 3))
        self.play(spd.animate.set_value(3.0), bat.animate.set_value(0.22),
                  run_time=max(1.0, le(5, 3) - self.time), rate_func=ease_in_quad)

        # PEACE panel
        p3 = self.panel(-5.2, 3.0, "YOUR PEACE")
        wy = -5.9

        def wave():
            c = chaos.get_value()
            col = interpolate_color(ManimColor(CYAN_C), ManimColor(RED), c)
            f = lambda x: np.array([x, wy + (0.28 + 0.2 * c) * math.sin(2.2 * x + ph.get_value())
                                    + c * (0.45 * math.sin(7.3 * x + 1.7 * ph.get_value())
                                           + 0.3 * math.sin(13 * x - 2 * ph.get_value())), 0.0])
            return ParametricFunction(f, t_range=[-3.5, 3.5, 0.05], stroke_color=col, stroke_width=7)

        self.at(lt(5, 4))
        self.play(FadeIn(p3, shift=UP * 0.2), run_time=0.8)
        self.add(always_redraw(wave))
        self.at(lt(5, 5))
        self.play(chaos.animate.set_value(1.0), bat.animate.set_value(0.05),
                  run_time=max(1.0, le(5, 5) - self.time - 0.4), rate_func=ease_in_quad)


# ================================================================= SCENE 6 ==
class Scene6(MS):
    K = 6

    def scene(self):
        hz = 1.5
        sky = VGroup(*[Rectangle(width=12, height=0.3, stroke_width=0, fill_opacity=1,
                                 fill_color=interpolate_color(ManimColor("#ff9a5a"), ManimColor("#0a0f1e"),
                                                              (i / 28.0) ** 0.7)).move_to([0, hz + 0.15 + 0.3 * i, 0])
                       for i in range(28)])
        sun = glow("#ffcf8a", radius=4.8, opacity=0.55, center=[0, hz, 0])
        disk = Circle(radius=0.75, fill_color="#fff1cf", fill_opacity=1, stroke_width=0).move_to([0, hz + 0.1, 0])
        ground = Rectangle(width=12, height=10, stroke_width=0, fill_color="#0a0c12",
                           fill_opacity=1).move_to([0, hz - 5.0, 0])
        road = Polygon([-4.2, -8, 0], [4.2, -8, 0], [0.3, hz, 0], [-0.3, hz, 0],
                       fill_color="#1a1d27", fill_opacity=1, stroke_width=0)
        dashes = VGroup(*[Polygon([-0.03 - 0.1 * (1 - p), -8 + 9.5 * p, 0], [0.03 + 0.1 * (1 - p), -8 + 9.5 * p, 0],
                                  [0.02 + 0.07 * (1 - p), -8 + 9.5 * p + 0.5 * (1 - p) + 0.08, 0],
                                  [-0.02 - 0.07 * (1 - p), -8 + 9.5 * p + 0.5 * (1 - p) + 0.08, 0],
                                  fill_color="#c9ccd6", fill_opacity=0.7, stroke_width=0)
                          for p in (0.04, 0.16, 0.3, 0.46, 0.66, 0.85)])
        world = VGroup(sky, sun, disk, ground, road, dashes).set_z_index(2)
        night = Rectangle(width=60, height=60, stroke_width=0, fill_color="#05060a",
                          fill_opacity=0.93).set_z_index(30)
        redcast = Rectangle(width=60, height=60, stroke_width=0, fill_color=RED,
                            fill_opacity=0.16).set_z_index(31)
        self.add(world, night, redcast)

        ph = ValueTracker(0)
        self.add(ph)
        ph.add_updater(lambda m, dt: m.increment_value(dt * 5.0))
        head = Circle(radius=0.34, fill_color="#0d0f14", fill_opacity=1, stroke_color="#ffd29a", stroke_width=3)
        torso = RoundedRectangle(width=0.95, height=1.35, corner_radius=0.4, fill_color="#0d0f14",
                                 fill_opacity=1, stroke_color="#ffd29a", stroke_width=3)
        head.next_to(torso, UP, buff=0.07)
        top = VGroup(head, torso)
        top.scale(1.5).move_to([0, -4.6, 0]).set_z_index(40)

        def legs():
            b = torso.get_bottom()
            w = torso.width
            L = torso.height * 0.95
            sw = math.sin(ph.get_value())
            a = Line(b + LEFT * w * 0.2, b + LEFT * w * 0.2 + np.array([sw * w * 0.45, -L, 0]))
            c = Line(b + RIGHT * w * 0.2, b + RIGHT * w * 0.2 + np.array([-sw * w * 0.45, -L, 0]))
            g = VGroup(a, c).set_stroke("#0d0f14", width=w * 26)
            for m in g:
                m.set_cap_style(CapStyleType.ROUND)
            return g.set_z_index(39)

        noise = VGroup()
        rng = pyrandom.Random(3)
        spots = [(-2.6, 1.5), (2.6, 1.0), (-2.4, -2.2), (2.5, -1.6), (0.0, 3.0), (-2.7, -5.2), (2.4, -5.0)]
        for (x, y), w in zip(spots, ["WRONG!", "Reply!", "Explain!", "Typical.", "Prove it.", "Whatever.", "WHY?!"]):
            noise.add(bubble(w, color=RED, size=46, maxw=2.3).move_to([x, y, 0]).set_z_index(35))

        self.at(lt(6, 0) - 0.4)
        self.add(always_redraw(legs))
        self.play(FadeIn(top, shift=UP * 0.3), LaggedStart(*[FadeIn(b, scale=0.6) for b in noise], lag_ratio=0.1),
                  run_time=1.0)
        self.at(lt(6, 0) + 0.6)
        # silence: the noise disappears, the light returns
        self.play(LaggedStart(*[FadeOut(b, scale=0.6) for b in noise], lag_ratio=0.12),
                  redcast.animate.set_fill(opacity=0.0), night.animate.set_fill(opacity=0.6), run_time=1.8)
        total = le(6, 2) + 0.2 - self.time
        title = T("WALKING AWAY\nIS NOT\nWEAKNESS.", size=116, t2c={"WEAKNESS.": AMBER_C}).move_to([0, 5.3, 0]).set_z_index(80)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=0.7)
        self.play(top.animate.move_to([0, 0.9, 0]).scale(0.26), night.animate.set_fill(opacity=0.0),
                  run_time=max(4.0, total - 0.7), rate_func=smooth)


# ================================================================= SCENE 7 ==
def logo_icon(r=0.9):
    ring = Circle(radius=r, stroke_color=CYAN_C, stroke_width=9)
    inner = Circle(radius=r * 0.55, stroke_color=WHITE, stroke_width=5)
    dot = Dot(radius=r * 0.16, color=CYAN_C)
    cross = VGroup(*[Line(r * 0.72 * d, r * 1.25 * d, stroke_color=CYAN_C, stroke_width=7)
                     for d in (UP, DOWN, LEFT, RIGHT)])
    return VGroup(ring, inner, dot, cross)


class Scene7(MS):
    K = 7

    def scene(self):
        cone = Polygon([-0.7, 8, 0], [0.7, 8, 0], [3.9, -4.6, 0], [-3.9, -4.6, 0], fill_color=WHITE,
                       fill_opacity=0.09, stroke_width=0)
        pool = Ellipse(width=8, height=1.4, fill_color=WHITE, fill_opacity=0.12, stroke_width=0).move_to([0, -4.6, 0])
        fl = ValueTracker(0)
        self.add(fl)
        fl.add_updater(lambda m, dt: m.increment_value(dt))
        cone.add_updater(lambda m: m.set_fill(opacity=0.085 + 0.012 * math.sin(fl.get_value() * 3.1)))
        spot = VGroup(cone, pool).set_z_index(2)
        self.at(lt(7, 0))
        self.play(FadeIn(spot), run_time=1.2)

        lines = VGroup(T("NOT EVERY", size=130), T("BATTLE", size=130),
                       T("DESERVES YOU.", size=130, t2c={"YOU.": RED})).arrange(DOWN, buff=0.3)
        lines.move_to([0, 1.8, 0]).set_z_index(10)
        self.at(lt(7, 1))
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.3) for l in lines], lag_ratio=0.5), run_time=2.2)

        # logo
        icon = logo_icon(0.95).move_to([0, 2.4, 0]).set_z_index(10)
        word = T("MindScope", size=130, t2c={"Scope": CYAN_C}).move_to([0, 0.1, 0]).set_z_index(10)
        aura = glow(CYAN_C, radius=3.2, opacity=0.3, center=[0, 2.4, 0]).set_z_index(5)
        self.at(lt(7, 2) - 0.2)
        self.play(FadeOut(lines, shift=UP * 0.3), spot.animate.set_opacity(0.35), run_time=0.8)
        self.play(Create(icon), FadeIn(aura), run_time=1.0)
        self.play(FadeIn(word, shift=UP * 0.2), run_time=0.7)
        tag = T("Explore Ideas.\nUnderstand the World.", size=76, color=GREY_B, weight=NORMAL, buff=0.2)
        tag.move_to([0, -2.4, 0]).set_z_index(10)
        self.at(lt(7, 3))
        self.play(FadeIn(tag, shift=UP * 0.3), run_time=1.0)


# ================================================================ THUMBNAIL ==
class Thumb(Scene):
    def construct(self):
        self.add(glow(RED, radius=7.0, opacity=0.35, center=[4.5, 0.5, 0]))
        cx = -2.6
        blade = make_blade(cx, -0.2, 0.7)
        self.add(blade)
        s, hp, op, drop, clk = (ValueTracker(0.95), ValueTracker(0.45), ValueTracker(1),
                                ValueTracker(0), ValueTracker(0.8))
        self.add(s, hp, op, drop, clk)
        hit = np.array([cx - 0.6 * 0.7 - 0.32, -0.2 + 0.18, 0.0])
        snake = snake_mobs(s, hp, op, drop, clk, np.array([-7.4, -2.6, 0.0]),
                           np.array([-4.6, 1.2, 0.0]), hit)
        self.add(snake)
        rng = pyrandom.Random(9)
        for _ in range(14):
            a = math.radians(rng.uniform(100, 260))
            v = rng.uniform(0.3, 1.6) * np.array([math.cos(a), math.sin(a), 0.0])
            self.add(Dot(hit + np.array([0.3, 0, 0]) + v, radius=rng.uniform(0.04, 0.1), color=BLOOD))
        txt = T("IS THIS\nBATTLE\nWORTH IT?", size=120, maxw=7.6, t2c={"WORTH IT?": RED})
        txt.move_to([4.2, 0.4, 0])
        tag = T("MINDSCOPE", size=44, color=CYAN_C, maxw=3.2).move_to([5.6, -3.8, 0])
        self.add(txt, tag)


# =========================================================== AUDIO (NUMPY) ==
def write_wav(path, arr):
    a = np.clip(arr, -1, 1)
    if a.ndim == 1:
        a = a[:, None]
    pcm = (a * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(pcm.shape[1])
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def read_wav(path):
    with wave.open(path, "rb") as w:
        n, ch = w.getnframes(), w.getnchannels()
        a = np.frombuffer(w.readframes(n), dtype="<i2").astype(np.float32) / 32767.0
    return a.reshape(-1, ch)


def decode_any(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1",
                        "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def cmd_voice(offline=False):
    lines_dir = os.path.join(AUDIO, "lines")
    os.makedirs(lines_dir, exist_ok=True)
    paths = []
    if not offline:
        import asyncio
        import edge_tts

        async def run():
            for i, (_, text) in enumerate(SCRIPT):
                p = os.path.join(lines_dir, "l%02d.mp3" % i)
                for attempt in range(3):
                    try:
                        await edge_tts.Communicate(text, EDGE_VOICE, rate=EDGE_RATE).save(p)
                        break
                    except Exception as e:
                        if attempt == 2:
                            raise
                        print("retry line", i, e)
                paths.append(p)
                print("voice line", i + 1, "/", len(SCRIPT))

        asyncio.run(run())
    else:
        import soundfile as sf
        from kokoro_onnx import Kokoro
        mdir = os.environ.get("KOKORO_DIR", os.path.join(HERE, "models"))
        kk = Kokoro(os.path.join(mdir, "kokoro-v1.0.onnx"), os.path.join(mdir, "voices-v1.0.bin"))
        for i, (_, text) in enumerate(SCRIPT):
            p = os.path.join(lines_dir, "l%02d.wav" % i)
            samples, rate = kk.create(text, voice="am_michael", speed=0.92, lang="en-us")
            sf.write(p, samples, rate)
            paths.append(p)
            print("voice line", i + 1, "/", len(SCRIPT))

    clips = [decode_any(p) for p in paths]
    tl = make_timeline([len(c) / float(SR) for c in clips])
    n = int((tl["total"] + 0.5) * SR)
    voice = np.zeros(n, np.float32)
    for ln, c in zip(tl["lines"], clips):
        i0 = int(ln["start"] * SR)
        voice[i0:i0 + len(c)] += c[:max(0, n - i0)]
    peak = float(np.max(np.abs(voice))) or 1.0
    voice *= 0.9 / peak
    with open(os.path.join(HERE, "timeline.json"), "w") as f:
        json.dump(tl, f, indent=2)
    write_wav(os.path.join(AUDIO, "voiceover.wav"), voice)
    os.makedirs(OUT, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(AUDIO, "voiceover.wav"),
                    "-b:a", "192k", os.path.join(OUT, "voiceover.mp3")], check=True)

    def fmt(x):
        h, m, s = int(x // 3600), int((x % 3600) // 60), x % 60
        return ("%02d:%02d:%06.3f" % (h, m, s)).replace(".", ",")

    with open(os.path.join(OUT, "subtitles.srt"), "w") as f:
        for k, ln in enumerate(tl["lines"], 1):
            f.write("%d\n%s --> %s\n%s\n\n" % (k, fmt(ln["start"]), fmt(ln["end"] + 0.1), ln["text"]))
    print("narration timeline: %.1f s total" % tl["total"])


def _decay(n, rate):
    return np.exp(-rate * np.arange(n) / SR).astype(np.float32)


def _tone(freq, dur, rate, partials=(1.0,)):
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = np.zeros(n, np.float32)
    for k, a in enumerate(partials, 1):
        sig += (a * np.sin(2 * np.pi * freq * k * t)).astype(np.float32)
    return sig * _decay(n, rate)


def _mixsum(*sigs):
    """Add signals of different lengths."""
    n = max(len(s) for s in sigs)
    out = np.zeros(n, np.float32)
    for s in sigs:
        out[:len(s)] += s
    return out


def _place(buf, sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i < 0 or i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    seg = sig[:j - i] * gain
    buf[i:j, 0] += seg * (1.0 - max(0.0, pan))
    buf[i:j, 1] += seg * (1.0 + min(0.0, pan))


def _whoosh(dur=1.1, seed=1):
    n = int(dur * SR)
    rng = np.random.RandomState(seed)
    t = np.arange(n) / SR
    f = 150 + 1800 * (t / dur) ** 2
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return ((0.5 * np.sin(ph) + 0.5 * rng.randn(n) * 0.5) * env).astype(np.float32) * 0.5


def cmd_music():
    os.makedirs(AUDIO, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    total = TL["total"] + 0.5
    N = int(total * SR)
    t = np.arange(N) / float(SR)
    T6 = ss(6) - 0.3
    wt = np.clip(1.0 - (t - (T6 - 0.5)) / 3.0, 0, 1).astype(np.float32)
    wr = 1.0 - wt

    def pad(freqs, lfo, harm=0.25):
        sig = np.zeros(N, np.float32)
        for f in freqs:
            for d in (-0.18, 0.0, 0.18):
                sig += np.sin(2 * np.pi * (f + d) * t).astype(np.float32)
            sig += harm * np.sin(2 * np.pi * f * 2 * t).astype(np.float32)
        return sig * (0.8 + 0.2 * np.sin(2 * np.pi * lfo * t)).astype(np.float32) / (len(freqs) * 3.0)

    tension = pad([55.0, 82.41, 110.0, 130.81, 116.54], 0.11)
    tension += 0.5 * pad([220.0, 233.08], 0.07, 0.0) * np.clip((t - ss(3)) / 20.0, 0, 1).astype(np.float32)
    resolve = pad([65.41, 130.81, 164.81, 196.0, 261.63, 329.63], 0.09, 0.3)
    mono = tension * wt * 0.9 + resolve * wr * 1.0
    # swell into the logo
    sw = np.clip((t - ss(7)) / 4.0, 0, 1).astype(np.float32)
    mono *= (1.0 + 0.35 * sw)
    fade = np.minimum(1.0, t / 2.0) * np.minimum(1.0, np.maximum(0.0, (total - t)) / 2.2)
    mono *= fade.astype(np.float32)

    music = np.zeros((N, 2), np.float32)
    music[:, 0] = mono
    music[:, 1] = np.roll(mono, int(0.012 * SR))
    # heartbeat that speeds up during the tension
    bt, bpm = 5.0, 58.0
    while bt < T6:
        for off, g in ((0.0, 0.55), (0.26, 0.38)):
            n = int(0.35 * SR)
            tt = np.arange(n) / SR
            thump = np.sin(2 * np.pi * (48 + 40 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)
            _place(music, thump.astype(np.float32), bt + off, g)
        bpm = min(104.0, bpm + 1.4)
        bt += 60.0 / bpm
    # bells after the turning point
    notes = [523.25, 659.25, 783.99, 987.77, 783.99, 659.25]
    bt, k = ss(6) + 0.2, 0
    while bt < total - 2.5:
        _place(music, _tone(notes[k % 6], 2.2, 2.6, (1.0, 0.35, 0.12)), bt, 0.10, pan=0.4 * (-1) ** k)
        k += 1
        bt += 0.62
    # simple reverb
    for dly, g in ((0.29, 0.30), (0.47, 0.22), (0.73, 0.15)):
        d = int(dly * SR)
        music[d:] += music[:-d] * g
    music *= 0.8 / max(1e-6, float(np.max(np.abs(music))))
    write_wav(os.path.join(OUT, "music.wav"), music)

    sfx = np.zeros((N, 2), np.float32)
    for k in range(2, 8):
        _place(sfx, _whoosh(1.1, k), ss(k) - 0.55, 0.55)
    for tt_ in strike_abs():
        clang = _mixsum(_tone(1180, 1.2, 5.0, (1.0, 0.6, 0.35, 0.2)), _tone(1930, 0.8, 7.0, (0.5, 0.3)))
        thud = _tone(70, 0.5, 9.0)
        _place(sfx, _mixsum(clang * 0.45, thud * 0.9), tt_, 0.8)
        n = int(0.25 * SR)
        _place(sfx, (np.random.RandomState(int(tt_ * 10)).randn(n) * _decay(n, 18)).astype(np.float32), tt_, 0.25)
    for j, tt_ in enumerate(bubble_times2()):
        _place(sfx, _mixsum(_tone(1320, 0.18, 14.0), _tone(1760, 0.18, 14.0) * 0.7), tt_, 0.25, pan=0.5 * (-1) ** j)
    _place(sfx, _mixsum(_tone(60, 1.2, 4.0) * 1.2, _tone(120, 0.8, 6.0) * 0.5), brain_hit_abs(), 0.9)
    for tt_ in pulse_abs4():
        _place(sfx, _tone(55, 1.4, 3.0) * 1.2, tt_, 0.9)
    for tt_ in tick_abs():
        n = int(0.06 * SR)
        _place(sfx, (np.random.RandomState(int(tt_ * 100)).randn(n) * _decay(n, 70)).astype(np.float32), tt_, 0.5)
    _place(sfx, _tone(1046.5, 3.5, 1.4, (1.0, 0.4, 0.2)), ss(6) + 0.2, 0.35)
    _place(sfx, _mixsum(_tone(1046.5, 4.5, 1.0, (1.0, 0.4, 0.2)), _tone(55, 3.0, 1.4) * 1.6), LN(7, 2)["start"], 0.5)
    sfx *= 0.8 / max(1e-6, float(np.max(np.abs(sfx))))
    write_wav(os.path.join(OUT, "sfx.wav"), sfx)
    print("music.wav and sfx.wav written")


def _moving_avg(x, w):
    cs = np.cumsum(np.pad(x, (w, 0)))
    y = (cs[w:] - cs[:-w]) / float(w)
    return y[:len(x)]


def mix_audio():
    voice = read_wav(os.path.join(AUDIO, "voiceover.wav"))[:, 0]
    music = read_wav(os.path.join(OUT, "music.wav"))
    sfx = read_wav(os.path.join(OUT, "sfx.wav"))
    N = int(round(_q(TL["total"]) * SR))

    def fit(a):
        if a.shape[0] >= N:
            return a[:N]
        pad = [(0, N - a.shape[0])] + [(0, 0)] * (a.ndim - 1)
        return np.pad(a, pad)

    voice, music, sfx = fit(voice), fit(music), fit(sfx)
    env = _moving_avg(np.abs(voice), int(0.06 * SR))
    duck = 1.0 - 0.6 * np.clip(env / 0.05, 0, 1)
    duck = _moving_avg(duck, int(0.35 * SR))
    mix = np.zeros((N, 2), np.float32)
    mix[:, 0] += voice
    mix[:, 1] += voice
    mix += music * (0.55 * duck)[:, None]
    mix += sfx * 0.7
    mix *= 0.92 / max(1e-6, float(np.max(np.abs(mix))))
    path = os.path.join(AUDIO, "final_mix.wav")
    write_wav(path, mix)
    return path


# ============================================================ BUILD / MUX ==
def run(cmd, env=None):
    print(">", " ".join(cmd))
    subprocess.run(cmd, check=True, env=env)


def render_scene(k):
    run([sys.executable, "-m", "manim", "render", "--disable_caching", "-r", "1080,1920",
         "--fps", str(FPS), "--media_dir", MEDIA, "-o", "scene%d" % k, os.path.abspath(__file__),
         "Scene%d" % k])
    hits = glob.glob(os.path.join(MEDIA, "**", "scene%d.mp4" % k), recursive=True)
    if not hits:
        raise RuntimeError("scene%d.mp4 not found" % k)
    return max(hits, key=os.path.getmtime)


def normalize(src, dst, dur):
    tmp = dst + ".tmp.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf",
         "fps=%d,scale=1080:1920,format=yuv420p,tpad=stop_mode=clone:stop_duration=3" % FPS,
         "-t", "%.6f" % dur, "-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
         "-pix_fmt", "yuv420p", tmp])
    os.replace(tmp, dst)


def join_and_mux(clips, audio_path, final):
    lst = os.path.join(HERE, "concat.txt")
    with open(lst, "w") as f:
        for c in clips:
            f.write("file '%s'\n" % c.replace("\\", "/"))
    silent = os.path.join(HERE, "video_silent.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent])
    run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", audio_path, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final])


def cmd_thumb():
    os.makedirs(OUT, exist_ok=True)
    env = dict(os.environ, MS_THUMB="1")
    run([sys.executable, "-m", "manim", "render", "-s", "-r", "1280,720", "--media_dir", MEDIA,
         "-o", "thumbnail", os.path.abspath(__file__), "Thumb"], env=env)
    hits = glob.glob(os.path.join(MEDIA, "**", "thumbnail*.png"), recursive=True)
    if hits:
        shutil.copy(max(hits, key=os.path.getmtime), os.path.join(OUT, "thumbnail.png"))


def cmd_build():
    for need in (os.path.join(AUDIO, "voiceover.wav"), os.path.join(OUT, "music.wav"), os.path.join(OUT, "sfx.wav")):
        if not os.path.exists(need):
            sys.exit("missing %s - run 'voice' and 'music' first (or 'all')" % need)
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(os.path.join(HERE, "clips"), exist_ok=True)
    clips = []
    for k in range(1, 8):
        raw = render_scene(k)
        dst = os.path.join(HERE, "clips", "s%d.mp4" % k)
        normalize(raw, dst, sd(k))
        clips.append(dst)
    mixp = mix_audio()
    join_and_mux(clips, mixp, os.path.join(OUT, "MindScope_Walking_Away.mp4"))
    cmd_thumb()
    print("done ->", OUT)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd == "voice":
        cmd_voice("--offline" in sys.argv)
    elif cmd == "music":
        cmd_music()
    elif cmd == "build":
        cmd_build()
    elif cmd == "thumb":
        cmd_thumb()
    elif cmd == "all":
        cmd_voice("--offline" in sys.argv)
        print("timeline written - restart not needed, reloading")
        os.execv(sys.executable, [sys.executable, os.path.abspath(__file__), "music-build"])
    elif cmd == "music-build":
        cmd_music()
        cmd_build()
    else:
        sys.exit(__doc__)