"""Shared scene base class: voiceover wiring and timing helpers."""
import os
import sys
import types

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from manim import *
from manim_voiceover import VoiceoverScene
from components.theme import *
from components.art import *
from components.edge_tts_service import EdgeTTSService


class Beat:
    def __init__(self, anims, rt):
        self.anims = anims
        self.rt = rt


def B(*anims, rt=1.0):
    """One visual beat: animations played together for rt seconds.
    A lambda returning a list of animations is evaluated lazily, which
    avoids stale .animate targets when an object moves twice in one say()."""
    return Beat(anims, rt)


class NarratedScene(VoiceoverScene):
    def construct(self):
        self.camera.background_color = C_BG
        self.set_speech_service(EdgeTTSService(voice=VOICE, rate=RATE, volume=VOLUME))
        self.build()
        self.clear(1.2)

    def build(self):
        raise NotImplementedError

    def say(self, text, *beats):
        """Play beats inside a voiceover, then hold until narration ends."""
        with self.voiceover(text=text) as tr:
            t0 = self.renderer.time
            for b in beats:
                if isinstance(b, types.FunctionType):
                    b()
                    continue
                anims = []
                for a in b.anims:
                    if isinstance(a, types.FunctionType):
                        anims.extend(a())
                    else:
                        anims.append(a)
                if anims:
                    self.play(*anims, run_time=b.rt)
                else:
                    self.wait(b.rt)
            left = tr.duration - (self.renderer.time - t0)
            if left > 0.02:
                self.wait(left)

    def clear(self, rt=0.8, keep=()):
        targets = [m for m in self.mobjects if all(m is not k for k in keep)]
        for m in targets:
            for s in m.get_family():
                s.clear_updaters()
        if targets:
            self.play(*[FadeOut(m) for m in targets], run_time=rt)

    def chip(self, n, color=C_GRAY):
        c = T("TRUTH %02d" % n, 22, color).to_corner(UL, buff=0.4)
        self.play(FadeIn(c), run_time=0.5)
        return c

    def part_card(self, idx):
        grp, circles, lines, labels = roadmap_group(detailed=False)
        for i in range(3):
            if i != idx:
                circles[i].set_opacity(0.3)
                labels[i].set_opacity(0.3)
        circles[idx][0].set_fill(STAGES[idx][2], 0.25)
        self.play(FadeIn(grp), run_time=1.5)
        self.wait(1.5)
        self.clear(0.8)
