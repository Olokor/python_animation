"""Chapter 8: How banks create money today."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403


class Chapter08(DocScene):
    chapter_number = 8
    chapter_title = "HOW BANKS CREATE MONEY TODAY"

    def construct(self):
        self.chapter_intro()
        self.the_myth()
        self.the_loan()
        self.balance_sheet()
        self.the_limits()

    # ------------------------------------------------------------------ 8.1
    def the_myth(self):
        saver = C.sam(0.8).move_to(LEFT * 5 + DOWN * 0.3)
        bank = P.bank_building(2.2).move_to(DOWN * 0.1)
        borrower = C.dev(0.8).move_to(RIGHT * 5 + DOWN * 0.3)
        labels = VGroup(*[txt(t, size=SMALL, color=GREY).next_to(m, DOWN, buff=0.25)
                          for t, m in (("SAVER", saver), ("BANK", bank), ("BORROWER", borrower))])
        a1 = Arrow(saver.get_right(), bank.get_left(), buff=0.3, color=GOLD, stroke_width=6)
        a2 = Arrow(bank.get_right(), borrower.get_left(), buff=0.3, color=GOLD, stroke_width=6)
        diagram = VGroup(saver, bank, borrower, labels, a1, a2)
        coins = VGroup(*[P.coin(0.15, label=None) for _ in range(4)])

        with self.voiceover(text="Here's what most people think a bank does. You deposit your savings. The bank keeps some, "
                                 "and lends the rest out to someone else.") as tr:
            b = Beats(tr)
            self.play(FadeIn(saver, shift=RIGHT * 0.3), FadeIn(bank, shift=UP * 0.3), FadeIn(borrower, shift=LEFT * 0.3),
                      FadeIn(labels), run_time=b(0.2))
            self.play(GrowArrow(a1), run_time=b(0.1))
            for c in coins:
                c.move_to(saver.get_right())
            self.sfx("coin")
            self.play(LaggedStart(*[c.animate.move_to(bank.get_center()) for c in coins], lag_ratio=0.2), run_time=b(0.2))
            self.play(GrowArrow(a2), run_time=b(0.1))
            self.play(LaggedStart(*[c.animate.move_to(borrower.get_left()) for c in coins[1:]], lag_ratio=0.2), run_time=b(0.2))

        with self.voiceover(text="It's an understandable picture. It's also mostly backwards.") as tr:
            b = Beats(tr)
            self.play(Indicate(diagram, color=WHITE, scale_factor=1.02), run_time=b(0.3))
            cross = Cross(diagram, stroke_color=RED, stroke_width=10)
            self.play(VGroup(diagram, coins).animate.rotate(PI).set_opacity(0.25), run_time=b(0.35))
            self.play_sfx("stamp", Create(cross), run_time=b(0.2))

        doc = P.document_icon().scale(0.8).move_to(LEFT * 3.5)
        key = VGroup(bold("LOANS", size=H1, color=GOLD), bold("CREATE", size=H1, color=WHITE),
                     bold("DEPOSITS", size=H1, color=GOLD)).arrange(DOWN, buff=0.15).move_to(RIGHT * 2.5)
        with self.voiceover(text="In 2014, the Bank of England published a paper explaining it plainly. When a commercial bank makes a loan, "
                                 "it doesn't hand over someone else's savings. It creates a brand new deposit.") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(diagram, coins, cross)), run_time=b(0.1))
            self.play_sfx("paper", FadeIn(doc, shift=RIGHT * 1.0), run_time=b(0.15))
            self.play(Circumscribe(doc, color=GOLD), run_time=b(0.15))
            for w in key:
                self.play_sfx("impact", FadeIn(w, scale=1.3), run_time=b(0.1))
            self.drift(tr)
        self.play(FadeOut(doc), FadeOut(key), run_time=0.6)

    # ------------------------------------------------------------------ 8.2
    def the_loan(self):
        frame = self.camera.frame
        wall = Rectangle(width=16, height=9, fill_color=ManimColor("#101C33"), fill_opacity=1, stroke_width=0)
        floor = Rectangle(width=16, height=2, fill_color=ManimColor("#0C1528"), fill_opacity=1, stroke_width=0).move_to(DOWN * 3.5)
        sign = VGroup(P.bank_building(0.7, BLUE), bold("CITY BANK", size=BODY, color=WHITE)).arrange(RIGHT, buff=0.25).move_to([0, 3.1, 0])
        desk = RoundedRectangle(width=4.2, height=1.3, corner_radius=0.1, fill_color=ManimColor("#22314F"), fill_opacity=1,
                                stroke_width=0).move_to([2.2, -1.9, 0])
        banker = C.banker(0.9).move_to([3.3, -0.9, 0])
        mon = P.monitor(2.4).move_to([1.5, -0.4, 0])
        maya = C.maya(0.9).move_to([-8, -1.8, 0])
        lobby = VGroup(wall, floor, sign)

        with self.voiceover(text="Let's watch it happen. Maya walks into a bank and asks for a ten thousand dollar loan.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeIn(lobby), FadeIn(banker), FadeIn(desk), FadeIn(mon), run_time=b(0.2))
            self.add(maya)
            self.play(maya.walk_to([-1.6, -1.8, 0]), run_time=b(0.45))
            req = P.price_tag("LOAN: $10,000", color=GOLD, size=BODY).next_to(maya, UP, buff=0.3)
            self.play_sfx("pop", FadeIn(req, shift=UP * 0.2), run_time=b(0.12))

        scr = mon.screen
        checks = VGroup(*[VGroup(bold("✓", size=26, color=GREEN), txt(t, size=20, color=WHITE)).arrange(RIGHT, buff=0.15)
                          for t in ("INCOME", "CREDIT HISTORY", "APPROVED")]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        checks.move_to(scr)
        with self.voiceover(text="The bank checks her income and credit history. She's approved.") as tr:
            b = Beats(tr)
            for c in checks:
                self.play_sfx("blip", FadeIn(c, shift=RIGHT * 0.2), run_time=b(0.2))
            self.play_sfx("ding", Indicate(checks[2], color=GREEN), banker.nod(), run_time=b(0.2))

        ph = P.phone_banking("$0.00", width=2.6).move_to(ORIGIN)
        bal = ValueTracker(0)
        live = self.counter(bal, lambda v: money(v, 2), ph.balance.get_center(), size=40, color=WHITE)
        toast = VGroup(RoundedRectangle(width=2.2, height=0.6, corner_radius=0.15, fill_color=GREEN, fill_opacity=1, stroke_width=0),
                       bold("+$10,000", size=26, color=ManimColor("#0A0F1C")))
        toast[1].move_to(toast[0])
        toast.next_to(ph, RIGHT, buff=0.3).shift(UP * 1.6)
        other = VGroup(txt("Another customer", size=20, color=GREY), bold("$4,200.00", size=BODY, color=WHITE)).arrange(DOWN, buff=0.08)
        vault = VGroup(P.vault_door(0.6), P.lock_icon(0.4, RED)).arrange(RIGHT, buff=0.3)
        side = VGroup(other, vault).arrange(DOWN, buff=0.5).move_to(LEFT * 4.6)
        with self.voiceover(text="Now watch her account. Zero. Then ten thousand dollars.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeOut(VGroup(lobby, banker, desk, mon, checks, maya, req)),
                      FadeIn(ph, scale=0.6), run_time=b(0.25))
            self.remove(ph.balance)
            self.add(live)
            self.wait(b(0.15))
            self.sfx("riser", gain=-18)
            self.play(bal.animate.set_value(10000), run_time=b(0.4), rate_func=rush_into)
            self.play_sfx("ding", FadeIn(toast, shift=LEFT * 0.3), run_time=b(0.12))

        with self.voiceover(text="No vault was opened. No one else's balance went down. The money is new.") as tr:
            b = Beats(tr)
            self.play(FadeIn(other, shift=RIGHT * 0.3), run_time=b(0.15))
            self.play(Indicate(other[1], color=WHITE), run_time=b(0.15))
            self.play(FadeIn(vault, shift=RIGHT * 0.3), run_time=b(0.15))
            self.play(Wiggle(vault[1]), run_time=b(0.15))
            new_tag = bold("NEW", size=H3, color=GREEN).next_to(ph, UP, buff=0.25)
            self.play_sfx("pop", FadeIn(new_tag, scale=1.5), run_time=b(0.12))
        live.clear_updaters()
        self.phone_bits = VGroup(ph, live, toast, side, new_tag)
        self.ph = ph

    # ------------------------------------------------------------------ 8.3
    def balance_sheet(self):
        frame = self.camera.frame
        sheet = P.t_account(11.0, 5.2).move_to(DOWN * 0.2)
        self.sfx("whoosh")
        self.play(frame.animate.scale(0.3).move_to(self.ph.screen), run_time=0.9)
        self.purge(self.phone_bits)
        frame.scale(1 / 0.3).move_to(ORIGIN)

        with self.voiceover(text="Here's what happened inside the bank's books. Two entries, at the same moment.") as tr:
            b = Beats(tr)
            self.play(FadeIn(sheet[0]), run_time=b(0.15))
            self.play_sfx("swish", FadeIn(sheet[1:5], lag_ratio=0.2), Create(sheet[5]), run_time=b(0.35))
            self.drift(tr)

        left = VGroup(bold("+ $10,000", size=H3, color=GREEN), txt("LOAN TO MAYA", size=BODY, color=WHITE)).arrange(DOWN, buff=0.12)
        right = VGroup(bold("+ $10,000", size=H3, color=GREEN), txt("MAYA'S DEPOSIT", size=BODY, color=WHITE)).arrange(DOWN, buff=0.12)
        left.move_to(sheet.left_slot)
        right.move_to(sheet.right_slot)
        subl = txt("receivable: Maya owes the bank", size=SMALL - 4, color=GREY).next_to(left, DOWN, buff=0.2)
        subr = txt("the bank owes Maya", size=SMALL - 4, color=GREY).next_to(right, DOWN, buff=0.2)
        with self.voiceover(text="On the asset side: a ten thousand dollar loan. Maya now owes the bank money, "
                                 "and that promise is valuable to the bank.") as tr:
            b = Beats(tr)
            self.play_sfx("pop", Write(left), run_time=b(0.3))
            self.play(FadeIn(subl), run_time=b(0.2))
            self.drift(tr)
        with self.voiceover(text="On the liability side: a ten thousand dollar deposit. The bank now owes Maya money she can spend.") as tr:
            b = Beats(tr)
            self.play_sfx("pop", Write(right), run_time=b(0.3))
            self.play(FadeIn(subr), run_time=b(0.2))
            self.drift(tr)

        tl, tr_ = ValueTracker(0), ValueTracker(0)
        tot_l = self.counter(tl, lambda v: f"TOTAL {money(v)}", sheet.left_total, size=BODY, color=GOLD)
        tot_r = self.counter(tr_, lambda v: f"TOTAL {money(v)}", sheet.right_total, size=BODY, color=GOLD)
        bracket = ArcBetweenPoints(left.get_top() + UP * 0.15, right.get_top() + UP * 0.15, angle=-0.6, color=GOLD, stroke_width=4)
        bl = bold("created together", size=SMALL, color=GOLD).next_to(bracket, UP, buff=0.08)
        with self.voiceover(text="Both sides grow together. That's how new money enters the economy. And when Maya repays the loan, "
                                 "the process runs in reverse, and that money disappears.") as tr:
            b = Beats(tr)
            self.add(tot_l, tot_r)
            self.sfx("tick")
            self.play(tl.animate.set_value(10000), tr_.animate.set_value(10000), run_time=b(0.2))
            self.play_sfx("shimmer", Create(bracket), FadeIn(bl), run_time=b(0.15))
            rev = CurvedArrow(right.get_bottom() + DOWN * 0.6, left.get_bottom() + DOWN * 0.6, angle=-0.8, color=RED)
            self.play(Create(rev), run_time=b(0.12))
            self.sfx("whoosh_rev")
            self.play(VGroup(left, right, subl, subr).animate.set_opacity(0.15), tl.animate.set_value(0), tr_.animate.set_value(0),
                      run_time=b(0.25))
            gone = bold("repayment destroys money", size=BODY, color=RED).next_to(sheet, DOWN, buff=0.25)
            self.play(FadeIn(gone), run_time=b(0.1))
        tot_l.clear_updaters()
        tot_r.clear_updaters()
        self.sheet_bits = VGroup(sheet, left, right, subl, subr, tot_l, tot_r, bracket, bl, rev, gone)

    # ------------------------------------------------------------------ 8.4
    def the_limits(self):
        bank = P.bank_building(1.8).move_to([-5.6, 0.6, 0])
        pipe = Line([-4.6, 0.3, 0], [5.6, 0.3, 0], color=BG3, stroke_width=28)
        econ = VGroup(P.skyline(2.0, BG3).scale(0.7)).move_to([6.3, 0.9, 0])
        flow_lab = txt("NEW DEPOSITS", size=SMALL - 2, color=GOLD).next_to(pipe.get_start(), DOWN, buff=0.35, aligned_edge=LEFT)
        self.flow_t = ValueTracker(0)
        self.flow_w = ValueTracker(18)
        particles = VGroup(*[Dot(radius=0.07, color=GOLD) for _ in range(16)])

        def place(m):
            t = self.flow_t.get_value()
            width = self.flow_w.get_value() / 100
            for i, d in enumerate(m):
                a = (t * 0.25 + i / len(m)) % 1
                d.move_to(pipe.point_from_proportion(a) + UP * np.sin(i * 2.3) * width)
        particles.add_updater(place)
        ticker = Mobject()
        ticker.add_updater(lambda m, dt: self.flow_t.increment_value(dt))

        with self.voiceover(text="So can banks just type in any number they like? No.") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.sheet_bits), run_time=b(0.2))
            self.play(FadeIn(bank), Create(pipe), FadeIn(econ), FadeIn(flow_lab), run_time=b(0.3))
            self.add(ticker, particles)
            self.drift(tr)

        valves = [("CAPITAL", P.shield(0.5)), ("LIQUIDITY", P.drop(0.5)), ("CREDIT RISK", P.warning(0.5)),
                  ("DEMAND", P.person_q(0.55)), ("POLICY RATE", P.percent_dial(0.55)), ("REGULATION", P.gavel(0.55))]
        vmobs = VGroup()
        for i, (name, icon) in enumerate(valves):
            x = -3.2 + i * 1.65
            ring = Circle(radius=0.32, fill_color=BG2, fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to([x, 0.3, 0])
            stem = Line(ring.get_top(), ring.get_top() + UP * 0.4, color=WHITE, stroke_width=3)
            icon.scale_to_fit_height(0.5).next_to(stem, UP, buff=0.1)
            lab = bold(name, size=18, color=WHITE).next_to(ring, DOWN, buff=0.5 if i % 2 == 0 else 1.0)
            vmobs.add(VGroup(ring, stem, icon, lab))

        blocks = [
            ("Each loan has to be backed by the bank's own capital, so it can absorb losses. The bank must hold enough liquid assets "
             "to pay depositors who move money away. Lending to people who won't repay loses money.", (0, 1, 2)),
            ("Banks also need willing borrowers, and the central bank's interest rate makes borrowing cheaper or more expensive. "
             "On top of all that sit regulators.", (3, 4, 5)),
        ]
        for text, idxs in blocks:
            with self.voiceover(text=text) as tr:
                b = Beats(tr)
                for i in idxs:
                    self.play_sfx("pop", FadeIn(vmobs[i], shift=DOWN * 0.3), self.flow_w.animate.set_value(18 - (i + 1) * 2.6),
                                  run_time=b(0.15))
                    self.wait(b(0.12))
                self.drift(tr)

        fence = P.fence(12.0, 3.4, GREY).move_to([0.3, 0.2, 0])
        fence_box = SurroundingRectangle(VGroup(pipe, vmobs), buff=0.4, corner_radius=0.2, color=GREY, stroke_width=3)
        motto = bold("REAL, BUT FENCED IN", size=H2, color=WHITE).to_edge(UP, buff=0.5)
        with self.voiceover(text="Money creation is real. But it's fenced in.") as tr:
            b = Beats(tr)
            self.play_sfx("impact", Create(fence_box), run_time=b(0.3))
            self.play(Write(motto), run_time=b(0.4))
        self.wait(0.5)

        particles.clear_updaters()
        ticker.clear_updaters()
        loan_doc = P.receipt("LOAN · $10,000", width=2.6, seal=BLUE).move_to(ORIGIN)
        self.sfx("whoosh_rev")
        self.play(FadeOut(VGroup(bank, pipe, econ, flow_lab, vmobs, fence_box, motto)),
                  ReplacementTransform(particles, loan_doc), run_time=1.0)
        self.wait(0.5)
        self.chapter_outro()
