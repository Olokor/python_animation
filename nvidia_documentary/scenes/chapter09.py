"""Chapter 9: What Happens Next?"""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *


class CH09_TITLE(DocScene):
    SHOW_CHROME = False

    def build(self):
        chapter_card(self, 9, "What Happens Next?")


class CH09_SC01(DocScene):
    def build(self):
        nv = chip(1.9, "NVIDIA", GREEN, 9, 3, die=False, text_size=18).move_to([-4.6, 0.9, 0])
        amd = chip(1.9, "AMD", RED_, 9, 5, die=False, text_size=18).move_to([-4.6, -1.7, 0])
        vs = T("vs", 20, GREY_, BOLD).move_to([-4.6, -0.4, 0])
        al = label("AI chips + its own software", 14).next_to(amd, DOWN, buff=0.15)
        self.play(FadeIn(nv, scale=0.8), run_time=0.6)
        self.play(FadeIn(vs), FadeIn(amd, shift=UP * 0.4), FadeIn(al), run_time=0.8)
        self.at(0.3)
        head = VGroup(T("Biggest customers,", 26, WHITE_, BOLD), T("becoming rivals", 26, AMBER, BOLD)).arrange(DOWN, buff=0.08).move_to([2.6, 2.6, 0])
        cos = VGroup()
        for i, n in enumerate(("Google", "Amazon", "Microsoft", "Meta")):
            p = panel(2.9, 1.5, 0.14).move_to([1.0 + (i % 2) * 3.2, 0.7 - (i // 2) * 1.8, 0])
            t = T(n, 19, WHITE_, BOLD).move_to(p.get_left() + RIGHT * 0.25, aligned_edge=LEFT).shift(UP * 0.3)
            s = T("buys NVIDIA GPUs", 11, GREY_).next_to(t, DOWN, buff=0.1, aligned_edge=LEFT)
            c = chip(0.75, "", [BLUE_, AMBER, TEAL_, PURPLE_][i], 5, i + 30).move_to(p.get_right() + LEFT * 0.65)
            cos.add(VGroup(p, t, s, c))
        self.play(FadeIn(head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(VGroup(c[0], c[1], c[2]), shift=UP * 0.2) for c in cos], lag_ratio=0.15),
                  run_time=1.4)
        self.at(0.6)
        self.play(LaggedStart(*[FadeIn(c[3], scale=0.3) for c in cos], lag_ratio=0.3), run_time=1.6)
        cl = label("custom accelerators, tuned for their own workloads", 15, AMBER).move_to([2.6, -3.0, 0])
        self.play(FadeIn(cl), *[Indicate(c[3], color=WHITE_, scale_factor=1.15) for c in cos], run_time=max(0.5, self.left() - 0.5))


class CH09_SC02(DocScene):
    def build(self):
        us = VGroup(panel(3.4, 2.6, 0.2, "#12202E", BLUE_, 2), T("United States", 20, WHITE_, BOLD).shift(UP * 0.85),
                    chip(0.9, "", GREEN, 6, 2).shift(DOWN * 0.2)).move_to([-4.6, 0.6, 0])
        cn = VGroup(panel(3.4, 2.6, 0.2, "#2A1416", RED_, 2), T("China", 20, WHITE_, BOLD).shift(UP * 0.85),
                    VGroup(*[server_rack(0.5, 3, seed=i) for i in range(2)]).arrange(RIGHT, buff=0.1).shift(DOWN * 0.25)).move_to([4.6, 0.6, 0])
        lane = Line(us.get_right(), cn.get_left()).set_stroke(GREY_D, 3)
        self.play(FadeIn(us, shift=RIGHT * 0.3), FadeIn(cn, shift=LEFT * 0.3), Create(lane), run_time=1.0)
        movers = VGroup(*[chip(0.45, "", GREEN, 4, i) for i in range(3)])
        for i, m in enumerate(movers):
            m.move_to(us.get_right() + RIGHT * (0.5 + i * 0.7))
        gate = VGroup(Rectangle(width=0.22, height=2.2, fill_color=AMBER, fill_opacity=1, stroke_width=0),
                      tag("export controls", AMBER, 13).shift(UP * 1.35)).move_to([0.6, 0.6, 0])
        yr = tag("SINCE 2022").move_to([0.6, 2.8, 0])
        self.play(LaggedStart(*[FadeIn(m) for m in movers], lag_ratio=0.2), run_time=0.6)
        self.play(FadeIn(gate, shift=DOWN * 0.5), FadeIn(yr), run_time=0.6)
        self.play(movers.animate.shift(RIGHT * 0.9), run_time=0.5)
        self.play(movers.animate.shift(LEFT * 0.5), Flash(gate[0].get_left(), color=AMBER, flash_radius=0.4), run_time=0.5)
        sh = label("which chips are restricted keeps shifting", 15).move_to([0, -1.3, 0])
        self.play(FadeIn(sh), gate[0].animate.shift(LEFT * 0.5), rate_func=there_and_back, run_time=1.2)
        self.at(0.36)
        # the 2026 rule: rented compute abroad
        third = VGroup(panel(3.0, 1.5, 0.16), T("data center in a third country", 12, GREY_L, BOLD).shift(UP * 0.45),
                       VGroup(*[server_rack(0.42, 2, seed=i + 4) for i in range(3)]).arrange(RIGHT, buff=0.08).shift(DOWN * 0.2)).move_to([0.2, -2.5, 0])
        rent = CurvedArrow(cn.get_bottom() + DOWN * 0.1, third.get_right() + RIGHT * 0.1, angle=-0.7, color=RED_, stroke_width=3)
        dt = tag("NOVEMBER 16, 2026", RED_, 14, WHITE_).move_to([-4.4, -2.2, 0])
        dl = label("U.S. Commerce moves to block rented computing power", 13).next_to(dt, DOWN, buff=0.15)
        self.play(FadeOut(sh), FadeIn(third, shift=UP * 0.3), Create(rent), run_time=0.9)
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 7).scale(0.28).move_to(rent.point_from_proportion(0.5))
        self.play(FadeIn(dt), FadeIn(dl), Create(x), run_time=0.8)
        self.at(0.66)
        self.wipe()
        # supply chain
        chain = VGroup()
        items = [("Design", "NVIDIA", chip(0.9, "", GREEN, 6, 3)), ("Manufacturing", "TSMC, Taiwan", VGroup(
            Rectangle(width=1.2, height=0.7, fill_color="#2B333B", fill_opacity=1, stroke_color=GREY_, stroke_width=1.5),
            Polygon([-0.6, 0.35, 0], [-0.3, 0.7, 0], [-0.3, 0.35, 0], [0, 0.7, 0], [0, 0.35, 0], [0.3, 0.7, 0], [0.3, 0.35, 0],
                    fill_color="#2B333B", fill_opacity=1, stroke_color=GREY_, stroke_width=1.5))),
                 ("Memory + packaging", "a few suppliers", VGroup(*[Rectangle(width=0.9, height=0.16, fill_color=c, fill_opacity=1, stroke_width=0)
                                                                    for c in (BLUE_, TEAL_, PURPLE_)]).arrange(DOWN, buff=0.06)),
                 ("AI systems", "racks and data centers", server_rack(0.7, 4))]
        for i, (a, b, ic) in enumerate(items):
            p = panel(2.8, 2.9, 0.16, PANEL, AMBER if i == 1 else LINE, 3 if i == 1 else 1.5).move_to([-4.8 + 3.2 * i, 0.2, 0])
            ic.move_to(p.get_center() + UP * 0.45)
            t = VGroup(T(a, 18, WHITE_, BOLD), T(b, 14, AMBER if i == 1 else GREY_)).arrange(DOWN, buff=0.07).move_to(p.get_bottom() + UP * 0.6)
            chain.add(VGroup(p, ic, t))
        arrs = VGroup(*[arrow(chain[i][0].get_right(), chain[i + 1][0].get_left(), GREY_, 3, 0.14) for i in range(3)])
        head = headline("NVIDIA does not manufacture its own chips", 30).move_to([0, 2.85, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in chain], lag_ratio=0.25), FadeIn(arrs),
                  run_time=1.8)
        dep = tag("a small number of suppliers", AMBER, 14).move_to([0, -2.4, 0])
        self.play(FadeIn(dep, scale=0.8), Indicate(chain[1][0], color=AMBER, scale_factor=1.04), run_time=max(0.5, self.left() - 0.5))


