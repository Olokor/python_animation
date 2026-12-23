from common import *


def laptop(s=1.0):
    scr = RoundedRectangle(corner_radius=0.06, width=1.2, height=0.8).set_fill(PANEL_2, 1).set_stroke(GOLD, 2.5)
    base = Polygon([-0.75, 0, 0], [0.75, 0, 0], [0.62, 0.12, 0], [-0.62, 0.12, 0]).set_fill(GOLD, 1).set_stroke(width=0)
    base.next_to(scr, DOWN, buff=0.02)
    return VGroup(scr, base).scale(s)


def plane(s=1.0):
    body = Polygon([-0.8, 0, 0], [0.7, 0.08, 0], [0.85, 0, 0], [0.7, -0.08, 0]).set_fill(WHITE_, 1).set_stroke(width=0)
    wing = Polygon([-0.1, 0, 0], [0.15, 0, 0], [-0.25, 0.55, 0], [-0.4, 0.55, 0]).set_fill(BLUE_LT, 1).set_stroke(width=0)
    wing2 = wing.copy().flip(RIGHT, about_point=ORIGIN)
    tail = Polygon([-0.8, 0, 0], [-0.6, 0, 0], [-0.75, 0.3, 0]).set_fill(BLUE_LT, 1).set_stroke(width=0)
    return VGroup(wing2, body, wing, tail).rotate(0.2).scale(s)


def growth_icon(s=1.0):
    bars = VGroup(*[Rectangle(width=0.22, height=h).set_fill(GOLD, 0.85).set_stroke(width=0) for h in (0.3, 0.5, 0.75, 1.0)]).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
    arr = Arrow(bars.get_corner(DL) + UP * 0.3, bars.get_corner(UR) + UP * 0.25, buff=0, color=GREEN_, stroke_width=4, max_tip_length_to_length_ratio=0.2)
    return VGroup(bars, arr).scale(s)


def money_stack(label="$1,000", s=1.0):
    bills = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.2, height=0.5).set_fill("#2F5E46", 1).set_stroke(GREEN_, 1.5).shift(UP * 0.07 * i + RIGHT * 0.03 * i) for i in range(4)])
    t = TB(label, 30, GOLD).next_to(bills, UP, buff=0.15)
    return VGroup(bills, t).scale(s)


def clock(r=0.9):
    face = Circle(radius=r).set_fill(PANEL, 1).set_stroke(GOLD, 3)
    ticks = VGroup(*[Line(UP * r * 0.82, UP * r * 0.95, color=MUTED, stroke_width=2).rotate(i * TAU / 12, about_point=ORIGIN) for i in range(12)])
    hand_m = Line(ORIGIN, UP * r * 0.7, color=WHITE_, stroke_width=4)
    hand_h = Line(ORIGIN, UP * r * 0.45, color=GOLD, stroke_width=5).rotate(-PI / 2, about_point=ORIGIN)
    return VGroup(face, ticks, hand_h, hand_m, Dot(radius=0.06, color=GOLD))


