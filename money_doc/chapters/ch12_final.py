"""Chapter 12: Final lesson."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

CHANNEL = "@YourChannel"   # change to your channel handle


class Chapter12(DocScene):
    chapter_number = 12
    chapter_title = "THE FINAL LESSON"

    def construct(self):
        self.chapter_intro()
        self.journey()
        self.lessons()
        self.closing()

    # ------------------------------------------------------------------ 12.1
    def journey(self):
        frame = self.camera.frame
        y = -2.6
        tl = Line([-6.4, y, 0], [6.4, y, 0], color=GOLD, stroke_width=3)
        eras = ["3000 BCE", "c. 600 BCE", "1024", "1600s", "1944", "1971", "TODAY"]
        marks = VGroup()
        for i, e in enumerate(eras):
            x = -6.0 + i * 2.0
            d = Dot([x, y, 0], radius=0.09, color=GREY)
            l = txt(e, size=20, color=GREY).next_to(d, DOWN, buff=0.15)
            marks.add(VGroup(d, l))

        def light(i):
            return AnimationGroup(marks[i][0].animate.set_color(GOLD).scale(1.4), marks[i][1].animate.set_color(GOLD))

        hero = P.dollar_bill(4.0).move_to(UP * 0.5)
        with self.voiceover(text="Let's go back to where we started. This dollar bill.") as tr:
            b = Beats(tr)
            self.play(FadeIn(hero, scale=0.9), run_time=b(0.4))
            self.play(Create(tl), FadeIn(marks, lag_ratio=0.1), run_time=b(0.4))

        def stage(mob):
            return mob.move_to(UP * 0.5)

        rai = stage(VGroup(P.rai_stone(1.2), Circle(radius=0.4, color=TEAL, stroke_width=6).shift(UP * 1.6)))
        tablet = stage(P.clay_tablet(1.6))
        lcoin = stage(P.lydian_coin(0.9))
        rec = stage(P.receipt("CLAIM: 100 GOLD", width=2.6))
        bar = P.gold_bar(1.4).move_to(UP * 0.0 + RIGHT * 1.5)
        note = P.banknote("$", width=1.6).move_to(UP * 0.0 + LEFT * 1.5)
        chained = VGroup(note, P.chain(note.get_right(), bar.get_left(), link_w=0.32), bar).move_to(UP * 0.5)
        phone = stage(P.phone_banking("$10,000.00", width=1.7))
        ledger = P.t_account(10.0, 5.2)
        ledger.scale(0.5)
        ledger.left_slot, ledger.right_slot = ledger[1].get_center() + DOWN * 1.0, ledger[2].get_center() + DOWN * 1.0
        stage(ledger)
        ledger.left_slot, ledger.right_slot = ledger[1].get_center() + DOWN * 1.0, ledger[2].get_center() + DOWN * 1.0
        ledger.add(bold("+ $10,000", size=24, color=GREEN).move_to(ledger.left_slot + DOWN * 0.1),
                   bold("+ $10,000", size=24, color=GREEN).move_to(ledger.right_slot + DOWN * 0.1))
        bask = VGroup(P.basket(2.4), P.price_tag("$100", color=GOLD, size=28).shift(RIGHT * 1.7 + UP * 0.9))
        stage(bask)

        self.cur = hero

        def morph(target):
            anim = ReplacementTransform(self.cur, target)
            self.cur = target
            return anim

        with self.voiceover(text="It began as a promise people agreed to honour, like a stone at the bottom of the sea.") as tr:
            b = Beats(tr)
            self.sfx("shimmer")
            self.play(morph(rai), light(0), run_time=b(0.45))
            self.drift(tr)
        steps = [(tablet, 0, "It was a record of debt, pressed into clay."),
                 (lcoin, 1, "A coin stamped by a king."),
                 (rec, 3, "A receipt for gold in a goldsmith's vault.")]
        for target, idx, line in steps:
            with self.voiceover(text=line) as tr:
                b = Beats(tr)
                self.sfx("shimmer")
                self.play(morph(target), light(idx), run_time=b(0.55))
                self.drift(tr)
        with self.voiceover(text="It was tied to gold, until it wasn't.") as tr:
            b = Beats(tr)
            self.play(morph(chained), light(4), run_time=b(0.4))
            links = chained[1]
            self.sfx("snap")
            self.play(*[l.animate.shift(DOWN * np.random.uniform(0.5, 1.5)).set_opacity(0) for l in links], light(5), run_time=b(0.35))
        with self.voiceover(text="Today it's mostly a number, created when banks lend, and destroyed when loans are repaid.") as tr:
            b = Beats(tr)
            self.sfx("shimmer")
            self.play(morph(phone), light(6), run_time=b(0.35))
            self.play(morph(ledger), run_time=b(0.35))
            self.drift(tr)
        rising = VGroup(*[P.price_tag(t, color=RED, size=28, text_color=WHITE).move_to(bask[1]) for t in ("$110", "$122", "$134")])
        with self.voiceover(text="And every year, quietly, it buys a little less.") as tr:
            b = Beats(tr)
            self.play(morph(bask), run_time=b(0.3))
            for r in rising:
                self.play_sfx("tick", Transform(bask[1], r), run_time=b(0.12))
            self.play(frame.animate.scale(1.08), run_time=b(0.15))
        self.wait(0.6)
        self.journey_bits = VGroup(bask, tl, marks)

    # ------------------------------------------------------------------ 12.2
    def lessons(self):
        items = [(P.rai_stone(0.35), "MONEY RUNS ON TRUST", "Money runs on trust."),
                 (P.bank_building(0.8), "BANKS CREATE MOST MONEY, WITHIN LIMITS", "Most of it is created by banks, inside rules."),
                 (P.banknote("$", width=0.9), "INFLATION ERODES IDLE CASH", "Inflation is a slow, steady tax on money that sits still."),
                 (P.lightbulb(0.7), "UNDERSTANDING IS PROTECTION", "And the only real protection is understanding.")]
        rows = VGroup()
        with self.voiceover(text="So here's what to take with you.") as tr:
            b = Beats(tr)
            self.play(Restore(self.camera.frame), FadeOut(self.everything()), run_time=b(0.5))
            self.drift(tr)
        for i, (icon, label, line) in enumerate(items):
            icon.scale_to_fit_height(0.6)
            row = VGroup(icon, bold(label, size=H3 - 4, color=WHITE)).arrange(RIGHT, buff=0.4)
            with self.voiceover(text=line) as tr:
                b = Beats(tr)
                if rows:
                    self.play(rows.animate.shift(UP * 1.05), run_time=b(0.15))
                    self.play(rows[-1][1].animate.set_color(GREY), run_time=0.01)
                row.move_to(DOWN * 1.2)
                self.play_sfx("swish", FadeIn(row, shift=UP * 0.4), run_time=b(0.3))
                self.play_sfx("chime" if i == 3 else "ding", Indicate(row[0], color=GOLD, scale_factor=1.3), run_time=b(0.25))
                rows.add(row)
        self.wait(0.8)
        self.rows = rows

    # ------------------------------------------------------------------ 12.3
    def closing(self):
        q_lines = ["IF YOU UNDERSTAND HOW MONEY WORKS,", "WILL YOU LOOK AT YOUR MONEY", "THE SAME WAY AGAIN?"]
        question = VGroup(*[bold(t, size=H2, color=GOLD) for t in q_lines]).arrange(DOWN, buff=0.25).move_to(UP * 0.6)
        if question.width > 12.4:
            question.scale_to_fit_width(12.4)
        with self.voiceover(text="Now that you know how money works, will you look at yours the same way again?") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.rows, shift=UP * 0.4), run_time=b(0.2))
            self.sfx("boom", gain=-12)
            self.play(Write(question), run_time=b(0.7))
        self.wait(3.0)  # let the question land

        bill = P.dollar_bill(6.0).set_opacity(0.12).move_to(UP * 0.6)
        line = VGroup(txt("Money was never just paper.", size=BODY, color=WHITE),
                      txt("It's an agreement between all of us.", size=BODY, color=WHITE)).arrange(DOWN, buff=0.15)
        line.next_to(question, DOWN, buff=0.6)
        with self.voiceover(text="Money was never just paper. It's an agreement between all of us. The more you understand it, "
                                 "the better you can use it.") as tr:
            b = Beats(tr)
            self.add(bill)
            self.bring_to_front(question)
            bill.shift(LEFT * 9)
            self.sfx("whoosh", gain=-16)
            self.play(bill.animate.shift(RIGHT * 9).rotate(0.0), run_time=b(0.35))
            self.play(FadeIn(line, shift=UP * 0.2), run_time=b(0.3))
            self.drift(tr)

        # End card
        btn_txt = bold("SUBSCRIBE", size=BODY, color=WHITE)
        btn = VGroup(RoundedRectangle(width=btn_txt.width + 0.9, height=0.8, corner_radius=0.4, stroke_color=WHITE, stroke_width=3,
                                      fill_opacity=0), btn_txt)
        handle = txt(CHANNEL, size=SMALL, color=GREY)
        left = VGroup(btn, handle).arrange(DOWN, buff=0.25).move_to(LEFT * 3.4 + DOWN * 0.2)
        next_frame = VGroup(RoundedRectangle(width=4.8, height=2.7, corner_radius=0.15, stroke_color=GREY, stroke_width=2,
                                             fill_color=BG2, fill_opacity=1),
                            txt("PART 2", size=SMALL, color=GOLD)).move_to(RIGHT * 3.0 + DOWN * 0.2)
        next_frame[1].move_to(next_frame[0].get_corner(UL) + RIGHT * 0.75 + DOWN * 0.35)
        with self.voiceover(text="In part two, we'll look at where that money should actually go. If you'd like to see it, subscribe, "
                                 "and I'll see you there.") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(question, line)), bill.animate.set_opacity(0.06), run_time=b(0.2))
            self.play(FadeIn(next_frame, shift=LEFT * 0.3), run_time=b(0.15))
            self.play(FadeIn(left, shift=UP * 0.2), run_time=b(0.15))
            self.play_sfx("pop", btn.animate(rate_func=there_and_back).scale(1.08), run_time=b(0.15))
            self.drift(tr)
        self.wait(1.5)
        self.play(FadeOut(self.everything()), run_time=1.5)
        self.wait(1.0)