class CH09_SC03(DocScene):
    def build(self):
        ht = at_left(title_block("ELECTRICITY USED BY DATA CENTERS", "Terawatt hours per year", size=28), 2.8)
        bc = BarChart([415, 945], ["2024 estimate", "2030 projection"], 5.0, 3.9, [GREEN, AMBER], 1050, "{:.0f}", 0.5, 20).move_to([-3.2, -0.8, 0])
        src = label("source: International Energy Agency", 12, GREY_D).move_to([-3.2, -3.4, 0])
        self.play(FadeIn(ht), FadeIn(bc.base), FadeIn(src), run_time=0.7)
        self.play(bc.grow(0), run_time=1.2)
        sh = VGroup(T("about 1.5%", 34, WHITE_, BOLD), label("of the world's electricity", 16)).arrange(DOWN, buff=0.08).move_to([3.2, 1.4, 0])
        bolts = VGroup(*[bolt(0.5) for _ in range(6)]).arrange(RIGHT, buff=0.2).next_to(sh, DOWN, buff=0.35)
        self.play(FadeIn(sh, shift=LEFT * 0.3), LaggedStart(*[FadeIn(b, scale=1.6) for b in bolts], lag_ratio=0.1), run_time=1.0)
        self.at(0.5)
        self.play(bc.grow(1), run_time=1.6)
        dbl = tag("more than double", AMBER, 15).next_to(bc.bars[1], RIGHT, buff=0.25)
        self.play(FadeIn(dbl, scale=0.8), run_time=0.5)
        self.at(0.72)
        sc = VGroup()
        icons = [bolt(0.6), VGroup(*[Line(LEFT * 0.3, RIGHT * 0.3).set_stroke(BLUE_, 4).rotate(a) for a in (0, PI / 3, -PI / 3)]),
                 VGroup(Line(DOWN * 0.35, UP * 0.35).set_stroke(GREY_L, 4), Line(LEFT * 0.3 + UP * 0.2, RIGHT * 0.3 + UP * 0.2).set_stroke(GREY_L, 4),
                        Line(LEFT * 0.22, RIGHT * 0.22).set_stroke(GREY_L, 4))]
        for i, (n, ic) in enumerate(zip(("power", "cooling", "grid connections"), icons)):
            ic.move_to([1.8 + i * 1.9, -1.4, 0])
            sc.add(VGroup(ic, T(n, 15, WHITE_, BOLD).next_to(ic, DOWN, buff=0.2)))
        sl = label("becoming as scarce as the chips", 16, AMBER).move_to([3.7, -2.9, 0])
        self.play(FadeOut(bolts), LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in sc], lag_ratio=0.25), run_time=1.2)
        self.play(FadeIn(sl), run_time=max(0.4, self.left() - 0.5))