class S03(DocScene):
    KEY = "s03"

    def construct(self):
        card = chapter_card(2, "Opportunity Cost", "The invisible price of every decision")
        self.play(FadeIn(card[0], shift=DOWN * 0.2), Write(card[1]), run_time=1.2)
        self.play(GrowFromCenter(card[2]), FadeIn(card[3]), run_time=0.7)
        self.gap(1.0)
        self.play(FadeOut(card, shift=UP * 0.3), run_time=0.6)

        # c1 Alex receives $1,000
        with self.say() as d:
            a = alex(1.2).move_to(LEFT * 5 + DOWN * 0.4)
            al = T("Alex", 22, GOLD).next_to(a, DOWN, buff=0.12)
            self.play(FadeIn(a, shift=RIGHT * 0.3), FadeIn(al), run_time=0.7)
            ms = money_stack().next_to(a, RIGHT, buff=0.6)
            self.play(FadeIn(ms, shift=DOWN * 0.4), run_time=0.8)

        # c2 three options
        with self.say() as d:
            icons = [laptop(1.0), plane(1.0), growth_icon(1.0)]
            names = ["New laptop", "Travel", "Invest"]
            opts = VGroup()
            for ic, n in zip(icons, names):
                p = panel(2.4, 1.9, PANEL, GOLD_DIM)
                ic.move_to(p.get_center() + UP * 0.2)
                lab = T(n, 22, WHITE_).move_to(p.get_bottom() + UP * 0.3)
                opts.add(VGroup(p, ic, lab))
            opts.arrange(DOWN, buff=0.25).move_to(RIGHT * 3.6 + DOWN * 0.1)
            paths = VGroup(*[CubicBezier(ms.get_right(), ms.get_right() + RIGHT * 1.5, o.get_left() + LEFT * 1.5, o.get_left()).set_stroke(GOLD, 2.5, 0.8) for o in opts])
            per = max(0.9, (d - 0.6) / 3)
            for pth, o in zip(paths, opts):
                self.play(Create(pth), FadeIn(o, shift=LEFT * 0.2), run_time=0.9)
                self.wait(max(0, per - 0.9))

        # c3 only one choice
        with self.say() as d:
            self.play(Indicate(ms[1], color=RED_, scale_factor=1.15), run_time=0.8)
            self.play(opts[0][0].animate.set_stroke(GOLD, 4), paths[0].animate.set_stroke(GOLD, 5, 1),
                      *[o.animate.set_opacity(0.3) for o in opts[1:]], *[p.animate.set_stroke(opacity=0.15) for p in paths[1:]], run_time=1.0)
            gu = VGroup(*[T("given up", 20, RED_).next_to(o, LEFT, buff=0.2) for o in opts[1:]])
            self.play(FadeIn(gu), run_time=0.6)

        # c4 OPPORTUNITY COST
        with self.say() as d:
            self.play(FadeOut(VGroup(a, al, ms, opts, paths, gu)), run_time=0.7)
            term = TB("OPPORTUNITY COST", 70, GOLD)
            self.play(Write(term), run_time=1.4)

        # c5 equation
        with self.say() as d:
            self.play(term.animate.scale(0.5).to_edge(UP, buff=0.7), run_time=0.7)
            eq = M(r"OC", 72, GOLD)
            eq2 = MathTex(r"=", r"\text{Value of next best alternative}", font_size=60, color=WHITE_)
            g = VGroup(eq, eq2).arrange(RIGHT, buff=0.3)
            box = SurroundingRectangle(g, color=GOLD_DIM, buff=0.35, corner_radius=0.15)
            self.play(Write(eq), run_time=0.6)
            self.play(Write(eq2), run_time=1.8)
            self.play(Create(box), run_time=0.6)

        # c6 the receipt
        with self.say() as d:
            self.play(FadeOut(VGroup(term, g, box)), run_time=0.6)
            paper = Polygon([-1.6, 2.2, 0], [1.6, 2.2, 0], [1.6, -1.9, 0], *[[1.6 - 0.2 * i, -1.9 - (0.15 if i % 2 else 0), 0] for i in range(1, 16)], [-1.6, -1.9, 0])
            paper.set_fill("#EDE8DA", 1).set_stroke(width=0)
            r1 = T("RECEIPT", 26, BG, weight=BOLD).move_to(paper.get_top() + DOWN * 0.45)
            rows = VGroup(*[VGroup(T(a_, 22, "#3A3F4A"), T(b_, 22, "#3A3F4A")) for a_, b_ in (("Laptop", "$1,000"), ("Tax", "$0"), ("Total", "$1,000"))])
            for i, rw in enumerate(rows):
                rw[0].move_to(paper.get_left() + RIGHT * 0.3 + UP * (1.0 - 0.55 * i), aligned_edge=LEFT)
                rw[1].move_to(paper.get_right() + LEFT * 0.3 + UP * (1.0 - 0.55 * i), aligned_edge=RIGHT)
            dl = DashedLine(paper.get_left() + RIGHT * 0.3 + DOWN * 0.15, paper.get_right() + LEFT * 0.3 + DOWN * 0.15, color="#9AA0AA")
            rc = VGroup(paper, r1, rows, dl).move_to(LEFT * 2.5)
            self.play(FadeIn(rc, shift=UP * 0.4), run_time=1.0)

        # c7 the missing line
        with self.say() as d:
            miss = VGroup(T("Not printed:", 20, RED_), T("the investment", 20, RED_), T("you didn't make", 20, RED_)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            miss.move_to(paper.get_center() + DOWN * 1.0).align_to(rows[0][0], LEFT)
            arrow = Arrow(RIGHT * 3.6 + DOWN * 0.8, miss.get_right() + RIGHT * 0.15, color=GOLD, buff=0.1)
            ghost = growth_icon(1.1).move_to(RIGHT * 4.2 + DOWN * 0.6).set_opacity(0.6)
            self.play(FadeIn(ghost), GrowArrow(arrow), run_time=0.9)
            self.play(Write(miss), run_time=1.3)

        # c8 the $50,000 car
        with self.say() as d:
            self.play(FadeOut(VGroup(rc, miss, arrow, ghost)), run_time=0.6)
            a = alex(1.1).move_to(LEFT * 5.3 + DOWN * 0.6)
            car1 = car(2.6, GOLD).move_to(LEFT * 1.6 + UP * 0.5)
            p1 = TB("$50,000", 34, WHITE_).next_to(car1, UP, buff=0.3)
            self.play(FadeIn(a), FadeIn(car1, shift=LEFT * 0.5), run_time=0.9)
            self.play(FadeIn(p1), run_time=0.5)

        # c9 cheaper car + invest the difference
        with self.say() as d:
            car2 = car(1.8, BLUE_).move_to(RIGHT * 3.0 + UP * 0.5)
            orr = T("or", 26, MUTED).move_to((car1.get_center() + car2.get_center()) / 2)
            plus = VGroup(T("+ invest", 24, GREEN_), growth_icon(0.55)).arrange(RIGHT, buff=0.2).next_to(car2, DOWN, buff=0.45)
            self.play(FadeIn(orr), FadeIn(car2, shift=LEFT * 0.4), run_time=0.9)
            self.play(FadeIn(plus, shift=UP * 0.2), run_time=0.7)

        # c10 the arithmetic
        with self.say() as d:
            p2 = TB("$20,000", 34, WHITE_).next_to(car2, UP, buff=0.3)
            self.play(FadeIn(p2), run_time=0.6)
            ar = MathTex(r"50{,}000", r"-", r"20{,}000", r"=", r"30{,}000", font_size=56, color=WHITE_).to_edge(DOWN, buff=0.8)
            ar[4].set_color(GOLD)
            self.play(Write(ar[:4]), run_time=1.3)
            self.play(Write(ar[4]), Circumscribe(ar[4], color=GOLD), run_time=1.1)

        # c11 compounding
        with self.say() as d:
            self.play(FadeOut(VGroup(a, car1, car2, p1, p2, orr, plus, ar)), run_time=0.8)
            ax = Axes(x_range=[0, 30, 5], y_range=[0, 250000, 50000], x_length=6.8, y_length=4.6,
                      axis_config={"color": MUTED, "stroke_width": 2, "include_tip": False, "font_size": 20},
                      x_axis_config={"numbers_to_include": [0, 10, 20, 30]},
                      y_axis_config={"numbers_to_include": [50000, 100000, 150000, 200000, 250000], "decimal_number_config": {"group_with_commas": True, "num_decimal_places": 0}}).move_to(LEFT * 1.9 + DOWN * 0.55)
            for n in ax.get_axis(0).numbers:
                n.set_color(MUTED)
            for n in ax.get_axis(1).numbers:
                n.set_color(MUTED)
            xl = T("Years", 20, MUTED).next_to(ax.x_axis, DOWN, buff=0.45)
            yl = T("Value ($)", 20, MUTED).next_to(ax.y_axis, UP, buff=0.15)
            assume = pill("Hypothetical: 7% average annual return", GOLD, 20).move_to(LEFT * 1.6 + UP * 3.25)
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(assume), run_time=1.2)
            yrs = ValueTracker(0)
            curve = always_redraw(lambda: ax.plot(lambda x: 30000 * 1.07 ** x, x_range=[0, max(0.01, yrs.get_value())], color=GOLD, stroke_width=5))
            dot = always_redraw(lambda: Dot(ax.c2p(yrs.get_value(), 30000 * 1.07 ** yrs.get_value()), color=GOLD, radius=0.08))
            val = always_redraw(lambda: TB(f"${int(30000 * 1.07 ** yrs.get_value()):,}", 30, GOLD).next_to(dot, UL, buff=0.1))
            f1 = M(r"FV = PV(1+r)^n", 44).move_to(RIGHT * 4.4 + UP * 1.3)
            f2 = M(r"FV = 30{,}000(1.07)^{30}", 40).next_to(f1, DOWN, buff=0.45)
            f3 = M(r"FV \approx \$228{,}367", 46, GOLD).next_to(f2, DOWN, buff=0.45)
            self.play(Write(f1), run_time=1.0)
            self.add(curve, dot, val)
            self.play(yrs.animate.set_value(30), run_time=5.0, rate_func=linear)
            self.play(Write(f2), run_time=1.1)
            self.play(Write(f3), run_time=1.0)
            note = T("before taxes, fees and inflation", 20, MUTED).next_to(f3, DOWN, buff=0.3)
            self.play(FadeIn(note), run_time=0.6)
            for m in (curve, dot, val):
                m.clear_updaters()

        # c12 not guaranteed: uncertainty band
        with self.say() as d:
            rnd = random.Random(11)
            pts = []
            v = 30000
            for yr in range(0, 31):
                pts.append(ax.c2p(yr, v))
                v = v * (1 + rnd.gauss(0.07, 0.15))
                v = min(v, 245000)
            path = VMobject().set_points_as_corners(pts).set_stroke(BLUE_LT, 2.5, 0.85)
            pts2, v = [], 30000
            for yr in range(0, 31):
                pts2.append(ax.c2p(yr, v))
                v = max(8000, v * (1 + rnd.gauss(0.045, 0.16)))
            path2 = VMobject().set_points_as_corners(pts2).set_stroke(RED_, 2.5, 0.85)
            warn = pill("Not guaranteed. Returns vary.", RED_, 22).move_to(RIGHT * 4.4 + DOWN * 2.3)
            self.play(Create(path), Create(path2), run_time=2.2)
            self.play(FadeIn(warn, shift=UP * 0.2), run_time=0.6)

        # c13 give up more than $30,000
        with self.say() as d:
            self.play(FadeOut(VGroup(ax, xl, yl, curve, dot, val, path, path2, f1, f2, f3, note, warn)), assume.animate.to_edge(UP, buff=0.5), run_time=0.8)
            bars, labs = bar_chart([30000, 228367], ["Saved today", "Potential in 30 yrs*"], [BLUE_, GOLD], 228367, h=4.2, bw=1.4, buff=2.2)
            VGroup(bars, labs).move_to(DOWN * 0.3)
            vals = VGroup(TB("$30,000", 28, WHITE_).next_to(bars[0], UP, buff=0.15), TB("$228,367", 28, GOLD).next_to(bars[1], UP, buff=0.15))
            self.play(GrowFromEdge(bars[0], DOWN), FadeIn(labs[0]), FadeIn(vals[0]), run_time=1.0)
            self.play(GrowFromEdge(bars[1], DOWN), FadeIn(labs[1]), run_time=1.6)
            self.play(FadeIn(vals[1]), run_time=0.5)

        # c14 the future growth
        with self.say() as d:
            br = Brace(bars[1], RIGHT, color=GOLD)
            bt = T("potential growth given up", 22, GOLD).next_to(br, RIGHT, buff=0.15)
            foot = T("*hypothetical 7% average return, not a forecast", 18, MUTED).to_edge(DOWN, buff=0.35)
            self.play(GrowFromCenter(br), FadeIn(bt), FadeIn(foot), run_time=1.0)

        # c15 time
        with self.say() as d:
            self.play(FadeOut(VGroup(bars, labs, vals, br, bt, foot, assume)), run_time=0.6)
            ck = clock(1.1).move_to(LEFT * 4.2)
            tl = TB("Time", 40, GOLD).next_to(ck, DOWN, buff=0.35)
            self.play(FadeIn(ck, scale=0.8), FadeIn(tl), run_time=0.8)
            self.play(Rotate(ck[3], -TAU * 2, about_point=ck.get_center()), Rotate(ck[2], -TAU / 6, about_point=ck.get_center()), run_time=1.6)

        # c16 3 hours of scrolling
        with self.say() as d:
            ph = phone(2.0).move_to(LEFT * 0.6)
            feed = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.75, height=0.3).set_fill(MUTED, 0.5).set_stroke(width=0) for _ in range(5)]).arrange(DOWN, buff=0.08).move_to(ph)
            h3 = TB("3 hours", 30, WHITE_).next_to(ph, UP, buff=0.25)
            self.play(FadeIn(ph), FadeIn(feed), FadeIn(h3), Rotate(ck[3], -TAU * 3, about_point=ck.get_center()), run_time=1.4)
            alts = VGroup(*[pill(x, GOLD, 22) for x in ("learning a skill", "exercising", "working", "resting")]).arrange(DOWN, buff=0.25).move_to(RIGHT * 4.3)
            arrows = VGroup(*[Arrow(ph.get_right(), p.get_left(), buff=0.15, color=GOLD_DIM, stroke_width=2, max_tip_length_to_length_ratio=0.12) for p in alts])
            self.play(LaggedStart(*[AnimationGroup(GrowArrow(ar_), FadeIn(p)) for ar_, p in zip(arrows, alts)], lag_ratio=0.35), run_time=2.2)
            self.play(*[p.animate.set_opacity(0.35) for p in alts], *[ar_.animate.set_opacity(0.2) for ar_ in arrows], run_time=0.8)

        # c17 a business: resources used once
        with self.say() as d:
            self.play(FadeOut(VGroup(ck, tl, ph, feed, h3, alts, arrows)), run_time=0.6)
            fac = building("factory", 1.2).move_to(LEFT * 4.5 + DOWN * 0.2)
            res = VGroup(*[Square(0.32).set_fill(c, 1).set_stroke(width=0) for c in [GOLD] * 3 + [BLUE_LT] * 3 + [MUTED] * 3]).arrange_in_grid(3, 3, buff=0.08).move_to(LEFT * 1.6 + DOWN * 0.1)
            res.set_z_index(3)
            rl = T("limited resources", 20, MUTED).next_to(res, DOWN, buff=0.2)
            pa = panel(2.4, 1.3, PANEL, GOLD).move_to(RIGHT * 3.6 + UP * 1.3)
            pb = panel(2.4, 1.3, PANEL, MUTED).move_to(RIGHT * 3.6 + DOWN * 1.5)
            la = T("Product A", 22, GOLD).move_to(pa.get_top() + DOWN * 0.25)
            lb = T("Product B", 22, MUTED).move_to(pb.get_top() + DOWN * 0.25)
            self.play(FadeIn(fac), FadeIn(res), FadeIn(rl), FadeIn(pa), FadeIn(pb), FadeIn(la), FadeIn(lb), run_time=1.0)
            tgt = res.copy().arrange_in_grid(2, 5, buff=0.04).scale(0.6).move_to(pa.get_center() + DOWN * 0.15)
            self.play(Transform(res, tgt), FadeOut(rl), run_time=1.6)
            empty = T("nothing left", 22, RED_).move_to(pb.get_center() + DOWN * 0.1)
            self.play(FadeIn(empty), run_time=0.6)

        # c18 economics defined
        with self.say() as d:
            self.play(FadeOut(VGroup(fac, res, pa, pb, la, lb, empty)), run_time=0.6)
            l1 = T("Economics studies how people allocate", 38)
            l2 = VGroup(TB("scarce resources", 38, GOLD), T("among", 38), TB("competing uses.", 38, GOLD)).arrange(RIGHT, buff=0.25)
            g = VGroup(l1, l2).arrange(DOWN, buff=0.3)
            self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.8)

        # c19 scarcity is not rarity
        with self.say() as d:
            self.play(g.animate.scale(0.6).to_edge(UP, buff=0.5).set_opacity(0.5), run_time=0.7)
            pie = Circle(radius=1.0).set_fill(GOLD, 1).set_stroke(width=0).move_to(DOWN * 0.4)
            wants = VGroup()
            for i in range(10):
                ang = i * TAU / 10
                p = person(MUTED, None, 0.55).move_to(pie.get_center() + 2.6 * np.array([np.cos(ang), 0.85 * np.sin(ang), 0]))
                wants.add(p)
            rare = VGroup(T("rare", 30, MUTED), T("vs", 26, MUTED), TB("scarce", 34, GOLD)).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.4)
            self.play(FadeIn(pie, scale=0.6), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(w, scale=0.6) for w in wants], lag_ratio=0.1), run_time=1.6)
            cr = Line(rare[0].get_left(), rare[0].get_right(), color=RED_, stroke_width=4)
            self.play(FadeIn(rare), run_time=0.6)
            self.play(Create(cr), run_time=0.4)

        # c20 scarce things
        with self.say() as d:
            self.play(FadeOut(VGroup(pie, wants, rare, cr, g)), run_time=0.5)
            items = ["Time", "Money", "Labour", "Land", "Equipment", "Energy", "Attention"]
            grid = VGroup(*[pill(x, GOLD, 30) for x in items])
            grid[:3].arrange(RIGHT, buff=0.5)
            row2 = VGroup(*grid[3:]).arrange(RIGHT, buff=0.4)
            VGroup(grid[:3], row2).arrange(DOWN, buff=0.6)
            per = (d - 0.8) / 4
            for i in range(3):
                self.play(FadeIn(grid[i], scale=0.8), run_time=0.5)
                self.wait(max(0, per - 0.5))
            self.play(LaggedStart(*[FadeIn(x, scale=0.8) for x in row2], lag_ratio=0.25), run_time=1.2)
            sc = TB("are scarce", 30, MUTED).to_edge(DOWN, buff=1.0)
            self.play(FadeIn(sc), run_time=0.5)

        # c21 governments too
        with self.say() as d:
            self.play(FadeOut(VGroup(grid, sc)), run_time=0.5)
            gov = building("government", 1.0).move_to(LEFT * 5 + UP * 0.2)
            budget = Rectangle(width=8, height=0.8).set_stroke(GOLD, 2).move_to(RIGHT * 1.2 + UP * 0.2)
            split = ValueTracker(0.5)
            left_b = always_redraw(lambda: Rectangle(width=8 * split.get_value(), height=0.8).set_fill(BLUE_, 1).set_stroke(width=0).align_to(budget, LEFT).align_to(budget, UP))
            right_b = always_redraw(lambda: Rectangle(width=8 * (1 - split.get_value()), height=0.8).set_fill(GOLD_DIM, 1).set_stroke(width=0).align_to(budget, RIGHT).align_to(budget, UP))
            lbl = T("Total budget", 22, MUTED).next_to(budget, UP, buff=0.2)
            pa_ = T("Project A", 22, BLUE_LT).next_to(budget, DOWN, buff=0.25).align_to(budget, LEFT)
            pb_ = T("Project B", 22, GOLD).next_to(budget, DOWN, buff=0.25).align_to(budget, RIGHT)
            self.play(FadeIn(gov), FadeIn(lbl), run_time=0.6)
            self.add(left_b, right_b, budget)
            self.play(FadeIn(pa_), FadeIn(pb_), run_time=0.5)
            self.play(split.animate.set_value(0.78), run_time=2.0)
            left_b.clear_updaters()
            right_b.clear_updaters()

        # c22 can I afford this?
        with self.say() as d:
            self.play(FadeOut(VGroup(gov, budget, left_b, right_b, lbl, pa_, pb_)), run_time=0.6)
            q1 = T("Can I afford this?", 48, MUTED)
            self.play(FadeIn(q1, shift=UP * 0.2), run_time=0.8)

        # c23 what am I giving up?
        with self.say() as d:
            cr = Line(q1.get_left(), q1.get_right(), color=RED_, stroke_width=4)
            self.play(Create(cr), run_time=0.5)
            self.play(VGroup(q1, cr).animate.scale(0.6).shift(UP * 1.4).set_opacity(0.5), run_time=0.6)
            q2 = TB("What am I giving up by choosing this?", 48, GOLD)
            self.play(Write(q2), run_time=1.6)
        self.play(FadeOut(VGroup(q1, cr, q2)), run_time=0.8)
