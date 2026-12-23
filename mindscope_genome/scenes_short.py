"""scenes_short.py - 9:16 short: "Same DNA, different cells?" (MindScope).

About 40 seconds, burned-in captions, safe zones kept clear. The last frame
returns to the opening state so it loops. No promotions.
"""
import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from parts import *  # noqa: F401,F403
from dna_parts import *  # noqa: F401,F403
from illus import *  # noqa: F401,F403


class ShortGenome(CAScene):
    NARR = "short"
    CAPTIONS = True
    CAP_SIZE = 58

    def construct(self):
        size = 34
        banner_a = T("Same DNA.", 62, INK, weight=BOLD)
        banner_b = T("Different cells?", 62, C_AMBER, weight=BOLD)
        banner = VGroup(banner_a, banner_b).arrange(DOWN, buff=0.12)
        fit(banner, max_w=FW * 0.9)
        banner.move_to(UP * (SAFE_TOP - 1.0))

        strip = make_strip(14, seed=4, size=size, buff=0.16).move_to(UP * 3.9)
        fit(strip, max_w=FW * 0.9)
        brain_lv = [0.2, 0.9, 0.3, 0.8]
        skin_lv = [0.85, 0.15, 0.7, 0.2]
        brain = GeneRow([0.5] * 4, BRAIN, gw=1.55, gap=0.3).move_to(UP * 1.5)
        skin = GeneRow([0.5] * 4, SKIN, gw=1.55, gap=0.3).move_to(DOWN * 1.4)
        c_brain = chip("brain cell", BRAIN, size=26).next_to(brain, UP, buff=0.3).align_to(brain, LEFT)
        c_skin = chip("skin cell", SKIN, size=26).next_to(skin, UP, buff=0.3).align_to(skin, LEFT)

        box = panel(4.4, 1.9, stroke=ACCENT, sw=4).move_to(UP * 0.4)
        box_t = T("AlphaGenome 2", 36, INK, weight=BOLD).move_to(box)
        seq = make_strip(12, seed=9, size=30).scale(0.5).move_to(UP * 2.9)
        cell_in = chip("one kind of cell", BRAIN, size=24).move_to(UP * 2.0 + LEFT * 0.0)
        a1 = Arrow(seq.get_bottom(), box.get_top() + LEFT * 1.0, buff=0.1, color=MUTED)
        a2 = Arrow(cell_in.get_bottom(), box.get_top() + RIGHT * 1.0, buff=0.1, color=MUTED)
        heights = [0.5, 1.2, 0.8, 1.5, 0.6]
        bars = VGroup(*[Rectangle(width=0.4, height=h, fill_color=C_AMBER, fill_opacity=0.9,
                                  stroke_width=0) for h in heights]).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
        bars.move_to(DOWN * 1.5)
        pair = BarPair(50, 95, 100, "best before", "AlphaGenome 2", width=6.2, max_h=2.6).move_to(DOWN * 0.6)
        twice = T("nearly twice as many", 46, C_AMBER, weight=BOLD)
        fit(twice, max_w=FW * 0.9)
        twice.move_to(UP * 3.0)
        sig = T("Same book. Different readers.", 46, C_AMBER, weight=BOLD)
        fit(sig, max_w=FW * 0.9)
        sig.move_to(DOWN * 1.2)

        # beat 1: hook
        self.say("sg_a")
        self.span(0.0, 0.5, FadeIn(banner, shift=DOWN * 0.2), FadeIn(strip))
        b_ill = make_brain(BRAIN, 3.3).move_to(LEFT * 2.2 + UP * 1.0)
        s_ill = make_skin(SKIN, 3.3).move_to(RIGHT * 2.3 + UP * 1.0)
        b_lab = T("brain", 30, BRAIN, weight=BOLD).next_to(b_ill, DOWN, buff=0.35)
        s_lab = T("skin", 30, SKIN, weight=BOLD).next_to(s_ill, DOWN, buff=0.35)
        eq = T("=", 80, MUTED, weight=BOLD).move_to(UP * 3.0 + DOWN * 2.2)
        self.span(0.55, 0.95, FadeIn(b_ill), FadeIn(s_ill), FadeIn(b_lab), FadeIn(s_lab))

        # beat 2: switches
        self.say("sg_b")
        self.play(FadeOut(b_ill), FadeOut(s_ill), FadeOut(b_lab), FadeOut(s_lab), run_time=0.4)
        self.span(0.0, 0.2, FadeIn(brain), FadeIn(c_brain))
        self.span(0.2, 0.55, *[brain.tracker(i).animate.set_value(v) for i, v in enumerate(brain_lv)])
        self.span(0.55, 0.65, FadeIn(skin), FadeIn(c_skin))
        self.span(0.65, 0.95, *[skin.tracker(i).animate.set_value(v) for i, v in enumerate(skin_lv)])

        # beat 3: one letter
        self.say("sg_c")
        i1 = 6
        f1 = SurroundingRectangle(strip[i1], color=WHITE, buff=0.1)
        self.span(0.0, 0.2, Create(f1))
        self.span(0.2, 0.4, flip_letter(strip, i1, size))
        brain.paint(2, C_RED)
        self.span(0.45, 0.7, brain.tracker(2).animate.set_value(1.0))
        self.span(0.75, 0.95, Indicate(skin, color=C_GREEN, scale_factor=1.04))

        # beat 4: the machine
        self.say("sg_d")
        self.play(FadeOut(brain), FadeOut(skin), FadeOut(c_brain), FadeOut(c_skin),
                  FadeOut(f1), FadeOut(strip), run_time=0.5)
        self.span(0.1, 0.3, FadeIn(box), FadeIn(box_t), FadeIn(seq))
        self.span(0.3, 0.5, FadeIn(cell_in), Create(a1), Create(a2))
        self.span(0.55, 0.9, LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2))

        # beat 5: result
        self.say("sg_e")
        self.play(FadeOut(box), FadeOut(box_t), FadeOut(seq), FadeOut(cell_in), FadeOut(a1),
                  FadeOut(a2), FadeOut(bars), run_time=0.5)
        self.span(0.1, 0.25, FadeIn(pair), FadeIn(twice))
        self.span(0.25, 0.85, pair.prog.animate.set_value(1.0))

        # beat 6: signature, then return to the opening frame so it loops
        self.say("sg_f")
        self.span(0.0, 0.3, FadeOut(pair), FadeOut(twice), FadeIn(sig, scale=0.9))
        self.finish_line(0.2)
        strip2 = make_strip(14, seed=4, size=size, buff=0.16).move_to(UP * 3.9)
        fit(strip2, max_w=FW * 0.9)
        self.play(FadeOut(sig), FadeIn(strip2), run_time=0.7)
