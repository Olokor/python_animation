"""DocScene: the base class every chapter inherits from.

It wires up the camera, the voice, sound design and a few storytelling helpers
so the chapter files can focus on the story.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from manim import (
    AnimationGroup, Create, Dot, FadeIn, FadeOut, Group, LaggedStart, Line,
    MovingCameraScene, ReplacementTransform, Restore, Succession, VGroup, Write,
    always_redraw, config, smooth, linear, DOWN, UP, LEFT, RIGHT, ORIGIN,
)
from manim_voiceover import VoiceoverScene

from .sfx import GAIN, sfx_path
from .style import BG, GOLD, GREY, WHITE, H1, H3, SMALL, bold, txt
from .voice import make_speech_service

config.background_color = BG

TIMELINE_Y = -2.3          # the running gold timeline sits in the bottom third
FRAME_W = config.frame_width
FRAME_H = config.frame_height


class Beats:
    """Turns fractions of the current narration into run times.

    with self.voiceover(text=...) as tr:
        b = Beats(tr)
        self.play(..., run_time=b(0.3))   # 30% of the spoken line
    """

    def __init__(self, tracker, minimum=0.25):
        self.duration = tracker.duration
        self.minimum = minimum

    def __call__(self, frac):
        return max(self.minimum, self.duration * frac)


class DocScene(VoiceoverScene, MovingCameraScene):
    chapter_number: int = 0
    chapter_title: str = ""

    def setup(self):
        super().setup()
        self.camera.background_color = BG
        cache = Path(config.media_dir) / "voiceovers" / type(self).__name__
        self.set_speech_service(make_speech_service(cache_dir=cache), create_subcaption=False)
        self.camera.frame.save_state()

    # ------------------------------------------------------------ playback
    def _adopt_removers(self, anims):
        """FadeOut on a group whose members were added one by one would leave them on screen.
        Adding the group first makes it own its members, so the fade removes all of them."""
        for a in anims:
            sub = getattr(a, "animations", None)
            if sub:
                self._adopt_removers(sub)
            mob = getattr(a, "mobject", None)
            if not getattr(a, "remover", False) or mob is None:
                continue
            family = set(mob.get_family())

            def split(top):
                """Unwrap a top-level holder (e.g. an AnimationGroup's Group) that shares members with mob."""
                if top is mob or top in family:
                    return []
                if not family.intersection(top.get_family()):
                    return [top]
                out = []
                for sub in top.submobjects:
                    out.extend(split(sub))
                return out

            touched = [m for m in self.mobjects if m is not mob and family.intersection(m.get_family())]
            if touched:
                # Members drawn on their own (or held by another wrapper) would survive the fade;
                # let the faded group own them instead.
                new_list = []
                for m in self.mobjects:
                    new_list.extend(split(m) if m in touched else [m])
                self.mobjects = new_list
                if mob not in self.mobjects:
                    self.mobjects.append(mob)

    def play(self, *anims, **kwargs):
        self._adopt_removers(anims)
        super().play(*anims, **kwargs)

    # ------------------------------------------------------------ sound
    def sfx(self, name: str, offset: float = 0.0, gain: float | None = None):
        """Queue a sound effect at the current moment (+offset seconds)."""
        self.add_sound(sfx_path(name), time_offset=offset, gain=GAIN.get(name, -14) if gain is None else gain)

    def play_sfx(self, name, *anims, offset=0.0, gain=None, **kwargs):
        """Play animations with a sound effect that follows them."""
        self.sfx(name, offset=offset, gain=gain)
        self.play(*anims, **kwargs)

    # ------------------------------------------------------------ timing
    def remaining(self, tracker) -> float:
        return tracker.get_remaining_duration()

    def drift(self, tracker, scale=0.985, min_time=0.8):
        """Use leftover narration time for a slow, almost subliminal camera push."""
        t = tracker.get_remaining_duration()
        if t > min_time:
            self.play(self.camera.frame.animate.scale(scale), run_time=t, rate_func=linear)

    def reset_camera(self, run_time=1.0, sound=None):
        if sound:
            self.sfx(sound)
        self.play(Restore(self.camera.frame), run_time=run_time)

    # ------------------------------------------------------------ helpers
    def everything(self):
        return Group(*[m for m in self.mobjects if m is not self.camera.frame])

    def purge(self, *mobs):
        """Remove mobjects and every member of their families, even if they were added one by one."""
        family = set()
        for m in mobs:
            family.update(m.get_family())
        self.remove(*[m for m in self.mobjects if m in family])
        for m in mobs:
            self.remove(*m.get_family())

    def clear_updaters(self):
        for m in self.mobjects:
            m.clear_updaters()
            for sub in m.get_family():
                sub.clear_updaters()

    def counter(self, tracker_value, fmt, anchor, size=H3, color=WHITE, weight="BOLD", edge=None):
        """A live text counter driven by a ValueTracker. No LaTeX needed."""
        anchor = np.array(anchor, dtype=float)

        def build():
            t = txt(fmt(tracker_value.get_value()), size=size, color=color, weight=weight)
            if edge is None:
                t.move_to(anchor)
            else:
                t.move_to(anchor, aligned_edge=edge)
            return t

        return always_redraw(build)

    # ------------------------------------------------------------ chapter cards
    def timeline_line(self):
        return Line([-FRAME_W / 2 + 0.6, TIMELINE_Y, 0], [FRAME_W / 2 - 0.6, TIMELINE_Y, 0],
                    color=GOLD, stroke_width=3)

    def chapter_intro(self, from_line=True, hold=1.4, keep_line=False):
        """The chapter card: a number slides along the gold timeline, the title writes above it.

        Returns the timeline Line so the chapter can morph it into its first scene.
        """
        line = self.timeline_line()
        if from_line:
            self.add(line)
        else:
            self.play(Create(line), run_time=0.8)

        n, total = self.chapter_number, 12
        x0 = line.get_start()[0]
        x = x0 + (line.get_end()[0] - x0) * (n - 0.5) / total
        marker = Dot([x0, TIMELINE_Y, 0], radius=0.11, color=GOLD)
        ticks = VGroup(*[Line([x0 + (line.get_end()[0] - x0) * (i - 0.5) / total, TIMELINE_Y - 0.08, 0],
                              [x0 + (line.get_end()[0] - x0) * (i - 0.5) / total, TIMELINE_Y + 0.08, 0],
                              color=GOLD, stroke_width=2, stroke_opacity=0.6) for i in range(1, total + 1)])
        label = bold(f"CHAPTER {n:02d}", size=SMALL, color=GOLD).move_to([x, TIMELINE_Y - 0.45, 0])
        label.shift(RIGHT * max(0, (-FRAME_W / 2 + 0.8) - label.get_left()[0]))
        label.shift(LEFT * max(0, label.get_right()[0] - (FRAME_W / 2 - 0.8)))
        title = bold(self.chapter_title, size=H1 - 8, color=WHITE)
        if title.width > FRAME_W - 1.5:
            title.scale_to_fit_width(FRAME_W - 1.5)
        title.move_to([0, TIMELINE_Y + 1.6, 0])

        self.sfx("whoosh")
        self.play(FadeIn(ticks, lag_ratio=0.1), FadeIn(marker, scale=0.5), run_time=0.5)
        self.play(marker.animate.move_to([x, TIMELINE_Y, 0]), FadeIn(label, shift=UP * 0.2),
                  run_time=1.0, rate_func=smooth)
        self.sfx("chime", gain=-18)
        self.play(Write(title), run_time=1.2)
        self.wait(hold)
        self.sfx("whoosh_rev", gain=-16)
        if keep_line:
            self.play(FadeOut(VGroup(title, label, ticks, marker), shift=UP * 0.3), run_time=0.7)
        else:
            self.play(FadeOut(VGroup(title, label, ticks, marker), shift=UP * 0.3), FadeOut(line), run_time=0.7)
        return line

    def chapter_outro(self, run_time=1.2):
        """Collapse whatever is on screen into the gold timeline the next chapter starts from."""
        self.clear_updaters()
        stuff = self.everything()
        line = self.timeline_line()
        self.sfx("whoosh_rev")
        self.play(Restore(self.camera.frame),
                  stuff.animate.scale(0.02).move_to([0, TIMELINE_Y, 0]).set_opacity(0),
                  Create(line), run_time=run_time)
        self.remove(*[m for m in self.mobjects if m is not line and m is not self.camera.frame])
        self.wait(0.3)
