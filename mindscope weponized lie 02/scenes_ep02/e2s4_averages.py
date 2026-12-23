from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene

ROOM = [-500_000, 96_000, 97_000, 99_000, 100_000, 101_000, 101_000, 101_000, 104_000]   # from the book


def money(v):
    return f"−${abs(v) // 1000:,}K" if v < 0 else f"${v // 1000:,}K"


class E2S4_Averages(Ep2Scene):
    MOOD = "soft"

    def construct(self):
        self.mood("soft")
        avg = S.H("AVERAGE", 96, K.WHITE)
        with self.say("e2_s4_01") as tr:
            self.tag_chapter("PART 03", "Averages Can Hide the Story", K.YELLOW, hold=0.5)
            self.play(FadeIn(avg, scale=1.3), run_time=0.7)
        trio = VGroup(S.H("MEAN", 72, K.CYAN), S.H("MEDIAN", 72, K.ORANGE), S.H("MODE", 72, K.MAGENTA)).arrange(RIGHT, buff=1.0)
        with self.say("e2_s4_02") as tr:
            self.wait(max(0.1, tr.duration * 0.4))
            self.sfx("shatter", -10)
            self.play(ReplacementTransform(avg, trio), run_time=0.9)
            defs = VGroup(S.T("add up, divide", 22, S.INK_DIM), S.T("the middle value", 22, S.INK_DIM), S.T("the most common", 22, S.INK_DIM))
            for d, t in zip(defs, trio):
                d.next_to(t, DOWN, buff=0.25)
            self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.1) for d in defs], lag_ratio=0.3), run_time=0.9)
        self.play(trio.animate.scale(0.45).to_edge(UP, buff=0.4).shift(RIGHT * 2.5), FadeOut(defs), run_time=0.6)

        # ---------------- the room of nine (book) ------------------------------
        src = K.source_tag("FROM THE BOOK").to_corner(UR, buff=0.45).shift(DOWN * 0.7)
        people = VGroup(*[S.person(K.CYAN if v > 0 else K.RED, 0.62) for v in ROOM]).arrange(RIGHT, buff=0.42).shift(UP * 1.3)
        order = [1, 2, 3, 4, 0, 5, 6, 7, 8]   # display order: put the outlier in the middle of the crowd at first
        people_disp = VGroup(*[people[i] for i in order]).arrange(RIGHT, buff=0.42).shift(UP * 1.3)
        tags = VGroup()
        for i, p in zip(order, people_disp):
            tags.add(S.T(money(ROOM[i]), 18, K.WHITE if ROOM[i] > 0 else K.RED, weight=BOLD).next_to(p, DOWN, buff=0.15))
        with self.say("e2_s4_03") as tr:
            self.play(FadeIn(src), LaggedStart(*[FadeIn(people_disp[k], shift=UP * 0.2) for k in [0, 1, 2, 3, 5, 6, 7, 8]], lag_ratio=0.1), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(tags[k]) for k in [0, 1, 2, 3, 5, 6, 7, 8]], lag_ratio=0.08), run_time=0.8)
        with self.say("e2_s4_04") as tr:
            self.play(FadeIn(people_disp[4], shift=DOWN * 0.3), run_time=0.6)
            self.sfx("low_hit", -8)
            self.play(FadeIn(tags[4], scale=1.5), Flash(people_disp[4], color=K.RED, line_length=0.3), run_time=0.7)

        # number line
        nl = NumberLine(x_range=[-600, 150, 50], length=12.4, include_numbers=False, color=K.GREY, stroke_width=3).shift(DOWN * 1.9)
        ticks = VGroup(*[S.T(f"{v}K" if v else "0", 16, K.GREY).next_to(nl.n2p(v), DOWN, buff=0.15) for v in (-500, -250, 0, 100)])
        marks = VGroup(*[Dot(nl.n2p(v / 1000), radius=0.09, color=K.CYAN if v > 0 else K.RED) for v in ROOM])
        mean_v = sum(ROOM) / 9
        mean_t = ValueTracker(100)
        mean_mark = always_redraw(lambda: VGroup(Triangle(fill_color=K.CYAN, fill_opacity=1, stroke_width=0).scale(0.14).rotate(PI).move_to(nl.n2p(mean_t.get_value()) + UP * 0.32),
                                                 S.T(f"MEAN ${mean_t.get_value() * 1000:,.0f}", 20, K.CYAN, weight=BOLD).move_to(nl.n2p(mean_t.get_value()) + UP * 0.72)))
        calc = S.T("$299,000 ÷ 9 = $33,222", 30, K.WHITE, weight=BOLD).move_to(DOWN * 3.3)
        with self.say("e2_s4_05") as tr:
            self.play(Create(nl), FadeIn(ticks), LaggedStart(*[TransformFromCopy(p, m) for p, m in zip([people[i] for i in range(9)], marks)], lag_ratio=0.05), run_time=1.2)
            self.play(FadeIn(calc, shift=UP * 0.2), run_time=0.6)
            self.add(mean_mark)
            self.play(mean_t.animate.set_value(mean_v / 1000), run_time=max(1.0, tr.get_remaining_duration() - 0.2), rate_func=rate_functions.ease_out_cubic)
        with self.say("e2_s4_06") as tr:
            nobody = S.T("nobody is here", 20, K.RED).next_to(nl.n2p(mean_v / 1000), DOWN, buff=0.5)
            arr = Arrow(people_disp[4].get_bottom() + DOWN * 0.4, nl.n2p(-500) + UP * 0.3, buff=0.1, color=K.RED, stroke_width=3)
            self.play(FadeIn(nobody), run_time=0.5)
            self.play(GrowArrow(arr), run_time=0.7)
        mean_mark.clear_updaters()

        # sort -> median
        sorted_idx = list(np.argsort(ROOM))
        slots = [people_disp[k].get_center() for k in range(9)]
        with self.say("e2_s4_07") as tr:
            self.play(FadeOut(VGroup(arr, nobody, calc)), run_time=0.4)
            anims = []
            for rank, i in enumerate(sorted_idx):
                k = order.index(i)
                anims += [people_disp[k].animate.move_to(slots[rank]), tags[k].animate.move_to(slots[rank] + DOWN * (people_disp[k].height / 2 + 0.3))]
            self.play(*anims, run_time=1.2)
            mid_k = order.index(sorted_idx[4])
            ring = SurroundingRectangle(VGroup(people_disp[mid_k], tags[mid_k]), color=K.ORANGE, buff=0.12, corner_radius=0.1)
            med_mark = VGroup(Triangle(fill_color=K.ORANGE, fill_opacity=1, stroke_width=0).scale(0.14).rotate(PI).move_to(nl.n2p(100) + UP * 0.32),
                              S.T("MEDIAN $100,000", 20, K.ORANGE, weight=BOLD).move_to(nl.n2p(100) + UP * 1.12 + LEFT * 0.6))
            self.play(Create(ring), Indicate(trio[1], color=K.ORANGE), run_time=0.8)
            self.play(FadeIn(med_mark, shift=DOWN * 0.2), run_time=0.6)
        with self.say("e2_s4_08") as tr:
            mode_ks = [order.index(i) for i in range(9) if ROOM[i] == 101_000]
            rings = VGroup(*[SurroundingRectangle(people_disp[k], color=K.MAGENTA, buff=0.08, corner_radius=0.08) for k in mode_ks])
            self.play(Create(rings), Indicate(trio[2], color=K.MAGENTA), run_time=0.9)
            mode_l = S.T("MODE $101,000", 20, K.MAGENTA, weight=BOLD).move_to(DOWN * 3.3)
            self.play(FadeIn(mode_l), run_time=0.5)
        self.play(FadeOut(VGroup(people_disp, tags, nl, ticks, marks, mean_mark, med_mark, ring, rings, mode_l)), run_time=0.6)

        # ---------------- two towns (book) -------------------------------------------
        def town(name, color):
            box = RoundedRectangle(corner_radius=0.18, width=6.2, height=4.3, stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.04)
            t = S.T(name, 26, color, weight=BOLD).next_to(box.get_top(), DOWN, buff=0.25)
            return VGroup(box, t)
        tA = town("TOWN A", K.CYAN).shift(LEFT * 3.35 + DOWN * 0.45)
        tB = town("TOWN B", K.MAGENTA).shift(RIGHT * 3.35 + DOWN * 0.45)
        gridA = VGroup(*[Dot(radius=0.07, color=K.CYAN) for _ in range(100)]).arrange_in_grid(10, 10, buff=0.2).move_to(tA[0]).shift(DOWN * 0.15)
        gridB = VGroup(*[Dot(radius=0.07, color=K.PURPLE if i < 50 else K.MAGENTA) for i in range(100)]).arrange_in_grid(10, 10, buff=0.2).move_to(tB[0]).shift(DOWN * 0.15)
        oil = gridA[99]
        with self.say("e2_s4_09") as tr:
            self.play(Create(tA[0]), Create(tB[0]), FadeIn(tA[1]), FadeIn(tB[1]), run_time=0.8)
            self.play(LaggedStart(*[GrowFromCenter(d) for d in gridA], lag_ratio=0.005), LaggedStart(*[GrowFromCenter(d) for d in gridB], lag_ratio=0.005), run_time=1.0)
        la = VGroup(S.T("99 × $80,000", 22, K.WHITE, weight=BOLD), S.T("1 × $5,000,000", 22, K.YELLOW, weight=BOLD)).arrange(DOWN, buff=0.1).next_to(tA[0], DOWN, buff=0.2)
        lb = VGroup(S.T("50 × $100,000", 22, K.PURPLE, weight=BOLD), S.T("50 × $140,000", 22, K.MAGENTA, weight=BOLD)).arrange(DOWN, buff=0.1).next_to(tB[0], DOWN, buff=0.2)
        with self.say("e2_s4_10") as tr:
            self.play(FadeIn(la[0]), run_time=0.6)
            self.sfx("coins", -10)
            self.play(oil.animate.set_color(K.YELLOW).scale(2.6), FadeIn(la[1]), Flash(oil, color=K.YELLOW), run_time=0.9)
        with self.say("e2_s4_11") as tr:
            self.play(FadeIn(lb, shift=UP * 0.1), run_time=0.8)
        mA = VGroup(S.T("mean", 20, S.INK_DIM), K.num("$129,200", 48, K.CYAN)).arrange(DOWN, buff=0.05)
        mB = VGroup(S.T("mean", 20, S.INK_DIM), K.num("$120,000", 48, K.MAGENTA)).arrange(DOWN, buff=0.05)
        with self.say("e2_s4_12") as tr:
            self.play(FadeOut(VGroup(gridA, gridB)), run_time=0.4)
            mA.move_to(tA[0]); mB.move_to(tB[0])
            self.play(FadeIn(mA, scale=0.7), run_time=0.6)
            self.play(FadeIn(mB, scale=0.7), run_time=0.6)
            win = S.T("HIGHER", 18, K.GREEN, weight=BOLD).next_to(mA, UP, buff=0.15)
            self.play(FadeIn(win), run_time=0.4)
        with self.say("e2_s4_13") as tr:
            self.play(FadeOut(VGroup(mA, mB, win)), FadeIn(gridA), FadeIn(gridB), run_time=0.5)
            score = [0, 0]
            rng = np.random.default_rng(3)
            for k in range(4):
                a = int(rng.integers(0, 99))
                b = int(rng.integers(0, 100))
                la_ = Line(gridA[a].get_center(), gridB[b].get_center(), stroke_color=K.GREEN, stroke_width=2)
                self.play(gridA[a].animate.scale(1.8), gridB[b].animate.scale(1.8), Create(la_), run_time=0.35)
                self.play(FadeOut(la_), gridA[a].animate.scale(1 / 1.8), gridB[b].animate.scale(1 / 1.8), run_time=0.25)
            res = VGroup(K.num("99", 72, K.MAGENTA), S.T("out of 100 random pairs:\nthe Town B person earns more", 20, K.WHITE, line_spacing=0.8)).arrange(RIGHT, buff=0.3).move_to(UP * 2.55)
            self.play(FadeIn(res, shift=DOWN * 0.2), run_time=0.6)
        with self.say("e2_s4_14") as tr:
            fall = S.pill("THE ECOLOGICAL FALLACY", K.ORANGE, 30).move_to(res)
            self.play(FadeOut(res, shift=UP * 0.2), FadeIn(fall, scale=1.2), run_time=0.7)
        self.play(FadeOut(VGroup(tA, tB, gridA, gridB, la, lb, fall)), run_time=0.6)

        # ---------------- life expectancy in 1850 (book + illustrative shape) ------
        ax = Axes(x_range=[0, 100, 10], y_range=[0, 10, 2], x_length=10.5, y_length=3.8, tips=False,
                  axis_config={"stroke_color": K.GREY, "stroke_width": 2.5, "include_ticks": False}).shift(DOWN * 0.6)
        ages = VGroup(*[S.T(str(a), 16, K.GREY).next_to(ax.c2p(a, 0), DOWN, buff=0.12) for a in range(0, 101, 20)])
        xl = S.T("age at death", 18, K.GREY).next_to(ax, DOWN, buff=0.55)

        def dens(x):
            return 9.5 * np.exp(-x / 2.2) + 3.6 * np.exp(-((x - 66) / 13) ** 2)
        curve = ax.plot(dens, x_range=[0.2, 98], color=K.PURPLE, stroke_width=5)
        area = ax.get_area(curve, x_range=[0.2, 98], color=K.PURPLE, opacity=0.25)
        shape_tag = K.illus_tag("ILLUSTRATIVE SHAPE · FIGURES FROM THE BOOK").to_corner(DR, buff=0.4)
        ttl = S.T("Born in 1850 (U.S.)", 28, K.WHITE, weight=BOLD).to_edge(UP, buff=1.2)
        with self.say("e2_s4_15") as tr:
            self.play(FadeOut(src), FadeIn(shape_tag), FadeIn(ttl), Create(ax), FadeIn(ages), FadeIn(xl), run_time=0.9)
            self.play(Create(curve), FadeIn(area), run_time=1.4)
            mline = DashedLine(ax.c2p(40, 0), ax.c2p(40, 9.4), stroke_color=K.YELLOW, stroke_width=3)
            ml = S.T("life expectancy at birth ≈ 40", 22, K.YELLOW, weight=BOLD).next_to(mline, UP, buff=0.1)
            self.play(Create(mline), FadeIn(ml), run_time=0.8)
        with self.say("e2_s4_16") as tr:
            kids = ax.get_area(curve, x_range=[0.2, 8], color=K.RED, opacity=0.6)
            kl = S.T("infant & child deaths", 20, K.RED, weight=BOLD).next_to(ax.c2p(4, 9.5), RIGHT, buff=0.2)
            self.play(FadeIn(kids), FadeIn(kl), run_time=0.8)
            adults = ax.get_area(curve, x_range=[45, 98], color=K.GREEN, opacity=0.5)
            al = S.T("plenty of people lived long lives", 20, K.GREEN, weight=BOLD).next_to(ax.c2p(66, 4.2), UP, buff=0.15)
            self.play(FadeIn(adults), FadeIn(al), run_time=0.8)
        with self.say("e2_s4_17") as tr:
            f50 = DashedLine(ax.c2p(50, 0), ax.c2p(73.5, 0) + UP * 0.0, stroke_color=K.CYAN, stroke_width=0)
            arr = Arrow(ax.c2p(50, 0) + DOWN * 0.0 + UP * 0.25, ax.c2p(73.5, 0) + UP * 0.25, buff=0, color=K.CYAN, stroke_width=5)
            fl = S.T("a woman aged 50 in 1850: expected to reach ≈ 73", 22, K.CYAN, weight=BOLD).next_to(ax, DOWN, buff=0.95)
            self.play(GrowArrow(arr), FadeIn(fl), run_time=1.0)
        self.play(FadeOut(VGroup(ax, ages, xl, curve, area, mline, ml, kids, kl, adults, al, arr, fl, ttl, shape_tag)), run_time=0.6)

        # ---------------- Death Valley range (book) -----------------------------------
        th_x = -2.5
        tube = RoundedRectangle(corner_radius=0.3, width=0.6, height=5.6, stroke_color=K.WHITE, stroke_width=3).move_to([th_x, -0.3, 0])
        y_of = lambda f: tube.get_bottom()[1] + 0.3 + (f - 0) / 140 * 5.0
        rng_bar = Rectangle(width=0.36, height=y_of(134) - y_of(15), stroke_width=0, fill_color=K.RED, fill_opacity=0.85).move_to([th_x, (y_of(134) + y_of(15)) / 2, 0])
        rng_bar.set_color_by_gradient(K.BLUE, K.RED)
        avg_l = Line([th_x - 0.6, y_of(77), 0], [th_x + 0.6, y_of(77), 0], stroke_color=K.YELLOW, stroke_width=6)
        lab_avg = S.T("average 77°F", 30, K.YELLOW, weight=BOLD).next_to(avg_l, RIGHT, buff=0.4)
        lab_hi = S.T("134°F record high", 26, K.RED, weight=BOLD).move_to([th_x + 0.5, y_of(134), 0], aligned_edge=LEFT).shift(RIGHT * 0.5)
        lab_lo = S.T("15°F record low", 26, K.BLUE, weight=BOLD).move_to([th_x + 0.5, y_of(15), 0], aligned_edge=LEFT).shift(RIGHT * 0.5)
        dv = S.T("DEATH VALLEY\nCALIFORNIA", 30, K.WHITE, weight=BOLD, line_spacing=0.85).next_to(tube, LEFT, buff=0.6)
        with self.say("e2_s4_18") as tr:
            self.play(FadeIn(src), Create(tube), FadeIn(dv), run_time=0.7)
            self.play(Create(avg_l), FadeIn(lab_avg, shift=LEFT * 0.2), run_time=0.8)
            self.wait(max(0.1, tr.duration * 0.35))
            self.play(GrowFromCenter(rng_bar), run_time=1.0)
            self.play(FadeIn(lab_hi), FadeIn(lab_lo), run_time=0.6)
        self.play(FadeOut(VGroup(tube, rng_bar, avg_l, lab_avg, lab_hi, lab_lo, dv, src, trio)), run_time=0.6)
        self.narrated_statement("e2_s4_19", ["ONE AVERAGE CANNOT ALWAYS", "DESCRIBE AN ENTIRE POPULATION."], [K.WHITE, K.YELLOW], size=58, glow_idx=1, glow_color=K.YELLOW)
        self.end_scene()
