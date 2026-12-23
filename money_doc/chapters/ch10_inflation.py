"""Chapter 10: Inflation and the loss of purchasing power."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

RATE = 0.02


def pp(years: float) -> float:
    """Purchasing power of $100 after `years` of 2% inflation."""
    return 100 / (1 + RATE) ** years


class Chapter10(DocScene):
    chapter_number = 10
    chapter_title = "INFLATION AND THE LOSS OF PURCHASING POWER"

    def construct(self):
        self.chapter_intro()
        self.same_hundred()
        self.measuring_it()
        self.compounding()

    # ------------------------------------------------------------------ 10.1
    def same_hundred(self):
        shop = P.shop_backdrop()
        maya = C.maya(1.0).move_to([-5.9, -1.6, 0])
        note = P.banknote("$100", width=1.6).next_to(maya.hand_r, UP, buff=0.05)
        bask = P.basket(2.6).move_to([-3.4, -0.3, 0])
        makers = [P.bread, P.milk, P.rice, P.apple, P.eggs, P.cheese, P.coffee, P.fuel_can]
        items = VGroup(*[f(0.5) for f in makers])
        slots = [[-4.3, 0.2, 0], [-3.8, 0.25, 0], [-3.3, 0.2, 0], [-2.8, 0.2, 0], [-2.35, 0.25, 0],
                 [-4.0, 0.65, 0], [-3.35, 0.7, 0], [-2.7, 0.65, 0]]
        for it, (x, y, _) in zip(items, slots):
            it.move_to([x + 6.6, y - 1.6, 0])
        spent = ValueTracker(0)

        with self.voiceover(text="Imagine you have one hundred dollars. Today it fills a basket with groceries.") as tr:
            b = Beats(tr)
            self.play(FadeIn(shop), FadeIn(maya), run_time=b(0.15))
            self.play_sfx("paper", FadeIn(note, shift=UP * 0.3), FadeIn(bask), run_time=b(0.12))
            total = self.counter(spent, lambda v: f"TOTAL {money(v)}", [-3.4, 1.4, 0], size=BODY, color=WHITE)
            self.add(total)
            self.play(FadeIn(items, lag_ratio=0.1), run_time=b(0.12))
            for it, slot in zip(items, slots):
                self.sfx("pop", gain=-20)
                self.play(it.animate.move_to(slot), spent.animate.increment_value(12.5), run_time=b(0.06))
        total.clear_updaters()

        cal = P.calendar_page("2026", 1.0).move_to([2.2, 3.0, 0])
        board = VGroup(RoundedRectangle(width=2.4, height=1.0, corner_radius=0.1, fill_color=ManimColor("#0A0F1C"), fill_opacity=1,
                                        stroke_color=GREY, stroke_width=2), txt("PRICES", size=20, color=GREY))
        board[1].move_to(board[0].get_top() + DOWN * 0.22)
        board.move_to([0.0, 3.0, 0])
        idx = ValueTracker(100)
        idx_txt = self.counter(idx, lambda v: f"{v:.0f}", board[0].get_center() + DOWN * 0.15, size=BODY, color=GREEN)
        with self.voiceover(text="Ten years later, you walk into the same shop with the same hundred dollars.") as tr:
            b = Beats(tr)
            self.play(FadeIn(cal), FadeIn(board), run_time=b(0.12))
            self.add(idx_txt)
            self.sfx("whoosh")
            for yr in range(2027, 2037):
                new = bold(str(yr), size=24, color=ManimColor("#0A0F1C")).move_to(cal.num)
                self.play(Transform(cal.num, new), idx.animate.set_value(100 * (1.03 ** (yr - 2026))),
                          shop[0].animate.set_fill(interpolate_color(BG2, ManimColor("#2A2630"), (yr - 2026) / 10)),
                          run_time=b(0.06))
        idx_txt.clear_updaters()
        idx_txt.set_color(RED)

        with self.voiceover(text="The note hasn't changed. But the basket is lighter.") as tr:
            b = Beats(tr)
            self.play(Indicate(note, color=WHITE), run_time=b(0.25))
            for it in (items[7], items[6]):
                self.sfx("swish", gain=-18)
                self.play(it.animate.shift(RIGHT * 5 + UP * 0.6).set_opacity(0), run_time=b(0.15))
            self.play(maya.mood("worried"), run_time=b(0.12))
        self.wait(2.0)  # the emotional beat: same note, lighter basket

        infl = VGroup(bold("INFLATION", size=H3, color=RED), txt("prices ↑", size=BODY, color=RED)).arrange(RIGHT, buff=0.3)
        defl = VGroup(bold("DEFLATION", size=H3, color=BLUE), txt("prices ↓", size=BODY, color=BLUE)).arrange(RIGHT, buff=0.3)
        words = VGroup(infl, defl).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        plate = SurroundingRectangle(words, buff=0.35, corner_radius=0.15, color=GREY, fill_color=BG, fill_opacity=0.95)
        defs = VGroup(plate, words).move_to([3.4, 0.4, 0])
        with self.voiceover(text="That gap is inflation. The general rise in prices over time. Its mirror image, falling prices, is deflation.") as tr:
            b = Beats(tr)
            self.play_sfx("swish", FadeIn(plate), FadeIn(infl, shift=RIGHT * 0.3), run_time=b(0.25))
            self.play_sfx("swish", FadeIn(defl, shift=RIGHT * 0.3), run_time=b(0.25))
            self.drift(tr)
        self.shop_bits = VGroup(shop, maya, note, total, cal, board, idx_txt, defs, items[:6])
        self.bask = bask

    # ------------------------------------------------------------------ 10.2
    def measuring_it(self):
        cats = [("HOUSING", 0.33, BLUE), ("FOOD", 0.14, GREEN), ("TRANSPORT", 0.16, ORANGE), ("HEALTH", 0.08, RED), ("OTHER", 0.29, GREY)]
        start = PI / 2
        pie = VGroup()
        labels = VGroup()
        for name, frac, col in cats:
            sec = AnnularSector(inner_radius=0.7, outer_radius=1.5, angle=-frac * TAU, start_angle=start, fill_color=col,
                                fill_opacity=0.9, stroke_color=BG, stroke_width=3)
            mid = start - frac * PI
            lab = txt(name, size=20, color=WHITE).move_to(np.array([np.cos(mid), np.sin(mid), 0]) * 2.15)
            pie.add(sec)
            labels.add(lab)
            start -= frac * TAU
        center = bold("CPI", size=H3, color=WHITE)
        cpi = VGroup(pie, labels, center).move_to(LEFT * 3.6 + UP * 0.2)
        note_lab = txt("illustrative weights", size=18, color=GREY).next_to(cpi, DOWN, buff=0.25)

        with self.voiceover(text="Governments track this using a price index. In many countries it's called the Consumer Price Index, or CPI. "
                                 "Statisticians price a typical basket of goods and services each month, and watch how its cost changes.") as tr:
            b = Beats(tr)
            self.sfx("shimmer")
            self.play(FadeOut(self.shop_bits), self.bask.animate.scale(0.5).move_to(cpi.get_center()), run_time=b(0.15))
            self.play(ReplacementTransform(self.bask, center), LaggedStart(*[GrowFromCenter(s) for s in pie], lag_ratio=0.15),
                      run_time=b(0.3))
            self.play(FadeIn(labels, lag_ratio=0.15), FadeIn(note_lab), run_time=b(0.2))
            self.drift(tr)

        base_y = -2.2
        bars = VGroup()
        specs = [("SALARY", "+5%", GREEN, 1.05), ("PRICES", "+7%", RED, 1.07)]
        for i, (name, pct, col, h) in enumerate(specs):
            r = Rectangle(width=1.1, height=3.0, fill_color=col, fill_opacity=0.9, stroke_width=0)
            r.move_to([1.6 + i * 1.8, base_y + 1.5, 0])
            lab = txt(name, size=22, color=WHITE).next_to(r, DOWN, buff=0.15)
            pct_t = bold(pct, size=BODY, color=col)
            bars.add(VGroup(r, lab, pct_t))
        real = VGroup(Rectangle(width=1.1, height=0.4, fill_color=RED, fill_opacity=0.9, stroke_width=0).move_to([5.2, base_y + 0.2, 0]))
        real.add(txt("REAL INCOME", size=22, color=WHITE).next_to(real[0], DOWN, buff=0.15))
        real.add(bold("−2%", size=BODY, color=RED).next_to(real[0], UP, buff=0.12))
        baseline = DashedLine([1.0, base_y + 3.0, 0], [6.0, base_y + 3.0, 0], color=GREY, dash_length=0.1)
        with self.voiceover(text="If your salary rises five percent but prices rise seven, your nominal income went up. Your real income went down.") as tr:
            b = Beats(tr)
            self.play(Create(baseline), run_time=b(0.08))
            for (r, lab, pct_t), (_, _, _, h) in zip(bars, specs):
                self.add(r, lab)
                # Exaggerated vertically so a 2-point gap is visible; the dashed line marks last year's level
                self.play(r.animate.stretch_to_fit_height(3.0 + (h - 1) * 20, about_edge=DOWN), FadeIn(lab),
                          run_time=b(0.15))
                pct_t.next_to(r, UP, buff=0.12)
                self.play_sfx("pop", FadeIn(pct_t, shift=UP * 0.2), run_time=b(0.07))
            self.play_sfx("impact", GrowFromEdge(real[0], DOWN), FadeIn(real[1:]), run_time=b(0.15))
            self.drift(tr)
        self.cpi_bits = VGroup(cpi, note_lab, bars, real, baseline)

    # ------------------------------------------------------------------ 10.3
    def compounding(self):
        with self.voiceover(text="Inflation compounds. Each year's price rise builds on the last.") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.cpi_bits), run_time=b(0.2))
            # Stacked growth blocks: each year's block is a bit taller than the last
            blocks = VGroup(*[Rectangle(width=0.5, height=1.0 * 1.12 ** i, fill_color=RED, fill_opacity=0.25 + 0.07 * i, stroke_width=0)
                              for i in range(9)]).arrange(RIGHT, buff=0.1, aligned_edge=DOWN).move_to(DOWN * 0.3)
            self.play(LaggedStart(*[GrowFromEdge(bl, DOWN) for bl in blocks], lag_ratio=0.12), run_time=b(0.5))
            self.drift(tr)

        # The formula, built from Text so it needs no LaTeX
        fut = bold("FUTURE PURCHASING POWER", size=30, color=WHITE)
        eq = bold("=", size=40, color=WHITE)
        num = bold("PRESENT PURCHASING POWER", size=30, color=WHITE)
        bar = Line(LEFT, RIGHT, color=WHITE, stroke_width=3)
        den = VGroup(bold("(1 + inflation rate)", size=30, color=GOLD), bold("years", size=22, color=GOLD))
        den[1].next_to(den[0], UR, buff=0.02).shift(DOWN * 0.1)
        frac = VGroup(num, bar, den)
        bar.width = max(num.width, den.width) + 0.3
        frac.arrange(DOWN, buff=0.18)
        formula = VGroup(fut, eq, frac).arrange(RIGHT, buff=0.35)
        if formula.width > 13:
            formula.scale_to_fit_width(13)
        formula.move_to(UP * 0.3)
        with self.voiceover(text="Here's the formula. Future purchasing power equals present purchasing power, divided by one plus the "
                                 "inflation rate, raised to the number of years.") as tr:
            b = Beats(tr)
            self.play(FadeOut(blocks), run_time=b(0.08))
            self.play_sfx("swish", Write(fut), run_time=b(0.15))
            self.play(FadeIn(eq), Write(num), run_time=b(0.15))
            self.play(Create(bar), run_time=b(0.08))
            self.play(Write(den[0]), run_time=b(0.15))
            self.play_sfx("pop", FadeIn(den[1], shift=DOWN * 0.1), run_time=b(0.08))
            self.play(Circumscribe(den, color=GOLD), run_time=b(0.15))

        sub = VGroup(bold("inflation rate = 2%", size=BODY, color=GOLD)).next_to(formula, DOWN, buff=0.5)
        axes = Axes(x_range=[0, 35, 5], y_range=[0, 100, 25], x_length=8.6, y_length=4.2,
                    axis_config={"color": GREY, "stroke_width": 2, "include_numbers": False}, tips=False).move_to(DOWN * 0.7 + LEFT * 0.9)
        xl = VGroup(*[txt(str(v), size=20, color=GREY).next_to(axes.c2p(v, 0), DOWN, buff=0.12) for v in range(0, 36, 5)])
        yl = VGroup(*[txt(f"${v}", size=20, color=GREY).next_to(axes.c2p(0, v), LEFT, buff=0.12) for v in range(0, 101, 25)])
        x_title = txt("YEARS", size=20, color=GREY).next_to(axes.x_axis, DOWN, buff=0.5)
        y_title = txt("WHAT $100 BUYS (TODAY'S MONEY)", size=20, color=GOLD).next_to(axes, UP, buff=0.2).align_to(axes, LEFT)
        k = ValueTracker(0)
        curve = always_redraw(lambda: axes.plot(pp, x_range=[0, max(0.01, k.get_value())], color=GOLD, stroke_width=6))
        dot = always_redraw(lambda: Dot(axes.c2p(k.get_value(), pp(k.get_value())), radius=0.09, color=WHITE))
        live = always_redraw(lambda: bold(money(pp(k.get_value()), 2), size=28, color=WHITE)
                             .next_to(axes.c2p(k.get_value(), pp(k.get_value())), UR, buff=0.15))

        def milestone(yr, val):
            p = axes.c2p(yr, pp(yr))
            drop = DashedLine(p, axes.c2p(yr, 0), color=GREY, dash_length=0.08)
            tag = VGroup(txt(f"{yr} yrs", size=20, color=GREY), bold(money(val, 2), size=26, color=GOLD)).arrange(DOWN, buff=0.04)
            tag.next_to(p, DL, buff=0.12)
            return VGroup(drop, tag)

        with self.voiceover(text="At two percent a year, one hundred dollars is worth about eighty-two dollars in today's money after ten years. "
                                 "Sixty-seven after twenty. And after thirty-five years, almost exactly half.") as tr:
            b = Beats(tr)
            self.play(FadeIn(sub, shift=UP * 0.2), run_time=b(0.1))
            self.play(VGroup(formula, sub).animate.scale(0.55).to_corner(UR, buff=0.6), run_time=b(0.1))
            self.play(Create(axes), FadeIn(xl), FadeIn(yl), FadeIn(x_title), FadeIn(y_title), run_time=b(0.1))
            self.add(curve, dot, live)
            for yr, val in ((10, 82.03), (20, 67.30), (35, 50.00)):
                self.play(k.animate.set_value(yr), run_time=b(0.15), rate_func=linear)
                self.play_sfx("tick", Create(milestone(yr, val)), run_time=b(0.06))
            # The $100 note tears in half at year 35
            note = P.banknote("$100", width=1.6).move_to(axes.c2p(29, 25))
            self.play(FadeIn(note, shift=DOWN * 0.2), run_time=b(0.05))
            self.remove(note)
            l_clip = note.copy().stretch(0.5, 0, about_edge=LEFT)
            r_clip = note.copy().stretch(0.5, 0, about_edge=RIGHT)
            self.add(l_clip, r_clip)
            self.play_sfx("snap", l_clip.animate.rotate(0.25).shift(LEFT * 0.3 + DOWN * 0.2),
                          r_clip.animate.rotate(-0.25).shift(RIGHT * 0.3 + DOWN * 0.3).set_opacity(0.35), run_time=b(0.07))
        for m in (curve, dot, live):
            m.clear_updaters()

        card = VGroup(bold("2% target", size=BODY, color=GOLD), txt("Fed · ECB · Bank of England", size=22, color=WHITE),
                      txt("Others target different ranges", size=20, color=GREY)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        card_box = SurroundingRectangle(card, buff=0.25, corner_radius=0.15, color=GREY, fill_color=BG, fill_opacity=0.95)
        target = VGroup(card_box, card).move_to([2.6, 1.0, 0])
        with self.voiceover(text="Two percent is a common target for central banks like the US Federal Reserve, the European Central Bank and "
                                 "the Bank of England. It isn't universal. Many countries target higher ranges, and actual inflation often "
                                 "misses the target in either direction.") as tr:
            b = Beats(tr)
            self.play(FadeOut(live), FadeOut(dot), run_time=b(0.05))
            self.play_sfx("swish", FadeIn(target, shift=LEFT * 0.4), run_time=b(0.15))
            self.play(Indicate(card[0], color=GOLD), run_time=b(0.15))
            self.play(Indicate(card[2], color=WHITE), run_time=b(0.15))
            self.drift(tr)

        # Transition: a vertical wipe splits the screen for the next chapter
        wipe = Rectangle(width=0.1, height=9, fill_color=WHITE, fill_opacity=1, stroke_width=0)
        self.sfx("whoosh")
        self.play(FadeOut(self.everything()), FadeIn(wipe), run_time=0.8)
        self.play(wipe.animate.stretch_to_fit_height(9).set_opacity(0.6), run_time=0.3)
        self.chapter_outro()
