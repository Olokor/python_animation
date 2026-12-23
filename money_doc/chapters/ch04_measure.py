"""Chapter 4: Money as a measuring tool."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

# Illustrative prices (today -> ten years on). Labelled as illustrative on screen.
ITEMS = [("bread", P.bread, 5.00, 6.40), ("milk", P.milk, 8.00, 10.20),
         ("rice", P.rice, 17.00, 21.70), ("fuel", P.fuel_can, 20.00, 25.50)]


class Chapter04(DocScene):
    chapter_number = 4
    chapter_title = "MONEY AS A MEASURING TOOL"

    def construct(self):
        self.chapter_intro()
        self.units()
        self.shrinking_ruler()
        self.shop()

    # ------------------------------------------------------------------ 4.1
    def units(self):
        rul = P.ruler(4.0).move_to(UP * 1.6 + LEFT * 2.5)
        table = P.table_prop(2.6).move_to(DOWN * 0.6 + LEFT * 2.5)
        with self.voiceover(text="To understand what money does, think about a ruler.") as tr:
            b = Beats(tr)
            self.play_sfx("swish", FadeIn(rul, shift=DOWN * 0.5), run_time=b(0.4))
            self.play(FadeIn(table, shift=UP * 0.3), run_time=b(0.3))

        meas = bold("1.2 m", size=H3, color=GOLD)
        cal = P.calendar_page("2026", 1.4).move_to(RIGHT * 3.2 + UP * 0.6)
        with self.voiceover(text="A metre is useful because it's the same everywhere. A table measured today "
                                 "and the same table measured next year come out identical.") as tr:
            b = Beats(tr)
            self.play(rul.animate.next_to(table, UP, buff=0.15), run_time=b(0.15))
            self.play(LaggedStart(*[t.animate.set_color(WHITE) for t in rul.ticks[:13]], lag_ratio=0.08), run_time=b(0.15))
            meas.next_to(rul, UP, buff=0.2)
            self.play_sfx("ding", FadeIn(meas, shift=UP * 0.2), run_time=b(0.1))
            self.play_sfx("swish", FadeIn(cal, shift=LEFT * 0.4), run_time=b(0.1))
            new_num = bold("2027", size=34, color=ManimColor("#0A0F1C")).move_to(cal.num)
            self.play_sfx("paper", Transform(cal.num, new_num), run_time=b(0.12))
            check = bold("✓", size=H2, color=GREEN).next_to(meas, RIGHT, buff=0.3)
            self.play(Indicate(meas, color=GOLD), FadeIn(check, scale=1.5), run_time=b(0.15))
        self.part1 = VGroup(rul, table, meas, cal, check)

        clock = P.clock_face(1.1).move_to(RIGHT * 3.2 + UP * 0.6)
        hour = bold("1 HOUR", size=H3, color=GOLD).next_to(clock, DOWN, buff=0.3)
        with self.voiceover(text="A clock does the same for time. An hour is always an hour.") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(cal, check)), FadeIn(clock, scale=0.8), run_time=b(0.2))
            self.sfx("tick")
            self.play(Rotate(clock.minute, angle=-TAU, about_point=clock.get_center()),
                      Rotate(clock.hour, angle=-TAU / 12, about_point=clock.get_center()), run_time=b(0.5))
            self.play(FadeIn(hour, shift=UP * 0.2), run_time=b(0.15))

        bar = Line(LEFT * 6, RIGHT * 6, color=GREY, stroke_width=3).move_to(DOWN * 2.6)
        goods = [(P.bread(0.6), "$5"), (P.coffee(0.6), "$12"), (P.calendar_page("JUN", 0.6), "$3,000"),
                 (P.ship(1.0, BLUE), "$25,000")]
        row = VGroup()
        for i, (icon, price) in enumerate(goods):
            icon.scale_to_fit_height(0.6)
            tag = P.price_tag(price, color=GOLD, size=24)
            row.add(VGroup(icon, tag).arrange(DOWN, buff=0.15).move_to([-4.5 + i * 3.0, -1.7, 0]))
        with self.voiceover(text="Money is supposed to do the same thing for value. It lets us compare a loaf of bread "
                                 "with a haircut, or a month of work with a car.") as tr:
            b = Beats(tr)
            self.play(VGroup(self.part1[:3], clock, hour).animate.scale(0.7).shift(UP * 1.0), run_time=b(0.2))
            self.play(Create(bar), run_time=b(0.1))
            for r in row:
                self.play_sfx("pop", FadeIn(r, shift=UP * 0.3), run_time=b(0.1))
            self.drift(tr)
        self.wait(0.3)
        self.rul = rul
        self.leftovers = VGroup(table, meas, clock, hour, bar, row)

    # ------------------------------------------------------------------ 4.2
    def shrinking_ruler(self):
        rul = self.rul
        bill = P.dollar_bill(4.0)
        self.sfx("shimmer")
        self.play(FadeOut(self.leftovers), rul.animate.scale(1 / 0.7).move_to(ORIGIN), run_time=0.8)
        self.play(Transform(rul, bill), run_time=1.0)
        self.wait(0.3)

        years = ValueTracker(0)
        ycount = self.counter(years, lambda v: f"YEAR {int(round(v))}", UP * 2.2, size=H3, color=GREY)
        ruler2 = P.ruler(4.0).move_to(DOWN * 0.2)
        ghost = DashedVMobject(Rectangle(width=4.0, height=0.42, color=GREY), num_dashes=40).move_to(ruler2)
        with self.voiceover(text="Here's the catch. Imagine a ruler that slowly shrinks a little every year.") as tr:
            b = Beats(tr)
            self.play(ReplacementTransform(rul, ruler2), FadeIn(ghost), run_time=b(0.25))
            self.add(ycount)
            for _ in range(4):
                self.sfx("tick")
                self.play(years.animate.increment_value(1), ruler2.animate.scale(0.95), run_time=b(0.15))
        with self.voiceover(text="That's what happens to money when prices rise.") as tr:
            b = Beats(tr)
            self.play(ruler2.animate.set_color(RED), run_time=b(0.4))
            self.drift(tr)
        ycount.clear_updaters()
        self.play(FadeOut(VGroup(ruler2, ghost, ycount)), run_time=0.6)

    # ------------------------------------------------------------------ shop
    def shop(self):
        shop = P.shop_backdrop()
        maya = C.maya(1.0).move_to([-8.5, -1.6, 0])
        note = P.banknote("$50", width=1.5)
        bask = P.basket(2.2).move_to([-3.5, -0.3, 0])
        with self.voiceover(text="Say Maya takes fifty dollars to the shop. Today it buys bread, milk, rice and fuel.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeIn(shop), run_time=b(0.15))
            self.add(maya)
            self.play(maya.walk_to([-5.9, -1.6, 0]), run_time=b(0.2))
            note.next_to(maya.hand_r, UP, buff=0.05)
            self.play_sfx("paper", FadeIn(note, shift=UP * 0.2), FadeIn(bask, shift=DOWN * 0.2), run_time=b(0.1))

            spent = ValueTracker(0)
            total = self.counter(spent, lambda v: f"TOTAL  {money(v)}", [-3.5, 1.15, 0], size=BODY, color=WHITE)
            self.add(total)
            self.goods, self.tags = VGroup(), VGroup()
            for i, (name, fn, p0, _) in enumerate(ITEMS):
                item = fn(0.55).move_to([1.5 + i * 1.5, -1.4, 0])
                tag = P.price_tag(money(p0), color=GOLD, size=22).next_to(item, DOWN, buff=0.12)
                self.goods.add(item)
                self.tags.add(tag)
            self.play(LaggedStart(*[FadeIn(VGroup(g, t), shift=UP * 0.2) for g, t in zip(self.goods, self.tags)], lag_ratio=0.15),
                      run_time=b(0.15))
            slots = [[-4.1, 0.15, 0], [-3.6, 0.2, 0], [-3.0, 0.15, 0], [-3.5, 0.55, 0]]
            for (name, fn, p0, _), item, slot in zip(ITEMS, self.goods, slots):
                self.play_sfx("pop", item.animate.move_to(slot), spent.animate.increment_value(p0), run_time=b(0.07))
        total.clear_updaters()

        # Ten years later
        years = ValueTracker(0)
        ycount = self.counter(years, lambda v: f"+{int(round(v))} YEARS", [4.2, 2.9, 0], size=H3, color=RED)
        with self.voiceover(text="Years later, she brings the exact same fifty dollars. The note hasn't changed. "
                                 "But the basket has fewer things in it.") as tr:
            b = Beats(tr)
            self.add(ycount)
            self.sfx("whoosh")
            self.play(years.animate.set_value(10), shop[0].animate.set_fill(ManimColor("#1E2533")), run_time=b(0.2))
            new_tags = VGroup(*[P.price_tag(money(p1, 2), color=RED, size=22, text_color=WHITE).move_to(t)
                                for (_, _, _, p1), t in zip(ITEMS, self.tags)])
            for t, nt in zip(self.tags, new_tags):
                self.play_sfx("tick", Transform(t, nt), run_time=b(0.06))
            self.play(Indicate(note, color=WHITE), run_time=b(0.1))
            fuel = self.goods[3]
            self.play_sfx("impact", fuel.animate.move_to([-3.5, -2.9, 0]), maya.mood("worried"), run_time=b(0.15))
            self.play(fuel.animate.shift(RIGHT * 0.3 + UP * 0.2), rate_func=there_and_back, run_time=b(0.08))
        ycount.clear_updaters()

        # Nominal versus real
        nom = VGroup(txt("NOMINAL", size=SMALL, color=GREY), bold("$50", size=H3, color=WHITE)).arrange(RIGHT, buff=0.4)
        real = VGroup(txt("REAL", size=SMALL, color=GREY), bold("≈ $39 of today's goods", size=BODY, color=RED)).arrange(RIGHT, buff=0.4)
        rows = VGroup(nom, real).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        panel = RoundedRectangle(width=rows.width + 0.9, height=2.4, corner_radius=0.2, fill_color=BG, fill_opacity=0.96,
                                 stroke_color=GREY, stroke_width=2).move_to([2.9, 1.7, 0])
        rows.move_to(panel).shift(UP * 0.25)
        bar_full = Rectangle(width=4.6, height=0.18, fill_color=WHITE, fill_opacity=0.2, stroke_width=0).next_to(rows, DOWN, buff=0.25)
        bar = Rectangle(width=4.6, height=0.18, fill_color=RED, fill_opacity=1, stroke_width=0).move_to(bar_full)
        tag = txt("illustrative", size=20, color=GREY).next_to(panel, DOWN, buff=0.1, aligned_edge=RIGHT)
        with self.voiceover(text="Economists call the number on the note the nominal value. What it can actually buy is the real value, "
                                 "or purchasing power. Keep that distinction in mind. It drives everything that follows.") as tr:
            b = Beats(tr)
            self.play(FadeOut(ycount), run_time=b(0.05))
            self.play_sfx("swish", FadeIn(panel), FadeIn(nom, shift=RIGHT * 0.2), run_time=b(0.15))
            self.play(Circumscribe(note, color=WHITE), run_time=b(0.12))
            self.play_sfx("swish", FadeIn(real, shift=RIGHT * 0.2), FadeIn(bar_full), FadeIn(bar), run_time=b(0.15))
            self.play(bar.animate.stretch_to_fit_width(4.6 * 39 / 50).align_to(bar_full, LEFT), FadeIn(tag), run_time=b(0.25))
            self.drift(tr)

        # Transition: pan left across the wall toward China
        self.sfx("whoosh")
        self.play(self.camera.frame.animate.shift(LEFT * 9), run_time=1.0)
        self.chapter_outro()
