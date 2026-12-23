from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene


def mini_icon(kind, color):
    if kind == "plaus":
        return VGroup(S.T("1,000", 22, K.RED, weight=BOLD), S.T("vs 480 max", 16, K.GREEN)).arrange(DOWN, buff=0.05)
    if kind == "base":
        return VGroup(S.T("3% → 4%", 18, K.WHITE, weight=BOLD), S.T("+1 pt · +33%", 16, color)).arrange(DOWN, buff=0.05)
    if kind == "axis":
        b1 = Rectangle(width=0.3, height=0.2, stroke_width=0, fill_color=K.BLUE, fill_opacity=1)
        b2 = Rectangle(width=0.3, height=0.9, stroke_width=0, fill_color=K.RED, fill_opacity=1)
        bars = VGroup(b1, b2).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
        ax = VGroup(Line(bars.get_corner(DL) + LEFT * 0.1, bars.get_corner(DR) + RIGHT * 0.1, stroke_color=K.GREY), Line(bars.get_corner(DL) + LEFT * 0.1, bars.get_corner(DL) + LEFT * 0.1 + UP * 1.0, stroke_color=K.GREY))
        return VGroup(ax, bars, S.T("34%?", 14, K.RED).next_to(bars, LEFT, buff=0.2).align_to(bars, DOWN))
    if kind == "avg":
        return VGroup(S.T("mean", 16, K.CYAN), S.T("median", 16, K.ORANGE), S.T("mode", 16, K.MAGENTA)).arrange(RIGHT, buff=0.15)
    if kind == "denom":
        return VGroup(S.T("992", 20, K.RED, weight=BOLD), Line(LEFT * 0.4, RIGHT * 0.4, stroke_color=K.WHITE, stroke_width=2), S.T("?", 20, K.CYAN, weight=BOLD)).arrange(DOWN, buff=0.05)
    if kind == "third":
        return VGroup(K.sun(0.15), S.T("→ A, B", 18, K.YELLOW)).arrange(RIGHT, buff=0.15)
    if kind == "sample":
        g = VGroup(*[S.person(K.GREY if i % 3 else K.GREEN, 0.18, eyes=False) for i in range(6)]).arrange(RIGHT, buff=0.06)
        return g
    if kind == "prec":
        return S.T("16.39%", 22, K.PURPLE, weight=BOLD)
    return VGroup()


