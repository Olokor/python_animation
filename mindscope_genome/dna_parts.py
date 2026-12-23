"""dna_parts.py - visuals for the genome videos. ASCII only.

Every class reads its children by index inside its updater, never through
saved attributes: Manim's FadeIn swaps the mobject for a copy, and saved
attributes would still point at the old children.
"""
import random

import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from parts import *  # noqa: F401,F403

BASES = "ACGT"
BASE_COL = {"A": C_AMBER, "C": C_CYAN, "G": C_GREEN, "T": C_RED}
FLIP = {"A": "G", "G": "A", "C": "T", "T": "C"}
BRAIN = C_VIOLET
SKIN = WARM


def letter(ch, size=30):
    return T(ch, size, BASE_COL[ch], font=MONO, weight=BOLD)


def make_strip(n=26, seed=3, size=30, buff=0.18):
    """A row of coloured DNA letters. .letters holds the characters."""
    rng = random.Random(seed)
    letters = [rng.choice(BASES) for _ in range(n)]
    g = VGroup(*[letter(c, size) for c in letters]).arrange(RIGHT, buff=buff)
    g.letters = letters
    return g


def flip_letter(strip, i, size):
    """Animation that turns letter i of a strip into its partner base."""
    new_ch = FLIP[strip.letters[i]]
    strip.letters[i] = new_ch
    new = letter(new_ch, size).move_to(strip[i])
    return Transform(strip[i], new)


def cell_card(label, color, w=2.7, h=1.8):
    card = panel(w, h)
    cell = Circle(radius=0.44, stroke_color=color, stroke_width=4,
                  fill_color=color, fill_opacity=0.18)
    nuc = Dot(radius=0.14, color=color)
    icon = VGroup(cell, nuc).move_to(card.get_center() + UP * 0.32)
    txt = T(label, 24, INK, weight=BOLD).move_to(card.get_center() + DOWN * 0.58)
    return VGroup(card, icon, txt)


# ------------------------------------------------------------------ dimmer
class Dimmer(VGroup):
    """A vertical slider. .level is a ValueTracker from 0 to 1."""

    def __init__(self, level=0.5, h=0.9, color=C_AMBER):
        super().__init__()
        self.level = ValueTracker(level)
        self.h = h
        self.col = color
        glow = Circle(radius=0.34, fill_color=color, fill_opacity=0, stroke_width=0)
        track = RoundedRectangle(corner_radius=0.05, width=0.1, height=h,
                                 fill_color=LINE_C, fill_opacity=1, stroke_width=0)
        knob = Circle(radius=0.13, fill_color=color, fill_opacity=1,
                      stroke_color=WHITE, stroke_width=2)
        self.add(glow, track, knob)
        self._sync()
        self.add_updater(lambda m: m._sync())

    def _sync(self):
        glow, track, knob = self.submobjects[:3]
        v = min(max(self.level.get_value(), 0.0), 1.0)
        knob.move_to(track.get_bottom() + UP * self.h * v)
        glow.move_to(knob)
        glow.set_fill(self.col, 0.6 * v)


class GeneRow(VGroup):
    """A row of genes (bars) each with a dimmer under it. The bar brightness
    follows the dimmer. tracker(i) gives the level tracker of gene i; paint(i, c)
    recolours one gene."""

    def __init__(self, levels, color, gw=1.5, gap=0.35, bar_h=0.7, dim_h=0.9):
        super().__init__()
        self.cols = [color] * len(levels)
        for lv in levels:
            bar = RoundedRectangle(corner_radius=0.12, width=gw, height=bar_h,
                                   fill_color=color, fill_opacity=0.5,
                                   stroke_color=color, stroke_width=3)
            dim = Dimmer(lv, h=dim_h)
            dim.next_to(bar, DOWN, buff=0.25)
            self.add(VGroup(bar, dim))
        self.arrange(RIGHT, buff=gap)
        self._sync()
        self.add_updater(lambda m: m._sync())

    def _sync(self):
        for i, col in enumerate(self.submobjects):
            bar, dim = col.submobjects
            v = min(max(dim.level.get_value(), 0.0), 1.0)
            bar.set_fill(self.cols[i], 0.1 + 0.85 * v)
            bar.set_stroke(self.cols[i], 3, 1.0)

    def tracker(self, i):
        return self.submobjects[i].submobjects[1].level

    def paint(self, i, color):
        self.cols[i] = color


# ----------------------------------------------------------------- bar pair
class BarPair(VGroup):
    """Two bars that grow with .prog (0 to 1). vals are the bar values; with
    fmt set, counters under the bars show the value (for example '{:.0f}%')."""

    def __init__(self, a_val, b_val, vmax, a_label, b_label, fmt=None,
                 width=5.0, max_h=3.0, a_col=MUTED, b_col=C_AMBER):
        super().__init__()
        self.vals = (a_val, b_val)
        self.vmax = vmax
        self.max_h = max_h
        self.xs = (-width * 0.22, width * 0.22)
        self.bw = width * 0.3
        self.prog = ValueTracker(0)
        base = Line([-width / 2.0, 0, 0], [width / 2.0, 0, 0],
                    stroke_color=MUTED, stroke_width=2)
        bars = [Rectangle(width=self.bw, height=0.02, fill_color=c, fill_opacity=1,
                          stroke_width=0) for c in (a_col, b_col)]
        self.add(base, *bars)
        for lab, x in zip((a_label, b_label), self.xs):
            t = T(lab, 22, MUTED)
            fit(t, max_w=width * 0.45)
            t.move_to([x, -0.4, 0])
            self.add(t)
        if fmt:
            for k, x in enumerate(self.xs):
                r = Readout(lambda k=k: self.vals[k] * self.prog.get_value(),
                            fmt=fmt, size=34, color=INK)
                r.move_to([x, -1.0, 0])
                self.add(r)
        self._sync()
        self.add_updater(lambda m: m._sync())

    def _sync(self):
        base = self.submobjects[0]
        p = self.prog.get_value()
        for k in range(2):
            bar = self.submobjects[1 + k]
            h = max(self.vals[k] / float(self.vmax) * self.max_h * p, 0.02)
            bar.stretch_to_fit_height(h)
            bar.move_to(base.get_center() + np.array([self.xs[k], h / 2.0, 0]))


def dot_grid(rows, cols, size=0.2, buff=0.1, color=MUTED):
    dots = VGroup(*[Dot(radius=size / 2.0, color=color) for _ in range(rows * cols)])
    dots.arrange_in_grid(rows=rows, cols=cols, buff=buff)
    return dots
