"""
THE POWER OF COMPOUND INTEREST: HOW SMALL AMOUNTS GROW INTO BIG MONEY
=====================================================================
A fully narrated Manim Community Edition video (ten scenes, one continuous render).

Narration : Microsoft Edge TTS, voice en-US-GuyNeural (American male), rate +5%, volume +0%,
            wired into manim-voiceover through a custom SpeechService (EdgeTTSService below).

Render    : see README.md. Quick preview:
                manim -pql compound_interest.py CompoundInterestVideo
            Final 1080p / 30 fps:
                manim -r 1920,1080 --fps 30 compound_interest.py CompoundInterestVideo

Check the voice only (no Manim needed after install):
                python compound_interest.py --check-voice

COMPATIBILITY ASSUMPTIONS (read these)
--------------------------------------
This file was written against the documented manim-voiceover custom-service pattern:
  * SpeechService.__init__(**kwargs) sets self.cache_dir
  * generate_from_text(self, text, cache_dir=None, path=None, **kwargs) -> dict
  * the dict must hold "input_text", "input_data" and "original_audio" (audio path relative to
    cache_dir); the base class adds "final_audio" itself
  * helper methods self.get_cached_result(input_data, cache_dir) and
    self.get_audio_basename(input_data) exist on the base class
  * leaving a `with self.voiceover(...)` block waits for any audio time not yet covered by
    animations, and tracker.duration is the length of the generated audio in seconds
If your installed manim-voiceover version differs, `python -c "import inspect,
manim_voiceover.services.base as b; print(inspect.getsource(b.SpeechService))"` shows the real
interface; only the EdgeTTSService class would need adjusting.

FIX NOTE: transition() and the final fade now call clear_updaters() on every mobject they fade.
always_redraw mobjects (money counters, bar labels) rebuild with a different number of glyphs
during a FadeOut, which caused "ValueError: zip() argument 2 is shorter than argument 1".

SOURCE NOTE: this file is pure ASCII. The naira sign is produced from the escape "\\u20a6".

Educational content only. The 10% rate is an illustrative assumption, never a promise.
"""
from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.base import SpeechService

# Standard-library / third-party imports come AFTER the star import so manim cannot shadow them.
import asyncio
import concurrent.futures
import hashlib
import json
import math
import os
import sys
import tempfile
import time
from pathlib import Path

import edge_tts
import numpy as np


# ======================================================================================
# 1. VOICE CONFIGURATION (exactly as specified)
# ======================================================================================
VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"

# Naira sign written as an escape so the source file stays pure ASCII.
NAIRA = "\u20a6"


# ======================================================================================
# 2. CUSTOM EDGE TTS SPEECH SERVICE
# ======================================================================================
class EdgeTTSSynthesisError(RuntimeError):
    """Raised when Edge TTS cannot produce narration. Rendering must stop; no silent video."""


def _run_coroutine(coro_factory):
    """
    Run an async job from synchronous Manim code.

    Manim itself is synchronous, so asyncio.run() is normally safe. If an event loop is already
    running in this thread (e.g. inside Jupyter), the job is moved to a worker thread instead.
    """
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro_factory())
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(lambda: asyncio.run(coro_factory())).result()


class EdgeTTSService(SpeechService):
    """
    manim-voiceover speech service backed by Microsoft Edge TTS.

    The voice is fixed to en-US-GuyNeural (+5% rate, +0% volume). There is deliberately NO fallback
    voice: after `max_attempts` failed attempts with the SAME voice, EdgeTTSSynthesisError is raised
    and the render stops.
    """

    def __init__(self, max_attempts: int = 3, **kwargs):
        super().__init__(**kwargs)
        self.max_attempts = max_attempts

    # -- required by manim-voiceover --------------------------------------------------
    def generate_from_text(self, text: str, cache_dir: str = None, path: str = None, **kwargs) -> dict:
        if cache_dir is None:
            cache_dir = self.cache_dir

        # Everything that changes the audio belongs in input_data: it is the cache key.
        input_data = {
            "input_text": text,
            "service": "edge-tts",
            "voice": VOICE,
            "rate": RATE,
            "volume": VOLUME,
        }
        cached_result = self.get_cached_result(input_data, cache_dir)
        if cached_result is not None:
            return cached_result

        audio_path = path if path is not None else self.get_audio_basename(input_data) + ".mp3"
        full_path = Path(cache_dir) / audio_path
        full_path.parent.mkdir(parents=True, exist_ok=True)

        self._synthesize(text, full_path)

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,  # relative to cache_dir, as the base class expects
        }

    # -- Edge TTS plumbing --------------------------------------------------------------
    @staticmethod
    async def _save_audio(text: str, out_path: Path) -> None:
        communicate = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
        await communicate.save(str(out_path))

    def _synthesize(self, text: str, out_path: Path) -> None:
        last_error = None
        for attempt in range(1, self.max_attempts + 1):
            try:
                _run_coroutine(lambda: self._save_audio(text, out_path))
                if not out_path.exists() or out_path.stat().st_size < 512:
                    raise EdgeTTSSynthesisError("Edge TTS returned an empty audio file.")
                return
            except Exception as exc:  # network errors, service errors, empty audio...
                last_error = exc
                if out_path.exists():
                    out_path.unlink()
                if attempt < self.max_attempts:
                    time.sleep(1.5 * attempt)  # retry the SAME voice; never switch voices
        snippet = text if len(text) <= 80 else text[:77] + "..."
        raise EdgeTTSSynthesisError(
            f"Edge TTS failed after {self.max_attempts} attempts using voice '{VOICE}' "
            f"(rate {RATE}, volume {VOLUME}) for narration: \"{snippet}\". "
            f"Last error: {type(last_error).__name__}: {last_error}. "
            f"Check your internet connection and run `python compound_interest.py --check-voice`. "
            f"Rendering has been stopped on purpose: no silent or substitute-voice video is produced."
        ) from last_error

    def preflight(self) -> None:
        """Synthesize one short phrase so a broken voice setup fails BEFORE any rendering work."""
        probe = Path(tempfile.gettempdir()) / "edge_tts_preflight.mp3"
        self._synthesize("Voice check.", probe)
        if probe.exists():
            probe.unlink()


# ======================================================================================
# 3. PALETTE, TYPOGRAPHY, FINANCE MATHS
# ======================================================================================
INK = "#060A18"          # near-black navy background
PANEL = "#0F1A3A"        # card / panel fill
C_TEXT = "#F4F7FB"
C_MUTED = "#8FA3BF"
C_CYAN = "#22D3EE"
C_BLUE = "#3B82F6"
C_GOLD = "#FFC53D"
C_GOLD_DARK = "#B7791F"
C_GREEN = "#34D399"
C_RED = "#F0616D"
C_RED_DARK = "#9F2D3A"

# Pango falls back automatically per glyph if a font (or the naira sign) is missing.
# Override with: CI_FONT="Inter" manim ...
FONT = os.environ.get("CI_FONT", "Arial")

PRINCIPAL = 10_000.0
ANNUAL_RATE = 0.10
MONTHLY_PMT = 5_000.0
MONTHS = 120


def compound(p: float, r: float, t: float) -> float:
    """Annual compounding: A = P(1 + r)^t."""
    return p * (1 + r) ** t


def simple(p: float, r: float, t: float) -> float:
    """Simple interest: A = P(1 + r t)."""
    return p * (1 + r * t)


def future_value_monthly(p: float, pmt: float, annual_rate: float, months: float) -> float:
    """FV = P(1+i)^n + PMT * ((1+i)^n - 1) / i, i = annual_rate / 12, end-of-month contributions."""
    i = annual_rate / 12
    g = (1 + i) ** months
    return p * g + pmt * (g - 1) / i


def verify_numbers() -> None:
    """Fail loudly at import time if any figure shown in the video is wrong."""
    expected = {1: 11000.00, 2: 12100.00, 3: 13310.00, 4: 14641.00, 5: 16105.10,
                10: 25937.42, 30: 174494.02}
    for t, v in expected.items():
        got = round(compound(PRINCIPAL, ANNUAL_RATE, t), 2)
        assert abs(got - v) < 0.005, f"Year {t}: expected {v}, computed {got}"
    # Year 20 is 67,274.9995 exactly, so correct rounding gives 67,275.00
    # (the brief's 67,274.99 is that value truncated rather than rounded).
    assert abs(compound(PRINCIPAL, ANNUAL_RATE, 20) - 67274.9995) < 0.001
    assert abs(simple(PRINCIPAL, ANNUAL_RATE, 5) - 15000.0) < 1e-9
    # Closed-form future value must match a month-by-month simulation.
    bal = PRINCIPAL
    for _ in range(MONTHS):
        bal = bal * (1 + ANNUAL_RATE / 12) + MONTHLY_PMT
    assert abs(bal - future_value_monthly(PRINCIPAL, MONTHLY_PMT, ANNUAL_RATE, MONTHS)) < 1e-4


verify_numbers()


def naira(x: float, decimals: int = 2) -> str:
    return f"{NAIRA}{x:,.{decimals}f}"


def naira_auto(x: float) -> str:
    """Whole-naira values print without decimals; anything else prints cents."""
    x = round(x, 2)
    return naira(x, 0) if abs(x - round(x)) < 1e-9 else naira(x, 2)


# --- numbers to words, so the narrator never has to read symbols or digit strings -------
_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
         "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
         "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def _below_thousand(n: int) -> str:
    parts = []
    h, r = divmod(n, 100)
    if h:
        parts.append(f"{_ONES[h]} hundred")
    if r:
        if h:
            parts.append("and")
        if r < 20:
            parts.append(_ONES[r])
        else:
            t, o = divmod(r, 10)
            parts.append(_TENS[t] + (f"-{_ONES[o]}" if o else ""))
    return " ".join(parts)


