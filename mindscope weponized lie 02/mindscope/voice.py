"""Voice + timing layer.

Two render modes, chosen with the MINDSCOPE_MODE environment variable:

  timed (default)  Silent render. Every narration segment occupies a fixed
                   slot. The exact start time of each segment and every sound
                   cue is written to build/timeline/<Scene>.json so the
                   voiceover can be generated and laid in later, frame-exact.

  tts              Live manim-voiceover render with EdgeTTSService. Animation
                   timing follows the real audio. Needs internet access to
                   Microsoft's Edge TTS endpoint.
"""
from __future__ import annotations

import asyncio
import json
import os
from contextlib import contextmanager
from pathlib import Path

from manim import *  # noqa: F401,F403
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.base import SpeechService

from .narration import SEGMENTS
from . import style as S

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"

MODE = os.environ.get("MINDSCOPE_MODE", "timed").lower()
ROOT = Path(__file__).resolve().parent.parent
TIMELINE_DIR = ROOT / "build" / "timeline"


class EdgeTTSError(RuntimeError):
    pass


class EdgeTTSService(SpeechService):
    """Edge TTS speech service. Exact voice/rate/volume; never falls back.

    Adapted to manim-voiceover >= 0.4, where generate_from_text must return
    the voiceover cache dict instead of None.
    """

    def __init__(self, voice=VOICE, rate=RATE, volume=VOLUME, **kwargs):
        super().__init__(**kwargs)
        self.voice = voice
        self.rate = rate
        self.volume = volume

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        import edge_tts

        if cache_dir is None:
            cache_dir = self.cache_dir
        input_data = {"input_text": text, "service": "edge_tts", "voice": self.voice, "rate": self.rate, "volume": self.volume}
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached
        audio_path = str(path) if path is not None else self.get_audio_basename(input_data) + ".mp3"
        out = Path(cache_dir) / audio_path

        async def synthesize():
            communicate = edge_tts.Communicate(text=text, voice=self.voice, rate=self.rate, volume=self.volume)
            await communicate.save(str(out))

        try:
            asyncio.run(synthesize())
        except Exception as e:  # no silent voice substitution, ever
            raise EdgeTTSError(f"Edge TTS failed for voice {self.voice} (rate {self.rate}): {e}") from e
        if not out.exists() or out.stat().st_size == 0:
            raise EdgeTTSError(f"Edge TTS produced no audio for: {text[:60]}...")
        return {"input_text": text, "input_data": input_data, "original_audio": audio_path}


class SlotTracker:
    """Stand-in for VoiceoverTracker in timed mode."""

    def __init__(self, scene, start, duration):
        self.scene = scene
        self.start = start
        self.duration = duration

    def get_remaining_duration(self, buff=0.0):
        return max(0.0, self.start + self.duration - self.scene.renderer.time + buff)


