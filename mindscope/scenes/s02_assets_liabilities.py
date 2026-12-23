"""Lesson 2: Assets vs liabilities. Introduces the Ledger Room and the Pocket Test."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *


def ledger_room():
    back = Rectangle(width=30, height=12, fill_color=ManimColor("#0C1322"), fill_opacity=1, stroke_width=0)
    floor = stage_floor(20).move_to([0, -3.4, 0])
    pa = pillar("ASSETS", GOLD, h=4.4, w=2.0).move_to([-4.6, -0.4, 0])
    pl = pillar("LIABILITIES", MONEY_OUT, h=4.4, w=2.0).move_to([4.6, -0.4, 0])
    sa = spotlight(0.4, 3.6, 7.5, GOLD, 0.0).move_to([-4.6, 0.3, 0])
    sl = spotlight(0.4, 3.6, 7.5, MONEY_OUT, 0.0).move_to([4.6, 0.3, 0])
    return back, floor, pa, pl, sa, sl


class L02AssetsLiabilities(DocScene):
    def construct(self):
        self.chapter_card(2, "Assets vs Liabilities", "b01")

        # ---------------------------------------------- b02: the Ledger Room
        with self.beat("b02", min_d=5.0) as b:
            back, floor, pa, pl, sa, sl = ledger_room()
            doors = VGroup(
                Rectangle(width=7.2, height=8.4, fill_color=WOOD_DARK, fill_opacity=1, stroke_color=WOOD, stroke_width=6).move_to([-3.6, 0, 0]),
                Rectangle(width=7.2, height=8.4, fill_color=WOOD_DARK, fill_opacity=1, stroke_color=WOOD, stroke_width=6).move_to([3.6, 0, 0]),
            ).set_z_index(50)
            handles = VGroup(Dot([-0.4, 0, 0], radius=0.12, color=GOLD), Dot([0.4, 0, 0], radius=0.12, color=GOLD)).set_z_index(51)
            self.add(back, floor, pa, pl, sa, sl, doors, handles)
            self.play(doors[0].animate.shift(LEFT * 7.4), doors[1].animate.shift(RIGHT * 7.4),
                      handles[0].animate.shift(LEFT * 7.4), handles[1].animate.shift(RIGHT * 7.4),
                      run_time=1.4, rate_func=rate_functions.ease_in_out_cubic)
            self.remove(doors, handles)
            self.play(sa.animate.set_fill(opacity=0.13), Indicate(pa.label, color=GOLD), run_time=0.7)
            self.play(sl.animate.set_fill(opacity=0.13), Indicate(pl.label, color=MONEY_OUT), run_time=0.7)

        # ---------------------------------------------- b03: the Pocket Test
        with self.beat("b03") as b:
            fancy = VGroup(car(STEEL, 1.6), credit_card(0.9), house(w=1.4, h=1.0)).arrange(RIGHT, buff=0.5).move_to([0, 1.6, 0])
            qm = head("?", 60, MUTED).next_to(fancy, UP, buff=0.2)
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.2) for f in fancy], lag_ratio=0.2), FadeIn(qm), run_time=1.0)
            self.wait(max(0.3, b.d * 0.28 - 1.0))
            self.play(FadeOut(fancy), FadeOut(qm), run_time=0.5)
            w = wallet(ALEX, w=1.6).move_to([0, -0.6, 0])
            wl = body("Your pocket", 20, MUTED).next_to(w, DOWN, buff=0.15)
            self.play(FadeIn(w, scale=0.8), FadeIn(wl), run_time=0.6)
            ain = Arrow(pa.get_right() + RIGHT * 0.2 + UP * 0.6, w.get_left() + UP * 0.2, buff=0.1, color=MONEY_IN, stroke_width=10)
            aout = Arrow(w.get_right() + UP * 0.2, pl.get_left() + LEFT * 0.2 + UP * 0.6, buff=0.1, color=MONEY_OUT, stroke_width=10)
            tin = body("puts money IN", 24, MONEY_IN, weight=BOLD).next_to(ain, UP, buff=0.12)
            tout = body("takes money OUT", 24, MONEY_OUT, weight=BOLD).next_to(aout, UP, buff=0.12)
            self.play(GrowArrow(ain), FadeIn(tin), flow(pa.get_right(), w.get_center(), MONEY_IN, n=8, angle=-0.3, run_time=1.6))
            self.play(GrowArrow(aout), FadeIn(tout), flow(w.get_center(), pl.get_left(), MONEY_OUT, n=8, angle=-0.3, run_time=1.6))
            badge = VGroup(RoundedRectangle(corner_radius=0.2, width=3.6, height=0.62, fill_color=PANEL_HI, fill_opacity=1, stroke_color=GOLD, stroke_width=2),
                           head("THE POCKET TEST", 24, GOLD))
            badge[1].move_to(badge[0])
            badge.move_to([0, 2.7, 0])
            self.play(stamp_in(badge))

        # ---------------------------------------------- b04/b05: test items
        slots_a = [pa.get_center() + np.array([x, y, 0]) for y in (1.1, -0.7) for x in (-0.62, 0.62)]
        slots_l = [pl.get_center() + np.array([x, y, 0]) for y in (1.1, -0.7) for x in (-0.62, 0.62)]
        items_a = [("Rental", house(w=1.1, h=0.8)), ("Dividends", icon_chart()), ("Business", shopfront("SHOP", MONEY_IN, 1.3, 1.1)),
                   ("Royalties", book_icon())]
        items_l = [("Card debt", credit_card(0.9)), ("Phone plan", phone(0.5, 0.95)), ("Car loan", car(MONEY_OUT, 1.3))]
        placed_a, placed_l = VGroup(), VGroup()
        self.play(FadeOut(ain), FadeOut(aout), FadeOut(tin), FadeOut(tout), run_time=0.4)

        def test(item_lab, ic, inflow, slot, per):
            ic = ic.copy()
            ic.scale_to_fit_height(0.85)
            if ic.width > 1.25:
                ic.scale_to_fit_width(1.25)
            lab = body(item_lab, 18, TEXT, weight=BOLD).next_to(ic, DOWN, buff=0.06)
            g = VGroup(ic, lab).move_to([0, 2.2, 0])
            pb = pocket_badge(inflow, 0.55).next_to(w, RIGHT, buff=0.3)
            self.play(FadeIn(g, shift=DOWN * 0.3), run_time=per * 0.25)
            self.play(g.animate.move_to(w.get_top() + UP * 0.55), FadeIn(pb, scale=0.7), run_time=per * 0.3)
            self.play(g.animate.move_to(slot), FadeOut(pb), run_time=per * 0.35, rate_func=rate_functions.ease_in_out_back)
            return g

        with self.beat("b04") as b:
            per = (b.d - 0.4) / len(items_a)
            for (l, ic), sl_ in zip(items_a, slots_a):
                placed_a.add(test(l, ic, True, sl_, per))
                self.wait(per * 0.1)
        with self.beat("b05") as b:
            per = (b.d - 0.3) / len(items_l)
            for (l, ic), sl_ in zip(items_l, slots_l):
                placed_l.add(test(l, ic, False, sl_, per * 0.95))

        # ---------------------------------------------- b06: Alex buys the car
        with self.beat("b06") as b:
            self.play(*self.fade_all(), run_time=0.6)
            show = VGroup(
                Rectangle(width=20, height=10, fill_color=ManimColor("#1A2236"), fill_opacity=1, stroke_width=0),
                Rectangle(width=20, height=2.6, fill_color=ManimColor("#243049"), fill_opacity=1, stroke_width=0).move_to([0, -3.0, 0]),
                *[Line([x, -1.7, 0], [x * 1.6, -4.3, 0], stroke_color=LINE, stroke_width=1.5) for x in np.linspace(-8, 8, 9)],
                glow(3.4, TEXT, 0.12).move_to([0.6, 1.0, 0]),
            )
            sign = VGroup(RoundedRectangle(corner_radius=0.1, width=4.6, height=0.7, fill_color=PANEL, fill_opacity=1, stroke_width=0),
                          head("PRESTIGE MOTORS", 26, TEXT))
            sign[1].move_to(sign[0])
            sign.move_to([0, 3.2, 0])
            cr = car(MONEY_OUT, 4.4).move_to([1.2, -1.6, 0])
            ptag = VGroup(RoundedRectangle(corner_radius=0.08, width=2.2, height=0.7, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                          mono("$35,000", 30, INK))
            ptag[1].move_to(ptag[0])
            ptag.next_to(cr, UP, buff=0.5)
            al = alex(size=2.8, mood="smile").move_to_feet([-4.6, -3.6, 0])
            raise_ = notification("Raise approved", "+$400/mo", MONEY_IN, w=3.6).move_to([-4.2, 1.6, 0])
            self.play(FadeIn(show), FadeIn(sign), run_time=0.6)
            self.play(FadeIn(al), stamp_in(raise_), run_time=0.6)
            self.play(FadeIn(cr, shift=LEFT * 2), run_time=1.0)
            self.play(pop_in(ptag))
            self.play(al.to(pose="fistpump", mood="grin"), FadeOut(raise_), run_time=0.5)
            sparkle = VGroup(*[Star(4, outer_radius=0.2, inner_radius=0.06, fill_color=TEXT, fill_opacity=1, stroke_width=0).move_to(cr.get_center() + p)
                               for p in ([-1.6, 0.9, 0], [1.4, 1.1, 0], [0.3, 1.6, 0])])
            self.play(LaggedStart(*[pop_in(s_, 0.3) for s_ in sparkle], lag_ratio=0.3), run_time=0.9)
            self.play(FadeOut(sparkle), run_time=0.4)

        # ---------------------------------------------- b07: invoices
        with self.beat("b07") as b:
            aw = wallet(ALEX, w=1.0).move_to([-4.6, 1.2, 0])
            self.play(al.to(pose="relaxed", mood="neutral"), FadeIn(aw), FadeOut(ptag), run_time=0.5)
            costs = [("Loan", 650), ("Fuel", 180), ("Insurance", 140), ("Maintenance", 60)]
            spots = [[-0.3, 1.5, 0], [1.7, 1.75, 0], [3.7, 1.45, 0], [5.6, 1.0, 0]]
            stickers = VGroup()
            per = (b.d - 0.5) / 4
            for (l, a_), sp in zip(costs, spots):
                r = receipt(l, a_, w=1.8).scale(0.85).move_to(sp).rotate((len(l) % 3 - 1) * 6 * DEGREES)
                stickers.add(r)
                self.play(stamp_in(r, run_time=0.3))
                self.play(flow(aw.get_center(), r.get_center(), MONEY_OUT, n=5, angle=-0.35, run_time=per - 0.32))

        # ---------------------------------------------- b08: the yearly bill
        with self.beat("b08") as b:
            panel = RoundedRectangle(corner_radius=0.2, width=4.4, height=1.7, fill_color=PANEL, fill_opacity=0.96, stroke_color=MONEY_OUT, stroke_width=2).move_to([1.6, -0.1, 0]).set_z_index(10)
            mo_l = body("Every month", 20, MUTED, weight=BOLD).move_to(panel.get_center() + UP * 0.4 + LEFT * 1.0).set_z_index(11)
            mo = mono("$0", 34, MONEY_OUT).move_to(panel.get_center() + UP * 0.4 + RIGHT * 1.1).set_z_index(11)
            yr_l = body("Every year", 20, MUTED, weight=BOLD).move_to(panel.get_center() + DOWN * 0.4 + LEFT * 1.0).set_z_index(11)
            yr = mono("$0", 34, MONEY_OUT).move_to(panel.get_center() + DOWN * 0.4 + RIGHT * 1.1).set_z_index(11)
            self.play(FadeIn(panel), FadeIn(mo_l), FadeIn(yr_l), FadeIn(mo), FadeIn(yr), run_time=0.4)
            self.play(count(mo, 0, 1030, lambda v: money(v, signed=True) if v == 0 else "-" + money(v), run_time=1.1, color=MONEY_OUT))
            self.play(count(yr, 0, 12360, lambda v: "-" + money(v), run_time=1.4, color=MONEY_OUT), al.to(mood="worried"))
            # depreciation chart
            ax = Axes(x_range=[0, 5, 1], y_range=[0, 36, 12], x_length=2.6, y_length=1.4, tips=False,
                      axis_config=dict(color=MUTED, stroke_width=2, include_ticks=False)).move_to([-4.4, -1.4, 0]).shift(UP * 3.0 + RIGHT * 0.1)
            ax.move_to([5.4, -2.9, 0])
            dep = ax.plot(lambda x: 35 * 0.83 ** x, color=MONEY_OUT, stroke_width=5)
            dl = body("Car value", 16, MUTED, weight=BOLD).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
            yl = body("years →", 14, MUTED).next_to(ax, DOWN, buff=0.05).align_to(ax, RIGHT)
            self.wait(max(0.2, b.d * 0.35 - 2.9))
            self.play(Create(ax), FadeIn(dl), FadeIn(yl), run_time=0.6)
            self.play(Create(dep), run_time=1.8)
            self.play(al.to(mood="sad", droop=0.05), run_time=0.5)

        # ---------------------------------------------- b09: Jordan's kiosk
        with self.beat("b09") as b:
            wipe = VGroup(*[banknote(0.6, MONEY_IN).move_to([x, y, 0]) for x in np.linspace(-9, 9, 14) for y in np.linspace(-4.2, 4.2, 7)]).shift(LEFT * 20)
            self.add(wipe)
            self.play(wipe.animate.shift(RIGHT * 20), run_time=0.7, rate_func=rate_functions.ease_in_quad)
            self.remove(*self.stage_mobs(keep=(wipe,)))
            room_ = VGroup(Rectangle(width=20, height=10, fill_color=ManimColor("#1E2840"), fill_opacity=1, stroke_width=0),
                           Rectangle(width=20, height=2.8, fill_color=ManimColor("#262F45"), fill_opacity=1, stroke_width=0).move_to([0, -3.0, 0]),
                           *[Rectangle(width=0.6, height=0.6, fill_color=ManimColor("#2B3756"), fill_opacity=1, stroke_width=0).move_to([x, -2.4, 0])
                             for x in np.arange(-8, 8, 1.3)])
            k = kiosk(2.2).move_to([0.6, -0.4, 0])
            ksign = VGroup(RoundedRectangle(corner_radius=0.08, width=3.4, height=0.6, fill_color=ALEX, fill_opacity=1, stroke_width=0),
                           head("SPIN & GO LAUNDRY", 22, INK))
            ksign[1].move_to(ksign[0])
            ksign.move_to([0.6, 2.4, 0])
            jo = jordan(size=2.8, mood="smile").move_to_feet([-4.6, -3.6, 0])
            jw = wallet(JORDAN, "Jordan", w=1.1).move_to([-4.6, 2.4, 0])
            cost = VGroup(RoundedRectangle(corner_radius=0.08, width=2.0, height=0.66, fill_color=GOLD, fill_opacity=1, stroke_width=0), mono("$8,000", 28, INK))
            cost[1].move_to(cost[0])
            cost.next_to(k, RIGHT, buff=0.4).shift(UP * 0.8)
            self.add(room_, k, ksign, jo, jw)
            self.play(FadeOut(wipe), run_time=0.5)
            self.play(pop_in(cost), run_time=0.4)
            self.play(flow(jw.get_center(), cost.get_center(), MONEY_OUT, n=8, angle=-0.5, run_time=1.6))
            self.play(Rotate(k.drum, 2 * PI, about_point=k.drum[0].get_center()), run_time=1.2)

        # ---------------------------------------------- b10: the kiosk's numbers
        with self.beat("b10") as b:
            self.play(FadeOut(cost), run_time=0.3)
            custs = VGroup(*[silhouette(size=2.0) for _ in range(3)])
            for i, c in enumerate(custs):
                c.move_to_feet([4.3 + i * 1.0, -3.6, 0])
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.4) for c in custs], lag_ratio=0.2), run_time=0.8)
            panel = RoundedRectangle(corner_radius=0.2, width=4.0, height=2.1, fill_color=PANEL, fill_opacity=0.96, stroke_color=LINE, stroke_width=2).move_to([4.6, 1.8, 0])
            rev = mono("+$520", 30, MONEY_IN)
            cst = mono("-$300", 30, MONEY_OUT)
            net = mono("+$220", 34, GOLD)
            labs = VGroup(body("Customers pay", 19, MUTED, weight=BOLD), body("Running costs", 19, MUTED, weight=BOLD), body("Jordan keeps", 20, TEXT, weight=BOLD))
            for i, (l, n) in enumerate(zip(labs, (rev, cst, net))):
                y = panel.get_top()[1] - 0.45 - i * 0.6
                l.move_to([panel.get_left()[0] + 0.25, y, 0], aligned_edge=LEFT)
                n.move_to([panel.get_right()[0] - 0.25, y, 0], aligned_edge=RIGHT)
            tg = tag("ILLUSTRATIVE · PER MONTH").next_to(panel, DOWN, buff=0.12)
            self.play(FadeIn(panel), FadeIn(tg), run_time=0.4)
            self.play(LaggedStart(*[flow(c.top(), k.get_center(), MONEY_IN, n=3, kind="coin", angle=0.6, run_time=1.4) for c in custs], lag_ratio=0.3),
                      FadeIn(labs[0]), FadeIn(rev), run_time=1.8)
            self.play(flow(k.get_center(), [7.5, 3.8, 0], MONEY_OUT, n=6, angle=-0.4, run_time=1.4), FadeIn(labs[1]), FadeIn(cst), run_time=1.4)
            self.play(flow(k.get_center(), jw.get_center(), MONEY_IN, n=7, angle=0.6, run_time=1.6), FadeIn(labs[2]), FadeIn(net), run_time=1.6)
            self.play(Circumscribe(net, color=GOLD), jo.to(pose="present_r"), run_time=0.9)
            self.play(Rotate(k.drum, 2 * PI, about_point=k.drum[0].get_center()), run_time=max(0.5, b.d - 7.2))

        # ---------------------------------------------- b11: coins stack on the left pillar
        with self.beat("b11") as b:
            self.play(*self.fade_all(), run_time=0.6)
            back, floor, pa, pl, sa, sl = ledger_room()
            sa.set_fill(opacity=0.13)
            self.add(back, floor, pa, pl, sa)
            stacks = VGroup()
            kio = VGroup(*[kiosk(0.8) for _ in range(3)]).arrange(RIGHT, buff=0.3).move_to([0, -2.3, 0])
            self.play(FadeIn(kio[0], shift=UP * 0.3), run_time=0.5)
            col = coin_stack(0, 0.32)
            months = VGroup()
            mlab = mono("Month 1", 24, MUTED).move_to([0, 2.9, 0])
            self.add(mlab)
            total = 24
            per = (b.d - 1.6) / total
            for m in range(total):
                c_ = Ellipse(width=0.64, height=0.22, fill_color=GOLD, fill_opacity=1, stroke_color=GOLD_DEEP, stroke_width=1.5)
                c_.move_to(pa.base.get_top() + UP * (0.12 + m * 0.11) + RIGHT * 2.0)
                anims = [FadeIn(c_, shift=DOWN * 0.4), Transform(mlab, mono(f"Month {m + 1}", 24, MUTED).move_to([0, 2.9, 0]))]
                if m == 8:
                    anims.append(FadeIn(kio[1], shift=UP * 0.3))
                if m == 15:
                    anims.append(FadeIn(kio[2], shift=UP * 0.3))
                self.play(*anims, run_time=per)
                stacks.add(c_)

        # ---------------------------------------------- b12: two statements
        with self.beat("b12") as b:
            self.play(*self.fade_all(), run_time=0.6)

            def statement(who, color, jordan_mode):
                box_i = RoundedRectangle(corner_radius=0.1, width=2.5, height=1.2, fill_color=PANEL, fill_opacity=1, stroke_color=MONEY_IN, stroke_width=2)
                box_e = RoundedRectangle(corner_radius=0.1, width=2.5, height=1.2, fill_color=PANEL, fill_opacity=1, stroke_color=MONEY_OUT, stroke_width=2)
                box_a = RoundedRectangle(corner_radius=0.1, width=2.5, height=1.2, fill_color=PANEL, fill_opacity=1, stroke_color=GOLD, stroke_width=2)
                box_l = RoundedRectangle(corner_radius=0.1, width=2.5, height=1.2, fill_color=PANEL, fill_opacity=1, stroke_color=MONEY_OUT, stroke_width=2)
                VGroup(box_i, box_e).arrange(RIGHT, buff=0.35)
                VGroup(box_a, box_l).arrange(RIGHT, buff=0.35)
                grid = VGroup(VGroup(box_i, box_e), VGroup(box_a, box_l)).arrange(DOWN, buff=0.7)
                labs = VGroup(*[body(t, 17, MUTED, weight=BOLD).move_to(bx.get_top() + DOWN * 0.22) for t, bx in
                                (("INCOME", box_i), ("EXPENSES", box_e), ("ASSETS", box_a), ("LIABILITIES", box_l))])
                ttl = head(who, 28, color).next_to(grid, UP, buff=0.35)
                return VGroup(ttl, grid, labs), box_i, box_e, box_a, box_l

            ga, ai, ae, aa, al_ = statement("ALEX", ALEX, False)
            gj, ji, je, ja, jl = statement("JORDAN", JORDAN, True)
            ga.move_to([-3.55, -0.2, 0]); gj.move_to([3.55, -0.2, 0])
            div = Line([0, -3.6, 0], [0, 3.4, 0], stroke_color=LINE, stroke_width=2)
            self.play(FadeIn(ga, shift=UP * 0.2), FadeIn(gj, shift=UP * 0.2), Create(div), run_time=0.9)
            sal = body("Salary", 18, TEXT, weight=BOLD).move_to(ai.get_center() + DOWN * 0.15)
            self.play(FadeIn(sal), run_time=0.3)
            arrs_a = VGroup(Arrow(ai.get_right(), ae.get_left(), buff=0.05, color=MONEY_OUT, stroke_width=6),
                            Arrow(al_.get_top(), ae.get_bottom(), buff=0.05, color=MONEY_OUT, stroke_width=6))
            self.play(GrowArrow(arrs_a[0]), GrowArrow(arrs_a[1]), run_time=0.6)
            self.play(flow(ai.get_center(), ae.get_center(), MONEY_OUT, n=6, angle=0.0001, run_time=1.6, size=0.26),
                      flow(al_.get_center(), ae.get_center(), MONEY_OUT, n=5, angle=0.0001, run_time=1.6, size=0.26))
            self.wait(max(0.2, b.d * 0.45 - 4.0))
            dots_ = VGroup(*[coin(0.1).move_to(ja.get_center() + RIGHT * x + DOWN * 0.1) for x in (-0.5, -0.2, 0.1, 0.4)])
            self.play(FadeIn(dots_), run_time=0.4)
            arrs_j = VGroup(Arrow(ja.get_top(), ji.get_bottom(), buff=0.05, color=MONEY_IN, stroke_width=6),
                            Arrow(ji.get_right(), je.get_left(), buff=0.05, color=MUTED, stroke_width=4),
                            CurvedArrow(ji.get_left() + DOWN * 0.3, ja.get_left() + UP * 0.3, angle=TAU / 4, color=GOLD, stroke_width=4))
            self.play(GrowArrow(arrs_j[0]), run_time=0.5)
            self.play(Create(arrs_j[1]), Create(arrs_j[2]), run_time=0.6)
            self.play(flow(ja.get_center(), ji.get_center(), MONEY_IN, n=7, angle=0.0001, run_time=1.8, size=0.26),
                      flow(ji.get_center(), je.get_center(), MUTED, n=3, angle=0.0001, run_time=1.8, size=0.22, kind="dot"))
            self.play(flow(ji.get_left(), ja.get_left(), GOLD, n=5, angle=1.4, run_time=1.6, kind="coin"))

        # ---------------------------------------------- b13: context flips the car
        with self.beat("b13") as b:
            self.play(*self.fade_all(), run_time=0.6)
            back, floor, pa, pl, sa, sl = ledger_room()
            sa.set_fill(opacity=0.13); sl.set_fill(opacity=0.13)
            self.add(back, floor, pa, pl, sa, sl)
            cr = car(MONEY_OUT, 1.9).move_to(pl.get_center() + UP * 0.4)
            self.play(FadeIn(cr), run_time=0.5)
            stamp_ = head("CONTEXT CHANGES EVERYTHING", 30, GOLD).move_to([0, 3.0, 0])
            self.play(Write(stamp_), run_time=1.2)
            self.wait(max(0.2, b.d * 0.3 - 1.7))
            app = ride_app(2.0).move_to([0, -0.2, 0])
            self.play(cr.animate.move_to([0, -0.5, 0]).scale(0.75), run_time=0.8)
            self.play(FadeIn(app, scale=0.8), cr.animate.move_to(app[4]).scale(0.7), run_time=0.8)
            self.play(Indicate(app[3], color=MONEY_IN), run_time=0.6)
            pb = pocket_badge(True, 0.7).next_to(app, RIGHT, buff=0.3)
            self.play(FadeIn(pb, scale=0.7), run_time=0.4)
            self.play(FadeOut(app), FadeOut(pb), cr.animate.scale(1.5).move_to(pa.get_center() + UP * 0.4), run_time=1.0,
                      rate_func=rate_functions.ease_in_out_back)
            flip = head("FLIP", 40, MONEY_IN).next_to(cr, UP, buff=0.2)
            self.play(stamp_in(flip), run_time=0.4)

        # ---------------------------------------------- b14: rental flips the other way
        with self.beat("b14") as b:
            self.play(FadeOut(flip), run_time=0.3)
            hs = house(w=1.6, h=1.2, lit=False).move_to(pa.get_center() + DOWN * 1.3)
            vac = body("Empty · rent < costs", 16, MONEY_OUT, weight=BOLD).next_to(hs, DOWN, buff=0.1)
            self.play(FadeIn(hs), FadeIn(vac), run_time=0.6)
            pb = pocket_badge(False, 0.6).next_to(hs, RIGHT, buff=0.2)
            self.play(FadeIn(pb), run_time=0.4)
            self.play(VGroup(hs, vac).animate.move_to(pl.get_center() + DOWN * 1.2), FadeOut(pb), run_time=1.0,
                      rate_func=rate_functions.ease_in_out_back)
            flip2 = head("FLIP", 40, MONEY_OUT).next_to(hs, UP, buff=0.15)
            self.play(stamp_in(flip2), run_time=0.4)

        # ---------------------------------------------- b15: accounting stamp
        with self.beat("b15") as b:
            self.play(FadeOut(flip2), FadeOut(stamp_), run_time=0.4)
            home = house(w=1.4, h=1.0).move_to([0, 0.2, 0])
            car2 = car(ALEX, 1.8).move_to([0, -1.4, 0])
            book = VGroup(RoundedRectangle(corner_radius=0.15, width=4.2, height=4.3, fill_color=CREAM, fill_opacity=1, stroke_width=0),
                          head("BALANCE SHEET", 22, INK)).set_z_index(5)
            book[1].move_to(book[0].get_top() + DOWN * 0.4)
            book.move_to([0, -0.4, 0])
            home.set_z_index(6); car2.set_z_index(6)
            self.play(FadeIn(book, shift=UP * 0.3), FadeIn(home), FadeIn(car2), run_time=0.8)
            st = stamp("ACCOUNTING ASSETS", ManimColor("#2F6FD8"), 26).move_to([0, -0.4, 0]).set_z_index(7)
            self.wait(0.8)
            self.play(stamp_in(st), run_time=0.45)
            lens = VGroup(Circle(radius=0.9, stroke_color=GOLD, stroke_width=8),
                          Line(UR * 0.0, DR * 0.9 + RIGHT * 0.3, stroke_color=GOLD, stroke_width=12)).set_z_index(8)
            lens[1].put_start_and_end_on(lens[0].point_at_angle(-PI / 4), lens[0].point_at_angle(-PI / 4) + np.array([0.7, -0.7, 0]))
            lens.move_to([5.6, -2.0, 0])
            ll = body("cash-flow lens", 20, GOLD, weight=BOLD).next_to(lens, UP, buff=0.15).set_z_index(8)
            self.wait(max(0.3, b.d - 5.0))
            self.play(FadeIn(lens, scale=0.6), FadeIn(ll), run_time=0.6)
        self.show_key_line("THE GOAL IS TO BUILD AN ASSET COLUMN THAT GENERATES MORE CASH FLOW.", hold=2.4, size=40)
        self.clear_stage(0.5)
