"""Lesson 5: Debt, taxes and leverage. All figures hypothetical and labelled."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *


def street():
    sky = Rectangle(width=24, height=10, fill_color=ManimColor("#17223A"), fill_opacity=1, stroke_width=0)
    far = skyline(30, seed=33, color=ManimColor("#141D31"), hmin=1.4, hmax=3.0).align_to([0, -1.2, 0], DOWN)
    ground = Rectangle(width=24, height=2.8, fill_color=ManimColor("#1F2638"), fill_opacity=1, stroke_width=0).move_to([0, -2.8, 0])
    walk = Rectangle(width=24, height=0.3, fill_color=LINE, fill_opacity=1, stroke_width=0).move_to(ground.get_top())
    return VGroup(sky, far, ground, walk)


def money_stack(label, color, w=1.6):
    notes = VGroup(*[banknote(w, color).shift(UP * i * 0.09) for i in range(5)])
    t = mono(label, 26, color).next_to(notes, UP, buff=0.12)
    return VGroup(notes, t)


def value_bar(value, loan, w_per=0.055, h=0.55):
    """Horizontal bar: loan part (grey) + equity part (gold or red when negative)."""
    total_w = value / 1000 * w_per
    loan_w = loan / 1000 * w_per
    g = VGroup()
    loan_r = Rectangle(width=loan_w, height=h, fill_color=STEEL, fill_opacity=1, stroke_width=0)
    g.add(loan_r)
    eq = value - loan
    if eq >= 0:
        er = Rectangle(width=max(total_w - loan_w, 0.001), height=h, fill_color=GOLD, fill_opacity=1, stroke_width=0)
        er.next_to(loan_r, RIGHT, buff=0)
    else:
        er = Rectangle(width=abs(total_w - loan_w), height=h, fill_color=MONEY_OUT, fill_opacity=0.85, stroke_width=0)
        er.align_to(loan_r, RIGHT).shift(UP * 0)
    g.add(er)
    return g


class L05Leverage(DocScene):
    def construct(self):
        self.chapter_card(5, "Debt, Taxes and Leverage", "f01")
        tg = tag("ILLUSTRATIVE · NOT ADVICE").to_corner(DR, buff=0.3).set_z_index(200)

        # ---------------------------------------------- f02: the deal
        with self.beat("f02") as b:
            st = street()
            neighbours = VGroup(house(ManimColor("#2A3550"), ManimColor("#5B3B4E"), 2.2, 1.6), house(ManimColor("#2A3550"), ManimColor("#3B4E5B"), 2.2, 1.6))
            neighbours[0].move_to([-6.2, -0.75, 0]); neighbours[1].move_to([6.4, -0.75, 0])
            hs = house(w=3.0, h=2.2).move_to([0, -0.4, 0])
            price = VGroup(RoundedRectangle(corner_radius=0.08, width=2.5, height=0.7, fill_color=GOLD, fill_opacity=1, stroke_width=0), mono("$100,000", 30, INK))
            price[1].move_to(price[0])
            price.next_to(hs, UP, buff=0.3)
            jo = jordan(size=2.4, mood="smile").move_to_feet([-3.4, -3.6, 0])
            bk = bank_building(2.4, 2.2).move_to([4.3, -0.55, 0])
            self.play(FadeIn(st), FadeIn(neighbours), FadeIn(hs), FadeIn(tg), run_time=0.8)
            self.play(pop_in(price), run_time=0.4)
            self.play(FadeIn(jo, shift=RIGHT * 0.4), run_time=0.5)
            have = money_stack("$20,000", GOLD, 1.2).next_to(jo, UP, buff=0.2).shift(LEFT * 0.6)
            self.wait(max(0.2, b.d * 0.4 - 1.7))
            self.play(FadeIn(have, shift=UP * 0.2), jo.to(pose="carry"), run_time=0.7)
            self.play(FadeIn(bk, shift=LEFT * 0.5), run_time=0.6)
            lend = money_stack("$80,000", STEEL, 1.2).next_to(bk, UP, buff=0.15)
            self.play(FadeIn(lend, shift=DOWN * 0.2), run_time=0.6)

        # ---------------------------------------------- f03: loan to value
        with self.beat("f03") as b:
            bar = value_bar(100000, 80000).move_to([0, 2.6, 0])
            blab = VGroup(body("Bank's money  $80,000", 18, TEXT, weight=BOLD).next_to(bar[0], DOWN, buff=0.12),
                          body("Jordan  $20,000", 18, GOLD, weight=BOLD).next_to(bar[1], DOWN, buff=0.12))
            blab[1].align_to(bar[1], RIGHT)
            self.play(FadeOut(price), ReplacementTransform(lend[0], bar[0]), FadeOut(lend[1]), run_time=0.8)
            self.play(ReplacementTransform(have[0], bar[1]), FadeOut(have[1]), jo.to(pose="relaxed"), run_time=0.8)
            self.play(FadeIn(blab), run_time=0.4)
            ltv = VGroup(RoundedRectangle(corner_radius=0.12, width=2.6, height=0.7, fill_color=PANEL, fill_opacity=1, stroke_color=BLUE, stroke_width=3),
                         head("LTV 80%", 30, BLUE))
            ltv[1].move_to(ltv[0])
            ltv.next_to(bar, LEFT, buff=0.3)
            self.play(stamp_in(ltv), run_time=0.45)
            self.wait(max(0.3, b.d * 0.4 - 2.4))
            brace = Brace(bar[1], UP, color=GOLD, buff=0.06)
            cush = body("your cushion when prices fall", 18, GOLD, weight=BOLD).next_to(brace, UP, buff=0.06)
            self.play(GrowFromCenter(brace), FadeIn(cush), run_time=0.7)
            eye = VGroup(Ellipse(width=0.8, height=0.42, stroke_color=TEXT, stroke_width=3), Dot(radius=0.11, color=TEXT)).next_to(bk, UP, buff=0.15)
            self.play(FadeIn(eye), Indicate(ltv, color=BLUE), run_time=0.8)

        # ---------------------------------------------- f04: rent comes in
        with self.beat("f04") as b:
            self.play(FadeOut(eye), FadeOut(brace), FadeOut(cush), FadeOut(blab), FadeOut(ltv), FadeOut(bar), FadeOut(bk), FadeOut(neighbours[1]), run_time=0.5)
            scene_ = VGroup(st, neighbours[0], hs, jo)
            self.play(scene_.animate.shift(LEFT * 3.2), run_time=0.8)
            ten = Person(extra_style(ManimColor("#C9A227"), 4, "curly"), mood="smile", size=2.2).move_to_feet([1.6, -3.6, 0])
            self.play(FadeIn(ten, shift=LEFT * 0.4), run_time=0.5)
            panel = RoundedRectangle(corner_radius=0.2, width=5.0, height=5.4, fill_color=PANEL, fill_opacity=0.97, stroke_color=LINE, stroke_width=2).move_to([4.3, 0.2, 0])
            ph = head("MONTHLY", 22, MUTED).move_to(panel.get_top() + DOWN * 0.38)
            rent_l = body("Rent", 20, TEXT, weight=BOLD)
            rent_v = mono("+$1,100", 24, MONEY_IN)
            y0 = panel.get_top()[1] - 0.95
            rent_l.move_to([panel.get_left()[0] + 0.35, y0, 0], aligned_edge=LEFT)
            rent_v.move_to([panel.get_right()[0] - 0.35, y0, 0], aligned_edge=RIGHT)
            self.play(FadeIn(panel), FadeIn(ph), run_time=0.4)
            self.play(flow(ten.top(), rent_v.get_center(), MONEY_IN, n=8, angle=-0.6, run_time=1.4), FadeIn(rent_l), FadeIn(rent_v), run_time=1.4)

        # ---------------------------------------------- f05: the costs
        with self.beat("f05") as b:
            costs = [("Mortgage (7%, 30y)", 532), ("Property tax", 150), ("Insurance", 70), ("Maintenance", 110), ("Vacancy allowance", 88)]
            rows = VGroup()
            per = (b.d - 0.4) / len(costs)
            remain = mono("$1,100", 30, MONEY_IN).move_to([panel.get_right()[0] - 0.35, panel.get_bottom()[1] + 0.5, 0], aligned_edge=RIGHT)
            rl = body("What's left", 20, TEXT, weight=BOLD).move_to([panel.get_left()[0] + 0.35, panel.get_bottom()[1] + 0.5, 0], aligned_edge=LEFT)
            rule = Line(panel.get_left() + RIGHT * 0.3, panel.get_right() + LEFT * 0.3, stroke_color=LINE, stroke_width=2).move_to([panel.get_x(), panel.get_bottom()[1] + 0.95, 0])
            self.play(FadeIn(remain), FadeIn(rl), Create(rule), run_time=0.4)
            left = 1100
            for i, (l, a) in enumerate(costs):
                y = y0 - 0.55 * (i + 1)
                lt = body(l, 18, MUTED, weight=BOLD).move_to([panel.get_left()[0] + 0.35, y, 0], aligned_edge=LEFT)
                vt = mono(f"-${a}", 22, MONEY_OUT).move_to([panel.get_right()[0] - 0.35, y, 0], aligned_edge=RIGHT)
                rows.add(VGroup(lt, vt))
                pipe_end = [panel.get_left()[0] - 0.2, y, 0]
                self.play(FadeIn(lt), FadeIn(vt),
                          flow(hs.get_right(), [hs.get_right()[0] + 1.3, 3.8 - i * 0.5, 0], MONEY_OUT, n=4, angle=0.5, run_time=per * 0.9),
                          count(remain, left, left - a, lambda v: money(v), run_time=per * 0.9, align=RIGHT, color=MONEY_IN),
                          run_time=per * 0.9)
                left -= a
                self.wait(per * 0.1)

        # ---------------------------------------------- f06: net and cash-on-cash
        with self.beat("f06") as b:
            self.play(remain.animate.set_color(GOLD).scale(1.2), Circumscribe(VGroup(rl, remain), color=GOLD), run_time=1.0)
            self.wait(max(0.2, b.d * 0.35 - 1.0))
            eq = fraction("$1,800 a year", "$20,000 put in", "9%", size=26, op="≈")
            eqbox = RoundedRectangle(corner_radius=0.2, width=eq.width + 0.6, height=eq.height + 0.6, fill_color=BG_DEEP, fill_opacity=0.95, stroke_color=GOLD, stroke_width=2)
            VGroup(eqbox, eq).move_to([-2.6, 2.6, 0])
            eq.move_to(eqbox)
            cl = body("cash-on-cash return", 18, MUTED, weight=BOLD).next_to(eqbox, DOWN, buff=0.12)
            self.play(FadeIn(eqbox), Write(eq), run_time=1.6)
            self.play(FadeIn(cl), jo.to(mood="smile"), run_time=0.5)

        # ---------------------------------------------- f07: leverage up
        with self.beat("f07") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            hs2 = house(w=3.0, h=2.2).move_to([-4.4, -0.2, 0])
            vlab = mono("$100,000", 30, TEXT).next_to(hs2, UP, buff=0.4)
            track = Line([-6.2, -2.9, 0], [-2.6, -2.9, 0], stroke_color=LINE, stroke_width=8)
            ticks = VGroup(*[VGroup(Line(UP * 0.12, DOWN * 0.12, stroke_color=MUTED, stroke_width=2), body(t, 15, MUTED).shift(DOWN * 0.32)).move_to(track.point_from_proportion(p) + DOWN * 0.12)
                             for t, p in (("-25%", 0.0), ("0", 0.5), ("+25%", 1.0))])
            knob = Circle(radius=0.16, fill_color=TEXT, fill_opacity=1, stroke_width=0).move_to(track.point_from_proportion(0.5))
            sl_l = body("House value", 18, MUTED, weight=BOLD).next_to(track, UP, buff=0.25)
            eb = value_bar(100000, 80000, w_per=0.06, h=0.7).move_to([2.6, 0.9, 0], aligned_edge=LEFT).shift(LEFT * 2.8)
            anchor_left = eb[0].get_left().copy()
            el = body("Loan $80,000", 18, TEXT, weight=BOLD).next_to(eb[0], DOWN, buff=0.12)
            eq_v = mono("$20,000", 32, GOLD).move_to([2.6, -0.6, 0])
            eq_l = body("Jordan's equity", 18, MUTED, weight=BOLD).next_to(eq_v, UP, buff=0.12)
            ret_v = mono("+0%", 44, MUTED).move_to([2.6, -2.0, 0])
            ret_l = body("on her $20,000", 18, MUTED, weight=BOLD).next_to(ret_v, DOWN, buff=0.12)
            self.play(FadeIn(hs2), FadeIn(vlab), Create(track), FadeIn(ticks), FadeIn(knob), FadeIn(sl_l), run_time=0.8)
            self.play(FadeIn(eb), FadeIn(el), FadeIn(eq_l), FadeIn(eq_v), FadeIn(ret_v), FadeIn(ret_l), run_time=0.6)

            def set_value(pct, rt):
                v = 100000 * (1 + pct)
                nb = value_bar(v, 80000, w_per=0.06, h=0.7)
                nb.shift(anchor_left - nb[0].get_left())
                eqv = v - 80000
                r = eqv / 20000 - 1
                col = GOLD if eqv >= 0 else MONEY_OUT
                rc = MONEY_IN if r > 0 else (MONEY_OUT if r < 0 else MUTED)
                self.play(knob.animate.move_to(track.point_from_proportion(0.5 + pct * 2)),
                          hs2.animate.scale_to_fit_width(3.0 * (1 + pct)).align_to(hs2, DOWN),
                          Transform(eb, nb),
                          count(vlab, vlab_val[0], v, lambda x: money(x), run_time=rt),
                          count(eq_v, eq_val[0], eqv, lambda x: money(x), run_time=rt, color=col),
                          count(ret_v, ret_val[0], r * 100, lambda x: f"{x:+.0f}%", run_time=rt, color=rc),
                          run_time=rt)
                vlab_val[0], eq_val[0], ret_val[0] = v, eqv, r * 100

            vlab_val, eq_val, ret_val = [100000], [20000], [0]
            self.wait(max(0.2, b.d * 0.2))
            set_value(0.10, 2.0)
            self.play(Circumscribe(ret_v, color=MONEY_IN), run_time=0.8)

        # ---------------------------------------------- f08: leverage down
        with self.beat("f08") as b:
            set_value(-0.10, 2.2)
            self.wait(max(0.3, b.d * 0.3 - 2.2))
            set_value(-0.25, 2.0)
            zone = VGroup(stamp("NEGATIVE EQUITY", MONEY_OUT, 28)).next_to(eb, UP, buff=0.25)
            self.play(stamp_in(zone), run_time=0.45)
            owe = body("owes $80,000 on a $75,000 house", 18, MONEY_OUT, weight=BOLD).next_to(ret_l, DOWN, buff=0.2)
            self.play(FadeIn(owe), run_time=0.5)

        # ---------------------------------------------- f09: the two lines
        with self.beat("f09") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            ax = Axes(x_range=[-30, 30, 10], y_range=[-100, 150, 50], x_length=8.4, y_length=5.4, tips=False,
                      axis_config=dict(color=MUTED, stroke_width=2, include_numbers=False)).move_to([0.6, -0.3, 0])
            xl = VGroup(*[body(f"{x:+d}%" if x else "0", 15, MUTED).next_to(ax.c2p(x, 0), DOWN, buff=0.1) for x in (-30, -20, -10, 10, 20, 30)])
            yl = VGroup(*[body(f"{y:+d}%" if y else "0", 15, MUTED).next_to(ax.c2p(-30, y), LEFT, buff=0.12) for y in (-100, -50, 50, 100, 150)])
            grid = VGroup(*[DashedLine(ax.c2p(-30, y), ax.c2p(30, y), stroke_color=LINE, stroke_width=1, dash_length=0.08) for y in (-100, -50, 50, 100, 150)])
            xt = body("House value change", 17, MUTED, weight=BOLD).next_to(ax, DOWN, buff=0.5)
            yt = body("Return on your own cash", 17, MUTED, weight=BOLD).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(grid), FadeIn(xt), FadeIn(yt), run_time=1.0)
            no_loan = ax.plot(lambda x: x, x_range=[-30, 30], color=STEEL, stroke_width=6)
            lev = ax.plot(lambda x: 5 * x, x_range=[-20, 30], color=GOLD, stroke_width=6)
            nl = body("No loan", 18, STEEL, weight=BOLD).next_to(ax.c2p(30, 30), RIGHT, buff=0.1)
            ll = body("80% loan (5x)", 18, GOLD, weight=BOLD).next_to(ax.c2p(30, 150), RIGHT, buff=0.1).shift(DOWN * 0.3)
            self.play(Create(no_loan), FadeIn(nl), run_time=1.4)
            self.play(Create(lev), FadeIn(ll), run_time=1.6)
            lossz = Polygon(ax.c2p(-20, -100), ax.c2p(0, 0), ax.c2p(-20, 0), fill_color=MONEY_OUT, fill_opacity=0.18, stroke_width=0)
            gainz = Polygon(ax.c2p(0, 0), ax.c2p(30, 150), ax.c2p(30, 0), fill_color=MONEY_IN, fill_opacity=0.12, stroke_width=0)
            self.play(FadeIn(gainz), run_time=0.6)
            self.play(FadeIn(lossz), run_time=0.6)
            self.wait(max(0.2, b.d - 6.4))

        # ---------------------------------------------- f10: stress test
        with self.beat("f10") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            hs3 = house(w=3.2, h=2.3).move_to([-3.4, -0.6, 0])
            gnd = Rectangle(width=20, height=2.2, fill_color=ManimColor("#1F2638"), fill_opacity=1, stroke_width=0).move_to([0, -3.0, 0])
            net = mono("+$150", 52, GOLD).move_to([3.4, -0.2, 0])
            netl = body("monthly cash flow", 20, MUTED, weight=BOLD).next_to(net, UP, buff=0.15)
            self.play(FadeIn(gnd), FadeIn(hs3), FadeIn(net), FadeIn(netl), run_time=0.6)
            events = [("Rent falls to $900", -34), ("Rate resets: payment $644", -146)]
            prev = 150
            cards = VGroup()
            per = (b.d - 1.0) / 2
            for i, (t, v) in enumerate(events):
                c = VGroup(RoundedRectangle(corner_radius=0.12, width=4.0, height=0.66, fill_color=MONEY_OUT, fill_opacity=0.9, stroke_width=0),
                           body(t, 19, TEXT, weight=BOLD))
                c[1].move_to(c[0])
                c.move_to([3.4, 2.6 - i * 0.8, 0])
                cards.add(c)
                self.play(stamp_in(c), run_time=0.4)
                self.play(count(net, prev, v, lambda x: money(x, signed=True), run_time=per - 0.9, color=MONEY_OUT if v < 0 else GOLD),
                          Shake(hs3, 0.05, 6, 0.6), run_time=per - 0.9)
                prev = v
                self.wait(0.4)

        # ---------------------------------------------- f11: payment due
        with self.beat("f11") as b:
            bk2 = bank_building(2.2, 2.0).move_to([6.0, -0.9, 0])
            dim = Rectangle(width=20, height=12, fill_color=BG_DEEP, fill_opacity=0.0, stroke_width=0).set_z_index(5)
            self.add(dim)
            self.play(FadeIn(bk2, shift=LEFT * 0.4), dim.animate.set_fill(opacity=0.35), run_time=0.7)
            letters = VGroup()
            per = (b.d - 2.4) / 4
            for i in range(4):
                lt = VGroup(RoundedRectangle(corner_radius=0.04, width=1.3, height=0.85, fill_color=CREAM, fill_opacity=1, stroke_width=0),
                            body("PAYMENT DUE", 13, MONEY_OUT, weight=BOLD)).set_z_index(10)
                lt[1].move_to(lt[0])
                lt.move_to(bk2.get_center())
                target = hs3.door.get_bottom() + UP * (0.3 + i * 0.22) + RIGHT * (0.15 * (i % 2) - 0.08)
                self.play(lt.animate.move_to(target).rotate((i % 3 - 1) * 10 * DEGREES), run_time=per)
                letters.add(lt)
            dflt = stamp("DEFAULT RISK", MONEY_OUT, 34).move_to([0.6, 2.6, 0]).set_z_index(12)
            self.play(stamp_in(dflt), run_time=0.45)

        # ---------------------------------------------- f12: six good years
        with self.beat("f12") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            st2 = street()
            ha = house(w=2.8, h=2.0).move_to([-3.8, -0.5, 0])
            cal = calendar_page("YR 1").scale(0.9).move_to([0, 2.8, 0])
            self.play(FadeIn(st2), FadeIn(ha), FadeIn(cal), run_time=0.6)
            for y in range(2, 7):
                self.play(Transform(cal, calendar_page(f"YR {y}").scale(0.9).move_to(cal)), run_time=0.35)
            vb = value_bar(130000, 74000, w_per=0.045, h=0.6).move_to([2.6, 0.8, 0])
            vt = mono("Worth $130,000", 26, TEXT).next_to(vb, UP, buff=0.2)
            lt_ = body("Owes ~$74,000", 18, TEXT, weight=BOLD).next_to(vb[0], DOWN, buff=0.12)
            et_ = body("Equity ~$56,000", 18, GOLD, weight=BOLD).next_to(vb[1], DOWN, buff=0.12)
            self.play(FadeIn(vb, shift=UP * 0.2), FadeIn(vt), run_time=0.8)
            self.play(FadeIn(lt_), FadeIn(et_), run_time=0.6)

        # ---------------------------------------------- f13: equity into property B
        with self.beat("f13") as b:
            self.play(FadeOut(cal), FadeOut(vt), FadeOut(lt_), FadeOut(et_), vb.animate.move_to([2.6, 2.9, 0]).scale(0.8), run_time=0.6)
            nodes = VGroup()
            names = [("PROPERTY A", GOLD), ("EQUITY", GOLD), ("FINANCING", BLUE), ("PROPERTY B", MONEY_IN)]
            for n_, c in names:
                bx = RoundedRectangle(corner_radius=0.15, width=2.4, height=0.75, fill_color=PANEL, fill_opacity=1, stroke_color=c, stroke_width=3)
                nodes.add(VGroup(bx, head(n_, 20, c).move_to(bx)))
            nodes.arrange(RIGHT, buff=0.55).move_to([0.6, 1.4, 0])
            fit_width(nodes, 12.4)
            arrs = VGroup(*[Arrow(nodes[i].get_right(), nodes[i + 1].get_left(), buff=0.06, color=MUTED, stroke_width=5) for i in range(3)])
            self.play(FadeIn(nodes[0]), run_time=0.4)
            for i in range(3):
                self.play(GrowArrow(arrs[i]), FadeIn(nodes[i + 1], shift=RIGHT * 0.2), run_time=0.6)
            math_ = VGroup(body("75% of $130,000 = $97,500", 19, TEXT, weight=BOLD), body("minus $74,000 owed", 19, TEXT, weight=BOLD),
                           body("≈ $23,000 freed (before fees)", 20, GOLD, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.4, -0.3, 0])
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in math_], lag_ratio=0.5), run_time=1.6)
            hb = house(ManimColor("#2F4A3E"), ManimColor("#3E7A5B"), 2.4, 1.7).move_to([5.0, -2.0, 0]).set_z_index(1)
            self.wait(max(0.2, b.d - 6.2))
            self.play(math_.animate.shift(LEFT * 1.4 + UP * 0.1), run_time=0.4)
            self.play(GrowFromEdge(hb, DOWN), run_time=0.9)

        # ---------------------------------------------- f14: not free money
        with self.beat("f14") as b:
            nf = stamp("NOT FREE MONEY", MONEY_OUT, 30).move_to([0.2, -0.4, 0]).set_z_index(20)
            self.play(stamp_in(nf), FadeOut(math_), run_time=0.45)
            bigger = value_bar(130000, 97500, w_per=0.045, h=0.6).scale(0.8)
            bigger.shift(vb[0].get_left() - bigger[0].get_left())
            self.play(Transform(vb, bigger), run_time=1.0)
            pay = VGroup(body("Payment on A", 18, MUTED, weight=BOLD), mono("$532", 26, TEXT)).arrange(RIGHT, buff=0.3).move_to([-3.8, 2.2, 0])
            cf = VGroup(body("Cash flow on A", 18, MUTED, weight=BOLD), mono("+$150", 26, GOLD)).arrange(RIGHT, buff=0.3).next_to(pay, DOWN, buff=0.2, aligned_edge=LEFT)
            self.play(FadeIn(pay), FadeIn(cf), run_time=0.4)
            self.play(count(pay[1], 532, 649, lambda x: money(x), run_time=1.2, color=MONEY_OUT),
                      count(cf[1], 150, 33, lambda x: money(x, signed=True), run_time=1.2, color=MONEY_OUT))
            link = DashedLine(ha.get_right(), hb.get_left(), stroke_color=MONEY_OUT, stroke_width=4).set_z_index(2)
            risks = VGroup(*[tag(t, MONEY_OUT, 15) for t in ("VACANCY", "RATES", "PRICES")]).arrange(RIGHT, buff=0.12).next_to(link, DOWN, buff=0.15)
            self.wait(max(0.2, b.d * 0.5 - 3.0))
            self.play(Create(link), FadeIn(risks, shift=UP * 0.1), FadeOut(nf), run_time=0.8)

        # ---------------------------------------------- f15: taxes vary
        with self.beat("f15") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            gl = globe_icon(1.8).move_to([-2.8, 0, 0])
            stamps_ = VGroup(*[RegularPolygon(n, radius=0.28, fill_color=c, fill_opacity=0.9, stroke_width=0).move_to(gl.get_center() + p)
                               for n, c, p in ((3, MONEY_OUT, [-0.7, 0.6, 0]), (4, GOLD, [0.6, 0.9, 0]), (5, BLUE, [0.2, -0.5, 0]),
                                               (6, MONEY_IN, [-0.9, -0.7, 0]), (8, JORDAN, [1.1, -0.1, 0]))])
            self.play(FadeIn(gl), run_time=0.6)
            self.play(Rotate(gl, PI / 6), LaggedStart(*[pop_in(s_, 0.3) for s_ in stamps_], lag_ratio=0.3), run_time=2.0)
            rules = VGroup(body("Rental income: often taxed", 22, TEXT, weight=BOLD), body("Some costs: often deductible", 22, TEXT, weight=BOLD),
                           body("Rules: differ by country", 22, GOLD, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.0, 0.4, 0])
            self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rules], lag_ratio=0.6), run_time=2.6)
            adv = tag("ASK A QUALIFIED LOCAL ADVISER", TEXT, 18).next_to(rules, DOWN, buff=0.5)
            self.wait(max(0.2, b.d - 6.4))
            self.play(FadeIn(adv), run_time=0.5)
        self.show_key_line("LEVERAGE AMPLIFIES BOTH GAINS AND LOSSES.", hold=2.4)
        self.clear_stage(0.5)
