"""Chapter 6: The Bet on Researchers."""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *
from scenes.chapter05 import magnifier


class CH06_TITLE(DocScene):
    SHOW_CHROME = False

    def build(self):
        chapter_card(self, 6, "The Bet on Researchers")


def clock(r=0.5):
    face = Circle(radius=r, fill_color="#E9ECEF", fill_opacity=1, stroke_color="#56606A", stroke_width=3)
    h = Line(ORIGIN, UP * r * 0.5).set_stroke("#20262C", 4)
    m = Line(ORIGIN, UP * r * 0.8).set_stroke("#20262C", 3)
    g = VGroup(face, h, m, Dot(radius=0.04, color=RED_))
    g.hand_h, g.hand_m = h, m
    return g


class CH06_SC01(DocScene):
    def build(self):
        fl = floor_line(FW, -2.9)
        sc = VGroup(*[server_rack(1.0, 9, seed=i) for i in range(3)]).arrange(RIGHT, buff=0.06).move_to([-5.0, -1.55, 0])
        scl = label("shared supercomputer", 15).next_to(sc, UP, buff=0.15)
        q = VGroup(*[researcher(i, 0.62).stand([-3.0 + i * 1.05, -2.9, 0]) for i in range(7)])
        for p in q:
            p.look(-1).mood("neutral")
        tickets = VGroup(*[tag(f"#{i + 12}", GREY_D, 11, WHITE_).next_to(p, UP, buff=0.08) for i, p in enumerate(q)])
        ck = clock(0.55).move_to([5.6, 2.4, 0])
        yr = tag("MID 2000s").move_to([-5.3, 2.9, 0])
        self.play(Create(fl), FadeIn(sc, shift=UP * 0.3), FadeIn(scl), FadeIn(yr), run_time=0.8)
        for i, r in enumerate(sc):
            blink(r.leds, 4, i)
        self.play(LaggedStart(*[FadeIn(p, shift=LEFT * 0.3) for p in q], lag_ratio=0.1), FadeIn(tickets), FadeIn(ck), run_time=1.3)
        wl = headline("Wait in line for computing time", 30).move_to([1.2, 2.5, 0])
        self.play(FadeIn(wl, shift=DOWN * 0.2), Rotate(ck.hand_m, -TAU * 2, about_point=ck[0].get_center()),
                  Rotate(ck.hand_h, -TAU / 5, about_point=ck[0].get_center()), run_time=2.6, rate_func=linear)
        self.play(q[0].nod(), q[3].raise_arm(R_, 40), run_time=0.6)
        self.at(0.46)
        self.wipe()
        # a small supercomputer under the desk
        fl2 = floor_line(FW, -2.9)
        d = desk(4.2).move_to([-1.6, -2.35, 0])
        mon = monitor(2.2, 1.5).next_to(d[2], UP, buff=0).shift(LEFT * 0.5)
        tw = tower(1.5, "#1C2026").move_to([1.1, -2.15, 0])
        card = gpu_card(1.1, "GPU", GREEN, 1).move_to(tw)
        gl = glow(tw[0], GREEN, 6, 36, 0.07)
        rs = researcher(1, 0.85).stand([-3.8, -2.9, 0]).look(1)
        plot = VGroup(wire([(-0.8, -0.3, 0), (-0.4, 0.1, 0), (-0.1, -0.1, 0), (0.3, 0.35, 0), (0.8, 0.2, 0)], GREEN_L, 3),
                      *[Dot([x, y, 0], radius=0.04, color=AMBER) for x, y in ((-0.6, 0.2), (0.0, 0.3), (0.5, -0.2))]).move_to(mon.screen)
        self.play(Create(fl2), FadeIn(d), FadeIn(mon), FadeIn(rs, shift=RIGHT * 0.3), run_time=0.8)
        self.play(FadeIn(gl), FadeIn(tw, shift=UP * 0.3), FadeIn(card), run_time=0.7)
        self.play(Create(plot[0]), FadeIn(plot[1:]), rs.raise_arm(R_, 60), run_time=0.9)
        rs.mood("happy")
        h2 = VGroup(T("A small supercomputer", 30, WHITE_, BOLD), T("under your own desk", 30, GREEN, BOLD)).arrange(
            DOWN, buff=0.12, aligned_edge=LEFT).move_to([3.4, 1.9, 0])
        pt = tag("for the price of a gaming PC", GOLD_, 15).next_to(h2, DOWN, buff=0.35, aligned_edge=LEFT)
        aft = tag("results the same afternoon", GREEN, 15).next_to(pt, DOWN, buff=0.2, aligned_edge=LEFT)
        self.play(FadeIn(h2, shift=LEFT * 0.3), run_time=0.6)
        self.play(FadeIn(pt, scale=0.8), run_time=0.4)
        self.play(FadeIn(aft, scale=0.8), rs.hop(0.1), run_time=max(0.4, self.left() - 0.5))