class CH09_SC03B(DocScene):
    def build(self):
        head = headline("The next decade is still being decided", 32).move_to([0, 2.9, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=0.7)
        P = [np.array([-4.6, 0.0, 0]), np.array([0, 0.0, 0]), np.array([4.6, 0.0, 0])]
        fr = [panel(4.1, 4.4, 0.18).move_to(p) for p in P]
        # 1 AI factories
        fac = datacenter(3, 4).scale(0.62).move_to(P[0] + UP * 0.6)
        t0 = VGroup(T("Giant shared facilities", 18, WHITE_, BOLD), T("what NVIDIA calls AI factories", 13, GREY_)).arrange(DOWN, buff=0.07
                                                                                                                      ).move_to(fr[0].get_bottom() + UP * 0.6)
        self.at(0.12)
        self.play(FadeIn(fr[0]), LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in fac], lag_ratio=0.05), FadeIn(t0), run_time=1.3)
        for i, r in enumerate(fac):
            blink(r.leds, 4, i)
        # 2 sovereign compute
        self.at(0.36)
        border = RoundedRectangle(width=3.2, height=2.3, corner_radius=0.3, stroke_color=BLUE_, stroke_width=3).move_to(P[1] + UP * 0.65)
        border = DashedVMobject(border, num_dashes=40)
        gov = VGroup(Polygon([-0.6, 0.25, 0], [0.6, 0.25, 0], [0, 0.65, 0], fill_color=GREY_L, fill_opacity=1, stroke_width=0),
                     *[Rectangle(width=0.12, height=0.5, fill_color=GREY_L, fill_opacity=1, stroke_width=0).move_to([x, -0.02, 0]) for x in (-0.4, -0.13, 0.13, 0.4)],
                     Rectangle(width=1.3, height=0.1, fill_color=GREY_L, fill_opacity=1, stroke_width=0).move_to([0, -0.32, 0])).move_to(P[1] + UP * 1.0 + LEFT * 0.7)
        rk = VGroup(*[server_rack(0.5, 3, seed=i + 9) for i in range(2)]).arrange(RIGHT, buff=0.1).move_to(P[1] + UP * 0.45 + RIGHT * 0.75)
        t1 = VGroup(T("National computing", 18, WHITE_, BOLD), T("built inside a country's own borders", 13, GREY_)).arrange(DOWN, buff=0.07
                                                                                                                       ).move_to(fr[1].get_bottom() + UP * 0.6)
        self.play(FadeIn(fr[1]), Create(border), FadeIn(gov), FadeIn(rk), FadeIn(t1), run_time=1.3)
        # 3 inference shift
        self.at(0.58)
        big = chip(1.2, "", GREEN, 7, 3).move_to(P[2] + UP * 1.1 + LEFT * 0.9)
        smalls = VGroup(*[chip(0.42, "", [BLUE_, AMBER, TEAL_, PURPLE_][i % 4], 4, i + 50) for i in range(9)]).arrange_in_grid(3, 3, buff=0.1
                                                                                                                             ).move_to(P[2] + UP * 0.9 + RIGHT * 0.85)
        ar = arrow(big.get_right() + RIGHT * 0.05, smalls.get_left() + LEFT * 0.05, GREY_, 3, 0.14)
        lb = VGroup(label("training", 12).next_to(big, DOWN, buff=0.12), label("running models", 12).next_to(smalls, DOWN, buff=0.12))
        t2 = VGroup(T("Cheaper, specialized chips", 18, WHITE_, BOLD), T("an opening as work shifts to inference", 13, GREY_)).arrange(DOWN, buff=0.07
                                                                                                                                  ).move_to(fr[2].get_bottom() + UP * 0.6)
        self.play(FadeIn(fr[2]), FadeIn(big), FadeIn(lb[0]), FadeIn(t2), run_time=0.9)
        self.play(GrowArrow(ar), LaggedStart(*[FadeIn(s, scale=0.4) for s in smalls], lag_ratio=0.08), FadeIn(lb[1]), run_time=1.4)
        self.at(0.84)
        fin = label("it will not look like the last one", 18, GREEN_L).move_to([0, -3.0, 0])
        self.play(FadeIn(fin, shift=UP * 0.2), *[Indicate(f, color=GREEN, scale_factor=1.02) for f in fr], run_time=max(0.5, self.left() - 0.5))


