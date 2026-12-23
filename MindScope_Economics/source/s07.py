from common import *

LEMON = "#F2D65C"


def worker(kind, s=1.0):
    if kind == "nurse":
        p = person(WHITE_, None, s, head="#E8D9C8")
        p[0].set_fill("#D8E3EE")
        badge = VGroup(Rectangle(width=0.16, height=0.05), Rectangle(width=0.05, height=0.16)).set_fill(RED_, 1).set_stroke(width=0).scale(s).move_to(p[0])
        name = "Nurse"
        g = VGroup(p, badge)
    elif kind == "builder":
        p = person("#C98A3C", None, s)
        hat = Arc(radius=0.23 * s, start_angle=0, angle=PI).set_fill(GOLD, 1).set_stroke(GOLD, 2).move_to(p[1].get_top() + DOWN * 0.04 * s)
        brim = Line(LEFT * 0.3 * s, RIGHT * 0.3 * s, color=GOLD, stroke_width=4).next_to(hat, DOWN, buff=0)
        name = "Construction"
        g = VGroup(p, hat, brim)
    elif kind == "engineer":
        p = person(BLUE_, None, s)
        lap = VGroup(Rectangle(width=0.36 * s, height=0.22 * s).set_fill(PANEL_2, 1).set_stroke(GOLD, 1.5), Line(LEFT * 0.22 * s, RIGHT * 0.22 * s, color=GOLD, stroke_width=3))
        lap[1].next_to(lap[0], DOWN, buff=0)
        lap.move_to(p[0].get_bottom() + UP * 0.12 * s)
        name = "Software engineer"
        g = VGroup(p, lap)
    elif kind == "shop":
        p = person("#7B8FA8", None, s)
        apron = RoundedRectangle(corner_radius=0.05, width=0.3 * s, height=0.4 * s).set_fill("#5FA67A", 1).set_stroke(width=0).move_to(p[0]).shift(DOWN * 0.06 * s)
        name = "Shop assistant"
        g = VGroup(p, apron)
    else:
        raise ValueError(kind)
    lab = T(name, int(20 * max(s, 0.8)), MUTED).next_to(g, DOWN, buff=0.12)
    return VGroup(g, lab)