class CH06_SC02(DocScene):
    def build(self):
        claim = T("$500,000,000", 96, WHITE_, BOLD, font=FONT_DISPLAY).move_to([-0.4, 1.3, 0])
        qm = T("?", 130, AMBER, BOLD, font=FONT_DISPLAY).next_to(claim, RIGHT, buff=0.2)
        sub = label("the figure you will often hear for NVIDIA's bet", 19).next_to(claim, DOWN, buff=0.35)
        self.play(FadeIn(claim, shift=UP * 0.3), run_time=0.9)
        self.play(FadeIn(sub), run_time=0.5)
        self.play(FadeIn(qm, scale=2.0), run_time=0.6)
        mg = magnifier(1.6).move_to([-4.6, 1.0, 0])
        self.play(FadeIn(mg), run_time=0.3)
        self.play(mg.animate.move_to([3.0, 1.5, 0]), run_time=2.0, rate_func=smooth)
        self.at(0.2)
        self.play(FadeOut(mg), FadeOut(sub), VGroup(claim, qm).animate.scale(0.42).move_to([0, 3.0, 0]), run_time=0.8)
        # three versions of the claim
        vers = [("Version 1", "the total cost", "of building CUDA", "no primary source found"),
                ("Version 2", "a yearly figure", "spent on CUDA", "no primary source found"),
                ("Version 3", "close to that sum over ~4 years", "on the chip that launched with CUDA",
                 "from one detailed company history")]
        cards = VGroup()
        for i, (a, b, c, d) in enumerate(vers):
            p = panel(4.0, 2.7, 0.16).move_to([-4.4 + 4.4 * i, 0.6, 0])
            t = VGroup(T(a, 14, GREEN, BOLD), T(b, 19, WHITE_, BOLD), T(c, 15, GREY_L)).arrange(DOWN, buff=0.14)
            if t.width > 3.7:
                t.scale_to_fit_width(3.7)
            t.move_to(p.get_center() + UP * 0.4)
            st = tag(d, AMBER if i < 2 else BLUE_, 12, BG if i < 2 else WHITE_).move_to(p.get_bottom() + UP * 0.45)
            cards.add(VGroup(p, t, st))
        for i, c in enumerate(cards):
            self.at(0.26 + 0.11 * i)
            self.play(FadeIn(c[0], shift=UP * 0.3), FadeIn(c[1]), run_time=0.7)
            self.play(FadeIn(c[2], scale=1.4), run_time=0.4)
        self.at(0.6)
        stamp = VGroup(RoundedRectangle(width=6.2, height=0.9, corner_radius=0.1, stroke_color=RED_, stroke_width=5),
                       T("NO AUDITED PRICE TAG PUBLISHED", 24, RED_, BOLD)).rotate(-0.06).move_to([0, -1.6, 0])
        self.play(FadeIn(stamp, scale=1.5), run_time=0.5)
        self.at(0.72)
        self.wipe()
        # what the record does show
        head = at_left(headline("What the record does show", 32), 3.0)
        years = ["2006", "2007", "2008", "2009", "2010", "2011", "2012"]
        base = Line([-5.4, -2.2, 0], [5.4, -2.2, 0]).set_stroke(GREY_D, 2)
        inv, rev, labs = VGroup(), VGroup(), VGroup()
        for i, y in enumerate(years):
            x = -4.7 + i * 1.55
            h1 = 2.2 + 0.25 * i
            b1 = RoundedRectangle(width=0.55, height=h1, corner_radius=0.06, fill_color=GREEN, fill_opacity=1, stroke_width=0
                                  ).move_to([x - 0.3, -2.2 + h1 / 2, 0])
            h2 = 0.08 + 0.05 * i
            b2 = RoundedRectangle(width=0.55, height=h2, corner_radius=0.03, fill_color=GREY_, fill_opacity=1, stroke_width=0
                                  ).move_to([x + 0.3, -2.2 + h2 / 2, 0])
            inv.add(b1); rev.add(b2)
            labs.add(T(y, 14, GREY_).move_to([x, -2.5, 0]))
        leg = VGroup(VGroup(Square(0.2, fill_color=GREEN, fill_opacity=1, stroke_width=0), label("investment in the platform", 15)
                            ).arrange(RIGHT, buff=0.12),
                     VGroup(Square(0.2, fill_color=GREY_, fill_opacity=1, stroke_width=0), label("revenue it brought in", 15)
                            ).arrange(RIGHT, buff=0.12)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([4.6, 2.95, 0])
        note = label("schematic: shows the pattern, not exact figures", 13, GREY_D).move_to([0, -3.1, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(base), FadeIn(labs), FadeIn(leg), FadeIn(note), run_time=0.8)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in inv], lag_ratio=0.2),
                  LaggedStart(*[GrowFromEdge(b, DOWN) for b in rev], lag_ratio=0.2), run_time=3.0)
        con = VGroup(T("large", 26, GREEN_L, BOLD), T("sustained for years", 26, WHITE_, BOLD),
                     T("almost no revenue to justify it", 26, AMBER, BOLD)).arrange(RIGHT, buff=0.5).scale(0.85).move_to([-0.6, 2.05, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in con], lag_ratio=0.5), run_time=max(1.0, self.left() - 1.0))
        self.play(inv.animate.set_fill(GREEN_L), rate_func=there_and_back, run_time=max(0.3, self.left() - 0.5))