class NarratedScene(VoiceoverScene, MovingCameraScene):
    SCENE_KEY = "s0"
    MOOD = "dark"          # music bed mood for this scene
    NARRATION = None       # dict sid -> Segment; defaults to Episode 1
    TIMELINE_SUBDIR = ""   # e.g. "ep02" / "ep02_short"

    def setup(self):
        # per-scene text cache: parallel renders never write the same SVG file
        td = ROOT / "media" / "texts" / type(self).__name__
        td.mkdir(parents=True, exist_ok=True)
        config.text_dir = str(td)
        MovingCameraScene.setup(self)
        self.camera.background_color = S.BG
        self._timeline = {"scene": type(self).__name__, "mood": self.MOOD, "segments": [], "cues": []}
        portrait = config.frame_height > config.frame_width
        self.bg = S.background_image(ROOT / "assets" / ("bg_vignette_portrait.png" if portrait else "bg_vignette.png"), portrait=portrait)
        self.add(self.bg)
        if MODE == "tts":
            self.set_speech_service(EdgeTTSService())

    # ---------------------------------------------------------------- core
    @property
    def now(self):
        return self.renderer.time

    @contextmanager
    def say(self, sid):
        seg = (self.NARRATION or SEGMENTS)[sid]
        if MODE == "tts":
            start = self.now
            with self.voiceover(text=seg.text) as tracker:
                self._timeline["segments"].append({"id": sid, "text": seg.text, "start": round(start, 4), "slot": round(tracker.duration, 3)})
                yield tracker
        else:
            start = self.now
            self._timeline["segments"].append({"id": sid, "text": seg.text, "start": round(start, 4), "slot": seg.slot})
            tr = SlotTracker(self, start, seg.slot)
            yield tr
            rem = tr.get_remaining_duration()
            if rem > 1 / 60:
                self.wait(rem)
        if seg.gap > 0:
            self.wait(seg.gap)

    def sfx(self, name, gain_db=0.0):
        self._timeline["cues"].append({"t": round(self.now, 4), "name": name, "gain_db": gain_db})

    def mood(self, name):
        self._timeline["cues"].append({"t": round(self.now, 4), "name": "mood:" + name, "gain_db": 0})

    def beat(self, t=1.0):
        self.wait(t)

    def tear_down(self):
        super().tear_down()
        self._timeline["duration"] = round(self.now, 4)
        d = TIMELINE_DIR / self.TIMELINE_SUBDIR if self.TIMELINE_SUBDIR else TIMELINE_DIR
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{type(self).__name__}.json").write_text(json.dumps(self._timeline, indent=1))

    # ------------------------------------------------------------- helpers
    def chapter(self, number, title):
        """Short documentary chapter card."""
        self.sfx("whoosh", -4)
        n = S.spaced(number, size=24, color=S.TRUTH, weight=BOLD)
        t = S.H(title, size=60)
        S.fit(t, S.SAFE_W - 1)
        line = S.rule(0.01, S.TRUTH)
        grp = VGroup(n, t).arrange(DOWN, buff=0.35)
        line.next_to(t, DOWN, buff=0.35)
        self.play(FadeIn(n, shift=UP * 0.2), FadeIn(t, shift=UP * 0.3), run_time=0.9)
        self.play(line.animate.become(S.rule(t.width * 0.6, S.TRUTH).move_to(line)), run_time=0.7)
        self.wait(1.2)
        self.play(FadeOut(VGroup(grp, line), shift=UP * 0.2), run_time=0.6)

    def show_statement(self, lines, colors=None, size=60, hold=2.6, glow_idx=None, glow_color=S.TRUTH, sound="impact"):
        rows = S.statement(lines, colors, size=size)
        if sound:
            self.sfx(sound, -3)
        anims = [FadeIn(r, shift=UP * 0.25) for r in rows]
        self.play(LaggedStart(*anims, lag_ratio=0.35), run_time=1.0 + 0.3 * len(rows))
        halo = None
        if glow_idx is not None:
            halo = S.glow(rows[glow_idx], glow_color, layers=5, spread=0.03, opacity=0.14)
            self.play(FadeIn(halo), rows[glow_idx].animate.set_color(glow_color), run_time=0.8)
        self.wait(hold)
        grp = VGroup(rows, halo) if halo else rows
        self.play(FadeOut(grp), run_time=0.7)

    def narrated_statement(self, sid, lines, colors=None, size=60, glow_idx=None, glow_color=S.TRUTH, sound="impact", keep=False):
        """Key statement shown while the narrator says it, so it never sits silent."""
        rows = S.statement(lines, colors, size=size)
        halo = None
        with self.say(sid) as tr:
            if sound:
                self.sfx(sound, -4)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.25, scale=1.04) for r in rows], lag_ratio=0.3),
                      run_time=min(1.4, 0.6 + 0.3 * len(rows)))
            if glow_idx is not None:
                halo = S.glow(rows[glow_idx], glow_color, layers=5, spread=0.03, opacity=0.14)
                self.play(FadeIn(halo), rows[glow_idx].animate.set_color(glow_color), run_time=0.6)
        grp = VGroup(rows, halo) if halo else rows
        if keep:
            return grp
        self.play(FadeOut(grp, shift=UP * 0.15), run_time=0.5)

    def tag_chapter(self, number, title, color=None, hold=1.0):
        """Kinetic chapter title that shrinks into a persistent top-left lower-third.
        Call inside a say() block so the narrator is already talking."""
        color = color or S.TRUTH
        self.sfx("whoosh", -6)
        n = S.spaced(number, size=24, color=color, weight=BOLD)
        t = S.H(title, size=64)
        S.fit(t, S.SAFE_W - 1)
        grp = VGroup(n, t).arrange(DOWN, buff=0.3)
        bar = Rectangle(width=0.08, height=grp.height + 0.1, stroke_width=0, fill_color=color, fill_opacity=1).next_to(grp, LEFT, buff=0.3)
        self.play(FadeIn(n, shift=RIGHT * 0.3), FadeIn(t, shift=RIGHT * 0.5), GrowFromCenter(bar), run_time=0.8)
        self.wait(hold)
        whole = VGroup(bar, n, t)
        target = whole.copy().scale(0.36)
        portrait = config.frame_height > config.frame_width
        target.to_corner(UL, buff=0.45)
        if portrait:
            target.shift(DOWN * 0.9)
        self.play(Transform(whole, target), run_time=0.7)
        whole.set_opacity(0.75)
        self.chapter_tag = whole
        return whole

    def clear_all(self, run_time=0.8, keep=()):
        keep = set(keep) | {self.bg}
        mobs = [m for m in self.mobjects if m not in keep]
        for m in mobs:
            m.clear_updaters()
            for sm in m.get_family():
                sm.clear_updaters()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def end_scene(self):
        self.clear_all(0.9)
        self.wait(0.4)
