from common import *

ORANGE = "#E8963C"
CUKE = "#7FBF6A"


class S06(DocScene):
    KEY = "s06"

    def construct(self):
        card = chapter_card(5, "Profits & Losses", "The feedback system")
        self.play(FadeIn(card[0], shift=DOWN * 0.2), Write(card[1]), run_time=1.2)
        self.play(GrowFromCenter(card[2]), FadeIn(card[3]), run_time=0.7)
        self.gap(1.0)
        self.play(FadeOut(card, shift=UP * 0.3), run_time=0.6)

        # c1 juice shop
        with self.say() as d:
            shop = building("shop", 1.6, label=False).move_to(LEFT * 3.6 + DOWN * 0.2)
            sign = TB("Alex's Juice", 26, BG)
            sign_bg = RoundedRectangle(corner_radius=0.1, width=sign.width + 0.4, height=0.5).set_fill(GOLD, 1).set_stroke(width=0).next_to(shop, UP, buff=0.1)
            sign.move_to(sign_bg)
            a = alex(1.0).next_to(shop, RIGHT, buff=0.5).align_to(shop, DOWN)
            self.play(FadeIn(shop, shift=UP * 0.3), FadeIn(a), run_time=1.0)
            self.play(FadeIn(sign_bg), Write(sign), run_time=0.8)

        # c2 two products
        with self.say() as d:
            oj = VGroup(cup(ORANGE, 0.9), T("Orange", 24, ORANGE)).arrange(DOWN, buff=0.2)
            cj = VGroup(cup(CUKE, 0.9), T("Cucumber", 24, CUKE)).arrange(DOWN, buff=0.2)
            prods = VGroup(oj, cj).arrange(RIGHT, buff=1.2).move_to(RIGHT * 3.3 + DOWN * 0.1)
            self.play(LaggedStart(FadeIn(oj, shift=UP * 0.3), FadeIn(cj, shift=UP * 0.3), lag_ratio=0.4), run_time=1.2)

        # c3 costs flow out
        with self.say() as d:
            self.play(FadeOut(prods), run_time=0.4)
            costs = ["ingredients", "packaging", "electricity", "rent", "transport"]
            cps = VGroup(*[pill(c_, RED_, 22) for c_ in costs]).arrange(DOWN, buff=0.22).move_to(RIGHT * 3.8)
            per = max(0.6, (d - 0.6) / 5)
            for cp in cps:
                c0 = coin(0.13).move_to(shop.get_right())
                self.play(FadeIn(cp, shift=LEFT * 0.2), c0.animate.move_to(cp.get_left()).set_opacity(0), run_time=min(0.8, per))
                self.remove(c0)
                self.wait(max(0, per - 0.8))

        # c4 the numbers after one month
        with self.say() as d:
            self.play(FadeOut(VGroup(cps, sign, sign_bg)), VGroup(shop, a).animate.scale(0.7).to_corner(DL, buff=0.6), run_time=0.7)
            dash = panel(7.2, 4.6, PANEL, GOLD_DIM).move_to(RIGHT * 1.4 + UP * 0.1)
            dt = TB("Month 1: cups sold", 26, WHITE_).move_to(dash.get_top() + DOWN * 0.45)
            ax = Line(dash.get_left() + RIGHT * 0.8 + DOWN * 1.6, dash.get_right() + LEFT * 0.8 + DOWN * 1.6, color=MUTED)
            self.play(FadeIn(dash), FadeIn(dt), Create(ax), run_time=0.8)
            vo = ValueTracker(0.01)
            vc = ValueTracker(0.01)
            bo = always_redraw(lambda: Rectangle(width=1.4, height=vo.get_value()).set_fill(ORANGE, 1).set_stroke(width=0).move_to(ax.get_center() + LEFT * 1.5, aligned_edge=DOWN))
            bc = always_redraw(lambda: Rectangle(width=1.4, height=vc.get_value()).set_fill(CUKE, 1).set_stroke(width=0).move_to(ax.get_center() + RIGHT * 1.5, aligned_edge=DOWN))
            no = always_redraw(lambda: TB(f"{round(vo.get_value() / 2.6 * 600)}", 26, ORANGE).next_to(bo, UP, buff=0.1))
            nc = always_redraw(lambda: TB(f"{round(vc.get_value() / 2.6 * 600)}", 26, CUKE).next_to(bc, UP, buff=0.1))
            lo = T("Orange", 22, ORANGE).next_to(ax.get_center() + LEFT * 1.5, DOWN, buff=0.15)
            lc = T("Cucumber", 22, CUKE).next_to(ax.get_center() + RIGHT * 1.5, DOWN, buff=0.15)
            self.add(bo, bc, no, nc)
            self.play(FadeIn(lo), FadeIn(lc), vo.animate.set_value(2.6), vc.animate.set_value(0.3467), run_time=2.0)
            for m in (bo, bc, no, nc):
                m.clear_updaters()

        # c5 what should he do?
        with self.say() as d:
            q = TB("What should he do?", 30, GOLD).next_to(dash, UP, buff=0.2)
            self.play(FadeIn(q, shift=DOWN * 0.2), run_time=0.6)
            o1 = pill("keep both equal", MUTED, 22)
            o2 = pill("ask what customers want", GOLD, 22)
            opts = VGroup(o1, o2).arrange(RIGHT, buff=0.4).next_to(dash, DOWN, buff=0.25).shift(RIGHT * 0.4)
            self.play(FadeIn(o1), run_time=0.5)
            self.wait(max(0, d * 0.3))
            self.play(FadeIn(o2), o1.animate.set_opacity(0.4), run_time=0.6)

        # c6 three possible moves
        with self.say() as d:
            self.play(FadeOut(VGroup(dash, dt, ax, bo, bc, no, nc, lo, lc, q, opts)), run_time=0.6)
            moves = VGroup(
                VGroup(cup(ORANGE, 0.6), T("+", 36, GOLD), cup(ORANGE, 0.6), T("make more orange", 22, WHITE_)),
                VGroup(cup(CUKE, 0.6), T("↻", 34, GOLD), cup(CUKE, 0.6), T("improve the recipe", 22, WHITE_)),
                VGroup(cup(CUKE, 0.6), T("×", 40, RED_), T("stop selling it", 22, WHITE_)),
            )
            for m in moves:
                m.arrange(RIGHT, buff=0.2)
            moves.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 1.2)
            per = max(0.9, (d - 0.6) / 3)
            for m in moves:
                self.play(FadeIn(m, shift=RIGHT * 0.2), run_time=0.7)
                self.wait(max(0, per - 0.7))

        # c7 profit and loss
        with self.say() as d:
            self.play(FadeOut(VGroup(moves, shop, a)), run_time=0.6)
            title = VGroup(TB("Profit", 64, GREEN_), T("&", 44, MUTED), TB("Loss", 64, RED_)).arrange(RIGHT, buff=0.35)
            self.play(Write(title), run_time=1.2)

        # c8 the equation, two worked cases
        with self.say() as d:
            self.play(title.animate.scale(0.45).to_edge(UP, buff=0.4), run_time=0.6)
            eq = MathTex(r"\text{Profit}", r"=", r"\text{Total Revenue}", r"-", r"\text{Total Cost}", font_size=54, color=WHITE_).shift(UP * 1.6)
            eq[0].set_color(GOLD)
            self.play(Write(eq), run_time=1.6)
            r1 = MathTex(r"\text{Orange:}", r"\ \$3{,}000", r"-", r"\$1{,}800", r"=", r"+\$1{,}200", font_size=44, color=WHITE_)
            r1[0].set_color(ORANGE)
            r1[5].set_color(GREEN_)
            r2 = MathTex(r"\text{Cucumber:}", r"\ \$400", r"-", r"\$900", r"=", r"-\$500", font_size=44, color=WHITE_)
            r2[0].set_color(CUKE)
            r2[5].set_color(RED_)
            rows = VGroup(r1, r2).arrange(DOWN, buff=0.5, aligned_edge=LEFT).shift(DOWN * 0.8)
            self.play(Write(r1[:5]), run_time=1.2)
            self.play(Write(r1[5]), run_time=0.6)
            self.play(Write(r2[:5]), run_time=1.2)
            self.play(Write(r2[5]), run_time=0.6)
            ex = T("illustrative monthly numbers", 18, MUTED).to_edge(DOWN, buff=0.4)
            self.play(FadeIn(ex), run_time=0.4)

        # c9 feedback loop
        with self.say() as d:
            self.play(FadeOut(VGroup(eq, rows, ex)), run_time=0.6)
            nodes = ["Customers buy", "Revenue & costs", "Profit or loss", "Business adjusts"]
            pos = [UP * 1.9, RIGHT * 4.0, DOWN * 1.9, LEFT * 4.0]
            np_ = VGroup(*[pill(n, GOLD, 24).move_to(p) for n, p in zip(nodes, pos)])
            arcs = VGroup(*[CurvedArrow(np_[i].get_center() + (pos[(i + 1) % 4] - pos[i]) * 0.28, np_[(i + 1) % 4].get_center() - (pos[(i + 1) % 4] - pos[i]) * 0.28, angle=-PI / 4, color=GOLD_DIM) for i in range(4)])
            self.play(LaggedStart(*[FadeIn(n, scale=0.8) for n in np_], lag_ratio=0.25), run_time=1.4)
            self.play(LaggedStart(*[Create(a_) for a_ in arcs], lag_ratio=0.25), run_time=1.4)
            fb = TB("feedback", 34, WHITE_)
            self.play(FadeIn(fb, scale=0.8), *[pulse_along(a_, GOLD, 6) for a_ in arcs], run_time=1.2)

        # c10 what each signal may indicate
        with self.say() as d:
            self.play(FadeOut(VGroup(np_, arcs, fb)), run_time=0.6)
            pt = VGroup(TB("Profit", 34, GREEN_), T("customers may value it", 24, WHITE_), T("enough to cover its costs", 24, WHITE_)).arrange(DOWN, buff=0.15)
            lt = VGroup(TB("Loss", 34, RED_), T("resources may be used", 24, WHITE_), T("in an unsustainable way", 24, WHITE_)).arrange(DOWN, buff=0.15)
            pp = panel(5.4, 2.6, PANEL, GREEN_)
            lp = panel(5.4, 2.6, PANEL, RED_)
            G = VGroup(VGroup(pp, pt), VGroup(lp, lt)).arrange(RIGHT, buff=0.6)
            pt.move_to(pp)
            lt.move_to(lp)
            self.play(FadeIn(pp), FadeIn(pt), run_time=0.8)
            self.wait(max(0, d * 0.4 - 0.8))
            self.play(FadeIn(lp), FadeIn(lt), run_time=0.8)

        # c11 the caveat
        with self.say() as d:
            self.play(FadeOut(G), run_time=0.5)
            c1 = VGroup(TB("Profit", 40, GREEN_), M(r"\neq", 60, WHITE_), T("socially beneficial", 36, WHITE_)).arrange(RIGHT, buff=0.35)
            c2 = VGroup(TB("Loss", 40, RED_), M(r"\neq", 60, WHITE_), T("no value", 36, WHITE_)).arrange(RIGHT, buff=0.35)
            cg = VGroup(c1, c2).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
            self.play(Write(c1), run_time=1.2)
            self.wait(max(0, d * 0.4 - 1.2))
            self.play(Write(c2), run_time=1.0)

        # c12 public benefits vs imposed costs
        with self.say() as d:
            self.play(FadeOut(cg), run_time=0.5)
            left = VGroup(building("school", 1.1, label=False), T("public benefits not", 22, WHITE_), T("captured in returns", 22, WHITE_)).arrange(DOWN, buff=0.15)
            right = VGroup(building("factory", 1.1, label=False), T("profits while imposing", 22, WHITE_), T("costs on others", 22, WHITE_)).arrange(DOWN, buff=0.15)
            heart = T("♥", 34, GREEN_).next_to(left[0], UR, buff=0.0)
            VGroup(left, right).arrange(RIGHT, buff=2.0)
            heart.next_to(left[0], UR, buff=-0.1)
            self.play(FadeIn(left, shift=UP * 0.2), FadeIn(heart), run_time=0.9)
            self.wait(max(0, d * 0.45 - 0.9))
            self.play(FadeIn(right, shift=UP * 0.2), right[0][3].animate.set_color(RED_), run_time=0.9)

        # c13 externality: polluted river
        with self.say() as d:
            self.play(FadeOut(VGroup(left, right, heart)), run_time=0.5)
            river = VMobject().set_points_smoothly([LEFT * 7 + DOWN * 1.2, LEFT * 3 + DOWN * 0.8, ORIGIN + DOWN * 1.6, RIGHT * 3 + DOWN * 1.0, RIGHT * 7 + DOWN * 1.6]).set_stroke(BLUE_, 26)
            fac = building("factory", 1.0, label=False).move_to(LEFT * 4.0 + UP * 1.0)
            town = VGroup(*[building("house", 0.6, label=False) for _ in range(3)]).arrange(RIGHT, buff=0.15).move_to(RIGHT * 3.8 + UP * 0.6)
            tl = T("community downstream", 20, MUTED).next_to(town, UP, buff=0.15)
            self.play(Create(river), FadeIn(fac), FadeIn(town), FadeIn(tl), run_time=1.2)
            rev = VGroup(coin(0.14), coin(0.14), coin(0.14)).arrange(RIGHT, buff=0.05).next_to(fac, UP, buff=0.2)
            self.play(LaggedStart(*[FadeIn(c_, shift=DOWN * 0.2) for c_ in rev], lag_ratio=0.2), run_time=0.7)
            pipe = Line(fac.get_bottom(), river.point_from_proportion(0.27), color=MUTED, stroke_width=6)
            dirty = river.copy().pointwise_become_partial(river, 0.27, 1.0).set_stroke("#6B5B3A", 26)
            self.play(Create(pipe), run_time=0.5)
            self.play(Create(dirty), run_time=2.0)
            ext = TB("Externality", 34, RED_).move_to(DOWN * 2.8)
            self.play(Write(ext), run_time=0.7)

        # c14 private cost vs full cost
        with self.say() as d:
            self.play(FadeOut(VGroup(river, dirty, pipe, fac, town, tl, rev, ext)), run_time=0.5)
            bars, labs = bar_chart([2.0, 3.6], ["Factory's private cost", "Full cost to society"], [GOLD_DIM, RED_], 3.6, h=3.6, bw=1.5, buff=2.4)
            G = VGroup(bars, labs).move_to(LEFT * 1.8 + DOWN * 0.2)
            self.play(GrowFromEdge(bars[0], DOWN), FadeIn(labs[0]), run_time=0.9)
            self.play(GrowFromEdge(bars[1], DOWN), FadeIn(labs[1]), run_time=0.9)
            gapb = Brace(Line(bars[1].get_corner(UR), bars[1].get_corner(UR) + DOWN * 1.6), RIGHT, color=RED_)
            gl = T("not in the price", 22, RED_).next_to(gapb, RIGHT, buff=0.1)
            self.play(GrowFromCenter(gapb), FadeIn(gl), run_time=0.7)
            fix = pill("rules & institutions", BLUE_LT, 24).move_to(RIGHT * 4.6 + DOWN * 2.2)
            self.play(FadeIn(fix, shift=UP * 0.2), run_time=0.7)

        # c15 investors and product development
        with self.say() as d:
            self.play(FadeOut(VGroup(G, gapb, gl, fix)), run_time=0.5)
            inv = building("bank", 1.0).move_to(LEFT * 4.6 + UP * 0.4)
            bA = VGroup(building("shop", 0.8, label=False), T("profitable", 20, GREEN_)).arrange(DOWN, buff=0.12).move_to(RIGHT * 3.4 + UP * 1.4)
            bB = VGroup(building("shop", 0.8, label=False), T("loss-making", 20, RED_)).arrange(DOWN, buff=0.12).move_to(RIGHT * 3.4 + DOWN * 1.6)
            pa = ArcBetweenPoints(inv.get_right(), bA.get_left(), angle=-0.3).set_stroke(GOLD, 3)
            pb = ArcBetweenPoints(inv.get_right(), bB.get_left(), angle=0.3).set_stroke(MUTED, 1.5, 0.4)
            self.play(FadeIn(inv), FadeIn(bA), FadeIn(bB), run_time=0.8)
            self.play(Create(pa), Create(pb), run_time=0.8)
            for _ in range(2):
                cs = [MoveAlongPath(coin(0.12), pa) for _ in range(1)]
                self.play(*cs, run_time=0.9)
                for c_ in cs:
                    self.remove(c_.mobject)

        # c16 expand vs exit
        with self.say() as d:
            self.play(bA.animate.scale(1.35), run_time=1.0)
            self.play(bB.animate.set_opacity(0.15).shift(DOWN * 0.2), pb.animate.set_stroke(opacity=0), run_time=1.0)
            el = T("expand", 22, GREEN_).next_to(bA, RIGHT, buff=0.3)
            xl = T("leave", 22, RED_).next_to(bB, RIGHT, buff=0.3)
            self.play(FadeIn(el), FadeIn(xl), run_time=0.5)

        # c17 a world where nobody fails
        with self.say() as d:
            self.play(FadeOut(VGroup(inv, bA, bB, pa, pb, el, xl, title)), run_time=0.5)
            ttl = T("If businesses could never fail…", 34, MUTED).to_edge(UP, buff=0.6)
            self.play(FadeIn(ttl), run_time=0.6)
            bucket = Polygon([-1.0, 0.8, 0], [1.0, 0.8, 0], [0.75, -0.8, 0], [-0.75, -0.8, 0]).set_fill(PANEL_2, 1).set_stroke(MUTED, 3).move_to(DOWN * 0.3)
            bl = T("wasteful firm", 20, MUTED).next_to(bucket, DOWN, buff=0.7)
            holes = VGroup(*[Dot(bucket.get_bottom() + RIGHT * x + UP * 0.1, radius=0.05, color=BG) for x in (-0.4, 0, 0.4)])
            self.play(FadeIn(bucket), FadeIn(holes), FadeIn(bl), run_time=0.6)
            for k in range(3):
                drops = VGroup(*[coin(0.12).move_to(UP * 2.4 + RIGHT * (i - 1) * 0.4) for i in range(3)])
                leaks = VGroup(*[coin(0.1).move_to(h) for h in holes])
                self.play(LaggedStart(*[c_.animate.move_to(bucket.get_center()) for c_ in drops], lag_ratio=0.2), run_time=0.8)
                self.remove(*drops)
                self.play(*[c_.animate.shift(DOWN * 0.8).set_opacity(0) for c_ in leaks], run_time=0.6)
                self.remove(*leaks)

        # c18 resources tied up
        with self.say() as d:
            self.play(FadeOut(VGroup(bucket, holes, bl)), run_time=0.4)
            res = VGroup(*[pill(x, MUTED, 22) for x in ("workers", "equipment", "land", "capital")]).arrange(RIGHT, buff=0.3).shift(UP * 0.5)
            lock = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.32, height=0.24).set_fill(GOLD_DIM, 1).set_stroke(width=0) for _ in res])
            for l_, r_ in zip(lock, res):
                l_.next_to(r_, UP, buff=0.1)
            tied = T("tied up in activities customers no longer value", 22, MUTED).next_to(res, DOWN, buff=0.3)
            self.play(FadeIn(res), FadeIn(lock), FadeIn(tied), run_time=0.9)
            k1 = VGroup(T("competition", 26, WHITE_), Arrow(UP * 0.3, DOWN * 0.3, color=RED_, buff=0)).arrange(RIGHT, buff=0.15)
            k2 = VGroup(T("innovation", 26, WHITE_), Arrow(UP * 0.3, DOWN * 0.3, color=RED_, buff=0)).arrange(RIGHT, buff=0.15)
            kk = VGroup(k1, k2).arrange(RIGHT, buff=1.4).shift(DOWN * 2.0)
            self.wait(max(0, d * 0.45 - 0.9))
            self.play(FadeIn(k1, shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(k2, shift=UP * 0.2), run_time=0.6)

        # c19 human costs
        with self.say() as d:
            self.play(FadeOut(VGroup(res, lock, tied, kk, ttl)), run_time=0.5)
            hc = TB("Failure has human costs", 38, RED_).to_edge(UP, buff=0.6)
            self.play(FadeIn(hc), run_time=0.6)
            groups = VGroup(
                VGroup(crowd(3, scale=0.6, seed=2), T("jobs lost", 22, WHITE_)),
                VGroup(VGroup(person(MUTED, None, 0.7), person(MUTED, None, 0.5)).arrange(RIGHT, buff=0.1, aligned_edge=DOWN), T("income lost", 22, WHITE_)),
                VGroup(VGroup(*[building("house", 0.5, label=False) for _ in range(3)]).arrange(RIGHT, buff=0.1), T("communities suffer", 22, WHITE_)),
            )
            for g in groups:
                g.arrange(DOWN, buff=0.25)
            groups.arrange(RIGHT, buff=1.4, aligned_edge=DOWN).shift(DOWN * 0.3)
            per = max(0.9, (d - 1.1) / 3)
            for g in groups:
                self.play(FadeIn(g, shift=UP * 0.2), g[0].animate.set_color(MUTED), run_time=0.8)
                self.wait(max(0, per - 0.8))

        # c20 the goal: understand feedback
        with self.say() as d:
            self.play(FadeOut(VGroup(hc, groups)), run_time=0.5)
            l1 = T("The goal isn't to celebrate failure.", 34, MUTED)
            l2 = VGroup(T("It's to understand how", 34, WHITE_), TB("feedback", 34, GOLD), T("guides", 34, WHITE_)).arrange(RIGHT, buff=0.22)
            l3 = T("the use of scarce resources.", 34, WHITE_)
            g = VGroup(l1, l2, l3).arrange(DOWN, buff=0.3)
            self.play(FadeIn(l1), run_time=0.7)
            self.wait(max(0, d * 0.25))
            self.play(FadeIn(l2), FadeIn(l3), run_time=0.9)

        # c21 summary
        with self.say() as d:
            self.play(FadeOut(g), run_time=0.5)
            s1 = VGroup(TB("Profit", 44, GREEN_), T("→ where value may be created", 34, WHITE_)).arrange(RIGHT, buff=0.3)
            s2 = VGroup(TB("Loss", 44, RED_), T("→ where something may need to change", 34, WHITE_)).arrange(RIGHT, buff=0.3)
            sg = VGroup(kicker("principle 5"), s1, s2).arrange(DOWN, buff=0.45)
            s2.align_to(s1, LEFT)
            self.play(FadeIn(sg[0]), Write(s1), run_time=1.3)
            self.play(Write(s2), run_time=1.3)
        self.play(FadeOut(sg), run_time=0.8)
