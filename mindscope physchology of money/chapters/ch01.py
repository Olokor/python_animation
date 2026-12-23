import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *


def salary_tag(text="$4,000 / month"):
    return tag(text, GOLD, 24)


def flow_coins(scene, start, end, n=5, color=GOLD, run_time=1.6, r=0.14):
    coins = VGroup(*[coin(r, color) for _ in range(n)])
    for c in coins:
        c.move_to(start)
    anims = [Succession(FadeIn(c, run_time=0.15),
                        MoveAlongPath(c, ArcBetweenPoints(start, end, angle=-0.6), run_time=run_time * 0.6),
                        FadeOut(c, run_time=0.15)) for c in coins]
    scene.play(LaggedStart(*anims, lag_ratio=0.18), run_time=run_time)
    scene.remove(coins)


class Ch01(DocScene):
    CHAPTER = "ch01"

    def construct(self):
        self.cold_open()
        self.series_title()
        self.chapter_card(1, "The Invisible Force Behind Money")
        self.meet()
        self.decisions()
        self.reveal()
        self.question()
        self.end_chapter()

    # ─────────────────────────────────────────────────────────────────────
    def cold_open(self):
        a = Person(ALEX_C).shift(LEFT * 3.2 + 0.3 * DOWN)
        j = Person(JORDAN_C).shift(RIGHT * 3.2 + 0.3 * DOWN)
        spot_a = glow(a.get_center(), WHITE_, 2.4, 14, 0.12)
        spot_j = glow(j.get_center(), WHITE_, 2.4, 14, 0.12)
        with self.say("c1_01"):
            self.sfx("swell", -6)
            self.play(FadeIn(spot_a), FadeIn(spot_j), FadeIn(a, shift=0.3 * UP), FadeIn(j, shift=0.3 * UP), run_time=1.6)
            ta, tj = salary_tag().next_to(a, DOWN, buff=0.5), salary_tag().next_to(j, DOWN, buff=0.5)
            self.play_to("salary", FadeIn(ta, shift=0.2 * UP), FadeIn(tj, shift=0.2 * UP), offset=0.3)
            inv_a = VGroup(Line(ORIGIN, RIGHT * 0.5 + UP * 0.25), Line(RIGHT * 0.5 + UP * 0.25, RIGHT + UP * 0.6)).set_stroke(GOLD, 5)
            inv_a = VGroup(inv_a, Triangle(fill_opacity=1, color=GOLD).scale(0.1).rotate(-PI / 5).move_to(RIGHT + UP * 0.6))
            inv_j = inv_a.copy()
            inv_a.next_to(a, UP, buff=0.4).shift(LEFT * 0.6)
            inv_j.next_to(j, UP, buff=0.4).shift(LEFT * 0.6)
            self.play_to("opportunity", FadeIn(inv_a, scale=0.6), FadeIn(inv_j, scale=0.6), offset=0.2)
            hg_a = icon_hourglass().scale(0.45).next_to(inv_a, RIGHT, buff=0.35)
            hg_j = icon_hourglass().scale(0.45).next_to(inv_j, RIGHT, buff=0.35)
            self.play_to("time", FadeIn(hg_a, scale=0.6), FadeIn(hg_j, scale=0.6), offset=0.2)
            eq = T("=", 96, GOLD_LIGHT, weight=BOLD)
            self.play(FadeIn(eq, scale=1.4))
        props = VGroup(ta, tj, inv_a, inv_j, hg_a, hg_j, eq)

        with self.say("c1_02"):
            yrs = kicker("Ten years later", 26, MUTED).to_edge(UP, buff=0.7)
            self.play(FadeOut(props, shift=0.2 * DOWN), FadeIn(yrs, shift=0.2 * DOWN), run_time=1.0)
            stack = VGroup(*[coin_stack(6 + 3 * k).move_to(a.get_bottom() + LEFT * 1.4 + k * 0.55 * RIGHT, aligned_edge=DOWN)
                             for k in range(0)])
            pedestal = VGroup(*[coin_stack(k + 2).shift(RIGHT * (k - 2) * 0.48) for k in range(5)])
            pedestal.next_to(a.shadow, DOWN, buff=0.0).shift(0.05 * UP)
            self.sfx("rise", -4)
            self.play(a.animate.shift(1.1 * UP), spot_a.animate.shift(1.1 * UP),
                      LaggedStart(*[GrowFromEdge(s, DOWN) for s in pedestal], lag_ratio=0.15), run_time=2.2)
            self.play(a.mood("big"), run_time=0.4)
            self.cue("struggling")
            bills = VGroup(*[banknote(0.7).rotate(np.random.uniform(-0.4, 0.4)).move_to(j.get_center() + RIGHT * 0.3) for _ in range(5)])
            self.play(j.mood("worry"), run_time=0.4)
            self.play(j.animate.shift(0.35 * DOWN), Transform(spot_j, glow(j.get_center() + 0.35 * DOWN, WHITE_, 2.0, 14, 0.04)),
                      LaggedStart(*[b.animate.shift(RIGHT * np.random.uniform(1.0, 2.4) + UP * np.random.uniform(-1.2, 1.4)).set_opacity(0)
                                    for b in bills], lag_ratio=0.12), run_time=2.0)
            self.remove(bills)

        with self.say("c1_03"):
            q = H("What happened?", 72).move_to(UP * 0.2)
            self.play(self.cam_anim(ORIGIN, 12), FadeOut(VGroup(a, j, pedestal, spot_a, spot_j, yrs), run_time=1),
                      FadeIn(q, scale=1.1), run_time=1.4)
            self.play(q.animate.to_edge(UP, buff=1.0).scale(0.7), run_time=0.8)
            opts = VGroup(T("Smarter?", 46, MUTED), T("A secret investment?", 46, MUTED)).arrange(DOWN, buff=0.6).shift(0.3 * DOWN)
            self.play_to("smarter", FadeIn(opts[0], shift=0.2 * RIGHT), offset=0.1)
            self.play_to("secret", FadeIn(opts[1], shift=0.2 * RIGHT), offset=0.1)
            self.cue("else")
            strikes = VGroup(*[Line(o.get_left(), o.get_right()).set_stroke(ORANGE, 5) for o in opts])
            self.play(LaggedStart(*[Create(s) for s in strikes], lag_ratio=0.3), opts.animate.set_opacity(0.35), run_time=0.9)
            other = H("Something else.", 64, GOLD).shift(0.3 * DOWN)
            hal = glow(other, GOLD, 3.2, 14, 0.2)
            self.play(FadeOut(VGroup(opts, strikes), shift=0.3 * DOWN), FadeIn(hal), FadeIn(other, scale=0.9), run_time=1.4)
            self.cue("background")
            self.play(other.animate.set_opacity(0.6), hal.animate.scale(1.3).set_opacity(0.5), run_time=2.0, rate_func=there_and_back)
        self.play(self.cam_reset_anim(), FadeOut(VGroup(q, other, hal)), run_time=1.0)

    def series_title(self):
        embers = Embers(70, 15, 9, GOLD, seed=11)
        k = kicker("MindScope presents", 22, MUTED)
        t1 = H("THE PSYCHOLOGY", 92, WHITE_)
        t2 = H("OF MONEY", 92, GOLD)
        sub = Q("Why smart people make terrible financial decisions", 36, MUTED)
        grp = VGroup(k, t1, t2, sub).arrange(DOWN, buff=0.32)
        sub.shift(0.2 * DOWN)
        line = Line(LEFT * 4, RIGHT * 4).set_stroke(GOLD, 2).next_to(t2, DOWN, buff=0.3)
        self.add(embers)
        self.sfx("boom")
        self.play(FadeIn(embers), FadeIn(k, shift=0.2 * DOWN), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c, shift=0.3 * UP, scale=1.2) for c in t1], lag_ratio=0.05),
                  LaggedStart(*[FadeIn(c, shift=0.3 * UP, scale=1.2) for c in t2], lag_ratio=0.06), run_time=2.0)
        self.play(GrowFromCenter(line), FadeIn(sub, shift=0.2 * UP), run_time=1.2)
        self.play(self.camera.frame.animate.scale(0.94), run_time=3.0, rate_func=linear)
        self.play(FadeOut(VGroup(k, t1, t2, sub, line), scale=1.06), FadeOut(embers), self.cam_reset_anim(), run_time=1.2)
        embers.clear_updaters()
        self.remove(embers)

    # ─────────────────────────────────────────────────────────────────────
    def profile_card(self, person, name, color):
        p = Panel(4.0, 2.6, name, accent=color)
        rows = VGroup(*[VGroup(T(k, 22, MUTED), T(v, 24, WHITE_, weight=SEMIBOLD)) for k, v in
                        [("Age", "28"), ("City", "Same city"), ("Role", "Analyst"), ("Pay", "$4,000 / mo")]])
        for r in rows:
            r[1].next_to(r[0], RIGHT, buff=0.1)
        for r in rows:
            r[0].align_to(p.box, LEFT).shift(0.4 * RIGHT)
            r[1].align_to(p.box, RIGHT).shift(0.4 * LEFT)
        rows.arrange(DOWN, buff=0.22)
        for r in rows:
            r[0].align_to(p.box, LEFT).shift(0.4 * RIGHT)
            r[1].align_to(p.box, RIGHT).shift(0.4 * LEFT)
        rows.move_to(p.inner_center()).shift(0.1 * DOWN)
        for r in rows:
            r[0].align_to(p.box, LEFT).shift(0.4 * RIGHT)
            r[1].align_to(p.box, RIGHT).shift(0.4 * LEFT)
        p.add(rows)
        return p

    def meet(self):
        self.a = a = Person(ALEX_C, "Alex").move_to(LEFT * 5.7 + 0.6 * DOWN)
        self.j = j = Person(JORDAN_C, "Jordan").move_to(RIGHT * 5.7 + 0.6 * DOWN)
        with self.say("c1_05"):
            self.cue("Alex")
            self.sfx("pop", -8)
            self.play(FadeIn(a, shift=0.6 * RIGHT), run_time=0.8)
            self.cue("Jordan")
            self.sfx("pop", -8)
            self.play(FadeIn(j, shift=0.6 * LEFT), run_time=0.8)
            self.cue("Same")
            ca = self.profile_card(a, "Alex", ALEX_C).move_to(LEFT * 1.6 + 0.2 * UP)
            cj = self.profile_card(j, "Jordan", JORDAN_C).move_to(RIGHT * 1.6 + 0.2 * UP)
            ca.shift(LEFT * 0.75)
            cj.shift(RIGHT * 0.75)
            ca.shift(RIGHT * 0.1); cj.shift(LEFT * 0.1)
            self.play(FadeIn(ca, shift=0.3 * RIGHT), FadeIn(cj, shift=0.3 * LEFT), run_time=1.1)
            self.cards = VGroup(ca, cj)
        with self.say("c1_06"):
            eq = T("=", 80, GOLD, weight=BOLD).move_to((ca.get_right() + cj.get_left()) / 2)
            self.play(FadeIn(eq, scale=1.5), run_time=0.8)
            self.cue("spreadsheet")
            sheet = self.spreadsheet().move_to(0.2 * UP)
            self.play(FadeOut(VGroup(ca, cj, eq), shift=0.3 * UP), FadeIn(sheet, shift=0.3 * UP), run_time=1.0)
            self.play(Create(sheet[-1]), run_time=1.6)
            self.cue("decisions")
            self.play(sheet.animate.set_opacity(0.15).scale(0.92), run_time=0.8)
            self.cue("People")
            self.play(FadeOut(sheet), a.animate.move_to(LEFT * 3.6 + 0.6 * DOWN), j.animate.move_to(RIGHT * 3.6 + 0.6 * DOWN), run_time=1.0)
            self.play(a.hop(0.2), j.hop(0.2), run_time=0.5)

    def spreadsheet(self):
        cols = ["Year", "1", "2", "3", "5", "10"]
        grid = VGroup()
        cells = VGroup()
        w, h = 1.25, 0.6
        for r, rowname in enumerate(["", "Alex", "Jordan"]):
            for c in range(len(cols)):
                rect = Rectangle(width=w, height=h).set_stroke(PANEL_EDGE, 1.5).set_fill(PANEL if r else NAVY_2, 1)
                rect.move_to([c * w, -r * h, 0])
                grid.add(rect)
                if r == 0:
                    txt = T(cols[c], 20, MUTED, weight=SEMIBOLD)
                elif c == 0:
                    txt = T(rowname, 20, ALEX_C if r == 1 else JORDAN_C, weight=SEMIBOLD)
                else:
                    txt = T("$48k", 20, WHITE_)
                cells.add(txt.move_to(rect))
        grid_g = VGroup(grid, cells).center()
        ttl = kicker("Projected income", 18, MUTED).next_to(grid_g, UP, buff=0.3)
        trend = VGroup(*[Line(grid_g.get_corner(DL) + DOWN * 0.6, grid_g.get_corner(DR) + DOWN * 0.6).set_stroke(c, 4).shift(i * 0.12 * DOWN)
                         for i, c in enumerate([ALEX_C, JORDAN_C])])
        return VGroup(ttl, grid_g, trend)

    # ─────────────────────────────────────────────────────────────────────
    def decisions(self):
        a, j = self.a, self.j
        divider = DashedLine(UP * 3.6, DOWN * 3.6, dash_length=0.12).set_stroke(PANEL_EDGE, 2)
        label = pill("MONTH 1", GOLD, 24).to_edge(UP, buff=0.45)
        inv = VGroup(RoundedRectangle(width=1.7, height=1.2, corner_radius=0.15).set_fill(NAVY_2, 1).set_stroke(GOLD, 2.5),
                     icon_lock().scale(0.45))
        inv[1].move_to(inv[0])
        inv_l = T("Invested", 20, GOLD, weight=SEMIBOLD).next_to(inv, DOWN, buff=0.15)
        inv_g = VGroup(inv, inv_l).move_to(LEFT * 5.6 + 1.2 * UP)
        self.inv_total = Money(0, 26, GOLD).next_to(inv_g, DOWN, buff=0.15)

        with self.say("c1_07"):
            self.play(Create(divider), FadeIn(label, shift=0.2 * DOWN), a.animate.move_to(LEFT * 3.2 + 1.0 * DOWN),
                      j.animate.move_to(RIGHT * 3.2 + 1.0 * DOWN), run_time=1.0)
            pay_a = banknote(1.1, "$").next_to(a, UP, buff=0.25)
            self.play(FadeIn(pay_a, shift=0.3 * DOWN), run_time=0.6)
            self.cue("six")
            self.play(FadeIn(inv_g, scale=0.8), FadeIn(self.inv_total), run_time=0.7)
            tag600 = tag("$600", GOLD, 22).next_to(pay_a, LEFT, buff=0.2)
            self.play(FadeIn(tag600, shift=0.2 * LEFT), run_time=0.5)
            flow_coins(self, pay_a.get_center(), inv.get_center(), 5, run_time=1.6)
            self.play(self.inv_total.to(600), FadeOut(tag600), run_time=0.6)
            self.cue("Jordan")
            pay_j = banknote(1.1, "$").next_to(j, UP, buff=0.25)
            self.play(FadeIn(pay_j, shift=0.3 * DOWN), j.hop(0.3), run_time=0.8)
            self.play(j.mood("big"), run_time=0.3)
            self.cue("celebrates")
            confetti, cf_anim = burst(j.head.get_center(), GOLD_LIGHT, 16, 1.4, seed=4)
            self.add(confetti)
            self.play(cf_anim, run_time=0.8)
            self.remove(confetti)
            watch = icon_watch().scale(0.6).move_to(RIGHT * 5.6 + 1.6 * UP)
            dinner = VGroup(Circle(0.38).set_stroke(MUTED, 4), Circle(0.22).set_stroke(MUTED, 2),
                            Line([-0.6, 0.35, 0], [-0.6, -0.35, 0]).set_stroke(MUTED, 4),
                            Line([0.6, 0.35, 0], [0.6, -0.35, 0]).set_stroke(MUTED, 4)).move_to(RIGHT * 5.6 + 0.1 * DOWN)
            self.play_to("watch", FadeIn(watch, scale=0.6), offset=0.3)
            self.play(pay_j.animate.scale(0.7).set_opacity(0.6), run_time=0.4)
            self.play_to("Dinner", FadeIn(dinner, scale=0.6), offset=0.3)
            self.play(pay_j.animate.scale(0.6).set_opacity(0.3), run_time=0.4)
            self.cue("outrageous")
            self.play(Indicate(VGroup(watch, dinner), color=WHITE_, scale_factor=1.05), run_time=0.8)
        self.pay_a, self.pay_j = pay_a, pay_j

        with self.say("c1_08"):
            l6 = pill("MONTH 6", GOLD, 24).move_to(label)
            self.play(Transform(label, l6), FadeOut(VGroup(watch, dinner)), run_time=0.6)
            cj = icon_car(JORDAN_C).scale(0.7).move_to(RIGHT * 5.4 + 1.5 * UP)
            colleague = icon_car(GOLD_LIGHT).scale(0.85).move_to(RIGHT * 5.4 + 0.1 * DOWN)
            colleague_t = T("colleague's", 18, MUTED).next_to(colleague, DOWN, buff=0.12)
            self.play(FadeIn(cj), FadeIn(colleague, shift=0.4 * LEFT), FadeIn(colleague_t), j.look(RIGHT + DOWN * 0.2), run_time=1.0)
            self.cue("loan")
            new_car = icon_car(JORDAN_C).scale(0.85).move_to(colleague)
            loan = tag("LOAN", ORANGE, 22).next_to(new_car, UP, buff=0.15)
            self.play(FadeOut(cj, shift=0.3 * UP), FadeOut(VGroup(colleague, colleague_t)), FadeIn(new_car, shift=0.4 * LEFT),
                      FadeIn(loan, scale=1.3), j.mood("big"), run_time=0.9)
            self.sfx("tick", -10)
            self.cue("Alex", nth=1)
            old_car = icon_car(GREY_).scale(0.7).move_to(LEFT * 1.4 + 1.6 * UP)
            self.play(FadeIn(old_car), a.look(UP + RIGHT), run_time=0.6)
            self.cue("moving")
            flow_coins(self, pay_a.get_center(), inv.get_center(), 4, run_time=1.3)
            self.play(self.inv_total.to(3600), run_time=0.8)
        self.loan_grp = VGroup(new_car, loan)

        with self.say("c1_09"):
            y2 = pill("YEAR 2", GOLD, 24).move_to(label)
            self.play(Transform(label, y2), FadeOut(old_car), run_time=0.6)
            self.cue("raise")
            ra = VGroup(Arrow(DOWN * 0.4, UP * 0.4, buff=0, color=GOLD, stroke_width=6), T("raise", 20, GOLD)).arrange(RIGHT, buff=0.1)
            rj = ra.copy()
            ra.next_to(pay_a, RIGHT, buff=0.2)
            rj.next_to(pay_j, LEFT, buff=0.2)
            self.play(FadeIn(ra, shift=0.3 * UP), FadeIn(rj, shift=0.3 * UP), pay_j.animate.scale(1 / 0.42).set_opacity(1),
                      pay_a.animate.scale(1.12), run_time=0.9)
            self.cue("lifestyle")
            spend_j = VGroup(icon_phone().scale(0.5), icon_watch().scale(0.4), icon_cart().scale(0.5)).arrange(RIGHT, buff=0.3)
            spend_j.move_to(RIGHT * 5.5 + 2.2 * UP)
            self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in spend_j], lag_ratio=0.2),
                      pay_j.animate.scale(0.4).set_opacity(0.3), run_time=1.2)
            self.cue("some")
            heart = VGroup(icon_house(MUTED).scale(0.45)).next_to(a, LEFT, buff=0.4).shift(0.3 * UP)
            self.play(FadeIn(heart, scale=0.5), run_time=0.6)
            self.cue("rest")
            flow_coins(self, pay_a.get_center(), inv.get_center(), 6, run_time=1.6)
            self.play(self.inv_total.to(15200), run_time=0.9)
        self.split = VGroup(divider, label, ra, rj, spend_j, heart, inv_g, self.inv_total, pay_a, pay_j, self.loan_grp)

        with self.say("c1_10"):
            self.play(FadeOut(self.split), a.animate.move_to(LEFT * 5.4 + 2.3 * DOWN).scale(0.7),
                      j.animate.move_to(RIGHT * 5.4 + 2.3 * DOWN).scale(0.7), run_time=1.0)
            cards = VGroup()
            names = ["Save $600", "New watch", "Car loan", "Keep old car", "Upgrade phone", "Invest raise"]
            for i, n in enumerate(names):
                c = RoundedRectangle(width=2.1, height=0.8, corner_radius=0.12).set_fill(PANEL, 1).set_stroke(PANEL_EDGE, 1.5)
                t = T(n, 20, WHITE_).move_to(c)
                dot = Dot(radius=0.07, color=ALEX_C if n in ("Save $600", "Keep old car", "Invest raise") else JORDAN_C).next_to(c.get_left(), RIGHT, buff=0.15)
                t.shift(0.12 * RIGHT)
                cards.add(VGroup(c, t, dot))
            cards.arrange_in_grid(2, 3, buff=(0.35, 0.35)).shift(0.9 * UP)
            self.play(LaggedStart(*[FadeIn(c, shift=0.25 * UP) for c in cards], lag_ratio=0.15), run_time=1.8)
            words = VGroup(T("Small.", 40, MUTED, weight=SEMIBOLD), T("Reasonable.", 40, MUTED, weight=SEMIBOLD),
                           T("Easy to justify.", 40, GOLD, weight=SEMIBOLD)).arrange(RIGHT, buff=0.5).shift(0.9 * DOWN)
            self.play_to("small", FadeIn(words[0], shift=0.2 * UP), offset=0.2)
            self.play_to("reasonable", FadeIn(words[1], shift=0.2 * UP), offset=0.2)
            self.play_to("justify", FadeIn(words[2], shift=0.2 * UP), offset=0.2)
        self.cards_ = cards

        with self.say("c1_11"):
            self.play(FadeOut(words), run_time=0.5)
            self.cue("stack")
            ta = VGroup(*[c.copy() for c in cards if c[2].get_color() == ManimColor(ALEX_C)])
            tj = VGroup(*[c.copy() for c in cards if c[2].get_color() != ManimColor(ALEX_C)])
            ta.generate_target(); tj.generate_target()
            ta.target.arrange(UP, buff=0.08).scale(0.75).next_to(a, UP, buff=0.3)
            tj.target.arrange(UP, buff=0.08).scale(0.75).next_to(j, UP, buff=0.3)
            self.sfx("whoosh", -8)
            self.play(FadeOut(cards), MoveToTarget(ta), MoveToTarget(tj), run_time=1.2)
            self.cue("time")
            tl = timeline_axis(["Year 0", "2", "4", "6", "8", "10"], 7.5).shift(2.4 * DOWN)
            ax_l = Line(tl[0].get_left(), tl[0].get_left() + UP * 4.4).set_stroke(GREY_, 2)
            x0, x1 = tl[0].get_left(), tl[0].get_right()
            pa = ParametricFunction(lambda t: x0 + RIGHT * 7.5 * t + UP * (0.2 + 3.9 * (t ** 1.5)), t_range=[0, 1]).set_stroke(ALEX_C, 6)
            pj = ParametricFunction(lambda t: x0 + RIGHT * 7.5 * t + UP * (0.2 + 0.25 * np.sin(t * 5) * t - 0.1 * t), t_range=[0, 1]).set_stroke(JORDAN_C, 6)
            self.play(Create(tl), Create(ax_l), run_time=0.8)
            self.play(Create(pa), Create(pj), run_time=2.6, rate_func=linear)
            gap = DoubleArrow(pj.get_end() + 0.1 * UP, pa.get_end() + 0.1 * DOWN, buff=0, color=GOLD_LIGHT, stroke_width=4, tip_length=0.2)
            gap_t = T("the gap", 24, GOLD_LIGHT, weight=SEMIBOLD).next_to(gap, LEFT, buff=0.15)
            self.play(GrowFromCenter(gap), FadeIn(gap_t), run_time=0.8)
        self.chart1 = VGroup(tl, ax_l, pa, pj, gap, gap_t, ta, tj)

    # ─────────────────────────────────────────────────────────────────────
    def reveal(self):
        a, j = self.a, self.j
        with self.say("c1_12"):
            self.play(FadeOut(self.chart1), a.animate.scale(1 / 0.7).move_to(LEFT * 3.4 + 1.85 * DOWN),
                      j.animate.scale(1 / 0.7).move_to(RIGHT * 3.4 + 1.85 * DOWN), run_time=1.0)
            pa = Panel(5.6, 3.0, "Alex after 10 years", ALEX_C).move_to(LEFT * 3.4 + 1.5 * UP)
            m = Money(0, 64, GOLD).move_to(pa.inner_center() + 0.15 * UP)
            sub = T("from $72,000 contributed", 22, MUTED).next_to(m, DOWN, buff=0.25)
            self.play(FadeIn(pa, shift=0.3 * DOWN), a.animate.shift(0.0), run_time=0.7)
            self.add(m)
            self.cue("growing")
            self.sfx("rise", -6)
            self.play(m.to(103851), run_time=3.2, rate_func=rate_functions.ease_in_out_cubic)
            self.play(FadeIn(sub, shift=0.15 * UP), a.mood("big"), run_time=0.5)
            self.play(a.hop(), run_time=0.5)
            disc = T("Illustrative: $600/month at a hypothetical 7% annual return, compounded monthly. Not a guarantee.",
                     16, GREY_).to_edge(DOWN, buff=0.25)
            self.play(FadeIn(disc), run_time=0.5)
            self.cue("Jordan")
            pj = Panel(5.6, 3.0, "Jordan after 10 years", JORDAN_C).move_to(RIGHT * 3.4 + 1.5 * UP)
            self.play(FadeIn(pj, shift=0.3 * DOWN), run_time=0.6)
            mem = VGroup(icon_watch().scale(0.45), T("memories", 20, MUTED)).arrange(DOWN, buff=0.12)
            car = VGroup(icon_car(JORDAN_C).scale(0.55), T("value ↓", 20, ORANGE)).arrange(DOWN, buff=0.12)
            card = RoundedRectangle(width=1.1, height=0.7, corner_radius=0.08).set_fill(ORANGE, 0.9).set_stroke(width=0)
            stripe = Rectangle(width=1.1, height=0.13).set_fill(DEEP, 1).set_stroke(width=0).move_to(card).shift(0.15 * UP)
            cc = VGroup(VGroup(card, stripe), T("balance", 20, ORANGE)).arrange(DOWN, buff=0.12)
            items = VGroup(mem, car, cc).arrange(RIGHT, buff=0.55).move_to(pj.inner_center())
            self.play_to("memories", FadeIn(mem, shift=0.2 * UP), j.mood("smile"), offset=0.3)
            self.play_to("fraction", FadeIn(car, shift=0.2 * UP), offset=0.2)
            self.play_to("credit", FadeIn(cc, shift=0.2 * UP), j.mood("worry"), offset=0.3)
            self.play(Wiggle(cc, scale_value=1.1), run_time=0.8)
        self.reveal_g = VGroup(pa, m, sub, disc, pj, items)

        with self.say("c1_13"):
            self.play(FadeOut(self.reveal_g), FadeOut(a), FadeOut(j), run_time=0.8)
            same = VGroup(*[T(s, 40, WHITE_, weight=SEMIBOLD) for s in ["Same salary.", "Same opportunities.", "Same time."]]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
            same.move_to(UP * 1.2)
            for i, s in enumerate(same):
                self.play(FadeIn(s, shift=0.2 * RIGHT), run_time=0.45)
            self.cue("intelligence")
            no = VGroup(T("Intelligence", 44, MUTED), T("Luck", 44, MUTED)).arrange(RIGHT, buff=1.4).shift(1.0 * DOWN)
            self.play(same.animate.set_opacity(0.3), FadeIn(no[0]), run_time=0.6)
            self.play(Create(Line(no[0].get_left(), no[0].get_right()).set_stroke(ORANGE, 5)), run_time=0.4)
            self.play_to("luck", FadeIn(no[1]), offset=0.1)
            self.play(Create(Line(no[1].get_left(), no[1].get_right()).set_stroke(ORANGE, 5)), run_time=0.4)
            self.cue("behaviour")
            big = H("BEHAVIOUR", 110, GOLD)
            self.clear_all(run_time=0.5)
            self.sfx("hit", -2)
            self.play(FadeIn(big, scale=1.3), self.cam_anim(ORIGIN, 13), run_time=0.9)
            self.cue("Thousands")
            rng = np.random.default_rng(5)
            dots = VGroup(*[Dot(radius=0.03, color=GOLD_LIGHT).set_opacity(0.8).move_to(
                [rng.uniform(-7, 7), rng.uniform(-4, 4), 0]) for _ in range(160)])
            targets = [big.get_center() + 3.2 * np.array([np.cos(t), 0.45 * np.sin(t), 0]) * rng.uniform(0.95, 1.2)
                       for t in rng.uniform(0, TAU, 160)]
            self.play(FadeIn(dots, lag_ratio=0.01), run_time=0.8)
            self.play(*[d.animate.move_to(p) for d, p in zip(dots, targets)], run_time=2.2, rate_func=smooth)
            self.cue("examine")
            self.play(big.animate.set_opacity(0.25), dots.animate.set_opacity(0.3), run_time=1.0)
        self.beh = VGroup(big, dots)

    def question(self):
        with self.say("c1_14"):
            mind = icon_brain_net(GOLD, seed=8).scale(1.7).shift(0.3 * UP)
            hal = glow(mind[1:].get_center(), GOLD, 2.2, 14, 0.25)
            self.play(FadeOut(self.beh), self.cam_reset_anim(), run_time=0.8)
            self.play(FadeIn(hal), Create(mind[0]), LaggedStart(*[FadeIn(x) for x in mind[1:]], lag_ratio=0.2), run_time=1.6)
            lab = H("Psychology", 60, WHITE_).next_to(mind, DOWN, buff=0.4)
            self.play(FadeIn(lab, shift=0.2 * UP), run_time=0.7)
            self.cue("Knowing")
            g = VGroup(mind, hal, lab)
            self.play(g.animate.scale(0.6).to_edge(LEFT, buff=1.0), run_time=0.9)
            mathx = VGroup(T("Knowing the math", 36, WHITE_, weight=SEMIBOLD), T("≠", 56, ORANGE, weight=BOLD),
                           T("protection", 36, WHITE_, weight=SEMIBOLD)).arrange(RIGHT, buff=0.35).shift(RIGHT * 1.8 + 1.8 * UP)
            self.play(LaggedStart(*[FadeIn(x, shift=0.15 * RIGHT) for x in mathx], lag_ratio=0.3), run_time=1.2)
            self.cue("doctors")
            pros = VGroup()
            for nm, colr in [("Doctor", "#9FC3E8"), ("Engineer", "#C9A24A"), ("Finance pro", "#E0A07A")]:
                p = Person(colr, mood="flat").scale(0.7)
                l = T(nm, 22, MUTED).next_to(p, DOWN, buff=0.15)
                pros.add(VGroup(p, l))
            pros.arrange(RIGHT, buff=0.9).shift(RIGHT * 1.8 + 1.2 * DOWN)
            self.play(LaggedStart(*[FadeIn(p, shift=0.3 * UP) for p in pros], lag_ratio=0.25), run_time=1.3)
            self.cue("sense")
            qms = VGroup(*[T("?", 48, ORANGE, weight=BOLD).next_to(p[0], UP, buff=0.1) for p in pros])
            self.play(LaggedStart(*[FadeIn(q, shift=0.2 * UP) for q in qms], lag_ratio=0.2),
                      *[p[0].mood("worry") for p in pros], run_time=0.9)

        with self.say("c1_15"):
            self.clear_all(run_time=0.8)
            qs = VGroup(H("What role does the mind play", 50, WHITE_), H("in financial success?", 50, GOLD))
            qs.arrange(DOWN, buff=0.2).shift(1.6 * UP)
            q2 = T("Why do smart people make terrible money decisions?", 34, MUTED).next_to(qs, DOWN, buff=0.9)
            q3 = T("And what can we do about it?", 34, MUTED).next_to(q2, DOWN, buff=0.4)
            self.play_to("role", FadeIn(qs[0], shift=0.2 * UP), offset=0.0)
            self.play(FadeIn(qs[1], shift=0.2 * UP), run_time=0.8)
            self.play_to("smart", FadeIn(q2, shift=0.2 * UP), offset=0.0)
            self.play_to("what", FadeIn(q3, shift=0.2 * UP), nth=2, offset=0.2)
            self.play(Indicate(qs[1], color=GOLD_LIGHT, scale_factor=1.04), run_time=1.0)

        with self.say("c1_16"):
            self.clear_all(run_time=0.8)
            c = coin(1.1)
            hal = glow(c, GOLD, 3.0, 16, 0.3)
            self.play(FadeIn(hal), GrowFromCenter(c), run_time=1.2)
            self.play(c.animate.stretch(0.08, 0), run_time=0.45, rate_func=rush_into)
            self.play(c.animate.stretch(1 / 0.08, 0), run_time=0.45, rate_func=rush_from)
            self.cue("means")
            txt = Q("What does money mean to us?", 48, WHITE_).next_to(c, DOWN, buff=0.7)
            self.play(FadeIn(txt, shift=0.2 * UP), self.cam_anim(c.get_center() + 0.6 * DOWN, 11), run_time=1.6)
