from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene

MONTHS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]


class E2S6_Correlation(Ep2Scene):
    MOOD = "soft"

    def construct(self):
        self.mood("soft")
        rng = np.random.default_rng(12)
        x = np.arange(12)
        temp = 16 + 11 * np.sin((x - 3.2) / 12 * TAU)                     # °C, illustrative
        ice = np.round(20 + 3.2 * temp + rng.normal(0, 3, 12), 1)        # thousand cones
        shorts = np.clip(np.round(8 + 2.2 * temp + rng.normal(0, 3, 12), 1), 0, 100)   # % of people
        r = np.corrcoef(ice, shorts)[0, 1]

        ax = Axes(x_range=[0, 12, 1], y_range=[0, 1, 0.25], x_length=10, y_length=4.2, tips=False,
                  axis_config={"stroke_color": K.GREY, "stroke_width": 2.5, "include_ticks": False}).shift(DOWN * 0.5)
        right_axis = Line(ax.c2p(12, 0), ax.c2p(12, 1), stroke_color=K.GREY, stroke_width=2.5)
        mlab = VGroup(*[S.T(m, 16, K.GREY).next_to(ax.c2p(i + 0.5, 0), DOWN, buff=0.12) for i, m in enumerate(MONTHS)])
        ice_lo, ice_hi = 0, 140
        sh_lo, sh_hi = 0, 80

        def pts(vals, lo, hi):
            return [ax.c2p(i + 0.5, (v - lo) / (hi - lo)) for i, v in enumerate(vals)]
        l_ice = VMobject(stroke_color=K.ORANGE, stroke_width=5).set_points_smoothly(pts(ice, ice_lo, ice_hi))
        l_sh = VMobject(stroke_color=K.CYAN, stroke_width=5).set_points_smoothly(pts(shorts, sh_lo, sh_hi))
        yl = S.T("ice cream sales (thousands)", 18, K.ORANGE).rotate(PI / 2).next_to(ax, LEFT, buff=0.55)
        yr = S.T("people wearing shorts (%)", 18, K.CYAN).rotate(-PI / 2).next_to(right_axis, RIGHT, buff=0.55)
        lt = VGroup(*[S.T(str(v), 14, K.ORANGE).next_to(ax.c2p(0, v / ice_hi), LEFT, buff=0.1) for v in range(0, 141, 35)])
        rt = VGroup(*[S.T(str(v), 14, K.CYAN).next_to(ax.c2p(12, v / sh_hi), RIGHT, buff=0.1) for v in range(0, 81, 20)])
        tag = K.illus_tag("ILLUSTRATIVE DATA · EXAMPLE FROM THE BOOK").to_corner(DR, buff=0.4)

        with self.say("e2_s6_01") as tr:
            self.tag_chapter("PART 05", "Correlation, Coincidence, Causation", K.PURPLE, hold=0.4)
            self.play(Create(ax), Create(right_axis), FadeIn(mlab), FadeIn(tag), run_time=0.8)
        with self.say("e2_s6_02") as tr:
            self.play(FadeIn(yl), FadeIn(lt), Create(l_ice), run_time=max(1.0, tr.duration * 0.45), rate_func=linear)
            self.play(FadeIn(yr), FadeIn(rt), Create(l_sh), run_time=max(1.0, tr.duration * 0.45), rate_func=linear)
        with self.say("e2_s6_03") as tr:
            band = VGroup(*[Line(a, b, stroke_color=K.WHITE, stroke_width=1.5, stroke_opacity=0.35) for a, b in zip(pts(ice, ice_lo, ice_hi), pts(shorts, sh_lo, sh_hi))])
            self.play(LaggedStart(*[Create(b) for b in band], lag_ratio=0.08), run_time=1.2)
            corr = VGroup(S.T("correlation", 20, S.INK_DIM), K.num(f"r = {r:.2f}", 44, K.MAGENTA)).arrange(DOWN, buff=0.08).to_edge(UP, buff=1.0).shift(RIGHT * 3.6)
            self.play(FadeIn(corr, scale=1.2), run_time=0.6)
        chart = VGroup(ax, right_axis, mlab, l_ice, l_sh, yl, yr, lt, rt, band)

        # ---------------- the question ---------------------------------------
        ice_p = S.pill("ICE CREAM", K.ORANGE, 30).move_to(LEFT * 3.2 + DOWN * 0.6)
        sh_p = S.pill("SHORTS", K.CYAN, 30).move_to(RIGHT * 3.2 + DOWN * 0.6)
        a1 = CurvedArrow(ice_p.get_top() + UP * 0.1, sh_p.get_top() + UP * 0.1, angle=-0.7, color=K.WHITE)
        a2 = CurvedArrow(sh_p.get_bottom() + DOWN * 0.1, ice_p.get_bottom() + DOWN * 0.1, angle=-0.7, color=K.WHITE)
        q1 = S.T("?", 44, K.RED, weight=BOLD).next_to(a1, UP, buff=0.05)
        q2 = S.T("?", 44, K.RED, weight=BOLD).next_to(a2, DOWN, buff=0.05)
        with self.say("e2_s6_04") as tr:
            self.play(FadeOut(chart), FadeOut(corr), run_time=0.5)
            self.play(FadeIn(ice_p, shift=RIGHT * 0.2), FadeIn(sh_p, shift=LEFT * 0.2), run_time=0.5)
            self.play(Create(a1), FadeIn(q1), run_time=0.7)
            self.play(Create(a2), FadeIn(q2), run_time=0.7)
        sn = K.sun(0.55).move_to(UP * 2.2)
        tl = S.T("SUMMER HEAT", 26, K.YELLOW, weight=BOLD).next_to(sn, RIGHT, buff=0.4)
        b1 = Arrow(sn.get_bottom(), ice_p.get_top(), buff=0.15, color=K.YELLOW, stroke_width=5)
        b2 = Arrow(sn.get_bottom(), sh_p.get_top(), buff=0.15, color=K.YELLOW, stroke_width=5)
        with self.say("e2_s6_05") as tr:
            self.play(FadeOut(VGroup(a1, a2, q1, q2)), run_time=0.4)
            self.sfx("shimmer", -10)
            self.play(GrowFromCenter(sn), FadeIn(tl), run_time=0.7)
            self.play(GrowArrow(b1), GrowArrow(b2), run_time=0.8)
            fx = S.pill("THIRD FACTOR x", K.YELLOW, 22).move_to(DOWN * 2.6)
            self.play(FadeIn(fx, scale=1.2), run_time=0.5)
        self.play(FadeOut(VGroup(ice_p, sh_p, sn, tl, b1, b2, fx, tag)), run_time=0.5)

        # ---------------- four possibilities -------------------------------------
        def card(title, build, color):
            box = RoundedRectangle(corner_radius=0.16, width=5.4, height=2.5, stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=0.06)
            t = S.T(title, 22, K.WHITE, weight=BOLD).next_to(box.get_top(), DOWN, buff=0.22)
            body = build().move_to(box).shift(DOWN * 0.3)
            return VGroup(box, t, body)

        def ab(arrow_dir):
            A = Circle(radius=0.35, stroke_color=K.ORANGE, stroke_width=3).shift(LEFT * 1.3)
            B = Circle(radius=0.35, stroke_color=K.CYAN, stroke_width=3).shift(RIGHT * 1.3)
            la = S.T("A", 24, K.ORANGE, weight=BOLD).move_to(A)
            lb = S.T("B", 24, K.CYAN, weight=BOLD).move_to(B)
            if arrow_dir == "ab":
                ar = Arrow(A.get_right(), B.get_left(), buff=0.1, color=K.WHITE)
            elif arrow_dir == "ba":
                ar = Arrow(B.get_left(), A.get_right(), buff=0.1, color=K.WHITE)
            elif arrow_dir == "c":
                C = Circle(radius=0.3, stroke_color=K.YELLOW, stroke_width=3).shift(UP * 0.7)
                lc = S.T("C", 22, K.YELLOW, weight=BOLD).move_to(C)
                ar = VGroup(C, lc, Arrow(C.get_bottom(), A.get_top(), buff=0.05, color=K.YELLOW, stroke_width=3), Arrow(C.get_bottom(), B.get_top(), buff=0.05, color=K.YELLOW, stroke_width=3))
                A.shift(DOWN * 0.3); B.shift(DOWN * 0.3); la.shift(DOWN * 0.3); lb.shift(DOWN * 0.3)
            else:
                ar = S.T("~ chance ~", 22, K.MAGENTA)
            return VGroup(A, B, la, lb, ar)

        cards = VGroup(card("A causes B", lambda: ab("ab"), K.ORANGE), card("B causes A", lambda: ab("ba"), K.CYAN),
                       card("Something else causes both", lambda: ab("c"), K.YELLOW), card("Pure coincidence", lambda: ab("x"), K.MAGENTA)).arrange_in_grid(2, 2, buff=(0.4, 0.35)).shift(DOWN * 0.3)
        with self.say("e2_s6_06") as tr:
            per = (tr.duration - 0.3) / 4
            for c in cards:
                self.play(FadeIn(c, scale=0.9), run_time=min(0.6, per * 0.6))
                self.wait(max(0.05, per - 0.6))
        self.play(FadeOut(cards), run_time=0.5)

        # ---------------- Vigen-style coincidence --------------------------------
        yrs = np.arange(1999, 2010)
        dr = np.array([109, 102, 102, 98, 85, 95, 96, 98, 123, 94, 102])
        films = np.array([2, 2, 2, 3, 1, 1, 2, 3, 4, 1, 4])
        ax2 = Axes(x_range=[0, 11, 1], y_range=[0, 1, 0.25], x_length=10, y_length=3.6, tips=False,
                   axis_config={"stroke_color": K.GREY, "stroke_width": 2.5, "include_ticks": False}).shift(DOWN * 0.6)
        n = lambda v: (v - v.min()) / (v.max() - v.min()) * 0.8 + 0.1
        l1 = VMobject(stroke_color=K.BLUE, stroke_width=5).set_points_as_corners([ax2.c2p(i + 0.5, y) for i, y in enumerate(n(dr))])
        films_n = np.clip(n(dr) + np.array([0.04, -0.05, 0.03, 0.06, -0.03, 0.05, -0.04, 0.02, -0.05, 0.04, -0.03]), 0.05, 0.95)
        l2 = VMobject(stroke_color=K.RED, stroke_width=5).set_points_as_corners([ax2.c2p(i + 0.5, y) for i, y in enumerate(films_n)])
        yl2 = VGroup(*[S.T(str(y), 14, K.GREY).next_to(ax2.c2p(i + 0.5, 0), DOWN, buff=0.12) for i, y in enumerate(yrs)])
        leg = VGroup(VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=K.BLUE, stroke_width=5), S.T("swimming-pool drownings", 20, K.WHITE)).arrange(RIGHT, buff=0.15),
                     VGroup(Line(ORIGIN, RIGHT * 0.5, stroke_color=K.RED, stroke_width=5), S.T("films with Nicolas Cage", 20, K.WHITE)).arrange(RIGHT, buff=0.15)).arrange(RIGHT, buff=0.8).next_to(ax2, UP, buff=0.35)
        vtag = K.illus_tag("ILLUSTRATIVE VALUES, NOT THE REAL DATA · AFTER TYLER VIGEN").to_corner(DR, buff=0.4)
        with self.say("e2_s6_07") as tr:
            self.play(Create(ax2), FadeIn(yl2), FadeIn(leg), FadeIn(vtag), run_time=0.8)
            self.play(Create(l1), Create(l2), run_time=max(1.4, tr.duration - 1.2), rate_func=linear)
        # search: many random series, the best-matching pair highlighted
        walks = np.cumsum(rng.normal(0, 1, (26, 11)), axis=1)
        best, bi = -1, (0, 1)
        for i in range(len(walks)):
            for j in range(i + 1, len(walks)):
                c = np.corrcoef(walks[i], walks[j])[0, 1]
                if c > best:
                    best, bi = c, (i, j)
        lines = VGroup(*[VMobject(stroke_color=str(rng.choice([K.CYAN, K.PURPLE, K.ORANGE, K.MAGENTA, K.BLUE])), stroke_width=1.6, stroke_opacity=0.45)
                         .set_points_as_corners([ax2.c2p(i + 0.5, y) for i, y in enumerate(n(w))]) for w in walks])
        with self.say("e2_s6_08") as tr:
            self.play(FadeOut(VGroup(l1, l2, leg, vtag)), run_time=0.4)
            self.sfx("scan", -8)
            self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.04), run_time=1.4)
            self.play(*[l.animate.set_stroke(opacity=0.1) for k, l in enumerate(lines) if k not in bi],
                      lines[bi[0]].animate.set_stroke(K.YELLOW, 5, 1), lines[bi[1]].animate.set_stroke(K.GREEN, 5, 1), run_time=0.8)
            fl = S.T(f"26 random series · best pair r = {best:.2f}", 22, K.YELLOW, weight=BOLD).next_to(ax2, UP, buff=0.35)
            self.play(FadeIn(fl), run_time=0.5)
        self.play(FadeOut(VGroup(ax2, yl2, lines, fl)), run_time=0.5)

        # ---------------- double y-axis manipulation ---------------------------
        a_vals = np.array([40, 44, 47, 52, 55, 60, 63, 68, 72, 77])
        b_vals = np.array([500, 503, 499, 505, 508, 506, 510, 512, 511, 515])
        ax3 = Axes(x_range=[0, 10, 1], y_range=[0, 1, 0.25], x_length=9.4, y_length=4.0, tips=False,
                   axis_config={"stroke_color": K.GREY, "stroke_width": 2.5, "include_ticks": False}).shift(DOWN * 0.5)
        r_ax = Line(ax3.c2p(10, 0), ax3.c2p(10, 1), stroke_color=K.MAGENTA, stroke_width=3)
        la = VMobject(stroke_color=K.ORANGE, stroke_width=5).set_points_as_corners([ax3.c2p(i + 0.5, (v - 0) / 100) for i, v in enumerate(a_vals)])
        lo = ValueTracker(0.0)
        hi = ValueTracker(1000.0)
        lb = always_redraw(lambda: VMobject(stroke_color=K.MAGENTA, stroke_width=5).set_points_as_corners(
            [ax3.c2p(i + 0.5, float(np.clip((v - lo.get_value()) / (hi.get_value() - lo.get_value()), -0.05, 1.05))) for i, v in enumerate(b_vals)]))
        rticks = always_redraw(lambda: VGroup(*[S.T(f"{lo.get_value() + (hi.get_value() - lo.get_value()) * k / 4:.0f}", 14, K.MAGENTA).next_to(ax3.c2p(10, k / 4), RIGHT, buff=0.1) for k in range(5)]))
        lticks = VGroup(*[S.T(str(v), 14, K.ORANGE).next_to(ax3.c2p(0, v / 100), LEFT, buff=0.1) for v in range(0, 101, 25)])
        rl = S.T("right axis, scaled however the chart maker likes", 20, K.MAGENTA).next_to(ax3, UP, buff=0.3)
        with self.say("e2_s6_09") as tr:
            self.play(Create(ax3), Create(r_ax), FadeIn(lticks), Create(la), FadeIn(lb), FadeIn(rticks), FadeIn(rl), run_time=1.0)
            self.play(lo.animate.set_value(470), hi.animate.set_value(530), run_time=max(1.2, tr.duration * 0.35))
            self.play(lo.animate.set_value(497), hi.animate.set_value(518), run_time=max(1.0, tr.duration * 0.25))
            self.play(lo.animate.set_value(0), hi.animate.set_value(3000), run_time=max(0.8, tr.get_remaining_duration() - 0.2))
        lb.clear_updaters(); rticks.clear_updaters()
        self.play(FadeOut(VGroup(ax3, r_ax, lticks, la, lb, rticks, rl)), run_time=0.5)

        # ---------------- what correlation is good for --------------------------
        mag = S.magnifier(0.8, K.CYAN).shift(LEFT * 3.4)
        assoc = VGroup(S.T("CORRELATION", 34, K.CYAN, weight=BOLD), S.T("two things are associated", 24, K.WHITE), S.T("→ a good place to start asking questions", 24, K.GREEN)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(mag, RIGHT, buff=0.6)
        with self.say("e2_s6_10") as tr:
            self.play(FadeIn(mag, scale=0.8), FadeIn(assoc[0]), run_time=0.7)
            self.play(FadeIn(assoc[1], shift=UP * 0.1), run_time=0.6)
            self.play(FadeIn(assoc[2], shift=UP * 0.1), run_time=0.6)
        groups = VGroup(K.people_row(5, K.CYAN, 0.45), K.people_row(5, K.ORANGE, 0.45)).arrange(RIGHT, buff=1.2).shift(DOWN * 0.3)
        gl = VGroup(S.T("control", 22, K.CYAN, weight=BOLD).next_to(groups[0], DOWN, buff=0.3), S.T("treatment", 22, K.ORANGE, weight=BOLD).next_to(groups[1], DOWN, buff=0.3))
        dice = S.pill("RANDOMLY ASSIGNED", K.WHITE, 22).next_to(groups, UP, buff=0.6)
        logic = S.pill("OR: LOGIC THAT RULES OUT ALTERNATIVES", K.PURPLE, 22).to_edge(DOWN, buff=0.7)
        with self.say("e2_s6_11") as tr:
            self.play(FadeOut(VGroup(mag, assoc)), run_time=0.4)
            crowd = K.people_row(10, K.GREY, 0.45).shift(DOWN * 0.3)
            self.play(FadeIn(crowd), FadeIn(dice), run_time=0.6)
            self.play(*[crowd[i].animate.move_to(groups[0][i // 2] if i % 2 == 0 else groups[1][i // 2]).set_color(K.CYAN if i % 2 == 0 else K.ORANGE) for i in range(10)], run_time=1.0)
            self.play(FadeIn(gl), run_time=0.4)
            self.play(FadeIn(logic, shift=UP * 0.2), run_time=0.5)
        self.play(FadeOut(VGroup(crowd, gl, dice, logic)), run_time=0.5)
        self.narrated_statement("e2_s6_12", ["TWO THINGS MOVING TOGETHER", "DOES NOT AUTOMATICALLY MEAN", "ONE CAUSED THE OTHER."], [K.WHITE, K.WHITE, K.PURPLE], size=56, glow_idx=2, glow_color=K.PURPLE)
        self.end_scene()
