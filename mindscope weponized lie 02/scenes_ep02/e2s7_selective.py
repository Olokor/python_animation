from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene


def ftin(inches):
    t = int(round(inches))
    return f"{t // 12}′{t % 12}″"


def envelope(color=K.WHITE, s=1.0):
    b = Rectangle(width=0.7, height=0.46, stroke_color=color, stroke_width=2.5, fill_color=S.BG_CARD, fill_opacity=1)
    flap = VMobject(stroke_color=color, stroke_width=2.5).set_points_as_corners([b.get_corner(UL), b.get_center() + DOWN * 0.04, b.get_corner(UR)])
    return VGroup(b, flap).scale(s)


class E2S7_Selective(Ep2Scene):
    MOOD = "drive"

    def construct(self):
        self.mood("drive")
        frame = self.camera.frame
        rng = np.random.default_rng(21)
        # ---------------- the data field --------------------------------------
        n = 340
        W, Hh = 12.4, 6.0
        pts = np.column_stack([rng.uniform(-W / 2, W / 2, n), rng.uniform(-Hh / 2, Hh / 2, n), np.zeros(n)]) + np.array([0, -0.3, 0])
        c = np.array([3.6, -0.4, 0])        # the convenient corner
        sel = []
        for k in range(18):                   # replace points inside the corner with a neat rising run
            x = c[0] - 1.25 + 2.5 * k / 17
            pts[k] = [x, c[1] + 0.75 * (x - c[0]) + rng.normal(0, 0.12), 0]
            sel.append(k)
        R = 1.55
        inside = [i for i in range(n) if np.linalg.norm(pts[i] - c) < R]
        # drop other points inside the circle so the spotlit pattern is clean
        keep = [i for i in range(n) if i in sel or np.linalg.norm(pts[i] - c) >= R]
        pts = pts[keep]
        sel = list(range(18))
        cols = [K.CYAN, K.BLUE, K.PURPLE, K.MAGENTA, K.ORANGE]
        dots = VGroup(*[Dot(p, radius=0.055, color=cols[i % 5]) for i, p in enumerate(pts)])
        tag = K.illus_tag("ILLUSTRATIVE DATA").to_corner(DR, buff=0.4)
        with self.say("e2_s7_01") as tr:
            self.tag_chapter("PART 06", "Selective Statistics", K.ORANGE, hold=0.3)
            self.play(FadeIn(tag), LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.003), run_time=max(1.0, tr.get_remaining_duration() - 0.1))
        mask = K.spotlight_mask(c + LEFT * 7, R)
        with self.say("e2_s7_02") as tr:
            self.add(mask)
            mask.set_opacity(0)
            self.play(mask[0].animate.set_fill(BLACK, 0.8), mask[1].animate.set_stroke(opacity=1), run_time=0.6)
            self.sfx("scan", -8)
            self.play(mask.animate.move_to(c), run_time=max(1.0, tr.duration - 0.8), rate_func=rate_functions.ease_in_out_sine)
        sp = pts[sel]
        b, a, r_sel = K.regression(sp)
        fit_sel = Line([c[0] - 1.4, a + b * (c[0] - 1.4), 0], [c[0] + 1.4, a + b * (c[0] + 1.4), 0], stroke_color=K.YELLOW, stroke_width=5)
        with self.say("e2_s7_03") as tr:
            self.play(frame.animate.scale(0.55).move_to(c), run_time=1.0)
            self.play(Create(fit_sel), run_time=0.8)
            rl = S.T(f"r = {r_sel:.2f}", 20, K.YELLOW, weight=BOLD).next_to(fit_sel, UP, buff=0.15).shift(LEFT * 0.4)
            self.play(FadeIn(rl), run_time=0.4)
        b2, a2, r_all = K.regression(pts)
        fit_all = Line([-6.2, a2 + b2 * -6.2, 0], [6.2, a2 + b2 * 6.2, 0], stroke_color=K.WHITE, stroke_width=4)
        with self.say("e2_s7_04") as tr:
            self.play(frame.animate.scale(1 / 0.55).move_to(ORIGIN), FadeOut(mask), run_time=1.2)
            self.play(ReplacementTransform(fit_sel, fit_all), FadeOut(rl), run_time=0.8)
            ra = S.T(f"all the data: r = {r_all:.2f}", 26, K.WHITE, weight=BOLD).to_edge(UP, buff=1.0)
            self.play(FadeIn(ra), run_time=0.5)
        self.play(FadeOut(VGroup(dots, fit_all, ra)), run_time=0.5)

        # ---------------- basketball court (book) -------------------------------
        heights = np.clip(rng.normal(69, 3.6, 24), 60, 80)
        near = np.array([79, 80, 78, 77, 81])
        court = VGroup(RoundedRectangle(corner_radius=0.08, width=3.6, height=2.6, stroke_color=K.ORANGE, stroke_width=3, fill_color=K.ORANGE, fill_opacity=0.08),
                       Circle(radius=0.45, stroke_color=K.ORANGE, stroke_width=2.5), Line(UP * 1.3, DOWN * 1.3, stroke_color=K.ORANGE, stroke_width=2.5)).move_to(RIGHT * 4.6 + UP * 0.3)
        crowd = VGroup()
        for i, h in enumerate(heights):
            p = S.person(K.CYAN, 0.35 * h / 69, eyes=False)
            crowd.add(p)
        crowd.arrange_in_grid(4, 6, buff=(0.35, 0.3)).move_to(LEFT * 2.8 + UP * 0.2)
        players = VGroup(*[S.person(K.ORANGE, 0.35 * h / 69, eyes=False) for h in near]).arrange(RIGHT, buff=0.18).next_to(court, DOWN, buff=0.3)
        allh = np.concatenate([heights, near])
        mean_all = allh.mean()
        mean_near = near.mean()
        with self.say("e2_s7_05") as tr:
            self.play(FadeIn(crowd, lag_ratio=0.03), Create(court), FadeIn(players), run_time=1.0)
            samp = Circle(radius=1.6, stroke_color=K.YELLOW, stroke_width=4).move_to(VGroup(court, players).get_center())
            self.play(Create(samp), run_time=0.7)
            l1 = VGroup(S.T("sampled near the court", 20, K.YELLOW), K.num(ftin(mean_near), 54, K.YELLOW)).arrange(DOWN, buff=0.08).next_to(samp, UP, buff=0.15)
            self.play(FadeIn(l1, shift=DOWN * 0.15), run_time=0.6)
            l2 = VGroup(S.T("everyone", 20, K.CYAN), K.num(ftin(mean_all), 54, K.CYAN)).arrange(DOWN, buff=0.08).next_to(crowd, UP, buff=0.3)
            self.wait(max(0.1, tr.duration * 0.25))
            self.play(FadeIn(l2, shift=DOWN * 0.15), run_time=0.6)
            office = S.pill("+ income, sampled at the unemployment office", K.RED, 20).to_edge(DOWN, buff=0.6)
            self.play(FadeIn(office, shift=UP * 0.2), run_time=0.5)
        with self.say("e2_s7_06") as tr:
            st = S.stamp("SAMPLING METHOD: NOT DISCLOSED", K.RED, 30, angle=-4).move_to(DOWN * 1.9)
            self.sfx("stamp", -6)
            self.play(FadeOut(office), FadeIn(st, scale=1.5), run_time=0.5)
        # random sampling
        with self.say("e2_s7_07") as tr:
            self.play(FadeOut(VGroup(st, samp, l1, l2, court)), players.animate.arrange(RIGHT, buff=0.18).next_to(crowd, RIGHT, buff=0.35).set_color(K.CYAN), run_time=0.7)
            everyone = VGroup(*crowd, *players)
            picks = rng.choice(len(everyone), 7, replace=False)
            for k in range(3):
                flick = rng.choice(len(everyone), 7, replace=False)
                self.play(*[everyone[j].animate.set_color(K.GREEN) for j in flick], run_time=0.25)
                self.play(*[everyone[j].animate.set_color(K.CYAN) for j in flick], run_time=0.2)
            self.play(*[everyone[j].animate.set_color(K.GREEN) for j in picks], run_time=0.3)
            eq = S.T("every person: an equal chance of being picked", 26, K.GREEN, weight=BOLD).to_edge(DOWN, buff=0.8)
            self.play(FadeIn(eq, shift=UP * 0.2), run_time=0.5)
        self.play(FadeOut(VGroup(crowd, players, eq, tag)), run_time=0.5)

        # ---------------- 1936 (book) -----------------------------------------
        src = K.source_tag("FROM THE BOOK").to_corner(DR, buff=0.4)
        mag = VGroup(RoundedRectangle(corner_radius=0.08, width=2.6, height=3.4, stroke_color=K.WHITE, stroke_width=3, fill_color=S.BG_CARD, fill_opacity=1),
                     S.T("THE\nLITERARY\nDIGEST", 26, K.WHITE, weight=HEAVY, line_spacing=0.8), S.T("1936 POLL", 18, K.ORANGE, weight=BOLD)).move_to(LEFT * 4.2)
        mag[1].move_to(mag[0]).shift(UP * 0.4)
        mag[2].next_to(mag[1], DOWN, buff=0.35)
        pred = VGroup(S.T("predicted", 22, S.INK_DIM), S.H("LANDON WINS", 54, K.ORANGE)).arrange(DOWN, buff=0.1).move_to(RIGHT * 2.2 + UP * 1.2)
        with self.say("e2_s7_08") as tr:
            self.play(FadeIn(src), FadeIn(mag, shift=RIGHT * 0.3), run_time=0.8)
            self.wait(max(0.1, tr.duration * 0.4))
            self.play(FadeIn(pred, scale=1.2), run_time=0.7)
        res = VGroup(S.T("result", 22, S.INK_DIM), S.H("ROOSEVELT", 54, K.CYAN), S.T("46 of 48 states", 24, K.CYAN)).arrange(DOWN, buff=0.1).move_to(RIGHT * 2.2 + DOWN * 1.1)
        with self.say("e2_s7_09") as tr:
            self.sfx("impact", -8)
            self.play(FadeIn(res, scale=1.2), pred.animate.set_opacity(0.35), run_time=0.8)
            x = S.cross_mark(K.RED, 0.6, 8).next_to(pred, RIGHT, buff=0.3)
            self.play(Create(x), run_time=0.4)
            env_r = VGroup(*[envelope(K.ORANGE, 0.6) for _ in range(6)]).arrange(RIGHT, buff=0.08)
            env_f = VGroup(*[envelope(K.CYAN, 0.6) for _ in range(2)]).arrange(RIGHT, buff=0.08)
            replies = VGroup(VGroup(env_r, S.T("Landon backers replied", 16, K.ORANGE)).arrange(DOWN, buff=0.08),
                             VGroup(env_f, S.T("Roosevelt backers mostly didn't", 16, K.CYAN)).arrange(DOWN, buff=0.08)).arrange(DOWN, buff=0.2).next_to(mag, DOWN, buff=0.25)
            self.play(FadeIn(replies, shift=UP * 0.2), run_time=0.7)
        self.play(FadeOut(VGroup(mag, pred, res, x, replies)), run_time=0.5)

        # ---------------- alumni salary survey (book) -----------------------------
        sal = np.array([38, 42, 45, 48, 52, 55, 60, 64, 70, 85, 110, 150]) * 1000
        grads = VGroup(*[S.person(K.GREEN if v >= 64000 else K.GREY, 0.42) for v in sal]).arrange(RIGHT, buff=0.22).shift(UP * 0.6)
        lbls = VGroup(*[S.T(f"${v // 1000}K", 15, K.WHITE).next_to(g, DOWN, buff=0.1) for g, v in zip(grads, sal)])
        tagi = K.illus_tag("ILLUSTRATIVE NUMBERS · EXAMPLE FROM THE BOOK").to_corner(DR, buff=0.4)
        with self.say("e2_s7_10") as tr:
            self.play(FadeOut(src), FadeIn(tagi), FadeIn(grads, lag_ratio=0.05), FadeIn(lbls), run_time=0.9)
            respond = [i for i, v in enumerate(sal) if v >= 64000] + [6]
            envs = VGroup(*[envelope(K.GREEN, 0.55).next_to(grads[i], UP, buff=0.1) for i in respond])
            self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.3) for e in envs], lag_ratio=0.15), run_time=1.0)
            mean_true = sal.mean()
            mean_rep = sal[respond].mean()
            box = VGroup(VGroup(S.T("average of replies", 22, K.GREEN), K.num(f"${mean_rep / 1000:.0f}K", 54, K.GREEN)).arrange(DOWN, buff=0.08),
                         VGroup(S.T("true average", 22, K.GREY), K.num(f"${mean_true / 1000:.0f}K", 54, K.WHITE)).arrange(DOWN, buff=0.08)).arrange(RIGHT, buff=1.6).move_to(DOWN * 2.1)
            self.wait(max(0.1, tr.duration * 0.25))
            self.play(FadeIn(box[0], shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(box[1], shift=UP * 0.2), run_time=0.6)
        self.play(FadeOut(VGroup(grads, lbls, envs, box, tagi)), run_time=0.5)

        # ---------------- four out of five dentists (book) ------------------------
        brands = ["Brand A", "Brand B", "Brand C"]
        ticks = [[1, 1, 0], [1, 0, 1], [1, 1, 0], [0, 1, 0], [1, 1, 1]]
        dentists = VGroup()
        for i, tk in enumerate(ticks):
            p = S.person(K.WHITE, 0.5)
            sheet = VGroup(*[VGroup(Square(0.22, stroke_color=K.GREY, stroke_width=2), S.T(b, 14, K.GREY)).arrange(RIGHT, buff=0.1) for b in brands]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            for row, t in zip(sheet, tk):
                if t:
                    row.add(S.check_mark(K.GREEN, 0.18, 4).move_to(row[0]))
            dentists.add(VGroup(p, sheet).arrange(DOWN, buff=0.2))
        dentists.arrange(RIGHT, buff=0.55).scale(1.45).shift(UP * 0.35)
        tally = VGroup(*[VGroup(S.T(b, 20, K.WHITE, weight=BOLD), K.num(f"{sum(t[k] for t in ticks)} of 5", 38, K.CYAN if k == 0 else K.MAGENTA)).arrange(DOWN, buff=0.06)
                         for k, b in enumerate(brands)]).arrange(RIGHT, buff=1.2).move_to(DOWN * 2.3)
        claim = S.H("“4 OUT OF 5 DENTISTS RECOMMEND…”", 44, K.WHITE).to_edge(UP, buff=1.0)
        S.fit(claim)
        with self.say("e2_s7_11") as tr:
            self.play(FadeIn(claim, shift=DOWN * 0.2), FadeIn(dentists, lag_ratio=0.1), run_time=1.0)
            self.wait(max(0.1, tr.duration * 0.3))
            self.play(LaggedStart(*[Indicate(d[1], color=K.GREEN, scale_factor=1.08) for d in dentists], lag_ratio=0.15), run_time=1.0)
            self.play(FadeIn(tally, shift=UP * 0.2), run_time=0.6)
            more = S.pill("MORE THAN ONE BRAND ALLOWED", K.ORANGE, 20).next_to(claim, DOWN, buff=0.25)
            self.play(FadeIn(more, scale=1.2), run_time=0.5)
        self.play(FadeOut(VGroup(dentists, tally, claim, more)), run_time=0.5)
        self.narrated_statement("e2_s7_12", ["WHAT YOU DON'T SEE MAY MATTER", "AS MUCH AS WHAT YOU DO SEE."], [K.WHITE, K.ORANGE], size=58, glow_idx=1, glow_color=K.ORANGE)
        self.end_scene()
