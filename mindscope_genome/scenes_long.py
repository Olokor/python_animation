"""scenes_long.py - "Same Book, Different Readers" (MindScope, AlphaGenome 2).

Eight scenes joined by render.py. Running image: DNA is a book and every gene
has a dimmer switch. Visuals are schematic; only the quoted results are real.
No promotions anywhere. Figures are from DeepMind's post of 11 Nov 2026.
"""
import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from parts import *  # noqa: F401,F403
from dna_parts import *  # noqa: F401,F403
from illus import *  # noqa: F401,F403

SIGNATURE = "Same book. Different readers."


def signature(size=48):
    s = T(SIGNATURE, size, C_AMBER, weight=BOLD)
    return fit(s, max_w=FW * 0.9)


# ================================================================== SCENE 1
class G01Question(CAScene):
    NARR = "long"

    def construct(self):
        phase = ValueTracker(0.0)
        big = always_redraw(lambda: helix(phase.get_value(), length=9.0, amp=0.8, turns=3.0,
                                          rungs=30, seq="ACGTTGCAAGCTCGATTAGCCATGCA").move_to(UP * 1.0))
        prog = ValueTracker(0)
        count = Readout(lambda: int(prog.get_value() * 3_000_000_000), fmt="{:,}",
                        size=48, color=C_AMBER)
        lab = T("letters in one human genome", 24, MUTED)
        grp = VGroup(count, lab).arrange(DOWN, buff=0.2).move_to(DOWN * 2.1)

        neuron = make_neuron(BRAIN, 0.62).move_to(LEFT * 3.7 + UP * 1.7)
        skin = make_skin(SKIN, 3.4).move_to(RIGHT * 3.7 + UP * 1.7)
        n_lab = T("brain cell", 26, BRAIN, weight=BOLD).next_to(neuron, DOWN, buff=0.3)
        s_lab = T("skin cell", 26, SKIN, weight=BOLD).next_to(skin, DOWN, buff=0.3)
        mini_a = helix(0.6, length=3.4, amp=0.22, turns=2.0, rungs=14).move_to(LEFT * 3.7 + DOWN * 1.3)
        mini_b = helix(0.6, length=3.4, amp=0.22, turns=2.0, rungs=14).move_to(RIGHT * 3.7 + DOWN * 1.3)
        equals = T("=", 90, MUTED, weight=BOLD).move_to(DOWN * 1.3)
        same = T("the same book", 26, MUTED).move_to(DOWN * 2.3)
        how = T("How?", 72, C_AMBER, weight=BOLD).move_to(DOWN * 2.2)
        sw = chip("the switches", ACCENT, size=30).move_to(DOWN * 3.2)

        self.say("g1_a")
        self.span(0.0, 0.3, FadeIn(big), FadeIn(grp))
        self.span(0.3, 0.98, prog.animate.set_value(1), phase.animate.set_value(6.0),
                  rate_func=linear)

        self.say("g1_b")
        self.play(FadeOut(big), FadeOut(grp), run_time=0.5)
        self.span(0.1, 0.45, FadeIn(neuron), FadeIn(skin), FadeIn(n_lab), FadeIn(s_lab))
        self.span(0.45, 0.75, FadeIn(mini_a), FadeIn(mini_b))
        self.span(0.75, 0.95, FadeIn(equals), FadeIn(same))

        self.say("g1_c")
        self.span(0.0, 0.1, FadeOut(same), FadeOut(equals))
        self.span(0.1, 0.3, FadeIn(how, scale=0.8))
        self.span(0.35, 0.6, FadeOut(how), FadeIn(sw, shift=UP * 0.2))
        self.finish_line(0.5)
        self.clear_out()