def book_stack():
    return VGroup(*[RoundedRectangle(width=0.9 - 0.08 * i, height=0.18, corner_radius=0.03, fill_color=c, fill_opacity=1,
                                     stroke_width=0).shift(UP * 0.2 * i) for i, c in enumerate((BLUE_, TEAL_, PURPLE_))])


def uni_icon():
    return VGroup(Polygon([-0.5, 0.2, 0], [0.5, 0.2, 0], [0, 0.55, 0], fill_color=GREY_L, fill_opacity=1, stroke_width=0),
                  *[Rectangle(width=0.1, height=0.4, fill_color=GREY_L, fill_opacity=1, stroke_width=0).move_to([x, -0.02, 0])
                    for x in (-0.33, -0.11, 0.11, 0.33)],
                  Rectangle(width=1.0, height=0.08, fill_color=GREY_L, fill_opacity=1, stroke_width=0).move_to([0, -0.26, 0]))


def podium():
    return VGroup(Polygon([-0.3, 0.3, 0], [0.3, 0.3, 0], [0.22, -0.35, 0], [-0.22, -0.35, 0], fill_color=AMBER, fill_opacity=1,
                          stroke_width=0),
                  Line([0, 0.3, 0], [0.15, 0.6, 0]).set_stroke(GREY_L, 3), Dot([0.15, 0.62, 0], radius=0.06, color=GREY_L))


