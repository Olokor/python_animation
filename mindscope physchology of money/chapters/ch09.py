import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *


def node(label, color, icon=None, r=0.62):
    c = Circle(r).set_fill(PANEL, 1).set_stroke(color, 3)
    g = VGroup(c)
    if icon is not None:
        g.add(icon.scale_to_fit_height(r * 0.95).move_to(c))
    t = T(label, 24, color, weight=SEMIBOLD).next_to(c, DOWN, buff=0.15)
    g.add(t)
    return g


def flow_dots(path, color, n=6, speed=0.35):
    dots = VGroup(*[Dot(radius=0.06, color=color) for _ in range(n)])
    dots.t = 0.0

    def upd(m, dt):
        m.t = (m.t + dt * speed) % 1.0
        for i, d in enumerate(m):
            d.move_to(path.point_from_proportion((m.t + i / n) % 1.0))
    dots.add_updater(upd)
    return dots


def icon_plane(color=MUTED):
    body = Polygon([-0.7, 0, 0], [0.6, 0.08, 0], [0.75, 0, 0], [0.6, -0.08, 0]).set_fill(color, 1).set_stroke(width=0)
    wing = Polygon([0.05, 0, 0], [-0.25, 0.5, 0], [-0.05, 0.5, 0], [0.25, 0, 0]).set_fill(color, 1).set_stroke(width=0)
    wing2 = wing.copy().flip(RIGHT)
    tail = Polygon([-0.6, 0, 0], [-0.75, 0.28, 0], [-0.62, 0.28, 0], [-0.45, 0.02, 0]).set_fill(color, 1).set_stroke(width=0)
    return VGroup(body, wing, wing2, tail)


def icon_card(color=GOLD):
    r = RoundedRectangle(width=1.1, height=0.7, corner_radius=0.08).set_fill(color, 1).set_stroke(width=0)
    s = Rectangle(width=1.1, height=0.12).set_fill(DEEP, 1).set_stroke(width=0).move_to(r).shift(0.15 * UP)
    return VGroup(r, s)