# ================================================================== SCENE 2
class G02Dimmers(CAScene):
    NARR = "long"

    def construct(self):
        brain_lv = [0.2, 0.9, 0.3, 0.8, 0.15, 0.6]
        skin_lv = [0.85, 0.15, 0.7, 0.2, 0.9, 0.3]
        kw = dict(gw=1.2, gap=0.3)
        brain = GeneRow([0.5] * 6, BRAIN, **kw).move_to(RIGHT * 2.0 + UP * 1.0)
        skin = GeneRow([0.5] * 6, SKIN, **kw).move_to(RIGHT * 2.0 + DOWN * 1.9)
        b_ill = make_brain(BRAIN, 3.0).move_to(LEFT * 4.6 + UP * 1.0)
        s_ill = make_skin(SKIN, 2.9).move_to(LEFT * 4.6 + DOWN * 1.8)
        c_brain = chip("brain cell", BRAIN, size=22).next_to(brain, UP, buff=0.3).align_to(brain, LEFT)
        c_skin = chip("skin cell", SKIN, size=22).next_to(skin, UP, buff=0.3).align_to(skin, LEFT)
        book = T("one book, six sentences, six dimmers", 26, MUTED).next_to(brain, UP, buff=0.35)
        sig = signature(52).move_to(DOWN * 3.5)

        self.say("g2_a")
        self.span(0.0, 0.35, FadeIn(brain), FadeIn(b_ill))
        self.span(0.4, 0.75, FadeIn(book))

        self.say("g2_b")
        self.play(FadeOut(book), run_time=0.3)
        self.span(0.0, 0.15, FadeIn(c_brain))
        self.span(0.1, 0.45, *[brain.tracker(i).animate.set_value(v) for i, v in enumerate(brain_lv)],
                  Indicate(b_ill, color=BRAIN, scale_factor=1.06))
        self.span(0.5, 0.6, FadeIn(skin), FadeIn(c_skin), FadeIn(s_ill))
        self.span(0.62, 0.95, *[skin.tracker(i).animate.set_value(v) for i, v in enumerate(skin_lv)],
                  Indicate(s_ill, color=SKIN, scale_factor=1.06))

        self.say("g2_c")
        self.span(0.1, 0.6, FadeIn(sig, scale=0.9))
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 3
class G03OneLetter(CAScene):
    NARR = "long"

    def construct(self):
        size = 46
        strip = make_strip(14, seed=5, size=size, buff=0.22).move_to(UP * 2.4)
        i1, i2 = 4, 9
        f1 = SurroundingRectangle(strip[i1], color=WHITE, buff=0.12)
        f2 = SurroundingRectangle(strip[i2], color=WHITE, buff=0.12)
        note = T("no change", 30, C_GREEN, weight=BOLD).move_to(UP * 1.2)
        row = GeneRow([0.3], BRAIN).move_to(DOWN * 0.7)
        jam = T("the dimmer jams", 30, C_RED, weight=BOLD).move_to(DOWN * 2.8)
        n_ill = make_neuron(BRAIN, 0.36)
        k_ill = skin_cell(SKIN, 0.5)
        skin_row = GeneRow([0.3], SKIN)
        same = T("the very same letter change", 28, MUTED).move_to(DOWN * 2.8)

        self.say("g3_a")
        self.span(0.0, 0.25, FadeIn(strip))
        self.span(0.3, 0.45, Create(f1))
        self.span(0.45, 0.7, flip_letter(strip, i1, size))
        self.span(0.72, 0.95, FadeIn(note))

        self.say("g3_b")
        self.play(FadeOut(note), FadeOut(f1), run_time=0.3)
        self.span(0.0, 0.2, FadeIn(row), Create(f2))
        self.span(0.25, 0.45, flip_letter(strip, i2, size))
        row.paint(0, C_RED)
        self.span(0.5, 0.8, row.tracker(0).animate.set_value(1.0))
        self.span(0.8, 0.98, FadeIn(jam))

        self.say("g3_c")
        skin_row.move_to(RIGHT * 3.4 + DOWN * 0.7)
        k_ill.next_to(skin_row, UP, buff=0.35)
        self.span(0.0, 0.25, row.animate.shift(LEFT * 3.4), FadeOut(jam), FadeOut(f2))
        n_ill.next_to(row, UP, buff=0.35)
        self.span(0.25, 0.5, FadeIn(skin_row), FadeIn(k_ill), FadeIn(n_ill))
        self.span(0.55, 0.8, FadeIn(same))
        self.span(0.8, 0.98, Indicate(skin_row, color=C_GREEN, scale_factor=1.05))
        self.finish_line(0.5)
        self.clear_out()