class CH06_SC03(DocScene):
    def build(self):
        ground = Line([-1.0, -2.6, 0], [7.2, -2.6, 0]).set_stroke("#5A4A3E", 4)
        soil = Rectangle(width=8.4, height=1.4, fill_color="#1E1712", fill_opacity=1, stroke_width=0).move_to([3.1, -3.3, 0])
        seed = Ellipse(width=0.3, height=0.2, fill_color=GREEN, fill_opacity=1, stroke_width=0).move_to([3.1, 1.6, 0])
        sl = tag("CUDA", GREEN, 13).next_to(seed, RIGHT, buff=0.15)
        self.play(FadeIn(soil), Create(ground), FadeIn(seed, shift=DOWN * 0.3), FadeIn(sl), run_time=0.9)
        self.play(seed.animate.move_to([3.1, -2.75, 0]), sl.animate.move_to([4.0, -2.95, 0]).set_opacity(0.6), run_time=1.0,
                  rate_func=rate_functions.ease_in_quad)
        gens, leaves = tree(6, 1.55, 0.55, 5)
        tr = VGroup(*gens, leaves).shift([3.1, -2.6, 0])
        items = [("Software libraries", "written so scientists did not have to", book_stack()),
                 ("University programs", "courses in parallel programming", uni_icon()),
                 ("Engineers on call", "helping labs tune their code", worker(GREEN, 2.0)),
                 ("A developer conference", "started in 2009", podium()),
                 ("A generation of students", "who learned on NVIDIA hardware", VGroup(*[worker(c, 1.3) for c in (BLUE_, TEAL_, PURPLE_)]
                                                                                    ).arrange(RIGHT, buff=0.05))]
        rows = VGroup()
        for i, (a, b, ic) in enumerate(items):
            ic.move_to([-6.2, 2.3 - i * 1.12, 0])
            t = VGroup(T(a, 20, WHITE_, BOLD), T(b, 14, GREY_)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            t.move_to([-5.4, 2.3 - i * 1.12, 0], aligned_edge=LEFT)
            rows.add(VGroup(ic, t))
        can = VGroup(RoundedRectangle(width=0.7, height=0.5, corner_radius=0.08, fill_color=BLUE_, fill_opacity=1, stroke_width=0),
                     Line([0.35, 0.05, 0], [0.7, 0.3, 0]).set_stroke(BLUE_, 6),
                     Arc(radius=0.25, start_angle=PI / 2, angle=PI).set_stroke(BLUE_, 5).shift(LEFT * 0.35)).move_to([1.5, -0.9, 0]
                                                                                                                   ).rotate(-0.5)
        drops = VGroup(*[Dot([2.2 + 0.12 * i, -1.2 - 0.2 * i, 0], radius=0.04, color=BLUE_) for i in range(5)])
        self.play(FadeIn(can, shift=DOWN * 0.3), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.4) for d in drops], lag_ratio=0.15), run_time=0.8)
        self.play(FadeOut(drops), FadeOut(can), Create(gens[0]), run_time=0.9)
        for i in range(5):
            self.at(0.2 + 0.14 * i)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), LaggedStart(*[Create(b) for b in gens[i + 1]], lag_ratio=0.05),
                      run_time=1.3)
        self.play(LaggedStart(*[GrowFromCenter(l) for l in leaves], lag_ratio=0.01), run_time=1.6)
        users = VGroup(T("a few hundred users", 15, GREY_), T("becomes an ecosystem", 19, GREEN_L, BOLD)).arrange(
            DOWN, buff=0.06).move_to([5.3, -3.25, 0])
        self.play(FadeIn(users), leaves.animate.set_opacity(1.0), run_time=max(0.4, self.left() - 0.5))


