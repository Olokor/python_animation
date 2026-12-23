"""
DocScene: the base for every chapter.

Beat timing
-----------
Each narrated moment is wrapped in `with self.beat("c03") as b:`. Inside, the
scene animates. On exit the beat is padded with a wait so it lasts at least
as long as its planned narration, and its start/end time is written to
manifest/<Scene>.json. sync_voice.py later reads that manifest, voices every
beat with Edge TTS, and lines each line up with the frame where its beat
starts, holding the last frame of a beat when a line runs long.

`b.d` is the planned narration length in seconds, so animations inside a
beat can be paced to it: `self.play(..., run_time=b.d * 0.3)`.
"""
import json
import os
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from manim import (
    MovingCameraScene, VGroup, Mobject, FadeIn, FadeOut, Write, Transform,
    AnimationGroup, Succession, LaggedStart, Rotate, config, rate_functions,
    ORIGIN, UP, DOWN, LEFT, RIGHT, DEGREES, PI, Rectangle,
)
from .style import *
from .props import notebook_page
from . import fx
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from narration import NARRATION, planned_seconds  # noqa: E402

MANIFEST_DIR = ROOT / "manifest"


class BeatInfo:
    def __init__(self, bid, text, d):
        self.id = bid
        self.text = text
        self.d = d


class DocScene(MovingCameraScene):
    scene_key = None  # key into NARRATION; defaults to class name

    def setup(self):
        super().setup()
        self.camera.background_color = BG
        self._beats = []
        self._key = self.scene_key or type(self).__name__
        self._lines = dict(NARRATION.get(self._key, []))
        self._used = set()

    # ----------------------------------------------------------- timing
    @property
    def now(self):
        return self.renderer.time

    @contextmanager
    def beat(self, bid, min_d=0.0, extra=0.0):
        if bid not in self._lines:
            raise KeyError(f"{self._key}: unknown beat '{bid}'")
        if bid in self._used:
            raise KeyError(f"{self._key}: beat '{bid}' used twice")
        self._used.add(bid)
        text = self._lines[bid]
        d = max(planned_seconds(text), min_d)
        start = self.now
        info = BeatInfo(bid, text, d)
        yield info
        elapsed = self.now - start
        target = d + extra
        if elapsed < target - 1e-3:
            self.wait(target - elapsed)
        self._beats.append(dict(id=bid, text=text, start=round(start, 4),
                                end=round(self.now, 4), planned=round(d, 3)))

    def tear_down(self):
        missing = [b for b in self._lines if b not in self._used]
        if missing:
            raise RuntimeError(f"{self._key}: narration beats never played: {missing}")
        MANIFEST_DIR.mkdir(parents=True, exist_ok=True)
        out = dict(scene=self._key, fps=config.frame_rate, duration=round(self.now, 4),
                   beats=self._beats)
        (MANIFEST_DIR / f"{self._key}.json").write_text(json.dumps(out, indent=2))
        super().tear_down()

    # ----------------------------------------------------------- helpers
    @property
    def frame(self):
        return self.camera.frame

    def reset_camera(self, run_time=0.0):
        if run_time:
            self.play(self.frame.animate.move_to(ORIGIN).set(width=config.frame_width), run_time=run_time)
        else:
            self.frame.move_to(ORIGIN).set(width=config.frame_width)

    def stage_mobs(self, keep=()):
        return [m for m in self.mobjects if m is not self.frame and m not in keep]

    def fade_all(self, keep=()):
        return [FadeOut(m) for m in self.stage_mobs(keep)]

    def clear_stage(self, run_time=0.6, keep=()):
        mobs = [m for m in self.mobjects if m is not self.frame and m not in keep]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)
        for m in mobs:
            m.clear_updaters()
        self.remove(*mobs)

    def chapter_card(self, num, title, bid):
        """Jordan's notebook page with the lesson number in handwriting."""
        with self.beat(bid, min_d=3.4) as b:
            page = notebook_page(7.2, 4.4)
            n = hand(f"{num:02d}", 120, ManimColor("#2B3A67")).move_to(page.get_center() + UP * 0.55 + LEFT * 0.4)
            t = head(title, 40, INK)
            fit_width(t, 5.6)
            t.next_to(n, DOWN, buff=0.35).set_x(page.get_center()[0] + 0.3)
            under = Rectangle(width=t.width * 0.9, height=0.06, fill_color=GOLD, fill_opacity=1, stroke_width=0).next_to(t, DOWN, buff=0.14)
            card = VGroup(page, n, t, under)
            card.move_to(self.frame.get_center())
            card.shift(DOWN * 9)
            card.rotate(-6 * DEGREES)
            self.add(card)
            self.play(card.animate.shift(UP * 9).rotate(6 * DEGREES), run_time=0.7, rate_func=rate_functions.ease_out_cubic)
            self.play(Write(n), run_time=0.6)
            self.play(FadeIn(t, shift=UP * 0.15), FadeIn(under), run_time=0.5)
            self.wait(max(0.2, b.d - 2.6))
            # page turn: flip the page out of frame
            self.play(card.animate.shift(UP * 9 + LEFT * 2).rotate(14 * DEGREES), run_time=0.7, rate_func=rate_functions.ease_in_cubic)
            self.remove(card)

    def show_key_line(self, text, hold=2.4, size=44, color=TEXT, y=0.0, with_bar=True, keep=False):
        k = key_line(text, size, color=color)
        k.move_to(self.frame.get_center() + UP * y)
        shade = Rectangle(width=config.frame_width * 2, height=k.height + 1.2, fill_color=BG_DEEP,
                          fill_opacity=0.82, stroke_width=0).move_to(k)
        bar = Rectangle(width=1.4, height=0.08, fill_color=GOLD, fill_opacity=1, stroke_width=0).next_to(k, UP, buff=0.35)
        g = VGroup(shade, bar, k) if with_bar else VGroup(shade, k)
        shade.set_z_index(900); bar.set_z_index(901); k.set_z_index(901)
        self.play(FadeIn(shade), run_time=0.35)
        anims = [Write(k)] + ([FadeIn(bar)] if with_bar else [])
        self.play(*anims, run_time=1.1)
        self.wait(hold)
        if not keep:
            self.play(FadeOut(g), run_time=0.5)
        return g
