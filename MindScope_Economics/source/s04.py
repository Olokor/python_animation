from common import *
from sd import SDGraph, equilibrium


def price_tag(txt, color=GOLD, size=30):
    t = TB(txt, size, BG)
    body = Polygon([-0.3, 0.32, 0], [t.width + 0.3, 0.32, 0], [t.width + 0.3, -0.32, 0], [-0.3, -0.32, 0], [-0.62, 0, 0])
    body.set_fill(color, 1).set_stroke(width=0)
    hole = Circle(radius=0.07).set_fill(BG, 1).set_stroke(width=0).move_to([-0.35, 0, 0])
    t.move_to(body.get_center() + RIGHT * 0.15)
    return VGroup(body, hole, t)


def sun(r=0.7):
    core = Circle(radius=r).set_fill(GOLD, 1).set_stroke(width=0)
    rays = VGroup(*[Line(UP * r * 1.25, UP * r * 1.6, color=GOLD, stroke_width=5).rotate(i * TAU / 12, about_point=ORIGIN) for i in range(12)])
    return VGroup(rays, core)


def thermometer(h=2.2):
    tube = RoundedRectangle(corner_radius=0.12, width=0.26, height=h).set_fill(PANEL, 1).set_stroke(WHITE_, 2)
    bulb = Circle(radius=0.24).set_fill(RED_, 1).set_stroke(WHITE_, 2).next_to(tube, DOWN, buff=-0.08)
    return VGroup(tube, bulb)


