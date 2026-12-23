from common import *
from sd import SDGraph, d_qty, s_qty, d_price, s_price
from s04 import price_tag


def crate(s=0.35, color=GOLD_DIM):
    b = Square(s).set_fill(color, 1).set_stroke("#5C4E2B", 1.5)
    return VGroup(b, Line(b.get_corner(UL), b.get_corner(DR), color="#5C4E2B", stroke_width=1.5))


def control_graph(kind, x_len=5.0, y_len=3.6):
    """Static graph with a binding ceiling (kind='ceiling', P=2) or floor (kind='floor', P=8)."""
    ag = econ_axes(x_len, y_len, "Quantity", "Price")
    ax = ag[0]
    dc = ax.plot(lambda q: d_price(q), x_range=[0.3, 9.7], color=BLUE_LT, stroke_width=4)
    sc = ax.plot(lambda q: s_price(q), x_range=[0.3, 9.7], color=GOLD, stroke_width=4)
    dl = T("D", 22, BLUE_LT, weight=BOLD).next_to(dc.get_end(), RIGHT, buff=0.06)
    sl = T("S", 22, GOLD, weight=BOLD).next_to(sc.get_end(), RIGHT, buff=0.06)
    p = 2 if kind == "ceiling" else 8
    cap = DashedLine(ax.c2p(0, p), ax.c2p(10, p), color=RED_, stroke_width=3)
    cap_l = T("ceiling" if kind == "ceiling" else "floor", 20, RED_).next_to(cap, RIGHT, buff=0.12)
    qd, qs = d_qty(p), s_qty(p)
    a, b = (qs, qd) if kind == "ceiling" else (qd, qs)
    pa, pb = ax.c2p(a, p), ax.c2p(b, p)
    gapl = Line(pa, pb, color=RED_, stroke_width=8, stroke_opacity=0.8)
    dots = VGroup(Dot(pa, radius=0.08, color=GOLD if kind == "ceiling" else BLUE_LT), Dot(pb, radius=0.08, color=BLUE_LT if kind == "ceiling" else GOLD))
    br = Brace(gapl, DOWN if kind == "ceiling" else UP, color=RED_, buff=0.1)
    brl = TB("Shortage" if kind == "ceiling" else "Surplus", 24, RED_).next_to(br, DOWN if kind == "ceiling" else UP, buff=0.08)
    return VGroup(ag, dc, sc, dl, sl), VGroup(cap, cap_l), VGroup(gapl, dots, br, brl)


