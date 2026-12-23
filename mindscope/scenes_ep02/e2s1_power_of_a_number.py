from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene


class E2S1_PowerOfANumber(Ep2Scene):
    MOOD = "drive"

    def construct(self):
        self.mood("drive")
        frame = self.camera.frame

        # ---------------- 97% out of the dark -------------------------------
        big = K.num("97%", 120, K.WHITE)
        with self.say("e2_s1_01") as tr:
            self.sfx("impact", -2)
            self.play(FadeIn(big, scale=0.6), run_time=0.6)
            self.play(big.animate.scale_to_fit_width(12.5), run_time=max(1.5, tr.duration - 1.2), rate_func=rate_functions.ease_in_out_cubic)
            self.play(big.animate.set_color(K.YELLOW), run_time=0.5)

        # ---------------- the convincing chart ---------------------------------
        chart = K.LiveBars([94, 97], ["LAST YEAR", "THIS YEAR"], [K.BLUE, K.ORANGE], lo=93.5, hi=97.5, height=4.6, bar_w=1.8, gap=1.6).place([1.8, -0.3, 0])
        with self.say("e2_s1_02") as tr:
            self.play(big.animate.scale(0.32).to_corner(UL, buff=0.6), run_time=0.9)
            self.play(FadeIn(chart), run_time=0.9)
            self.wait(max(0.2, tr.duration * 0.35))
            note = K.label("axis starts at 93.5%", 22, K.RED).next_to(chart.origin + chart.get_shift(), DOWN, buff=0.9).shift(RIGHT * 1.6)
            self.play(FadeIn(note, shift=UP * 0.15), run_time=0.6)
            chart.freeze()
            self.sfx("glitch", -8)
            self.play(ApplyPointwiseFunction(K.warp_fn(0.28), chart.body), run_time=max(0.8, tr.get_remaining_duration() - 0.1))

        # ---------------- fracture --------------------------------------------
        pieces = K.shatter_pieces(big, 140, seed=3, size=12)
        with self.say("e2_s1_03") as tr:
            self.sfx("shatter", -4)
            self.remove(big)
            self.add(pieces)
            self.play(K.scatter_anim(pieces, seed=5, run_time=1.4), chart.body.animate.stretch(1.25, 1).set_opacity(0), FadeOut(note), run_time=1.4)
            self.remove(pieces)
            words = ["NUMBERS", "DON'T", "HAVE", "TO", "LIE", "TO", "MISLEAD", "YOU."]
            cols = [K.WHITE] * 6 + [K.RED, K.WHITE]
            row1 = VGroup(*[S.H(w, 64, c) for w, c in zip(words[:5], cols[:5])]).arrange(RIGHT, buff=0.35)
            row2 = VGroup(*[S.H(w, 64, c) for w, c in zip(words[5:], cols[5:])]).arrange(RIGHT, buff=0.35)
            block = VGroup(row1, row2).arrange(DOWN, buff=0.35)
            S.fit(block)
            per = max(0.18, (tr.get_remaining_duration() - 0.6) / len(words))
            for w in [*row1, *row2]:
                self.play(FadeIn(w, shift=UP * 0.3, scale=1.3), run_time=per)
            halo = S.glow(row2[1], K.RED, layers=5, spread=0.03, opacity=0.16)
            self.play(FadeIn(halo), run_time=0.4)

        # ---------------- tunnel + title -----------------------------------
        layers = K.tunnel_layers(7, seed=20)
        with self.say("e2_s1_04") as tr:
            self.play(FadeOut(VGroup(block, halo), scale=1.6), run_time=0.5)
            self.sfx("whoosh", -2)
            self.add(*layers)
            self.play(LaggedStart(*[l.animate(rate_func=rate_functions.ease_in_expo).scale(60).set_opacity(0) for l in layers], lag_ratio=0.1),
                      run_time=2.0)
            self.remove(*layers)
            t1 = S.H("HOW NUMBERS LIE", 104, K.WHITE, weight=HEAVY)
            S.fit(t1, S.SAFE_W - 0.4)
            t1[10:].set_color(K.RED)
            sub = S.spaced("THE HIDDEN TRICKS BEHIND STATISTICS", 26, K.CYAN, weight=BOLD)
            logo = S.mindscope_logo(0.32)
            brand = VGroup(logo, S.T("MINDSCOPE · EPISODE 2", 20, S.INK_DIM, weight=BOLD)).arrange(RIGHT, buff=0.25)
            title = VGroup(brand, t1, sub).arrange(DOWN, buff=0.4)
            self.sfx("impact", 0)
            self.play(FadeIn(t1, scale=2.2), run_time=0.35, rate_func=rate_functions.ease_out_expo)
            self.play(frame.animate.scale(0.985), rate_func=there_and_back, run_time=0.2)
            self.play(FadeIn(sub, shift=UP * 0.2), FadeIn(brand, shift=DOWN * 0.2), run_time=0.6)
        self.play(FadeOut(title, shift=UP * 0.3), run_time=0.5)

        # ---------------- scrolling headlines --------------------------------
        ph = S.phone(5.4).shift(LEFT * 3.6)
        heads = [("4 out of 5 experts agree", "4 OUT OF 5", K.CYAN), ("Prices up 300% in a decade", "+300%", K.ORANGE),
                 ("1 in 10 at risk, study says", "1 IN 10", K.MAGENTA), ("Sales hit a record high", "RECORD HIGH", K.YELLOW),
                 ("Crime down 12% this year", "−12%", K.PURPLE), ("97% of users satisfied", "97%", K.GREEN)]
        feed = VGroup()
        for i, (h, _, c) in enumerate(heads):
            card = S.headline_card(h, S.INK, w=2.35, size=15, accent=c)
            feed.add(card)
        feed.remove(feed[5])
        feed.arrange(DOWN, buff=0.12).move_to(ph.screen).align_to(ph.screen.get_top() + DOWN * 1.6, UP)
        clip_top = ph.screen.get_top()[1] - 1.45
        floats = VGroup(*[K.num(n, 40, c) for _, n, c in heads])
        orbit = [np.array([np.cos(a) * 3.0 + 2.2, np.sin(a) * 2.6, 0]) for a in np.linspace(0.6, TAU - 0.2, len(heads))]
        with self.say("e2_s1_05") as tr:
            self.play(FadeIn(ph, shift=UP * 0.3), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in feed[:5]], lag_ratio=0.2), run_time=1.0)
            per = (tr.duration - 1.8) / len(heads)
            for i, f in enumerate(floats):
                f.move_to(feed[min(i, 4)].get_center())
                self.sfx("pop", -12)
                self.play(f.animate.move_to(orbit[i]), feed[min(i, 4)].animate.set_opacity(0.35), run_time=max(0.3, per))

        person = S.person(S.INK_DIM, 1.3).move_to(RIGHT * 2.2 + DOWN * 0.3)
        with self.say("e2_s1_06") as tr:
            self.play(FadeOut(VGroup(ph, feed)), FadeIn(person, shift=UP * 0.2), run_time=0.8)
            solid = VGroup(*[SurroundingRectangle(f, color=K.WHITE, buff=0.12, stroke_width=2) for f in floats])
            self.play(LaggedStart(*[Create(s) for s in solid], lag_ratio=0.12), *[f.animate.set_color(K.WHITE) for f in floats], run_time=max(1.0, tr.duration - 1.2))

        book = S.closed_book(1.3, 1.8, K.CYAN)
        cite = VGroup(S.T("Daniel J. Levitin", 32, K.WHITE, weight=BOLD), S.T("Weaponized Lies · Part One: Evaluating Numbers", 22, S.INK_DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        cit = VGroup(book, cite).arrange(RIGHT, buff=0.45).move_to(UP * 0.0)
        with self.say("e2_s1_07") as tr:
            self.play(FadeOut(VGroup(person, solid, floats), shift=DOWN * 0.3), run_time=0.6)
            self.play(FadeIn(book, shift=RIGHT * 0.3), FadeIn(cite, shift=LEFT * 0.3), run_time=0.9)

        # ---------------- people choose ----------------------------------------
        core = K.num("42%", 110, K.WHITE).shift(DOWN * 0.2)
        choices = [("WHAT TO COUNT", K.CYAN, UL), ("HOW TO COUNT IT", K.ORANGE, UR), ("WHICH NUMBERS TO SHARE", K.MAGENTA, DL), ("WHICH WORDS TO USE", K.PURPLE, DR)]
        chips = VGroup()
        for t, c, d in choices:
            ch = S.pill(t, c, 24)
            ch.move_to(core.get_center() + d * np.array([3.6, 1.9, 0]))
            chips.add(ch)
        hands = VGroup(*[S.person(c, 0.55).next_to(ch, UP if d[1] > 0 else DOWN, buff=0.12) for ch, (_, c, d) in zip(chips, choices)])
        with self.say("e2_s1_08") as tr:
            self.play(cit.animate.scale(0.5).to_corner(UR, buff=0.4).set_opacity(0.55), FadeIn(core, scale=0.7), run_time=0.8)
            per = (tr.duration - 0.8) / 4
            for ch, hd in zip(chips, hands):
                line = DashedLine(ch.get_center(), core.get_center(), stroke_color=ch[0].get_stroke_color(), stroke_width=2, buff=0.9)
                self.play(FadeIn(ch, scale=0.8), FadeIn(hd, shift=UP * 0.1), Create(line), run_time=max(0.4, per * 0.7))
                chips.add(line)

        facts = S.H("STATISTICS ARE NOT FACTS.", 58, K.WHITE)
        interp = S.H("THEY ARE INTERPRETATIONS.", 58, K.ORANGE)
        q = VGroup(facts, interp).arrange(DOWN, buff=0.4)
        S.fit(q)
        with self.say("e2_s1_09") as tr:
            self.play(FadeOut(VGroup(chips, hands, core)), run_time=0.5)
            self.play(FadeIn(facts, shift=UP * 0.2), run_time=0.6)
            strike = Line(facts[-6:].get_left(), facts[-6:].get_right(), stroke_color=K.RED, stroke_width=6)
            self.play(Create(strike), run_time=0.4)
            self.play(FadeIn(interp, shift=UP * 0.2, scale=1.1), run_time=0.7)

        mag = S.magnifier(0.7, K.CYAN)
        yours = S.pill("YOUR INTERPRETATION", K.CYAN, 24)
        theirs = S.pill("THEIR INTERPRETATION", S.INK_DIM, 24)
        pair = VGroup(theirs, yours).arrange(RIGHT, buff=1.2).shift(DOWN * 2.3)
        eq = S.H("≥", 48, K.CYAN).move_to(pair)
        with self.say("e2_s1_10") as tr:
            self.play(VGroup(q, strike).animate.scale(0.7).shift(UP * 1.2), FadeIn(theirs), run_time=0.7)
            self.play(FadeIn(yours, shift=LEFT * 0.2), FadeIn(eq), run_time=0.7)

        # ---------------- zoom into the % -------------------------------------
        pct = K.num("%", 200, K.YELLOW)
        with self.say("e2_s1_11") as tr:
            self.play(FadeOut(VGroup(q, strike, pair, eq, cit)), run_time=0.5)
            self.play(FadeIn(pct, scale=0.5), run_time=0.5)
            self.play(frame.animate.scale(0.12).move_to(pct[0].get_center()), run_time=1.6, rate_func=rate_functions.ease_in_expo)
            self.remove(pct)
            frame.scale(1 / 0.12).move_to(ORIGIN)
            qtext = VGroup(S.H("CAN A NUMBER BE TRUE", 66, K.WHITE), S.H("AND STILL MISLEAD YOU?", 66, K.YELLOW)).arrange(DOWN, buff=0.35)
            S.fit(qtext)
            self.sfx("swell", -6)
            self.play(FadeIn(qtext[0], scale=1.4), run_time=0.5)
            self.play(FadeIn(qtext[1], scale=1.4), run_time=0.5)
        self.play(FadeOut(qtext, scale=0.8), run_time=0.6)
