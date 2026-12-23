from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene


def complaint_icon(color=K.RED):
    b = RoundedRectangle(corner_radius=0.12, width=0.9, height=0.65, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.15)
    tail = Polygon(b.get_corner(DL) + RIGHT * 0.2, b.get_corner(DL) + RIGHT * 0.45, b.get_corner(DL) + RIGHT * 0.15 + DOWN * 0.25,
                   stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.15)
    ex = S.T("!", 30, color, weight=BOLD).move_to(b)
    return VGroup(b, tail, ex)


class E2S2_Context(Ep2Scene):
    MOOD = "dark"

    def construct(self):
        self.mood("dark")
        with self.say("e2_s2_01") as tr:
            self.tag_chapter("PART 01", "The Percentage Problem", K.ORANGE, hold=max(0.6, tr.duration - 2.4))

        # ---------------- two headlines -----------------------------------------
        tag = K.illus_tag().to_corner(UR, buff=0.45)
        left_panel = RoundedRectangle(corner_radius=0.2, width=6.4, height=5.6, stroke_color=K.RED, stroke_width=2, fill_color=K.RED, fill_opacity=0.05).shift(LEFT * 3.4 + DOWN * 0.3)
        right_panel = RoundedRectangle(corner_radius=0.2, width=6.4, height=5.6, stroke_color=K.CYAN, stroke_width=2, fill_color=K.CYAN, fill_opacity=0.05).shift(RIGHT * 3.4 + DOWN * 0.3)
        with self.say("e2_s2_02") as tr:
            self.play(FadeIn(tag), Create(left_panel), Create(right_panel), run_time=1.0)
        h1 = S.T("COMPLAINTS RISE", 28, K.WHITE, weight=BOLD).move_to(left_panel.get_top() + DOWN * 0.6)
        p100 = K.num("+100%", 130, K.RED).move_to(left_panel).shift(DOWN * 0.2)
        S.fit(p100, 5.6)
        with self.say("e2_s2_03") as tr:
            self.play(FadeIn(h1, shift=DOWN * 0.2), run_time=0.5)
            self.sfx("impact", -6)
            self.play(FadeIn(p100, scale=0.4), run_time=0.6, rate_func=rate_functions.ease_out_back)
            self.play(p100.animate.scale(1.08), rate_func=there_and_back, run_time=0.6)
        h2 = S.T("COMPLAINTS: 1 → 2", 28, K.WHITE, weight=BOLD).move_to(right_panel.get_top() + DOWN * 0.6)
        c1 = complaint_icon(K.CYAN).move_to(right_panel.get_center() + LEFT * 0.9)
        c2 = complaint_icon(K.CYAN).move_to(right_panel.get_center() + RIGHT * 0.9)
        n1 = K.num("1", 60, K.CYAN).next_to(c1, DOWN, buff=0.3)
        n2 = K.num("2", 60, K.CYAN).next_to(c2, DOWN, buff=0.3)
        with self.say("e2_s2_04") as tr:
            self.play(FadeIn(h2, shift=DOWN * 0.2), run_time=0.5)
            self.play(FadeIn(c1, scale=0.5), FadeIn(n1), run_time=0.5)
            self.play(TransformFromCopy(c1, c2), TransformFromCopy(n1, n2), run_time=0.7)
        with self.say("e2_s2_05") as tr:
            same = S.pill("BOTH TRUE", K.GREEN, 24).move_to(DOWN * 3.45)
            self.play(FadeIn(same, scale=1.3), run_time=0.5)
            plus1 = K.num("+1", 70, K.CYAN).move_to(p100)
            self.wait(max(0.1, tr.duration * 0.3))
            self.play(p100.animate.set_opacity(0.25), run_time=0.6)
            self.play(Indicate(c2, color=K.YELLOW, scale_factor=1.15), run_time=0.8)

        # ---------------- +1 against different baselines --------------------------
        self.play(FadeOut(VGroup(left_panel, right_panel, h1, h2, p100, c1, c2, n1, n2, same)), run_time=0.6)
        bases = [1, 10, 1000]
        cols = VGroup()
        bars = []
        scale = [2.4, 0.24, 0.0024]
        for i, b in enumerate(bases):
            x = -4.4 + i * 4.4
            base_bar = Rectangle(width=1.3, height=1.8, stroke_width=0, fill_color=K.BLUE, fill_opacity=0.8).move_to([x, -2.7, 0], aligned_edge=DOWN)
            add_h = 1.8 / b
            add_bar = Rectangle(width=1.3, height=max(add_h, 0.025), stroke_width=0, fill_color=K.ORANGE, fill_opacity=1).next_to(base_bar, UP, buff=0)
            lab = S.T(f"{b:,} → {b + 1:,}", 30, K.WHITE, weight=BOLD).next_to(base_bar, DOWN, buff=0.25)
            pct = K.num(f"+{100 / b:g}%", 54 if b == 1 else 44 if b == 10 else 36, K.ORANGE).move_to([x, 1.75, 0])
            cols.add(VGroup(base_bar, add_bar, lab, pct))
        hdr = S.T("the same +1, measured against different starting points", 26, S.INK_DIM).to_edge(UP, buff=1.0)
        with self.say("e2_s2_06") as tr:
            self.play(FadeIn(hdr), run_time=0.5)
            per = (tr.duration - 0.5) / 3
            for c in cols:
                self.play(GrowFromEdge(c[0], DOWN), FadeIn(c[2]), run_time=per * 0.45)
                self.play(GrowFromEdge(c[1], DOWN), FadeIn(c[3], scale=1.4), run_time=per * 0.45)
        self.play(FadeOut(VGroup(cols, hdr, tag)), run_time=0.5)

        # ---------------- the salary trap (book) -------------------------------------
        src = K.source_tag("FROM THE BOOK").to_corner(UR, buff=0.45)
        sc = 0.0042
        ground = -2.6
        ref = DashedLine([-6.2, ground + 1000 * sc, 0], [6.2, ground + 1000 * sc, 0], stroke_color=S.INK_DIM, stroke_width=2)
        ref_l = S.T("$1,000", 22, S.INK_DIM).next_to(ref, UP, buff=0.08).align_to(ref, LEFT)
        b1 = K.money_bar(1000, sc, K.GREEN).move_to([-4.0, ground, 0], aligned_edge=DOWN)
        l1 = S.T("$1,000 / week", 26, K.WHITE, weight=BOLD).next_to(b1, DOWN, buff=0.2)
        with self.say("e2_s2_07") as tr:
            self.play(FadeIn(src), GrowFromEdge(b1, DOWN), FadeIn(l1), Create(ref), FadeIn(ref_l), run_time=1.2)
        b2 = K.money_bar(500, sc, K.GREEN).move_to([0, ground, 0], aligned_edge=DOWN)
        cut = b1.copy().set_fill(K.RED, 0.35).move_to([0, ground, 0], aligned_edge=DOWN)
        l2 = S.T("$500", 26, K.WHITE, weight=BOLD).next_to(b2, DOWN, buff=0.2)
        a1 = CurvedArrow(b1.get_top() + RIGHT * 0.5, cut.get_top() + LEFT * 0.5, angle=-0.6, color=K.RED)
        t1 = S.T("−50%", 34, K.RED, weight=BOLD).next_to(a1, UP, buff=0.1)
        with self.say("e2_s2_08") as tr:
            self.play(Create(a1), FadeIn(t1), FadeIn(cut), run_time=0.9)
            self.play(Transform(cut, b2), FadeIn(l2), run_time=0.9)
        b3 = K.money_bar(500, sc, K.GREEN).move_to([4.0, ground, 0], aligned_edge=DOWN)
        add = K.money_bar(250, sc, K.ORANGE).next_to(b3, UP, buff=0)
        gap = Rectangle(width=1.4, height=250 * sc, stroke_color=K.RED, stroke_width=2).next_to(add, UP, buff=0)
        gap.set_fill(opacity=0)
        gap = DashedVMobject(gap, num_dashes=24)
        l3 = S.T("$750", 26, K.WHITE, weight=BOLD).next_to(b3, DOWN, buff=0.2)
        a2 = CurvedArrow(b2.get_top() + RIGHT * 0.5, b3.get_top() + UP * 0.6 + LEFT * 0.5, angle=-0.6, color=K.GREEN)
        t2 = S.T("+50%", 34, K.GREEN, weight=BOLD).next_to(a2, UP, buff=0.1)
        miss = S.T("still $250 short", 22, K.RED).next_to(gap, UP, buff=0.15)
        with self.say("e2_s2_09") as tr:
            self.play(Create(a2), FadeIn(t2), FadeIn(b3), run_time=0.9)
            self.wait(max(0.1, tr.duration * 0.25))
            self.play(GrowFromEdge(add, DOWN), run_time=0.8)
            k = S.T("+$250", 22, K.ORANGE, weight=BOLD).next_to(add, RIGHT, buff=0.2)
            self.play(FadeIn(k), run_time=0.3)
            self.play(Create(gap), FadeIn(l3), FadeIn(miss), run_time=0.9)
        with self.say("e2_s2_10") as tr:
            words = VGroup(S.T("same percentage", 28, K.WHITE, weight=BOLD), S.T("different baseline", 28, K.ORANGE, weight=BOLD),
                           S.T("different money", 28, K.GREEN, weight=BOLD)).arrange(RIGHT, buff=0.8).to_edge(UP, buff=1.25)
            self.play(LaggedStart(*[FadeIn(w, shift=DOWN * 0.2) for w in words], lag_ratio=0.5), run_time=min(1.8, tr.duration))
        self.play(FadeOut(VGroup(b1, l1, cut, l2, a1, t1, b3, add, gap, l3, a2, t2, miss, words, ref, ref_l, k)), run_time=0.6)

        # ---------------- percentage points vs percent (book) ----------------------------
        rate = ValueTracker(3.0)
        dial_c = LEFT * 3.4 + DOWN * 0.4
        bg_arc = Arc(radius=2.0, start_angle=PI, angle=-PI, arc_center=dial_c, stroke_color=S.LINE, stroke_width=22)
        arc = always_redraw(lambda: Arc(radius=2.0, start_angle=PI, angle=-PI * rate.get_value() / 6, arc_center=dial_c, stroke_color=K.CYAN, stroke_width=22))
        rtxt = always_redraw(lambda: K.num(f"{rate.get_value():.1f}%", 72, K.WHITE).move_to(dial_c + UP * 0.45))
        rl = S.T("interest rate", 22, S.INK_DIM).move_to(dial_c + DOWN * 0.35)
        with self.say("e2_s2_11") as tr:
            self.play(Create(bg_arc), FadeIn(arc), FadeIn(rtxt), FadeIn(rl), run_time=0.9)
            self.wait(max(0.1, tr.duration * 0.35))
            self.sfx("tick", -10)
            self.play(rate.animate.set_value(4.0), run_time=1.2)
            pp = VGroup(S.T("+1", 64, K.CYAN, weight=BOLD), S.T("percentage point", 26, K.CYAN)).arrange(DOWN, buff=0.1).move_to(RIGHT * 1.6 + UP * 1.4)
            self.play(FadeIn(pp, shift=LEFT * 0.3), run_time=0.6)
        with self.say("e2_s2_12") as tr:
            frac = VGroup(S.T("1", 44, K.ORANGE, weight=BOLD), Line(LEFT * 0.35, RIGHT * 0.35, stroke_color=K.ORANGE, stroke_width=4),
                          S.T("3", 44, K.ORANGE, weight=BOLD)).arrange(DOWN, buff=0.1)
            eqs = VGroup(frac, S.T("=", 44, K.ORANGE), K.num("+33%", 96, K.ORANGE)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.6 + DOWN * 1.3)
            self.play(FadeIn(frac, scale=0.6), run_time=0.6)
            self.play(FadeIn(eqs[1]), FadeIn(eqs[2], scale=0.5), run_time=0.7)
        with self.say("e2_s2_13") as tr:
            small = S.pill("SOUNDS SMALL", K.CYAN, 20).next_to(pp, RIGHT, buff=0.4)
            big = S.pill("SOUNDS BIG", K.ORANGE, 20).next_to(eqs, UP, buff=0.3)
            self.play(FadeIn(small, shift=LEFT * 0.2), run_time=0.5)
            self.wait(max(0.1, tr.duration * 0.3))
            self.play(FadeIn(big, shift=DOWN * 0.2), eqs[2].animate.scale(1.12), run_time=0.6)
        arc.clear_updaters(); rtxt.clear_updaters()
        self.play(FadeOut(VGroup(bg_arc, arc, rtxt, rl, pp, eqs, small, big)), run_time=0.6)

        # ---------------- impossible percentages (book) ------------------------------
        floor_y = -1.2
        price = ValueTracker(100)
        zero = Line([-6.0, floor_y, 0], [6.0, floor_y, 0], stroke_color=K.WHITE, stroke_width=3)
        zl = S.T("$0", 24, K.WHITE, weight=BOLD).next_to(zero, LEFT, buff=0.2)
        cost_bar = always_redraw(lambda: Rectangle(width=1.6, height=max(0.02, abs(price.get_value()) * 0.035), stroke_width=0,
                                                   fill_color=K.CYAN if price.get_value() >= 0 else K.RED, fill_opacity=0.9)
                                 .move_to([-2.6, floor_y, 0], aligned_edge=DOWN if price.get_value() >= 0 else UP))
        ptxt = always_redraw(lambda: S.T(f"{100 - price.get_value():.0f}% decrease", 30, K.WHITE, weight=BOLD).move_to([2.6, 1.7, 0]))
        with self.say("e2_s2_14") as tr:
            self.play(Create(zero), FadeIn(zl), FadeIn(cost_bar), FadeIn(ptxt), run_time=0.8)
            self.play(price.animate.set_value(0), run_time=max(1.2, tr.duration - 1.6), rate_func=smooth)
            zr = S.pill("−100% = ZERO", K.WHITE, 22).move_to([2.6, 0.7, 0])
            self.play(FadeIn(zr, scale=1.2), run_time=0.5)
        with self.say("e2_s2_15") as tr:
            self.play(price.animate.set_value(-100), run_time=1.0)
            pays = S.T("−200%: they would be paying you", 24, K.RED).move_to([2.6, -0.3, 0])
            self.play(FadeIn(pays), run_time=0.5)
            cost_bar.clear_updaters(); ptxt.clear_updaters()
            imp = K.num("−12,000%", 84, K.RED).move_to([2.7, -1.95, 0])
            self.sfx("glitch", -6)
            self.play(FadeIn(imp, scale=1.6), run_time=0.5)
            st = S.stamp("IMPOSSIBLE", K.RED, 32, angle=-6).next_to(imp, DOWN, buff=0.2)
            self.sfx("stamp", -4)
            self.play(FadeIn(st, scale=1.8), run_time=0.4)
        self.play(FadeOut(VGroup(zero, zl, cost_bar, ptxt, zr, pays, imp, st, src)), run_time=0.6)

        self.narrated_statement("e2_s2_16", ["ALWAYS ASK:", "WHAT IS THE ACTUAL BASELINE?"], [S.INK_DIM, K.WHITE], size=66, glow_idx=1, glow_color=K.ORANGE)
        self.end_scene()
