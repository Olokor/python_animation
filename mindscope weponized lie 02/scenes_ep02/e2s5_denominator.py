from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene


class E2S5_Denominator(Ep2Scene):
    MOOD = "dark"

    def construct(self):
        self.mood("dark")
        frame = self.camera.frame
        with self.say("e2_s5_01") as tr:
            self.tag_chapter("PART 04", "The Missing Denominator", K.MAGENTA, hold=max(0.4, tr.duration - 1.8))

        # ---------------- the headline ----------------------------------------
        src = K.source_tag("FROM THE BOOK").to_corner(UR, buff=0.45)
        plane = K.plane_icon(K.WHITE, 1.1).move_to(UP * 2.0)
        head = S.T("2014: one of the deadliest years for plane crashes", 30, K.WHITE, weight=BOLD).next_to(plane, DOWN, buff=0.45)
        acc = ValueTracker(0)
        dth = ValueTracker(0)
        c1 = always_redraw(lambda: VGroup(K.num(f"{int(acc.get_value())}", 96, K.ORANGE), S.T("accidents", 24, S.INK_DIM)).arrange(DOWN, buff=0.1).move_to(LEFT * 2.8 + DOWN * 1.4))
        c2 = always_redraw(lambda: VGroup(K.num(f"{int(dth.get_value())}", 96, K.RED), S.T("deaths", 24, S.INK_DIM)).arrange(DOWN, buff=0.1).move_to(RIGHT * 2.8 + DOWN * 1.4))
        with self.say("e2_s5_02") as tr:
            self.play(FadeIn(src), FadeIn(plane, shift=RIGHT * 0.6), FadeIn(head), run_time=0.9)
            self.add(c1, c2)
            self.sfx("count", -10)
            self.play(acc.animate.set_value(22), dth.animate.set_value(992), run_time=max(1.5, tr.duration - 1.2), rate_func=rate_functions.ease_out_cubic)
        c1.clear_updaters(); c2.clear_updaters()

        # 992 as dots, then the questions
        red_img = K.dot_grid_image(31, 32, K.ASSETS / "ep02" / "red_992.png", dot_px=10, gap_px=6, color=(255, 77, 97))
        red_img.scale_to_fit_height(3.4).move_to(DOWN * 0.6)
        qa = S.pill("SAFER?", K.GREEN, 26).move_to(LEFT * 4.7 + DOWN * 0.6)
        qb = S.pill("MORE DANGEROUS?", K.RED, 26).move_to(RIGHT * 4.6 + DOWN * 0.6)
        with self.say("e2_s5_03") as tr:
            self.play(FadeOut(VGroup(c1, c2, head)), plane.animate.scale(0.6).move_to(UP * 2.5), run_time=0.6)
            self.play(FadeIn(red_img, scale=0.8), run_time=0.8)
            self.wait(max(0.1, tr.duration * 0.3))
            self.play(FadeIn(qa, shift=RIGHT * 0.2), FadeIn(qb, shift=LEFT * 0.2), run_time=0.7)

        # zoom out into the passengers
        grey = K.dot_grid_image(60, 100, K.ASSETS / "ep02" / "grey_field.png", dot_px=8, gap_px=6, color=(70, 82, 104))
        grey.scale_to_fit_width(13.5).move_to(DOWN * 0.3)
        tiny = red_img.copy()
        with self.say("e2_s5_04") as tr:
            self.play(FadeOut(VGroup(qa, qb)), run_time=0.4)
            denom = S.T("out of how many people who flew?", 34, K.CYAN, weight=BOLD).to_edge(UP, buff=1.3)
            self.add(grey, red_img)
            grey.set_opacity(0)
            self.play(grey.animate.set_opacity(1), red_img.animate.scale(0.06).move_to(grey.get_center() + RIGHT * 2.1 + UP * 0.6), FadeIn(denom, shift=DOWN * 0.2),
                      plane.animate.set_opacity(0), run_time=max(1.4, tr.duration * 0.6), rate_func=rate_functions.ease_in_out_cubic)
            more = S.T("far more flights than ever before", 24, S.INK_DIM).next_to(grey, DOWN, buff=0.2)
            self.play(FadeIn(more), run_time=0.5)
        self.play(FadeOut(Group(grey, red_img, denom, more, plane)), run_time=0.5)

        # 1 in 5 million
        tile = K.dot_grid_image(100, 100, K.ASSETS / "ep02" / "tile_10k.png", dot_px=6, gap_px=4, color=(70, 82, 104))
        tile.scale_to_fit_height(5.2).move_to(LEFT * 2.6 + DOWN * 0.35)
        tl = VGroup(K.num("10,000", 48, K.WHITE), S.T("passengers in this square", 22, S.INK_DIM)).arrange(DOWN, buff=0.1).next_to(tile, RIGHT, buff=0.7).shift(UP * 1.0)
        with self.say("e2_s5_05") as tr:
            self.play(FadeIn(tile), FadeIn(tl, shift=LEFT * 0.2), run_time=0.9)
            self.wait(max(0.1, tr.duration * 0.25))
            tiles = K.dot_grid_image(20, 25, K.ASSETS / "ep02" / "tiles_500.png", dot_px=26, gap_px=6, color=(70, 82, 104))
            tiles.scale_to_fit_height(5.2).move_to(LEFT * 3.0 + DOWN * 0.35)
            onefat = Dot(radius=0.07, color=K.RED).move_to(tiles.get_corner(UL) + np.array([tiles.width * 0.62, -tiles.height * 0.37, 0]))
            ring = Circle(radius=0.28, stroke_color=K.RED, stroke_width=3).move_to(onefat)
            t2 = VGroup(K.num("5,000,000", 48, K.WHITE), S.T("passengers:\n500 squares like that one", 22, S.INK_DIM, line_spacing=0.8),
                        K.num("1 fatality", 40, K.RED)).arrange(DOWN, buff=0.15).next_to(tiles, RIGHT, buff=0.6)
            S.fit(t2, 5.6)
            self.play(FadeOut(tl), tile.animate.scale(1 / 25).move_to(tiles.get_corner(UL) + np.array([0.1, -0.1, 0])), FadeIn(tiles), run_time=1.6)
            self.remove(tile)
            self.play(FadeIn(t2[:2], shift=LEFT * 0.2), run_time=0.6)
            self.play(FadeIn(onefat, scale=3), Create(ring), FadeIn(t2[2]), run_time=0.8)
            per = S.T("≈ 1 in 5 million per flight on a major airline", 26, K.CYAN, weight=BOLD).to_edge(DOWN, buff=0.45)
            self.play(FadeIn(per, shift=UP * 0.2), run_time=0.6)
        self.play(FadeOut(Group(tiles, onefat, ring, t2, per)), run_time=0.5)

        # count vs rate
        cnt = VGroup(S.H("COUNT", 70, K.ORANGE), S.T("how many?", 28, K.WHITE)).arrange(DOWN, buff=0.2).move_to(LEFT * 3.3 + UP * 0.3)
        rate = VGroup(S.H("RATE", 70, K.CYAN), S.T("how likely?", 28, K.WHITE)).arrange(DOWN, buff=0.2).move_to(RIGHT * 3.3 + UP * 0.3)
        frac = VGroup(S.T("count", 30, K.ORANGE, weight=BOLD), Line(LEFT * 0.9, RIGHT * 0.9, stroke_color=K.WHITE, stroke_width=3),
                      S.T("denominator", 30, K.CYAN, weight=BOLD)).arrange(DOWN, buff=0.12).move_to(DOWN * 2.2)
        with self.say("e2_s5_06") as tr:
            self.play(FadeIn(cnt, shift=RIGHT * 0.3), run_time=0.6)
            self.play(FadeIn(rate, shift=LEFT * 0.3), run_time=0.6)
            self.play(FadeIn(frac, scale=0.8), run_time=0.7)
        self.play(FadeOut(VGroup(cnt, rate, frac)), run_time=0.5)

        # ---------------- recycling streets (book) -------------------------------
        streets = ["Elm St", "Oak Ave", "Pine St", "Maple Blvd", "Cedar Rd"]
        totals = [1.0, 0.9, 1.05, 2.2, 0.95]
        residents = [100, 90, 105, 240, 95]
        per_res = [t / r * 100 for t, r in zip(totals, residents)]
        rows = VGroup()
        for i, nm in enumerate(streets):
            y = 2.0 - i * 1.05
            road = Line([-6.4, y - 0.38, 0], [-1.4, y - 0.38, 0], stroke_color=S.LINE, stroke_width=6)
            n_h = 3 if i != 3 else 3
            houses = VGroup(*[K.house(K.CYAN, 0.42, apartments=(i == 3)) for _ in range(n_h)]).arrange(RIGHT, buff=0.35).move_to([-3.9, y, 0])
            lab = S.T(nm, 20, K.WHITE, weight=BOLD).move_to([-6.0, y + 0.0, 0], aligned_edge=LEFT).shift(UP * 0.0)
            rows.add(VGroup(road, houses, lab))
        bar_x0 = -0.6
        bars = VGroup(*[Rectangle(width=t * 2.2, height=0.5, stroke_width=0, fill_color=K.GREEN if i != 3 else K.YELLOW, fill_opacity=0.9)
                        .move_to([bar_x0, 2.0 - i * 1.05, 0], aligned_edge=LEFT) for i, t in enumerate(totals)])
        hdr1 = S.T("recycling collected (total)", 22, S.INK_DIM).next_to(bars, UP, buff=0.3).align_to(bars, LEFT)
        tag = K.illus_tag("ILLUSTRATIVE NUMBERS · EXAMPLE FROM THE BOOK").to_corner(DR, buff=0.4)
        with self.say("e2_s5_07") as tr:
            self.play(FadeIn(tag), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.12), run_time=1.1)
            self.play(FadeIn(hdr1), LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars], lag_ratio=0.1), run_time=1.0)
            x22 = S.T("2.2×", 30, K.YELLOW, weight=BOLD).next_to(bars[3], RIGHT, buff=0.2)
            trophy = S.pill("AWARD?", K.YELLOW, 20).next_to(x22, RIGHT, buff=0.25)
            self.play(FadeIn(x22, scale=1.4), FadeIn(trophy), run_time=0.6)
        with self.say("e2_s5_08") as tr:
            res_l = VGroup(*[S.T(f"{r} residents", 18, K.CYAN).next_to(rows[i][1], RIGHT, buff=0.3) for i, r in enumerate(residents)])
            self.play(FadeOut(trophy), Indicate(rows[3][1], color=K.ORANGE, scale_factor=1.1), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(r) for r in res_l], lag_ratio=0.12), run_time=0.9)
        with self.say("e2_s5_09") as tr:
            hdr2 = S.T("recycling per resident", 22, K.CYAN).move_to(hdr1, aligned_edge=LEFT)
            new_bars = VGroup(*[Rectangle(width=p * 2.2, height=0.5, stroke_width=0, fill_color=K.CYAN, fill_opacity=0.9).move_to(b, aligned_edge=LEFT) for p, b in zip(per_res, bars)])
            self.play(Transform(hdr1, hdr2), Transform(bars, new_bars), FadeOut(x22), run_time=max(1.2, tr.duration * 0.55), rate_func=rate_functions.ease_in_out_cubic)
            ordinary = S.T("ordinary", 24, K.WHITE, weight=BOLD).next_to(bars[3], RIGHT, buff=0.2)
            self.play(FadeIn(ordinary), run_time=0.5)
        self.play(FadeOut(VGroup(rows, bars, hdr1, res_l, ordinary, tag)), run_time=0.5)

        # ---------------- access ----------------------------------------------
        tv = K.tv_icon(K.CYAN, 1.6).move_to(LEFT * 3.6 + UP * 0.2)
        avail = ValueTracker(0)
        a_txt = always_redraw(lambda: VGroup(S.T("available in", 22, S.INK_DIM), K.num(f"{int(avail.get_value()):,}", 64, K.CYAN), S.T("homes", 22, S.INK_DIM))
                              .arrange(DOWN, buff=0.08).move_to(RIGHT * 2.6 + UP * 1.4))
        with self.say("e2_s5_10") as tr:
            self.play(FadeIn(tv, scale=0.8), run_time=0.6)
            self.add(a_txt)
            self.play(avail.animate.set_value(100_000_000), run_time=1.6, rate_func=rate_functions.ease_out_cubic)
            a_txt.clear_updaters()
            watch = VGroup(S.T("actually watching", 22, S.INK_DIM), K.num("?", 72, K.RED)).arrange(DOWN, buff=0.08).move_to(RIGHT * 2.6 + DOWN * 1.4)
            self.wait(max(0.1, tr.duration * 0.25))
            self.play(FadeIn(watch, shift=UP * 0.2), run_time=0.6)
            word = S.pill("“ACCESS” ≠ USE", K.ORANGE, 26).move_to(LEFT * 3.6 + DOWN * 2.2)
            self.play(FadeIn(word, scale=1.2), run_time=0.6)
        self.play(FadeOut(VGroup(tv, a_txt, watch, word, src)), run_time=0.5)
        self.narrated_statement("e2_s5_11", ["A NUMBER WITHOUT ITS DENOMINATOR", "CAN HIDE THE REAL STORY."], [K.WHITE, K.MAGENTA], size=58, glow_idx=1, glow_color=K.MAGENTA)
        self.end_scene()
