"""Chapter 1: The question nobody asks about money (cold open)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403


class Chapter01(DocScene):
    chapter_number = 1
    chapter_title = "THE QUESTION NOBODY ASKS"

    def construct(self):
        bill = self.cold_open()
        self.particle_burst(bill)
        self.the_question()

    # ------------------------------------------------------------------ 1.1
    def cold_open(self):
        frame = self.camera.frame
        frame.scale(0.9)
        self.wait(1.5)  # deliberate darkness

        bill = P.dollar_bill(5.0)
        glow = VGroup(*[Ellipse(width=6.5 + i, height=3.4 + i * 0.6, fill_color=GOLD, fill_opacity=0.05,
                                stroke_width=0) for i in range(4)])
        bill.set_opacity(0.2)

        with self.voiceover(text="Look at this. A rectangle of paper. Cotton and linen, a little ink.") as tr:
            b = Beats(tr)
            self.sfx("riser", gain=-18)
            self.play(FadeIn(glow), FadeIn(bill), run_time=b(0.35))
            self.play(bill.animate.set_opacity(1), run_time=b(0.35))
            self.drift(tr, 0.97)

        tag = P.price_tag("≈ 3¢", color=RED, text_color=WHITE)
        string = Line(bill.get_corner(UR) + LEFT * 0.4, bill.get_corner(UR) + LEFT * 0.4 + UP * 0.6, color=GREY, stroke_width=2)
        tag.next_to(string, UP, buff=0)
        with self.voiceover(text="It costs a few cents to make.") as tr:
            b = Beats(tr)
            self.play_sfx("pop", Create(string), FadeIn(tag, shift=DOWN * 0.4), run_time=b(0.35))
            self.play(Rotate(VGroup(string, tag), angle=0.25, about_point=string.get_start(), rate_func=there_and_back),
                      run_time=b(0.5))

        # The chase: wind lifts the bill, a stranger runs after it
        runner = C.silhouette(0.9, GREY).move_to(LEFT * 9 + DOWN * 1.8)
        gusts = VGroup(*[ArcBetweenPoints(LEFT * 6 + UP * y, LEFT * 1 + UP * (y + 0.4), angle=-0.6, color=WHITE,
                                          stroke_width=3, stroke_opacity=0.5) for y in (-0.5, 0.2, 0.9)])
        path = VMobject().set_points_smoothly([ORIGIN, RIGHT * 2 + UP * 1.2, RIGHT * 4 + DOWN * 0.3, RIGHT * 5.5 + UP * 0.6])
        with self.voiceover(text="And yet, if you dropped it on the street, a stranger would chase it down the block.") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(tag, string)), bill.animate.scale(0.5).shift(DOWN * 0.3), FadeOut(glow), run_time=b(0.2))
            self.sfx("whoosh")
            self.play(LaggedStart(*[Create(g) for g in gusts], lag_ratio=0.2), run_time=b(0.15))
            self.add(runner)
            base = bill.copy()

            def flutter(m, a):  # follow the path while tumbling one full turn
                m.become(base.copy().rotate(2 * PI * smooth(a) + 0.3 * np.sin(a * 9))
                         .move_to(path.point_from_proportion(smooth(a))))

            self.play(UpdateFromAlphaFunc(bill, flutter),
                      runner.walk_to(RIGHT * 2.5 + DOWN * 1.8),
                      FadeOut(gusts), run_time=b(0.55))
            bill.become(base.copy().move_to(path.point_from_proportion(1)))

        with self.voiceover(text="Why?") as tr:
            b = Beats(tr)
            self.play_sfx("impact", FadeOut(runner), bill.animate.move_to(ORIGIN).scale(2),
                          run_time=max(1.0, b(0.9)))
        self.wait(1.2)  # let the question hang
        return bill

    # ------------------------------------------------------------------ 1.2
    def particle_burst(self, bill):
        frame = self.camera.frame
        rng = np.random.default_rng(1)

        # Sample points over the bill's area to become particles
        w, h = bill.width, bill.height
        pts = [bill.get_center() + np.array([rng.uniform(-w / 2, w / 2), rng.uniform(-h / 2, h / 2), 0]) for _ in range(260)]
        dots = VGroup(*[Dot(p, radius=0.035, color=GOLD) for p in pts])

        # Four destinations: phone, gold, coins, ledger
        phone = P.phone_banking("$2,450.18", width=1.6).move_to(LEFT * 4.6 + UP * 1.6)
        gold = P.gold_stack(6, 0.8).move_to(RIGHT * 4.6 + UP * 1.6)
        coins = P.coin_pile(8, 0.35).move_to(LEFT * 4.6 + DOWN * 1.8)
        ledger = P.clay_tablet(1.4).move_to(RIGHT * 4.6 + DOWN * 1.8)
        ledger.slab.set_fill(PAPER)
        ledger.marks.set_color(GREY)
        icons = [phone, gold, coins, ledger]

        with self.voiceover(text="Because this isn't really paper.") as tr:
            b = Beats(tr)
            self.play(frame.animate.scale(0.75), run_time=b(0.4))
            self.sfx("shimmer")
            self.remove(bill)
            self.add(dots)
            self.play(LaggedStart(*[d.animate.shift((d.get_center() - ORIGIN) * rng.uniform(0.5, 1.6) + rng.normal(0, 0.4, 3) * np.array([1, 1, 0]))
                                    for d in dots], lag_ratio=0.002), run_time=b(0.5))

        groups = [dots[i::4] for i in range(4)]
        with self.voiceover(text="It's a claim. A promise. A number in someone's ledger.") as tr:
            b = Beats(tr)
            self.play(Restore(frame), run_time=b(0.25))
            self.sfx("whoosh")
            self.play(*[g.animate.arrange_in_grid(buff=0.02).move_to(icon) for g, icon in zip(groups, icons)], run_time=b(0.3))
            self.sfx("pop")
            self.play(*[ReplacementTransform(g, icon) for g, icon in zip(groups, icons)], run_time=b(0.35))

        bank = P.bank_building(2.2).move_to(ORIGIN)
        arrows = VGroup()
        for icon in icons:
            d = icon.get_center() - bank.get_center()
            u = d / np.linalg.norm(d)
            arrows.add(DashedLine(bank.get_center() + u * 1.5, icon.get_center() - u * 1.3,
                                  color=BLUE, stroke_width=4, dash_length=0.15))
        with self.voiceover(text="It's the same thing as the balance on your phone, the gold in a vault, and the loan your bank approved this morning.") as tr:
            b = Beats(tr)
            for icon in (phone, gold):
                self.play_sfx("blip", Indicate(icon, color=WHITE, scale_factor=1.08), run_time=b(0.15))
            self.play_sfx("impact", GrowFromEdge(bank, DOWN), run_time=b(0.2))
            self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.2), run_time=b(0.25))
            self.drift(tr)

        everything = VGroup(bank, arrows, *icons)
        point = Dot(ORIGIN, radius=0.08, color=GOLD)
        self.sfx("whoosh_rev")
        self.play(everything.animate.scale(0.01).move_to(ORIGIN), run_time=0.9)
        self.remove(everything)
        self.add(point)
        self.play_sfx("boom", point.animate.scale(8).set_opacity(0), run_time=0.8)
        self.remove(point)

    # ------------------------------------------------------------------ 1.3
    def the_question(self):
        tiles = VGroup(self._tile_cash(), self._tile_phone(), self._tile_terminal(), self._tile_press())
        tiles.arrange_in_grid(2, 2, buff=0.35).move_to(ORIGIN)

        with self.voiceover(text="Every day, billions of people swap these numbers and pieces of paper for food, rent, fuel and time.") as tr:
            b = Beats(tr)
            for t in tiles:
                self.play_sfx("swish", FadeIn(t, shift=UP * 0.4, scale=0.9), run_time=b(0.1))
            self.play(*[t.animator() for t in tiles], run_time=b(0.5))

        with self.voiceover(text="We trust money completely. Most of us have never asked what it actually is.") as tr:
            b = Beats(tr)
            self.play(tiles.animate.scale(0.5).shift(UP * 2.2).set_opacity(0.12), run_time=b(0.5))
            self.drift(tr)

        questions = ["Where did it come from?", "Who creates it?", "Why does the same amount buy less every year?"]
        q_mobs = [bold(q, size=H2) for q in questions]
        for q in q_mobs:
            if q.width > 12.5:
                q.scale_to_fit_width(12.5)
        texts = ("Where did it come from?", "Who creates it?", "And why does the same amount buy less every year?")
        prev = None
        for q, line in zip(q_mobs, texts):
            with self.voiceover(text=line) as tr:
                b = Beats(tr)
                q.move_to(DOWN * 1.2)
                if prev is not None:
                    self.play(FadeOut(prev, shift=UP * 0.6), run_time=b(0.15))
                self.play_sfx("swish", FadeIn(q, shift=UP * 0.5), run_time=b(0.3))
                prev = q

        big = VGroup(bold("WHAT IS MONEY", size=H1 + 8, color=GOLD),
                     bold("ACTUALLY WORTH?", size=H1 + 8, color=GOLD)).arrange(DOWN, buff=0.3)
        self.play(FadeOut(tiles), FadeOut(prev), run_time=0.6)
        self.sfx("boom")
        self.play(Write(big), run_time=1.6)
        self.wait(2.0)  # hold in silence

        with self.voiceover(text="By the end of this video, you'll know. And you might never look at your money the same way again.") as tr:
            b = Beats(tr)
            self.play(big.animate.scale(0.6).shift(UP * 1.2), run_time=b(0.3))
            self.drift(tr, 0.97)

        self.chapter_outro()

    # ------------------------------------------------------------------ vignette tiles
    def _frame(self, color):
        return RoundedRectangle(width=5.6, height=2.9, corner_radius=0.2, fill_color=BG2, fill_opacity=1,
                                stroke_color=color, stroke_width=2)

    def _tile_cash(self):
        f = self._frame(GOLD)
        a = C.villager(TEAL, 1, 0.55).move_to(f.get_center() + LEFT * 1.5 + DOWN * 0.2)
        b = C.villager(ORANGE, 3, 0.55).move_to(f.get_center() + RIGHT * 1.5 + DOWN * 0.2)
        note = P.banknote("$20", width=0.9).move_to(a.hand_r.get_center() + UP * 0.2)
        g = VGroup(f, a, b, note)
        g.animator = lambda: note.animate(rate_func=there_and_back).move_to(b.hand_l.get_center() + UP * 0.2)
        return g

    def _tile_phone(self):
        f = self._frame(BLUE)
        m = C.maya(0.55).move_to(f.get_center() + LEFT * 1.4 + DOWN * 0.2)
        ph = P.phone_banking("$2,450.18", width=0.9).move_to(f.get_center() + RIGHT * 1.2)
        g = VGroup(f, m, ph)
        g.animator = lambda: Indicate(ph.balance, color=GREEN)
        return g

    def _tile_terminal(self):
        f = self._frame(GREEN)
        term = P.card_terminal().scale(0.9).move_to(f.get_center() + LEFT * 1.1)
        crd = P.card(1.2).move_to(f.get_center() + RIGHT * 1.6)
        ok = bold("APPROVED", size=18, color=GREEN).move_to(term.screen)
        g = VGroup(f, term, crd, ok)
        ok.set_opacity(0)
        g.animator = lambda: AnimationGroup(crd.animate.next_to(term, RIGHT, buff=0.15), ok.animate.set_opacity(1))
        return g

    def _tile_press(self):
        f = self._frame(RED)
        press = P.printing_press(2.0).move_to(f.get_center() + LEFT * 0.9)
        sheets = VGroup(*[P.banknote("$", width=0.8) for _ in range(3)]).arrange(DOWN, buff=0.08).move_to(f.get_center() + RIGHT * 1.7)
        g = VGroup(f, press, sheets)
        g.animator = lambda: AnimationGroup(press.plate.animate(rate_func=there_and_back).shift(DOWN * 0.25),
                                            sheets.animate(rate_func=there_and_back).shift(UP * 0.15))
        return g
