from common import *


def sandwich(s=0.6):
    top = RoundedRectangle(corner_radius=0.1, width=s * 1.4, height=s * 0.3).set_fill("#D9A85B", 1).set_stroke(width=0)
    lett = Rectangle(width=s * 1.45, height=s * 0.1).set_fill(GREEN_, 1).set_stroke(width=0)
    filling = Rectangle(width=s * 1.35, height=s * 0.14).set_fill(RED_, 1).set_stroke(width=0)
    bot = RoundedRectangle(corner_radius=0.08, width=s * 1.4, height=s * 0.25).set_fill("#D9A85B", 1).set_stroke(width=0)
    return VGroup(top, lett, filling, bot).arrange(DOWN, buff=0)


def thought(mob, side=RIGHT):
    bub = Ellipse(width=mob.width + 0.6, height=mob.height + 0.5).set_fill(PANEL_2, 1).set_stroke(MUTED, 1.5)
    mob = mob.copy().move_to(bub)
    d1 = Circle(radius=0.08).set_fill(PANEL_2, 1).set_stroke(MUTED, 1.5)
    d2 = Circle(radius=0.05).set_fill(PANEL_2, 1).set_stroke(MUTED, 1.5)
    return VGroup(d2, d1, bub, mob)


def country(name, color, icon):
    c = Circle(radius=0.95).set_fill(PANEL, 1).set_stroke(color, 3)
    icon.move_to(c).scale_to_fit_width(1.0)
    lab = T(name, 22, color).next_to(c, DOWN, buff=0.12)
    return VGroup(c, icon, lab)


def barrel():
    b = RoundedRectangle(corner_radius=0.1, width=0.8, height=1.0).set_fill("#2B3A52", 1).set_stroke(GOLD, 2)
    rings = VGroup(*[Line(LEFT * 0.4, RIGHT * 0.4, color=GOLD, stroke_width=2).shift(UP * y) for y in (0.25, -0.25)])
    drop = T("●", 22, "#0B1220").move_to(b)
    return VGroup(b, rings, drop)


def gear():
    g = VGroup(Circle(radius=0.32).set_stroke(BLUE_LT, 6), *[Rectangle(width=0.14, height=0.22).set_fill(BLUE_LT, 1).set_stroke(width=0).move_to(UP * 0.4).rotate(i * TAU / 8, about_point=ORIGIN) for i in range(8)])
    return g


def shirt(color=BLUE_LT, s=0.5):
    p = Polygon([-0.5, 0.45, 0], [-0.18, 0.55, 0], [0, 0.42, 0], [0.18, 0.55, 0], [0.5, 0.45, 0], [0.62, 0.15, 0], [0.38, 0.08, 0], [0.38, -0.55, 0], [-0.38, -0.55, 0], [-0.38, 0.08, 0], [-0.62, 0.15, 0])
    return p.set_fill(color, 1).set_stroke(width=0).scale(s / 0.5 * 0.5)