class S04(DocScene):
    KEY = "s04"

    def construct(self):
        # c1 chapter
        with self.say() as d:
            card = chapter_card(3, "Prices", "The language of the economy")
            self.play(FadeIn(card[0], shift=DOWN * 0.2), Write(card[1]), run_time=1.1)
            self.play(GrowFromCenter(card[2]), FadeIn(card[3]), run_time=0.7)
        self.play(FadeOut(card, shift=UP * 0.3), run_time=0.6)

        # c2 prices carry information
        with self.say() as d:
            b = bottle(1.6).move_to(LEFT * 2.5)
            tg = price_tag("$1.00").next_to(b, RIGHT, buff=0.5)
            self.play(FadeIn(b), FadeIn(tg, shift=LEFT * 0.2), run_time=0.8)
            just = T("just a number?", 26, MUTED).next_to(tg, DOWN, buff=0.4)
            self.play(FadeIn(just), run_time=0.6)
            self.wait(max(0, d * 0.35 - 1.4))
            waves = VGroup(*[Arc(radius=0.4 + 0.35 * i, start_angle=-PI / 4, angle=PI / 2).set_stroke(GOLD, 3, 1 - 0.2 * i).move_arc_center_to(tg.get_right()) for i in range(4)])
            info = TB("information", 34, GOLD).next_to(waves, RIGHT, buff=0.3)
            self.play(FadeOut(just), LaggedStart(*[Create(w) for w in waves], lag_ratio=0.2), run_time=1.0)
            self.play(Write(info), run_time=0.8)

        # c3 heatwave, more water bought
        with self.say() as d:
            self.play(FadeOut(VGroup(b, tg, waves, info)), run_time=0.5)
            city = VGroup(*[building(k, 0.75, label=False) for k in ("apartment", "house", "shop", "apartment", "house", "supermarket", "apartment")]).arrange(RIGHT, buff=0.25, aligned_edge=DOWN).to_edge(DOWN, buff=0.6)
            sn = sun(0.6).move_to(RIGHT * 4.8 + UP * 2.6)
            th = thermometer().move_to(LEFT * 5.8 + UP * 1.5)
            mercury = Rectangle(width=0.14, height=0.3).set_fill(RED_, 1).set_stroke(width=0).move_to(th[0].get_bottom() + UP * 0.2, aligned_edge=DOWN)
            self.play(FadeIn(city, shift=UP * 0.3), FadeIn(th), FadeIn(mercury), run_time=0.9)
            self.play(FadeIn(sn, scale=0.5), Rotate(sn[0], PI / 6), mercury.animate.stretch_to_fit_height(1.9, about_edge=DOWN), city.animate.set_color(GOLD_DIM), run_time=1.6)
            heat = T("Heatwave", 30, RED_, weight=BOLD).next_to(th, RIGHT, buff=0.3)
            self.play(FadeIn(heat), run_time=0.5)
            bs = VGroup(*[bottle(0.4) for _ in range(6)]).arrange(RIGHT, buff=0.3).move_to(UP * 0.8)
            self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.3) for x in bs], lag_ratio=0.1), run_time=1.0)

        # c4 100 bottles, shelves emptying
        with self.say() as d:
            self.play(FadeOut(VGroup(city, sn, th, mercury, heat, bs)), run_time=0.6)
            shelf_p = panel(5.6, 4.6, PANEL, GOLD_DIM).move_to(LEFT * 2.6 + DOWN * 0.1)
            grid = VGroup(*[bottle(0.34) for _ in range(100)]).arrange_in_grid(10, 10, buff=(0.12, 0.08)).move_to(shelf_p)
            cnt_t = ValueTracker(100)
            cnt = always_redraw(lambda: TB(f"{int(cnt_t.get_value())} bottles", 28, WHITE_).next_to(shelf_p, UP, buff=0.2))
            self.play(FadeIn(shelf_p), LaggedStart(*[FadeIn(x) for x in grid], lag_ratio=0.005), run_time=1.0)
            self.add(cnt)
            queue = crowd(10, cols=5, scale=0.6, seed=8).move_to(RIGHT * 3.9 + DOWN * 0.2)
            dl = VGroup(T("demand", 22, MUTED), Arrow(DOWN * 0.3, UP * 0.3, color=RED_, buff=0)).arrange(RIGHT, buff=0.15).next_to(queue, UP, buff=0.4)
            self.play(LaggedStart(*[FadeIn(q, shift=LEFT * 0.4) for q in queue], lag_ratio=0.08), FadeIn(dl), run_time=1.4)
            order = list(range(100))
            random.Random(4).shuffle(order)
            gone = VGroup(*[grid[i] for i in order[:88]])
            self.play(LaggedStart(*[FadeOut(x, shift=RIGHT * 0.3) for x in gone], lag_ratio=0.01), cnt_t.animate.set_value(12), run_time=2.4)
            cnt.clear_updaters()

        # c5 willing to pay more, price rises
        with self.say() as d:
            pv = ValueTracker(1.0)
            ptag = always_redraw(lambda: price_tag(f"${pv.get_value():.2f}", RED_ if pv.get_value() > 1.5 else GOLD).move_to(UP * 2.9 + RIGHT * 3.6))
            self.play(FadeIn(ptag), run_time=0.5)
            self.wait(max(0, d * 0.35))
            self.play(pv.animate.set_value(2.5), Indicate(queue, color=GOLD, scale_factor=1.05), run_time=1.8)

        # c6 signal travels to suppliers
        with self.say() as d:
            ptag.clear_updaters()
            self.play(FadeOut(VGroup(shelf_p, grid, cnt, queue, dl)), ptag.animate.move_to(LEFT * 5.2 + UP * 0.6), run_time=0.9)
            chain = VGroup(building("supermarket", 0.8), truck(1.4), building("factory", 0.8)).arrange(RIGHT, buff=1.4).move_to(RIGHT * 1.6 + UP * 0.4)
            names = VGroup(T("Retailers", 20, MUTED), T("Distributors", 20, MUTED), T("Producers", 20, MUTED))
            names[1].next_to(chain[1], DOWN, buff=0.35)
            names[0].set_opacity(0)
            names[2].set_opacity(0)
            self.play(LaggedStart(*[FadeIn(c) for c in chain], lag_ratio=0.2), FadeIn(names[1]), run_time=1.0)
            sig = Line(ptag.get_right(), chain[2].get_left(), color=GOLD, stroke_width=3, stroke_opacity=0.3)
            self.add(sig)
            self.play(pulse_along(sig, GOLD, 10, 0.25, 1.4), run_time=1.4)
            msg = VGroup(T("Water is more valuable", 26, WHITE_), T("relative to available supply", 26, GOLD)).arrange(DOWN, buff=0.1).to_edge(DOWN, buff=0.7)
            self.play(FadeIn(msg, shift=UP * 0.2), run_time=0.8)

        # c7 responses
        with self.say() as d:
            r1 = pill("order more", GOLD, 20).next_to(chain[1], UP, buff=0.35)
            r2 = pill("stock up", GOLD, 20).next_to(chain[0], UP, buff=0.35)
            new = building("shop", 0.7).next_to(chain, DOWN, buff=0.5).shift(LEFT * 0.4)
            new_l = pill("new entrant", BLUE_LT, 20).next_to(new, RIGHT, buff=0.3)
            self.play(FadeOut(msg), FadeIn(r1, shift=UP * 0.2), chain[1].animate.shift(LEFT * 0.3), run_time=0.9)
            self.wait(max(0, d * 0.25 - 0.9))
            self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.7)
            self.wait(max(0, d * 0.2 - 0.7))
            self.play(FadeIn(new, scale=0.6), FadeIn(new_l), run_time=0.9)

        # c8 supply eases the pressure
        with self.say() as d:
            pv2 = ValueTracker(2.5)
            ptag2 = always_redraw(lambda: price_tag(f"${pv2.get_value():.2f}", RED_ if pv2.get_value() > 1.8 else GOLD).move_to(LEFT * 5.2 + UP * 0.6))
            self.remove(ptag)
            self.add(ptag2)
            boxes = VGroup(*[bottle(0.3) for _ in range(8)]).arrange(RIGHT, buff=0.06).next_to(chain[0], DOWN, buff=0.6)
            self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in boxes], lag_ratio=0.1), pv2.animate.set_value(1.6), run_time=2.0)
            ptag2.clear_updaters()

        # c9 coordination among strangers
        with self.say() as d:
            self.play(FadeOut(VGroup(chain, names, r1, r2, new, new_l, sig, boxes)), ptag2.animate.move_to(ORIGIN), run_time=0.8)
            rnd = random.Random(21)
            ppl = VGroup()
            for i in range(12):
                ang = i * TAU / 12 + rnd.uniform(-0.15, 0.15)
                rad = rnd.uniform(2.6, 3.2)
                ppl.add(person(rnd.choice([MUTED, BLUE_, "#9AA6B8"]), None, 0.45).move_to([rad * 1.7 * np.cos(ang), rad * 0.95 * np.sin(ang), 0]))
            lines = VGroup(*[glow_line(ptag2.get_center(), p.get_center(), GOLD, 1.5, 0.35) for p in ppl])
            self.add(lines, ptag2)
            self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in ppl], lag_ratio=0.05), Create(lines), run_time=1.4)
            self.play(*[pulse_along(l, GOLD, 5, run_time=1.3) for l in lines], run_time=1.3)
            cap = T("people who have never met", 24, MUTED).to_edge(DOWN, buff=0.35)
            self.play(FadeIn(cap), run_time=0.5)

        # c10 supply and demand
        with self.say() as d:
            self.play(FadeOut(VGroup(ppl, lines, ptag2, cap)), run_time=0.6)
            title = VGroup(TB("Supply", 56, GOLD), T("and", 40, MUTED), TB("Demand", 56, BLUE_LT)).arrange(RIGHT, buff=0.35)
            self.play(Write(title), run_time=1.3)
            self.play(title.animate.scale(0.5).to_corner(UL, buff=0.5), run_time=0.7)

        g = SDGraph(self, center=LEFT * 2.6 + DOWN * 0.3)
        ax = g.ax
        # c11 demand
        with self.say() as d:
            self.play(Create(ax), FadeIn(g.axes_g[1:]), run_time=1.0)
            self.play(Create(g.demand), run_time=1.4)
            self.add(g.d_lab)
            dt = VGroup(TB("Demand", 30, BLUE_LT), T("how much buyers are", 22, WHITE_), T("willing & able to buy", 22, WHITE_), T("at each price", 22, WHITE_)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(RIGHT * 3.9 + UP * 1.6, aligned_edge=LEFT).shift(LEFT * 0.4)
            self.play(FadeIn(dt, shift=LEFT * 0.2), run_time=0.8)

        # c12 supply
        with self.say() as d:
            self.play(Create(g.supply), run_time=1.4)
            self.add(g.s_lab)
            st = VGroup(TB("Supply", 30, GOLD), T("how much sellers are", 22, WHITE_), T("willing & able to sell", 22, WHITE_), T("at each price", 22, WHITE_)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            st.next_to(dt, DOWN, buff=0.5, aligned_edge=LEFT)
            self.play(FadeIn(st, shift=LEFT * 0.2), run_time=0.8)

        # c13 moving along the curves
        with self.say() as d:
            qd = ValueTracker(3.0)
            dd = always_redraw(lambda: Dot(ax.c2p(qd.get_value(), 9 - 0.8 * qd.get_value()), radius=0.11, color=BLUE_LT))
            self.add(dd)
            lab1 = T("price falls → buyers want more", 22, BLUE_LT).next_to(st, DOWN, buff=0.6, aligned_edge=LEFT)
            self.play(FadeIn(lab1), qd.animate.set_value(8.0), run_time=2.2)
            qs = ValueTracker(3.0)
            sdot = always_redraw(lambda: Dot(ax.c2p(qs.get_value(), 1 + 0.8 * qs.get_value()), radius=0.11, color=GOLD))
            self.add(sdot)
            lab2 = T("price rises → sellers offer more", 22, GOLD).next_to(lab1, DOWN, buff=0.12).align_to(lab1, LEFT)
            self.play(FadeIn(lab2), qs.animate.set_value(8.0), run_time=2.2)
            self.play(FadeOut(dd), FadeOut(sdot), run_time=0.4)
            dd.clear_updaters()
            sdot.clear_updaters()

        # c14 equilibrium
        with self.say() as d:
            mk = g.eq_marker()
            self.play(FadeOut(VGroup(lab1, lab2, dt, st)), run_time=0.5)
            self.play(FadeIn(mk), run_time=1.0)
            el = TB("Equilibrium", 30, WHITE_).move_to(RIGHT * 4.0 + UP * 1.6)
            arr = Arrow(el.get_left(), g.eq_point() + RIGHT * 0.15 + UP * 0.1, color=WHITE_, buff=0.15, stroke_width=3)
            self.play(Write(el), GrowArrow(arr), Flash(g.eq_point(), color=GOLD, line_length=0.25), run_time=1.1)

        # c15 Qd = Qs
        with self.say() as d:
            eqm = M(r"Q_d = Q_s", 60, GOLD).next_to(el, DOWN, buff=0.6)
            bx = SurroundingRectangle(eqm, color=GOLD_DIM, buff=0.25, corner_radius=0.12)
            self.play(Write(eqm), run_time=1.0)
            self.play(Create(bx), run_time=0.5)
            asm = T("under the model's assumptions", 20, MUTED).next_to(bx, DOWN, buff=0.25)
            self.play(FadeIn(asm), run_time=0.6)

        # c16..c19 shocks
        side = VGroup(el, arr, eqm, bx, asm)
        self.play(FadeOut(side), run_time=0.5)
        events = [
            ("Drought", "supply falls", RED_, "ss", -1.6),
            ("New technology", "production cheaper", GREEN_, "ss", 1.6),
            ("Viral trend", "demand rises", BLUE_LT, "ds", 1.6),
            ("Shipping disruption", "goods delayed", RED_, "ss", -1.3),
        ]
        ev_pills = VGroup()
        for name, eff, col, which, amt in events:
            with self.say() as d:
                tr = g.ss if which == "ss" else g.ds
                p = VGroup(TB(name, 28, col), T(eff, 22, MUTED)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(RIGHT * 3.3 + UP * 1.3, aligned_edge=LEFT)
                q0, p0 = equilibrium(0, 0)
                ghost = (g.supply if which == "ss" else g.demand).copy().clear_updaters().set_stroke(opacity=0.25)
                self.add(ghost)
                self.play(FadeIn(p, shift=LEFT * 0.2), run_time=0.6)
                self.play(tr.animate.set_value(amt), run_time=1.6)
                q1, p1 = equilibrium(g.ds.get_value(), g.ss.get_value())
                res = VGroup(T(f"price {'up' if p1 > p0 else 'down'}", 22, RED_ if p1 > p0 else GREEN_),
                             T(f"quantity {'up' if q1 > q0 else 'down'}", 22, WHITE_)).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(p, DOWN, buff=0.35, aligned_edge=LEFT)
                self.play(FadeIn(res), run_time=0.5)
                self.wait(max(0.4, d - 4.5))
                self.play(tr.animate.set_value(0), FadeOut(p), FadeOut(res), FadeOut(ghost), run_time=0.9)
                ev_pills.add(pill(name, col, 20))

        # c20 prices respond
        with self.say() as d:
            ev_pills.arrange(DOWN, buff=0.2).move_to(RIGHT * 4.3 + UP * 0.6)
            self.play(LaggedStart(*[FadeIn(x, shift=LEFT * 0.2) for x in ev_pills], lag_ratio=0.15), run_time=1.0)
            for amt in (-1.2, 1.0):
                self.play(g.ss.animate.set_value(amt), run_time=0.8)
            self.play(g.ss.animate.set_value(0), run_time=0.7)

        # c21 prices as signals; they don't tell us everything
        with self.say() as d:
            for m in (g.demand, g.supply, g.d_lab, g.s_lab, mk):
                m.clear_updaters()
            self.play(FadeOut(VGroup(g.axes_g, g.demand, g.supply, g.d_lab, g.s_lab, mk, ev_pills, title)), run_time=0.7)
            tg = price_tag("$1.60").move_to(LEFT * 0.6)
            sigw = VGroup(*[Arc(radius=0.4 + 0.35 * i, start_angle=-PI / 4, angle=PI / 2).set_stroke(GOLD, 3, 1 - 0.2 * i).move_arc_center_to(tg.get_right()) for i in range(4)])
            self.play(FadeIn(tg), LaggedStart(*[Create(w) for w in sigw], lag_ratio=0.2), run_time=1.1)
            sl = TB("Signal", 40, GOLD).next_to(VGroup(tg, sigw), UP, buff=0.5)
            self.play(Write(sl), run_time=0.7)

        # c22 limitations
        with self.say() as d:
            l1 = VGroup(T("Is it fair?", 26, WHITE_), T("not answered by price", 20, RED_)).arrange(DOWN, buff=0.08)
            l2 = VGroup(T("Can everyone afford it?", 26, WHITE_), T("not guaranteed", 20, RED_)).arrange(DOWN, buff=0.08)
            lg = VGroup(l1, l2).arrange(RIGHT, buff=1.4).to_edge(DOWN, buff=0.8)
            self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.7)
            self.wait(max(0, d * 0.4 - 0.7))
            self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.7)

        # c23 what prices DO communicate
        with self.say() as d:
            self.play(FadeOut(lg), FadeOut(sl), run_time=0.5)
            infos = ["scarcity", "demand", "production costs", "market conditions"]
            pos = [UP * 2.4 + LEFT * 4.2, UP * 2.4 + RIGHT * 3.8, DOWN * 2.3 + LEFT * 4.2, DOWN * 2.3 + RIGHT * 3.8]
            ips = VGroup(*[pill(s, BLUE_LT, 24).move_to(p) for s, p in zip(infos, pos)])
            arrs = VGroup(*[Arrow(p.get_center(), tg.get_center(), buff=0.9, color=BLUE_LT, stroke_width=2.5) for p in ips])
            self.play(LaggedStart(*[AnimationGroup(FadeIn(p), GrowArrow(a_)) for p, a_ in zip(ips, arrs)], lag_ratio=0.35), run_time=2.6)

        # c24 communication system
        with self.say() as d:
            self.play(FadeOut(VGroup(ips, arrs, tg, sigw)), run_time=0.6)
            a1 = T("A price isn't just a number.", 40, MUTED)
            a2 = TB("It is part of a communication system.", 44, GOLD)
            VGroup(a1, a2).arrange(DOWN, buff=0.4)
            self.play(FadeIn(a1, shift=UP * 0.2), run_time=0.8)
            self.wait(1.0)
            self.play(Write(a2), run_time=1.5)
        self.play(FadeOut(VGroup(a1, a2)), run_time=0.8)