class S05(DocScene):
    KEY = "s05"

    def construct(self):
        # c1
        with self.say() as d:
            card = chapter_card(4, "Price Controls", "When controlling prices creates new problems")
            self.play(FadeIn(card[0], shift=DOWN * 0.2), Write(card[1]), run_time=1.1)
            self.play(GrowFromCenter(card[2]), FadeIn(card[3]), run_time=0.7)
        self.play(FadeOut(card, shift=UP * 0.3), run_time=0.6)

        # c2 cafeteria, $5 a slice
        with self.say() as d:
            counter = panel(5.0, 2.2, PANEL, GOLD_DIM).move_to(LEFT * 3.2 + DOWN * 0.2)
            cl = T("Cafeteria", 22, MUTED).next_to(counter, UP, buff=0.15).align_to(counter, LEFT)
            slices = VGroup(*[slice_(0.42) for _ in range(12)]).arrange_in_grid(2, 6, buff=0.22).move_to(counter)
            tag5 = price_tag("$5").next_to(counter, UP, buff=0.2).align_to(counter, RIGHT)
            q0 = crowd(4, scale=0.6, seed=3).move_to(RIGHT * 2.3 + DOWN * 0.3)
            self.play(FadeIn(counter), FadeIn(cl), LaggedStart(*[FadeIn(s_, scale=0.6) for s_ in slices], lag_ratio=0.05), run_time=1.2)
            self.play(FadeIn(tag5, shift=DOWN * 0.2), LaggedStart(*[FadeIn(p, shift=LEFT * 0.3) for p in q0], lag_ratio=0.1), run_time=1.0)

        # c3 $1 rule, celebration
        with self.say() as d:
            notice = panel(3.6, 1.0, PANEL_2, RED_).move_to(UP * 2.7 + RIGHT * 2.8)
            nt = TB("New rule: pizza = $1", 24, WHITE_).move_to(notice)
            self.play(FadeIn(notice), Write(nt), run_time=1.0)
            tag1 = price_tag("$1").move_to(tag5)
            self.play(FadeOut(tag5, shift=UP * 0.3), FadeIn(tag1, shift=UP * 0.3), run_time=0.6)
            self.play(*[p.animate(rate_func=there_and_back).shift(UP * 0.35) for p in q0], run_time=0.6)
            self.play(*[p.animate(rate_func=there_and_back).shift(UP * 0.35) for p in q0], run_time=0.6)

        # c4 same number of slices
        with self.say() as d:
            br = Brace(counter, DOWN, color=GOLD)
            bl = T("still 12 slices", 24, GOLD).next_to(br, DOWN, buff=0.1)
            self.play(GrowFromCenter(br), FadeIn(bl), run_time=0.8)
            self.play(Indicate(slices, color=GOLD, scale_factor=1.05), run_time=1.0)

        # c5 more students want pizza
        with self.say() as d:
            more = crowd(14, cols=7, scale=0.55, seed=12).move_to(RIGHT * 3.6 + DOWN * 0.6)
            self.play(q0.animate.move_to(RIGHT * 0.9 + DOWN * 0.3), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(p, shift=LEFT * 0.6) for p in more], lag_ratio=0.06), run_time=1.8)
            bag = VGroup(T("brought lunch → buys pizza", 20, MUTED), T("extra slices because it's cheap", 20, MUTED)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(more, DOWN, buff=0.35)
            self.play(FadeIn(bag[0]), run_time=0.5)
            self.wait(max(0, d * 0.25))
            self.play(FadeIn(bag[1]), run_time=0.5)

        # c6 sold out
        with self.say() as d:
            self.play(LaggedStart(*[FadeOut(s_, shift=RIGHT * 0.6) for s_ in slices], lag_ratio=0.06), run_time=1.6)
            so = TB("SOLD OUT", 44, RED_).move_to(counter).rotate(0.12)
            self.play(FadeIn(so, scale=1.5), more.animate.set_color(MUTED).set_opacity(0.6), run_time=0.7)

        # c7 shortage graph
        with self.say() as d:
            self.play(FadeOut(VGroup(counter, cl, so, tag1, q0, more, bag, br, bl, notice, nt)), run_time=0.6)
            base, cap, gap = control_graph("ceiling", 6.0, 4.3)
            VGroup(base, cap, gap).move_to(LEFT * 2.3 + DOWN * 0.2)
            self.play(Create(base[0][0]), FadeIn(base[0][1:]), Create(base[1]), Create(base[2]), FadeIn(base[3:]), run_time=1.2)
            self.play(Create(cap[0]), FadeIn(cap[1]), run_time=0.8)
            self.play(Create(gap[0]), FadeIn(gap[1]), run_time=0.8)
            self.play(GrowFromCenter(gap[2]), FadeIn(gap[3]), run_time=0.7)
            df = M(r"Q_d > Q_s", 56, RED_).move_to(RIGHT * 4.3 + UP * 0.8)
            dft = VGroup(T("quantity demanded", 22, WHITE_), T("exceeds quantity supplied", 22, WHITE_), T("at that price", 22, WHITE_)).arrange(DOWN, buff=0.08).next_to(df, DOWN, buff=0.4)
            self.play(Write(df), FadeIn(dft), run_time=1.2)

        # c8 housing, rising rent
        with self.say() as d:
            self.play(FadeOut(VGroup(base, cap, gap, df, dft)), run_time=0.6)
            blocks = VGroup(*[building("apartment", s, label=False) for s in (0.9, 1.1, 0.8, 1.2, 0.95)]).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to(LEFT * 3.0 + DOWN * 0.6)
            meter = Rectangle(width=0.6, height=4.0).set_stroke(GOLD, 2).move_to(RIGHT * 2.2 + DOWN * 0.1)
            rv = ValueTracker(0.8)
            fill = always_redraw(lambda: Rectangle(width=0.6, height=rv.get_value()).set_fill(RED_ if rv.get_value() > 2.6 else GOLD, 1).set_stroke(width=0).align_to(meter, DOWN).align_to(meter, LEFT))
            ml = T("Rent", 24, WHITE_).next_to(meter, UP, buff=0.2)
            seekers = VGroup(*[VGroup(person(MUTED, None, 0.5), T("?", 22, MUTED)) for _ in range(5)])
            for sk in seekers:
                sk[1].next_to(sk[0], UP, buff=0.05)
            seekers.arrange(RIGHT, buff=0.2).move_to(RIGHT * 4.9 + DOWN * 1.2)
            self.play(FadeIn(blocks, shift=UP * 0.3), Create(meter), FadeIn(ml), run_time=1.0)
            self.add(fill)
            self.play(rv.animate.set_value(3.4), run_time=2.0)
            self.play(LaggedStart(*[FadeIn(s_, shift=UP * 0.2) for s_ in seekers], lag_ratio=0.15), run_time=1.0)

        # c9 rent control
        with self.say() as d:
            capl = DashedLine(meter.get_left() + LEFT * 0.4 + UP * (-2.0 + 2.2), meter.get_right() + RIGHT * 0.4 + UP * (-2.0 + 2.2), color=RED_, stroke_width=4)
            capt = T("rent cap", 22, RED_).next_to(capl, RIGHT, buff=0.15)
            self.play(Create(capl), FadeIn(capt), run_time=0.8)
            self.play(rv.animate.set_value(2.2), run_time=1.0)
            fill.clear_updaters()
            tenant = person(BLUE_LT, None, 0.55).move_to(blocks[1].get_center() + DOWN * 0.3)
            relief = pill("relief for those who get one", GREEN_, 20).next_to(blocks, UP, buff=0.35)
            self.play(FadeIn(tenant, scale=0.5), FadeIn(relief, shift=DOWN * 0.2), run_time=0.9)

        # c10 over time, depends on details
        with self.say() as d:
            ot = VGroup(T("over time", 24, MUTED), Arrow(LEFT * 0.8, RIGHT * 0.8, color=MUTED, buff=0)).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.5)
            dp = pill("depends on the policy's details", GOLD, 22).next_to(ot, DOWN, buff=0.3)
            VGroup(ot, dp).move_to(LEFT * 3.1 + UP * 2.6)
            self.play(FadeOut(relief), FadeIn(ot), run_time=0.7)
            self.play(FadeIn(dp, shift=DOWN * 0.2), run_time=0.7)

        # c11 split screen: below market vs market-clearing
        with self.say() as d:
            self.play(FadeOut(VGroup(blocks, meter, fill, ml, seekers, capl, capt, tenant, ot, dp)), run_time=0.6)
            div = Line(UP * 3.4, DOWN * 3.4, color=GOLD_DIM, stroke_width=2)
            lt = TB("Rent far below market", 26, RED_).move_to(LEFT * 3.55 + UP * 3.0)
            rt = TB("Market-clearing rent", 26, BLUE_LT).move_to(RIGHT * 3.55 + UP * 3.0)
            la = VGroup(*[building("apartment", 0.55, label=False) for _ in range(3)]).arrange(RIGHT, buff=0.15).move_to(LEFT * 4.8 + DOWN * 0.3)
            lp = crowd(18, cols=6, scale=0.4, seed=4).move_to(LEFT * 1.9 + DOWN * 0.4)
            ra = VGroup(*[building("apartment", 0.55, label=False) for _ in range(5)]).arrange(RIGHT, buff=0.12).move_to(RIGHT * 2.4 + DOWN * 0.3)
            rp = crowd(5, cols=5, scale=0.4, seed=4).next_to(ra, DOWN, buff=0.35)
            l_cap = T("more applicants than apartments", 20, RED_).move_to(LEFT * 3.55 + DOWN * 2.6)
            r_cap = T("roughly matched", 20, BLUE_LT).move_to(RIGHT * 3.55 + DOWN * 2.6)
            self.play(Create(div), FadeIn(lt), FadeIn(rt), run_time=0.8)
            self.play(FadeIn(la), FadeIn(ra), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in lp], lag_ratio=0.04), LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in rp], lag_ratio=0.1), run_time=1.6)
            self.play(FadeIn(l_cap), FadeIn(r_cap), run_time=0.6)

        # c12 supply-side responses
        with self.say() as d:
            self.play(FadeOut(VGroup(div, lt, rt, la, lp, ra, rp, l_cap, r_cap)), run_time=0.6)
            b1 = building("apartment", 0.9, label=False)
            crack = VMobject().set_points_as_corners([b1.get_top() + DOWN * 0.3 + LEFT * 0.1, b1.get_center() + RIGHT * 0.15, b1.get_center() + DOWN * 0.3 + LEFT * 0.05, b1.get_bottom() + UP * 0.2 + RIGHT * 0.12]).set_stroke(RED_, 3)
            e1 = VGroup(b1, crack)
            b2 = VGroup(building("apartment", 0.9, label=False), Arrow(LEFT * 0.4, RIGHT * 0.4, color=MUTED, buff=0), building("shop", 0.75, label=False)).arrange(RIGHT, buff=0.15)
            crane = VGroup(Line(ORIGIN, UP * 1.6, color=MUTED, stroke_width=5), Line(UP * 1.6, UP * 1.6 + RIGHT * 1.2, color=MUTED, stroke_width=5),
                           Line(UP * 1.6 + RIGHT * 1.0, UP * 0.9 + RIGHT * 1.0, color=MUTED, stroke_width=2))
            pz = TB("Zz", 26, MUTED).next_to(crane, RIGHT, buff=0.1).shift(UP * 0.6)
            e3 = VGroup(crane, pz)
            effs = VGroup(e1, b2, e3).arrange(RIGHT, buff=1.6).shift(UP * 0.4)
            caps = VGroup(T("less maintenance", 22, WHITE_), T("converted to other uses", 22, WHITE_), T("less new rental building", 22, WHITE_))
            for c_, e_ in zip(caps, effs):
                c_.next_to(e_, DOWN, buff=0.4)
            caps.set_y(caps.get_y() if False else min(c.get_y() for c in caps))
            for c_ in caps:
                c_.set_y(-1.6)
            per = max(1.2, (d - 0.6) / 3)
            for e_, c_ in zip(effs, caps):
                self.play(FadeIn(e_, shift=UP * 0.2), FadeIn(c_), run_time=0.9)
                self.wait(max(0, per - 0.9))

        # c13 supply grows slower than demand
        with self.say() as d:
            self.play(FadeOut(VGroup(effs, caps)), run_time=0.5)
            axg = econ_axes(7.0, 3.8, "Time", "Units", x_max=10, y_max=10).move_to(LEFT * 1.4 + DOWN * 0.3)
            ax = axg[0]
            dem = ax.plot(lambda t: 2 + 0.75 * t, x_range=[0, 9.5], color=BLUE_LT, stroke_width=4)
            sup = ax.plot(lambda t: 2 + 0.25 * t, x_range=[0, 9.5], color=GOLD, stroke_width=4)
            dl = T("people wanting apartments", 20, BLUE_LT).next_to(dem.get_end(), RIGHT, buff=0.15)
            sl = T("available apartments", 20, GOLD).next_to(sup.get_end(), RIGHT, buff=0.15)
            self.play(Create(ax), FadeIn(axg[1:]), run_time=0.8)
            self.play(Create(dem), Create(sup), run_time=2.2)
            self.play(FadeIn(dl), FadeIn(sl), run_time=0.5)
            gapl = Line(ax.c2p(9, 2 + 0.25 * 9), ax.c2p(9, 2 + 0.75 * 9), color=RED_, stroke_width=6)
            gtx = VGroup(T("shortage", 22, RED_), T("waiting lists", 20, RED_)).arrange(DOWN, buff=0.06).next_to(gapl, LEFT, buff=0.2).shift(DOWN * 0.45)
            self.play(Create(gapl), FadeIn(gtx), run_time=0.9)

        # c14 be precise
        with self.say() as d:
            self.play(FadeOut(VGroup(axg, dem, sup, dl, sl, gapl, gtx)), run_time=0.6)
            pp = TB("Rent regulation is not one single policy.", 38, GOLD).to_edge(UP, buff=0.7)
            self.play(Write(pp), run_time=1.4)
            variants = VGroup(*[panel(2.8, 1.4, PANEL, MUTED) for _ in range(4)]).arrange(RIGHT, buff=0.25).shift(DOWN * 0.2)
            vt = ["hard cap", "annual limit", "new builds exempt", "tied to inflation"]
            vts = VGroup(*[T(x, 21, WHITE_).move_to(v) for x, v in zip(vt, variants)])
            self.play(LaggedStart(*[FadeIn(VGroup(v, t_), shift=UP * 0.2) for v, t_ in zip(variants, vts)], lag_ratio=0.2), run_time=1.4)

        # c15 effects depend on
        with self.say() as d:
            self.play(FadeOut(VGroup(variants, vts)), run_time=0.5)
            fac = ["how it's designed", "housing available", "new construction exempt?", "enforcement"]
            fps = VGroup(*[pill(x, BLUE_LT, 24) for x in fac]).arrange_in_grid(2, 2, buff=(0.6, 0.5)).shift(DOWN * 0.4)
            per = max(0.8, (d - 0.5) / 4)
            for f_ in fps:
                self.play(FadeIn(f_, scale=0.8), run_time=0.6)
                self.wait(max(0, per - 0.6))

        # c16 trade-off between groups
        with self.say() as d:
            self.play(FadeOut(VGroup(pp, fps)), run_time=0.5)
            lft = VGroup(person(BLUE_LT, None, 0.9), TB("Existing tenants", 26, WHITE_), T("protected", 24, GREEN_)).arrange(DOWN, buff=0.2).move_to(LEFT * 3.2)
            rgt = VGroup(person(MUTED, None, 0.9), TB("Future renters", 26, WHITE_), T("face challenges", 24, RED_)).arrange(DOWN, buff=0.2).move_to(RIGHT * 3.2)
            amp = T("while", 26, MUTED)
            self.play(FadeIn(lft, shift=RIGHT * 0.3), run_time=0.8)
            self.play(FadeIn(amp), run_time=0.4)
            self.play(FadeIn(rgt, shift=LEFT * 0.3), run_time=0.8)

        # c17 price floor
        with self.say() as d:
            self.play(FadeOut(VGroup(lft, rgt, amp)), run_time=0.5)
            farm = building("farm", 1.2).move_to(LEFT * 4.2 + DOWN * 0.3)
            gov = building("government", 0.9).move_to(RIGHT * 4.3 + UP * 1.0)
            gtag = price_tag("guaranteed $8").next_to(farm, UP, buff=0.5)
            mkt = T("market price ≈ $5", 22, MUTED).next_to(gtag, DOWN, buff=0.15)
            ln = Arrow(gov.get_left(), gtag.get_right(), color=GOLD, buff=0.2, stroke_width=3)
            self.play(FadeIn(farm), FadeIn(gov), run_time=0.8)
            self.play(GrowArrow(ln), FadeIn(gtag, shift=LEFT * 0.2), run_time=1.0)
            self.play(FadeIn(mkt), run_time=0.5)

        # c18 more produced, less bought
        with self.say() as d:
            produced = VGroup(*[crate() for _ in range(15)]).arrange_in_grid(3, 5, buff=0.05).next_to(farm, RIGHT, buff=0.6).align_to(farm, DOWN)
            self.play(LaggedStart(*[FadeIn(c_, shift=DOWN * 0.3) for c_ in produced], lag_ratio=0.06), run_time=1.6)
            buyers = crowd(3, scale=0.55, seed=6).move_to(RIGHT * 2.0 + DOWN * 2.2)
            bought = VGroup(*[produced[i] for i in (14, 13, 12, 11)])
            self.wait(max(0, d * 0.3))
            self.play(FadeIn(buyers), run_time=0.5)
            self.play(*[c_.animate.move_to(buyers[i % 3].get_top() + UP * 0.2) for i, c_ in enumerate(bought)], run_time=1.0)
            self.play(FadeOut(bought), run_time=0.4)

        # c19 surplus
        with self.say() as d:
            rest = VGroup(*[produced[i] for i in range(11)])
            whs = building("factory", 1.0, label=False).move_to(RIGHT * 4.3 + DOWN * 1.2)
            whl = T("Government storage", 20, MUTED).next_to(whs, DOWN, buff=0.12)
            sp = TB("Surplus", 40, RED_).move_to(UP * 2.4)
            self.play(FadeIn(sp, scale=1.3), run_time=0.6)
            extra = VGroup(*[crate() for _ in range(10)]).arrange_in_grid(2, 5, buff=0.05).next_to(rest, UP, buff=0.05)
            self.play(LaggedStart(*[FadeIn(c_, shift=DOWN * 0.2) for c_ in extra], lag_ratio=0.08), run_time=1.0)
            self.play(FadeIn(whs), FadeIn(whl), run_time=0.6)
            self.play(VGroup(rest, extra).animate.scale(0.6).next_to(whs, LEFT, buff=0.3), run_time=1.2)

        # c20 two graphs: ceiling vs floor
        with self.say() as d:
            self.play(FadeOut(VGroup(farm, gov, gtag, mkt, ln, produced, rest, extra, buyers, whs, whl, sp)), run_time=0.6)
            b1_, c1_, g1_ = control_graph("ceiling", 4.6, 3.3)
            b2_, c2_, g2_ = control_graph("floor", 4.6, 3.3)
            G1 = VGroup(b1_, c1_, g1_).move_to(LEFT * 3.4 + DOWN * 0.4)
            G2 = VGroup(b2_, c2_, g2_).move_to(RIGHT * 3.1 + DOWN * 0.4)
            t1 = VGroup(TB("Ceiling set too low", 26, WHITE_)).next_to(G1, UP, buff=0.4)
            t2 = VGroup(TB("Floor set too high", 26, WHITE_)).next_to(G2, UP, buff=0.4)
            self.play(FadeIn(b1_), FadeIn(t1), run_time=0.7)
            self.play(Create(c1_[0]), FadeIn(c1_[1]), FadeIn(g1_), run_time=1.2)
            self.wait(max(0, d * 0.3 - 1.0))
            self.play(FadeIn(b2_), FadeIn(t2), run_time=0.7)
            self.play(Create(c2_[0]), FadeIn(c2_[1]), FadeIn(g2_), run_time=1.2)

        # c21 not automatically bad
        with self.say() as d:
            self.play(FadeOut(VGroup(G1, G2, t1, t2)), run_time=0.6)
            nb = T("Not every intervention is automatically bad.", 36, WHITE_).to_edge(UP, buff=0.8)
            self.play(FadeIn(nb, shift=DOWN * 0.2), run_time=0.8)
            reasons = VGroup(*[pill(x, BLUE_LT, 24) for x in ("protect vulnerable people", "stabilise markets", "address market failures")]).arrange(DOWN, buff=0.35).shift(DOWN * 0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in reasons], lag_ratio=0.4), run_time=2.2)

        # c22 trade-offs: balance
        with self.say() as d:
            self.play(FadeOut(VGroup(nb, reasons)), run_time=0.5)
            post = Line(DOWN * 1.8, UP * 0.6, color=GOLD, stroke_width=5)
            beam = Line(LEFT * 2.6, RIGHT * 2.6, color=GOLD, stroke_width=5).move_to(UP * 0.6)
            pans = VGroup(*[VGroup(Line(UP * 0.0, DOWN * 0.9, color=MUTED, stroke_width=2), Arc(radius=0.7, start_angle=PI, angle=PI, color=GOLD, stroke_width=4).shift(DOWN * 0.9)) for _ in range(2)])
            pans[0].move_to(beam.get_left(), aligned_edge=UP)
            pans[1].move_to(beam.get_right(), aligned_edge=UP)
            bal = VGroup(beam, pans)
            lb = T("intended benefits", 22, GREEN_).next_to(pans[0], DOWN, buff=0.2)
            rb = T("incentives & trade-offs", 22, RED_).next_to(pans[1], DOWN, buff=0.2)
            self.play(Create(post), Create(beam), FadeIn(pans), run_time=1.0)
            self.play(FadeIn(lb), FadeIn(rb), run_time=0.6)
            self.play(Rotate(bal, 0.12, about_point=beam.get_center()), lb.animate.shift(DOWN * 0.31), rb.animate.shift(UP * 0.31), run_time=0.8, rate_func=there_and_back)

        # c23 the better question
        with self.say() as d:
            self.play(FadeOut(VGroup(post, bal, lb, rb)), run_time=0.5)
            q1 = T("Is the price lower?", 40, MUTED).shift(UP * 1.2)
            self.play(FadeIn(q1), run_time=0.6)
            cr = Line(q1.get_left(), q1.get_right(), color=RED_, stroke_width=4)
            self.wait(0.6)
            self.play(Create(cr), VGroup(q1).animate.set_opacity(0.5), run_time=0.5)
            q2a = TB("What happens to", 36, WHITE_)
            q2b = VGroup(*[TB(w, 36, GOLD) for w in ("supply,", "demand,", "quality,", "and access")]).arrange(RIGHT, buff=0.25)
            q2c = TB("after the price changes?", 36, WHITE_)
            q2 = VGroup(q2a, q2b, q2c).arrange(DOWN, buff=0.22).shift(DOWN * 0.9)
            self.play(FadeIn(q2a), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.15) for w in q2b], lag_ratio=0.3), run_time=1.6)
            self.play(FadeIn(q2c), run_time=0.5)
        self.play(FadeOut(VGroup(q1, cr, q2)), run_time=0.8)