class S08(DocScene):
    KEY = "s08"

    def construct(self):
        card = chapter_card(7, "Trade", "How cooperation creates value")
        self.play(FadeIn(card[0], shift=DOWN * 0.2), Write(card[1]), run_time=1.2)
        self.play(GrowFromCenter(card[2]), FadeIn(card[3]), run_time=0.7)
        self.gap(1.0)
        self.play(FadeOut(card, shift=UP * 0.3), run_time=0.6)

        # c1 Alex & Maya
        with self.say() as d:
            a = alex(1.3, label=True).move_to(LEFT * 3.4 + DOWN * 0.6)
            m = maya(1.3, label=True).move_to(RIGHT * 3.4 + DOWN * 0.6)
            sw = sandwich(0.6).next_to(a[0], RIGHT, buff=0.15).shift(DOWN * 0.2)
            pz = slice_(0.6).next_to(m[0], LEFT, buff=0.15).shift(DOWN * 0.2)
            self.play(FadeIn(a), FadeIn(m), run_time=0.7)
            self.play(FadeIn(sw, scale=0.6), FadeIn(pz, scale=0.6), run_time=0.7)
            ta = thought(slice_(0.45)).next_to(a, UP, buff=0.1).shift(RIGHT * 0.6)
            tm = thought(sandwich(0.4)).next_to(m, UP, buff=0.1).shift(LEFT * 0.6)
            self.wait(max(0, d * 0.35 - 1.4))
            self.play(FadeIn(ta, shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(tm, shift=UP * 0.2), run_time=0.6)

        # c2 the exchange
        with self.say() as d:
            self.play(FadeOut(ta), FadeOut(tm), run_time=0.4)
            p1 = ArcBetweenPoints(sw.get_center(), pz.get_center() + LEFT * 0.0, angle=-PI / 3)
            p2 = ArcBetweenPoints(pz.get_center(), sw.get_center(), angle=-PI / 3)
            self.play(MoveAlongPath(sw, p1), MoveAlongPath(pz, p2), run_time=1.6)

        # c3 same food, more value
        with self.say() as d:
            tot = T("total food: unchanged", 24, MUTED).to_edge(UP, buff=0.6)
            self.play(FadeIn(tot), run_time=0.6)
            vb = VGroup()
            for who in (a, m):
                ax_ = Line(who.get_right() + RIGHT * 0.5 + DOWN * 0.6, who.get_right() + RIGHT * 0.5 + UP * 1.2, color=MUTED, stroke_width=2)
                vb.add(ax_)
            vt = ValueTracker(0.6)
            bars = always_redraw(lambda: VGroup(*[Rectangle(width=0.28, height=vt.get_value()).set_fill(GOLD, 1).set_stroke(width=0).next_to(l_.get_bottom(), RIGHT, buff=0.05, aligned_edge=DOWN) for l_ in vb]))
            vl = VGroup(*[T("value", 18, MUTED).next_to(l_, UP, buff=0.1) for l_ in vb])
            self.play(Create(vb), FadeIn(vl), run_time=0.6)
            self.add(bars)
            self.play(vt.animate.set_value(1.7), run_time=1.4)
            sp = VGroup(*[Star(n=5, outer_radius=0.14, color=GOLD).set_fill(GOLD, 1).next_to(w[0], UP, buff=0.15) for w in (a, m)])
            self.play(LaggedStart(*[GrowFromCenter(s_) for s_ in sp], lag_ratio=0.3), run_time=0.6)
            bars.clear_updaters()

        # c4 trade defined
        with self.say() as d:
            self.play(FadeOut(VGroup(a, m, sw, pz, tot, vb, bars, vl, sp)), run_time=0.6)
            tt = TB("Trade", 70, GOLD)
            self.play(Write(tt), run_time=0.9)
            self.play(tt.animate.scale(0.6).shift(UP * 1.6), run_time=0.6)
            df = VGroup(T("exchanging goods and services based on different", 30, WHITE_),
                        VGroup(TB("preferences,", 30, BLUE_LT), TB("resources", 30, BLUE_LT), T("and", 30), TB("abilities", 30, BLUE_LT)).arrange(RIGHT, buff=0.22)).arrange(DOWN, buff=0.2)
            self.play(FadeIn(df, shift=UP * 0.2), run_time=1.0)

        # c5 scale: people → businesses → cities → countries
        with self.say() as d:
            self.play(FadeOut(VGroup(tt, df)), run_time=0.5)
            levels = VGroup(
                VGroup(VGroup(alex(0.6), maya(0.6)).arrange(RIGHT, buff=0.2), T("people", 22, MUTED)),
                VGroup(VGroup(building("shop", 0.55, label=False), building("factory", 0.55, label=False)).arrange(RIGHT, buff=0.2), T("businesses", 22, MUTED)),
                VGroup(VGroup(*[building("apartment", 0.4, label=False) for _ in range(4)]).arrange(RIGHT, buff=0.08, aligned_edge=DOWN), T("cities", 22, MUTED)),
                VGroup(VGroup(Circle(radius=0.45).set_stroke(GOLD, 3), Circle(radius=0.45).set_stroke(BLUE_LT, 3)).arrange(RIGHT, buff=0.2), T("countries", 22, MUTED)),
            )
            for l_ in levels:
                l_.arrange(DOWN, buff=0.25)
            levels.arrange(RIGHT, buff=0.9, aligned_edge=DOWN)
            arrs = VGroup(*[Arrow(levels[i].get_right(), levels[i + 1].get_left(), buff=0.12, color=GOLD_DIM, stroke_width=2) for i in range(3)])
            per = max(0.7, (d - 0.5) / 4)
            for i, l_ in enumerate(levels):
                anims = [FadeIn(l_, shift=UP * 0.2)]
                if i:
                    anims.append(GrowArrow(arrs[i - 1]))
                self.play(*anims, run_time=0.6)
                self.wait(max(0, per - 0.6))

        # c6 four countries
        with self.say() as d:
            self.play(FadeOut(VGroup(levels, arrs)), run_time=0.5)
            cs = VGroup(country("Crude oil", GOLD, barrel()), country("Vehicles", BLUE_LT, car(1.4, BLUE_)),
                        country("Machinery", BLUE_LT, gear()), country("Agriculture", GREEN_, building("farm", 0.8, label=False)))
            pos = [LEFT * 4.4 + UP * 1.4, RIGHT * 4.4 + UP * 1.4, LEFT * 4.4 + DOWN * 1.8, RIGHT * 4.4 + DOWN * 1.8]
            for c_, p in zip(cs, pos):
                c_.move_to(p)
            per = max(0.8, (d - 0.5) / 4)
            for c_ in cs:
                self.play(FadeIn(c_, scale=0.8), run_time=0.7)
                self.wait(max(0, per - 0.7))

        # c7 the exchange network
        with self.say() as d:
            links = VGroup()
            for i in range(4):
                for j in range(i + 1, 4):
                    links.add(ArcBetweenPoints(cs[i][0].get_center(), cs[j][0].get_center(), angle=0.35).set_stroke(GOLD, 2, 0.45))
            for l_ in links:
                l_.set_z_index(-1)
            self.play(Create(links, lag_ratio=0.1), run_time=1.4)
            shp = ship(1.2).move_to(links[0].get_start())
            self.add(shp)
            self.play(MoveAlongPath(shp, links[0]), *[pulse_along(l_, GOLD, 6, run_time=1.6) for l_ in links[1:]], run_time=1.8)
            self.play(FadeOut(shp), run_time=0.3)
            more = pill("access more than producing alone", GOLD, 22).move_to(DOWN * 0.1)
            self.play(FadeIn(more, scale=0.8), run_time=0.6)

        # c8 comparative advantage
        with self.say() as d:
            self.play(FadeOut(VGroup(cs, links, more)), run_time=0.6)
            ca = TB("Comparative Advantage", 58, GOLD)
            self.play(Write(ca), run_time=1.3)

        # c9 not "better", lower opportunity cost
        with self.say() as d:
            self.play(ca.animate.scale(0.55).to_edge(UP, buff=0.5), run_time=0.6)
            n1 = T("Not: who produces it better", 34, MUTED)
            n2 = VGroup(T("But: who produces it at a", 34, WHITE_), TB("lower opportunity cost", 34, GOLD)).arrange(RIGHT, buff=0.22)
            g = VGroup(n1, n2).arrange(DOWN, buff=0.5)
            cr = Line(n1.get_left(), n1.get_right(), color=RED_, stroke_width=3)
            self.play(FadeIn(n1), run_time=0.6)
            self.play(Create(cr), run_time=0.5)
            self.wait(max(0, d * 0.25))
            self.play(FadeIn(n2, shift=UP * 0.2), run_time=0.9)

        # c10 the table: A better at both
        with self.say() as d:
            self.play(FadeOut(VGroup(g, cr)), run_time=0.5)
            tbl = MobjectTable([[T("Country A", 26, GOLD), T("10", 30), T("10", 30)], [T("Country B", 26, BLUE_LT), T("2", 30), T("6", 30)]],
                               col_labels=[T("", 20), VGroup(car(0.7, MUTED), T("Cars", 22, MUTED)).arrange(DOWN, buff=0.1), VGroup(shirt(MUTED, 0.4), T("Clothing", 22, MUTED)).arrange(DOWN, buff=0.1)],
                               include_outer_lines=False, line_config={"stroke_color": GOLD_DIM, "stroke_width": 1.5}, h_buff=0.9, v_buff=0.35).scale(0.95).move_to(UP * 0.2)
            note = T("output per unit of labour (hypothetical)", 20, MUTED).next_to(tbl, DOWN, buff=0.3)
            self.play(Create(tbl.get_horizontal_lines()), Create(tbl.get_vertical_lines()), FadeIn(tbl.get_col_labels()), run_time=0.8)
            self.play(FadeIn(tbl.get_rows()[1]), FadeIn(tbl.get_rows()[2]), FadeIn(note), run_time=0.8)
            self.play(Circumscribe(tbl.get_rows()[1], color=GOLD), run_time=1.2)
            q = T("Should A produce everything?", 26, WHITE_).next_to(note, DOWN, buff=0.35)
            self.play(FadeIn(q), run_time=0.6)

        # c11 opportunity costs
        with self.say() as d:
            self.play(FadeOut(q), VGroup(tbl, note).animate.scale(0.8).to_edge(LEFT, buff=0.5).shift(UP * 0.4), run_time=0.8)
            oa = M(r"\text{A: } 1\ \text{car costs } 1\ \text{clothing}", 40, WHITE_)
            ob = M(r"\text{B: } 1\ \text{car costs } 3\ \text{clothing}", 40, WHITE_)
            oc = VGroup(TB("Opportunity cost of one car", 26, GOLD), oa, ob).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.2 + UP * 0.4)
            self.play(FadeIn(oc[0]), run_time=0.5)
            self.play(Write(oa), run_time=1.0)
            self.play(Write(ob), run_time=1.0)
            r1 = SurroundingRectangle(oa, color=GOLD, buff=0.12)
            t1 = T("A gives up less to make cars", 22, GOLD).next_to(ob, DOWN, buff=0.5, aligned_edge=LEFT)
            t2 = T("B gives up less to make clothing", 22, BLUE_LT).next_to(t1, DOWN, buff=0.15, aligned_edge=LEFT)
            self.play(Create(r1), FadeIn(t1), run_time=0.7)
            self.play(FadeIn(t2), run_time=0.5)

        # c12 specialise and trade
        with self.say() as d:
            self.play(FadeOut(VGroup(tbl, note, oc, r1, t1, t2)), run_time=0.6)
            A = country("Country A", GOLD, car(1.3, GOLD)).move_to(LEFT * 4.0)
            B = country("Country B", BLUE_LT, shirt(BLUE_LT, 0.6)).move_to(RIGHT * 4.0)
            fa = T("focus: cars", 22, GOLD).next_to(A, DOWN, buff=0.15)
            fb = T("focus: clothing", 22, BLUE_LT).next_to(B, DOWN, buff=0.15)
            self.play(FadeIn(A), FadeIn(fa), run_time=0.8)
            self.play(FadeIn(B), FadeIn(fb), run_time=0.8)
            top = CurvedArrow(A[0].point_at_angle(PI / 4), B[0].point_at_angle(3 * PI / 4), angle=-PI / 5, color=GOLD)
            bot = CurvedArrow(B[0].point_at_angle(-3 * PI / 4), A[0].point_at_angle(-PI / 4), angle=-PI / 5, color=BLUE_LT)
            ic1 = car(0.6, GOLD).move_to(top.point_from_proportion(0.5) + UP * 0.25)
            ic2 = shirt(BLUE_LT, 0.3).move_to(bot.point_from_proportion(0.5) + DOWN * 0.25)
            self.play(Create(top), Create(bot), FadeIn(ic1), FadeIn(ic2), run_time=1.2)

        # c13 more of both (under assumptions)
        with self.say() as d:
            self.play(FadeOut(VGroup(A, B, fa, fb, top, bot, ic1, ic2)), run_time=0.6)
            data = [("Cars", 6, 7), ("Clothing", 8, 9)]
            grp = VGroup()
            for name, before, after in data:
                bb, ll = bar_chart([before, after], ["alone", "with trade"], [MUTED, GOLD], 9, h=3.0, bw=1.0, buff=0.6)
                vals = VGroup(T(str(before), 24).next_to(bb[0], UP, buff=0.1), TB(str(after), 26, GOLD).next_to(bb[1], UP, buff=0.1))
                ttl = TB(f"Total {name.lower()}", 26, WHITE_).next_to(bb, UP, buff=0.7)
                grp.add(VGroup(bb, ll, vals, ttl))
            grp.arrange(RIGHT, buff=1.6).shift(DOWN * 0.2)
            for gg in grp:
                self.play(FadeIn(gg[3]), GrowFromEdge(gg[0][0], DOWN), FadeIn(gg[1][0]), FadeIn(gg[2][0]), run_time=0.8)
                self.play(GrowFromEdge(gg[0][1], DOWN), FadeIn(gg[1][1]), FadeIn(gg[2][1]), run_time=0.8)
            asm = T("Illustrative: A splits labour 70/30, B makes only clothing. Real gains depend on conditions.", 18, MUTED).to_edge(DOWN, buff=0.35)
            self.play(FadeIn(asm), run_time=0.6)

        # c14 winners and losers
        with self.say() as d:
            self.play(FadeOut(VGroup(grp, asm, ca)), run_time=0.5)
            wl = TB("Winners and losers within countries", 36, WHITE_).to_edge(UP, buff=0.7)
            up_ = VGroup(building("factory", 0.9, label=False), T("industries expand", 24, GREEN_)).arrange(DOWN, buff=0.2).move_to(LEFT * 3)
            dn_ = VGroup(building("factory", 0.9, label=False), T("others face competition", 24, RED_)).arrange(DOWN, buff=0.2).move_to(RIGHT * 3)
            self.play(FadeIn(wl), run_time=0.6)
            ua = Arrow(DOWN * 0.4, UP * 0.4, color=GREEN_, buff=0).next_to(up_[0], RIGHT, buff=0.2)
            da = Arrow(UP * 0.4, DOWN * 0.4, color=RED_, buff=0).next_to(dn_[0], RIGHT, buff=0.2)
            self.play(FadeIn(up_, shift=UP * 0.2), GrowArrow(ua), run_time=0.9)
            self.play(FadeIn(dn_, shift=UP * 0.2), GrowArrow(da), dn_[0].animate.set_opacity(0.45), run_time=0.9)

        # c15 adjustment costs and policy reasons
        with self.say() as d:
            self.play(FadeOut(VGroup(up_, dn_, ua, da)), run_time=0.4)
            items = VGroup(pill("workers change jobs", WHITE_, 24), pill("declining regions suffer", RED_, 24), pill("strategic sectors", BLUE_LT, 24), pill("unfair trade practices", BLUE_LT, 24))
            items.arrange_in_grid(2, 2, buff=(0.5, 0.6)).shift(DOWN * 0.2)
            per = max(0.8, (d - 0.4) / 4)
            for it in items:
                self.play(FadeIn(it, scale=0.85), run_time=0.6)
                self.wait(max(0, per - 0.6))

        # c16 the smartphone
        with self.say() as d:
            self.play(FadeOut(VGroup(wl, items)), run_time=0.5)
            ph = phone(2.6)
            self.play(FadeIn(ph, scale=0.7), run_time=0.8)
            self.play(Rotate(ph, 0.08, rate_func=there_and_back), run_time=0.8)

        # c17 components + software from around the world
        with self.say() as d:
            self.play(ph.animate.scale(0.75), run_time=0.5)
            origins = ["chips", "screen", "battery", "camera", "software", "design"]
            rnd = random.Random(5)
            nodes = VGroup()
            for i, o in enumerate(origins):
                ang = PI / 2 + i * TAU / 6
                pos = np.array([5.0 * np.cos(ang), 2.7 * np.sin(ang), 0])
                nodes.add(VGroup(Dot(pos, radius=0.12, color=GOLD if i < 4 else BLUE_LT), T(o, 22, GOLD if i < 4 else BLUE_LT).next_to(pos, DOWN, buff=0.15)))
            lines = VGroup(*[Line(n[0].get_center(), ph.get_center(), color=GOLD_DIM, stroke_width=2, stroke_opacity=0.6) for n in nodes])
            for l_ in lines:
                l_.set_z_index(-1)
            self.play(LaggedStart(*[FadeIn(n, scale=0.6) for n in nodes], lag_ratio=0.15), Create(lines), run_time=1.6)
            self.play(*[pulse_along(l_, GOLD, 6, run_time=1.2) for l_ in lines], run_time=1.2)

        # c18 mined → processed → assembled → sold
        with self.say() as d:
            self.play(FadeOut(VGroup(nodes, lines)), ph.animate.scale(0.6).move_to(RIGHT * 5.4), run_time=0.6)
            steps = ["mined", "processed", "assembled", "sold to you"]
            boxes = VGroup(*[pill(s_, GOLD, 26) for s_ in steps]).arrange(RIGHT, buff=0.8).move_to(LEFT * 1.0)
            ars = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.08, color=GOLD, stroke_width=3) for i in range(3)])
            last = Arrow(boxes[-1].get_right(), ph.get_left(), buff=0.1, color=GOLD, stroke_width=3)
            per = max(0.6, (d - 0.6) / 4)
            for i, b in enumerate(boxes):
                an = [FadeIn(b, shift=RIGHT * 0.2)]
                if i:
                    an.append(GrowArrow(ars[i - 1]))
                self.play(*an, run_time=0.6)
                self.wait(max(0, per - 0.6))
            self.play(GrowArrow(last), run_time=0.4)

        # c19 thousands of decisions
        with self.say() as d:
            self.play(FadeOut(VGroup(boxes, ars, last)), ph.animate.move_to(ORIGIN).scale(1.6), run_time=0.7)
            rnd = random.Random(9)
            pts = VGroup(*[Dot([rnd.uniform(-6.8, 6.8), rnd.uniform(-3.7, 3.7), 0], radius=0.035, color=rnd.choice([GOLD, BLUE_LT, WHITE_])) for _ in range(160)])
            self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.005), run_time=1.0)
            self.play(LaggedStart(*[p.animate.move_to(ph.get_center()).set_opacity(0) for p in pts], lag_ratio=0.003), run_time=1.8)
            self.remove(*pts)
            tx = TB("specialisation + exchange", 32, GOLD).next_to(ph, DOWN, buff=0.4)
            self.play(FadeIn(tx), run_time=0.6)

        # c20 closing line
        with self.say() as d:
            self.play(FadeOut(VGroup(ph, tx)), run_time=0.5)
            l1 = T("Not everyone doing everything.", 36, MUTED)
            l2 = VGroup(TB("Cooperate.", 46, GOLD), TB("Specialise.", 46, GOLD), TB("Exchange.", 46, GOLD)).arrange(RIGHT, buff=0.5)
            g = VGroup(l1, l2).arrange(DOWN, buff=0.6)
            self.play(FadeIn(l1), run_time=0.8)
            self.wait(max(0, d * 0.3))
            self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.2) for w in l2], lag_ratio=0.4), run_time=1.6)
        self.play(FadeOut(g), run_time=0.8)
