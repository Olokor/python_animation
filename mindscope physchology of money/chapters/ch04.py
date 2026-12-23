import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *


def option_card(letter, color, width=5.4, height=3.6):
    p = Panel(width, height)
    badge = VGroup(Circle(0.32).set_fill(color, 1).set_stroke(width=0), T(letter, 30, DEEP, weight=BOLD))
    badge[1].move_to(badge[0])
    badge.move_to(p.box.get_corner(UL) + RIGHT * 0.55 + DOWN * 0.55)
    p.add(badge)
    return p


def sure_bar(text, color, w=3.6):
    b = RoundedRectangle(width=w, height=0.9, corner_radius=0.14).set_fill(color, 0.9).set_stroke(width=0)
    t = T(text, 34, DEEP, weight=BOLD).move_to(b)
    sub = T("guaranteed", 22, MUTED).next_to(b, DOWN, buff=0.2)
    return VGroup(b, t, sub)


def tree(top_text, bot_text, color, scale=1.0):
    root = Dot(radius=0.09, color=WHITE_)
    c = coin(0.3).move_to(root)
    up = Line(ORIGIN, RIGHT * 1.6 + UP * 0.8).set_stroke(GREY_, 3)
    dn = Line(ORIGIN, RIGHT * 1.6 + DOWN * 0.8).set_stroke(GREY_, 3)
    t1 = VGroup(T("50%", 20, MUTED), T(top_text, 30, color, weight=BOLD)).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(up.get_end(), RIGHT, buff=0.15)
    t2 = VGroup(T("50%", 20, MUTED), T(bot_text, 30, MUTED, weight=BOLD)).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(dn.get_end(), RIGHT, buff=0.15)
    return VGroup(up, dn, c, t1, t2).scale(scale)


