import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *

P, R = 1000, 0.08


def compound(t):
    return P * (1 + R) ** t


def simple(t):
    return P * (1 + R * t)


def fv_series(contrib, start_age, years, end_age=65, r=R):
    """Value at each age with end-of-year contributions."""
    vals = {}
    v = 0.0
    for age in range(25, end_age + 1):
        vals[age] = v
        if age < end_age:
            v = v * (1 + r)
            if start_age <= age < start_age + years:
                v += contrib
    return vals


class Ch06(DocScene):
    CHAPTER = "ch06"

    def construct(self):
        self.chapter_card(6, "The Power of Compounding and Patience")
        self.puzzle()
        self.simple_vs_compound()
        self.the_curves()
        self.sam_riley()
        self.patience()
        self.end_chapter()

    def puzzle(self):
        with self.say("c6_01"):
            top = VGroup(T("$1,000", 64, GOLD, weight=BOLD), T("at 8% a year", 40, WHITE_), T("for 30 years", 40, WHITE_)).arrange(RIGHT, buff=0.4).shift(1.4 * UP)
            self.play(FadeIn(top[0], scale=1.2), run_time=0.6)
            self.play_to("eight", FadeIn(top[1], shift=0.2 * LEFT), offset=0.3)
            self.play_to("thirty", FadeIn(top[2], shift=0.2 * LEFT), offset=0.3)
            q = H("= ?", 110, GOLD_LIGHT).shift(0.6 * DOWN)
            self.play(FadeIn(q, scale=0.8), run_time=0.6)
            g1 = tag("$3,000?", MUTED, 30).move_to(LEFT * 3.4 + 2.2 * DOWN)
            g2 = tag("$5,000?", MUTED, 30).move_to(RIGHT * 3.4 + 2.2 * DOWN)
            self.play_to("Three", FadeIn(g1, shift=0.3 * UP), offset=0.0)
            self.play_to("Five", FadeIn(g2, shift=0.3 * UP), offset=0.0)
        self.pz = VGroup(top, q, g1, g2)
        with self.say("c6_02"):
            self.play(self.pz.animate.scale(0.5).to_edge(UP, buff=0.3).set_opacity(0.4), run_time=0.8)
            card = Panel(11.5, 4.8, "Important note", ORANGE).shift(0.4 * DOWN)
            self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
            ax = Axes(x_range=[0, 30, 5], y_range=[0, 4, 1], x_length=4.6, y_length=2.4, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=1.5, include_ticks=False)).move_to(card.box.get_center() + LEFT * 3.0 + 0.2 * DOWN)
            smooth_l = ax.plot(lambda x: 0.4 + 0.1 * x, x_range=[0, 30], color=GOLD, stroke_width=4)
            rng = np.random.default_rng(4)
            ys = [0.4]
            for i in range(30):
                ys.append(max(0.1, ys[-1] + 0.1 + rng.normal(0, 0.35)))
            ys = np.array(ys)
            ys = 0.4 + (ys - ys[0]) * (3.4 / max(3.4, ys[-1] - ys[0] + 0.4)) * 1.0
            jag = VMobject().set_points_as_corners([ax.c2p(i, min(3.9, y)) for i, y in enumerate(ys)]).set_stroke(MUTED, 3)
            lsm = T("illustration: steady 8%", 18, GOLD).next_to(ax, DOWN, buff=0.15).shift(0.8 * LEFT)
            ljg = T("reality: ups and downs", 18, MUTED).next_to(lsm, RIGHT, buff=0.3)
            self.play_to("hypothetical", Create(ax), Create(smooth_l), FadeIn(lsm), offset=0.0)
            pts = VGroup(*[T(t, 26, WHITE_) for t in ["Hypothetical, illustrative rate", "Not a guaranteed return", "Real returns rise and fall", "Ignores fees, taxes, inflation"]])
            pts.arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to(card.box.get_center() + RIGHT * 2.4 + 0.1 * DOWN)
            bullets = VGroup(*[Dot(radius=0.06, color=ORANGE).next_to(p_, LEFT, buff=0.2) for p_ in pts])
            for i, w in enumerate(["hypothetical", "guaranteed", "rise", "fees"]):
                self.play_to(w, FadeIn(pts[i], shift=0.15 * RIGHT), FadeIn(bullets[i]), offset=0.1)
                if i == 2:
                    self.play(Create(jag), FadeIn(ljg), run_time=1.0)
        self.note = VGroup(card, ax, smooth_l, jag, lsm, ljg, pts, bullets)

    def simple_vs_compound(self):
        with self.say("c6_03"):
            self.play(FadeOut(self.note), FadeOut(self.pz), run_time=0.6)
            ttl = T("Simple interest", 40, BLUE, weight=BOLD).to_edge(UP, buff=0.6)
            self.play(FadeIn(ttl, shift=0.2 * DOWN), run_time=0.5)
            principal = VGroup(coin(0.85), T("$1,000", 28, WHITE_, weight=BOLD)).arrange(DOWN, buff=0.2).move_to(LEFT * 5.0 + 0.3 * DOWN)
            self.play(GrowFromCenter(principal), run_time=0.7)
            self.cue("eighty")
            row = VGroup()
            for i in range(10):
                c = VGroup(coin(0.3, BLUE), T("$80", 18, MUTED)).arrange(DOWN, buff=0.1)
                row.add(c)
            row.arrange(RIGHT, buff=0.18).next_to(principal, RIGHT, buff=0.6)
            yrs = VGroup(*[T(f"Y{i + 1}", 16, GREY_).next_to(row[i], UP, buff=0.1) for i in range(10)])
            self.play(LaggedStart(*[AnimationGroup(FadeIn(r, shift=0.4 * DOWN), FadeIn(y)) for r, y in zip(row, yrs)], lag_ratio=0.35), run_time=max(2.5, self.time_left()))
        with self.say("c6_04"):
            self.play(FadeOut(VGroup(row, yrs, principal)), run_time=0.5)
            ch = Chart([0, 30, 5], [0, 11000, 2000], 9.0, 4.6, x_title="Years", y_labels=[0, 2000, 4000, 6000, 8000, 10000]).shift(0.4 * DOWN + 0.4 * RIGHT)
            self.ch = ch
            self.play(FadeIn(ch), run_time=0.6)
            sl = ch.line(simple, [0, 30], BLUE, 5)
            self.play_to("original", Create(sl), offset=0.3, rate_func=linear)
            sv = T("$3,400", 34, BLUE, weight=BOLD).next_to(ch.c2p(30, 3400), RIGHT, buff=0.15)
            self.play(FadeIn(sv, scale=1.2), run_time=0.5)
            self.cue("Steady")
            words = VGroup(T("Steady.", 26, MUTED), T("Predictable.", 26, MUTED), T("A straight line.", 26, BLUE)).arrange(RIGHT, buff=0.35).next_to(ch.ax, UP, buff=0.3).shift(RIGHT * 1)
            for w, k in zip(words, ["Steady", "Predictable", "straight"]):
                self.play_to(k, FadeIn(w, shift=0.15 * UP), offset=0.1)
        self.simple_g = VGroup(sl, sv, words)
        self.ttl = ttl

        with self.say("c6_05"):
            self.play(FadeOut(VGroup(self.ch, self.simple_g)), Transform(ttl, T("Compound interest", 40, GOLD, weight=BOLD).to_edge(UP, buff=0.6)), run_time=0.8)
            big = coin(0.7).shift(0.2 * DOWN)
            self.play(GrowFromCenter(big), run_time=0.5)
            self.cue("reinvested")
            for k in range(5):
                sm = coin(0.18).move_to(big.get_center() + 2.4 * np.array([np.cos(k * 1.3), np.sin(k * 1.3), 0]))
                self.add(sm)
                self.play(sm.animate.move_to(big.get_center()).scale(0.3), big.animate.scale(1.08), run_time=0.45)
                self.remove(sm)
            self.cue("own")
            ring = Circle(radius=big.width / 2 + 0.3).set_stroke(GOLD_LIGHT, 3).move_to(big)
            loop = T("returns earn returns", 30, GOLD_LIGHT, weight=SEMIBOLD).next_to(big, DOWN, buff=0.5)
            self.play(Create(ring), FadeIn(loop), run_time=0.8)
            self.play(Rotate(ring, TAU), run_time=1.0)
        self.cmp = VGroup(big, ring, loop)

        with self.say("c6_06"):
            self.play(FadeOut(self.cmp), run_time=0.5)
            base = Line(LEFT * 5, RIGHT * 5).set_stroke(GREY_, 2).shift(2.4 * DOWN)
            s = 3.2 / 1200
            # year 1
            p1 = bar(1000 * s, 1.6, BLUE_DEEP).move_to([-2.6, -2.4, 0], aligned_edge=DOWN)
            i1 = bar(80 * s, 1.6, GOLD).next_to(p1, UP, buff=0)
            p2 = bar(1080 * s, 1.6, BLUE_DEEP).move_to([2.6, -2.4, 0], aligned_edge=DOWN)
            i2 = bar(86.4 * s, 1.6, GOLD).next_to(p2, UP, buff=0)
            l1 = T("Year 1", 26, MUTED).next_to(p1, DOWN, buff=0.15)
            l2 = T("Year 2", 26, MUTED).next_to(p2, DOWN, buff=0.15)
            v1 = T("$1,000", 24, WHITE_, weight=SEMIBOLD).move_to(p1)
            self.play(Create(base), GrowFromEdge(p1, DOWN), FadeIn(l1), FadeIn(v1), run_time=0.8)
            self.cue("eighty")
            e1 = T("+ $80", 28, GOLD, weight=BOLD).next_to(i1, RIGHT, buff=0.2)
            self.play(GrowFromEdge(i1, DOWN), FadeIn(e1), run_time=0.6)
            self.cue("one", nth=2)
            t1 = T("= $1,080", 30, WHITE_, weight=BOLD).next_to(VGroup(p1, i1), UP, buff=0.2)
            self.play(FadeIn(t1, shift=0.2 * UP), run_time=0.5)
            self.cue("Year", nth=2)
            carry = Arrow(VGroup(p1, i1).get_right() + 0.1 * RIGHT + UP * 0.6, p2.get_left() + 0.1 * LEFT + UP * 0.6, buff=0.1, color=GREY_, stroke_width=3)
            v2 = T("$1,080", 24, WHITE_, weight=SEMIBOLD).move_to(p2)
            self.play(GrowArrow(carry), GrowFromEdge(p2, DOWN), FadeIn(l2), FadeIn(v2), run_time=0.9)
            self.cue("eighty", nth=3)
            e2 = T("+ $86.40", 28, GOLD, weight=BOLD).next_to(i2, RIGHT, buff=0.2)
            self.play(GrowFromEdge(i2, DOWN), FadeIn(e2), run_time=0.6)
            self.cue("growth")
            sliver = Rectangle(width=1.6, height=6.4 * s).set_fill(GOLD_LIGHT, 1).set_stroke(width=0).move_to(i2.get_top(), aligned_edge=UP)
            br = Brace(VGroup(i2), RIGHT, buff=1.6)
            st = T("$6.40 earned on\nlast year's growth", 22, GOLD_LIGHT, line_spacing=0.8).next_to(e2, DOWN, buff=0.3).align_to(e2, LEFT)
            self.play(FadeIn(sliver), FadeIn(st), Indicate(i2, color=GOLD_LIGHT), run_time=1.0)
        self.yrs = VGroup(base, p1, i1, p2, i2, l1, l2, v1, v2, e1, e2, t1, carry, sliver, st)

        with self.say("c6_07"):
            self.play(FadeOut(self.yrs), run_time=0.5)
            f = MathTex("A", "=", "P", "(1+", "r", ")", "^{t}", font_size=140)
            f[0].set_color(GOLD); f[2].set_color(BLUE); f[4].set_color(ORANGE); f[6].set_color(GOLD_LIGHT)
            f.shift(0.8 * UP)
            self.play(Write(f), run_time=1.6)
            labs = [("principal", 2, "P · starting principal", BLUE), ("rate", 4, "r · annual rate", ORANGE),
                    ("time", 6, "t · time in years", GOLD_LIGHT), ("end", 0, "A · where you end up", GOLD)]
            lg = VGroup()
            for w, idx, txt, col in labs:
                self.cue(w)
                l = T(txt, 28, col, weight=SEMIBOLD)
                lg.add(l)
                row_y = -1.7 if idx in (0, 4) else -2.75
                l.move_to([np.clip(f[idx].get_x(), -7.0 + l.width / 2 + 0.2, 7.0 - l.width / 2 - 0.2), row_y, 0])
                ln = Line(f[idx].get_bottom() + 0.1 * DOWN, l.get_top() + 0.1 * UP).set_stroke(col, 2, 0.7)
                self.play(Indicate(f[idx], color=col, scale_factor=1.2), FadeIn(l, shift=0.2 * UP), Create(ln), run_time=0.7)
                lg.add(ln)
                lg.remove(l); lg.add(l)
        self.f = f
        self.flabs = lg

        with self.say("c6_08"):
            self.play(FadeOut(self.flabs), f.animate.scale(0.55).to_edge(UP, buff=0.5), FadeOut(ttl), run_time=0.8)
            sub = MathTex(r"A", "=", r"1000", r"\times", r"1.08", r"^{30}", font_size=96).shift(0.9 * UP)
            sub[0].set_color(GOLD); sub[2].set_color(BLUE); sub[4].set_color(ORANGE); sub[5].set_color(GOLD_LIGHT)
            self.play(TransformMatchingTex(f.copy(), sub), run_time=1.4)
            self.cue("answer")
            res = Money(0, 90, GOLD).next_to(sub, DOWN, buff=0.7)
            approx = T("≈", 80, GOLD, weight=BOLD).next_to(res, LEFT, buff=0.3)
            self.add(res)
            self.play(FadeIn(approx), res.to(10063), run_time=1.8, rate_func=rate_functions.ease_out_cubic)
            hal = glow(res, GOLD, 2.5, 12, 0.25)
            self.add(hal)
            self.bring_to_back(hal)
            self.play(FadeIn(hal), run_time=0.4)
            self.cue("three")
            cmpx = VGroup(T("vs  $3,400 simple", 30, BLUE), T("≈ 3×", 44, GOLD_LIGHT, weight=BOLD)).arrange(RIGHT, buff=0.5).next_to(res, DOWN, buff=0.5)
            self.play(FadeIn(cmpx, shift=0.2 * UP), run_time=0.8)
        self.res = VGroup(f, sub, res, approx, hal, cmpx)

    def the_curves(self):
        ch = Chart([0, 30, 5], [0, 11000, 2000], 9.4, 5.0, x_title="Years", y_labels=[0, 2000, 4000, 6000, 8000, 10000]).shift(0.4 * DOWN + 0.4 * RIGHT)
        sl = ch.line(simple, [0, 30], BLUE, 5)
        cl = ch.line(compound, [0, 30], GOLD, 6)
        with self.say("c6_09"):
            self.play(FadeOut(self.res), run_time=0.6)
            self.play(FadeIn(ch), run_time=0.6)
            self.camera.frame.save_state()
            self.play(self.cam_anim(ch.c2p(5, 1700), 6.5), run_time=1.2)
            self.play_to("Simple", Create(sl), offset=1.2, rate_func=linear)
            self.play_to("identical", Create(cl), offset=0.4, rate_func=linear)
            self.cue("dismiss")
            self.play(Indicate(VGroup(sl, cl), color=WHITE_, scale_factor=1.0), run_time=0.8)
            self.cue("bends")
            self.play(Restore(self.camera.frame), run_time=1.6)
            lbl_s = T("Simple · $3,400", 24, BLUE, weight=SEMIBOLD).next_to(ch.c2p(30, 3400), UP, buff=0.15).shift(0.6 * LEFT)
            lbl_c = T("Compound · $10,063", 24, GOLD, weight=SEMIBOLD).next_to(ch.c2p(30, 10063), LEFT, buff=0.2)
            self.play(FadeIn(lbl_s), FadeIn(lbl_c), run_time=0.6)
        with self.say("c6_10"):
            self.cue("first")
            r1 = Polygon(ch.c2p(0, 0), ch.c2p(10, 0), ch.c2p(10, 11000), ch.c2p(0, 11000)).set_fill(BLUE, 0.12).set_stroke(width=0)
            r2 = Polygon(ch.c2p(20, 0), ch.c2p(30, 0), ch.c2p(30, 11000), ch.c2p(20, 11000)).set_fill(GOLD, 0.12).set_stroke(width=0)
            b1 = DoubleArrow(ch.c2p(10.3, 1000), ch.c2p(10.3, 2159), buff=0, color=GOLD_LIGHT, stroke_width=4, tip_length=0.15)
            t1 = T("+$1,159", 26, GOLD_LIGHT, weight=BOLD).next_to(ch.c2p(5, 2600), UP, buff=0.1)
            self.play(FadeIn(r1), GrowFromCenter(b1), FadeIn(t1), run_time=0.9)
            self.cue("last")
            b2 = DoubleArrow(ch.c2p(29.5, 4661), ch.c2p(29.5, 10063), buff=0, color=GOLD_LIGHT, stroke_width=5, tip_length=0.2)
            t2 = T("+$5,402", 34, GOLD_LIGHT, weight=BOLD).next_to(ch.c2p(25, 4800), UP, buff=0.1)
            self.sfx("rise", -8)
            self.play(FadeIn(r2), GrowFromCenter(b2), FadeIn(t2, scale=1.2), run_time=1.0)
            self.cue("time")
            tt = T("The difference is time.", 34, WHITE_, weight=BOLD).next_to(ch.c2p(0.6, 9600), RIGHT, buff=0)
            self.play(FadeIn(tt, shift=0.2 * UP), run_time=0.7)
        self.dec = VGroup(r1, r2, b1, b2, t1, t2, tt)
        with self.say("c6_11"):
            self.play(FadeOut(self.dec), run_time=0.5)
            r72 = VGroup(T("Rule of 72", 30, GOLD, weight=BOLD), MathTex(r"72 \div 8 \approx 9 \text{ years}", font_size=50)).arrange(DOWN, buff=0.15)
            r72.move_to(ch.c2p(9, 8600))
            box = SurroundingRectangle(r72, buff=0.25, corner_radius=0.15).set_fill(PANEL, 0.95).set_stroke(GOLD, 2)
            self.play(FadeIn(box), FadeIn(r72[0]), run_time=0.6)
            self.play_to("eight", Write(r72[1]), offset=0.8)
            marks = VGroup()
            for k, (yr, lab) in enumerate([(0, "$1k"), (9, "$2k"), (18, "$4k"), (27, "$8k")]):
                d = Dot(ch.c2p(yr, compound(yr)), radius=0.1, color=GOLD_LIGHT)
                l = T(lab, 24, GOLD_LIGHT, weight=BOLD).next_to(d, UL if k else UP, buff=0.1)
                marks.add(VGroup(d, l))
            for m, (w, nn) in zip(marks, [("One", 1), ("Two", 3), ("Four", 1), ("Eight", 2)]):
                self.play_to(w, FadeIn(m, scale=1.5), nth=nn, offset=0.0)
                self.sfx("tick", -12)
        self.curves = VGroup(ch, sl, cl, lbl_s, lbl_c, box, r72, marks)

    def sam_riley(self):
        sam = fv_series(2000, 25, 10)
        riley = fv_series(2000, 35, 30)
        with self.say("c6_12"):
            self.play(FadeOut(self.curves), run_time=0.6)
            ages = list(range(25, 66, 5))
            axis = VGroup(Line(LEFT * 5.5, RIGHT * 5.5).set_stroke(GREY_, 2))
            for a in ages:
                x = -5.5 + 11 * (a - 25) / 40
                axis.add(T(str(a), 20, MUTED).move_to([x, -0.45, 0]))
            axis.shift(2.6 * DOWN)
            al = T("Age", 20, GREY_).next_to(axis, RIGHT, buff=0.2)
            self.play(Create(axis), FadeIn(al), run_time=0.7)

            def xa(a):
                return -5.5 + 11 * (a - 25) / 40
            ps = Person(GOLD, "Sam").scale(0.7).move_to([-6.3, 1.2, 0])
            pr = Person(BLUE, "Riley").scale(0.7).move_to([-6.3, -1.0, 0])
            ps.label.scale(1.2); pr.label.scale(1.2)
            self.play_to("Sam", FadeIn(ps, shift=0.3 * RIGHT), offset=0.0)
            sb = VGroup(*[Rectangle(width=11 / 40 - 0.03, height=0.5).set_fill(GOLD, 0.9).set_stroke(width=0).move_to([xa(a) + 11 / 80, 1.3, 0]) for a in range(25, 35)])
            self.play_to("ten", LaggedStart(*[GrowFromEdge(b, LEFT) for b in sb], lag_ratio=0.1), offset=0.3)
            self.cue("stops")
            stop = VGroup(Line([xa(35), 0.9, 0], [xa(35), 1.7, 0]).set_stroke(ORANGE, 4), T("stops", 20, ORANGE).move_to([xa(35) + 0.5, 0.75, 0]))
            self.play(FadeIn(stop), run_time=0.5)
            self.play_to("Riley", FadeIn(pr, shift=0.3 * RIGHT), offset=0.0)
            rb = VGroup(*[Rectangle(width=11 / 40 - 0.03, height=0.5).set_fill(BLUE, 0.9).set_stroke(width=0).move_to([xa(a) + 11 / 80, -0.9, 0]) for a in range(35, 65)])
            self.play_to("thirty", LaggedStart(*[GrowFromEdge(b, LEFT) for b in rb], lag_ratio=0.05), nth=2, offset=0.5)
        with self.say("c6_13"):
            ts = T("$20,000 contributed", 26, GOLD, weight=SEMIBOLD).next_to(sb, UP, buff=0.25).align_to(sb, LEFT)
            tr = T("$60,000 contributed", 26, BLUE, weight=SEMIBOLD).next_to(rb, UP, buff=0.25).align_to(rb, LEFT)
            self.play_to("twenty", FadeIn(ts), offset=0.3)
            self.play_to("sixty", FadeIn(tr), offset=0.3)
            self.cue("Three")
            x3 = T("3×", 40, BLUE, weight=BOLD).next_to(tr, RIGHT, buff=0.3)
            self.play(FadeIn(x3, scale=1.4), run_time=0.5)
            self.cue("who")
            q = T("Who has more at 65?", 38, WHITE_, weight=BOLD).to_edge(UP, buff=0.4)
            self.play(FadeIn(q, shift=0.2 * DOWN), run_time=0.6)
        self.sr1 = VGroup(axis, al, sb, rb, stop, ts, tr, x3, ps, pr)
        with self.say("c6_14"):
            self.play(FadeOut(self.sr1), q.animate.set_opacity(0.4), run_time=0.6)
            ch = Chart([25, 65, 5], [0, 300000, 50000], 9.4, 4.6, x_title="Age", y_labels=[0, 100000, 200000, 300000], x_labels=list(range(25, 66, 10))).shift(0.5 * DOWN + 0.3 * RIGHT)
            ages = list(range(25, 66))
            ls = VMobject().set_points_smoothly([ch.c2p(a, sam[a]) for a in ages]).set_stroke(GOLD, 6)
            lr = VMobject().set_points_smoothly([ch.c2p(a, riley[a]) for a in ages]).set_stroke(BLUE, 6)
            self.play(FadeIn(ch), run_time=0.5)
            self.play(Create(ls), Create(lr), run_time=2.4, rate_func=linear)
            ms = Money(0, 40, GOLD).move_to(ch.c2p(34, 270000), aligned_edge=LEFT)
            mr = Money(0, 40, BLUE).move_to(ch.c2p(34, 220000), aligned_edge=LEFT)
            ms.shift(1.3 * RIGHT); mr.shift(1.3 * RIGHT)
            ns = T("Sam", 26, GOLD, weight=BOLD).next_to(ms, LEFT, buff=0.25)
            nr = T("Riley", 26, BLUE, weight=BOLD).next_to(mr, LEFT, buff=0.25)
            self.add(ms, mr)
            self.play(ms.to(291547), mr.to(226566), FadeIn(ns), FadeIn(nr), run_time=1.6)
            self.sfx("hit", -6)
            crown = icon_crown().scale(0.35).next_to(ns, UP, buff=0.1)
            self.play(FadeIn(crown, shift=0.2 * DOWN), run_time=0.5)
            self.cue("third")
            note = T("⅓ of the money · 10 more years of compounding", 24, GOLD_LIGHT).to_edge(UP, buff=0.4)
            self.play(FadeOut(q), FadeIn(note), run_time=0.6)
            disc = T("Hypothetical 8% annual return, end-of-year contributions. Illustrative only.", 16, GREY_).to_edge(DOWN, buff=0.2)
            self.play(FadeIn(disc), run_time=0.4)
        self.sr2 = VGroup(ch, ls, lr, ms, mr, ns, nr, crown, note, disc)

    def patience(self):
        with self.say("c6_15"):
            self.play(FadeOut(self.sr2), run_time=0.6)
            ax = Axes(x_range=[0, 30, 5], y_range=[0, 11000, 2000], x_length=10, y_length=4.8, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False)).shift(0.4 * DOWN)
            c = ax.plot(compound, x_range=[0, 30], color=GOLD, stroke_width=6)
            self.play(Create(ax), Create(c), run_time=1.4)
            self.cue("end")
            e = SurroundingRectangle(VGroup(Dot(ax.c2p(22, 5000)), Dot(ax.c2p(30, 10500))), buff=0.2, corner_radius=0.15).set_stroke(GOLD, 3)
            el = T("rewards: at the end", 26, GOLD, weight=SEMIBOLD).next_to(e, UP, buff=0.15)
            self.play(Create(e), FadeIn(el), run_time=0.8)
            self.cue("discipline")
            b = SurroundingRectangle(VGroup(Dot(ax.c2p(0, 800)), Dot(ax.c2p(9, 2300))), buff=0.2, corner_radius=0.15).set_stroke(BLUE, 3)
            bl = T("discipline: at the beginning", 26, BLUE, weight=SEMIBOLD).next_to(b, UP, buff=0.15)
            self.play(Create(b), FadeIn(bl), run_time=0.8)
            self.cue("tiny")
            self.play(Indicate(bl, color=MUTED), run_time=0.8)
        self.pt = VGroup(ax, c, e, el, b, bl)
        with self.say("c6_16"):
            self.play(FadeOut(VGroup(e, el, b, bl)), run_time=0.5)
            ghost = DashedVMobject(c.copy(), num_dashes=60).set_stroke(GOLD, 3, 0.5)
            self.add(ghost)
            self.remove(c)
            # interrupted path: invested 0-12, panic sell at 12 (after a drop), cash 12-17, reinvest
            v12 = compound(12) * 0.75

            def interrupted(x):
                if x <= 11:
                    return compound(x)
                if x <= 12:
                    return compound(11) + (v12 - compound(11)) * (x - 11)
                if x <= 17:
                    return v12
                return v12 * (1 + R) ** (x - 17)
            ip = ax.plot(interrupted, x_range=[0, 30, 0.1], color=ORANGE, stroke_width=6)
            self.play_to("abandons", Create(ip), offset=1.5, rate_func=linear)
            pan = tag("sold in a downturn", ORANGE, 22).next_to(ax.c2p(12, v12), DOWN, buff=0.3)
            cash = tag("sitting out", MUTED, 22).next_to(ax.c2p(14.5, v12), UP, buff=0.5)
            self.play(FadeIn(pan), FadeIn(cash), run_time=0.6)
            gap = DoubleArrow(ax.c2p(30.3, interrupted(30)), ax.c2p(30.3, compound(30)), buff=0, color=WHITE_, stroke_width=4, tip_length=0.18)
            gl = T("growth\nlost", 22, WHITE_, line_spacing=0.8).next_to(gap, RIGHT, buff=0.1)
            self.play(GrowFromCenter(gap), FadeIn(gl), run_time=0.7)
            sch = T("schematic", 16, GREY_).next_to(ax, DOWN, buff=0.15)
            self.play(FadeIn(sch), run_time=0.3)
            self.cue("brilliant")
            msg = T("It doesn't need you to be brilliant.", 30, WHITE_, weight=SEMIBOLD).to_edge(UP, buff=0.35)
            self.play(FadeIn(msg), run_time=0.6)
            self.cue("interrupt")
            msg2 = T("It needs you not to interrupt it.", 30, GOLD, weight=BOLD).next_to(msg, DOWN, buff=0.15)
            self.play(FadeIn(msg2, shift=0.15 * UP), run_time=0.6)
        self.intr = VGroup(ax, ghost, ip, pan, cash, gap, gl, sch, msg, msg2)
        with self.say("c6_17"):
            self.play(FadeOut(self.intr), run_time=0.6)
            card = VGroup(RoundedRectangle(width=3.4, height=2.1, corner_radius=0.2).set_fill(ORANGE, 1).set_stroke(width=0),
                          Rectangle(width=3.4, height=0.35).set_fill(DEEP, 1).set_stroke(width=0),
                          RoundedRectangle(width=0.6, height=0.45, corner_radius=0.06).set_fill(GOLD_LIGHT, 1).set_stroke(width=0))
            card[1].move_to(card[0]).shift(0.45 * UP)
            card[2].move_to(card[0]).shift(LEFT * 1.0 + 0.25 * DOWN)
            card.move_to(LEFT * 4.2 + 0.3 * UP)
            apr = T("20% interest", 28, ORANGE, weight=BOLD).next_to(card, DOWN, buff=0.3)
            self.play_to("Credit", FadeIn(card, shift=0.3 * RIGHT), FadeIn(apr), offset=0.0)
            ax = Axes(x_range=[0, 5, 1], y_range=[0, 13000, 4000], x_length=6.0, y_length=4.0, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False)).shift(RIGHT * 2.4 + 0.2 * DOWN)
            dl = ax.plot(lambda t: 5000 * 1.2 ** t, x_range=[0, 5], color=ORANGE, stroke_width=6)
            s0 = T("$5,000 unpaid", 22, MUTED).next_to(ax.c2p(0, 5000), DR, buff=0.15)
            yl = T("5 years", 20, MUTED).next_to(ax.c2p(5, 0), DOWN, buff=0.15)
            self.play(Create(ax), FadeIn(s0), FadeIn(yl), run_time=0.7)
            self.play_to("relentlessly", Create(dl), offset=0.2)
            ev = T("≈ $12,442", 34, ORANGE, weight=BOLD).next_to(ax.c2p(5, 12442), LEFT, buff=0.2)
            nb = T("hypothetical: no payments, compounded yearly", 16, GREY_).next_to(ax, DOWN, buff=0.5)
            self.play(FadeIn(ev, scale=1.2), FadeIn(nb), run_time=0.6)
            self.cue("bury")
            bury = H("The same curve can bury it.", 40, ORANGE).to_edge(UP, buff=0.5)
            self.play(FadeIn(bury, shift=0.2 * DOWN), run_time=0.7)
        with self.say("c6_18"):
            self.clear_all(run_time=0.7)
            hg = icon_hourglass().scale(0.9)
            self.play(FadeIn(hg), run_time=0.6)
            self.cue("surrounds")
            rng = np.random.default_rng(1)
            people = VGroup(*[Person(rng.choice([BLUE, MUTED, GOLD, ORANGE, JORDAN_C]), mood="smile").scale(0.38).move_to(
                2.6 * np.array([np.cos(a), 0.8 * np.sin(a), 0])) for a in np.linspace(0, TAU, 9, endpoint=False)])
            links = VGroup(*[Line(hg.get_center(), p.get_center()).set_stroke(GREY_, 1.5, 0.5) for p in people])
            self.play(LaggedStart(*[AnimationGroup(Create(l), FadeIn(p, scale=0.6)) for l, p in zip(links, people)], lag_ratio=0.08), run_time=1.4)
            self.play(Rotate(VGroup(links, people), 0.3, about_point=ORIGIN), run_time=1.2)