class CH06_SC03B(DocScene):
    def build(self):
        P = [np.array([-4.6, 0.7, 0]), np.array([0, 0.7, 0]), np.array([4.6, 0.7, 0])]
        frames = [panel(4.2, 4.0, 0.18).move_to(p) for p in P]
        # 1 seismic
        sea = Rectangle(width=4.2, height=0.9, fill_color="#12304A", fill_opacity=0.9, stroke_width=0).move_to(P[0] + UP * 1.1)
        ship = VGroup(Polygon([-0.4, 0, 0], [0.4, 0, 0], [0.28, -0.18, 0], [-0.28, -0.18, 0], fill_color=WHITE_, fill_opacity=1,
                              stroke_width=0), Rectangle(width=0.16, height=0.2, fill_color=RED_, fill_opacity=1, stroke_width=0
                                                         ).shift(UP * 0.1)).move_to(P[0] + UP * 1.62)
        strata = VGroup(*[VMobject().set_points_smoothly([P[0] + np.array([-2.0 + 0.5 * i, 0.45 - 0.38 * k + 0.1 * np.sin(i * 0.9 + k * 1.7), 0])
                                                          for i in range(9)]).set_stroke([AMBER, "#B5651D", GOLD_, "#8A5A3C", AMBER][k], 4)
                          for k in range(3)])
        t0 = T("Oil and gas", 18, WHITE_, BOLD).move_to(frames[0].get_bottom() + UP * 0.65)
        s0 = T("mapping under the sea floor", 13, GREY_).next_to(t0, DOWN, buff=0.08)
        self.play(FadeIn(frames[0]), FadeIn(sea), FadeIn(ship), FadeIn(t0), FadeIn(s0), run_time=0.7)
        self.play(LaggedStart(*[Create(s) for s in strata], lag_ratio=0.2), run_time=1.6)
        ping = Circle(radius=0.1, stroke_color=WHITE_, stroke_width=2).move_to(ship.get_bottom())
        self.play(ping.animate.scale(14).set_stroke(opacity=0), run_time=1.0)
        self.remove(ping)
        self.at(0.2)
        # 2 medical
        body = Ellipse(width=2.6, height=2.0, fill_color="#20262C", fill_opacity=1, stroke_color=GREY_, stroke_width=3
                       ).move_to(P[1] + UP * 0.55)
        organs = VGroup(Ellipse(width=0.8, height=1.0, fill_color=GREY_D, fill_opacity=1, stroke_width=0).move_to(body.get_center() + LEFT * 0.55),
                        Ellipse(width=0.8, height=1.0, fill_color=GREY_D, fill_opacity=1, stroke_width=0).move_to(body.get_center() + RIGHT * 0.55),
                        Circle(radius=0.2, fill_color=GREY_L, fill_opacity=1, stroke_width=0).move_to(body.get_center() + DOWN * 0.6))
        noise = VGroup(*[Dot(body.get_center() + np.array([x, y, 0]), radius=0.035, color=WHITE_).set_opacity(0.5)
                         for x, y in np.random.default_rng(8).uniform([-1.1, -0.8], [1.1, 0.8], (70, 2))])
        t1 = T("Hospitals", 18, WHITE_, BOLD).move_to(frames[1].get_bottom() + UP * 0.65)
        s1 = T("sharper medical scans", 13, GREY_).next_to(t1, DOWN, buff=0.08)
        self.play(FadeIn(frames[1]), FadeIn(body), FadeIn(organs), FadeIn(noise), FadeIn(t1), FadeIn(s1), run_time=0.8)
        self.play(FadeOut(noise), organs[0].animate.set_fill(BLUE_), organs[1].animate.set_fill(BLUE_),
                  organs[2].animate.set_fill(WHITE_), run_time=1.6)
        self.at(0.42)
        # 3 Titan
        cabs = VGroup(*[rack_iso(0.42, 0.6, 1.0, "#2B333B", 5, AMBER if i % 3 == 0 else GREEN, i).shift(iso(i % 4 * 0.62, i // 4 * 0.95, 0))
                        for i in range(12)]).move_to(P[2] + UP * 0.8)
        t2 = T("Titan, 2012", 18, WHITE_, BOLD).move_to(frames[2].get_bottom() + UP * 0.65)
        s2 = T("Oak Ridge National Laboratory", 13, GREY_).next_to(t2, DOWN, buff=0.08)
        self.play(FadeIn(frames[2]), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in cabs], lag_ratio=0.06), FadeIn(t2), FadeIn(s2),
                  run_time=1.3)
        for i, c in enumerate(cabs):
            blink(c.leds, 4, i)
        self.at(0.62)
        medal = VGroup(Circle(radius=0.5, fill_color=GOLD_, fill_opacity=1, stroke_color="#8C7430", stroke_width=4),
                       T("#1", 30, "#3A2F12", BOLD)).move_to([-4.2, -2.4, 0])
        ml = VGroup(T("fastest supercomputer in the world", 22, WHITE_, BOLD), T("November 2012 ranking", 14, GREY_)).arrange(
            DOWN, buff=0.06, aligned_edge=LEFT).next_to(medal, RIGHT, buff=0.3)
        cnt = VGroup(T("0", 44, GREEN, BOLD))
        anchor = np.array([3.6, -2.25, 0])
        cnt.move_to(anchor)
        cl = label("NVIDIA GPUs inside", 16).move_to([3.6, -2.95, 0])
        self.play(FadeIn(medal, scale=0.5), FadeIn(ml, shift=RIGHT * 0.2), run_time=0.8)
        self.play(count_to(cnt, lambda v: f"{v:,.0f}", 0, 18688, 44, GREEN, 2.2, anchor=anchor), FadeIn(cl), run_time=2.2)
        self.play(Flash(cnt, color=GREEN_L, flash_radius=1.2), run_time=max(0.4, self.left() - 0.5))


