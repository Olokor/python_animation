"""MindScope E02 · How Numbers Lie — vertical short (1080 x 1920, 9:16).

Composed for vertical viewing: one focal element at a time, large type, and
everything inside the safe zone that YouTube Shorts / TikTok / Reels leave
clear (top ~10% for status + title, bottom ~22% for caption + buttons, right
~12% for the action rail).
"""
from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16

from mindscope import style as S          # noqa: E402
from mindscope import ep02_kit as K       # noqa: E402
from mindscope.ep02_base import Ep2ShortScene   # noqa: E402

# safe zone (scene units; frame is 9 x 16 centred on the origin)
SAFE_L, SAFE_R, SAFE_T, SAFE_B = -4.0, 3.3, 6.3, -4.4
C = np.array([(SAFE_L + SAFE_R) / 2, (SAFE_T + SAFE_B) / 2, 0])   # optical centre of the safe zone
SW = SAFE_R - SAFE_L


def fitw(m, w=SW - 0.3):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def at(x=0.0, y=0.0):
    return C + np.array([x, y, 0])


class E2Short_HowNumbersLie(Ep2ShortScene):
    MOOD = "drive"

    def trick(self, n, title, color):
        """Kinetic 'TRICK n' card that settles into a header at the top of the safe zone."""
        self.sfx("whoosh", -6)
        num = K.num(str(n), 260, color)
        lab = S.spaced("TRICK", 30, K.WHITE, weight=BOLD)
        ttl = fitw(S.H(title, 70, K.WHITE))
        card = VGroup(lab, num, ttl).arrange(DOWN, buff=0.25).move_to(C)
        self.play(FadeIn(num, scale=2.0), FadeIn(lab, shift=DOWN * 0.3), FadeIn(ttl, shift=UP * 0.3), run_time=0.5, rate_func=rate_functions.ease_out_expo)
        head = VGroup(S.T(f"TRICK {n}", 26, color, weight=BOLD), S.T(title, 34, K.WHITE, weight=BOLD)).arrange(DOWN, buff=0.08)
        fitw(head)
        head.move_to([C[0], SAFE_T - 0.55, 0])
        self.play(ReplacementTransform(VGroup(lab, num, ttl), head), run_time=0.45)
        return head

    def construct(self):
        self.mood("drive")
        frame = self.camera.frame

        # ---------------- hook ----------------------------------------------
        big = K.num("97%", 200, K.YELLOW).move_to(C)
        fitw(big, SW)
        with self.say("sh_01") as tr:
            self.sfx("impact", -2)
            self.play(FadeIn(big, scale=0.3), run_time=0.5, rate_func=rate_functions.ease_out_back)
            agree = S.T("of people agree", 40, K.WHITE).next_to(big, DOWN, buff=0.3)
            self.play(FadeIn(agree, shift=UP * 0.2), big.animate.scale(1.05), run_time=max(0.8, tr.duration - 0.7))
        ok = VGroup(S.check_mark(K.GREEN, 0.6, 9), S.T("TECHNICALLY\nCORRECT", 48, K.GREEN, weight=HEAVY, line_spacing=0.8)).arrange(RIGHT, buff=0.35)
        bad = VGroup(S.cross_mark(K.RED, 0.55, 9), S.T("DESIGNED\nTO MISLEAD", 48, K.RED, weight=HEAVY, line_spacing=0.8)).arrange(RIGHT, buff=0.35)
        with self.say("sh_02") as tr:
            self.play(VGroup(big, agree).animate.scale(0.55).move_to(at(0, 3.6)), run_time=0.6)
            ok.move_to(at(0, 0.6)); bad.move_to(at(0, -1.9))
            self.play(FadeIn(ok, shift=RIGHT * 0.4), run_time=0.6)
            self.wait(max(0.1, tr.duration * 0.35))
            self.sfx("glitch", -8)
            self.play(FadeIn(bad, shift=LEFT * 0.4), run_time=0.6)

        rows = VGroup(*[S.pill(t, c, 34) for t, c in [("WHAT TO COUNT", K.CYAN), ("HOW TO COUNT IT", K.ORANGE), ("WHICH NUMBERS TO SHOW", K.MAGENTA)]]).arrange(DOWN, buff=0.45)
        fitw(rows)
        who = S.H("PEOPLE CHOOSE", 66, K.WHITE)
        stack = VGroup(who, rows).arrange(DOWN, buff=0.7).move_to(C)
        with self.say("sh_03") as tr:
            pieces = K.shatter_pieces(big, 90, seed=2, size=18)
            self.remove(big)
            self.add(pieces)
            self.play(K.scatter_anim(pieces, seed=3, run_time=1.0), FadeOut(VGroup(agree, ok, bad)), run_time=1.0)
            self.remove(pieces)
            self.play(FadeIn(who, scale=1.3), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.3) for r in rows], lag_ratio=0.35), run_time=max(1.0, tr.get_remaining_duration() - 0.2))
        self.play(FadeOut(stack, shift=UP * 0.5), run_time=0.4)

        # ---------------- trick 1: percentages -----------------------------------
        with self.say("sh_04") as tr:
            h1 = self.trick(1, "THE PERCENTAGE", K.ORANGE)
        p100 = K.num("+100%", 170, K.RED).move_to(at(0, 2.2))
        fitw(p100)
        cl = S.T("complaints", 40, K.WHITE).next_to(p100, DOWN, buff=0.2)
        with self.say("sh_05") as tr:
            self.sfx("impact", -6)
            self.play(FadeIn(p100, scale=0.4), FadeIn(cl), run_time=0.6, rate_func=rate_functions.ease_out_back)
            self.wait(max(0.1, tr.duration * 0.35))
            one = VGroup(K.num("1", 150, K.CYAN), S.T("→", 90, K.WHITE), K.num("2", 150, K.CYAN)).arrange(RIGHT, buff=0.5).move_to(at(0, -2.0))
            self.play(p100.animate.set_opacity(0.3), FadeIn(one[0], shift=UP * 0.3), run_time=0.5)
            self.play(FadeIn(one[1]), FadeIn(one[2], shift=LEFT * 0.3), run_time=0.5)
        self.play(FadeOut(VGroup(p100, cl, one)), run_time=0.35)

        sc = 0.0062
        base_y = at(0, -3.6)[1]
        xs = [-2.4, -0.35, 1.7]
        b1 = K.money_bar(1000, sc, K.GREEN, 1.4).move_to([C[0] + xs[0], base_y, 0], aligned_edge=DOWN)
        b2 = K.money_bar(500, sc, K.GREEN, 1.4).move_to([C[0] + xs[1], base_y, 0], aligned_edge=DOWN)
        b3 = K.money_bar(750, sc, K.GREEN, 1.4).move_to([C[0] + xs[2], base_y, 0], aligned_edge=DOWN)
        top3 = Rectangle(width=1.4, height=250 * sc, stroke_width=0, fill_color=K.ORANGE, fill_opacity=1).next_to(K.money_bar(500, sc, K.GREEN, 1.4).move_to(b3, aligned_edge=DOWN), UP, buff=0)
        ref = DashedLine([C[0] - 3.3, base_y + 1000 * sc, 0], [C[0] + 3.0, base_y + 1000 * sc, 0], stroke_color=S.INK_DIM, stroke_width=3)
        labs = VGroup(*[K.num(t, 46, K.WHITE).next_to(b, UP, buff=0.15) for t, b in zip(["$1,000", "$500", "$750"], [b1, b2, b3])])
        ops = VGroup(S.T("−50%", 44, K.RED, weight=BOLD), S.T("+50%", 44, K.GREEN, weight=BOLD))
        ops[0].next_to(b2, DOWN, buff=0.25)
        ops[1].next_to(b3, DOWN, buff=0.25)
        start_l = S.T("start", 40, S.INK_DIM, weight=BOLD).next_to(b1, DOWN, buff=0.25)
        with self.say("sh_06") as tr:
            self.play(GrowFromEdge(b1, DOWN), FadeIn(labs[0]), FadeIn(start_l), Create(ref), run_time=0.7)
            self.play(FadeIn(ops[0], scale=1.4), GrowFromEdge(b2, DOWN), FadeIn(labs[1]), run_time=0.8)
            self.wait(max(0.1, tr.duration * 0.25))
            self.play(FadeIn(ops[1], scale=1.4), GrowFromEdge(b3, DOWN), run_time=0.8)
            self.play(FadeIn(labs[2]), b3.animate.set_fill(K.GREEN), run_time=0.4)
            short_by = S.T("$250 short", 36, K.RED, weight=BOLD).next_to(ref, DOWN, buff=0.12).align_to(b3, RIGHT)
            labs[2].next_to(b3, UP, buff=0.1)
            self.play(FadeIn(short_by, shift=DOWN * 0.2), run_time=0.5)
        with self.say("sh_07") as tr:
            self.play(FadeOut(VGroup(b1, b2, b3, ref, labs, ops, short_by, start_l)), run_time=0.4)
            msg = VGroup(S.H("NO BASELINE", 76, K.ORANGE), S.H("NO MEANING", 76, K.WHITE)).arrange(DOWN, buff=0.3).move_to(C)
            fitw(msg)
            self.play(FadeIn(msg[0], scale=1.4), run_time=0.4)
            self.play(FadeIn(msg[1], scale=1.4), run_time=0.4)
        self.play(FadeOut(VGroup(msg, h1)), run_time=0.35)

        # ---------------- trick 2: the chart ----------------------------------------
        with self.say("sh_08") as tr:
            h2 = self.trick(2, "THE CHART", K.CYAN)
        bars = K.LiveBars([35.0, 39.6], ["TODAY", "IF IT EXPIRES"], [K.BLUE, K.RED], lo=34.0, hi=40.0, height=6.4, bar_w=1.9, gap=1.0, ticks=4).place(at(0.35, -0.6))
        ratio = always_redraw(lambda: K.num(f"{(39.6 - bars.lo.get_value()) / (35 - bars.lo.get_value()):.1f}× taller", 64,
                                            K.RED if bars.lo.get_value() > 20 else K.GREEN).move_to(at(0, 3.7)))
        with self.say("sh_09") as tr:
            self.play(FadeIn(bars), run_time=0.8)
            self.wait(max(0.1, tr.duration * 0.4))
            self.play(FadeIn(ratio, scale=1.3), run_time=0.5)
        with self.say("sh_10") as tr:
            self.sfx("swell", -8)
            self.play(bars.lo.animate.set_value(0), run_time=max(1.6, tr.duration * 0.6), rate_func=rate_functions.ease_in_out_cubic)
        bars.freeze(); ratio.clear_updaters()
        with self.say("sh_11") as tr:
            self.play(FadeOut(VGroup(bars, ratio)), run_time=0.35)
            chk = VGroup(S.H("CHECK WHERE", 76, K.WHITE), S.H("THE AXIS BEGINS", 76, K.CYAN)).arrange(DOWN, buff=0.3).move_to(C)
            fitw(chk)
            self.play(FadeIn(chk, scale=1.2), run_time=0.5)
        self.play(FadeOut(VGroup(chk, h2)), run_time=0.35)

        # ---------------- trick 3: the average --------------------------------------
        with self.say("sh_12") as tr:
            h3 = self.trick(3, "THE AVERAGE", K.YELLOW)
        worth = [96, 97, 99, 100, -500, 101, 101, 101, 104]
        ppl = VGroup()
        for v in worth:
            p = S.person(K.CYAN if v > 0 else K.RED, 1.0)
            t = S.T(f"${v}K" if v > 0 else "−$500K", 30, K.WHITE if v > 0 else K.RED, weight=BOLD).next_to(p, DOWN, buff=0.15)
            ppl.add(VGroup(p, t))
        ppl.arrange_in_grid(3, 3, buff=(0.75, 0.45)).scale(0.78).move_to(at(0, 1.05))
        with self.say("sh_13") as tr:
            self.play(LaggedStart(*[FadeIn(p, scale=0.6) for k, p in enumerate(ppl) if k != 4], lag_ratio=0.08), run_time=1.0)
            self.wait(max(0.1, tr.duration * 0.4))
            self.sfx("low_hit", -8)
            self.play(FadeIn(ppl[4], scale=1.6), Flash(ppl[4][0], color=K.RED, line_length=0.4), run_time=0.6)
        mean = VGroup(S.T("MEAN", 34, K.CYAN, weight=BOLD), K.num("$33,222", 104, K.CYAN)).arrange(DOWN, buff=0.1).move_to(at(0, -3.2))
        fitw(mean)
        with self.say("sh_14") as tr:
            self.play(FadeIn(mean, shift=UP * 0.3), run_time=0.6)
            nob = S.T("describes nobody", 36, K.RED, weight=BOLD).next_to(mean, DOWN, buff=0.15)
            self.wait(max(0.1, tr.duration * 0.35))
            self.play(FadeIn(nob), run_time=0.4)
        med = VGroup(S.T("MEDIAN", 34, K.ORANGE, weight=BOLD), K.num("$100,000", 104, K.ORANGE)).arrange(DOWN, buff=0.1).move_to(mean)
        fitw(med)
        with self.say("sh_15") as tr:
            mid = SurroundingRectangle(ppl[3], color=K.ORANGE, buff=0.12, corner_radius=0.1)
            self.play(FadeOut(VGroup(mean, nob), shift=UP * 0.2), FadeIn(med, shift=UP * 0.2), run_time=0.6)
            self.play(Create(mid), run_time=0.5)
        self.play(FadeOut(VGroup(ppl, med, mid, h3)), run_time=0.35)

        # ---------------- trick 4: the denominator --------------------------------
        with self.say("sh_16") as tr:
            h4 = self.trick(4, "THE MISSING DENOMINATOR", K.MAGENTA)
        plane = K.plane_icon(K.WHITE, 1.3).move_to(at(0, 3.0))
        d992 = VGroup(K.num("992", 180, K.RED), S.T("plane crash deaths in 2014", 34, K.WHITE)).arrange(DOWN, buff=0.15).move_to(at(0, -0.2))
        fitw(d992)
        with self.say("sh_17") as tr:
            self.play(FadeIn(plane, shift=RIGHT * 0.8), run_time=0.6)
            self.sfx("count", -10)
            self.play(FadeIn(d992, scale=0.6), run_time=0.6)
        grey = K.dot_grid_image(90, 56, K.ASSETS / "ep02" / "grey_field_portrait.png", dot_px=8, gap_px=6, color=(70, 82, 104))
        grey.scale_to_fit_height(8.6).move_to(at(0, -0.9))
        red = K.dot_grid_image(31, 32, K.ASSETS / "ep02" / "red_992.png", dot_px=10, gap_px=6, color=(255, 77, 97)).scale_to_fit_height(3.0).move_to(at(0, -0.2))
        with self.say("sh_18") as tr:
            self.play(FadeOut(d992), FadeIn(red), plane.animate.set_opacity(0), run_time=0.5)
            self.add(grey, red)
            grey.set_opacity(0)
            self.play(grey.animate.set_opacity(1), red.animate.scale(0.05).move_to(at(1.1, 1.2)), run_time=max(1.4, tr.duration * 0.5), rate_func=rate_functions.ease_in_out_cubic)
            cr = VGroup(S.H("COUNT ≠ RATE", 70, K.WHITE)).move_to(at(0, 3.3))
            fitw(cr)
            bg = BackgroundRectangle(cr, color=S.BG, fill_opacity=0.85, buff=0.25)
            self.play(FadeIn(bg), FadeIn(cr, scale=1.2), run_time=0.5)
        self.play(FadeOut(Group(grey, red, bg, cr, plane, h4)), run_time=0.35)

        # ---------------- trick 5: moving together -----------------------------------
        h5 = None
        with self.say("sh_18b") as tr:
            h5 = self.trick(5, "MOVING TOGETHER", K.PURPLE)
            ax = Axes(x_range=[0, 12, 1], y_range=[0, 1, 0.25], x_length=6.6, y_length=4.4, tips=False,
                      axis_config={"stroke_color": K.GREY, "stroke_width": 3, "include_ticks": False}).move_to(at(0, -1.4))
            f = lambda x: 0.15 + 0.7 * np.sin(np.pi * x / 12) ** 2
            l1 = ax.plot(f, x_range=[0, 12], color=K.ORANGE, stroke_width=7)
            l2 = ax.plot(lambda x: f(x) * 0.9 + 0.05, x_range=[0, 12], color=K.CYAN, stroke_width=7)
            leg = VGroup(S.T("ice cream", 32, K.ORANGE, weight=BOLD), S.T("shorts", 32, K.CYAN, weight=BOLD)).arrange(RIGHT, buff=0.8).next_to(ax, DOWN, buff=0.35)
            self.play(Create(ax), FadeIn(leg), run_time=0.5)
            self.play(Create(l1), Create(l2), run_time=1.4, rate_func=linear)
            sn = K.sun(0.55).move_to(at(0, 2.5))
            st = S.T("SUMMER HEAT", 40, K.YELLOW, weight=BOLD).next_to(sn, DOWN, buff=0.25)
            self.wait(max(0.1, tr.get_remaining_duration() - 1.4))
            self.sfx("shimmer", -10)
            self.play(GrowFromCenter(sn), FadeIn(st), run_time=0.8)
        self.play(FadeOut(VGroup(ax, l1, l2, leg, sn, st, h5)), run_time=0.35)

        # ---------------- the questions -------------------------------------------
        qs = VGroup(*[S.H(t, 58, c) for t, c in [("COMPARED WITH WHAT?", K.CYAN), ("OUT OF HOW MANY?", K.MAGENTA), ("WHICH AVERAGE?", K.YELLOW), ("WHO WAS ASKED?", K.ORANGE)]]).arrange(DOWN, buff=0.6)
        fitw(qs)
        qs.move_to(at(0, 0.2))
        with self.say("sh_19") as tr:
            ask = S.T("before you share a number, ask:", 34, K.WHITE).next_to(qs, UP, buff=0.7)
            self.play(FadeIn(ask), run_time=0.4)
            per = (tr.duration - 0.6) / 4
            for q in qs:
                self.sfx("pop", -10)
                self.play(FadeIn(q, shift=UP * 0.3, scale=1.15), run_time=min(0.5, per * 0.6))
                self.wait(max(0.05, per - 0.5))
        self.play(FadeOut(VGroup(qs, ask)), run_time=0.35)

        # ---------------- the reveal ------------------------------------------------
        grid = K.dot_grid_image(50, 40, K.ASSETS / "ep02" / "invited_2000_portrait.png", dot_px=12, gap_px=6, color=(64, 74, 96))
        grid.scale_to_fit_width(SW - 0.6).move_to(at(0, -0.2))
        rng = np.random.default_rng(5)
        cw, ch = grid.width / 40, grid.height / 50
        idx = rng.choice(2000, 34, replace=False)
        rep = VGroup(*[Dot(grid.get_corner(UL) + np.array([((k % 40) + 0.5) * cw, -((k // 40) + 0.5) * ch, 0]), radius=cw * 0.42,
                           color=K.CYAN if i < 33 else K.RED) for i, k in enumerate(idx)])
        with self.say("sh_20") as tr:
            top97 = K.num("97%", 120, K.YELLOW).move_to(at(0, 4.9))
            self.play(FadeIn(top97, scale=0.6), FadeIn(grid), run_time=0.7)
            l2000 = S.T("2,000 invited", 40, K.WHITE, weight=BOLD).next_to(grid, DOWN, buff=0.25)
            self.play(FadeIn(l2000), run_time=0.4)
            self.play(grid.animate.set_opacity(0.3), LaggedStart(*[FadeIn(d, scale=2.5) for d in rep], lag_ratio=0.02), run_time=1.2)
            l34 = S.T("34 replied · 33 agreed", 40, K.CYAN, weight=BOLD).move_to(l2000)
            self.play(ReplacementTransform(l2000, l34), run_time=0.5)
        with self.say("sh_21") as tr:
            self.play(FadeOut(Group(grid, rep, l34)), top97.animate.move_to(at(0, 2.8)), run_time=0.5)
            tag = K.illus_tag("ILLUSTRATIVE EXAMPLE").next_to(top97, UP, buff=0.4)
            self.play(FadeIn(tag), run_time=0.3)
            nf = VGroup(S.H("NOT FALSE.", 80, K.WHITE), S.H("HIDING THE", 80, K.RED), S.H("CONTEXT.", 80, K.RED)).arrange(DOWN, buff=0.25).move_to(at(0, -1.2))
            fitw(nf)
            self.wait(max(0.1, tr.duration * 0.45))
            self.play(FadeIn(nf[0], scale=1.3), run_time=0.4)
            self.play(FadeIn(nf[1:], scale=1.3), run_time=0.5)
        with self.say("sh_22") as tr:
            self.play(FadeOut(VGroup(top97, tag, nf)), run_time=0.35)
            book = S.closed_book(2.2, 3.0, K.CYAN).move_to(at(0, 1.3))
            cite = VGroup(S.T("Daniel J. Levitin", 44, K.WHITE, weight=BOLD), S.T("Weaponized Lies", 36, K.CYAN, slant=ITALIC)).arrange(DOWN, buff=0.15).next_to(book, DOWN, buff=0.5)
            self.play(FadeIn(book, shift=UP * 0.3), FadeIn(cite), run_time=0.8)
        with self.say("sh_23") as tr:
            self.play(FadeOut(VGroup(book, cite)), run_time=0.35)
            q1 = fitw(VGroup(S.H("DON'T JUST ASK", 64, S.INK_DIM), S.H("IF IT'S CORRECT.", 64, K.WHITE)).arrange(DOWN, buff=0.2))
            q2 = fitw(VGroup(S.H("ASK WHAT STORY", 64, K.CYAN), S.H("IT'S TELLING", 64, K.CYAN)).arrange(DOWN, buff=0.2))
            q3 = fitw(VGroup(S.H("AND WHAT STORY", 64, K.ORANGE), S.H("IT MIGHT BE HIDING.", 64, K.ORANGE)).arrange(DOWN, buff=0.2))
            col = VGroup(q1, q2, q3).arrange(DOWN, buff=0.75).move_to(C)
            per = (tr.duration - 0.4) / 3
            for q in col:
                self.play(FadeIn(q, shift=UP * 0.3), run_time=min(0.6, per * 0.4))
                self.wait(max(0.05, per - 0.6))
        with self.say("sh_24") as tr:
            self.play(FadeOut(col, shift=UP * 0.3), run_time=0.4)
            logo = S.mindscope_logo(1.3).move_to(at(0, 2.2))
            word = fitw(S.H("MINDSCOPE", 100, K.WHITE, weight=HEAVY)).next_to(logo, DOWN, buff=0.5)
            follow = VGroup(RoundedRectangle(corner_radius=0.4, width=4.2, height=1.0, stroke_width=0, fill_color="#E62E3F", fill_opacity=1),
                            S.T("FOLLOW", 40, WHITE, weight=BOLD))
            follow[1].move_to(follow[0])
            follow.next_to(word, DOWN, buff=0.7)
            self.sfx("impact", -6)
            self.play(Create(logo[0]), GrowFromCenter(logo[2]), FadeIn(word, shift=UP * 0.2), run_time=0.7)
            self.play(Create(logo[1]), FadeIn(logo[3]), Create(logo[4]), FadeIn(follow, scale=0.8), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(VGroup(logo, word, follow)), run_time=0.6)