class S07(DocScene):
    KEY = "s07"

    def construct(self):
        card = chapter_card(6, "Wages", "Why some jobs pay more than others")
        self.play(FadeIn(card[0], shift=DOWN * 0.2), Write(card[1]), run_time=1.2)
        self.play(GrowFromCenter(card[2]), FadeIn(card[3]), run_time=0.7)
        self.gap(1.0)
        self.play(FadeOut(card, shift=UP * 0.3), run_time=0.6)

        # c1 four workers
        with self.say() as d:
            ws = VGroup(*[worker(k, 1.2) for k in ("nurse", "builder", "engineer", "shop")]).arrange(RIGHT, buff=1.2, aligned_edge=DOWN).shift(DOWN * 0.8)
            self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.3) for w in ws], lag_ratio=0.2), run_time=1.4)
            qs = VGroup(*[TB("$ ?", 30, GOLD).next_to(w, UP, buff=0.35) for w in ws])
            self.play(LaggedStart(*[FadeIn(q, scale=0.6) for q in qs], lag_ratio=0.15), run_time=0.8)

        # c2 the puzzles
        with self.say() as d:
            arr = DoubleArrow(ws[2].get_top() + UP * 0.9, ws[1].get_top() + UP * 0.9, color=GOLD, buff=0.1, stroke_width=3)
            cmp_ = T("why the gap?", 22, GOLD).next_to(arr, UP, buff=0.1)
            self.play(GrowFromCenter(arr), FadeIn(cmp_), Indicate(ws[2], color=GOLD), Indicate(ws[1], color=GOLD), run_time=1.2)
            self.wait(max(0, d * 0.4 - 1.2))
            ess = pill("essential, yet often paid less than expected", RED_, 20).next_to(ws[0], DOWN, buff=0.35).align_to(ws[0], LEFT)
            self.play(FadeIn(ess, shift=DOWN * 0.2), Indicate(ws[0], color=RED_), run_time=1.0)

        # c3 wage = price of labour
        with self.say() as d:
            self.play(FadeOut(VGroup(arr, cmp_, ess, qs)), ws.animate.scale(0.6).to_edge(DOWN, buff=0.5).set_opacity(0.5), run_time=0.8)
            eq = VGroup(TB("Wage", 54, GOLD), T("=", 54), T("the price of labour", 50, WHITE_)).arrange(RIGHT, buff=0.35).shift(UP * 1.0)
            self.play(Write(eq), run_time=1.4)
            sev = T("shaped by several factors", 26, MUTED).next_to(eq, DOWN, buff=0.45)
            self.play(FadeIn(sev), run_time=0.6)

        # c4 lemonade stand: Alex hires Maria
        with self.say() as d:
            self.play(FadeOut(VGroup(eq, sev, ws)), run_time=0.6)
            stand = VGroup(Rectangle(width=2.4, height=1.0).set_fill(PANEL_2, 1).set_stroke(LEMON, 2),
                           Polygon([-1.4, 0, 0], [1.4, 0, 0], [1.2, 0.5, 0], [-1.2, 0.5, 0]).set_fill(LEMON, 1).set_stroke(width=0))
            stand[1].next_to(stand[0], UP, buff=0.9)
            poles = VGroup(*[Line(stand[0].get_corner(c_), stand[1].get_bottom() + (LEFT if c_[0] < 0 else RIGHT) * 1.1, color=MUTED, stroke_width=3) for c_ in (UL, UR)])
            st = VGroup(stand, poles, TB("LEMONADE", 22, BG).move_to(stand[1])).move_to(LEFT * 3.8 + DOWN * 0.2)
            a = alex(0.9).next_to(st, LEFT, buff=0.2).align_to(st, DOWN)
            self.play(FadeIn(st), FadeIn(a), run_time=0.9)
            m = VGroup(person("#B07AA1", WHITE_, 0.9))
            ml = T("Maria", 20, "#D7A6C8").next_to(m, DOWN, buff=0.1)
            m.add(ml)
            m.next_to(st, RIGHT, buff=0.3).align_to(st, DOWN)
            self.play(FadeIn(m, shift=LEFT * 0.4), run_time=0.8)

        # c5 +20 cups per day
        with self.say() as d:
            cups = VGroup(*[cup(LEMON, 0.32) for _ in range(20)]).arrange_in_grid(4, 5, buff=0.1).move_to(RIGHT * 3.2 + UP * 0.6)
            cl = TB("+20 cups / day", 30, LEMON).next_to(cups, UP, buff=0.3)
            self.play(LaggedStart(*[FadeIn(c_, shift=DOWN * 0.2) for c_ in cups], lag_ratio=0.05), FadeIn(cl), run_time=1.8)
            rv = VGroup(T("more revenue", 24, GREEN_), Arrow(DOWN * 0.3, UP * 0.3, color=GREEN_, buff=0)).arrange(RIGHT, buff=0.15).next_to(cups, DOWN, buff=0.35)
            self.play(FadeIn(rv), run_time=0.6)

        # c6 another worker, tiny extra
        with self.say() as d:
            self.play(FadeOut(rv), VGroup(cups, cl).animate.scale(0.7).move_to(RIGHT * 2.0 + UP * 1.6), run_time=0.7)
            w2 = VGroup(person("#7B8FA8", None, 0.9))
            w2.add(T("Worker 2", 20, MUTED).next_to(w2, DOWN, buff=0.1))
            w2.next_to(m, RIGHT, buff=0.3).align_to(m, DOWN)
            self.play(FadeIn(w2, shift=LEFT * 0.4), run_time=0.7)
            c3 = VGroup(*[cup(LEMON, 0.22) for _ in range(3)]).arrange(RIGHT, buff=0.08).move_to(RIGHT * 4.8 + UP * 1.6)
            c3l = TB("+3", 26, MUTED).next_to(c3, UP, buff=0.15)
            self.play(FadeIn(c3), FadeIn(c3l), run_time=0.7)

        # c7 same pay?
        with self.say() as d:
            pay = VGroup(pill("same wage?", GOLD, 22)).next_to(VGroup(m, w2), UP, buff=1.6)
            l1 = Line(pay.get_bottom(), m.get_top(), color=GOLD_DIM, stroke_width=2)
            l2 = Line(pay.get_bottom(), w2.get_top(), color=GOLD_DIM, stroke_width=2)
            self.play(FadeIn(pay), Create(l1), Create(l2), run_time=0.9)
            self.play(Wiggle(pay), run_time=1.0)

        # c8 marginal productivity
        with self.say() as d:
            self.play(FadeOut(VGroup(st, a, m, w2, cups, cl, c3, c3l, pay, l1, l2)), run_time=0.6)
            bars, labs = bar_chart([20, 3], ["Maria", "Worker 2"], [LEMON, MUTED], 20, h=3.4, bw=1.4, buff=1.4)
            G = VGroup(bars, labs).move_to(LEFT * 3.0 + DOWN * 0.4)
            vals = VGroup(*[T(f"+{v}", 24, WHITE_).next_to(b, UP, buff=0.1) for v, b in zip((20, 3), bars)])
            yl = T("extra cups per day", 20, MUTED).next_to(G, UP, buff=0.6)
            self.play(FadeIn(yl), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.3), FadeIn(labs), run_time=1.6)
            self.play(FadeIn(vals), run_time=0.5)
            mp = TB("Marginal productivity", 32, GOLD).move_to(RIGHT * 3.6 + UP * 1.3)
            f = M(r"MP_L = \frac{\Delta Q}{\Delta L}", 60).next_to(mp, DOWN, buff=0.4)
            ce = T("all else equal", 22, MUTED).next_to(f, DOWN, buff=0.3)
            self.play(Write(mp), run_time=0.9)
            self.play(Write(f), run_time=1.2)
            self.play(FadeIn(ce), run_time=0.5)

        # c9 the nurse
        with self.say() as d:
            self.play(FadeOut(VGroup(G, vals, yl, mp, f, ce)), run_time=0.6)
            nurse = worker("nurse", 1.5).move_to(DOWN * 0.3)
            hosp = building("hospital", 0.9, label=False).next_to(nurse, LEFT, buff=1.0)
            self.play(FadeIn(nurse, shift=UP * 0.3), FadeIn(hosp), run_time=0.9)
            imp = pill("extremely important work", GREEN_, 24).next_to(nurse, UP, buff=0.4)
            self.play(FadeIn(imp, shift=DOWN * 0.2), run_time=0.6)

        # c10 what the salary depends on
        with self.say() as d:
            self.play(FadeOut(imp), FadeOut(hosp), run_time=0.4)
            fs = ["hospital finances", "government budgets", "labour agreements", "qualified workers available", "how the system is structured"]
            pos = [LEFT * 4.3 + UP * 2.2, RIGHT * 4.3 + UP * 2.2, LEFT * 4.6 + DOWN * 0.3, RIGHT * 4.6 + DOWN * 0.3, DOWN * 2.9]
            pp = VGroup(*[pill(x, BLUE_LT, 22).move_to(p) for x, p in zip(fs, pos)])
            ls = VGroup(*[Line(nurse.get_center(), p.get_center(), color=GOLD_DIM, stroke_width=1.5) for p in pp])
            self.add(ls, nurse)
            per = max(0.7, (d - 0.5) / 5)
            for l_, p_ in zip(ls, pp):
                self.play(Create(l_), FadeIn(p_, scale=0.8), run_time=min(0.7, per))
                self.wait(max(0, per - 0.7))

        # c11 software engineer: firms compete for scarce skills
        with self.say() as d:
            self.play(FadeOut(VGroup(nurse, pp, ls)), run_time=0.5)
            eng = worker("engineer", 1.4).move_to(DOWN * 0.2)
            firms = VGroup(*[building("shop", 0.6, label=False) for _ in range(3)])
            for f_, p in zip(firms, (LEFT * 4.6 + UP * 1.4, RIGHT * 4.6 + UP * 1.4, RIGHT * 4.6 + DOWN * 1.6)):
                f_.move_to(p)
            offers = VGroup(*[Arrow(f_.get_center(), eng.get_center(), buff=0.9, color=GOLD, stroke_width=3) for f_ in firms])
            olab = VGroup(*[T(f"offer {c_}", 20, GOLD).next_to(o.get_start(), DOWN if o.get_start()[1] > 0 else UP, buff=0.3) for c_, o in zip("ABC", offers)])
            self.play(FadeIn(eng), run_time=0.6)
            self.play(LaggedStart(*[AnimationGroup(FadeIn(f_), GrowArrow(o), FadeIn(ol)) for f_, o, ol in zip(firms, offers, olab)], lag_ratio=0.3), run_time=1.8)
            sc = pill("specialised skills, relatively scarce", GOLD, 22).move_to(LEFT * 3.6 + DOWN * 2.4)
            self.play(FadeIn(sc), run_time=0.6)

        # c12 construction boom
        with self.say() as d:
            self.play(FadeOut(VGroup(eng, firms, offers, olab, sc)), run_time=0.5)
            bw = worker("builder", 1.3).move_to(LEFT * 4.2 + DOWN * 0.4)
            cranes = VGroup()
            for x in (-0.6, 1.8, 4.2):
                c_ = VGroup(Line(ORIGIN, UP * 2.2, color=GOLD, stroke_width=4), Line(UP * 2.2 + LEFT * 0.4, UP * 2.2 + RIGHT * 1.4, color=GOLD, stroke_width=4),
                            building("apartment", 0.6, label=False).next_to(ORIGIN, RIGHT, buff=0.2).align_to(ORIGIN, DOWN)).move_to([x, -0.2, 0])
                cranes.add(c_)
            self.play(FadeIn(bw), LaggedStart(*[FadeIn(c_, shift=UP * 0.4) for c_ in cranes], lag_ratio=0.25), run_time=1.4)
            dm = VGroup(T("demand for builders", 22, WHITE_), Arrow(DOWN * 0.25, UP * 0.25, color=GREEN_, buff=0), T("wages", 22, WHITE_), Arrow(DOWN * 0.25, UP * 0.25, color=GREEN_, buff=0)).arrange(RIGHT, buff=0.15).next_to(bw, UP, buff=0.5)
            self.play(FadeIn(dm, shift=UP * 0.2), run_time=0.7)

        # c13 two sources
        with self.say() as d:
            self.play(FadeOut(VGroup(bw, cranes, dm)), run_time=0.5)
            wage = pill("Wage", GOLD, 40).shift(DOWN * 1.0)
            s1 = panel(4.6, 1.3, PANEL, BLUE_LT).move_to(LEFT * 3.3 + UP * 1.6)
            s2 = panel(4.6, 1.3, PANEL, BLUE_LT).move_to(RIGHT * 3.3 + UP * 1.6)
            t1 = VGroup(T("value of what workers", 22, WHITE_), T("help produce", 22, WHITE_)).arrange(DOWN, buff=0.06).move_to(s1)
            t2 = VGroup(T("conditions of the", 22, WHITE_), T("labour market", 22, WHITE_)).arrange(DOWN, buff=0.06).move_to(s2)
            a1 = Arrow(s1.get_bottom(), wage.get_left() + UP * 0.1, color=BLUE_LT, buff=0.1)
            a2 = Arrow(s2.get_bottom(), wage.get_right() + UP * 0.1, color=BLUE_LT, buff=0.1)
            self.play(FadeIn(wage, scale=0.8), run_time=0.5)
            self.play(FadeIn(s1), FadeIn(t1), GrowArrow(a1), run_time=0.9)
            self.play(FadeIn(s2), FadeIn(t2), GrowArrow(a2), run_time=0.9)

        # c14 many influences
        with self.say() as d:
            self.play(FadeOut(VGroup(s1, s2, t1, t2, a1, a2)), wage.animate.move_to(ORIGIN), run_time=0.6)
            fs = ["education", "experience", "technology", "negotiating power", "unions", "minimum wage laws", "discrimination", "location", "alternative jobs"]
            cols = [GOLD, GOLD, BLUE_LT, BLUE_LT, WHITE_, WHITE_, RED_, MUTED, MUTED]
            ring = VGroup()
            for i, (f_, c_) in enumerate(zip(fs, cols)):
                ang = PI / 2 + i * TAU / 9
                ring.add(pill(f_, c_, 21).move_to([4.6 * np.cos(ang), 2.6 * np.sin(ang), 0]))
            ls = VGroup(*[Line(wage.get_center(), r.get_center(), color=GOLD_DIM, stroke_width=1.2) for r in ring])
            self.add(ls, wage)
            per = max(0.45, (d - 0.6) / 9)
            for l_, r in zip(ls, ring):
                self.play(Create(l_), FadeIn(r, scale=0.8), run_time=min(0.5, per))
                self.wait(max(0, per - 0.5))

        # c15 too simplistic
        with self.say() as d:
            self.play(FadeOut(VGroup(ring, ls, wage)), run_time=0.5)
            claim = T("“Everyone gets paid according to their value.”", 34, WHITE_)
            self.play(FadeIn(claim), run_time=0.8)
            cr = Line(claim.get_left(), claim.get_right(), color=RED_, stroke_width=4)
            ts = TB("too simplistic", 30, RED_).next_to(claim, DOWN, buff=0.4)
            self.wait(max(0, d * 0.25))
            self.play(Create(cr), FadeIn(ts), claim.animate.set_opacity(0.5), run_time=0.8)

        # c16 useful lesson
        with self.say() as d:
            self.play(FadeOut(VGroup(claim, cr, ts)), run_time=0.5)
            ul = kicker("a useful lesson")
            l2 = VGroup(T("Skills that", 38), TB("solve valuable problems", 38, GOLD)).arrange(RIGHT, buff=0.25)
            l3 = T("can raise your earning potential.", 38)
            g = VGroup(ul, l2, l3).arrange(DOWN, buff=0.3)
            self.play(FadeIn(ul), Write(l2), run_time=1.4)
            self.play(FadeIn(l3), run_time=0.7)

        # c17 skill list
        with self.say() as d:
            self.play(g.animate.scale(0.55).to_edge(UP, buff=0.5), run_time=0.6)
            skills = ["Technology", "Communication", "Business sense", "Specialised knowledge", "Results people need"]
            sk = VGroup(*[VGroup(Dot(radius=0.08, color=GOLD), T(s_, 30, WHITE_)).arrange(RIGHT, buff=0.3) for s_ in skills]).arrange(DOWN, buff=0.32, aligned_edge=LEFT).shift(DOWN * 0.5)
            per = max(0.7, (d - 0.6) / 5)
            for s_ in sk:
                self.play(FadeIn(s_, shift=RIGHT * 0.3), run_time=0.6)
                self.wait(max(0, per - 0.6))

        # c18 not more hours
        with self.say() as d:
            self.play(FadeOut(VGroup(g, sk)), run_time=0.5)
            n1 = VGroup(T("not just", 32, MUTED), T("more hours", 32, MUTED)).arrange(RIGHT, buff=0.2)
            cr = Line(n1[1].get_left(), n1[1].get_right(), color=RED_, stroke_width=4)
            n2 = VGroup(TB("how your skills fit", 42, GOLD), TB("into the economic system", 42, WHITE_)).arrange(DOWN, buff=0.2)
            VGroup(VGroup(n1, cr), n2).arrange(DOWN, buff=0.7)
            cr.move_to(n1[1])
            self.play(FadeIn(n1), run_time=0.6)
            self.play(Create(cr), run_time=0.4)
            self.wait(0.6)
            self.play(Write(n2), run_time=1.6)
        self.play(FadeOut(VGroup(n1, cr, n2)), run_time=0.8)
