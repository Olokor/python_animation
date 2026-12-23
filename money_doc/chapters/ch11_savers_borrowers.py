"""Chapter 11: Savers versus borrowers."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

INFL = 0.03
BAR_W = 3.6


def real_value(years: float) -> float:
    return 10_000 / (1 + INFL) ** years


class Chapter11(DocScene):
    chapter_number = 11
    chapter_title = "SAVERS VERSUS BORROWERS"

    def construct(self):
        self.chapter_intro()
        self.split_screen()
        self.it_depends()

    def value_bar(self, center, color, label):
        bg = Rectangle(width=BAR_W, height=0.32, fill_color=WHITE, fill_opacity=0.12, stroke_width=0).move_to(center)
        fg = Rectangle(width=BAR_W, height=0.32, fill_color=color, fill_opacity=0.9, stroke_width=0).move_to(center)
        lab = txt(label, size=20, color=GREY).next_to(bg, UP, buff=0.1, aligned_edge=LEFT)
        return VGroup(bg, fg, lab)

    # ------------------------------------------------------------------ 11.1
    def split_screen(self):
        divider = Line(UP * 4, DOWN * 4, color=GREY, stroke_width=3)
        left_bg = Rectangle(width=7.1, height=8, fill_color=ManimColor("#0E1E1A"), fill_opacity=1, stroke_width=0).move_to(LEFT * 3.55)
        right_bg = Rectangle(width=7.1, height=8, fill_color=ManimColor("#1F1018"), fill_opacity=1, stroke_width=0).move_to(RIGHT * 3.55)
        self.sam = C.sam(0.95).move_to([-8, -1.4, 0])
        self.dev = C.dev(0.95).move_to([8, -1.4, 0])
        t_saver = bold("THE SAVER", size=BODY, color=GREEN).move_to([-3.55, 3.4, 0])
        t_borrow = bold("THE BORROWER", size=BODY, color=RED).move_to([3.55, 3.4, 0])

        with self.voiceover(text="Meet Sam and Dev.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeIn(left_bg, shift=RIGHT), FadeIn(right_bg, shift=LEFT), Create(divider), run_time=b(0.35))
            self.add(self.sam, self.dev)
            self.play(self.sam.walk_to([-5.2, -1.4, 0]), self.dev.walk_to([5.2, -1.4, 0]), FadeIn(t_saver), FadeIn(t_borrow),
                      run_time=b(0.55))

        self.box = P.cash_box(1.6).move_to([-2.6, -1.6, 0])
        box_lab = bold("$10,000 CASH", size=BODY, color=WHITE).next_to(self.box, DOWN, buff=0.2)
        self.loan = P.receipt("OWES $10,000", width=2.0, seal=RED).move_to([2.6, -1.5, 0])
        loan_lab = txt("fixed-rate loan", size=22, color=GREY).next_to(self.loan, DOWN, buff=0.2)
        with self.voiceover(text="Sam keeps ten thousand dollars in cash at home. Dev borrows ten thousand dollars at a fixed rate.") as tr:
            b = Beats(tr)
            self.play_sfx("coin", FadeIn(self.box, shift=DOWN * 0.3), FadeIn(box_lab), run_time=b(0.3))
            self.play_sfx("paper", FadeIn(self.loan, shift=DOWN * 0.3), FadeIn(loan_lab), run_time=b(0.3))
            self.drift(tr)

        years = ValueTracker(0)
        yplate = RoundedRectangle(width=3.0, height=1.3, corner_radius=0.15, fill_color=BG, fill_opacity=1, stroke_color=GOLD,
                                  stroke_width=2).move_to(UP * 1.9)
        ycount = self.counter(years, lambda v: f"YEAR {int(v)}", UP * 2.15, size=H3, color=WHITE)
        infl = txt("inflation 3% / yr", size=22, color=RED).move_to(UP * 1.55)
        self.bar_s = self.value_bar([-3.55, 0.6, 0], GREEN, "REAL VALUE OF SAM'S CASH")
        self.bar_d = self.value_bar([3.55, 0.6, 0], RED, "REAL WEIGHT OF DEV'S DEBT")
        with self.voiceover(text="Now add three percent inflation a year for ten years.") as tr:
            b = Beats(tr)
            self.play(FadeIn(yplate, scale=0.8), FadeIn(infl), run_time=b(0.2))
            self.add(ycount)
            self.play(FadeIn(self.bar_s), FadeIn(self.bar_d), run_time=b(0.2))
            self.sfx("tick")
            self.play(years.animate.set_value(10), run_time=b(0.55), rate_func=linear)

        ratio = real_value(10) / 10_000
        s_val = bold(f"≈ {money(real_value(10))}", size=BODY, color=GREEN).next_to(self.bar_s[0], DOWN, buff=0.12)
        with self.voiceover(text="Sam's ten thousand is still ten thousand on paper. In today's money, it buys only about seven thousand "
                                 "four hundred dollars of goods.") as tr:
            b = Beats(tr)
            self.play(Indicate(box_lab, color=WHITE), run_time=b(0.25))
            self.play(self.bar_s[1].animate.stretch_to_fit_width(BAR_W * ratio).align_to(self.bar_s[0], LEFT), self.sam.mood("worried"),
                      run_time=b(0.35))
            self.play(FadeIn(s_val, shift=UP * 0.1), run_time=b(0.15))

        d_val = bold(f"≈ {money(real_value(10))}", size=BODY, color=RED).next_to(self.bar_d[0], DOWN, buff=0.12)
        wage = VGroup(Arrow(DOWN * 0.4, UP * 0.4, color=GREEN, buff=0, stroke_width=6), txt("wages", size=22, color=GREEN)).arrange(RIGHT, buff=0.1)
        wage.next_to(self.dev, LEFT, buff=0.3).shift(UP * 0.4)
        with self.voiceover(text="Dev's debt is still ten thousand on paper too. But in real terms, it has also shrunk. "
                                 "And if his wages rise with prices, repaying it gets easier over time.") as tr:
            b = Beats(tr)
            self.play(Indicate(self.loan, color=WHITE), run_time=b(0.2))
            self.play(self.bar_d[1].animate.stretch_to_fit_width(BAR_W * ratio).align_to(self.bar_d[0], LEFT), run_time=b(0.3))
            self.play(FadeIn(d_val, shift=UP * 0.1), run_time=b(0.1))
            self.play_sfx("pop", GrowArrow(wage[0]), FadeIn(wage[1]), self.dev.mood("smile"), run_time=b(0.2))
        ycount.clear_updaters()
        self.split = VGroup(divider, left_bg, right_bg, t_saver, t_borrow)
        self.labels = VGroup(box_lab, loan_lab, yplate, ycount, infl, s_val, d_val, wage)

    # ------------------------------------------------------------------ 11.2
    def it_depends(self):
        but = bold("BUT", size=H1 + 20, color=WHITE)
        but_bg = RoundedRectangle(width=3.4, height=1.8, corner_radius=0.2, fill_color=RED, fill_opacity=1, stroke_width=0)
        stamp = VGroup(but_bg, but).rotate(0.12).move_to(UP * 0.6)
        with self.voiceover(text="Does that mean borrowers always win and savers always lose? No.") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.labels), run_time=b(0.2))
            self.play_sfx("stamp", FadeIn(stamp, scale=2.0), run_time=b(0.25))
            self.drift(tr)

        rate_tag = P.price_tag("rate 7%", color=RED, size=24, text_color=WHITE).next_to(self.loan, UP, buff=0.2)
        cost_lab = txt("real cost", size=20, color=GREY)
        with self.voiceover(text="Dev pays interest, which can more than cancel out the effect of inflation. If his rate is higher than inflation, "
                                 "the loan still costs him in real terms. If he loses his job, the debt doesn't shrink at all.") as tr:
            b = Beats(tr)
            self.play(FadeOut(stamp, scale=0.6), run_time=b(0.1))
            self.play_sfx("pop", FadeIn(rate_tag, shift=DOWN * 0.2), run_time=b(0.12))
            up = Arrow(self.bar_d[0].get_right() + RIGHT * 0.3 + DOWN * 0.3, self.bar_d[0].get_right() + RIGHT * 0.3 + UP * 0.6,
                       color=RED, buff=0, stroke_width=6)
            self.play(self.bar_d[1].animate.stretch_to_fit_width(BAR_W).align_to(self.bar_d[0], LEFT), GrowArrow(up), run_time=b(0.25))
            self.play(self.dev.mood("worried"), run_time=b(0.12))
            self.drift(tr)
        self.up = up

        acct = VGroup(RoundedRectangle(width=2.6, height=1.5, corner_radius=0.15, fill_color=BLUE_DK, fill_opacity=1, stroke_width=0),
                      txt("SAVINGS", size=22, color=WHITE), bold("$10,000", size=BODY, color=WHITE))
        acct[1].move_to(acct[0].get_top() + DOWN * 0.35)
        acct[2].next_to(acct[1], DOWN, buff=0.15)
        acct.move_to(self.box)
        grow = P.price_tag("+4% / yr", color=GREEN, size=24).next_to(acct, UP, buff=0.15)
        chips_txt = ["INTEREST RATE", "INFLATION", "RETURNS", "TAX", "WAGES", "DEBT TERMS", "ACCOUNT TYPE"]
        chips = VGroup(*[VGroup(RoundedRectangle(width=len(t) * 0.17 + 0.6, height=0.5, corner_radius=0.25, fill_color=BG2, fill_opacity=1,
                                                 stroke_color=GOLD, stroke_width=2), txt(t, size=20, color=GOLD)) for t in chips_txt])
        for c in chips:
            c[1].move_to(c[0])
        chips.arrange_in_grid(rows=2, buff=(0.25, 0.25)).move_to(UP * 2.75)
        with self.voiceover(text="And Sam didn't have to keep cash under the mattress. Savings accounts, bonds and investments can earn returns "
                                 "that keep pace with, or beat, inflation. Taxes, wage growth and the loan's terms all change the outcome.") as tr:
            b = Beats(tr)
            self.sfx("shimmer")
            self.play(ReplacementTransform(self.box, acct), run_time=b(0.15))
            self.play_sfx("pop", FadeIn(grow, shift=DOWN * 0.2), run_time=b(0.1))
            self.play(self.bar_s[1].animate.stretch_to_fit_width(BAR_W).align_to(self.bar_s[0], LEFT), self.sam.mood("smile"), run_time=b(0.2))
            self.play(FadeOut(self.split[3:]), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in chips], lag_ratio=0.12), run_time=b(0.35))
            self.sfx("swish")
        self.chips = chips

        jars = VGroup(P.jar(1.5, BLUE, 0.5), P.jar(1.5, GREEN, 0.75), P.jar(1.5, RED, 0.35)).arrange(RIGHT, buff=2.8).move_to(DOWN * 0.5)
        plant = P.plant(0.8).next_to(jars[1].glass, UP, buff=-0.5)
        tag = P.price_tag("TOTAL COST", color=RED, size=20, text_color=WHITE).next_to(jars[2], UP, buff=0.15)
        names = VGroup(*[bold(t, size=22, color=c).next_to(j, DOWN, buff=0.3) for t, c, j in
                         (("EMERGENCY FUND", BLUE, jars[0]), ("LONG-TERM INVESTING", GREEN, jars[1]), ("BORROWING", RED, jars[2]))])
        subs = VGroup(*[txt(t, size=20, color=GREY).next_to(n, DOWN, buff=0.1) for t, n in
                        (("easy to reach", names[0]), ("room to grow", names[1]), ("know the full cost", names[2]))])
        with self.voiceover(text="The real lesson isn't stop saving. It's this. Keep an emergency fund you can reach quickly. "
                                 "Put long-term money somewhere it can grow. And borrow only when you understand the full cost.") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(self.split, self.sam, self.dev, self.loan, rate_tag, acct, grow, self.bar_s, self.bar_d, self.up, chips)),
                      run_time=b(0.15))
            self.play(LaggedStart(*[FadeIn(j, shift=UP * 0.4) for j in jars], lag_ratio=0.2), run_time=b(0.15))
            for i in range(3):
                extra = [GrowFromEdge(plant, DOWN)] if i == 1 else ([FadeIn(tag, shift=LEFT * 0.2)] if i == 2 else [])
                self.play_sfx("ding", Indicate(jars[i], color=WHITE, scale_factor=1.05), FadeIn(names[i]), FadeIn(subs[i]),
                              *extra, run_time=b(0.14))
                self.wait(b(0.06))
            self.drift(tr)

        bill = P.dollar_bill(4.0).move_to(ORIGIN)
        self.sfx("whoosh_rev")
        self.play(FadeOut(VGroup(names, subs, tag)), ReplacementTransform(VGroup(jars, plant), bill), run_time=1.0)
        self.wait(0.5)
        self.chapter_outro()
