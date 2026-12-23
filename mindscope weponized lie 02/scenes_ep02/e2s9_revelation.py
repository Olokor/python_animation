from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene


class E2S9_Revelation(Ep2Scene):
    MOOD = "resolve"

    def construct(self):
        self.mood("resolve")
        frame = self.camera.frame
        big = K.num("97%", 200, K.YELLOW)
        cap = S.T("of people agree", 34, K.WHITE).next_to(big, DOWN, buff=0.2)
        with self.say("e2_s9_01") as tr:
            self.sfx("impact", -4)
            self.play(FadeIn(big, scale=0.5), run_time=0.7)
            self.play(FadeIn(cap, shift=UP * 0.2), run_time=0.6)

        # build the full picture: 2,000 invited (40 x 50 grid)
        rows, cols = 40, 50
        grid = K.dot_grid_image(rows, cols, K.ASSETS / "ep02" / "invited_2000.png", dot_px=12, gap_px=6, color=(64, 74, 96))
        grid.scale_to_fit_height(6.2).move_to(LEFT * 2.2 + DOWN * 0.35)
        cell_w = grid.width / cols
        cell_h = grid.height / rows
        rng = np.random.default_rng(97)
        idx = rng.choice(rows * cols, 34, replace=False)

        def pos(k):
            r, c = divmod(int(k), cols)
            return grid.get_corner(UL) + np.array([(c + 0.5) * cell_w, -(r + 0.5) * cell_h, 0])
        replies = VGroup(*[Dot(pos(k), radius=cell_w * 0.42, color=K.CYAN if i < 33 else K.RED) for i, k in enumerate(idx)])
        tag = K.illus_tag("ILLUSTRATIVE POLL").to_corner(DR, buff=0.4)
        with self.say("e2_s9_02") as tr:
            self.play(FadeIn(tag), VGroup(big, cap).animate.scale(0.42).move_to([4.6, 2.75, 0]), run_time=0.9)
            self.add(replies)
            replies.set_opacity(0)
            self.play(replies.animate.set_opacity(1), run_time=0.6)
        inv = VGroup(K.num("2,000", 64, K.WHITE), S.T("invited", 24, S.INK_DIM), S.T("from the brand's own newsletter", 20, K.ORANGE)).arrange(DOWN, buff=0.08)
        inv.move_to([4.6, 0.75, 0])
        with self.say("e2_s9_03") as tr:
            self.add(grid, replies)
            grid.set_opacity(0)
            self.sfx("swell", -8)
            self.play(grid.animate.set_opacity(1), FadeIn(inv, shift=LEFT * 0.2), run_time=max(1.2, tr.duration * 0.6))
        rep = VGroup(K.num("34", 54, K.CYAN), S.T("replied", 22, S.INK_DIM), K.num("33", 54, K.CYAN), S.T("agreed", 22, S.INK_DIM)).arrange(RIGHT, buff=0.18).move_to([4.6, -0.75, 0])
        with self.say("e2_s9_04") as tr:
            self.play(grid.animate.set_opacity(0.35), LaggedStart(*[Indicate(d, scale_factor=1.8, color=d.get_color()) for d in replies], lag_ratio=0.02), run_time=1.2)
            self.play(FadeIn(rep[:2], shift=UP * 0.15), run_time=0.5)
            self.play(FadeIn(rep[2:], shift=UP * 0.15), run_time=0.5)
        with self.say("e2_s9_05") as tr:
            eq = VGroup(S.T("33 out of 34 =", 26, K.WHITE, weight=BOLD), K.num("97%", 40, K.YELLOW)).arrange(RIGHT, buff=0.2).move_to([4.6, 1.9, 0])
            self.play(FadeIn(eq, shift=DOWN * 0.15), run_time=0.7)
            self.wait(max(0.1, tr.duration * 0.35))
            miss = VGroup(K.num("1,966", 48, K.RED), S.T("never answered", 22, K.RED)).arrange(RIGHT, buff=0.18).move_to([4.6, -1.75, 0])
            self.play(FadeIn(miss, shift=UP * 0.15), run_time=0.6)
        self.play(FadeOut(Group(grid, replies, inv, rep, eq, miss, tag, big, cap)), run_time=0.7)

        # ---------------- closing words ---------------------------------------
        l1 = VGroup(S.H("Numbers are powerful.", 56, K.WHITE))
        uses = VGroup(S.pill("MEASURE THE WORLD", K.CYAN, 22), S.pill("DISCOVER PATTERNS", K.MAGENTA, 22), S.pill("MAKE BETTER DECISIONS", K.GREEN, 22)).arrange(RIGHT, buff=0.35)
        l2 = S.H("But they are not a substitute for thinking.", 46, K.ORANGE)
        S.fit(l2)
        stack = VGroup(l1, uses, l2).arrange(DOWN, buff=0.55)
        with self.say("e2_s9_06") as tr:
            self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(u, scale=0.8) for u in uses], lag_ratio=0.4), run_time=1.5)
            self.wait(max(0.1, tr.get_remaining_duration() - 2.4))
            self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.7)
        with self.say("e2_s9_07") as tr:
            self.play(FadeOut(stack, shift=UP * 0.4), run_time=0.6)
            num = K.num("97%", 160, K.YELLOW)
            self.play(FadeIn(num, scale=0.8), run_time=0.5)
            mag = S.magnifier(1.2, K.CYAN).move_to(num.get_right() + RIGHT * 0.6)
            self.play(FadeIn(mag), run_time=0.4)
            self.play(mag.animate.move_to(num.get_left() + LEFT * 0.2), run_time=1.2)
            ev = VGroup(*[S.doc_icon(0.55, K.CYAN, check=(i % 2 == 0)) for i in range(5)]).arrange(RIGHT, buff=0.4).next_to(num, DOWN, buff=0.6)
            self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.3) for e in ev], lag_ratio=0.15), num.animate.set_opacity(0.35), run_time=1.0)
        self.play(FadeOut(VGroup(num, mag, ev)), run_time=0.5)
        final = self.narrated_statement("e2_s9_08", ["DON'T JUST READ THE NUMBERS.", "UNDERSTAND THEM."], [K.WHITE, K.YELLOW], size=66, glow_idx=1, glow_color=K.YELLOW, keep=True)
        self.play(FadeOut(final, scale=0.9), run_time=0.5)

        logo = S.mindscope_logo(1.15).shift(UP * 1.0)
        word = S.H("MINDSCOPE", 84, K.WHITE, weight=HEAVY).next_to(logo, DOWN, buff=0.45)
        tagl = S.spaced("EXPLORE IDEAS. UNDERSTAND THE WORLD.", 24, K.CYAN, weight=BOLD).next_to(word, DOWN, buff=0.3)
        with self.say("e2_s9_09") as tr:
            self.sfx("impact", -4)
            self.play(Create(logo[0]), GrowFromCenter(logo[2]), run_time=0.8)
            self.play(Create(logo[1]), FadeIn(logo[3]), Create(logo[4]), FadeIn(word, shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(tagl, shift=UP * 0.15), run_time=0.6)
        grp = VGroup(logo, word, tagl)
        btn = VGroup(RoundedRectangle(corner_radius=0.32, width=3.6, height=0.8, stroke_width=0, fill_color="#E62E3F", fill_opacity=1),
                     S.T("SUBSCRIBE", 28, WHITE, weight=BOLD))
        btn[1].move_to(btn[0])
        nxt = VGroup(S.T("NEXT EPISODE", 18, K.ORANGE, weight=BOLD), S.T("How arguments can manipulate us", 24, K.WHITE, weight=BOLD)).arrange(DOWN, buff=0.08)
        nbox = SurroundingRectangle(nxt, color=K.ORANGE, buff=0.22, corner_radius=0.12)
        row = VGroup(btn, VGroup(nbox, nxt)).arrange(RIGHT, buff=0.8)
        with self.say("e2_s9_10") as tr:
            self.play(grp.animate.scale(0.7).shift(UP * 0.9), run_time=0.7)
            row.next_to(grp, DOWN, buff=0.7)
            self.play(FadeIn(btn, scale=0.9), run_time=0.5)
            cursor = Polygon([0, 0, 0], [0, -0.55, 0], [0.14, -0.42, 0], [0.26, -0.66, 0], [0.34, -0.62, 0], [0.22, -0.38, 0], [0.4, -0.38, 0],
                             stroke_color=BLACK, stroke_width=2, fill_color=WHITE, fill_opacity=1).move_to(btn.get_center() + RIGHT * 2.5 + DOWN * 1.4)
            self.play(FadeIn(cursor), cursor.animate.move_to(btn.get_center() + RIGHT * 0.25 + DOWN * 0.25), run_time=0.8)
            self.sfx("click", -4)
            done = VGroup(RoundedRectangle(corner_radius=0.32, width=3.6, height=0.8, stroke_width=0, fill_color="#2A3146", fill_opacity=1),
                          S.T("SUBSCRIBED", 28, S.INK_DIM, weight=BOLD)).move_to(btn)
            done[1].move_to(done[0])
            self.play(Transform(btn, done), run_time=0.4)
            self.play(FadeOut(cursor), FadeIn(VGroup(nbox, nxt), shift=LEFT * 0.2), run_time=0.7)
        self.wait(1.2)
        self.play(FadeOut(VGroup(grp, btn, nbox, nxt)), run_time=1.2)
        self.wait(0.8)