class Ch09(DocScene):
    CHAPTER = "ch09"

    def construct(self):
        self.chapter_card(9, "The Wealth Equation")
        self.system()
        self.two_people()
        self.structure()
        self.end_chapter()

    def system(self):
        with self.say("c9_01"):
            q = T("What determines how much wealth a person builds?", 36, WHITE_, weight=BOLD)
            self.play(FadeIn(q, shift=0.2 * UP), run_time=0.8)
            self.cue("system")
            self.play(q.animate.scale(0.7).to_edge(UP, buff=0.35).set_opacity(0.5), run_time=0.8)
        # layout
        inc = node("Income", BLUE, T("$", 40, BLUE, weight=BOLD)).move_to(LEFT * 5.3 + 0.9 * UP)
        spd = node("Spending", ORANGE, icon_cart(ORANGE)).move_to(LEFT * 1.8 + 2.0 * DOWN)
        sav = node("Saving", GOLD, coin(0.3)).move_to(LEFT * 1.8 + 0.9 * UP)
        inv = node("Investing", GOLD, VGroup(Line(ORIGIN, RIGHT * 0.4 + UP * 0.2), Line(RIGHT * 0.4 + UP * 0.2, RIGHT * 0.8 + UP * 0.6)).set_stroke(GOLD, 5)).move_to(RIGHT * 1.8 + 0.9 * UP)
        tim = node("Time", GOLD_LIGHT, icon_clock()).move_to(RIGHT * 1.8 + 3.0 * UP)
        rsk = node("Risk", ORANGE, icon_bolt(ORANGE)).move_to(RIGHT * 1.8 + 1.2 * DOWN)
        wlt = node("Wealth", GOLD, coin_stack(5), r=0.8).move_to(RIGHT * 5.3 + 0.9 * UP)
        tim.shift(0.75 * DOWN)
        tim[-1].next_to(tim[0], LEFT, buff=0.2)
        p_is = Line(inc[0].get_right(), sav[0].get_left()).set_stroke(BLUE, 3)
        p_ip = Line(inc[0].get_right(), spd[0].get_left()).set_stroke(ORANGE, 3)
        p_si = Line(sav[0].get_right(), inv[0].get_left()).set_stroke(GOLD, 3)
        p_iw = Line(inv[0].get_right(), wlt[0].get_left()).set_stroke(GOLD, 4)
        p_t = Line(tim[0].get_bottom(), inv[0].get_top()).set_stroke(GOLD_LIGHT, 2)
        p_r = DashedLine(rsk[0].get_top(), inv[0].get_bottom(), dash_length=0.08).set_stroke(ORANGE, 2)
        mult = T("×", 30, GOLD_LIGHT, weight=BOLD).next_to(p_t, RIGHT, buff=0.1)
        self.sysg = VGroup(inc, spd, sav, inv, tim, rsk, wlt, p_is, p_ip, p_si, p_iw, p_t, p_r, mult)
        with self.say("c9_02"):
            self.play_to("income", FadeIn(inc, scale=0.8), offset=0.0)
            self.play_to("spending", Create(p_ip), FadeIn(spd, scale=0.8), offset=0.3)
            d1 = flow_dots(p_ip, ORANGE, 5)
            self.add(d1)
            self.play_to("saving", Create(p_is), FadeIn(sav, scale=0.8), offset=0.3)
            d2 = flow_dots(p_is, GOLD, 5)
            self.add(d2)
            self.cue("only")
            self.play(Indicate(sav, color=GOLD_LIGHT, scale_factor=1.1), run_time=0.8)
        with self.say("c9_03"):
            self.play_to("investing", Create(p_si), FadeIn(inv, scale=0.8), offset=0.2)
            d3 = flow_dots(p_si, GOLD, 5)
            self.add(d3)
            self.play_to("Time", FadeIn(tim, scale=0.8), Create(p_t), FadeIn(mult), offset=0.2)
            self.play(Create(p_iw), FadeIn(wlt, scale=0.8), run_time=0.8)
            d4 = flow_dots(p_iw, GOLD_LIGHT, 6, 0.5)
            self.add(d4)
            self.play_to("risk", FadeIn(rsk, scale=0.8), Create(p_r), offset=0.2)
            self.cue("losses")
            self.play(Wiggle(rsk), run_time=0.8)
        self.flows = VGroup(d1, d2, d3, d4)
        with self.say("c9_04"):
            ring = Ellipse(width=13.6, height=6.5).set_stroke(GOLD, 4).move_to(0.05 * DOWN)
            bl = pill("Behaviour", GOLD, 28).move_to(ring.point_from_proportion(0.75))
            self.play_to("behaviour", Create(ring), offset=0.0)
            self.play(FadeIn(bl, scale=1.3), run_time=0.5)
            spokes = VGroup()
            for target, w in [(spd, "spend"), (inv, "invest"), (rsk, "risk"), (tim, "time")]:
                sp = DashedLine(bl.get_top(), target[0].get_center(), dash_length=0.1).set_stroke(GOLD, 2, 0.7)
                spokes.add(sp)
                self.play_to(w, Create(sp), Indicate(target[0], color=GOLD, scale_factor=1.12), offset=0.0)
            self.cue("touches")
            sp = DashedLine(bl.get_top(), inc[0].get_center(), dash_length=0.1).set_stroke(GOLD, 2, 0.7)
            sp2 = DashedLine(bl.get_top(), sav[0].get_center(), dash_length=0.1).set_stroke(GOLD, 2, 0.7)
            spokes.add(sp, sp2)
            self.play(Create(sp), Create(sp2), run_time=0.7)
        self.ring = VGroup(ring, bl, spokes)
        with self.say("c9_05"):
            for f in self.flows:
                f.clear_updaters()
            self.play(FadeOut(VGroup(self.sysg, self.flows, self.ring, q)), run_time=0.7)
            eq = VGroup(T("Wealth", 50, GOLD, weight=BOLD), T("≈", 50, WHITE_), T("(Earn − Spend)", 46, WHITE_, weight=SEMIBOLD),
                        T("×", 46, GOLD_LIGHT), T("Time", 46, GOLD_LIGHT, weight=SEMIBOLD), T("×", 46, GOLD_LIGHT), T("Growth", 46, GOLD_LIGHT, weight=SEMIBOLD)).arrange(RIGHT, buff=0.25).shift(0.6 * UP)
            if eq.width > 13:
                eq.scale_to_fit_width(13)
            self.play_to("gap", LaggedStart(*[FadeIn(x, shift=0.2 * UP) for x in eq[:3]], lag_ratio=0.2), offset=0.4)
            self.play_to("multiplied", LaggedStart(*[FadeIn(x, shift=0.2 * UP) for x in eq[3:]], lag_ratio=0.2), offset=0.5)
            self.cue("shaped")
            br = Brace(eq, DOWN, buff=0.25, color=GOLD)
            bt = T("shaped at every step by behaviour", 32, GOLD, weight=SEMIBOLD).next_to(br, DOWN, buff=0.2)
            self.play(GrowFromCenter(br), FadeIn(bt), run_time=0.8)
            self.cue("precise")
            nb = T("not a precise formula · a way of seeing the system", 22, MUTED).to_edge(DOWN, buff=0.6)
            self.play(FadeIn(nb), run_time=0.5)
        self.eqg = VGroup(eq, br, bt, nb)

    def two_people(self):
        with self.say("c9_06"):
            self.play(FadeOut(self.eqg), run_time=0.6)
            div = DashedLine(UP * 3.7, DOWN * 3.7, dash_length=0.12).set_stroke(PANEL_EDGE, 2)
            m = Person(ORANGE, "Morgan").scale(0.8).move_to(LEFT * 5.5 + 1.6 * UP)
            c = Person(BLUE, "Casey").scale(0.8).move_to(RIGHT * 1.6 + 1.6 * UP)
            mi = VGroup(T("Income", 20, MUTED), T("$250,000 / yr", 34, WHITE_, weight=BOLD)).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(m, RIGHT, buff=0.4)
            ci = VGroup(T("Income", 20, MUTED), T("$60,000 / yr", 34, WHITE_, weight=BOLD)).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(c, RIGHT, buff=0.4)
            self.play(Create(div), run_time=0.5)
            self.play_to("Morgan", FadeIn(m, shift=0.2 * UP), offset=0.0)
            self.play_to("two", FadeIn(mi, shift=0.2 * LEFT), offset=0.0)
            self.play_to("Casey", FadeIn(c, shift=0.2 * UP), offset=0.0)
            self.play(FadeIn(ci, shift=0.2 * LEFT), run_time=0.6)
        with self.say("c9_07"):
            items = VGroup(VGroup(icon_house(ORANGE).scale(0.7), T("big mortgage", 18, MUTED)).arrange(DOWN, buff=0.1),
                           VGroup(VGroup(icon_car(GOLD).scale(0.45), icon_car(MUTED).scale(0.45)).arrange(DOWN, buff=0.1), T("two luxury cars", 18, MUTED)).arrange(DOWN, buff=0.1),
                           VGroup(icon_plane().scale(0.7), T("holidays", 18, MUTED)).arrange(DOWN, buff=0.1),
                           VGroup(icon_card(GOLD_LIGHT).scale(0.8), T("memberships", 18, MUTED)).arrange(DOWN, buff=0.1))
            items.arrange(RIGHT, buff=0.3, aligned_edge=DOWN).scale_to_fit_width(6.0).move_to(LEFT * 3.6 + 0.6 * DOWN)
            for it, w in zip(items, ["mortgage", "cars", "holidays", "memberships"]):
                self.play_to(w, FadeIn(it, shift=0.2 * UP), offset=0.0)
            self.cue("saves")
            sm = VGroup(T("Saves 2%", 28, ORANGE, weight=BOLD), T("≈ $5,000 / yr", 24, WHITE_)).arrange(RIGHT, buff=0.3).move_to(LEFT * 3.6 + 2.5 * DOWN)
            self.play(FadeIn(sm, shift=0.2 * UP), run_time=0.6)
        with self.say("c9_08"):
            items2 = VGroup(VGroup(icon_house(MUTED).scale(0.55), T("comfortable home", 18, MUTED)).arrange(DOWN, buff=0.1),
                            VGroup(icon_car(MUTED).scale(0.45), T("sensible car", 18, MUTED)).arrange(DOWN, buff=0.1))
            items2.arrange(RIGHT, buff=0.6, aligned_edge=DOWN).move_to(RIGHT * 3.6 + 0.6 * DOWN)
            self.play_to("comfortably", LaggedStart(*[FadeIn(i, shift=0.2 * UP) for i in items2], lag_ratio=0.3), offset=0.2)
            self.cue("fifteen")
            sc = VGroup(T("Saves 15%", 28, GOLD, weight=BOLD), T("$9,000 / yr", 24, WHITE_)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.6 + 2.5 * DOWN)
            self.play(FadeIn(sc, shift=0.2 * UP), run_time=0.6)
            self.cue("Automatically")
            auto = tag("automatic", GOLD, 20).next_to(sc, UP, buff=0.2)
            self.play(FadeIn(auto, scale=1.2), run_time=0.5)
        self.tp = VGroup(div, m, c, mi, ci, items, sm, items2, sc, auto)

        with self.say("c9_09"):
            self.play(FadeOut(self.tp), run_time=0.6)
            ch = Chart([0, 20, 5], [0, 350000, 50000], 9.2, 4.8, x_title="Years", y_labels=[0, 100000, 200000, 300000]).shift(0.4 * DOWN + 1.0 * LEFT)
            f = lambda c, t: c * ((1.06 ** t - 1) / 0.06)
            lm = ch.line(lambda t: f(5000, t), [0, 20], ORANGE, 5)
            lc = ch.line(lambda t: f(9000, t), [0, 20], GOLD, 6)
            note = T("Hypothetical 6% annual return · illustrative only", 18, GREY_).to_corner(UR, buff=0.35)
            self.play(FadeIn(ch), FadeIn(note), run_time=0.7)
            self.cue("Morgan's")
            mm = Money(0, 34, ORANGE).move_to(ch.c2p(20, 184000) + RIGHT * 0.3, aligned_edge=LEFT)
            mc = Money(0, 34, GOLD).move_to(ch.c2p(20, 331000) + RIGHT * 0.3, aligned_edge=LEFT)
            nm_ = T("Morgan", 22, ORANGE).next_to(mm, UP, buff=0.08).align_to(mm, LEFT)
            nc_ = T("Casey", 22, GOLD).next_to(mc, UP, buff=0.08).align_to(mc, LEFT)
            self.add(mm)
            self.play(Create(lm), mm.to(183928), FadeIn(nm_), run_time=2.0)
            self.cue("Casey's")
            self.add(mc)
            self.play(Create(lc), mc.to(331070), FadeIn(nc_), run_time=2.0)
            self.cue("quarter")
            bubble = VGroup(T("< ¼ of the income", 28, WHITE_, weight=SEMIBOLD), T("≈ 1.8× the invested wealth", 28, GOLD, weight=BOLD)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            bubble.next_to(ch.c2p(1, 300000), RIGHT, buff=0)
            self.play(FadeIn(bubble, shift=0.2 * UP), run_time=0.8)
        self.cg = VGroup(ch, lm, lc, mm, mc, nm_, nc_, bubble, note)

        with self.say("c9_10"):
            self.play(FadeOut(self.cg), run_time=0.6)

            def stack(fixed, buffer, label, col):
                base = Line(LEFT * 1.2, RIGHT * 1.2).set_stroke(GREY_, 2)
                fb = bar(fixed, 1.6, ORANGE).next_to(base, UP, buff=0)
                bb = bar(buffer, 1.6, GOLD).next_to(fb, UP, buff=0)
                fl = T("fixed costs", 20, DEEP, weight=BOLD).move_to(fb)
                bl_ = T("buffer", 20, DEEP, weight=BOLD).move_to(bb) if buffer > 0.4 else T("buffer", 18, GOLD).next_to(bb, RIGHT, buff=0.1)
                nm = T(label, 28, col, weight=SEMIBOLD).next_to(base, DOWN, buff=0.2)
                return VGroup(base, fb, bb, fl, bl_, nm)
            sm_ = stack(3.6, 0.15, "Morgan", ORANGE).move_to(LEFT * 3.2 + 0.4 * DOWN)
            sc_ = stack(1.6, 2.0, "Casey", BLUE).move_to(RIGHT * 3.2 + 0.4 * DOWN).align_to(sm_, DOWN)
            self.play(FadeIn(sm_), FadeIn(sc_), run_time=0.8)
            self.cue("fragile")
            frag = T("fragile", 30, ORANGE, weight=BOLD).next_to(sm_, UP, buff=0.3)
            self.play(FadeIn(frag), run_time=0.5)
            self.cue("job")
            shock = icon_bolt(RED_).scale(1.0).move_to(UP * 3.0)
            self.sfx("hit", -4)
            self.play(FadeIn(shock, shift=0.6 * DOWN), run_time=0.4)
            self.play(Wiggle(sm_, scale_value=1.03, rotation_angle=0.03), sm_[1].animate.set_color(RED_), run_time=0.8)
            self.cue("breathing")
            room = T("breathing room", 26, GOLD, weight=SEMIBOLD).next_to(sc_, UP, buff=0.3)
            self.play(FadeIn(room), Indicate(sc_[2], color=GOLD_LIGHT), run_time=0.8)
        self.fr = VGroup(sm_, sc_, frag, shock, room)

    def structure(self):
        with self.say("c9_11"):
            self.play(FadeOut(self.fr), run_time=0.6)
            sign = VGroup(Triangle().scale(0.9).set_fill(GOLD, 1).set_stroke(GOLD_DARK, 4), T("!", 60, DEEP, weight=BOLD).shift(0.1 * DOWN))
            sign.move_to(UP * 2.2)
            self.play(DrawBorderThenFill(sign[0]), FadeIn(sign[1]), run_time=0.8)
            self.cue("doesn't")
            nots = VGroup(T("not: high earners are careless", 28, MUTED), T("not: mindset alone builds wealth", 28, MUTED)).arrange(DOWN, buff=0.25).shift(0.5 * UP)
            self.play(FadeIn(nots[0], shift=0.2 * UP), run_time=0.5)
            self.play_to("thinking", FadeIn(nots[1], shift=0.2 * UP), offset=0.0)
            self.cue("enormously")
            im = H("Income matters enormously.", 44, WHITE_).shift(0.9 * DOWN)
            self.play(FadeIn(im, shift=0.2 * UP), nots.animate.set_opacity(0.4), run_time=0.7)
            self.cue("rent")
            base = Line(LEFT * 3, RIGHT * 3).set_stroke(GREY_, 2).shift(3.3 * DOWN)
            incb = bar(1.0, 1.4, BLUE).move_to([-1.2, -3.3, 0], aligned_edge=DOWN)
            costs = VGroup(bar(0.6, 1.4, ORANGE), bar(0.35, 1.4, "#C77DBA"), bar(0.35, 1.4, RED_)).arrange(UP, buff=0).move_to([1.2, -3.3, 0], aligned_edge=DOWN)
            il = T("income", 18, BLUE).next_to(incb, LEFT, buff=0.15)
            cl = T("rent · food · childcare", 18, ORANGE).next_to(costs, RIGHT, buff=0.15)
            self.play(Create(base), GrowFromEdge(incb, DOWN), FadeIn(il), run_time=0.6)
            self.play(LaggedStart(*[GrowFromEdge(cc, DOWN) for cc in costs], lag_ratio=0.3), FadeIn(cl), run_time=1.0)
        self.st1 = VGroup(sign, nots, im, base, incb, costs, il, cl)
        with self.say("c9_12"):
            self.play(FadeOut(self.st1), run_time=0.6)
            names = ["wages", "cost of housing", "access to education", "healthcare costs", "discrimination", "where you're born"]
            words = ["wages", "housing", "education", "healthcare", "discrimination", "born"]
            blocks = VGroup()
            for n in names:
                b = RoundedRectangle(width=3.9, height=0.85, corner_radius=0.08).set_fill(BLUE_DEEP, 1).set_stroke(MUTED, 1.5)
                blocks.add(VGroup(b, T(n, 24, WHITE_).move_to(b)))
            blocks.arrange_in_grid(2, 3, buff=0.12).shift(1.9 * DOWN)
            lab = T("Structural factors", 26, MUTED, weight=SEMIBOLD).next_to(blocks, DOWN, buff=0.2)
            self.play(FadeIn(lab), run_time=0.4)
            for b, w in zip(blocks, words):
                self.play_to(w, FadeIn(b, shift=0.3 * UP), offset=0.0)
            self.cue("psychology")
            psy = Person(GOLD, mood="flat").scale(0.8).next_to(blocks, UP, buff=0.05)
            self.play(FadeIn(psy, shift=0.3 * DOWN), run_time=0.6)
            self.cue("blaming")
            nb = H("Not blame.", 48, GOLD).to_edge(UP, buff=0.8)
            self.play(FadeIn(nb, scale=1.1), run_time=0.7)
        self.st2 = VGroup(blocks, lab, psy, nb)
        with self.say("c9_13"):
            self.play(FadeOut(self.st2), run_time=0.6)
            ground = Line(LEFT * 5, RIGHT * 5).set_stroke(GREY_, 3).shift(2.2 * DOWN)
            fulcrum = Triangle(fill_opacity=1, color=MUTED).scale(0.45).next_to(ground, UP, buff=0)
            lever = Line(LEFT * 4.2, RIGHT * 3.4).set_stroke(GOLD, 8).next_to(fulcrum, UP, buff=0).shift(0.4 * RIGHT)
            weight = Square(1.2).set_fill(BLUE_DEEP, 1).set_stroke(MUTED, 2).next_to(lever.get_left(), UP, buff=0).shift(0.7 * RIGHT)
            wl = T("security", 22, WHITE_).move_to(weight)
            hand = Person(GOLD, mood="smile").scale(0.6).next_to(lever.get_right(), UP, buff=0.05)
            self.play(Create(ground), FadeIn(fulcrum), Create(lever), FadeIn(weight), FadeIn(wl), run_time=1.0)
            self.play_to("lever", FadeIn(hand, shift=0.3 * DOWN), offset=0.0)
            lt = T("Behaviour: the lever most of us can reach", 32, GOLD, weight=SEMIBOLD).to_edge(UP, buff=0.8)
            self.play(FadeIn(lt), run_time=0.6)
            self.cue("security")
            pivot = fulcrum.get_top()
            self.play(Rotate(VGroup(lever, weight, wl, hand), -0.22, about_point=pivot), run_time=1.6)
        with self.say("c9_14"):
            self.clear_all(run_time=0.8)
            dot = Dot(radius=0.08, color=GOLD_LIGHT)
            hal = glow(ORIGIN, GOLD, 2.6, 16, 0.35)
            self.play(FadeIn(dot), FadeIn(hal), run_time=1.2)
            self.play(hal.animate.scale(1.4), run_time=max(1.0, self.time_left()))
