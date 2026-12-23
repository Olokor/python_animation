from common import *


class S02(DocScene):
    KEY = "s02"

    def construct(self):
        # c1 chapter card
        with self.say() as d:
            card = chapter_card(1, "Incentives", "Why people do what they do")
            self.play(FadeIn(card[0], shift=DOWN * 0.2), Write(card[1]), run_time=1.2)
            self.play(GrowFromCenter(card[2]), FadeIn(card[3]), run_time=0.8)
        self.play(FadeOut(card, shift=UP * 0.3), run_time=0.7)

        # c2 government
        with self.say() as d:
            gov = building("government", 1.5).move_to(LEFT * 4.2 + UP * 0.6)
            self.play(FadeIn(gov, shift=UP * 0.3), run_time=1.0)
            coins = VGroup(*[coin(0.14) for _ in range(5)]).arrange(RIGHT, buff=0.08).next_to(gov, UP, buff=0.25)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in coins], lag_ratio=0.15), run_time=0.9)

        # c3 tax announcement aimed at wealthy individuals & businesses
        with self.say() as d:
            ann = panel(3.6, 1.6, PANEL_2, GOLD).move_to(UP * 1.9 + RIGHT * 0.2)
            ann_t = TB("New Tax Policy", 26, GOLD).move_to(ann.get_top() + DOWN * 0.38)
            rate_l = T("Top tax rate", 22, MUTED).move_to(ann.get_center() + DOWN * 0.25 + LEFT * 0.7)
            vt = ValueTracker(30)
            rate_v = always_redraw(lambda: TB(f"{vt.get_value():.0f}%", 32, WHITE_).next_to(rate_l, RIGHT, buff=0.3))
            self.play(FadeIn(ann), FadeIn(ann_t), FadeIn(rate_l), FadeIn(rate_v), run_time=0.8)
            targets = VGroup(person("#9AA6B8", GOLD, 0.8), building("shop", 0.65), building("factory", 0.65), building("shop", 0.65)).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
            targets.move_to(RIGHT * 3.6 + DOWN * 1.4)
            tl = T("wealthy individuals & businesses", 20, MUTED).next_to(targets, DOWN, buff=0.25)
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in targets], lag_ratio=0.15), FadeIn(tl), run_time=1.2)
            arrow_up = Arrow(DOWN * 0.3, UP * 0.3, color=RED_, buff=0).next_to(rate_v, RIGHT, buff=0.2)
            self.play(vt.animate.set_value(38), GrowArrow(arrow_up), run_time=1.4)
            rate_v.clear_updaters()

        # c4 intention: revenue funds public services
        with self.say() as d:
            flows = VGroup()
            for t in targets:
                path = ArcBetweenPoints(t.get_top(), gov.get_right() + DOWN * 0.2, angle=0.6)
                flows.add(path)
            moving = [MoveAlongPath(coin(0.12), p) for p in flows]
            self.play(*moving, run_time=1.4)
            for m in moving:
                self.remove(m.mobject)
            services = VGroup(building("school", 0.55), building("hospital", 0.55), VGroup(
                Rectangle(width=1.2, height=0.32).set_fill("#2B3A52", 1).set_stroke(width=0),
                DashedLine(LEFT * 0.55, RIGHT * 0.55, color=GOLD, dash_length=0.1)), )
            road_l = T("Roads", 20 * 0.8, MUTED)
            services[2].add(road_l.next_to(services[2][0], DOWN, buff=0.15))
            services.arrange(RIGHT, buff=0.4, aligned_edge=DOWN).next_to(gov, DOWN, buff=0.6).shift(RIGHT * 0.2)
            links = VGroup(*[Arrow(gov.get_bottom(), s.get_top(), buff=0.1, color=GOLD_DIM, stroke_width=2, max_tip_length_to_length_ratio=0.15) for s in services])
            self.play(LaggedStart(*[AnimationGroup(GrowArrow(l), FadeIn(s, shift=DOWN * 0.15)) for l, s in zip(links, services)], lag_ratio=0.3), run_time=1.8)

        # c5 different question
        with self.say() as d:
            self.play(FadeOut(VGroup(services, links, coins, arrow_up, ann, ann_t, rate_l, rate_v, tl)), run_time=0.7)
            q = TB("What happens after people respond?", 40, GOLD).to_edge(UP, buff=0.6)
            self.play(Write(q), run_time=1.4)
            self.play(gov.animate.scale(0.6).move_to(LEFT * 5.2 + DOWN * 0.2), targets.animate.scale(0.7).move_to(LEFT * 2.4 + DOWN * 0.2), run_time=1.0)

        # c6..c10 decision tree, one branch per sentence
        outcomes = [
            ("Keep operating as before", BLUE_LT),
            ("Reduce investment", GOLD),
            ("Relocate the business", RED_),
            ("Change how they earn or report income", GOLD),
            ("Invest elsewhere next time", RED_),
        ]
        root = Dot(LEFT * 0.75 + DOWN * 0.2, radius=0.1, color=GOLD)
        root_link = Line(targets.get_right(), root.get_center(), color=GOLD, stroke_width=2)
        leaves = VGroup()
        branches = VGroup()
        ys = np.linspace(2.0, -2.6, 5)
        for i, (txt, col) in enumerate(outcomes):
            with self.say() as d:
                box = pill(txt, color=col, size=22).move_to([0, ys[i], 0])
                box.align_to(RIGHT * 0.35, LEFT)
                br = CubicBezier(root.get_center(), root.get_center() + RIGHT * 0.9, box.get_left() + LEFT * 0.9, box.get_left()).set_stroke(col, 2.5)
                anims = [Create(br), FadeIn(box, shift=RIGHT * 0.2)]
                if i == 0:
                    self.play(Create(root_link), FadeIn(root, scale=0.3), run_time=0.6)
                self.play(*anims, run_time=1.0)
                self.play(pulse_along(br, col, 6, run_time=0.9))
                leaves.add(box)
                branches.add(br)

        # c11 policy begins when people react
        with self.say() as d:
            tree = VGroup(gov, targets, root, root_link, leaves, branches, q)
            self.play(tree.animate.scale(0.5).set_opacity(0.25).to_edge(UP, buff=0.3), run_time=0.9)
            tl = Line(LEFT * 5.5, RIGHT * 5.5, color=MUTED, stroke_width=2).shift(DOWN * 0.8)
            p0 = Dot(tl.point_from_proportion(0.12), radius=0.12, color=MUTED)
            p0_l = T("Announced", 22, MUTED).next_to(p0, DOWN, buff=0.25)
            self.play(Create(tl), FadeIn(p0), FadeIn(p0_l), run_time=1.0)
            react = Line(p0.get_center(), tl.get_end(), color=GOLD, stroke_width=6)
            r_l = TB("Reactions begin", 24, GOLD).next_to(react.point_from_proportion(0.55), UP, buff=0.3)
            self.play(Create(react), FadeIn(r_l, shift=UP * 0.2), run_time=1.6)
            ripples = VGroup(*[Circle(radius=0.15).move_to(react.point_from_proportion(x)).set_stroke(GOLD, 2) for x in (0.25, 0.5, 0.75)])
            self.play(LaggedStart(*[r.animate.scale(4).set_stroke(opacity=0) for r in ripples], lag_ratio=0.25), run_time=1.4)
            self.remove(*ripples)

        # c12 incentives
        with self.say() as d:
            self.play(FadeOut(VGroup(tree, tl, p0, p0_l, react, r_l)), run_time=0.7)
            word = TB("INCENTIVES", 76, GOLD)
            self.play(Write(word), run_time=1.2)

        # c13 definition: more vs less attractive
        with self.say() as d:
            self.play(word.animate.scale(0.5).to_edge(UP, buff=0.6), run_time=0.8)
            act = pill("an action", WHITE_, 30).move_to(DOWN * 0.2)
            up_a = Arrow(act.get_top(), act.get_top() + UP * 1.4, color=GOLD, buff=0.1)
            dn_a = Arrow(act.get_bottom(), act.get_bottom() + DOWN * 1.4, color=RED_, buff=0.1)
            up_t = T("more attractive", 26, GOLD).next_to(up_a, RIGHT, buff=0.2)
            dn_t = T("less attractive", 26, RED_).next_to(dn_a, RIGHT, buff=0.2)
            self.play(FadeIn(act, scale=0.8), run_time=0.6)
            self.play(GrowArrow(up_a), FadeIn(up_t), run_time=0.9)
            self.play(GrowArrow(dn_a), FadeIn(dn_t), run_time=0.9)

        # c14 forms of incentive
        with self.say() as d:
            forms = ["money", "convenience", "a reward", "a punishment", "possible loss"]
            cols = [GOLD, BLUE_LT, GOLD, RED_, RED_]
            ring = VGroup()
            for i, (f, c) in enumerate(zip(forms, cols)):
                a = PI / 2 + i * TAU / 5
                ring.add(pill(f, c, 22).move_to([4.4 * np.cos(a) * 1.15, 1.8 * np.sin(a) - 0.2, 0]))
            g_old = VGroup(up_a, dn_a, up_t, dn_t)
            self.play(FadeOut(g_old), run_time=0.5)
            spokes = VGroup(*[Line(act.get_center(), r.get_center(), color=GOLD_DIM, stroke_width=1.5) for r in ring])
            self.add(spokes, act)
            per = max(0.5, (d - 1.0) / 5)
            for s, r in zip(spokes, ring):
                self.play(Create(s), FadeIn(r, scale=0.8), run_time=min(0.6, per))
                self.wait(max(0, per - 0.6))

        # c15 supermarket, slow product
        with self.say() as d:
            self.play(FadeOut(VGroup(word, act, ring, spokes)), run_time=0.7)
            shop = building("supermarket", 1.3).move_to(LEFT * 4.3 + DOWN * 0.3)
            shelf = panel(3.6, 2.3, PANEL, GOLD_DIM).move_to(RIGHT * 0.2 + DOWN * 0.2)
            boxes = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.55, height=0.75).set_fill(BLUE_, 0.9).set_stroke(WHITE_, 1) for _ in range(4)]).arrange(RIGHT, buff=0.18).move_to(shelf)
            price_old = VGroup(Rectangle(width=1.0, height=0.45).set_fill(WHITE_, 1).set_stroke(width=0), TB("$8", 26, BG))
            price_old[1].move_to(price_old[0])
            price_old.next_to(shelf, DOWN, buff=0.15)
            buyers = crowd(1, scale=0.8, seed=2).move_to(RIGHT * 4.2 + DOWN * 0.6).set_opacity(0.5)
            sales_bar = Rectangle(width=0.5, height=0.3).set_fill(MUTED, 1).set_stroke(width=0).move_to(RIGHT * 4.2 + UP * 1.05, aligned_edge=DOWN)
            sales_l = T("sales", 22, MUTED).next_to(sales_bar, DOWN, buff=0.15)
            self.play(FadeIn(shop), FadeIn(shelf), LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.1), run_time=1.2)
            self.play(FadeIn(price_old), FadeIn(buyers), FadeIn(sales_l), FadeIn(sales_bar), run_time=0.9)

        # c16 price cut, customers arrive
        with self.say() as d:
            strike = Line(price_old.get_left(), price_old.get_right(), color=RED_, stroke_width=5)
            price_new = VGroup(Rectangle(width=1.0, height=0.45).set_fill(GOLD, 1).set_stroke(width=0), TB("$5", 26, BG))
            price_new[1].move_to(price_new[0])
            price_new.next_to(price_old, RIGHT, buff=0.25)
            self.play(Create(strike), run_time=0.5)
            self.play(FadeIn(price_new, scale=1.4), run_time=0.6)
            more = crowd(6, cols=3, scale=0.7, seed=5).move_to(RIGHT * 4.6 + DOWN * 0.9)
            self.play(buyers.animate.set_opacity(1).shift(LEFT * 1.1), LaggedStart(*[FadeIn(m, shift=LEFT * 0.6) for m in more], lag_ratio=0.15),
                      sales_bar.animate.stretch_to_fit_height(1.6, about_edge=DOWN).set_fill(GOLD), run_time=1.8)

        # c17 lower price changes the incentive
        with self.say() as d:
            msg = VGroup(T("lower price", 26, GOLD), Arrow(LEFT * 0.4, RIGHT * 0.4, color=GOLD, buff=0), T("stronger incentive to buy", 26, WHITE_)).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.6)
            self.play(FadeIn(msg, shift=DOWN * 0.2), run_time=0.9)

        # c18 both sides adjusting: feedback loop
        with self.say() as d:
            self.play(FadeOut(VGroup(shelf, boxes, price_old, strike, price_new, sales_l, sales_bar)), run_time=0.6)
            own = VGroup(person(GOLD_DIM, WHITE_, 0.9), T("Owner", 22, MUTED))
            own[1].next_to(own[0], DOWN, buff=0.1)
            own.move_to(LEFT * 2.2 + DOWN * 0.4)
            self.play(FadeIn(own),
                      VGroup(buyers, more).animate.move_to(RIGHT * 2.6 + DOWN * 0.4), shop.animate.set_opacity(0.3), run_time=0.9)
            ctop = CurvedArrow(own.get_top() + UP * 0.2, VGroup(buyers, more).get_top() + UP * 0.2, angle=-PI / 3, color=GOLD)
            cbot = CurvedArrow(VGroup(buyers, more).get_bottom() + DOWN * 0.2, own.get_bottom() + DOWN * 0.2, angle=-PI / 3, color=BLUE_LT)
            l1 = T("prices, offers", 20, GOLD).next_to(ctop, UP, buff=0.1)
            l2 = T("purchases", 20, BLUE_LT).next_to(cbot, DOWN, buff=0.1)
            self.play(Create(ctop), FadeIn(l1), run_time=1.0)
            self.play(Create(cbot), FadeIn(l2), run_time=1.0)
            self.play(pulse_along(ctop, GOLD, 7), pulse_along(cbot, BLUE_LT, 7), run_time=1.2)

        # c19..c20 beyond shopping: three incentive systems
        with self.say() as d:
            self.play(FadeOut(VGroup(msg, own, buyers, more, ctop, cbot, l1, l2, shop)), run_time=0.7)
            cards = VGroup()
            specs = [("Company", "Bonus for hitting targets", GOLD), ("School", "Rewards for attendance", BLUE_LT), ("Government", "Tax incentives to invest", GOLD)]
            for title, body, col in specs:
                p = panel(3.6, 2.4, PANEL, col)
                tt = TB(title, 28, col).move_to(p.get_top() + DOWN * 0.45)
                bb = T(body, 22, WHITE_).move_to(p.get_center() + DOWN * 0.3)
                cards.add(VGroup(p, tt, bb))
            cards.arrange(RIGHT, buff=0.4)
            self.play(FadeIn(cards[0], shift=UP * 0.3), run_time=0.8)
        with self.say() as d:
            self.play(FadeIn(cards[1], shift=UP * 0.3), run_time=0.8)
            self.wait(max(0, d * 0.3))
            self.play(FadeIn(cards[2], shift=UP * 0.3), run_time=0.8)

        # c21 outcomes depend on what is encouraged
        with self.say() as d:
            line = T("Outcomes depend on what people are encouraged to do.", 30, GOLD).to_edge(DOWN, buff=0.8)
            self.play(Write(line), run_time=1.6)

        # c22 unintended consequences
        with self.say() as d:
            self.play(FadeOut(VGroup(cards, line)), run_time=0.6)
            uc = TB("Unintended consequences", 52, RED_)
            self.play(FadeIn(uc, scale=1.2), run_time=0.8)
            self.play(uc.animate.scale(0.55).to_edge(UP, buff=0.5), run_time=0.8)

        # c23 call centre: reward = calls completed
        with self.say() as d:
            agent = person(BLUE_LT, None, 1.0).move_to(LEFT * 4.6 + DOWN * 0.4)
            desk = Rectangle(width=2.0, height=0.12).set_fill(MUTED, 1).set_stroke(width=0).next_to(agent, DOWN, buff=-0.35)
            headset = Arc(radius=0.24, start_angle=0, angle=PI, color=GOLD, stroke_width=4).move_to(agent[1].get_center() + UP * 0.04)
            rule = pill("Reward = number of calls completed", GOLD, 24).move_to(UP * 1.9)
            self.play(FadeIn(VGroup(agent, desk, headset)), run_time=0.7)
            self.play(FadeIn(rule, shift=DOWN * 0.2), run_time=0.8)
            ax = econ_axes(6.0, 3.0, "time", "", x_max=10, y_max=10).move_to(RIGHT * 1.6 + DOWN * 0.9)
            self.play(Create(ax[0]), FadeIn(ax[1]), run_time=0.8)

        # c24 calls up, problems solved down
        with self.say() as d:
            a0 = ax[0]
            calls = a0.plot(lambda x: 1 + 0.85 * x, x_range=[0, 9.5], color=GOLD, stroke_width=4)
            solved = a0.plot(lambda x: 6 - 0.45 * x, x_range=[0, 9.5], color=RED_, stroke_width=4)
            cl = T("calls completed", 20, GOLD).next_to(calls.get_end(), LEFT, buff=0.2).shift(UP * 0.3)
            sl = T("problems solved", 20, RED_).next_to(solved.get_end(), RIGHT, buff=0.15)
            self.play(Create(calls), Create(solved), run_time=2.4)
            self.play(FadeIn(cl), FadeIn(sl), run_time=0.6)

        # c25 wanted efficiency, got speed
        with self.say() as d:
            w1 = VGroup(T("Wanted", 22, MUTED), TB("efficiency", 30, BLUE_LT)).arrange(DOWN, buff=0.1)
            w2 = VGroup(T("Encouraged", 22, MUTED), TB("speed", 30, RED_)).arrange(DOWN, buff=0.1)
            wg = VGroup(w1, w2).arrange(DOWN, buff=0.45).move_to(LEFT * 4.6 + UP * 0.2)
            self.play(FadeOut(VGroup(agent, desk, headset)), run_time=0.4)
            self.play(FadeIn(w1, shift=RIGHT * 0.2), run_time=0.7)
            self.wait(0.6)
            self.play(FadeIn(w2, shift=RIGHT * 0.2), Indicate(sl, color=RED_), run_time=0.9)

        # c26 why incentives matter
        with self.say() as d:
            self.play(FadeOut(VGroup(uc, rule, ax, calls, solved, cl, sl, wg)), run_time=0.7)
            t = TB("This is why incentives matter.", 44)
            self.play(FadeIn(t, shift=UP * 0.2), run_time=0.8)

        # c27 hope vs encourage
        with self.say() as d:
            self.play(t.animate.scale(0.6).to_edge(UP, buff=0.6), run_time=0.7)
            trig = VGroup(pill("new policy", MUTED, 22), pill("promotion", MUTED, 22), pill("reward system", MUTED, 22)).arrange(RIGHT, buff=0.3).shift(UP * 1.2)
            self.play(LaggedStart(*[FadeIn(x) for x in trig], lag_ratio=0.3), run_time=1.2)
            left = VGroup(T("What they hope", 26, MUTED), T("will happen", 26, MUTED)).arrange(DOWN, buff=0.1)
            right = VGroup(TB("What the system", 28, GOLD), TB("actually encourages", 28, GOLD)).arrange(DOWN, buff=0.1)
            lp = panel(4.6, 1.8, PANEL, MUTED).move_to(LEFT * 3 + DOWN * 1.2)
            rp = panel(4.6, 1.8, PANEL_2, GOLD, sw=3).move_to(RIGHT * 3 + DOWN * 1.2)
            left.move_to(lp)
            right.move_to(rp)
            self.play(FadeIn(lp), FadeIn(left), run_time=0.8)
            self.wait(max(0, d * 0.35 - 2.0))
            self.play(FadeIn(rp, scale=1.05), FadeIn(right), lp.animate.set_opacity(0.4), left.animate.set_opacity(0.4), run_time=1.0)

        # c28 good intentions != good outcomes
        with self.say() as d:
            self.play(FadeOut(VGroup(t, trig, lp, rp, left, right)), run_time=0.6)
            eq = VGroup(T("good intentions", 40, WHITE_), M(r"\neq", 72, RED_), T("good outcomes", 40, WHITE_)).arrange(RIGHT, buff=0.4)
            self.play(FadeIn(eq[0], shift=RIGHT * 0.2), run_time=0.6)
            self.play(Write(eq[1]), run_time=0.5)
            self.play(FadeIn(eq[2], shift=LEFT * 0.2), run_time=0.6)

        # c29 principle summary
        with self.say() as d:
            self.play(FadeOut(eq), run_time=0.5)
            k = kicker("principle 1")
            s1 = TB("To understand behaviour,", 44)
            s2 = TB("examine the incentives behind it.", 44, GOLD)
            g = VGroup(k, s1, s2).arrange(DOWN, buff=0.3)
            self.play(FadeIn(k), Write(s1), run_time=1.2)
            self.play(Write(s2), run_time=1.3)
        self.play(FadeOut(g), run_time=0.8)