class Ch04(DocScene):
    CHAPTER = "ch04"

    def construct(self):
        self.chapter_card(4, "Why We Fear Losing Money")
        self.experiment()
        self.loss_aversion()
        self.investing()
        self.sunk_cost()
        self.end_chapter()

    def experiment(self):
        with self.say("c4_01"):
            k = kicker("A quick experiment", 24).to_edge(UP, buff=0.5)
            self.play(FadeIn(k, shift=0.2 * DOWN), run_time=0.6)
            self.cue("handed")
            start = VGroup(T("You start with", 26, MUTED), T("$1,000", 44, GOLD, weight=BOLD)).arrange(RIGHT, buff=0.3).next_to(k, DOWN, buff=0.35)
            self.play(FadeIn(start, shift=0.2 * DOWN), run_time=0.7)
            ca = option_card("A", GOLD).move_to(LEFT * 3.1 + 0.9 * DOWN)
            cb = option_card("B", BLUE).move_to(RIGHT * 3.1 + 0.9 * DOWN)
            sa = sure_bar("+ $500", GOLD).move_to(ca.inner_center())
            tb = tree("+ $1,000", "+ $0", GOLD).move_to(cb.inner_center()).shift(0.2 * RIGHT)
            self.play_to("A", FadeIn(ca, shift=0.3 * UP), offset=0.0)
            self.play_to("five", FadeIn(sa, shift=0.2 * UP), offset=0.5)
            self.play_to("B", FadeIn(cb, shift=0.3 * UP), offset=0.0)
            self.cue("flip")
            self.play(Create(tb[0]), Create(tb[1]), FadeIn(tb[2], scale=0.6), run_time=0.7)
            self.play(Rotate(tb[2], PI, axis=UP), run_time=0.5)
            self.play_to("Heads", FadeIn(tb[3], shift=0.15 * RIGHT), offset=0.5)
            self.play_to("Tails", FadeIn(tb[4], shift=0.15 * RIGHT), offset=0.5)
        self.gain_frame = VGroup(start, ca, cb, sa, tb)
        with self.say("c4_02"):
            q = T("Which one do you pick?", 40, WHITE_, weight=BOLD).to_edge(DOWN, buff=0.4)
            ring = Circle(0.35).set_stroke(GOLD, 5).next_to(q, RIGHT, buff=0.4)
            self.play(FadeIn(q, shift=0.2 * UP), Create(ring), run_time=0.8)
            self.play(Uncreate(ring), run_time=max(0.8, self.time_left() + 1.2), rate_func=linear)
        with self.say("c4_03"):
            self.play(FadeOut(q), run_time=0.4)
            ev = VGroup(T("Expected value of B", 24, MUTED),
                        T("½ × $1,000  +  ½ × $0  =  $500", 34, WHITE_, weight=SEMIBOLD)).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
            self.play_to("value", FadeIn(ev[0]), offset=0.0)
            self.play_to("average", Write(ev[1]), offset=0.0)
            self.cue("Exactly")
            eqs = T("= A", 34, GOLD, weight=BOLD).next_to(ev[1], RIGHT, buff=0.3)
            self.play(FadeIn(eqs, scale=1.3), run_time=0.5)
            self.cue("sure")
            hal = SurroundingRectangle(ca, buff=0.08, corner_radius=0.2).set_stroke(GOLD, 5)
            most = pill("Most people", GOLD, 22).next_to(ca, UP, buff=0.15).align_to(ca, RIGHT)
            self.play(Create(hal), FadeIn(most, shift=0.15 * DOWN), cb.animate.set_opacity(0.35), tb.animate.set_opacity(0.35), run_time=0.8)
            self.cue("safe")
            safe = tag("When gains are on the table → play it safe", GOLD, 24).move_to(ev)
            self.play(FadeOut(VGroup(ev, eqs)), run_time=0.3)
            self.play(FadeIn(safe, shift=0.2 * UP), run_time=0.5)
        self.gain_frame.add(hal, most, safe)

        with self.say("c4_04"):
            self.play(self.gain_frame.animate.scale(0.42).to_corner(UL, buff=0.35).shift(0.6 * DOWN), k.animate.set_opacity(0), run_time=1.0)
            gl = T("Version 1 · gains", 18, GOLD).next_to(self.gain_frame, UP, buff=0.1)
            self.play(FadeIn(gl), run_time=0.3)
            self.cue("two")
            start2 = VGroup(T("You start with", 26, MUTED), T("$2,000", 44, ORANGE, weight=BOLD)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 2.2 + 2.7 * UP)
            self.play(FadeIn(start2, shift=0.2 * DOWN), run_time=0.7)
            ca2 = option_card("A", ORANGE, 4.4, 3.4)
            cb2 = option_card("B", BLUE, 4.4, 3.4)
            VGroup(ca2, cb2).arrange(RIGHT, buff=0.25).move_to(RIGHT * 2.1 + 0.8 * DOWN)
            sa2 = sure_bar("− $500", ORANGE, 3.0).move_to(ca2.inner_center())
            tb2 = tree("− $1,000", "− $0", ORANGE, 0.88).move_to(cb2.inner_center()).shift(0.15 * RIGHT)
            self.play_to("A", FadeIn(ca2, shift=0.3 * UP), offset=0.0)
            self.play_to("lose", FadeIn(sa2, shift=0.2 * UP), offset=0.4)
            self.play_to("B", FadeIn(cb2, shift=0.3 * UP), offset=0.0)
            self.play(Create(tb2[0]), Create(tb2[1]), FadeIn(tb2[2]), run_time=0.6)
            self.play_to("Heads", FadeIn(tb2[3], shift=0.15 * RIGHT), offset=0.5)
            self.play_to("Tails", FadeIn(tb2[4], shift=0.15 * RIGHT), offset=0.5)
        self.loss_frame = VGroup(start2, ca2, cb2, sa2, tb2)

        with self.say("c4_05"):
            self.play(FadeOut(VGroup(self.gain_frame, gl, self.loss_frame)), run_time=0.7)
            hdr = VGroup(T("", 10), T("Gain version", 28, GOLD, weight=SEMIBOLD), T("Loss version", 28, ORANGE, weight=SEMIBOLD))
            rows = [
                ("Take the sure thing", "$1,000 + $500", "$2,000 − $500", "$1,500", "$1,500"),
                ("Take the gamble", "$2,000 or $1,000", "$1,000 or $2,000", None, None),
            ]
            tbl = VGroup()
            colx = [-4.6, 0.3, 4.7]
            for i, h in enumerate(hdr):
                h.move_to([colx[i], 2.4, 0])
            tbl.add(hdr)
            r1 = VGroup(T("Sure option", 30, WHITE_, weight=SEMIBOLD).move_to([colx[0], 1.0, 0]),
                        VGroup(T("$1,000 + $500", 24, MUTED), T("$1,500", 44, WHITE_, weight=BOLD)).arrange(DOWN, buff=0.12).move_to([colx[1], 1.0, 0]),
                        VGroup(T("$2,000 − $500", 24, MUTED), T("$1,500", 44, WHITE_, weight=BOLD)).arrange(DOWN, buff=0.12).move_to([colx[2], 1.0, 0]))
            r2 = VGroup(T("Gamble", 30, WHITE_, weight=SEMIBOLD).move_to([colx[0], -1.2, 0]),
                        VGroup(T("50 / 50", 24, MUTED), T("$2,000 or $1,000", 30, WHITE_, weight=BOLD)).arrange(DOWN, buff=0.12).move_to([colx[1], -1.2, 0]),
                        VGroup(T("50 / 50", 24, MUTED), T("$1,000 or $2,000", 30, WHITE_, weight=BOLD)).arrange(DOWN, buff=0.12).move_to([colx[2], -1.2, 0]))
            sep = VGroup(Line([-6, 1.9, 0], [6.3, 1.9, 0]), Line([-6, -0.1, 0], [6.3, -0.1, 0])).set_stroke(PANEL_EDGE, 1.5)
            self.play(FadeIn(hdr), Create(sep), run_time=0.7)
            self.play_to("sure", FadeIn(r1[0]), offset=0.0)
            self.play_to("fifteen", FadeIn(r1[1], shift=0.2 * UP), FadeIn(r1[2], shift=0.2 * UP), offset=0.0)
            self.play_to("gamble", FadeIn(r2[0]), offset=0.0)
            self.play_to("thousand", FadeIn(r2[1], shift=0.2 * UP), FadeIn(r2[2], shift=0.2 * UP), nth=2, offset=0.0)
            self.cue("identical")
            eqs = VGroup(*[T("=", 54, GOLD, weight=BOLD).move_to([(colx[1] + colx[2]) / 2 + 0.05, y, 0]) for y in (0.85, -1.3)])
            self.sfx("hit", -8)
            self.play(LaggedStart(*[FadeIn(e, scale=1.6) for e in eqs], lag_ratio=0.3), run_time=0.8)
            self.cue("words")
            w = H("Only the words changed.", 46, GOLD).to_edge(DOWN, buff=0.5)
            self.play(FadeIn(w, shift=0.2 * UP), run_time=0.7)
        self.table = VGroup(hdr, sep, r1, r2, eqs, w)

        with self.say("c4_06"):
            self.play(FadeOut(self.table), run_time=0.6)
            # loss-frame preference: gamble
            bars = VGroup()
            for lab, h1, h2, x in [("Gain frame", 2.6, 0.9, -3.0), ("Loss frame", 1.0, 2.5, 3.0)]:
                b1 = bar(h1, 1.0, GOLD).move_to([x - 0.65, -1.8, 0], aligned_edge=DOWN)
                b2 = bar(h2, 1.0, BLUE).move_to([x + 0.65, -1.8, 0], aligned_edge=DOWN)
                l1 = T("Sure", 22, MUTED).next_to(b1, DOWN, buff=0.15)
                l2 = T("Gamble", 22, MUTED).next_to(b2, DOWN, buff=0.15)
                tt = T(lab, 28, WHITE_, weight=SEMIBOLD).move_to([x, 1.6, 0])
                bars.add(VGroup(b1, b2, l1, l2, tt))
            base = Line([-5.5, -1.8, 0], [5.5, -1.8, 0]).set_stroke(GREY_, 2)
            sch = T("which option most people chose (schematic)", 20, GREY_).next_to(base, DOWN, buff=0.6)
            self.play(Create(base), FadeIn(bars[0][4]), FadeIn(bars[1][4]), FadeIn(sch), run_time=0.7)
            self.play(GrowFromEdge(bars[0][0], DOWN), GrowFromEdge(bars[0][1], DOWN), FadeIn(bars[0][2:4]), run_time=0.8)
            self.play_to("gamble", GrowFromEdge(bars[1][0], DOWN), GrowFromEdge(bars[1][1], DOWN), FadeIn(bars[1][2:4]), offset=0.3)
            self.cue("Kahneman")
            paper = VGroup(RoundedRectangle(width=4.3, height=1.6, corner_radius=0.1).set_fill(WHITE_, 0.96).set_stroke(width=0),
                           T("Prospect Theory: An Analysis\nof Decision under Risk", 22, DEEP, font=SERIF, weight=BOLD, line_spacing=0.8),
                           T("Kahneman & Tversky · Econometrica · 1979", 16, GREY_))
            paper[1].move_to(paper[0]).shift(0.18 * UP)
            paper[2].next_to(paper[1], DOWN, buff=0.15)
            paper.move_to(2.9 * UP)
            self.play(FadeIn(paper, shift=0.3 * DOWN), run_time=0.8)
        self.pt = VGroup(bars, base, sch, paper)

        with self.say("c4_07"):
            self.play(FadeOut(self.pt), run_time=0.6)
            ttl = H("The framing effect", 60, WHITE_).to_edge(UP, buff=0.8)
            pic = VGroup(cash_bundle("$1,500", 1.8))
            f1 = VGroup(Rectangle(width=3.6, height=3.0).set_stroke(GOLD, 10), pic.copy()).move_to(LEFT * 3.2 + 0.6 * DOWN)
            f2 = VGroup(Rectangle(width=3.6, height=3.0).set_stroke(ORANGE, 10), pic.copy()).move_to(RIGHT * 3.2 + 0.6 * DOWN)
            l1 = T("described as a gain", 26, GOLD).next_to(f1, DOWN, buff=0.3)
            l2 = T("described as a loss", 26, ORANGE).next_to(f2, DOWN, buff=0.3)
            self.play(FadeIn(ttl, shift=0.2 * DOWN), run_time=0.7)
            self.play_to("gain", FadeIn(f1, scale=0.9), FadeIn(l1), offset=0.2)
            self.play_to("loss", FadeIn(f2, scale=0.9), FadeIn(l2), offset=0.2)
            self.cue("opposite")
            ar = DoubleArrow(f1.get_right(), f2.get_left(), color=WHITE_, buff=0.2)
            self.play(GrowFromCenter(ar), run_time=0.6)

    def loss_aversion(self):
        with self.say("c4_08"):
            self.clear_all(run_time=0.6)
            ttl = H("Loss aversion", 56, ORANGE).to_edge(UP, buff=0.7)
            self.play(FadeIn(ttl, shift=0.2 * DOWN), run_time=0.6)
            pivot = Triangle(fill_opacity=1, color=GREY_).scale(0.3).shift(1.3 * DOWN)
            beam = VGroup(Line(LEFT * 3.4, RIGHT * 3.4).set_stroke(MUTED, 6))
            beam.next_to(pivot, UP, buff=0)
            pl = VGroup(Line(ORIGIN, DOWN * 1.0).set_stroke(GREY_, 2), RoundedRectangle(width=2.4, height=0.18, corner_radius=0.09).set_fill(GREY_, 1).set_stroke(width=0).shift(DOWN * 1.05))
            pr = pl.copy()
            pl.move_to(beam.get_left(), aligned_edge=UP)
            pr.move_to(beam.get_right(), aligned_edge=UP)
            scl = VGroup(beam, pl, pr)
            loss_w = VGroup(RoundedRectangle(width=1.8, height=1.0, corner_radius=0.12).set_fill(ORANGE, 1).set_stroke(width=0), T("− $500", 30, WHITE_, weight=BOLD))
            loss_w[1].move_to(loss_w[0])
            gain_w = VGroup(RoundedRectangle(width=1.8, height=1.0, corner_radius=0.12).set_fill(GOLD, 1).set_stroke(width=0), T("+ $500", 30, DEEP, weight=BOLD))
            gain_w[1].move_to(gain_w[0])
            loss_w.next_to(pl[1], UP, buff=0)
            gain_w.next_to(pr[1], UP, buff=0)
            self.play(FadeIn(pivot), FadeIn(scl), run_time=0.7)
            self.play_to("hurt", FadeIn(loss_w, shift=0.3 * DOWN), FadeIn(gain_w, shift=0.3 * DOWN), offset=0.0)
            tilt = VGroup(scl, loss_w, gain_w)
            self.play(Rotate(beam, 0.28, about_point=beam.get_center()),
                      VGroup(pl, loss_w).animate.shift(DOWN * 0.9), VGroup(pr, gain_w).animate.shift(UP * 0.9), run_time=1.2)
            self.cue("twice")
            two = H("≈ 2×", 80, ORANGE).move_to(RIGHT * 4.4 + 1.5 * UP)
            note = T("Tversky & Kahneman (1992) estimated losses weigh ≈ 2.25× gains", 20, MUTED).next_to(ttl, DOWN, buff=0.2)
            self.play(FadeIn(two, scale=1.4), FadeIn(note), run_time=0.8)
            self.cue("Losing")
            big_gain = VGroup(RoundedRectangle(width=1.8, height=1.0, corner_radius=0.12).set_fill(GOLD, 1).set_stroke(width=0), T("+ $1,000", 28, DEEP, weight=BOLD))
            big_gain[1].move_to(big_gain[0])
            big_gain.move_to(gain_w)
            self.play(Transform(gain_w, big_gain), run_time=0.6)
            self.play(Rotate(beam, -0.28, about_point=beam.get_center()),
                      VGroup(pl, loss_w).animate.shift(UP * 0.9), VGroup(pr, gain_w).animate.shift(DOWN * 0.9), run_time=1.2)
            bal = T("feels about even", 26, WHITE_).next_to(pivot, DOWN, buff=0.35)
            self.play(FadeIn(bal), run_time=0.5)
        self.la = VGroup(ttl, pivot, scl, loss_w, gain_w, two, note, bal)

        with self.say("c4_09"):
            self.play(FadeOut(self.la), run_time=0.6)
            ax = Axes(x_range=[-4, 4, 1], y_range=[-5, 3, 1], x_length=9, y_length=5.8, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False)).shift(0.2 * DOWN)
            xl = VGroup(T("Losses", 24, ORANGE).next_to(ax.c2p(-4, 0), DOWN, buff=0.2), T("Gains", 24, GOLD).next_to(ax.c2p(4, 0), DOWN, buff=0.2))
            yl = VGroup(T("Feels good", 22, MUTED).next_to(ax.c2p(0, 3), RIGHT, buff=0.15), T("Feels bad", 22, MUTED).next_to(ax.c2p(0, -5), RIGHT, buff=0.15))
            vg = ax.plot(lambda x: x ** 0.88 * 0.75, x_range=[0, 4], color=GOLD, stroke_width=6)
            vl = ax.plot(lambda x: -2.25 * 0.75 * (-x) ** 0.88, x_range=[-2.5, 0], color=ORANGE, stroke_width=6)
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=1.0)
            self.play_to("gently", Create(vg), offset=0.3)
            self.play_to("steeply", Create(vl), offset=0.3)
            self.cue("tilt")
            d1 = Dot(ax.c2p(2, 2 ** 0.88 * 0.75), color=GOLD_LIGHT, radius=0.1)
            d2 = Dot(ax.c2p(-2, -2.25 * 0.75 * 2 ** 0.88), color=ORANGE, radius=0.1)
            g1 = DashedLine(ax.c2p(2, 0), d1.get_center()).set_stroke(GOLD, 2)
            g2 = DashedLine(ax.c2p(-2, 0), d2.get_center()).set_stroke(ORANGE, 2)
            t1 = T("+$500", 22, GOLD).next_to(ax.c2p(2, 0), DOWN, buff=0.15)
            t2 = T("−$500", 22, ORANGE).next_to(ax.c2p(-2, 0), UP, buff=0.15)
            self.play(Create(g1), Create(g2), FadeIn(d1), FadeIn(d2), FadeIn(t1), FadeIn(t2), run_time=1.0)
            src = T("Prospect theory value function (illustrative shape)", 18, GREY_).to_edge(DOWN, buff=0.25)
            self.play(FadeIn(src), run_time=0.4)
        self.vf = VGroup(ax, xl, yl, vg, vl, d1, d2, g1, g2, t1, t2, src)

    def stock_card(self, name, pct, up=True):
        col = GOLD if up else ORANGE
        p = Panel(4.6, 3.2)
        nm = T(name, 28, WHITE_, weight=SEMIBOLD).move_to(p.box.get_corner(UL) + RIGHT * 1.3 + DOWN * 0.45)
        pc = T(pct, 34, col, weight=BOLD).move_to(p.box.get_corner(UR) + LEFT * 1.0 + DOWN * 0.45)
        rng = np.random.default_rng(1 if up else 2)
        ys = np.cumsum(rng.normal(0.08 if up else -0.08, 0.12, 24))
        ys = (ys - ys.min()) / (ys.max() - ys.min()) * 1.5
        pts = [p.box.get_left() + RIGHT * (0.35 + 3.9 * i / 23) + DOWN * 0.9 + UP * y for i, y in enumerate(ys)]
        line = VMobject().set_points_smoothly(pts).set_stroke(col, 4)
        p.add(nm, pc, line)
        return p

    def investing(self):
        with self.say("c4_10"):
            self.play(FadeOut(self.vf), run_time=0.6)
            w = self.stock_card("Stock W", "+30%", True).move_to(LEFT * 3.0 + 0.3 * DOWN)
            l = self.stock_card("Stock L", "−30%", False).move_to(RIGHT * 3.0 + 0.3 * DOWN)
            self.play_to("thirty", FadeIn(w, shift=0.3 * UP), offset=0.2)
            self.play(Create(w[-1]), run_time=0.8)
            self.play_to("thirty", FadeIn(l, shift=0.3 * UP), nth=2, offset=0.2)
            self.play(Create(l[-1]), run_time=0.8)
            self.cue("cash")
            q = T("You need cash. Which do you sell?", 36, WHITE_, weight=BOLD).to_edge(UP, buff=0.7)
            self.play(FadeIn(q, shift=0.2 * DOWN), run_time=0.6)
        with self.say("c4_11"):
            self.cue("winner")
            sold = pill("SOLD", GOLD, 26).move_to(w.box.get_center()).rotate(0.12)
            self.sfx("click", -6)
            self.play(FadeIn(sold, scale=1.6), w.animate.set_opacity(0.55), run_time=0.6)
            self.cue("real")
            hold = tag("held · “it'll come back”", ORANGE, 22).next_to(l, DOWN, buff=0.25)
            self.play(FadeIn(hold), run_time=0.5)
            self.cue("disposition")
            de = H("The disposition effect", 48, GOLD).move_to(q)
            self.play(FadeOut(q), FadeIn(de, shift=0.2 * DOWN), run_time=0.7)
            self.cue("Shefrin")
            s1 = T("Shefrin & Statman (1985)", 22, MUTED).next_to(w, DOWN, buff=0.25)
            self.play(FadeIn(s1), run_time=0.4)
            self.cue("Odean")
            s2 = T("Odean (1998)", 22, MUTED).next_to(s1, DOWN, buff=0.12)
            self.play(FadeIn(s2), run_time=0.4)
            self.cue("outperform")
            ext_w = DashedVMobject(Line(w[-1].get_end(), w[-1].get_end() + RIGHT * 1.2 + UP * 0.5), num_dashes=8).set_stroke(GOLD_LIGHT, 4)
            ext_l = DashedVMobject(Line(l[-1].get_end(), l[-1].get_end() + RIGHT * 1.2 + DOWN * 0.1), num_dashes=8).set_stroke(ORANGE, 4)
            after = T("after the sale", 18, MUTED).next_to(ext_w, DOWN, buff=0.1)
            self.play(Create(ext_w), Create(ext_l), FadeIn(after), run_time=1.2)
        self.inv = VGroup(w, l, sold, hold, de, s1, s2, ext_w, ext_l, after)

    def sunk_cost(self):
        with self.say("c4_12"):
            self.play(FadeOut(self.inv), run_time=0.6)
            ttl = H("The sunk cost fallacy", 52, WHITE_).to_edge(UP, buff=0.6)
            self.play(FadeIn(ttl, shift=0.2 * DOWN), run_time=0.6)
            self.cue("1985")
            # theatre
            stage = Rectangle(width=6.5, height=2.6).set_fill(DEEP, 1).set_stroke(GOLD_DARK, 3).shift(0.6 * UP)
            cl = Polygon(stage.get_corner(UL), stage.get_corner(UL) + RIGHT * 1.6, stage.get_corner(DL) + RIGHT * 0.6, stage.get_corner(DL)).set_fill("#7A2A2A", 1).set_stroke(width=0)
            cr = Polygon(stage.get_corner(UR), stage.get_corner(UR) + LEFT * 1.6, stage.get_corner(DR) + LEFT * 0.6, stage.get_corner(DR)).set_fill("#7A2A2A", 1).set_stroke(width=0)
            valance = Rectangle(width=6.5, height=0.35).set_fill("#5E1F1F", 1).set_stroke(width=0).move_to(stage.get_top() + 0.17 * DOWN)
            spot = glow(stage.get_center() + 0.2 * DOWN, GOLD_LIGHT, 1.2, 10, 0.3)
            th = VGroup(stage, spot, cl, cr, valance).scale(0.8).move_to(LEFT * 3.4 + 0.5 * UP)
            src = T("Arkes & Blumer (1985)", 20, MUTED).next_to(th, DOWN, buff=0.25)
            self.play(FadeIn(th, scale=0.95), FadeIn(src), run_time=1.0)
            self.cue("full")
            base = Line([1.4, -2.4, 0], [6.6, -2.4, 0]).set_stroke(GREY_, 2)
            b1 = bar(2.6, 1.1, GOLD).move_to([2.5, -2.4, 0], aligned_edge=DOWN)
            b2 = bar(1.8, 1.1, BLUE).move_to([5.4, -2.4, 0], aligned_edge=DOWN)
            l1 = T("Paid full price", 22, GOLD).next_to(b1, DOWN, buff=0.15)
            l2 = T("Got a discount", 22, BLUE).next_to(b2, DOWN, buff=0.15)
            yl = T("Shows attended (schematic)", 22, MUTED).move_to([4.0, 1.4, 0])
            self.play(Create(base), FadeIn(yl), run_time=0.5)
            self.play(GrowFromEdge(b1, DOWN), FadeIn(l1), run_time=0.8)
            self.play_to("discount", GrowFromEdge(b2, DOWN), FadeIn(l2), offset=0.3)
            self.cue("gone")
            gone = T("money already gone in both cases", 22, WHITE_).next_to(src, DOWN, buff=0.35)
            self.play(FadeIn(gone), run_time=0.6)
        self.sc = VGroup(ttl, th, src, base, b1, b2, l1, l2, yl, gone)

        with self.say("c4_13"):
            self.play(FadeOut(self.sc), run_time=0.6)
            pit = VGroup(Ellipse(width=6, height=1.3).set_fill(DEEP, 1).set_stroke(GREY_, 2)).shift(2.3 * DOWN)
            pit_t = T("sunk", 26, GREY_).move_to(pit)
            course = VGroup(RoundedRectangle(width=1.0, height=1.3, corner_radius=0.08).set_fill(BLUE_DEEP, 1).set_stroke(MUTED, 2), T("COURSE", 14, WHITE_, weight=BOLD))
            course[1].move_to(course[0])
            shop = VGroup(Rectangle(width=1.4, height=1.0).set_fill(NAVY_2, 1).set_stroke(MUTED, 2),
                          Polygon([-0.8, 0.5, 0], [0.8, 0.5, 0], [0.6, 0.85, 0], [-0.6, 0.85, 0]).set_fill(ORANGE, 1).set_stroke(width=0),
                          T("OPEN", 14, GOLD, weight=BOLD))
            shop[2].move_to(shop[0])
            car = icon_car(GREY_).scale(0.75)
            wrench = VGroup(Line(ORIGIN, UR * 0.4).set_stroke(MUTED, 6), Circle(0.1).set_stroke(MUTED, 4).move_to(UR * 0.45)).next_to(car, UP, buff=0.05)
            items = VGroup(course, shop, VGroup(car, wrench)).arrange(RIGHT, buff=2.0).shift(1.3 * UP)
            labs = VGroup(*[T(t, 24, MUTED).next_to(it, DOWN, buff=0.25) for t, it in zip(["the course", "the business", "the old car"], items)])
            self.play(FadeIn(pit), FadeIn(pit_t), run_time=0.5)
            for w, it, lb in zip(["course", "business", "car"], items, labs):
                self.play_to(w, FadeIn(it, shift=0.2 * DOWN), FadeIn(lb), offset=0.1)
                cs = VGroup(*[coin(0.13).move_to(it.get_bottom() + DOWN * 0.6) for _ in range(3)])
                self.play(LaggedStart(*[c.animate.move_to(pit.get_center() + RIGHT * np.random.uniform(-1.5, 1.5)).set_opacity(0) for c in cs], lag_ratio=0.2), run_time=0.8)
                self.remove(cs)
        self.sc2 = VGroup(pit, pit_t, items, labs)

        with self.say("c4_14"):
            self.play(FadeOut(self.sc2), run_time=0.6)
            ttl = T("The fear of uncertainty", 40, WHITE_, weight=BOLD).to_edge(UP, buff=0.6)
            self.play(FadeIn(ttl), run_time=0.5)
            self.cue("cash")
            pile = cash_bundle("$10,000", 2.4).move_to(LEFT * 3.6 + 0.2 * DOWN)
            self.play(FadeIn(pile, scale=0.9), run_time=0.7)
            self.cue("nothing")
            safe = T("doing nothing feels safe", 26, MUTED).next_to(pile, DOWN, buff=0.4)
            self.play(FadeIn(safe), run_time=0.5)
            self.cue("inflation")
            ch = Chart([0, 10, 2], [0, 10000, 2500], 5.2, 3.6, x_title="Years", y_fmt=lambda v: f"${v / 1000:.1f}k").move_to(RIGHT * 2.9 + 0.1 * DOWN)
            pp = ch.line(lambda t: 10000 / 1.03 ** t, [0, 10], ORANGE, 5)
            lt = T("What $10,000 can buy", 22, ORANGE).next_to(ch, UP, buff=0.1)
            self.play(FadeIn(ch), FadeIn(lt), run_time=0.6)
            self.play(Create(pp), pile.animate.scale(0.82), run_time=2.0)
            endv = T("≈ $7,440", 30, ORANGE, weight=BOLD).next_to(ch.c2p(10, 7441), UP, buff=0.15).shift(0.4 * LEFT)
            asm = T("at a hypothetical 3% annual inflation", 18, GREY_).next_to(ch, DOWN, buff=0.15)
            self.play(FadeIn(endv), FadeIn(asm), run_time=0.6)
            self.cue("decision")
            dd = H("Doing nothing is still a decision.", 40, GOLD).to_edge(DOWN, buff=0.4)
            self.play(FadeOut(asm), FadeOut(safe), FadeIn(dd, shift=0.2 * UP), run_time=0.7)
        with self.say("c4_15"):
            self.clear_all(run_time=0.7)
            lk = icon_lock(BLUE).scale(1.2).move_to(LEFT * 3.2)
            ice = glow(lk, "#9FC3E8", 1.6, 12, 0.25)
            fr = T("Fear freezes", 30, "#9FC3E8", weight=SEMIBOLD).next_to(lk, DOWN, buff=0.5)
            self.play_to("freeze", FadeIn(ice), FadeIn(lk), FadeIn(fr), offset=0.2)
            self.cue("opposite")
            arr = Arrow(DOWN * 0.8 + LEFT * 0.6, UP * 0.9 + RIGHT * 0.6, color=GOLD, stroke_width=10, buff=0).move_to(RIGHT * 3.2)
            hot = glow(arr, GOLD, 1.8, 12, 0.3)
            emb = Embers(30, 3, 3, GOLD, seed=4, speed=0.5, center=RIGHT * 3.2)
            self.add(emb)
            gr = T("…the opposite force", 30, GOLD, weight=SEMIBOLD).next_to(arr, DOWN, buff=0.5)
            self.play(FadeIn(hot), GrowArrow(arr), FadeIn(gr), FadeIn(emb), run_time=1.0)
            self.cue("opportunity")
            self.play(Indicate(arr, color=GOLD_LIGHT, scale_factor=1.15), lk.animate.set_opacity(0.4), run_time=1.0)
            self.wait(0.6)
            emb.clear_updaters()
