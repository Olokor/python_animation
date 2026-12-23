"""Chapter 9: Understanding interest and debt."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

PRINCIPAL = 10_000
RATE = 0.08 / 12
N = 36
PMT = PRINCIPAL * RATE / (1 - (1 + RATE) ** -N)          # 313.36


def balance(k: float) -> float:
    """Outstanding balance after k monthly payments (exact amortization formula)."""
    g = (1 + RATE) ** k
    return max(0.0, PRINCIPAL * g - PMT * (g - 1) / RATE)


def interest_in_month(m: int) -> float:
    return balance(m - 1) * RATE


class Chapter09(DocScene):
    chapter_number = 9
    chapter_title = "UNDERSTANDING INTEREST AND DEBT"

    def construct(self):
        self.chapter_intro()
        self.loan_terms()
        self.amortization()
        self.circulation()

    # ------------------------------------------------------------------ 9.1
    def loan_terms(self):
        rows = VGroup(*[VGroup(txt(k, size=SMALL, color=GREY), bold(v, size=H3, color=WHITE)).arrange(DOWN, buff=0.12)
                        for k, v in (("PRINCIPAL", "$10,000"), ("RATE", "8% / yr"), ("TERM", "36 months"))]).arrange(RIGHT, buff=0.9)
        card = RoundedRectangle(width=rows.width + 1.2, height=2.2, corner_radius=0.2, fill_color=BG2, fill_opacity=1,
                                stroke_color=BLUE, stroke_width=3).move_to(UP * 1.6 + RIGHT * 0.6)
        rows.move_to(card)
        maya = C.maya(0.8).move_to([-5.6, -0.4, 0])
        with self.voiceover(text="Back to Maya's loan. Ten thousand dollars at eight percent a year, repaid monthly over three years.") as tr:
            b = Beats(tr)
            self.play(FadeIn(maya, shift=RIGHT * 0.3), FadeIn(card, scale=0.9), run_time=b(0.2))
            for r in rows:
                self.play_sfx("pop", FadeIn(r, shift=UP * 0.2), run_time=b(0.15))
            self.drift(tr)

        pay = ValueTracker(0)
        pay_lab = txt("MONTHLY PAYMENT", size=SMALL, color=GREY).move_to(DOWN * 0.4)
        pay_val = self.counter(pay, lambda v: f"≈ {money(v, 2)}", DOWN * 1.1, size=H2, color=GOLD)
        with self.voiceover(text="That gives her a monthly payment of about three hundred and thirteen dollars.") as tr:
            b = Beats(tr)
            self.play(FadeIn(pay_lab), run_time=b(0.15))
            self.add(pay_val)
            self.sfx("tick")
            self.play(pay.animate.set_value(PMT), run_time=b(0.5))
            self.play(Circumscribe(pay_val, color=GOLD), run_time=b(0.25))
        pay_val.clear_updaters()

        total = PMT * N
        interest = total - PRINCIPAL
        full_w = 10.0
        seg_p = Rectangle(width=full_w * PRINCIPAL / total, height=0.7, fill_color=BLUE, fill_opacity=1, stroke_width=0)
        seg_i = Rectangle(width=full_w * interest / total, height=0.7, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        bar = VGroup(seg_p, seg_i).arrange(RIGHT, buff=0).move_to(DOWN * 2.6)
        lab_p = bold("PRINCIPAL $10,000", size=SMALL - 2, color=WHITE).move_to(seg_p)
        lab_i = bold(f"INTEREST ≈ {money(interest)}", size=SMALL - 4, color=GOLD).next_to(seg_i, UP, buff=0.12)
        lab_t = bold(f"TOTAL ≈ {money(total)}", size=BODY, color=WHITE).next_to(bar, DOWN, buff=0.2)
        with self.voiceover(text="Three hundred and thirteen, times thirty-six months, is about eleven thousand two hundred and eighty dollars. "
                                 "The extra twelve hundred and eighty is interest. The price of borrowing.") as tr:
            b = Beats(tr)
            self.play(VGroup(pay_lab, pay_val).animate.shift(UP * 0.2), run_time=b(0.08))
            self.play(GrowFromEdge(seg_p, LEFT), FadeIn(lab_p), run_time=b(0.25))
            self.play_sfx("coin", GrowFromEdge(seg_i, LEFT), FadeIn(lab_i, shift=DOWN * 0.1), run_time=b(0.2))
            self.play(FadeIn(lab_t, shift=UP * 0.1), run_time=b(0.15))
            self.play(Indicate(VGroup(seg_i, lab_i), color=GOLD), run_time=b(0.15))
        self.terms = VGroup(card, rows, pay_lab, pay_val, lab_p, lab_i, lab_t, maya)
        self.bar = bar

    # ------------------------------------------------------------------ 9.2
    def amortization(self):
        axes = Axes(x_range=[0, 36, 6], y_range=[0, 10000, 2500], x_length=9.0, y_length=3.6,
                    axis_config={"color": GREY, "stroke_width": 2, "include_ticks": True, "include_numbers": False},
                    tips=False).move_to(UP * 1.1 + RIGHT * 0.6)
        xl = VGroup(*[txt(str(m), size=20, color=GREY).next_to(axes.c2p(m, 0), DOWN, buff=0.12) for m in range(0, 37, 6)])
        yl = VGroup(*[txt(f"${v / 1000:g}k", size=20, color=GREY).next_to(axes.c2p(0, v), LEFT, buff=0.12) for v in range(0, 10001, 2500)])
        x_title = txt("MONTH", size=20, color=GREY).next_to(axes.x_axis, DOWN, buff=0.45)
        y_title = txt("BALANCE OWED", size=20, color=RED).next_to(axes, UP, buff=0.15).align_to(axes, LEFT)

        with self.voiceover(text="Each payment does two jobs. Part of it covers the interest that's built up that month. "
                                 "The rest pays down the original loan, the principal.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeOut(self.terms), self.bar.animate.stretch_to_fit_width(axes.x_axis.width).stretch_to_fit_height(0.05)
                      .move_to(axes.x_axis), run_time=b(0.2))
            self.play(Create(axes), FadeIn(xl), FadeIn(yl), FadeIn(x_title), FadeIn(y_title), FadeOut(self.bar), run_time=b(0.25))
            legend = VGroup(VGroup(Square(0.22, fill_color=GOLD, fill_opacity=1, stroke_width=0), txt("interest", size=22)).arrange(RIGHT, buff=0.12),
                            VGroup(Square(0.22, fill_color=BLUE, fill_opacity=1, stroke_width=0), txt("principal", size=22)).arrange(RIGHT, buff=0.12)
                            ).arrange(RIGHT, buff=0.5).next_to(axes, UP, buff=0.15).align_to(axes, RIGHT)
            self.play(FadeIn(legend), run_time=b(0.15))
            self.drift(tr)

        # Monthly payment bars under the chart: gold (interest) on top of blue (principal)
        bars = VGroup()
        unit = 1.4 / PMT
        for m in range(1, N + 1):
            i_amt = interest_in_month(m)
            p_amt = PMT - i_amt
            x = axes.c2p(m - 0.5, 0)[0]
            pb = Rectangle(width=0.18, height=p_amt * unit, fill_color=BLUE, fill_opacity=1, stroke_width=0)
            ib = Rectangle(width=0.18, height=max(0.005, i_amt * unit), fill_color=GOLD, fill_opacity=1, stroke_width=0)
            pb.move_to([x, -1.65 - 1.4 + pb.height / 2, 0])
            ib.next_to(pb, UP, buff=0)
            bars.add(VGroup(pb, ib))

        k = ValueTracker(0)
        curve = always_redraw(lambda: axes.plot(balance, x_range=[0, max(0.01, k.get_value())], color=RED, stroke_width=5))
        dot = always_redraw(lambda: Dot(axes.c2p(k.get_value(), balance(k.get_value())), radius=0.08, color=WHITE))
        readout = always_redraw(lambda: bold(money(balance(k.get_value())), size=26, color=WHITE)
                                .next_to(axes.c2p(k.get_value(), balance(k.get_value())), UR, buff=0.12))
        c1 = VGroup(txt("month 1 interest", size=20, color=GREY), bold("$66.67", size=24, color=GOLD)).arrange(DOWN, buff=0.05)
        c36 = VGroup(txt("month 36 interest", size=20, color=GREY), bold("$2.07", size=24, color=GOLD)).arrange(DOWN, buff=0.05)
        c1.next_to(bars[0], DOWN, buff=0.15, aligned_edge=LEFT)
        c36.next_to(bars[-1], DOWN, buff=0.15, aligned_edge=RIGHT)
        with self.voiceover(text="In month one, about sixty-seven dollars of her payment is interest. By the final month, it's barely two.") as tr:
            b = Beats(tr)
            self.play(LaggedStart(*[FadeIn(bb, shift=UP * 0.2) for bb in bars], lag_ratio=0.03), run_time=b(0.35))
            self.play_sfx("pop", FadeIn(c1, shift=RIGHT * 0.2), Indicate(bars[0][1], color=WHITE, scale_factor=1.8), run_time=b(0.2))
            self.play_sfx("pop", FadeIn(c36, shift=LEFT * 0.2), Indicate(bars[-1][1], color=WHITE, scale_factor=1.8), run_time=b(0.2))

        with self.voiceover(text="Watch the outstanding balance. It drops a little faster each month, because less of every payment goes to interest.") as tr:
            b = Beats(tr)
            self.add(curve, dot, readout)
            self.play(k.animate.set_value(36), run_time=b(0.85), rate_func=linear)
        for m in (curve, dot, readout):
            m.clear_updaters()
        self.chart = VGroup(axes, xl, yl, x_title, y_title, legend, bars, c1, c36, curve, dot, readout)

    # ------------------------------------------------------------------ 9.3
    def circulation(self):
        frame = self.camera.frame
        names = ["MAYA", "BANK", "BANK STAFF", "SHOPS", "MAYA'S\nEMPLOYER"]
        icons = [C.maya(0.5), P.bank_building(1.0), C.banker(0.5), P.stall(1.1, ORANGE), P.skyline(2.0, BG3).scale(0.4)]
        R = 2.5
        nodes = VGroup()
        for i, (n, ic) in enumerate(zip(names, icons)):
            ang = PI / 2 - i * TAU / 5
            pos = np.array([np.cos(ang) * R * 1.35, np.sin(ang) * R * 0.95 - 0.2, 0])
            ic.scale_to_fit_height(0.9).move_to(pos)
            lab = bold(n, size=20, color=WHITE).next_to(ic, DOWN, buff=0.1)
            nodes.add(VGroup(ic, lab))
        flows = ["repayment + interest", "wages", "spending", "revenue", "salary"]
        arcs = VGroup()
        flow_labels = VGroup()
        for i in range(5):
            a = nodes[i][0].get_center()
            b_ = nodes[(i + 1) % 5][0].get_center()
            arc = ArcBetweenPoints(a, b_, angle=-0.45, color=GOLD, stroke_width=3, stroke_opacity=0.55)
            arc.scale(0.72, about_point=arc.get_center())
            arcs.add(arc)
            mid = arc.point_from_proportion(0.5)
            out = (mid - np.array([0, -0.2, 0]))
            out = out / np.linalg.norm(out)
            flow_labels.add(txt(flows[i], size=18, color=GOLD).move_to(mid + out * 0.45))

        with self.voiceover(text="Here's a question people often get wrong. If every loan creates only the principal, "
                                 "where does the money to pay interest come from?") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(frame.animate.scale(1.25), FadeOut(self.chart), run_time=b(0.3))
            self.play(frame.animate.scale(1 / 1.25), run_time=b(0.15))
            q = bold("WHERE DOES THE INTEREST COME FROM?", size=H3, color=WHITE)
            self.play(FadeIn(q, shift=UP * 0.2), run_time=b(0.2))
            self.drift(tr)

        self.phase = ValueTracker(0)
        particles = VGroup(*[Dot(radius=0.07, color=GOLD) for _ in range(20)])

        def flow(m):
            t = self.phase.get_value()
            for j, d in enumerate(m):
                s = (t * 0.12 + j / len(m)) % 1
                seg = int(s * 5)
                d.move_to(arcs[seg].point_from_proportion((s * 5) % 1))
        particles.add_updater(flow)
        clock = Mobject()
        clock.add_updater(lambda m, dt: self.phase.increment_value(dt))

        with self.voiceover(text="The answer is that money moves. The bank uses interest income to pay its staff, its suppliers and "
                                 "shareholders, and to cover losses. That money flows back into the economy, into wages and businesses. "
                                 "Some of it ends up in Maya's pay cheque.") as tr:
            b = Beats(tr)
            self.play(FadeOut(q), LaggedStart(*[FadeIn(n, scale=0.7) for n in nodes], lag_ratio=0.15), run_time=b(0.2))
            for i in range(5):
                self.play(Create(arcs[i]), FadeIn(flow_labels[i]), run_time=b(0.08))
            self.add(clock, particles)
            self.sfx("coin", gain=-20)
            self.play(Indicate(nodes[0], color=GOLD, scale_factor=1.1), run_time=b(0.15))
            self.drift(tr, 0.99)

        faucet = VGroup(Arrow(LEFT * 0.8 + UP * 0.6, ORIGIN, color=GREEN, stroke_width=5, buff=0),
                        txt("NEW LOANS", size=20, color=GREEN)).arrange(UP, buff=0.1).move_to([-5.6, 2.6, 0])
        drain = VGroup(Arrow(ORIGIN, RIGHT * 0.8 + DOWN * 0.6, color=RED, stroke_width=5, buff=0),
                       txt("REPAYMENTS", size=20, color=RED)).arrange(DOWN, buff=0.1).move_to([5.6, 2.6, 0])
        with self.voiceover(text="At the same time, new loans are created and old ones repaid. Money is always being born, spent, earned and retired.") as tr:
            b = Beats(tr)
            self.play_sfx("pop", FadeIn(faucet, shift=DOWN * 0.2), run_time=b(0.15))
            self.play_sfx("pop", FadeIn(drain, shift=DOWN * 0.2), run_time=b(0.15))
            self.drift(tr, 0.99)

        motto = bold("MONEY CIRCULATES", size=36, color=GOLD).move_to([0, -0.2, 0])
        with self.voiceover(text="Interest doesn't require someone else to borrow more. It requires money to keep circulating.") as tr:
            b = Beats(tr)
            self.play(Circumscribe(VGroup(nodes, arcs), shape=Circle, color=GOLD, time_width=0.6), run_time=b(0.4))
            self.play_sfx("chime", FadeIn(motto, scale=1.2), run_time=b(0.25))
            self.drift(tr, 0.99)

        particles.clear_updaters()
        clock.clear_updaters()
        self.remove(clock)
        note = P.banknote("$100", width=2.6).move_to(ORIGIN)
        self.sfx("whoosh_rev")
        self.play(FadeOut(VGroup(arcs, flow_labels, faucet, drain, motto)), *[n.animate.move_to(ORIGIN).scale(0.1).set_opacity(0) for n in nodes],
                  ReplacementTransform(particles, note), run_time=1.2)
        self.wait(0.4)
        self.chapter_outro()
