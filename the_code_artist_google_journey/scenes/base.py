"""Shared scene behaviour: voice service, background, chapter tag, helpers.

Every chapter scene inherits from CodeArtistScene (2D, moving camera) or
CodeArtist3DScene (3D). Both lock the narration to EdgeTTSService.
"""

from __future__ import annotations

from contextlib import contextmanager

import numpy as np
from manim import (
    DOWN, LEFT, UL, UP, FadeIn, MoveAlongPath, MovingCameraScene, ThreeDScene, VMobject, linear,
    rate_functions,
)
from manim_voiceover import VoiceoverScene

import audio_config as A
import theme as T
from components.core import bg_grid
from components.diagrams import ChapterTag
from services.edge_tts_service import EdgeTTSService


class _CodeArtistMixin:
    chapter_number: int = 0
    chapter_title: str = ""

    def _common_setup(self, fixed_tag: bool = False):
        self.camera.background_color = T.BG
        # Captions are deliberately not burned into the video.
        self.set_speech_service(EdgeTTSService(), create_subcaption=False)
        self.grid = bg_grid()
        self.add(self.grid)
        self.tag = None
        if self.chapter_number:
            self.tag = ChapterTag(self.chapter_number, self.chapter_title).to_corner(UL, buff=0.4)

    # ── narration helpers ────────────────────────────────────────────────
    BEAT = 0.45  # breathing room after every narration block

    @contextmanager
    def vo(self, text: str):
        """One narration block, followed by a short beat so visuals can land."""
        with self.voiceover(text=text) as tracker:
            yield tracker
        self.wait(self.BEAT)

    def at(self, mark: str):
        """Hold until the narrator reaches <bookmark mark='...'/>."""
        self.wait_until_bookmark(mark)

    def beat(self, seconds: float = 0.6):
        """A breathing pause between narration blocks."""
        self.wait(seconds)

    def sfx(self, key: str, time_offset: float = 0.0):
        path = A.SFX.get(key)
        if path is not None:
            self.add_sound(str(path), time_offset=time_offset, gain=A.SFX_GAIN_DB)

    def others(self, *keep):
        """Every visible VMobject except the grid and `keep` (for clean hand-off fades)."""
        keep_ids = {id(k) for k in keep} | {id(self.grid)}
        return [m for m in self.mobjects if isinstance(m, VMobject) and id(m) not in keep_ids]

    def show_tag(self):
        if self.tag is not None:
            return FadeIn(self.tag, shift=DOWN * 0.2)
        return None

    # ── motion helpers ───────────────────────────────────────────────────
    @staticmethod
    def path_through(points) -> VMobject:
        m = VMobject()
        m.set_points_smoothly([np.array(p) for p in points]) if len(points) > 2 else m.set_points_as_corners(
            [np.array(p) for p in points])
        return m

    @staticmethod
    def corner_path(points) -> VMobject:
        m = VMobject()
        m.set_points_as_corners([np.array(p) for p in points])
        return m

    def travel(self, mob, points, run_time: float = 2.0, smooth: bool = False, rate=rate_functions.ease_in_out_sine):
        path = self.path_through(points) if smooth else self.corner_path(points)
        mob.move_to(points[0])
        return MoveAlongPath(mob, path, run_time=run_time, rate_func=rate)


class CodeArtistScene(_CodeArtistMixin, VoiceoverScene, MovingCameraScene):
    def setup(self):
        MovingCameraScene.setup(self)
        self._common_setup()

    @property
    def frame(self):
        return self.camera.frame


class CodeArtist3DScene(_CodeArtistMixin, VoiceoverScene, ThreeDScene):
    def setup(self):
        ThreeDScene.setup(self)
        self._common_setup()
        self.add_fixed_in_frame_mobjects(self.grid)

    def show_tag(self):
        if self.tag is None:
            return None
        self.add_fixed_in_frame_mobjects(self.tag)
        self.remove(self.tag)
        return FadeIn(self.tag, shift=DOWN * 0.2)


def typing(mob, run_time: float = 1.0):
    """Typewriter reveal for any Text, CodePanel line or VGroup of glyphs."""
    from manim import ShowIncreasingSubsets, VGroup
    glyphs = VGroup(*mob.family_members_with_points())
    return ShowIncreasingSubsets(glyphs, run_time=run_time, rate_func=linear)