class CH06_SC04(DocScene):
    def build(self):
        # flywheel
        C = np.array([-3.6, 0.3, 0])
        nodes = []
        names = ["More libraries", "More useful platform", "More developers"]
        for i, n in enumerate(names):
            a = PI / 2 + i * TAU / 3
            p = C + 2.0 * np.array([np.cos(a), np.sin(a), 0])
            nodes.append(VGroup(panel(2.7, 0.8, 0.2, PANEL, GREEN, 2), T(n, 16, WHITE_, BOLD)).move_to(p))
        arcs = VGroup(*[Arc(radius=2.0, start_angle=PI / 2 + i * TAU / 3 + 0.55, angle=TAU / 3 - 1.1, arc_center=C
                            ).set_stroke(GREEN, 4).add_tip(tip_length=0.2) for i in range(3)])
        hub = T("CUDA", 30, GREEN, BOLD, font=FONT_DISPLAY).move_to(C)
        only = label("code written for CUDA runs on NVIDIA chips only", 16).move_to([-3.6, -2.9, 0])
        self.play(FadeIn(hub, scale=0.6), run_time=0.5)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(n, scale=0.8), Create(a)) for n, a in zip(nodes, arcs)], lag_ratio=0.5),
                  run_time=2.4)
        self.play(FadeIn(only), run_time=0.4)
        for _ in range(2):
            self.play(LaggedStart(*[ShowPassingFlash(a.copy().set_stroke(GREEN_L, 8), time_width=0.5) for a in arcs],
                                  lag_ratio=0.5), run_time=1.6)
        self.at(0.3)
        # a rival chip that is just as fast
        rv = chip(1.5, "RIVAL", BLUE_, 8, 14, text_size=15).move_to([3.4, 1.9, 0])
        fast = tag("just as fast", BLUE_, 13, WHITE_).next_to(rv, RIGHT, buff=0.2)
        self.play(FadeIn(rv, scale=0.7), FadeIn(fast), run_time=0.7)
        apps = VGroup(*[VGroup(panel(1.5, 0.55, 0.1, "#16240A", GREEN, 1.5), T(n, 12, GREEN_L, BOLD)) for n in
                        ("physics code", "chemistry code", "imaging code", "AI code")]).arrange_in_grid(2, 2, buff=0.15).move_to([3.6, -1.2, 0])
        al = label("the software people already depend on", 14).next_to(apps, DOWN, buff=0.15)
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.2) for a in apps], lag_ratio=0.1), FadeIn(al), run_time=0.9)
        for a in apps[:2]:
            home = a.get_center().copy()
            self.play(a.animate.move_to(rv.get_bottom() + DOWN * 0.45), run_time=0.35)
            self.play(a.animate.move_to(home), Flash(rv.get_bottom(), color=RED_, flash_radius=0.3), run_time=0.4)
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 7).scale(0.35).move_to(rv.get_bottom() + DOWN * 0.45)
        wont = label("will not run", 15, RED_, BOLD).next_to(x, RIGHT, buff=0.15)
        self.play(Create(x), FadeIn(wont), run_time=0.5)
        self.at(0.58)
        self.wipe()
        # the moat
        water = VGroup(*[Ellipse(width=5.0 + 1.5 * i, height=2.0 + 0.62 * i, stroke_color=BLUE_, stroke_width=3,
                                 fill_color="#12304A", fill_opacity=0.28).move_to([0, -0.9, 0]) for i in range(5)])
        island = Ellipse(width=4.2, height=1.5, fill_color="#1F3A22", fill_opacity=1, stroke_color=GREEN, stroke_width=2
                         ).move_to([0, -0.9, 0])
        keep = VGroup(Rectangle(width=1.6, height=1.5, fill_color="#2B333B", fill_opacity=1, stroke_color="#59636E", stroke_width=2),
                      *[Rectangle(width=0.3, height=0.3, fill_color="#2B333B", fill_opacity=1, stroke_color="#59636E",
                                  stroke_width=2).move_to([x, 0.9, 0]) for x in (-0.65, 0, 0.65)],
                      tag("CUDA", GREEN, 14).move_to([0, 0.1, 0])).move_to([0, -0.1, 0])
        yrs = ["2006", "2008", "2010", "2012"]
        for w in water:
            w.set_fill(opacity=0).set_stroke(opacity=0)
        self.add(*reversed(list(water)))
        self.play(FadeIn(island), FadeIn(keep, shift=UP * 0.3), run_time=0.8)
        for i in range(4):
            y = tag(yrs[i], GREY_D, 13, WHITE_).move_to([5.9, 2.9, 0])
            self.play(water[i].animate.set_fill(opacity=0.28).set_stroke(opacity=1), FadeIn(y), run_time=0.7)
            self.wait(0.35)
            self.remove(y)
        rivals = VGroup(*[chip(0.7, "", c, 5, i + 20).move_to(p) for i, (c, p) in enumerate(((BLUE_, [-6.0, 1.9, 0]), (RED_, [6.0, -2.9, 0]),
                                                                                             (AMBER, [-6.0, -2.9, 0])))])
        head = headline("A moat, dug while almost nobody was watching", 30).move_to([0, 3.0, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(r, scale=0.6) for r in rivals], lag_ratio=0.2), run_time=1.0)
        self.play(*[r.animate.shift((ORIGIN - r.get_center()) * 0.12) for r in rivals], rate_func=there_and_back,
                  run_time=max(0.5, self.left() - 0.5))