def number_words(n: float) -> str:
    n = int(round(n))
    if n == 0:
        return "zero"
    out = []
    for unit, name in ((10 ** 6, "million"), (10 ** 3, "thousand")):
        q, n = divmod(n, unit)
        if q:
            out.append(f"{_below_thousand(q)} {name}")
    if n:
        out.append(_below_thousand(n))
    return ", ".join(out)


# Values used in the narration, all derived from the same Python calculations as the visuals.
V5 = compound(PRINCIPAL, ANNUAL_RATE, 5)
V10 = compound(PRINCIPAL, ANNUAL_RATE, 10)
V20 = compound(PRINCIPAL, ANNUAL_RATE, 20)
V30 = compound(PRINCIPAL, ANNUAL_RATE, 30)
FV_REG = future_value_monthly(PRINCIPAL, MONTHLY_PMT, ANNUAL_RATE, MONTHS)
CONTRIBUTED = PRINCIPAL + MONTHLY_PMT * MONTHS
GROWTH_REG = FV_REG - CONTRIBUTED


# ======================================================================================
# 4. VISUAL HELPERS
# ======================================================================================
def txt(s: str, size: float = 32, color: str = C_TEXT, bold: bool = False, **kw) -> Text:
    return Text(s, font=FONT, font_size=size, color=color,
                weight="BOLD" if bold else "NORMAL", **kw)


def part(tracker, frac: float, floor: float = 0.35) -> float:
    """A share of the narration length, used as an animation run_time."""
    return max(floor, tracker.duration * frac)


def make_header(text: str, color: str = C_CYAN) -> VGroup:
    title = txt(text, 34, C_TEXT, bold=True).to_edge(UP, buff=0.5)
    rule = Line(LEFT * 0.8, RIGHT * 0.8, color=color, stroke_width=5).next_to(title, DOWN, buff=0.16)
    return VGroup(title, rule)


def glow_stroke(path: VMobject, color: str = C_CYAN, width: float = 5) -> VGroup:
    """A crisp core line wrapped in soft, translucent halo strokes (cheap 'glow')."""
    layers = VGroup()
    for w, o in ((width * 4.5, 0.05), (width * 2.8, 0.10), (width * 1.7, 0.22)):
        layers.add(path.copy().set_stroke(color, width=w, opacity=o).set_fill(opacity=0))
    layers.add(path.copy().set_stroke(color, width=width, opacity=1).set_fill(opacity=0))
    return layers


def make_particles(n: int = 45, seed: int = 11) -> VGroup:
    """Faint drifting cyan dots behind everything; persists across all scenes."""
    rng = np.random.default_rng(seed)
    dots = VGroup()
    for _ in range(n):
        d = Dot(point=[rng.uniform(-7.5, 7.5), rng.uniform(-4.2, 4.2), 0],
                radius=float(rng.uniform(0.012, 0.03)), color=C_CYAN)
        d.set_opacity(float(rng.uniform(0.10, 0.32)))
        d.speed = float(rng.uniform(0.05, 0.18))
        dots.add(d)

    def drift(group, dt):
        for d in group:
            d.shift(UP * d.speed * dt)
            if d.get_y() > 4.3:
                d.set_y(-4.3)

    dots.add_updater(drift)
    dots.set_z_index(-10)
    return dots


def make_coin(radius: float = 0.55, label=NAIRA) -> VGroup:
    """Front-facing gold coin."""
    outer = Circle(radius=radius, fill_color=C_GOLD, fill_opacity=1,
                   stroke_color=C_GOLD_DARK, stroke_width=4)
    inner = Circle(radius=radius * 0.78, fill_opacity=0, stroke_color=C_GOLD_DARK, stroke_width=2.5)
    shine = Arc(radius=radius * 0.62, start_angle=PI * 0.55, angle=PI * 0.45,
                stroke_color=WHITE, stroke_width=3, stroke_opacity=0.7)
    coin = VGroup(outer, inner, shine)
    if label:
        coin.add(txt(label, max(10, int(radius * 70)), "#8A5A00", bold=True))
    return coin


COIN_RIM = 0.13


def make_flat_coin(width: float = 1.4) -> VGroup:
    """Side-on coin: darker rim body capped with a lighter elliptical face."""
    h_e = width * 0.30
    bottom = Ellipse(width=width, height=h_e, fill_color=C_GOLD_DARK, fill_opacity=1, stroke_width=0)
    body = Rectangle(width=width, height=COIN_RIM, fill_color=C_GOLD_DARK, fill_opacity=1, stroke_width=0)
    top = Ellipse(width=width, height=h_e, fill_color=C_GOLD, fill_opacity=1,
                  stroke_color="#FFE08A", stroke_width=1.5)
    body.move_to(bottom.get_center() + UP * COIN_RIM / 2)
    top.move_to(bottom.get_center() + UP * COIN_RIM)
    return VGroup(bottom, body, top)


def coin_stack(n: int, width: float = 1.4) -> VGroup:
    """n side-on coins, drawn bottom to top so higher coins overlap lower ones."""
    stack = VGroup()
    for k in range(n):
        stack.add(make_flat_coin(width).shift(UP * COIN_RIM * k))
    return stack


def money_counter(tracker: ValueTracker, anchor, size: float = 44, color: str = C_GOLD,
                  decimals: int = 2, align=ORIGIN, prefix: str = "") -> Mobject:
    """A live naira readout that follows a ValueTracker (redrawn every frame)."""
    anchor = np.array(anchor, dtype=float)

    def build():
        t = txt(f"{prefix}{naira(tracker.get_value(), decimals)}", size, color, bold=True)
        t.move_to(anchor, aligned_edge=align)
        return t

    return always_redraw(build)


