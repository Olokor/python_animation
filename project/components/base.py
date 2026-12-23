"""Base scene with timing helpers shared by every chapter."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from manim import *  # noqa: E402,F401,F403
from config import *  # noqa: E402,F401,F403


def T(s, size=SZ_BODY, color=WHITE, weight=NORMAL, mono=False):
    """Create themed Text."""
    return Text(s, font=FONT_MONO if mono else FONT, font_size=size,
                color=color, weight=weight)


def glow(mob, color=CYAN, layers=3, width=4):
    """Cheap glow: stacked translucent strokes behind a mobject."""
    out = VGroup()
    for i in range(layers):
        g = mob.copy().set_fill(opacity=0)
        g.set_stroke(color=color, width=width + 5 * (i + 1),
                     opacity=0.14 / (i + 1))
        out.add(g)
    return out


def title_bar(text, color=NV_GREEN):
    t = T(text, SZ_HEAD, WHITE, BOLD).to_edge(UP, buff=0.45)
    bar = Line(t.get_left(), t.get_right(), color=color, stroke_width=4)
    bar.next_to(t, DOWN, buff=0.12)
    return VGroup(t, bar)


class ChapterScene(MovingCameraScene):
    """Scene whose length is padded to a fixed chapter duration."""
    KEY = "ch01"

    def setup(self):
        super().setup()
        self.camera.background_color = BG

    def cue(self, i, offset=0.0):
        """Wait until narration sentence i begins (plus optional offset)."""
        if not hasattr(self, "_cues"):
            data = load_timing()
            sc = [s for s in data["scenes"] if s["key"] == self.KEY][0]
            self._cues = [c["rel_start"] for c in sc["cues"]]
        self.sync(self._cues[i] + offset)

    def at(self, prefix, offset=0.0):
        """Wait until the narration sentence starting with prefix begins."""
        data = load_timing()
        sc = [s for s in data["scenes"] if s["key"] == self.KEY][0]
        for c in sc["cues"]:
            if c["text"].startswith(prefix):
                self.sync(c["rel_start"] + offset)
                return
        raise KeyError("No narration cue starts with: " + prefix)

    def sync(self, t):
        """Wait until t seconds after chapter start."""
        remaining = t - self.renderer.time
        if remaining > 0.07:
            self.wait(remaining)
        elif remaining < -0.5:
            print("TIMING WARNING %s: %.2fs late at t=%.1f" %
                  (self.KEY, -remaining, t))

    def finish(self):
        """Hold the last visual, fade out in the final 0.8 s, pad to length."""
        total = duration(self.KEY)
        self.sync(total - 0.8)
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
        self.sync(total)
        if self.renderer.time > total + 0.5:
            print("TIMING WARNING %s: overran by %.2fs" %
                  (self.KEY, self.renderer.time - total))