# ================================================================== SCENE 4
class G04Impossible(CAScene):
    NARR = "long"

    def construct(self):
        grid = VGroup(*[Square(side_length=0.4, stroke_width=1.5, stroke_color=LINE_C,
                               fill_color=C_AMBER, fill_opacity=0.0) for _ in range(9 * 16)])
        grid.arrange_in_grid(rows=9, cols=16, buff=0.1).move_to(UP * 0.2)
        x_lab = T("billions of letter changes", 24, MUTED).next_to(grid, DOWN, buff=0.25)
        y_lab = T("hundreds of kinds of cell", 24, MUTED).rotate(PI / 2).next_to(grid, LEFT, buff=0.25)
        one = grid[0]
        big = T("trillions of experiments", 44, C_AMBER, weight=BOLD).move_to(UP * 0.2)
        big.set_stroke(BG, 10, background=True)
        q = T("Can a machine learn the rules instead?", 36, INK, weight=BOLD).move_to(DOWN * 3.3)

        self.say("g4_a")
        self.span(0.0, 0.4, FadeIn(grid), FadeIn(x_lab), FadeIn(y_lab))
        self.span(0.45, 0.8, one.animate.set_fill(C_AMBER, 0.95),
                  Indicate(one, color=WHITE, scale_factor=1.8))

        self.say("g4_b")
        rest = list(grid)[1:]
        self.span(0.05, 0.75, LaggedStart(*[s.animate.set_fill(C_AMBER, 0.55) for s in rest],
                                          lag_ratio=0.012))
        self.span(0.78, 0.98, FadeIn(big, scale=0.9))

        self.say("g4_c")
        self.span(0.0, 0.35, FadeOut(big), grid.animate.set_opacity(0.45))
        self.span(0.45, 0.85, FadeIn(q, shift=UP * 0.2))
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 5
class G05Machine(CAScene):
    NARR = "long"

    def construct(self):
        head = chrome("Teaching a machine", tag="ALPHAGENOME 2")
        box = panel(3.6, 2.4, stroke=ACCENT, sw=4).move_to(UP * 0.1)
        box_t = T("AlphaGenome 2", 26, INK, weight=BOLD).move_to(box.get_center() + UP * 0.45)
        box_s = T("learned the rules", 22, MUTED).move_to(box.get_center() + DOWN * 0.35)
        model = VGroup(box, box_t, box_s)

        seq = helix(0.4, length=3.2, amp=0.28, turns=2.0, rungs=13).move_to(LEFT * 4.6 + UP * 0.9)
        seq_l = T("about 1,000,000 letters", 22, MUTED).next_to(seq, UP, buff=0.2)
        cell = make_cell(BRAIN, 0.5).move_to(LEFT * 5.2 + DOWN * 0.7)
        cell_l = T("one kind of cell", 22, MUTED).next_to(cell, RIGHT, buff=0.15)
        cell = VGroup(cell, cell_l)
        a_in1 = Arrow(seq.get_right() + RIGHT * 0.05, box.get_left() + UP * 0.5, buff=0.1, color=MUTED)
        a_in2 = Arrow(cell.get_right() + RIGHT * 0.05 + RIGHT * 0.0, box.get_left() + DOWN * 0.5, buff=0.1, color=MUTED)
        a_out = Arrow(box.get_right(), box.get_right() + RIGHT * 1.0, buff=0.05, color=ACCENT)

        heights = [0.5, 1.4, 0.9, 1.8, 0.7]
        bars = VGroup(*[Rectangle(width=0.35, height=h, fill_color=C_AMBER, fill_opacity=0.9,
                                  stroke_width=0) for h in heights]).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
        bars.move_to(RIGHT * 5.0 + UP * 0.1)
        out_l = T("gene activity", 22, MUTED).next_to(bars, DOWN, buff=0.2)
        out_l2 = T("and how open the DNA is", 22, MUTED).next_to(out_l, DOWN, buff=0.1)

        old = chip("AlphaGenome 2025: fixed tissues and cell lines", MUTED, size=22, fill=False).move_to(DOWN * 2.8)
        dots = VGroup(*[Dot(radius=0.07, color=BRAIN) for _ in range(12)])
        dots.arrange_in_grid(rows=3, cols=4, buff=0.14).move_to(LEFT * 4.6 + DOWN * 2.3)
        dots_l = T("a few dozen cells", 22, MUTED).next_to(dots, DOWN, buff=0.15)
        enc = chip("cell encoder", ACCENT, size=22).move_to(LEFT * 1.6 + DOWN * 2.3)
        a_d1 = Arrow(dots.get_right(), enc.get_left(), buff=0.12, color=MUTED)
        a_d2 = Arrow(enc.get_right(), box.get_bottom() + DOWN * 0.02, buff=0.12, color=ACCENT)
        no_re = T("no retraining", 28, C_GREEN, weight=BOLD).move_to(RIGHT * 3.4 + DOWN * 2.5)

        self.say("g5_a")
        self.span(0.0, 0.15, FadeIn(head))
        self.span(0.2, 0.7, FadeIn(old))

        self.say("g5_b")
        self.play(FadeOut(old), run_time=0.3)
        self.span(0.0, 0.2, FadeIn(model))
        self.span(0.2, 0.5, FadeIn(seq), FadeIn(seq_l), Create(a_in1))
        self.span(0.55, 0.9, FadeIn(cell, shift=RIGHT * 0.3), Create(a_in2))

        self.say("g5_c")
        self.span(0.0, 0.25, Create(a_out))
        self.span(0.25, 0.6, LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2),
                  FadeIn(out_l), FadeIn(out_l2))
        self.span(0.65, 0.98, Indicate(box, color=ACCENT, scale_factor=1.04))

        self.say("g5_d")
        self.span(0.0, 0.3, FadeIn(dots), FadeIn(dots_l))
        self.span(0.3, 0.6, Create(a_d1), FadeIn(enc))
        self.span(0.6, 0.85, Create(a_d2), FadeIn(no_re, scale=0.8))
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 6
class G06Scoreboard(CAScene):
    NARR = "long"

    def construct(self):
        head = chrome("The scoreboard", tag="THE RESULTS")
        pos = LEFT * 3.4 + DOWN * 0.1
        p1 = BarPair(50, 95, 100, "best before", "AlphaGenome 2", width=5.2).move_to(pos)
        p2 = BarPair(16, 30, 50, "older approach", "AlphaGenome 2", fmt="{:.0f}%", width=5.2).move_to(pos)
        p3 = BarPair(23, 43, 50, "older approach", "AlphaGenome 2", fmt="{:.0f}%", width=5.2).move_to(pos)
        t1 = T("nearly twice as many", 40, C_AMBER, weight=BOLD)
        s1 = T("variants that change gene activity", 24, MUTED)
        t2 = T("causal variants found", 40, C_AMBER, weight=BOLD)
        s2 = T("28 kinds of immune cell", 24, MUTED)
        t3 = T("direction of effect right", 40, C_AMBER, weight=BOLD)
        s3 = T("up or down", 24, MUTED)
        texts = []
        for t, s in ((t1, s1), (t2, s2), (t3, s3)):
            g = VGroup(t, s).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            fit(g, max_w=6.2)
            g.move_to(RIGHT * 3.8 + UP * 0.3)
            texts.append(g)

        strip = make_strip(34, seed=11, size=24, buff=0.14).move_to(DOWN * 0.3)
        fit(strip, max_w=12.4)
        culprit = 3
        sw_mark = Triangle(color=C_AMBER, fill_opacity=1).scale(0.14).rotate(PI)
        sw_mark.next_to(strip[culprit], UP, buff=0.12)
        sw_lab = T("distant switch", 24, C_AMBER).next_to(sw_mark, UP, buff=0.1)
        gene = panel(2.0, 0.9, stroke=ACCENT, sw=3)
        gene.move_to(strip.get_right() + UP * 1.7 + LEFT * 0.4)
        gene_t = T("ETS2", 30, INK, weight=BOLD).move_to(gene)
        arc = ArcBetweenPoints(sw_mark.get_top() + UP * 0.45, gene.get_left() + LEFT * 0.05,
                               angle=-PI / 2.4, color=C_AMBER, stroke_width=5)
        guilty = SurroundingRectangle(strip[culprit], color=C_RED, buff=0.1, stroke_width=4)
        gl = T("the guilty letter", 24, C_RED).next_to(strip, DOWN, buff=0.5).align_to(strip[culprit], LEFT)

        self.say("g6_a")
        self.span(0.0, 0.15, FadeIn(head))
        self.span(0.1, 0.35, FadeIn(p1), FadeIn(texts[0]))
        self.span(0.35, 0.9, p1.prog.animate.set_value(1.0))

        self.say("g6_b")
        self.play(FadeOut(p1), FadeOut(texts[0]), run_time=0.4)
        self.span(0.05, 0.25, FadeIn(p2), FadeIn(texts[1]))
        self.span(0.25, 0.85, p2.prog.animate.set_value(1.0))

        self.say("g6_c")
        self.play(FadeOut(p2), FadeOut(texts[1]), run_time=0.4)
        self.span(0.05, 0.25, FadeIn(p3), FadeIn(texts[2]))
        self.span(0.25, 0.85, p3.prog.animate.set_value(1.0))

        self.say("g6_d")
        self.play(FadeOut(p3), FadeOut(texts[2]), run_time=0.4)
        self.span(0.05, 0.25, FadeIn(strip))
        self.span(0.25, 0.45, FadeIn(sw_mark), FadeIn(sw_lab), FadeIn(gene), FadeIn(gene_t))
        self.span(0.45, 0.7, Create(arc))
        self.span(0.72, 0.95, Create(guilty), FadeIn(gl))
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 7
class G07Limits(CAScene):
    NARR = "long"

    def construct(self):
        head = chrome("The careful part", tag="HONEST LIMITS")
        dots = dot_grid(10, 10, size=0.26, buff=0.16, color=LINE_C).move_to(LEFT * 3.4 + DOWN * 0.2)
        found = list(dots)[:30]
        missed = list(dots)[30:]
        key_a = VGroup(Dot(radius=0.1, color=C_AMBER), T("found: about 30 in 100", 26, INK)).arrange(RIGHT, buff=0.2)
        key_b = VGroup(Dot(radius=0.1, color=MUTED), T("still missed", 26, INK)).arrange(RIGHT, buff=0.2)
        keys = VGroup(key_a, key_b).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.6 + UP * 1.0)

        stamp_t = T("RESEARCH USE ONLY", 44, C_RED, weight=BOLD)
        stamp_b = SurroundingRectangle(stamp_t, color=C_RED, buff=0.25, stroke_width=6)
        stamp = VGroup(stamp_b, stamp_t).rotate(-0.14).move_to(RIGHT * 3.6 + DOWN * 1.0)
        sub = T("not validated for clinical use", 26, MUTED).next_to(stamp, DOWN, buff=0.35)

        one_a = T("one experiment", 44, C_AMBER, weight=BOLD)
        one_b = T("instead of thousands", 30, INK)
        one_l = VGroup(one_a, one_b).arrange(DOWN, buff=0.2).move_to(RIGHT * 3.6 + UP * 0.2)

        self.say("g7_a")
        self.span(0.0, 0.2, FadeIn(head), FadeIn(dots), FadeIn(keys))
        self.span(0.3, 0.85, LaggedStart(*[d.animate.set_color(C_AMBER) for d in found], lag_ratio=0.04))

        self.say("g7_b")
        self.span(0.1, 0.5, FadeIn(stamp, scale=1.25))
        self.span(0.55, 0.9, FadeIn(sub))

        self.say("g7_c")
        self.span(0.0, 0.2, FadeOut(stamp), FadeOut(sub), FadeOut(keys))
        pick = found[0]
        others = [d for d in dots if d is not pick]
        self.span(0.2, 0.6, FadeOut(VGroup(*others), scale=0.3),
                  pick.animate.scale(3.0).move_to(LEFT * 3.4 + DOWN * 0.2))
        self.span(0.6, 0.9, FadeIn(one_l, shift=UP * 0.2))
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 8
class G08Close(CAScene):
    NARR = "long"

    def construct(self):
        strip = make_strip(22, seed=3, size=30).move_to(UP * 2.6)
        row = GeneRow([0.2, 0.9, 0.3, 0.8, 0.15, 0.6], BRAIN).move_to(DOWN * 0.1)
        sig = signature(60).move_to(DOWN * 2.5)
        mark = wordmark(26).move_to(DOWN * 3.4)

        self.say("g8_a")
        self.span(0.0, 0.3, FadeIn(strip), FadeIn(row))
        self.span(0.35, 0.9, row.tracker(0).animate.set_value(0.95),
                  row.tracker(1).animate.set_value(0.2))

        self.say("g8_b")
        self.span(0.1, 0.9, row.tracker(4).animate.set_value(0.85),
                  row.tracker(3).animate.set_value(0.25))

        self.say("g8_c")
        self.span(0.0, 0.5, FadeIn(sig, scale=0.9))
        self.span(0.5, 0.9, FadeIn(mark))
        self.finish_line(1.0)