class CH09_SC04(DocScene):
    def build(self):
        fl = floor_line(FW, -3.0)
        stage = RoundedRectangle(width=5.6, height=0.3, corner_radius=0.05, fill_color="#20262C", fill_opacity=1, stroke_color=LINE,
                                 stroke_width=1.5).move_to([-3.4, -2.85, 0])
        spot = Polygon([-3.4, 3.9, 0], [-1.6, -2.7, 0], [-5.2, -2.7, 0], fill_color=WHITE_, fill_opacity=0.05, stroke_width=0)
        j = jensen(1.0).stand([-3.4, -2.7, 0])
        dt = tag("NOVEMBER 12, 2026").move_to([3.4, 2.7, 0])
        l1 = VGroup(T("Jensen Huang resigns", 28, WHITE_, BOLD), T("as chief executive", 28, WHITE_, BOLD),
                    T("after 33 years", 20, GREY_L)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([3.4, 1.3, 0])
        src = label("announced by NVIDIA", 13, GREY_).next_to(l1, DOWN, buff=0.2, aligned_edge=LEFT)
        self.play(Create(fl), FadeIn(stage), FadeIn(spot), FadeIn(j), run_time=1.0)
        self.play(FadeIn(dt, shift=DOWN * 0.2), run_time=0.5)
        self.play(FadeIn(l1, shift=LEFT * 0.3), FadeIn(src), run_time=0.9)
        tl = Timeline(1993, 2026, 5.2, -0.9, 1, 33)
        tl.shift(RIGHT * 3.4)
        bar = Line(tl.axis.get_start(), tl.axis.get_end()).set_stroke(GREEN, 6)
        a_, b_ = T("1993", 14, GREY_L).next_to(tl.axis.get_start(), DOWN, buff=0.2), T("2026", 14, GREY_L).next_to(tl.axis.get_end(), DOWN, buff=0.2)
        self.play(FadeIn(tl.axis), FadeIn(a_), FadeIn(b_), Create(bar), run_time=1.6)
        self.at(0.34)
        self.play(j.walking([-3.0, 0, 0], 2.4), spot.animate.set_opacity(0.02), run_time=2.4)
        self.play(FadeOut(j), run_time=0.4)
        ck = Person(skin="#F0CDAA", hair="#B9925A", top="#2B3A55", legs="#1F2A33", hair_style="long", scale=1.0).stand([-3.4, -2.7, 0])
        cn = VGroup(T("Colette Kress", 17, WHITE_, BOLD), T("finance chief, named interim CEO", 13, GREY_)).arrange(DOWN, buff=0.05).next_to(ck, UP, buff=0.15)
        self.play(FadeIn(ck, shift=RIGHT * 0.5), FadeIn(cn), spot.animate.set_opacity(0.05), run_time=0.9)
        self.at(0.6)
        # market value
        self.play(FadeOut(VGroup(l1, src, tl.axis, a_, b_, bar, dt)), run_time=0.5)
        ch = LineChart([0, 1, 2, 3, 4, 5, 6], [4.6, 5.0, 4.9, 5.2, 5.55, 4.6, 3.85], 5.0, 2.8, AMBER, 6.0,
                       xlabels=[(0, "late 2025"), (6, "mid Nov 2026")], ylabels=[(4, "$4T"), (5, "$5T")])
        ch.move_to([3.3, 0.9, 0])
        ct = label("market value (shape only, approximate)", 12, GREY_).next_to(ch, UP, buff=0.15)
        self.play(FadeIn(ch.axes), FadeIn(ch.labels), FadeIn(ct), run_time=0.5)
        self.play(Create(ch.path, rate_func=linear), FadeIn(ch.area), run_time=1.6)
        u4 = tag("somewhere under $4 trillion", AMBER, 14).move_to([3.4, -1.3, 0])
        self.play(FadeIn(u4, scale=0.8), run_time=0.5)
        q = VGroup(T("Can what was built", 22, WHITE_, BOLD), T("outlast the person who built it?", 22, GREEN, BOLD)).arrange(DOWN, buff=0.08).move_to([3.4, -2.4, 0])
        self.play(FadeIn(q, shift=UP * 0.2), run_time=max(0.5, self.left() - 0.5))


class CH09_SC05(DocScene):
    def build(self):
        # fast chips that are gone
        row = VGroup(*[chip(0.95, n, c, 6, i, die=False, text_size=12) for i, (n, c) in enumerate((("3dfx", RED_), ("S3", BLUE_), ("Rendition", TEAL_),
                                                                                                 ("Matrox", PURPLE_), ("", GREY_D), ("", GREY_D), ("", GREY_D)))])
        row.arrange(RIGHT, buff=0.35).move_to([0, 1.2, 0])
        t1 = headline("Plenty of companies built fast chips", 32).move_to([0, 2.8, 0])
        self.play(FadeIn(t1, shift=DOWN * 0.2), LaggedStart(*[FadeIn(c, scale=0.6) for c in row], lag_ratio=0.08), run_time=1.4)
        self.play(LaggedStart(*[c.animate.fade(0.8) for c in row], lag_ratio=0.15), run_time=2.0)
        gone = label("most have left the graphics chip race", 16).next_to(row, DOWN, buff=0.3)
        self.play(FadeIn(gone), run_time=0.4)
        self.at(0.26)
        self.wipe()
        # the long bet
        tl = Timeline(1993, 2026, 12.0, -1.6, 1, 5)
        self.play(Create(tl.axis), FadeIn(tl.ticks), FadeIn(tl.years), run_time=0.9)
        evs = [tl.event(1993, "founded", GREY_L, 0.7, 14), tl.event(1997, "RIVA 128", GREY_L, 1.5, 14), tl.event(2006, "CUDA", GREEN, 0.7, 14),
               tl.event(2012, "AlexNet", GREEN, 1.5, 14), tl.event(2022, "generative AI", GREEN, 0.7, 14)]
        self.play(LaggedStart(*[tl.show_event(e) for e in evs], lag_ratio=0.35), run_time=3.0)
        doubt = Rectangle(width=tl.x(2012) - tl.x(2006), height=0.3, fill_color=AMBER, fill_opacity=0.5, stroke_width=0
                          ).move_to([(tl.x(2006) + tl.x(2012)) / 2, -2.45, 0])
        dl = label("the years it looked like a mistake", 14, AMBER).next_to(doubt, DOWN, buff=0.12)
        self.play(GrowFromEdge(doubt, LEFT), FadeIn(dl), run_time=1.0)
        words = VGroup(*[tag(w, GREEN, 16) for w in ("parallel", "programmable", "open to anyone willing to learn it")]).arrange(RIGHT, buff=0.3
                                                                                                                              ).move_to([0, 2.6, 0])
        bet = label("a bet on a different way of computing", 18).next_to(words, DOWN, buff=0.25)
        self.at(0.56)
        self.play(LaggedStart(*[FadeIn(w, scale=0.7) for w in words], lag_ratio=0.4), FadeIn(bet), run_time=1.8)
        self.at(0.8)
        self.wipe()
        a = T("The chip was the product.", 44, WHITE_, BOLD, font=FONT_DISPLAY)
        b = T("The patience was the strategy.", 44, GREEN, BOLD, font=FONT_DISPLAY)
        g = VGroup(a, b).arrange(DOWN, buff=0.3)
        c = chip(1.1, "", GREEN, 7, 3).next_to(g, UP, buff=0.6)
        gl = glow(c[1], GREEN, 6, 36, 0.06)
        self.play(FadeIn(gl), FadeIn(c, scale=0.7), run_time=0.6)
        self.play(FadeIn(a, shift=UP * 0.3), run_time=0.8)
        self.play(FadeIn(b, shift=UP * 0.3), run_time=0.8)
        self.play(gl.animate.scale(1.15), rate_func=there_and_back, run_time=max(0.5, self.left() - 0.5))