class E2S8_BetterReader(Ep2Scene):
    MOOD = "hopeful"

    def construct(self):
        self.mood("hopeful")
        with self.say("e2_s8_01") as tr:
            self.tag_chapter("PART 07", "Become a Better Reader of Numbers", K.GREEN, hold=max(0.4, tr.duration * 0.3))
            chk = S.pill("PLAUSIBILITY CHECK", K.GREEN, 30)
            self.play(FadeIn(chk, scale=1.2), run_time=0.6)

        claim = VGroup(S.T("“Our best salesperson made", 30, K.WHITE), K.num("1,000 sales in a day”", 64, K.ORANGE)).arrange(DOWN, buff=0.15).shift(UP * 1.6)
        with self.say("e2_s8_02") as tr:
            self.play(chk.animate.scale(0.6).to_edge(UP, buff=1.0).shift(RIGHT * 4), FadeIn(claim, shift=DOWN * 0.2), run_time=0.9)

        # timeline of one call
        parts = [("dial", 5, K.CYAN), ("ring", 5, K.BLUE), ("pitch", 10, K.PURPLE), ("take details", 40, K.MAGENTA)]
        unit = 0.17
        segs = VGroup()
        x = -5.1
        for name, sec, col in parts:
            r = Rectangle(width=sec * unit, height=0.7, stroke_width=1.5, stroke_color=S.BG, fill_color=col, fill_opacity=0.9).move_to([x, -0.3, 0], aligned_edge=LEFT)
            lab = S.T(f"{name}\n{sec}s", 16, K.WHITE, line_spacing=0.8).next_to(r, DOWN, buff=0.15)
            segs.add(VGroup(r, lab))
            x += sec * unit
        total = S.T("= 60 seconds per sale, at best", 26, K.WHITE, weight=BOLD).next_to(segs, UP, buff=0.25).align_to(segs, RIGHT)
        calc = VGroup(K.num("60", 56, K.CYAN), S.T("per hour ×", 26, K.WHITE), K.num("8", 56, K.CYAN), S.T("hours =", 26, K.WHITE), K.num("480", 72, K.GREEN)).arrange(RIGHT, buff=0.25).move_to(DOWN * 2.4)
        with self.say("e2_s8_03") as tr:
            per = (tr.duration * 0.55) / 4
            for sg in segs:
                self.sfx("tick", -12)
                self.play(GrowFromEdge(sg[0], LEFT), FadeIn(sg[1]), run_time=max(0.35, per))
            self.play(FadeIn(total, shift=LEFT * 0.2), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in calc], lag_ratio=0.2), run_time=max(0.8, tr.get_remaining_duration() - 0.2))
        with self.say("e2_s8_04") as tr:
            st = S.stamp("IMPOSSIBLE", K.RED, 46, angle=-8).move_to(claim[1])
            self.sfx("stamp", -4)
            self.play(claim[1].animate.set_opacity(0.4), FadeIn(st, scale=1.7), run_time=0.5)
            nocalc = S.T("no calculator needed", 24, K.GREEN).next_to(calc, DOWN, buff=0.25)
            self.play(FadeIn(nocalc), run_time=0.5)
        self.play(FadeOut(VGroup(claim, segs, total, calc, st, nocalc, chk)), run_time=0.5)

        # ---------------- the dashboard ------------------------------------------
        qs = [("Is it plausible?", "plaus", K.GREEN), ("Percent or points? What's the baseline?", "base", K.ORANGE),
              ("Where does each axis start? What's plotted?", "axis", K.CYAN), ("Which average? How spread out?", "avg", K.YELLOW),
              ("Count or rate? What's the denominator?", "denom", K.MAGENTA), ("Third factor, or coincidence?", "third", K.PURPLE),
              ("How was the sample collected? Who's missing?", "sample", K.BLUE), ("Precise, or actually accurate?", "prec", K.RED)]
        tiles = VGroup()
        for i, (q, kind, col) in enumerate(qs):
            box = RoundedRectangle(corner_radius=0.14, width=3.25, height=2.55, stroke_color=col, stroke_width=2.5, fill_color=col, fill_opacity=0.06)
            num = S.T(f"{i + 1:02d}", 18, col, weight=BOLD).move_to(box.get_corner(UL) + np.array([0.35, -0.3, 0]))
            txt = S.T(q, 18, K.WHITE, weight=BOLD)
            words = q.split(" ")
            # wrap into two lines
            mid = len(words) // 2 if len(q) > 24 else len(words)
            txt = S.T(" ".join(words[:mid]) + ("\n" + " ".join(words[mid:]) if mid < len(words) else ""), 18, K.WHITE, weight=BOLD, line_spacing=0.8)
            S.fit(txt, 2.9)
            txt.next_to(box.get_top(), DOWN, buff=0.55)
            ic = mini_icon(kind, col)
            S.fit(ic, 2.6, 0.9)
            ic.move_to(box.get_bottom() + UP * 0.65)
            tiles.add(VGroup(box, num, txt, ic))
        tiles.arrange_in_grid(2, 4, buff=(0.22, 0.25)).shift(DOWN * 0.4)
        with self.say("e2_s8_05") as tr:
            outlines = VGroup(*[t[0].copy().set_fill(opacity=0).set_stroke(S.LINE, 1.5) for t in tiles])
            self.play(LaggedStart(*[Create(o) for o in outlines], lag_ratio=0.08), run_time=max(1.0, tr.duration - 0.2))
        for i, t in enumerate(tiles):
            with self.say(f"e2_s8_{6 + i:02d}") as tr:
                self.sfx("pop", -12)
                self.play(ReplacementTransform(outlines[i], t[0]), FadeIn(t[1]), FadeIn(t[2], shift=UP * 0.1), run_time=0.5)
                self.play(FadeIn(t[3], scale=0.6), Indicate(t[0], color=t[0].get_stroke_color(), scale_factor=1.03), run_time=0.6)

        # ---------------- precision vs accuracy -------------------------------------
        with self.say("e2_s8_14") as tr:
            tiles_saved = tiles.copy()
            self.play(FadeOut(tiles, scale=0.8), run_time=0.8)
            big = K.num("16.39%", 130, K.PURPLE).shift(UP * 0.6)
            sub = S.T("of new car sales are electric", 28, K.WHITE).next_to(big, DOWN, buff=0.2)
            self.play(FadeIn(big, scale=0.7), FadeIn(sub), run_time=0.8)
        t1 = K.target(1.25).move_to(LEFT * 2.6 + DOWN * 0.3)
        t2 = K.target(1.25).move_to(RIGHT * 2.6 + DOWN * 0.3)
        rng = np.random.default_rng(9)
        tight = VGroup(*[Dot(t1.get_center() + np.array([0.75, 0.6, 0]) + rng.normal(0, 0.07, 3) * np.array([1, 1, 0]), radius=0.07, color=K.PURPLE) for _ in range(9)])
        spread = VGroup(*[Dot(t2.get_center() + rng.normal(0, 0.35, 3) * np.array([1, 1, 0]), radius=0.07, color=K.GREEN) for _ in range(9)])
        l1 = VGroup(S.T("PRECISE", 26, K.PURPLE, weight=BOLD), S.T("tightly grouped, but off target", 18, S.INK_DIM)).arrange(DOWN, buff=0.08).next_to(t1, DOWN, buff=0.3)
        l2 = VGroup(S.T("ACCURATE", 26, K.GREEN, weight=BOLD), S.T("centered on the truth", 18, S.INK_DIM)).arrange(DOWN, buff=0.08).next_to(t2, DOWN, buff=0.3)
        with self.say("e2_s8_15") as tr:
            self.play(VGroup(big, sub).animate.scale(0.45).to_edge(UP, buff=0.9), run_time=0.7)
            src = S.T("…from a handful of people near one dealership?", 22, K.RED).next_to(VGroup(big, sub), DOWN, buff=0.2)
            self.play(FadeIn(src), run_time=0.5)
            self.play(FadeIn(t1), FadeIn(t2), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(d, scale=2) for d in tight], lag_ratio=0.08), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(d, scale=2) for d in spread], lag_ratio=0.08), run_time=0.9)
            self.play(FadeIn(l1), FadeIn(l2), run_time=0.6)
        self.end_scene()