def legend_item(color: str, label: str, size: float = 24) -> VGroup:
    sq = Square(side_length=0.24, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(sq, txt(label, size, C_TEXT)).arrange(RIGHT, buff=0.18)


# ======================================================================================
# 5. THE VIDEO
# ======================================================================================
class CompoundInterestVideo(VoiceoverScene, MovingCameraScene):
    """One continuous scene; each of the ten video scenes is its own method."""

    # ---- orchestration -----------------------------------------------------------------
    def construct(self):
        self.camera.background_color = INK
        self.set_speech_service(EdgeTTSService())
        self.speech_service.preflight()          # fail fast if the voice is unavailable

        self.camera.frame.save_state()           # so every transition can restore the camera
        self.bg = make_particles()
        self.add(self.bg)

        scenes = [
            self.scene_01_hook,
            self.scene_02_what_is,
            self.scene_03_simple_vs_compound,
            self.scene_04_math,
            self.scene_05_growth,
            self.scene_06_time,
            self.scene_07_regular,
            self.scene_08_debt,
            self.scene_09_lessons,
            self.scene_10_closing,
        ]
        # Debug aid: CI_SCENES="3,4" renders only those scenes (1-based). Unset = full video.
        only = os.environ.get("CI_SCENES", "").strip()
        if only:
            wanted = {int(x) for x in only.split(",") if x.strip()}
            scenes = [fn for n, fn in enumerate(scenes, start=1) if n in wanted]

        for i, scene_fn in enumerate(scenes):
            scene_fn()
            if i < len(scenes) - 1:
                self.transition()

        # Clean professional ending: everything (including the particles) fades to black.
        # FIX: freeze updater / always_redraw mobjects so their family size cannot change
        # while FadeOut is running (this is what caused the zip() error).
        for m in self.mobjects:
            m.clear_updaters(recursive=True)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=2.0)
        self.wait(0.5)

    def transition(self, run_time: float = 0.9):
        """Light sweep and scene transition."""

        outgoing = [
            m for m in self.mobjects
            if m is not self.bg and m is not self.camera.frame
        ]

        # FIX: freeze always_redraw / updater mobjects so their family size cannot
        # change while FadeOut is running (this is what caused the zip() error).
        for m in outgoing:
            m.clear_updaters(recursive=True)

        sweep = VGroup(*[
            Line(
                UP * 4.6,
                DOWN * 4.6,
                color=C_CYAN,
                stroke_width=w,
                stroke_opacity=o,
            )
            for w, o in ((26, 0.04), (14, 0.08), (6, 0.2), (2.5, 0.9))
        ]).move_to(LEFT * 8.5)

        self.add(sweep)

        # Sweep across the screen while fading out the previous scene.
        self.play(
            sweep.animate.move_to(RIGHT * 8.5),
            *[FadeOut(m, shift=RIGHT * 0.4) for m in outgoing],
            run_time=run_time,
            rate_func=smooth,
        )

        self.remove(sweep)

        # Reset the camera after the transition.
        self.camera.frame.move_to(ORIGIN)
        self.camera.frame.set(width=config.frame_width)

    # ---- SCENE 1: THE HOOK -------------------------------------------------------------
    def scene_01_hook(self):
        cam = self.camera.frame
        coin = make_coin(0.62)
        question = txt("What if your money could grow by itself?", 38, C_MUTED).to_edge(DOWN, buff=1.2)
        base_y = -3.0
        self.wait(0.6)

        with self.voiceover(text="What if your money could grow... by itself?") as tr:
            self.play(GrowFromCenter(coin, run_time=part(tr, 0.30)),
                      FadeIn(question, shift=UP * 0.3, run_time=part(tr, 0.40)))
            self.play(Rotate(coin, angle=TAU, axis=UP, run_time=part(tr, 0.60), rate_func=smooth),
                      cam.animate(run_time=part(tr, 0.60), rate_func=smooth).scale(0.88))

        stack = coin_stack(5, width=1.3).move_to(DOWN * 0.6)
        with self.voiceover(text="Not by magic. Not overnight. "
                                 "But quietly, steadily, year after year.") as tr:
            self.play(ReplacementTransform(coin, stack[0]),
                      FadeOut(question, shift=DOWN * 0.3),
                      Flash(stack[0].get_center(), color=C_GOLD, flash_radius=0.8, run_time=0.8),
                      run_time=part(tr, 0.30))
            self.play(LaggedStart(*[FadeIn(stack[k], shift=DOWN * 1.2) for k in range(1, 5)],
                                  lag_ratio=0.35, run_time=part(tr, 0.60)))

        # Six rising coin columns; a glowing line runs through their tops.
        cols_x = [-5.0, -3.0, -1.0, 1.0, 3.0, 5.0]
        counts = [5, 6, 8, 10, 13, 17]
        others = [coin_stack(n, width=1.3).move_to([x, base_y, 0], aligned_edge=DOWN)
                  for x, n in zip(cols_x[1:], counts[1:])]
        stack_top_y = base_y + stack.height
        pts = [np.array([-6.6, stack_top_y - 0.1, 0.0]),
               np.array([cols_x[0], stack_top_y + 0.35, 0.0])]
        pts += [np.array([c.get_x(), c.get_top()[1] + 0.35, 0.0]) for c in others]
        pts.append(np.array([6.7, pts[-1][1] + 0.6, 0.0]))
        line = VMobject()
        line.set_points_smoothly(pts)
        glow = glow_stroke(line, C_CYAN, 5)

        with self.voiceover(text=f"When you save or invest, your money can earn returns. "
                                 f"And here's the powerful part: those returns can earn "
                                 f"returns of their own.") as tr:
            self.play(stack.animate(run_time=part(tr, 0.2)).move_to([cols_x[0], base_y, 0],
                                                                    aligned_edge=DOWN),
                      Restore(cam, run_time=part(tr, 0.3)))
            self.play(Create(glow, lag_ratio=0, run_time=part(tr, 0.6), rate_func=smooth),
                      LaggedStart(*[GrowFromEdge(c, DOWN) for c in others],
                                  lag_ratio=0.25, run_time=part(tr, 0.6)))

        columns = VGroup(stack, *others)
        title_top = txt("THE POWER OF", 52, C_TEXT, bold=True)
        title_main = txt("COMPOUND INTEREST", 70, C_TEXT, bold=True)
        title_main.set_color_by_gradient(C_GOLD, C_CYAN)
        titles = VGroup(title_top, title_main).arrange(DOWN, buff=0.25).move_to(UP * 1.15)
        subtitle = txt("How small amounts grow into big money", 30, C_MUTED).next_to(titles, DOWN, buff=0.35)

        with self.voiceover(text="So what happens when money earns money... year after year? "
                                 "Let's find out.") as tr:
            self.play(columns.animate(run_time=part(tr, 0.3)).set_opacity(0.45),
                      Write(title_top, run_time=part(tr, 0.35)))
            self.play(Write(title_main, run_time=part(tr, 0.5)),
                      FadeIn(subtitle, shift=UP * 0.2, run_time=part(tr, 0.4)))

    # ---- SCENE 2: WHAT IS COMPOUND INTEREST? ---------------------------------------------
    def scene_02_what_is(self):
        header = make_header("WHAT IS COMPOUND INTEREST?")
        S = 7.2 / 12100            # naira -> screen width
        X0, H = -4.2, 0.75
        ys = [1.45, 0.15, -1.15]

        def seg(amount, color, left_x, y):
            w = amount * S
            return Rectangle(width=w, height=H, fill_color=color, fill_opacity=1,
                             stroke_width=0).move_to([left_x + w / 2, y, 0])

        gain1_x = X0 + 10000 * S
        gain2_x = gain1_x + 1000 * S
        row0 = seg(10000, C_BLUE, X0, ys[0])
        row1_p, row1_g = seg(10000, C_BLUE, X0, ys[1]), seg(1000, C_GREEN, gain1_x, ys[1])
        row2_p, row2_g1 = seg(10000, C_BLUE, X0, ys[2]), seg(1000, C_GREEN, gain1_x, ys[2])
        row2_g2 = seg(1100, C_CYAN, gain2_x, ys[2])

        def row_label(s, y):
            return txt(s, 28, C_MUTED).move_to([-4.45, y, 0], aligned_edge=RIGHT)

        def end_label(s, x_end, y, color=C_TEXT):
            return txt(s, 32, color, bold=True).move_to([x_end + 0.3, y, 0], aligned_edge=LEFT)

        lab0, lab1, lab2 = row_label("Start", ys[0]), row_label("Year 1", ys[1]), row_label("Year 2", ys[2])
        in_bar = txt("Principal", 26, WHITE, bold=True).move_to(row0)
        val0 = end_label(f"{NAIRA}10,000", X0 + 10000 * S, ys[0])
        val1 = end_label(f"{NAIRA}11,000", X0 + 11000 * S, ys[1])
        val2 = end_label(f"{NAIRA}12,100", X0 + 12100 * S, ys[2])
        tag1 = txt(f"+{NAIRA}1,000", 24, C_GREEN, bold=True).next_to(row1_g, UP, buff=0.07)
        tag2 = txt(f"+{NAIRA}1,100", 24, C_CYAN, bold=True).next_to(row2_g2, UP, buff=0.07)

        chip = VGroup(
            RoundedRectangle(corner_radius=0.25, width=8.4, height=0.65, stroke_color=C_GOLD,
                             stroke_width=2.5, fill_color=PANEL, fill_opacity=1),
            txt("Assumed annual return: 10%  (an example, not a promise)", 24, C_GOLD, bold=True),
        ).move_to(UP * 2.4)

        with self.voiceover(text="Let's make it real. Imagine you invest ten thousand naira. "
                                 "That starting amount is called the principal.") as tr:
            self.play(FadeIn(header, shift=DOWN * 0.2), run_time=part(tr, 0.2))
            self.play(FadeIn(lab0), GrowFromEdge(row0, LEFT), run_time=part(tr, 0.4))
            self.play(Write(in_bar), FadeIn(val0, shift=LEFT * 0.2), run_time=part(tr, 0.3))

        with self.voiceover(text="Now suppose it earns ten percent in one year. That's just an "
                                 "assumption. Real returns vary, and they are never guaranteed.") as tr:
            self.play(FadeIn(chip, shift=DOWN * 0.3), run_time=part(tr, 0.4))
            self.play(Indicate(chip[1], color=C_GOLD, scale_factor=1.06), run_time=part(tr, 0.4))

        with self.voiceover(text="After one year, that's a one thousand naira gain, and a new "
                                 "balance of eleven thousand.") as tr:
            self.play(FadeIn(lab1), FadeIn(row1_p), run_time=part(tr, 0.25))
            self.play(GrowFromEdge(row1_g, LEFT), FadeIn(tag1, shift=DOWN * 0.15), run_time=part(tr, 0.35))
            self.play(FadeIn(val1, shift=LEFT * 0.2), Flash(row1_g, color=C_GREEN, run_time=0.7),
                      run_time=part(tr, 0.25))

        focus = SurroundingRectangle(VGroup(row1_p, row1_g), color=C_GOLD, buff=0.07,
                                     corner_radius=0.08, stroke_width=3)
        with self.voiceover(text="Here's the key idea. That gain joins the balance. So next year, "
                                 "you earn returns on the original ten thousand, and on the "
                                 "thousand you already earned.") as tr:
            self.play(Create(focus), run_time=part(tr, 0.2))
            self.play(FadeIn(lab2), FadeIn(row2_p), FadeIn(row2_g1), run_time=part(tr, 0.25))
            self.play(GrowFromEdge(row2_g2, LEFT), FadeIn(tag2, shift=DOWN * 0.15), run_time=part(tr, 0.3))
            self.play(FadeIn(val2, shift=LEFT * 0.2), run_time=part(tr, 0.15))

        legend = VGroup(legend_item(C_BLUE, "Original principal"),
                        legend_item(C_GREEN, "Year 1 growth"),
                        legend_item(C_CYAN, "Year 2 growth")).arrange(RIGHT, buff=0.7).move_to(DOWN * 2.35)
        calc = txt(f"Year 2 gain = 10% of {NAIRA}11,000 = {NAIRA}1,100", 28, C_GOLD).move_to(DOWN * 3.05)
        tagline = txt("Returns earning returns", 40, C_GOLD, bold=True).move_to(DOWN * 3.05)
        with self.voiceover(text="That's compound interest: returns earning returns.") as tr:
            self.play(FadeIn(legend, shift=UP * 0.2), FadeIn(calc), run_time=part(tr, 0.35))
            self.play(FadeOut(calc), FadeOut(focus), FadeIn(tagline, scale=0.9), run_time=part(tr, 0.3))
            self.play(Circumscribe(tagline, color=C_GOLD, run_time=part(tr, 0.3)))

    # ---- SCENE 3: SIMPLE VS COMPOUND ------------------------------------------------------
    def scene_03_simple_vs_compound(self):
        header = make_header("SIMPLE VS. COMPOUND INTEREST", C_GOLD)
        years = range(1, 6)
        simple_bal = [simple(PRINCIPAL, ANNUAL_RATE, t) for t in years]
        comp_bal = [compound(PRINCIPAL, ANNUAL_RATE, t) for t in years]
        simple_gain = [PRINCIPAL * ANNUAL_RATE] * 5
        comp_gain = [comp_bal[0] - PRINCIPAL] + [comp_bal[k] - comp_bal[k - 1] for k in range(1, 5)]

        base_y, mini_base = 0.15, -1.3
        s_stack = 1.35 / comp_bal[-1]
        s_mini = 0.5 / comp_gain[-1]

        def panel(cx, title, accent):
            frame = RoundedRectangle(corner_radius=0.2, width=6.4, height=5.2, stroke_color=accent,
                                     stroke_width=2, fill_color=PANEL, fill_opacity=0.85).move_to([cx, -0.05, 0])
            t = txt(title, 30, accent, bold=True).move_to([cx, 2.2, 0])
            a = txt(f"{NAIRA}10,000 | 10% a year | 5 years", 22, C_MUTED).move_to([cx, 1.78, 0])
            axis = Line([cx - 2.5, base_y, 0], [cx + 2.5, base_y, 0], color=C_MUTED, stroke_width=2)
            ylabs = VGroup(*[txt(str(k), 20, C_MUTED).move_to([cx + (k - 3) * 0.95, base_y - 0.25, 0])
                             for k in years])
            cap = txt("Interest earned each year", 22, C_MUTED).move_to([cx, -0.5, 0])
            mini_axis = Line([cx - 2.5, mini_base, 0], [cx + 2.5, mini_base, 0], color=C_MUTED, stroke_width=1.5)
            after = txt("after 5 years", 22, C_MUTED).move_to([cx, -2.43, 0])
            return VGroup(frame, t, a, axis, ylabs, cap, mini_axis, after)

        def prin_bars(cx):
            return VGroup(*[Rectangle(width=0.6, height=PRINCIPAL * s_stack, fill_color=C_BLUE,
                                      fill_opacity=1, stroke_width=0)
                            .move_to([cx + (k - 2) * 0.95, base_y + PRINCIPAL * s_stack / 2, 0])
                            for k in range(5)])

        def grow_bars(cx, balances, color, prin):
            bars = VGroup()
            for k, bal in enumerate(balances):
                h = max((bal - PRINCIPAL) * s_stack, 0.002)
                bars.add(Rectangle(width=0.6, height=h, fill_color=color, fill_opacity=1, stroke_width=0)
                         .next_to(prin[k], UP, buff=0))
            return bars

        def mini_bars(cx, gains, color):
            return VGroup(*[Rectangle(width=0.45, height=g * s_mini, fill_color=color, fill_opacity=1,
                                      stroke_width=0)
                            .move_to([cx + (k - 2) * 0.95, mini_base + g * s_mini / 2, 0])
                            for k, g in enumerate(gains)])

        def mini_labels(cx, gains):
            first = txt(naira_auto(gains[0]), 20, C_TEXT).move_to([cx - 1.9, mini_base - 0.25, 0])
            last = txt(naira_auto(gains[-1]), 20, C_TEXT).move_to([cx + 1.9, mini_base - 0.25, 0])
            return VGroup(first, last)

        cxL, cxR = -3.45, 3.45
        panL = panel(cxL, "SIMPLE INTEREST", C_GOLD)
        panR = panel(cxR, "COMPOUND INTEREST", C_GREEN)
        prL, prR = prin_bars(cxL), prin_bars(cxR)
        grL = grow_bars(cxL, simple_bal, C_GOLD, prL)
        grR = grow_bars(cxR, comp_bal, C_GREEN, prR)
        miniL, miniR = mini_bars(cxL, simple_gain, C_GOLD), mini_bars(cxR, comp_gain, C_GREEN)
        mlabL, mlabR = mini_labels(cxL, simple_gain), mini_labels(cxR, comp_gain)
        trL, trR = ValueTracker(PRINCIPAL), ValueTracker(PRINCIPAL)
        cntL = money_counter(trL, [cxL, -2.0, 0], 44, C_GOLD)
        cntR = money_counter(trR, [cxR, -2.0, 0], 44, C_GREEN)

        with self.voiceover(text=f"Not all interest works the same way. Let's compare two cases over "
                                 f"five years: {number_words(PRINCIPAL)} naira, and an assumed ten "
                                 f"percent annual rate.") as tr:
            self.play(FadeIn(header, shift=DOWN * 0.2), run_time=part(tr, 0.15))
            self.play(FadeIn(panL), FadeIn(panR), run_time=part(tr, 0.35))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in prL], lag_ratio=0.15),
                      LaggedStart(*[GrowFromEdge(b, DOWN) for b in prR], lag_ratio=0.15),
                      run_time=part(tr, 0.35))

        with self.voiceover(text=f"On the left, simple interest. It's always calculated on the "
                                 f"original {number_words(PRINCIPAL)}, so you earn one thousand "
                                 f"naira every year. After five years, that's "
                                 f"{number_words(simple_bal[-1])} naira.") as tr:
            self.add(cntL)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in grL], lag_ratio=0.3),
                      trL.animate.set_value(simple_bal[-1]),
                      run_time=part(tr, 0.45))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in miniL], lag_ratio=0.15),
                      FadeIn(mlabL), run_time=part(tr, 0.35))

        with self.voiceover(text=f"On the right, compound interest. Each year's interest joins the "
                                 f"balance, so the next year's interest is calculated on a bigger "
                                 f"number. After five years, the balance is about "
                                 f"{number_words(V5)} naira.") as tr:
            self.add(cntR)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in grR], lag_ratio=0.3),
                      trR.animate.set_value(comp_bal[-1]),
                      run_time=part(tr, 0.45))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in miniR], lag_ratio=0.15),
                      FadeIn(mlabR), run_time=part(tr, 0.35))

        diff = comp_bal[-1] - simple_bal[-1]
        banner = VGroup(
            RoundedRectangle(corner_radius=0.22, width=8.6, height=0.7, stroke_color=C_GOLD,
                             stroke_width=2.5, fill_color=PANEL, fill_opacity=1),
            txt(f"Difference after 5 years ~ {naira(diff)}", 32, C_GOLD, bold=True),
        ).move_to(DOWN * 3.2)
        with self.voiceover(text=f"Same money, same rate, same five years. The only difference is "
                                 f"reinvesting the returns. The gap is about {number_words(diff)} "
                                 f"naira, and it keeps widening over time.") as tr:
            self.play(FadeIn(banner, shift=UP * 0.3), run_time=part(tr, 0.3))
            self.play(Indicate(miniR[-1], color=C_GOLD, scale_factor=1.3),
                      Circumscribe(banner[1], color=C_GOLD), run_time=part(tr, 0.5))

    # ---- SCENE 4: THE MATHS ------------------------------------------------------------------
    def scene_04_math(self):
        header = make_header("THE MATHEMATICS BEHIND THE MAGIC", C_BLUE)

        def formula(a, p, r, t, scale=1.5, at=UP * 1.55):
            """Built piece by piece (not one MathTex) so each symbol can be coloured and moved."""
            A, eq, P_ = MathTex(a, color=C_GOLD), MathTex("="), MathTex(p, color=C_BLUE)
            lp, R, rp = MathTex("(1+"), MathTex(r, color=C_CYAN), MathTex(")")
            row = VGroup(A, eq, P_, lp, R, rp).arrange(RIGHT, buff=0.15)
            T = MathTex(t, color=C_GREEN).scale(0.7).next_to(rp, UR, buff=0.03).shift(DOWN * 0.05)
            return VGroup(row, T).scale(scale).move_to(at), (A, eq, P_, lp, R, rp, T)

        grp1, (A, eq, P_, lp, R, rp, T) = formula("A", "P", "r", "t")
        grp2, (A2, eq2, P2, lp2, R2, rp2, T2) = formula("A", "10{,}000", "0.10", "5")

        # one explanation card per variable, with an arrow up to its symbol
        def card(sym_mob, x, title, sub, color):
            lab = VGroup(txt(title, 26, color, bold=True), txt(sub, 22, C_MUTED)).arrange(DOWN, buff=0.08)
            lab.move_to([x, -0.95, 0])
            arrow = Arrow(lab.get_top(), sym_mob.get_bottom(), buff=0.12, color=color, stroke_width=3,
                          max_tip_length_to_length_ratio=0.12)
            return lab, arrow

        cA = card(A, -5.0, "A = final amount", "what you end up with", C_GOLD)
        cP = card(P_, -2.5, "P = principal", "your starting money", C_BLUE)
        cR = card(R, 0.2, "r = annual rate", "as a decimal", C_CYAN)
        cT = card(T, 3.0, "t = years", "interest added yearly", C_GREEN)

        with self.voiceover(text="Here's the math behind the magic. A equals P times, open bracket, "
                                 "one plus r, close bracket, to the power of t.") as tr:
            self.play(FadeIn(header, shift=DOWN * 0.2), run_time=part(tr, 0.2))
            self.play(Write(grp1[0]), FadeIn(T, scale=0.5), run_time=part(tr, 0.6))

        # One voiceover block per variable so each highlight lands on the words that explain it.
        explain = [
            (A, cA, "A is the final amount."),
            (P_, cP, "P is the principal, your starting money."),
            (R, cR, "r is the yearly rate as a decimal, so ten percent is zero point one zero."),
            (T, cT, "And t is the number of years, with interest added once a year."),
        ]
        for sym, (lab, arrow), line in explain:
            with self.voiceover(text=line) as tr:
                self.play(Indicate(sym, scale_factor=1.35, color=WHITE), run_time=part(tr, 0.35))
                self.play(GrowArrow(arrow), FadeIn(lab, shift=UP * 0.2), run_time=part(tr, 0.4))

        legend = VGroup(*[m for pair in (cA, cP, cR, cT) for m in pair])
        with self.voiceover(text=f"Plugging in our example: {number_words(PRINCIPAL)} naira, "
                                 f"zero point one zero, and five years.") as tr:
            self.play(FadeOut(legend), run_time=part(tr, 0.2))
            self.play(ReplacementTransform(A, A2), ReplacementTransform(eq, eq2),
                      ReplacementTransform(P_, P2), ReplacementTransform(lp, lp2),
                      ReplacementTransform(R, R2), ReplacementTransform(rp, rp2),
                      ReplacementTransform(T, T2), run_time=part(tr, 0.6))

        step1 = MathTex(r"= 10{,}000 \times (1.10)^{5}").scale(1.2).move_to(UP * 0.2)
        step2 = MathTex(r"= 10{,}000 \times 1.61051").scale(1.2).move_to(DOWN * 0.7)
        result = txt(f"A ~ {naira(V5)}", 58, C_GOLD, bold=True).move_to(DOWN * 1.9)
        with self.voiceover(text=f"{number_words(PRINCIPAL)} times one point one, five times over, "
                                 f"comes to about {number_words(V5)} naira.") as tr:
            self.play(Write(step1), run_time=part(tr, 0.28))
            self.play(Write(step2), run_time=part(tr, 0.28))
            self.play(FadeIn(result, scale=0.85), Flash(result, color=C_GOLD, flash_radius=1.2, run_time=0.9),
                      run_time=part(tr, 0.3))

        values = [compound(PRINCIPAL, ANNUAL_RATE, t) for t in range(6)]
        chain = VGroup()
        for k, v in enumerate(values):
            chain.add(txt(f"{v:,.2f}".rstrip("0").rstrip(".") if k < 5 else f"{v:,.2f}", 26, C_TEXT, bold=True))
            if k < 5:
                chain.add(VGroup(MathTex(r"\times 1.1", color=C_GREEN).scale(0.5),
                                 Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=C_GREEN, stroke_width=3,
                                       max_tip_length_to_length_ratio=0.35)).arrange(DOWN, buff=0.05))
        chain.arrange(RIGHT, buff=0.16).move_to(DOWN * 0.45)
        box_T = SurroundingRectangle(T2, color=C_GREEN, buff=0.12, corner_radius=0.08)
        with self.voiceover(text="Time is the exponent, so growth is multiplied, not just added. "
                                 "Each year builds on the last, which is why it can accelerate.") as tr:
            self.play(FadeOut(step1), FadeOut(step2), Create(box_T), run_time=part(tr, 0.2))
            self.play(Circumscribe(T2, color=C_GREEN), run_time=part(tr, 0.25))
            self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in chain], lag_ratio=0.18),
                      run_time=part(tr, 0.45))

    # ---- SCENE 5: WATCH THE MONEY GROW ------------------------------------------------------
    def scene_05_growth(self):
        header = make_header("WATCH THE MONEY GROW", C_GREEN)
        base_y = -2.5
        years = [0, 1, 2, 3, 4, 5, 10, 20, 30]
        xs = [-5.5, -4.25, -3.0, -1.75, -0.5, 0.75, 2.55, 4.0, 5.45]
        vals = [round(compound(PRINCIPAL, ANNUAL_RATE, y), 2) for y in years]

        # One shared "height per naira" tracker: animating it re-scales every bar at once,
        # which is the smooth zoom-out from the first five years to the long horizon.
        scale_tr = ValueTracker(3.4 / vals[5])

        def build_bar(i):
            x = xs[i]
            v, vis, lab_vis = ValueTracker(0), ValueTracker(0), ValueTracker(1)
            color = interpolate_color(
                ManimColor(C_BLUE),
                ManimColor(C_GREEN),
                i / (len(xs) - 1)
            )

            def bar_fn():
                h = max(v.get_value() * scale_tr.get_value(), 0.002)
                r = Rectangle(width=0.9, height=h, fill_color=color, fill_opacity=vis.get_value(),
                              stroke_width=0)
                return r.move_to([x, base_y + h / 2, 0])

            def label_fn():
                h = max(v.get_value() * scale_tr.get_value(), 0.002)
                t = txt(naira_auto(v.get_value()), 22, C_TEXT, bold=True)
                t.set_opacity(vis.get_value() * lab_vis.get_value())
                return t.move_to([x, base_y + h + 0.3, 0])

            return dict(v=v, vis=vis, lab_vis=lab_vis, bar=always_redraw(bar_fn),
                        label=always_redraw(label_fn))

        bars = [build_bar(i) for i in range(len(xs))]
        baseline = Line([-6.3, base_y, 0], [6.3, base_y, 0], color=C_MUTED, stroke_width=2)
        ylabs = [txt(f"Year {y}", 22, C_MUTED).move_to([x, base_y - 0.35, 0]) for x, y in zip(xs, years)]
        gap_mark = txt("...", 28, C_MUTED).move_to([1.65, base_y + 0.3, 0])
        sub = txt(f"{NAIRA}10,000 start | 10% a year | compounded annually (assumption)", 24, C_MUTED) \
            .next_to(header, DOWN, buff=0.25)

        def reveal(i, dur):
            b = bars[i]
            return AnimationGroup(b["vis"].animate(run_time=0.15).set_value(1),
                                  b["v"].animate(run_time=dur, rate_func=smooth).set_value(vals[i]),
                                  ylabs[i].animate(run_time=0.3).set_color(C_TEXT))

        with self.voiceover(text=f"Let's watch it happen. Starting with {number_words(PRINCIPAL)} naira "
                                 f"and an assumed ten percent annual return, here's the balance "
                                 f"each year.") as tr:
            self.add(*[b["bar"] for b in bars], *[b["label"] for b in bars])
            self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(sub), Create(baseline),
                      FadeIn(VGroup(*ylabs)), FadeIn(gap_mark), run_time=part(tr, 0.35))
            self.play(reveal(0, part(tr, 0.4)))

        with self.voiceover(text=f"Year one: {number_words(vals[1])} naira. Year two: "
                                 f"{number_words(vals[2])}. Each new bar adds a little more than the "
                                 f"one before it.") as tr:
            self.play(LaggedStart(*[reveal(i, 1.0) for i in range(1, 6)], lag_ratio=0.55),
                      run_time=part(tr, 0.9))

        with self.voiceover(text=f"Now let's zoom out. After ten years, the balance is about "
                                 f"{number_words(round(vals[6], -3))} naira. After twenty, about "
                                 f"{number_words(round(vals[7], -3))}. And after thirty years, roughly "
                                 f"{number_words(round(vals[8], -3))} naira.") as tr:
            self.play(scale_tr.animate(run_time=part(tr, 0.25), rate_func=smooth).set_value(3.4 / vals[8]),
                      *[bars[i]["lab_vis"].animate(run_time=0.4).set_value(0) for i in range(1, 5)])
            self.play(LaggedStart(*[reveal(i, 1.4) for i in (6, 7, 8)], lag_ratio=0.9),
                      run_time=part(tr, 0.7))

        first5 = SurroundingRectangle(Rectangle(width=7.3, height=0.9).move_to([-2.4, base_y + 0.45, 0]),
                                      color=C_GOLD, buff=0, corner_radius=0.1, stroke_width=3)
        first5_lab = txt("first 5 years", 26, C_GOLD, bold=True).next_to(first5, UP, buff=0.12)
        note = txt("Illustrative maths, not a prediction of real investment returns", 24, C_MUTED) \
            .move_to(DOWN * 3.45)
        with self.voiceover(text="Look how the first five years almost disappear next to year thirty. "
                                 "Time changes the outcome. But remember, this is a mathematical "
                                 "example. It's not a prediction of how any real investment will "
                                 "perform.") as tr:
            self.play(Create(first5), FadeIn(first5_lab), run_time=part(tr, 0.25))
            self.play(Flash(np.array([xs[8], base_y + 3.4, 0.0]), color=C_GOLD, flash_radius=0.7, run_time=0.9),
                      FadeIn(note, shift=UP * 0.2), run_time=part(tr, 0.3))

    # ---- SCENE 6: TIME IS YOUR GREATEST ALLY ------------------------------------------------
    def scene_06_time(self):
        header = make_header("TIME IS YOUR GREATEST ALLY", C_GREEN)
        x0, width, y_top = -4.6, 9.6, 180_000
        ax = Axes(x_range=[0, 30, 10], y_range=[0, y_top, 60_000], x_length=width, y_length=3.9,
                  axis_config={"include_tip": False, "include_numbers": False, "stroke_width": 2.5,
                               "color": C_MUTED})
        ax.shift(np.array([x0, -3.1, 0.0]) - ax.c2p(0, 0))

        grid = VGroup(*[Line(ax.c2p(0, v), ax.c2p(30, v), stroke_width=1, color=C_MUTED, stroke_opacity=0.25)
                        for v in (60_000, 120_000, 180_000)])
        ylabs = VGroup(*[txt(naira(v, 0), 20, C_MUTED).move_to(ax.c2p(0, v) + LEFT * 0.2, aligned_edge=RIGHT)
                         for v in (60_000, 120_000, 180_000)])
        xlabs = VGroup(*[txt(f"Year {y}", 22, C_MUTED).move_to(ax.c2p(y, 0) + DOWN * 0.32)
                         for y in (0, 10, 20, 30)])

        laneA = Rectangle(width=width, height=0.32, fill_color=C_GREEN, fill_opacity=1, stroke_width=0) \
            .move_to([x0 + width / 2, 2.3, 0])
        laneB = Rectangle(width=width / 3, height=0.32, fill_color=C_CYAN, fill_opacity=1, stroke_width=0) \
            .move_to([x0 + width / 6, 1.65, 0])
        labA = txt("Saver A", 26, C_GREEN, bold=True).move_to([x0 - 0.25, 2.3, 0], aligned_edge=RIGHT)
        labB = txt("Saver B", 26, C_CYAN, bold=True).move_to([x0 - 0.25, 1.65, 0], aligned_edge=RIGHT)
        inA = txt("30 years", 20, INK, bold=True).move_to(laneA)
        inB = txt("10 years", 20, INK, bold=True).move_to(laneB)

        curve = ax.plot(lambda x: PRINCIPAL * (1 + ANNUAL_RATE) ** x, x_range=[0, 30],
                        color=C_CYAN, stroke_width=6)
        glow = glow_stroke(curve, C_CYAN, 5)
        marker = DashedLine(ax.c2p(0, 0), ax.c2p(0, y_top), color=C_GOLD, stroke_width=2, dash_length=0.1)

        with self.voiceover(text=f"Meet two hypothetical savers. Each invests {number_words(PRINCIPAL)} "
                                 f"naira, once, with the same assumed ten percent annual return.") as tr:
            self.play(FadeIn(header, shift=DOWN * 0.2), run_time=part(tr, 0.2))
            self.play(Create(ax), FadeIn(grid), FadeIn(ylabs), FadeIn(xlabs), run_time=part(tr, 0.4))
            self.play(FadeIn(labA), FadeIn(labB), run_time=part(tr, 0.25))

        with self.voiceover(text="Saver A leaves the money invested for thirty years. Saver B stops "
                                 "at year ten.") as tr:
            T_run = part(tr, 0.85)
            self.add(marker)
            self.play(
                GrowFromEdge(laneA, LEFT, run_time=T_run, rate_func=linear),
                GrowFromEdge(laneB, LEFT, run_time=T_run / 3, rate_func=linear),
                Create(glow, lag_ratio=0, run_time=T_run, rate_func=linear),
                MoveAlongPath(marker, Line(marker.get_center(), marker.get_center() + RIGHT * width),
                              run_time=T_run, rate_func=linear),
            )
            self.play(FadeIn(inA), FadeIn(inB), FadeOut(marker), run_time=0.4)

        dotB = Dot(ax.c2p(10, V10), radius=0.11, color=C_CYAN)
        dotA = Dot(ax.c2p(30, V30), radius=0.11, color=C_GREEN)
        dropB = DashedLine(ax.c2p(10, V10), ax.c2p(10, 0), color=C_CYAN, stroke_width=2, dash_length=0.1)
        dropA = DashedLine(ax.c2p(30, V30), ax.c2p(30, 0), color=C_GREEN, stroke_width=2, dash_length=0.1)
        trB, trA = ValueTracker(PRINCIPAL), ValueTracker(PRINCIPAL)

        def end_label(tracker, name, color, dot):
            def build():
                t = txt(f"{name}: {naira(tracker.get_value())}", 26, color, bold=True)
                return t.next_to(dot, UL, buff=0.15)
            return always_redraw(build)

        lblB, lblA = end_label(trB, "Saver B", C_CYAN, dotB), end_label(trA, "Saver A", C_GREEN, dotA)
        with self.voiceover(text=f"Saver B ends with about {number_words(V10)} naira. Saver A ends "
                                 f"with about {number_words(V30)} naira.") as tr:
            self.add(lblB, lblA)
            self.play(GrowFromCenter(dotB), Create(dropB), run_time=part(tr, 0.2))
            self.play(trB.animate(run_time=part(tr, 0.25)).set_value(V10))
            self.play(GrowFromCenter(dotA), Create(dropA), run_time=part(tr, 0.2))
            self.play(trA.animate(run_time=part(tr, 0.3)).set_value(V30))

        extra = Rectangle(width=ax.c2p(30, 0)[0] - ax.c2p(10, 0)[0], height=3.9, fill_color=C_GREEN,
                          fill_opacity=0.07, stroke_width=0).move_to(
            [(ax.c2p(10, 0)[0] + ax.c2p(30, 0)[0]) / 2, -3.1 + 3.9 / 2, 0])
        extra_txt = txt("20 extra years", 30, C_GOLD, bold=True).move_to(ax.c2p(20, 130_000))
        with self.voiceover(text="Same amount, same assumed return. The only difference is time. "
                                 "In this example, those extra twenty years make an enormous "
                                 "difference.") as tr:
            self.play(FadeIn(extra), Write(extra_txt), run_time=part(tr, 0.4))
            self.play(Circumscribe(extra_txt, color=C_GOLD), run_time=part(tr, 0.4))

        caption = txt("Same amount. Same assumed return.\nDifferent time.", 26, C_MUTED, line_spacing=0.9) \
            .move_to([x0 + 0.1, 0.1, 0], aligned_edge=LEFT)
        with self.voiceover(text="Of course, real returns vary, and starting earlier isn't a guarantee "
                                 "of coming out ahead in every situation. But it shows why time can "
                                 "be such a powerful ingredient.") as tr:
            self.play(FadeIn(caption, shift=RIGHT * 0.3), run_time=part(tr, 0.4))

    # ---- SCENE 7: REGULAR CONTRIBUTIONS --------------------------------------------------------
    def scene_07_regular(self):
        header = make_header("WHAT IF YOU INVEST REGULARLY?")

        def make_assumptions(size, buff, items):
            rows = VGroup()
            for color, s in items:
                rows.add(VGroup(Dot(radius=0.07, color=color), txt(s, size, C_TEXT)).arrange(RIGHT, buff=0.22))
            return rows.arrange(DOWN, aligned_edge=LEFT, buff=buff)

        big = make_assumptions(32, 0.38, [
            (C_GOLD, f"Start with {NAIRA}10,000"),
            (C_BLUE, f"Add {NAIRA}5,000 at the end of every month"),
            (C_GREEN, "For 10 years (120 months)"),
            (C_CYAN, "Assumed return: 10% a year  (10% / 12 each month)"),
            (C_MUTED, "No taxes, fees, or withdrawals"),
        ]).move_to(DOWN * 0.2)

        with self.voiceover(text=f"What if you invest regularly? Imagine you start with "
                                 f"{number_words(PRINCIPAL)} naira, then add "
                                 f"{number_words(MONTHLY_PMT)} naira at the end of every month, for ten "
                                 f"years.") as tr:
            self.play(FadeIn(header, shift=DOWN * 0.2), run_time=part(tr, 0.15))
            self.play(LaggedStart(*[FadeIn(big[k], shift=RIGHT * 0.3) for k in (0, 1, 2)], lag_ratio=0.5),
                      run_time=part(tr, 0.7))

        with self.voiceover(text="We'll assume ten percent a year, about point eight three percent "
                                 "each month, and ignore taxes, fees and withdrawals.") as tr:
            self.play(LaggedStart(*[FadeIn(big[k], shift=RIGHT * 0.3) for k in (3, 4)], lag_ratio=0.6),
                      run_time=part(tr, 0.6))

        # --- the future-value formula ---
        f = MathTex("FV", "=", "P(1+i)^n", "+", r"PMT \times \frac{(1+i)^n - 1}{i}")
        f[0].set_color(C_GOLD)
        f[2].set_color(C_CYAN)
        f[4].set_color(C_GREEN)
        f.scale(1.0).move_to(UP * 0.7)
        brace1, brace2 = Brace(f[2], DOWN, color=C_CYAN), Brace(f[4], DOWN, color=C_GREEN)
        lab1 = txt("growth on your\nstarting amount", 24, C_CYAN).next_to(brace1, DOWN, buff=0.12)
        lab2 = txt("growth on every\nmonthly contribution", 24, C_GREEN).next_to(brace2, DOWN, buff=0.12)
        defs = VGroup(
            txt("P = initial investment", 22, C_MUTED), txt("i = monthly rate (0.10 / 12)", 22, C_MUTED),
            txt("n = total months (120)", 22, C_MUTED), txt("PMT = monthly contribution", 22, C_MUTED),
        )
        defs_l = VGroup(defs[0], defs[1]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        defs_r = VGroup(defs[2], defs[3]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        VGroup(defs_l, defs_r).arrange(RIGHT, buff=1.0, aligned_edge=UP).move_to(DOWN * 2.6)

        with self.voiceover(text="The calculation has two parts: growth on your starting amount, "
                                 "plus growth on every monthly contribution. P is the initial "
                                 "investment, i the monthly rate, n the number of months, "
                                 "and PMT the monthly contribution.") as tr:
            self.play(FadeOut(big), run_time=part(tr, 0.12))
            self.play(Write(f), run_time=part(tr, 0.3))
            self.play(GrowFromCenter(brace1), FadeIn(lab1), GrowFromCenter(brace2), FadeIn(lab2),
                      run_time=part(tr, 0.2))
            self.play(FadeIn(defs_l), FadeIn(defs_r), run_time=part(tr, 0.2))

        # --- the live account ---
        small = make_assumptions(22, 0.18, [
            (C_GOLD, f"Start: {NAIRA}10,000"), (C_BLUE, f"Add: {NAIRA}5,000 each month"),
            (C_GREEN, "Time: 10 years"),
            (C_CYAN, "Return: 10% a year"), (C_MUTED, "No taxes or fees"),
        ]).move_to([-4.9, -0.2, 0])

        vault = RoundedRectangle(corner_radius=0.25, width=4.2, height=2.2, stroke_color=C_CYAN,
                                 stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([-0.2, -0.5, 0])
        v_title = txt("INVESTMENT ACCOUNT", 20, C_MUTED).move_to([-0.2, 0.25, 0])
        month_tr = ValueTracker(0)

        def fv_at(m):
            return future_value_monthly(PRINCIPAL, MONTHLY_PMT, ANNUAL_RATE, m)

        balance_txt = always_redraw(lambda: txt(naira(fv_at(month_tr.get_value()), 0), 46, C_GOLD, bold=True)
                                    .move_to([-0.2, -0.45, 0]))
        month_txt = always_redraw(lambda: txt(f"Month {int(round(month_tr.get_value()))} / {MONTHS}", 22, C_MUTED)
                                  .move_to([-0.2, -1.25, 0]))
        prog_line = Line([-2.3, 1.55, 0], [1.9, 1.55, 0], color=C_MUTED, stroke_width=3)
        prog_dot = always_redraw(lambda: Dot([-2.3 + 4.2 * month_tr.get_value() / MONTHS, 1.55, 0],
                                             radius=0.1, color=C_GOLD))
        prog_l = txt("Year 0", 20, C_MUTED).move_to([-2.3, 1.25, 0])
        prog_r = txt("Year 10", 20, C_MUTED).move_to([1.9, 1.25, 0])

        bar_x, bar_base = 3.9, -2.9
        bar_scale = 4.1 / FV_REG

        def contributed_at(m):
            return PRINCIPAL + MONTHLY_PMT * m

        def stacked_bar():
            m = month_tr.get_value()
            c = contributed_at(m)
            g = max(fv_at(m) - c, 0.0)
            hc, hg = c * bar_scale, max(g * bar_scale, 0.002)
            rc = Rectangle(width=1.0, height=hc, fill_color=C_BLUE, fill_opacity=1, stroke_width=0) \
                .move_to([bar_x, bar_base + hc / 2, 0])
            rg = Rectangle(width=1.0, height=hg, fill_color=C_GREEN, fill_opacity=1, stroke_width=0) \
                .move_to([bar_x, bar_base + hc + hg / 2, 0])
            return VGroup(rc, rg)

        def bar_labels():
            m = month_tr.get_value()
            c = contributed_at(m)
            g = max(fv_at(m) - c, 0.0)
            op = min(1.0, max(0.0, (m - 10) / 12))
            lc = VGroup(txt("Contributed", 22, C_BLUE, bold=True), txt(naira(c, 0), 26, C_TEXT, bold=True)) \
                .arrange(DOWN, aligned_edge=LEFT, buff=0.05)
            lg = VGroup(txt("Modeled growth", 22, C_GREEN, bold=True), txt(naira(g, 0), 26, C_TEXT, bold=True)) \
                .arrange(DOWN, aligned_edge=LEFT, buff=0.05)
            lc.move_to([bar_x + 0.75, bar_base + c * bar_scale / 2 + 0.1, 0], aligned_edge=LEFT)
            lg.move_to([bar_x + 0.75, bar_base + c * bar_scale + g * bar_scale / 2 + 0.1, 0], aligned_edge=LEFT)
            grp = VGroup(lc, lg)
            grp.set_opacity(op)
            return grp

        bar_mob = always_redraw(stacked_bar)
        bar_lab = always_redraw(bar_labels)

        # twenty small coins stand in for the monthly deposits flowing into the account
        n_coins = 20
        slot = np.array([-0.2, 0.6, 0.0])
        start_pt = np.array([-2.7, 0.9, 0.0])
        coins = [make_coin(0.17, None) for _ in range(n_coins)]
        coin_anims = []
        for c in coins:
            c.move_to(start_pt)
            arc = ArcBetweenPoints(start_pt, slot, angle=-PI / 3)
            coin_anims.append(Succession(FadeIn(c, run_time=0.12), MoveAlongPath(c, arc, run_time=0.75),
                                         FadeOut(c, run_time=0.12)))
        coin_len = 0.12 + 0.75 + 0.12

        with self.voiceover(text=f"Run the numbers, and the modeled balance after ten years is about "
                                 f"{number_words(round(FV_REG, -3))} naira.") as tr:
            self.play(FadeOut(brace1), FadeOut(lab1), FadeOut(brace2), FadeOut(lab2),
                      FadeOut(defs_l), FadeOut(defs_r),
                      f.animate.scale(0.62).move_to(UP * 2.35), run_time=part(tr, 0.2))
            self.play(FadeIn(small, shift=RIGHT * 0.3), FadeIn(vault), FadeIn(v_title),
                      Create(prog_line), FadeIn(prog_l), FadeIn(prog_r), run_time=part(tr, 0.2))
            self.add(balance_txt, month_txt, prog_dot, bar_mob, bar_lab)
            run = part(tr, 0.5, floor=3.0)
            lag = max(0.02, (run - coin_len) / ((n_coins - 1) * coin_len))
            self.play(month_tr.animate(run_time=run, rate_func=linear).set_value(MONTHS),
                      LaggedStart(*coin_anims, lag_ratio=lag))
            self.play(Flash(vault, color=C_GOLD, flash_radius=2.4, run_time=0.9))

        rect_c = Rectangle(width=1.0, height=CONTRIBUTED * bar_scale, stroke_width=0, fill_opacity=0) \
            .move_to([bar_x, bar_base + CONTRIBUTED * bar_scale / 2, 0])
        rect_g = Rectangle(width=1.0, height=GROWTH_REG * bar_scale, stroke_width=0, fill_opacity=0) \
            .move_to([bar_x, bar_base + CONTRIBUTED * bar_scale + GROWTH_REG * bar_scale / 2, 0])
        with self.voiceover(text=f"You contributed {number_words(CONTRIBUTED)} naira in total. The "
                                 f"rest, about {number_words(round(GROWTH_REG, -3))} naira, is "
                                 f"modeled growth.") as tr:
            self.play(Circumscribe(rect_c, color=C_BLUE, run_time=part(tr, 0.4)))
            self.play(Circumscribe(rect_g, color=C_GREEN, run_time=part(tr, 0.4)))

        caveat = txt("Hypothetical example: real returns rise and fall, and are never guaranteed",
                     22, C_GOLD).move_to([-1.2, -2.35, 0])
        with self.voiceover(text="Consistency can matter alongside your starting amount. But this is "
                                 "hypothetical. Real returns go up and down, and are never "
                                 "guaranteed.") as tr:
            self.play(FadeIn(caveat, shift=UP * 0.2), run_time=part(tr, 0.4))

    # ---- SCENE 8: COMPOUNDING CAN WORK AGAINST YOU ------------------------------------------------
    def scene_08_debt(self):
        tint = Rectangle(width=16, height=9, fill_color=C_RED, fill_opacity=0.0, stroke_width=0).set_z_index(-6)
        header = make_header("COMPOUND INTEREST CAN WORK AGAINST YOU", C_RED)
        self.add(tint)

        def panel(cx, title, accent):
            frame = RoundedRectangle(corner_radius=0.2, width=6.2, height=4.7, stroke_color=accent,
                                     stroke_width=2, fill_color=PANEL, fill_opacity=0.9).move_to([cx, 0.15, 0])
            return VGroup(frame, txt(title, 30, accent, bold=True).move_to([cx, 2.05, 0]))

        def bullets(cx, lines, color):
            rows = VGroup(*[VGroup(Dot(radius=0.07, color=color), txt(s, 26, C_TEXT)).arrange(RIGHT, buff=0.22)
                            for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            return rows.move_to([cx, 0.95, 0])

        def bars(cx, base_color, top_color):
            """Same three-step compounding shape in both panels; only the meaning/colour differs."""
            base_y, out = -1.9, VGroup()
            for k in range(3):
                total = 0.8 * 1.3 ** (k + 1)
                x = cx - 1.5 + 1.1 * k
                b = Rectangle(width=0.8, height=0.8, fill_color=base_color, fill_opacity=1, stroke_width=0) \
                    .move_to([x, base_y + 0.4, 0])
                t = Rectangle(width=0.8, height=total - 0.8, fill_color=top_color, fill_opacity=1, stroke_width=0) \
                    .next_to(b, UP, buff=0)
                out.add(VGroup(b, t))
            return out

        pA, pB = panel(-3.5, "BUILDING WEALTH", C_GREEN), panel(3.5, "HIGH-INTEREST DEBT", C_RED)
        bulA = bullets(-3.5, ["Money is invested", "Returns accumulate", "Growth can compound"], C_GREEN)
        bulB = bullets(3.5, ["Debt balance outstanding", "Interest charges accumulate",
                             "Unpaid interest may increase it"], C_RED)
        barsA, barsB = bars(-3.5, C_BLUE, C_GREEN), bars(3.5, C_RED_DARK, C_RED)
        arrA = Arrow([-1.55, -1.9, 0], [-1.55, -0.2, 0], color=C_GREEN, stroke_width=6, buff=0)
        arrB = Arrow([5.45, -1.9, 0], [5.45, -0.2, 0], color=C_RED, stroke_width=6, buff=0)

        with self.voiceover(text="But compounding isn't automatically good news. The same mathematics "
                                 "that can grow savings can also work against you.") as tr:
            self.play(tint.animate(run_time=part(tr, 0.6)).set_fill(opacity=0.07),
                      FadeIn(header, shift=DOWN * 0.2))
            self.play(FadeIn(pA, shift=RIGHT * 0.3), FadeIn(pB, shift=LEFT * 0.3), run_time=part(tr, 0.35))

        with self.voiceover(text="When you invest and reinvest the returns, compounding can help your "
                                 "money grow over time.") as tr:
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in bulA], lag_ratio=0.35),
                      run_time=part(tr, 0.45))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in barsA], lag_ratio=0.3),
                      GrowArrow(arrA), run_time=part(tr, 0.45))

        with self.voiceover(text="But when you borrow, and interest builds up on an unpaid balance, "
                                 "the amount you owe can grow too. Credit card debt is a common "
                                 "example, and the longer it's left, the more expensive it can "
                                 "become.") as tr:
            self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in bulB], lag_ratio=0.35),
                      run_time=part(tr, 0.4))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in barsB], lag_ratio=0.3),
                      GrowArrow(arrB), run_time=part(tr, 0.45))

        pill = VGroup(
            RoundedRectangle(corner_radius=0.3, width=7.6, height=0.7, stroke_color=C_GOLD, stroke_width=2.5,
                             fill_color=PANEL, fill_opacity=1),
            txt("Same principle. Very different outcomes.", 28, C_GOLD, bold=True),
        ).move_to(DOWN * 2.95)
        foot = txt("Terms vary by lender and account.", 22, C_MUTED).move_to(DOWN * 3.55)
        arrL = Arrow(pill.get_top() + LEFT * 1.8, [-3.5, -2.25, 0], buff=0.05, color=C_GREEN, stroke_width=4)
        arrR = Arrow(pill.get_top() + RIGHT * 1.8, [3.5, -2.25, 0], buff=0.05, color=C_RED, stroke_width=4)
        with self.voiceover(text="Same principle, very different outcomes. Different loans work in "
                                 "different ways, so always check the terms, and how interest is "
                                 "charged, before you borrow.") as tr:
            self.play(FadeIn(pill, shift=UP * 0.2), GrowArrow(arrL), GrowArrow(arrR), run_time=part(tr, 0.4))
            self.play(FadeIn(foot), Circumscribe(pill[1], color=C_GOLD), run_time=part(tr, 0.4))

    # ---- SCENE 9: FIVE PRACTICAL LESSONS ---------------------------------------------------------------
    def scene_09_lessons(self):
        header = make_header("FIVE PRACTICAL LESSONS", C_GOLD)
        card_w, card_h = 2.3, 4.0
        xs = [(i - 2) * 2.48 for i in range(5)]
        accents = [C_CYAN, C_BLUE, C_GOLD, C_RED, C_GREEN]
        texts = ["Start as early\nas practical", "Contribute\nconsistently,\nwithin your\nmeans",
                 "Understand the\nrisks and fees", "Don't let\nexpensive debt\ngrow unchecked",
                 "Be patient.\nReturns are not\nguaranteed"]

        def card(i):
            frame = RoundedRectangle(corner_radius=0.2, width=card_w, height=card_h, stroke_color=accents[i],
                                     stroke_width=2.5, fill_color=PANEL, fill_opacity=0.95).move_to([xs[i], 0, 0])
            badge = VGroup(Circle(radius=0.2, fill_color=accents[i], fill_opacity=1, stroke_width=0),
                           txt(str(i + 1), 22, INK, bold=True)).move_to([xs[i] - card_w / 2 + 0.35, card_h / 2 - 0.35, 0])
            label = txt(texts[i], 22, C_TEXT, line_spacing=0.9).move_to([xs[i], -0.95, 0])
            return VGroup(frame, badge, label)

        cards = [card(i) for i in range(5)]
        icon_pos = lambda i: np.array([xs[i], 0.8, 0.0])

        # --- five small icon builders (pure Manim primitives) ---
        clock_face = Circle(radius=0.5, stroke_color=C_CYAN, stroke_width=4, fill_opacity=0).move_to(icon_pos(0))
        hand_min = Line(clock_face.get_center(), clock_face.get_center() + UP * 0.38, color=C_CYAN, stroke_width=4)
        hand_hr = Line(clock_face.get_center(), clock_face.get_center() + RIGHT * 0.24, color=C_TEXT, stroke_width=4)
        clock = VGroup(clock_face, hand_min, hand_hr, Dot(clock_face.get_center(), radius=0.05, color=C_TEXT))

        coins_icon = coin_stack(4, width=0.9).move_to(icon_pos(1) + DOWN * 0.1)

        tri = Triangle(color=C_GOLD, stroke_width=5, fill_color=C_GOLD, fill_opacity=0.15).scale(0.55) \
            .move_to(icon_pos(2))
        bang = txt("!", 40, C_GOLD, bold=True).move_to(tri.get_center() + DOWN * 0.05)
        warn = VGroup(tri, bang)

        debt_bars = VGroup(*[Rectangle(width=0.28, height=h, fill_color=C_RED, fill_opacity=1, stroke_width=0)
                             for h in (0.35, 0.6, 0.95)]).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)
        debt_bars.move_to(icon_pos(3) + DOWN * 0.1)
        debt_arrow = Arrow(debt_bars.get_corner(DL) + UP * 0.05, debt_bars.get_corner(UR) + UP * 0.35,
                           color=C_RED_DARK, stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.2)
        debt = VGroup(debt_bars, debt_arrow)

        stem = Line(icon_pos(4) + DOWN * 0.45, icon_pos(4) + UP * 0.1, color=C_GREEN, stroke_width=6)
        leaf_l = Ellipse(width=0.5, height=0.22, fill_color=C_GREEN, fill_opacity=1, stroke_width=0) \
            .rotate(PI / 6).move_to(stem.get_top() + LEFT * 0.25 + DOWN * 0.02)
        leaf_r = Ellipse(width=0.5, height=0.22, fill_color=C_GREEN, fill_opacity=1, stroke_width=0) \
            .rotate(-PI / 6).move_to(stem.get_top() + RIGHT * 0.25 + DOWN * 0.02)
        sprout = VGroup(stem, leaf_l, leaf_r)

        disclaimer = txt("General education only, not personal financial advice", 22, C_MUTED).move_to(DOWN * 2.85)

        with self.voiceover(text="So what can we take away from all this? Here are five practical "
                                 "lessons.") as tr:
            self.play(FadeIn(header, shift=DOWN * 0.2), run_time=part(tr, 0.3))
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.15),
                      run_time=part(tr, 0.6))

        with self.voiceover(text="One: start as early as practical, because time is the engine of "
                                 "compounding. Two: contribute consistently, within your means, "
                                 "even if the amounts are small.") as tr:
            self.play(FadeIn(clock), run_time=part(tr, 0.15))
            self.play(Rotate(hand_min, angle=-TAU, about_point=clock_face.get_center(), rate_func=linear),
                      Rotate(hand_hr, angle=-TAU / 12, about_point=clock_face.get_center(), rate_func=linear),
                      run_time=part(tr, 0.35))
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.8) for c in coins_icon], lag_ratio=0.3),
                      run_time=part(tr, 0.35))

        with self.voiceover(text="Three: understand the risks and fees of any investment, because "
                                 "costs and ups and downs both matter.") as tr:
            self.play(Create(tri), run_time=part(tr, 0.3))
            self.play(Write(bang), Indicate(warn, color=C_GOLD, scale_factor=1.2), run_time=part(tr, 0.4))

        with self.voiceover(text="Four: don't let expensive debt grow unchecked. Five: be patient, "
                                 "and remember that returns are never guaranteed.") as tr:
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in debt_bars], lag_ratio=0.3),
                      GrowArrow(debt_arrow), run_time=part(tr, 0.4))
            self.play(GrowFromEdge(stem, DOWN), run_time=part(tr, 0.2))
            self.play(GrowFromCenter(leaf_l), GrowFromCenter(leaf_r), run_time=part(tr, 0.2))

        with self.voiceover(text="This is general education, not personal financial advice.") as tr:
            self.play(FadeIn(disclaimer, shift=UP * 0.2), run_time=part(tr, 0.4))

    # ---- SCENE 10: THE CLOSING --------------------------------------------------------------------------
    def scene_10_closing(self):
        base_y = -3.0
        coin = make_coin(0.62)
        stack = coin_stack(12, width=1.5).move_to([0, base_y, 0], aligned_edge=DOWN)

        # long-term growth curve behind everything
        curve = ParametricFunction(
            lambda t: np.array([-6.5 + 13 * t, -2.7 + 4.8 * (math.exp(3.2 * t) - 1) / (math.exp(3.2) - 1), 0]),
            t_range=[0, 1], stroke_width=5, color=C_CYAN)
        curve_glow = glow_stroke(curve, C_CYAN, 4)

        line1 = txt("Small steps today.", 46, C_TEXT, bold=True)
        line2 = txt("More possibilities tomorrow.", 46, C_TEXT, bold=True)
        msg = VGroup(line1, line2).arrange(DOWN, buff=0.25).move_to(UP * 1.5)
        power = txt("Understand the power of time.", 40, C_GOLD, bold=True).move_to(UP * 0.15)
        sub_pill = VGroup(
            RoundedRectangle(corner_radius=0.3, width=10.2, height=1.3, stroke_color=C_GOLD, stroke_width=2.5,
                             fill_color=PANEL, fill_opacity=1),
            VGroup(txt("SUBSCRIBE", 34, C_GOLD, bold=True),
                   txt("for more visual explanations of money, business and economics", 24, C_TEXT))
            .arrange(DOWN, buff=0.12),
        ).move_to(DOWN * 1.9)

        with self.voiceover(text="So, let's bring it back to that single coin.") as tr:
            self.play(GrowFromCenter(coin), run_time=part(tr, 0.5))
            self.play(Flash(coin, color=C_GOLD, flash_radius=0.9, run_time=0.8))

        with self.voiceover(text="Compound interest isn't magic. It's math, working with time. "
                                 "Small steps today can create more possibilities tomorrow.") as tr:
            self.play(ReplacementTransform(coin, stack[0]), run_time=part(tr, 0.15))
            self.play(Create(curve_glow, lag_ratio=0, run_time=part(tr, 0.6), rate_func=smooth),
                      LaggedStart(*[FadeIn(stack[k], shift=DOWN * 0.9) for k in range(1, 12)],
                                  lag_ratio=0.25, run_time=part(tr, 0.6)))
            self.play(Write(line1), Write(line2), run_time=part(tr, 0.25))

        with self.voiceover(text="Time, consistency, and a clear understanding of risk can make a real "
                                 "difference to your financial decisions. And remember, returns are "
                                 "never guaranteed.") as tr:
            self.play(Write(power), Flash(power, color=C_GOLD, flash_radius=1.6, run_time=0.9),
                      run_time=part(tr, 0.45))
            self.play(Circumscribe(power, color=C_GOLD), run_time=part(tr, 0.35))

        with self.voiceover(text="If you enjoyed this, subscribe for more visual explanations of "
                                 "money, business, and economics. Thanks for watching.") as tr:
            self.play(FadeOut(stack, shift=DOWN * 0.3), FadeIn(sub_pill, shift=UP * 0.3), run_time=part(tr, 0.4))
            self.play(Indicate(sub_pill[1][0], color=C_GOLD, scale_factor=1.15), run_time=part(tr, 0.3))


# ======================================================================================
# 6. COMMAND-LINE VOICE CHECK:  python compound_interest.py --check-voice
# ======================================================================================
if __name__ == "__main__":
    if "--check-voice" in sys.argv:
        out = Path(tempfile.gettempdir()) / "edge_tts_voice_check.mp3"
        try:
            _run_coroutine(lambda: EdgeTTSService._save_audio(
                "Hello. This is the narrator voice for the compound interest video.", out))
            size = out.stat().st_size if out.exists() else 0
            if size < 512:
                raise EdgeTTSSynthesisError("Edge TTS produced an empty file.")
            print(f"OK: synthesized {size:,} bytes with {VOICE} (rate {RATE}, volume {VOLUME}) -> {out}")
        except Exception as exc:
            print(f"FAILED: {type(exc).__name__}: {exc}")
            sys.exit(1)
    else:
        print("Render with:  manim -pql compound_interest.py CompoundInterestVideo\n"
              "Voice check:  python compound_interest.py --check-voice")