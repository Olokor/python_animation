"""scenes_long.py - "The Math Behind the Careful Bet", long form (16:9). Charts, equations, props.

Every scene extends RS (rscene.py): BED picks the background bed, self.cue("pop") adds
a sound effect at that moment. Narration lines drive the clock. ASCII only. No promotions.
"""
from rscene import *  # noqa: F401,F403
from plotlib import *  # noqa: F401,F403


def freeze(m):
    m.clear_updaters()
    return m


def L(text, size=30, color=None, weight=BOLD):
    return T(text, size, color or INK, weight=weight)


def loss(n):
    return (8.8e13 / n) ** 0.076


# ================================================================ 1  hook
class M01Hook(RS):
    BED = "market"

    def construct(self):
        tk = ticker("ANT", "$83.00").scale(1.3).move_to([0, 1.9, 0])
        date = chip("PRICED  NOV 18, 2026", C_AMBER, 24).next_to(tk, DOWN, buff=0.3)
        self.say("m1_a")
        self.span(0.0, 0.4, FadeIn(tk, scale=0.85), FadeIn(date))
        self.cue("bell", 0.2)
        self.finish_line(0.2)

        self.say("m1_b")
        self.play(FadeOut(tk), FadeOut(date), run_time=0.4)
        tr = ValueTracker(0.0)
        big = counter(tr, "$%.1f trillion", 112, C_AMBER, [0, 0.5, 0])
        sub = L("market value at the end of day one", 34, MUTED, NORMAL).move_to([0, -1.0, 0])
        self.add(big)
        self.cue("swell")
        self.span(0.05, 0.75, tr.animate.set_value(1.8))
        freeze(big)
        self.cue("ding", 0.0)
        self.span(0.75, 0.95, FadeIn(sub))
        self.finish_line(0.2)

        self.say("m1_c")
        self.play(FadeOut(big), FadeOut(sub), run_time=0.4)
        y = 0.2
        line = Line([-5.2, y, 0], [5.2, y, 0]).set_stroke(MUTED, 5)
        d1 = Dot([-5.2, y, 0], radius=0.18, color=C_CYAN)
        d2 = Dot([5.2, y, 0], radius=0.18, color=C_AMBER)
        t1 = VGroup(L("2021", 44, C_CYAN), L("founded by", 26, MUTED, NORMAL), L("11 researchers", 30, INK)).arrange(DOWN, buff=0.12).next_to(d1, DOWN, buff=0.4, aligned_edge=LEFT)
        t2 = VGroup(L("2026", 44, C_AMBER), L("market value", 26, MUTED, NORMAL), L("$1.8 trillion", 30, INK)).arrange(DOWN, buff=0.12).next_to(d2, DOWN, buff=0.4, aligned_edge=RIGHT)
        five = chip("5 YEARS", C_VIOLET, 30).move_to([0, y + 0.9, 0])
        self.span(0.0, 0.3, Create(line), FadeIn(d1), FadeIn(t1))
        self.cue("whoosh")
        self.span(0.4, 0.8, FadeIn(d2), FadeIn(t2), FadeIn(five, shift=DOWN * 0.3))
        self.cue("pop", 0.0)
        self.finish_line(0.2)

        self.say("m1_d")
        self.play(FadeOut(VGroup(line, d1, d2, t1, t2, five)), run_time=0.4)
        q1 = fit(L("How does a company built around caution", 44), max_w=12.4).move_to([0, 1.5, 0])
        q2 = fit(L("reach a trillion dollar valuation", 44), max_w=12.4).next_to(q1, DOWN, buff=0.2)
        q3 = L("in five years?", 60, C_AMBER).next_to(q2, DOWN, buff=0.3)
        ch = chip("LET US DO THE MATH", ACCENT, 30).next_to(q3, DOWN, buff=0.7)
        self.span(0.0, 0.5, FadeIn(q1, shift=UP * 0.2), FadeIn(q2, shift=UP * 0.2))
        self.span(0.5, 0.75, FadeIn(q3, scale=0.9))
        self.span(0.8, 0.98, FadeIn(ch, scale=0.9))
        self.cue("click", 0.0)
        self.finish_line(0.5)


# ================================================================ 2  scaling law
class M02Scaling(RS):
    BED = "lab"

    def construct(self):
        tag = sec_tag(2, "THE CHART THAT STARTED IT")
        ns = np.geomspace(1e5, 1e9, 70)
        ls = [loss(n) for n in ns]

        # linear chart
        cl = Chart(8.4, 4.2, xr=(0, 1e9), yr=(2, 5), xlabel="model size (parameters)", ylabel="test loss",
                   xticks=[(0, "0"), (2.5e8, "250M"), (5e8, "500M"), (7.5e8, "750M"), (1e9, "1B")],
                   yticks=[(2, "2"), (3, "3"), (4, "4"), (5, "5")]).move_to([-1.9, -0.25, 0])
        curve_l = cl.curve(ns, ls, C_CYAN, 6)
        who = note("Kaplan et al., 2020 - fitted law", 22).move_to([-1.9, 2.45, 0])

        self.add(tag)
        self.say("m2_a")
        self.span(0.0, 0.35, FadeIn(cl), FadeIn(who))
        self.span(0.4, 0.95, Create(curve_l))
        self.finish_line(0.15)

        self.say("m2_b")
        flat = chip("bends and flattens", C_AMBER, 24).move_to([1.2, 1.2, 0])
        self.span(0.0, 0.25, FadeIn(flat, shift=DOWN * 0.2))
        # log-log chart
        xt = [(1e5, "100K"), (1e6, "1M"), (1e7, "10M"), (1e8, "100M"), (1e9, "1B"), (1e10, "10B"), (1e11, "100B")]
        cg = Chart(8.4, 4.2, xr=(1e5, 1e11), yr=(1.5, 5), xlog=True, ylog=True, xlabel="model size (parameters, log scale)",
                   ylabel="test loss (log scale)", xticks=xt, yticks=[(2, "2"), (3, "3"), (4, "4"), (5, "5")], tick_size=18).move_to([-1.9, -0.25, 0])
        curve_g = cg.curve(ns, ls, C_CYAN, 6)
        self.span(0.3, 0.55, FadeOut(VGroup(cl, curve_l, flat)))
        self.cue("whoosh")
        self.span(0.55, 0.75, FadeIn(cg))
        self.span(0.75, 1.0, Create(curve_g))
        self.finish_line(0.15)

        self.say("m2_c")
        nl = VGroup(chip("POWER LAW", C_GREEN, 30), note("straight on log axes", 22)).arrange(DOWN, buff=0.12).move_to([4.85, 2.55, 0])
        eq = fit(VGroup(L("loss ~ N ^ -0.076", 34, C_AMBER), note("N = number of parameters", 22)).arrange(DOWN, buff=0.15), max_w=3.9).move_to([4.85, 1.2, 0])
        # slope triangle between 1M and 10M
        a = cg.c2p(1e6, loss(1e6))
        b = cg.c2p(1e7, loss(1e6))
        c = cg.c2p(1e7, loss(1e7))
        h = DashedLine(a, b).set_stroke(C_AMBER, 4)
        v = DashedLine(b, c).set_stroke(C_AMBER, 4)
        tx = L("x 10", 24, C_AMBER).next_to(h, UP, buff=0.08)
        ty = L("x 0.84", 24, C_AMBER).next_to(v, RIGHT, buff=0.1)
        self.span(0.0, 0.3, FadeIn(nl, shift=DOWN * 0.2))
        self.span(0.3, 0.7, FadeIn(eq))
        self.span(0.7, 0.98, Create(h), Create(v), FadeIn(tx), FadeIn(ty))
        self.finish_line(0.15)

        self.say("m2_d")
        big = fit(VGroup(L("10x bigger model", 34), L("-16% loss", 56, C_GREEN)).arrange(DOWN, buff=0.15), max_w=3.9).move_to([4.85, -0.6, 0])
        sm = fit(chip("small exponent, smooth fall", C_CYAN, 22), max_w=3.9).move_to([4.85, -1.9, 0])
        self.span(0.0, 0.5, FadeIn(big, scale=0.9))
        self.cue("ding", 0.0)
        self.span(0.55, 0.9, FadeIn(sm))
        self.finish_line(0.15)

        self.say("m2_e")
        ns2 = np.geomspace(1e9, 1e11, 30)
        fc = cg.curve(ns2, [loss(n) for n in ns2], C_AMBER, 6)
        fc = DashedVMobject(fc, num_dashes=30)
        tg = chip("FORECAST BEFORE YOU SPEND", C_AMBER, 24).move_to(cg.c2p(1.5e8, 1.9))
        self.span(0.0, 0.6, Create(fc))
        self.span(0.5, 0.8, FadeIn(tg, scale=0.9))
        self.cue("sparkle", 0.0)
        self.finish_line(0.5)


# ================================================================ 3  the gap
class M03Gap(RS):
    BED = "tense"

    def construct(self):
        tag = sec_tag(3, "THE GAP")
        self.add(tag)
        ch = Chart(6.6, 4.2, xr=(0, 2), yr=(1, 1000), ylog=True, ylabel="parameters (log scale)",
                   yticks=[(1, "1B"), (10, "10B"), (100, "100B"), (1000, "1T")]).move_to([-1.6, -0.2, 0])
        base = ch.c2p(0, 1)[1]

        def bar(xc, val, col):
            x0 = ch.c2p(xc - 0.28, 1)[0]
            x1 = ch.c2p(xc + 0.28, 1)[0]
            top = ch.c2p(xc, val)[1]
            r = Rectangle(width=x1 - x0, height=max(0.05, top - base)).set_fill(col, 0.95).set_stroke(width=0)
            r.move_to([(x0 + x1) / 2.0, base + r.height / 2.0, 0])
            return r

        b1 = bar(0.55, 1.5, C_STEEL)
        b2 = bar(1.45, 175, C_AMBER)
        l1 = VGroup(L("GPT-2", 28), note("1.5 billion", 24)).arrange(DOWN, buff=0.08).next_to(b1, DOWN, buff=0.25)
        l2 = VGroup(L("GPT-3", 28), note("175 billion", 24)).arrange(DOWN, buff=0.08).next_to(b2, DOWN, buff=0.25)
        x117 = L("x 117", 80, C_AMBER).move_to([4.6, 0.9, 0])
        sub = fit(note("roughly a hundred times larger", 26), max_w=4.4).next_to(x117, DOWN, buff=0.2)

        self.say("m3_a")
        self.span(0.0, 0.3, FadeIn(ch))
        self.span(0.25, 0.5, GrowFromEdge(b1, DOWN), FadeIn(l1))
        self.span(0.5, 0.8, GrowFromEdge(b2, DOWN), FadeIn(l2))
        self.cue("thud", 0.0)
        self.span(0.8, 0.98, FadeIn(x117, scale=0.85), FadeIn(sub))
        self.finish_line(0.2)

        self.say("m3_b")
        self.play(FadeOut(VGroup(ch, b1, b2, l1, l2, x117, sub)), run_time=0.4)
        cg = Chart(8.6, 4.2, xr=(0, 10), yr=(0, 10), xlabel="time", ylabel="level").move_to([-0.8, -0.2, 0])
        ts = np.linspace(0, 10, 60)
        cap = [0.4 + 0.9 * t ** 1.35 / 10 ** 0.35 for t in ts]
        und = [0.4 + 0.35 * t for t in ts]
        c_cap = cg.curve(ts, cap, C_AMBER, 7)
        c_und = cg.curve(ts, und, C_CYAN, 7)
        n1 = L("what models can do", 26, C_AMBER).move_to(cg.c2p(6.2, 8.9)).shift(LEFT * 0.5)
        n2 = L("what we can explain", 26, C_CYAN).move_to(cg.c2p(7.0, 2.2)).shift(DOWN * 0.7)
        self.span(0.0, 0.3, FadeIn(cg))
        self.span(0.3, 0.7, Create(c_cap), FadeIn(n1))
        self.span(0.7, 0.98, Create(c_und), FadeIn(n2))
        self.finish_line(0.2)

        self.say("m3_c")
        pts_top = [cg.c2p(t, c) for t, c in zip(ts, cap)]
        pts_bot = [cg.c2p(t, u) for t, u in zip(ts, und)][::-1]
        gap = Polygon(*(pts_top + pts_bot)).set_fill(C_RED, 0.28).set_stroke(width=0)
        gl = chip("THE GAP KEEPS WIDENING", C_RED, 26).move_to(cg.c2p(6.2, 6.4))
        ill = note("illustrative sketch, not measured data", 20).next_to(cg, DOWN, buff=0.95)
        self.span(0.0, 0.5, FadeIn(gap))
        self.cue("buzz", 0.1)
        self.span(0.5, 0.85, FadeIn(gl, scale=0.9), FadeIn(ill))
        self.finish_line(0.2)

        self.say("m3_d")
        self.play(FadeOut(VGroup(cg, c_cap, c_und, n1, n2, gap, gl, ill)), run_time=0.4)
        door_ = door(1.7, 2.6, lines=False).move_to([-4.2, -0.2, 0])
        crowd_ = VGroup(*[dot_person(C_STEEL, 1.15) for _ in range(11)]).arrange(RIGHT, buff=0.14).move_to([0.2, -0.6, 0])
        t1 = chip("END OF 2020  -  THEY LEAVE", C_AMBER, 26).move_to([0.2, 1.6, 0])
        t2 = VGroup(L("2021", 40, C_AMBER), L("Anthropic is founded", 34), note("as a public benefit corporation", 24)).arrange(DOWN, buff=0.15).move_to([0.2, -2.5, 0])
        self.span(0.0, 0.25, FadeIn(door_), FadeIn(t1))
        self.span(0.2, 0.65, LaggedStart(*[FadeIn(p, shift=RIGHT * 0.5) for p in crowd_], lag_ratio=0.1))
        self.cue("whoosh", 0.0)
        self.span(0.7, 0.98, FadeIn(t2, shift=UP * 0.2))
        self.finish_line(0.5)


# ================================================================ 4  capital
class M04Capital(RS):
    BED = "warm"

    def construct(self):
        tag = sec_tag(4, "THE COST OF CLOSING THE GAP")
        self.add(tag)
        yt = [(0.1, "$100M"), (1, "$1B"), (10, "$10B"), (100, "$100B")]
        xt = [(y + 0.5, str(y)) for y in range(2021, 2027)]
        ch = Chart(9.0, 4.4, xr=(2021, 2027.2), yr=(0.1, 150), ylog=True, xticks=xt, yticks=yt, ylabel="money raised (log scale)").move_to([-1.0, -0.2, 0])
        pts = [(2021.6, 0.124, "$124M", C_CYAN), (2022.3, 0.58, "$580M", C_VIOLET), (2023.7, 4.0, "up to $4B", C_GREEN),
               (2026.45, 65.0, "$65B", C_AMBER), (2026.9, 81.0, "$81B IPO", C_RED)]
        dots = [ch.dot(x, y, c, 0.13) for x, y, _, c in pts]
        labs = []
        offs = [(0.95, 0.05), (0.95, -0.05), (1.1, -0.1), (-0.1, 0.5), (0.2, -0.5)]
        for (x, y, s, c), o in zip(pts, offs):
            t = L(s, 26, c).move_to(ch.c2p(x, y) + np.array([o[0], o[1], 0]))
            labs.append(t)
        segs = [Line(dots[i].get_center(), dots[i + 1].get_center()).set_stroke(MUTED, 4) for i in range(4)]

        self.say("m4_a")
        self.span(0.0, 0.5, FadeIn(ch))
        self.finish_line(0.15)

        self.say("m4_b")
        self.span(0.0, 0.4, FadeIn(dots[0], scale=0.5), FadeIn(labs[0]))
        self.cue("pop", 0.0)
        self.span(0.45, 0.9, Create(segs[0]), FadeIn(dots[1], scale=0.5), FadeIn(labs[1]))
        self.cue("pop", 0.0)
        self.finish_line(0.15)

        self.say("m4_c")
        self.span(0.0, 0.2, Indicate(labs[1], color=C_RED))
        self.cue("crack", 0.0)
        self.span(0.4, 0.9, Create(segs[1]), FadeIn(dots[2], scale=0.5), FadeIn(labs[2]))
        self.cue("pop", 0.0)
        self.finish_line(0.15)

        self.say("m4_d")
        self.span(0.0, 0.6, Create(segs[2]), FadeIn(dots[3], scale=0.5), FadeIn(labs[3]))
        self.cue("ding", 0.0)
        val = chip("valued at $965B", C_AMBER, 24).move_to(ch.c2p(2024.6, 110))
        self.span(0.6, 0.9, FadeIn(val))
        self.span(0.85, 1.0, Create(segs[3]), FadeIn(dots[4], scale=0.5), FadeIn(labs[4]))
        self.finish_line(0.15)

        self.say("m4_e")
        mul = [("x 4.7", 0), ("x 6.9", 1), ("x 16", 2)]
        chips_ = VGroup()
        for s, i in mul:
            c = chip(s, MUTED, 22, fill=False)
            c.move_to((dots[i].get_center() + dots[i + 1].get_center()) / 2 + UP * 0.3 + LEFT * 0.85)
            chips_.add(c)
        big = VGroup(L("x 524", 84, C_AMBER), note("first check to the $65B round", 24)).arrange(DOWN, buff=0.1).move_to([4.9, -0.9, 0])
        self.span(0.0, 0.5, LaggedStart(*[FadeIn(c, scale=0.8) for c in chips_], lag_ratio=0.4))
        self.span(0.55, 0.95, FadeIn(big, scale=0.85))
        self.cue("drum", 0.0)
        self.finish_line(0.5)


# ================================================================ 5  principles
class M05Principles(RS):
    BED = "lab"

    def construct(self):
        tag = sec_tag(5, "A SAFER WAY TO SCALE")
        self.add(tag)
        # cost chart (right)
        cc = Chart(5.4, 3.6, xr=(0, 10), yr=(0, 10), xlabel="amount of feedback needed", ylabel="cost").move_to([3.8, -0.4, 0])
        xs = np.linspace(0, 10, 40)
        human = cc.curve(xs, [0.6 + 0.85 * x for x in xs], C_RED, 6)
        machine = cc.curve(xs, [4.2 * np.exp(-0.18 * x) + 0.9 + 0.12 * x for x in xs], C_GREEN, 6)
        lh = fit(L("people: cost climbs", 24, C_RED), max_w=4.6).move_to(cc.c2p(3.2, 9.4))
        lm = fit(L("self-critique: cost falls", 24, C_GREEN), max_w=4.6).move_to(cc.c2p(5.5, 0.35)).shift(DOWN * 0.15)
        ill = note("illustrative, not measured", 20).move_to([3.8, -3.15, 0])
        # people queue (left, scene a)
        ppl = VGroup(*[dot_person(C_STEEL, 1.1) for _ in range(6)]).arrange(RIGHT, buff=0.22).move_to([-3.6, -0.3, 0])
        ans = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.5, height=0.62).set_fill("#EAD9B5", 1).set_stroke(width=0) for _ in range(6)]).arrange(RIGHT, buff=0.46).next_to(ppl, UP, buff=0.5)
        lab1 = L("people read and rank answers", 28).next_to(ans, UP, buff=0.35)
        slow = chip("SLOW  +  EXPENSIVE", C_RED, 24).next_to(ppl, DOWN, buff=0.5)

        self.say("m5_a")
        self.span(0.0, 0.3, FadeIn(ans), FadeIn(lab1))
        self.span(0.25, 0.6, LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in ppl], lag_ratio=0.15))
        self.span(0.6, 0.8, FadeIn(slow))
        self.span(0.75, 1.0, FadeIn(cc), Create(human), FadeIn(lh))
        self.cue("tick", 0.0)
        self.finish_line(0.2)

        self.say("m5_b")
        self.play(FadeOut(VGroup(ans, lab1, ppl, slow)), run_time=0.4)
        nodes, arrows = loop_diagram(["draft", "critique", "revise"], radius=1.5, size=24)
        grp = VGroup(nodes, arrows).move_to([-3.6, -0.3, 0])
        sc = scroll(["1. be helpful", "2. be honest", "3. avoid harm"], w=2.6, size=18).move_to(grp.get_center()).scale(0.62)
        cap = L("short list of principles", 24, C_AMBER).next_to(grp, UP, buff=0.4)
        self.span(0.0, 0.3, FadeIn(sc), FadeIn(cap))
        self.span(0.3, 0.9, LaggedStart(*[FadeIn(n, scale=0.8) for n in nodes], lag_ratio=0.3), LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.3))
        self.cue("click", 0.0)
        self.finish_line(0.2)

        self.say("m5_c")
        self.span(0.0, 0.6, Create(machine), FadeIn(lm))
        self.cue("ding", 0.3)
        self.span(0.6, 0.95, FadeIn(ill))
        self.finish_line(0.2)

        self.say("m5_d")
        rd = chip("WRITTEN DOWN  =  READABLE  =  ARGUABLE", C_CYAN, 26).move_to([0, -3.3, 0])
        self.span(0.0, 0.6, FadeIn(rd, shift=UP * 0.2), Indicate(sc, color=C_AMBER))
        self.cue("sparkle", 0.0)
        self.finish_line(0.5)


# ================================================================ 6  memory and menu
class M06Memory(RS):
    BED = "bright"

    def construct(self):
        tag = sec_tag(6, "MEMORY, AND A MENU")
        self.add(tag)
        ch = Chart(6.4, 4.2, xr=(0, 3), yr=(0, 110), ylabel="context window (thousand tokens)",
                   yticks=[(0, "0"), (25, "25"), (50, "50"), (75, "75"), (100, "100")]).move_to([-2.3, -0.3, 0])
        base = ch.c2p(0, 0)[1]

        def bar(xc, v, col):
            x0 = ch.c2p(xc - 0.35, 0)[0]
            x1 = ch.c2p(xc + 0.35, 0)[0]
            top = ch.c2p(xc, v)[1]
            r = Rectangle(width=x1 - x0, height=max(0.06, top - base)).set_fill(col, 0.95).set_stroke(width=0)
            r.move_to([(x0 + x1) / 2.0, base + r.height / 2.0, 0])
            return r

        b1 = bar(0.9, 9, C_STEEL)
        b2 = bar(2.1, 100, C_AMBER)
        l1 = VGroup(L("9K", 36), note("May 2023, before", 22)).arrange(DOWN, buff=0.06).next_to(b1, UP, buff=0.15)
        l2 = VGroup(L("100K", 40, C_AMBER), note("about 75,000 words", 22)).arrange(DOWN, buff=0.06).next_to(b2, UP, buff=0.15)
        x11 = L("x 11", 90, C_AMBER).move_to([4.2, 1.0, 0])
        pages = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.5, height=0.64).set_fill("#EAD9B5", 1).set_stroke(width=0) for _ in range(10)]).arrange(RIGHT, buff=0.1).scale(0.9).move_to([4.2, -0.5, 0])
        fit(pages, max_w=3.4)

        self.say("m6_a")
        self.span(0.0, 0.3, FadeIn(ch))
        self.span(0.25, 0.5, GrowFromEdge(b1, DOWN), FadeIn(l1))
        self.span(0.5, 0.85, GrowFromEdge(b2, DOWN), FadeIn(l2))
        self.cue("swell", 0.0)
        self.span(0.85, 1.0, FadeIn(x11, scale=0.85))
        self.finish_line(0.2)

        self.say("m6_b")
        self.span(0.0, 0.5, LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pages], lag_ratio=0.08))
        bc = fit(chip("paragraph  ->  whole contract", C_CYAN, 24), max_w=4.4).move_to([4.2, -1.7, 0])
        self.span(0.5, 0.95, FadeIn(bc))
        self.finish_line(0.2)

        self.say("m6_c")
        self.play(FadeOut(VGroup(ch, b1, b2, l1, l2, x11, pages, bc)), run_time=0.4)
        cv = Chart(7.6, 4.2, xr=(0, 10), yr=(0, 10), xlabel="price per use", ylabel="capability").move_to([-1.4, -0.3, 0])
        xs = np.linspace(0.3, 10, 50)
        curve = cv.curve(xs, [10 * (1 - np.exp(-0.32 * x)) for x in xs], C_CYAN, 6)
        pts = [(1.6, "Haiku", "small and cheap", C_GREEN), (4.6, "Sonnet", "balanced", C_AMBER), (8.6, "Opus", "most capable", C_VIOLET)]
        dts, lbs = [], []
        for x, nm, d, c in pts:
            y = 10 * (1 - np.exp(-0.32 * x))
            dts.append(cv.dot(x, y, c, 0.16))
            lbs.append(VGroup(L(nm, 30, c), note(d, 22)).arrange(DOWN, buff=0.05).move_to(cv.c2p(x, y) + np.array([0.9, -0.75, 0])))
        self.span(0.0, 0.3, FadeIn(cv))
        self.span(0.3, 0.6, Create(curve))
        self.span(0.6, 0.98, LaggedStart(*[AnimationGroup(FadeIn(d, scale=0.4), FadeIn(l)) for d, l in zip(dts, lbs)], lag_ratio=0.4))
        self.cue("pop", 0.0)
        self.finish_line(0.2)

        self.say("m6_d")
        side = VGroup(L("pay more", 36, C_AMBER), L("get more", 36, C_GREEN), note("pick the right spot", 24)).arrange(DOWN, buff=0.2).move_to([4.9, 0.3, 0])
        fit(side, max_w=3.6)
        ill = note("illustrative curve", 20).move_to([-1.4, -3.35, 0])
        self.span(0.0, 0.6, FadeIn(side, shift=LEFT * 0.3))
        self.span(0.6, 0.95, FadeIn(ill))
        self.finish_line(0.5)


# ================================================================ 7  the loop
class M07Loop(RS):
    BED = "lab"

    def construct(self):
        tag = sec_tag(7, "THE LOOP")
        self.add(tag)
        nodes, arrows = loop_diagram(["try", "run tests", "read failure", "try again"], radius=1.5, size=24)
        grp = VGroup(nodes, arrows).move_to([-4.0, -0.3, 0])
        fit(grp, max_w=6.0)
        ch = Chart(6.0, 3.8, xr=(0, 6), yr=(0, 100), xlabel="attempts", ylabel="chance of success (%)",
                   xticks=[(i, str(i)) for i in range(1, 6)], yticks=[(0, "0"), (50, "50"), (100, "100")]).move_to([3.3, -0.2, 0])
        vals = [40.0, 64.0, 78.4, 87.04, 92.22]
        base = ch.c2p(0, 0)[1]
        bars, labs = [], []
        for i, v in enumerate(vals):
            x0 = ch.c2p(i + 1 - 0.3, 0)[0]
            x1 = ch.c2p(i + 1 + 0.3, 0)[0]
            top = ch.c2p(i + 1, v)[1]
            r = Rectangle(width=x1 - x0, height=top - base).set_fill(C_CYAN if i < 4 else C_GREEN, 0.95).set_stroke(width=0)
            r.move_to([(x0 + x1) / 2.0, base + r.height / 2.0, 0])
            bars.append(r)
            labs.append(L("%d%%" % round(v), 24).next_to(r, UP, buff=0.08))
        form = L("1 - 0.6 ^ n", 34, C_AMBER).move_to([3.3, 2.5, 0])

        self.say("m7_a")
        self.span(0.0, 0.8, LaggedStart(*[FadeIn(n, scale=0.8) for n in nodes], lag_ratio=0.3), LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.3))
        self.cue("keys", 0.0)
        self.finish_line(0.2)

        self.say("m7_b")
        self.span(0.0, 0.2, FadeIn(ch), FadeIn(form))
        for i in range(5):
            self.span(0.2 + 0.14 * i, 0.32 + 0.14 * i, GrowFromEdge(bars[i], DOWN), FadeIn(labs[i]))
            self.cue("tick", 0.0)
        self.cue("chime_ok", 0.0)
        self.finish_line(0.2)

        self.say("m7_c")
        cav = VGroup(chip("assumes independent tries", C_AMBER, 22, fill=False), chip("assumes a reliable test", C_AMBER, 22, fill=False)).arrange(DOWN, buff=0.2).move_to([-4.0, -2.9, 0])
        self.span(0.0, 0.6, FadeIn(cav, shift=UP * 0.2))
        self.finish_line(0.2)

        self.say("m7_d")
        self.play(FadeOut(VGroup(ch, form, *bars, *labs, cav, grp)), run_time=0.4)
        c1 = VGroup(L("FEB 2025", 56, C_CYAN), note("research preview", 30)).arrange(DOWN, buff=0.12)
        c2 = VGroup(L("~$2.5B", 92, C_AMBER), note("run rate, a year later", 30)).arrange(DOWN, buff=0.12)
        c3 = VGroup(L("~4%", 92, C_GREEN), note("of public GitHub commits", 30), note("(analyst estimate)", 22)).arrange(DOWN, buff=0.1)
        row = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.7).move_to([0, 0.2, 0])
        fit(row, max_w=12.8)
        self.span(0.0, 0.3, FadeIn(c1, shift=UP * 0.2))
        self.span(0.3, 0.65, FadeIn(c2, shift=UP * 0.2))
        self.cue("ding", 0.0)
        self.span(0.65, 0.95, FadeIn(c3, shift=UP * 0.2))
        self.finish_line(0.5)


# ================================================================ 8  growth
class M08Growth(RS):
    BED = "tense"

    def construct(self):
        tag = sec_tag(8, "THE GROWTH CURVE")
        self.add(tag)
        ms = np.linspace(0, 12, 50)
        rev = [4.0 * 12.5 ** (m / 12.0) for m in ms]
        xt = [(0, "summer 2025"), (6, "6 mo"), (12, "mid 2026")]
        cl = Chart(8.0, 4.2, xr=(0, 12), yr=(0, 55), xticks=xt, yticks=[(0, "$0"), (25, "$25B"), (50, "$50B")], ylabel="annualized run rate").move_to([-1.8, -0.3, 0])
        cur_l = cl.curve(ms, rev, C_AMBER, 7)
        d0 = cl.dot(0, 4, C_CYAN, 0.13)
        d1 = cl.dot(12, 50, C_AMBER, 0.13)
        t0 = L("~$4B", 28, C_CYAN).next_to(d0, UP, buff=0.25).shift(RIGHT * 0.3)
        t1 = L("$50B+", 30, C_AMBER).next_to(d1, LEFT, buff=0.3).shift(DOWN * 0.1)
        note_ = note("reported run rates; path between is modelled at a constant monthly rate", 20).move_to([-1.8, 2.45, 0])

        self.say("m8_a")
        self.span(0.0, 0.2, FadeIn(cl), FadeIn(note_))
        self.span(0.2, 0.4, FadeIn(d0, scale=0.4), FadeIn(t0))
        self.span(0.4, 0.9, Create(cur_l))
        self.span(0.85, 1.0, FadeIn(d1, scale=0.4), FadeIn(t1))
        self.cue("swell", 0.0)
        self.finish_line(0.2)

        self.say("m8_b")
        x12 = L("x 12.5", 84, C_AMBER)
        g = L("+23% / month", 48, C_GREEN)
        side = VGroup(x12, g).arrange(DOWN, buff=0.2).move_to([4.6, 0.8, 0])
        fit(side, max_w=4.0)
        fm = note("12.5 ^ (1/12) = 1.23", 24).next_to(side, DOWN, buff=0.35)
        self.span(0.0, 0.45, FadeIn(x12, scale=0.85))
        self.cue("drum", 0.0)
        self.span(0.45, 0.8, FadeIn(g, shift=UP * 0.2), FadeIn(fm))
        self.finish_line(0.2)

        self.say("m8_c")
        dbl = chip("doubles in ~3.3 months", C_VIOLET, 26).move_to([4.6, -1.5, 0])
        fit(dbl, max_w=4.0)
        cg = Chart(8.0, 4.2, xr=(0, 12), yr=(1, 100), ylog=True, xticks=xt, yticks=[(1, "$1B"), (10, "$10B"), (100, "$100B")], ylabel="run rate (log scale)", tick_size=18).move_to([-1.8, -0.3, 0])
        cur_g = cg.curve(ms, rev, C_AMBER, 7)
        lg = chip("LOG CHART: STRAIGHT LINE", C_CYAN, 24).move_to(cg.c2p(4.6, 38))
        self.span(0.0, 0.3, FadeIn(dbl))
        self.span(0.3, 0.5, FadeOut(VGroup(cl, cur_l, d0, d1, t0, t1)))
        self.cue("whoosh", 0.0)
        self.span(0.5, 0.65, FadeIn(cg))
        self.span(0.65, 0.95, Create(cur_g), FadeIn(lg))
        self.finish_line(0.2)

        self.say("m8_d")
        self.play(FadeOut(VGroup(side, fm, dbl, cg, cur_g, lg, note_)), run_time=0.4)
        ms2 = np.linspace(12, 24, 40)
        c2 = Chart(8.2, 4.4, xr=(0, 24), yr=(1, 1000), ylog=True, xticks=[(0, "summer 2025"), (12, "mid 2026"), (24, "mid 2027")],
                   yticks=[(1, "$1B"), (10, "$10B"), (100, "$100B"), (1000, "$1T")], tick_size=18, ylabel="run rate (log scale)").move_to([-1.7, -0.3, 0])
        past = c2.curve(ms, rev, C_AMBER, 7)
        keep = [50.0 * 1.23 ** (m - 12) for m in ms2]
        g_ = 0.207
        slow, v = [], 50.0
        for m in ms2:
            slow.append(v)
            g_ *= 0.86
            v *= np.exp(g_)
        s_cap = [150.0 / (1 + 2.0 * np.exp(-0.45 * (m - 12))) + 0.0 for m in ms2]
        f1 = DashedVMobject(c2.curve(ms2, keep, C_GREEN, 5), num_dashes=24)
        f2 = DashedVMobject(c2.curve(ms2, slow, C_CYAN, 5), num_dashes=24)
        f3 = DashedVMobject(c2.curve(ms2, s_cap, C_RED, 5), num_dashes=24)
        l1 = L("keeps compounding", 22, C_GREEN).move_to(c2.c2p(24, keep[-1]) + np.array([1.35, 0.0, 0]))
        l2 = L("growth slows", 22, C_CYAN).move_to(c2.c2p(24, slow[-1]) + np.array([1.1, 0.12, 0]))
        l3 = L("flattens out", 22, C_RED).move_to(c2.c2p(24, s_cap[-1]) + np.array([1.0, -0.2, 0]))
        ill = note("illustrative futures, not forecasts", 20).move_to([-1.7, 2.35, 0])
        q = VGroup(L("where does", 34), L("the curve bend?", 36, C_AMBER)).arrange(DOWN, buff=0.12).move_to([5.2, -1.9, 0])
        fit(q, max_w=3.4)
        self.span(0.0, 0.25, FadeIn(c2), Create(past))
        self.span(0.25, 0.7, Create(f1), Create(f2), Create(f3), FadeIn(l1), FadeIn(l2), FadeIn(l3), FadeIn(ill))
        self.span(0.7, 0.98, FadeIn(q, scale=0.9))
        self.cue("click", 0.0)
        self.finish_line(0.5)


# ================================================================ 9  the price of a rule
class M09Price(RS):
    BED = "tense"

    def construct(self):
        tag = sec_tag(9, "THE PRICE OF A RULE")
        self.add(tag)
        # a: four contracts
        hdr = chip("JULY 2025  -  UP TO $200M EACH", C_AMBER, 26).move_to([0, 2.5, 0])
        cons, names = VGroup(), VGroup()
        for i in range(4):
            c = contract(1.6, 2.0, "AI LAB")
            cons.add(c)
        cons.arrange(RIGHT, buff=0.9).move_to([0, 0.2, 0])
        ring = SurroundingRectangle(cons[0], buff=0.15, color=C_AMBER, stroke_width=6)
        nm = L("Anthropic", 30, C_AMBER).next_to(cons[0], DOWN, buff=0.35)

        self.say("m9_a")
        self.span(0.0, 0.2, FadeIn(hdr, shift=DOWN * 0.2))
        self.span(0.2, 0.7, LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cons], lag_ratio=0.25))
        self.cue("paper", 0.0)
        self.span(0.7, 0.98, Create(ring), FadeIn(nm))
        self.finish_line(0.2)

        # b: two limits
        self.say("m9_b")
        self.play(FadeOut(VGroup(hdr, cons, ring, nm)), run_time=0.4)
        cards = VGroup()
        for icon, txt in ((eye_icon(0.6, slash=True), "No mass surveillance\nof Americans"), (cross_icon(0.55, slash=True), "No weapons that choose\ntargets with no human\nin the loop")):
            p = panel(5.6, 3.6, PANEL, LINE_C)
            ic = icon.copy().move_to(p.get_top() + DOWN * 0.95)
            t = L(txt, 28).move_to(p.get_center() + DOWN * 0.55)
            cards.add(VGroup(p, ic, t))
        cards.arrange(RIGHT, buff=0.6).move_to([0, 0.0, 0])
        two = chip("TWO LIMITS", C_RED, 26).move_to([0, 2.7, 0])
        self.span(0.0, 0.2, FadeIn(two))
        self.span(0.2, 0.55, FadeIn(cards[0], shift=RIGHT * 0.3))
        self.cue("click", 0.0)
        self.span(0.55, 0.95, FadeIn(cards[1], shift=LEFT * 0.3))
        self.cue("click", 0.0)
        self.finish_line(0.2)

        # c: the label
        self.say("m9_c")
        self.play(FadeOut(VGroup(two, cards)), run_time=0.4)
        q = VGroup(L("Pentagon:", 30, MUTED), L('"use for any lawful purpose"', 40)).arrange(DOWN, buff=0.2).move_to([0, 1.8, 0])
        fit(q, max_w=12.0)
        st = stamp("SUPPLY CHAIN RISK", C_RED, 56, 0.08).move_to([0, -0.3, 0])
        d = chip("FEB 2026", C_AMBER, 24).move_to([-4.2, -0.3, 0]).shift(UP * 0.0)
        ph = L("military told to phase out Claude", 30, MUTED, NORMAL).move_to([0, -1.8, 0])
        self.span(0.0, 0.35, FadeIn(q, shift=UP * 0.2))
        self.span(0.35, 0.6, FadeIn(st, scale=1.4))
        self.cue("thud", 0.0)
        self.span(0.6, 0.85, FadeIn(ph))
        self.finish_line(0.2)

        # d: arithmetic
        self.say("m9_d")
        self.play(FadeOut(VGroup(q, st, d, ph)), run_time=0.4)
        full = Rectangle(width=11.0, height=1.0).set_fill(C_AMBER, 0.28).set_stroke(C_AMBER, 3).move_to([0, 0.0, 0])
        sl = Rectangle(width=11.0 * 0.004, height=1.0).set_fill(C_RED, 1).set_stroke(width=0).align_to(full, LEFT).align_to(full, DOWN)
        lf = L("$50B  yearly run rate", 30, C_AMBER).next_to(full, UP, buff=0.3).align_to(full, LEFT)
        ln = L("$200M", 30, C_RED).next_to(sl, DOWN, buff=1.0).align_to(full, LEFT)
        arr = Arrow(ln.get_top(), sl.get_bottom(), buff=0.08, color=C_RED, stroke_width=4)
        big = L("0.4%", 120, C_RED).move_to([2.4, -2.3, 0])
        self.span(0.0, 0.3, FadeIn(full), FadeIn(lf))
        self.span(0.3, 0.55, FadeIn(sl), FadeIn(ln), Create(arr))
        self.span(0.55, 0.85, FadeIn(big, scale=0.8))
        self.cue("drum", 0.0)
        risk = chip("the real risk: what the label signals", C_VIOLET, 24).move_to([0, 2.3, 0])
        self.span(0.85, 0.99, FadeIn(risk))
        self.finish_line(0.2)

        # e: principle or positioning
        self.say("m9_e")
        self.play(FadeOut(VGroup(full, sl, lf, ln, arr, big, risk)), run_time=0.4)
        a = chip("PRINCIPLE", C_GREEN, 40).move_to([-3.6, 0.9, 0])
        vs = L("or", 34, MUTED, NORMAL).move_to([0, 0.9, 0])
        b = chip("POSITIONING", C_VIOLET, 40).move_to([3.6, 0.9, 0])
        cd = VGroup(L("commitment device", 44, C_AMBER), note("a promise is believable only if breaking it would hurt", 28)).arrange(DOWN, buff=0.2).move_to([0, -1.5, 0])
        fit(cd, max_w=12.4)
        self.span(0.0, 0.4, FadeIn(a, scale=0.8), FadeIn(vs), FadeIn(b, scale=0.8))
        self.cue("pop", 0.0)
        self.span(0.5, 0.95, FadeIn(cd, shift=UP * 0.2))
        self.finish_line(0.5)


# ================================================================ 10  valuation
class M10Value(RS):
    BED = "market"

    def construct(self):
        tag = sec_tag(10, "WHAT YOU MUST BELIEVE")
        self.add(tag)
        # a: June round
        j1 = VGroup(L("JUN 2026", 30, C_CYAN), note("confidential filing to go public", 26)).arrange(DOWN, buff=0.1).move_to([0, 2.3, 0])
        r1 = VGroup(L("$65B", 90, C_AMBER), note("raised in one round", 28)).arrange(DOWN, buff=0.1).move_to([-3.4, -0.2, 0])
        r2 = VGroup(L("$965B", 90, C_AMBER), note("valuation", 28)).arrange(DOWN, buff=0.1).move_to([3.4, -0.2, 0])
        self.say("m10_a")
        self.span(0.0, 0.25, FadeIn(j1))
        self.span(0.25, 0.6, FadeIn(r1, scale=0.85))
        self.cue("ding", 0.0)
        self.span(0.6, 0.95, FadeIn(r2, scale=0.85))
        self.finish_line(0.2)

        # b: the listing
        self.say("m10_b")
        self.play(FadeOut(VGroup(j1, r1, r2)), run_time=0.4)
        tk = ticker("ANT", "NASDAQ").scale(1.1).move_to([4.2, 2.9, 0])
        bars = VGroup(Rectangle(width=2.2, height=1.4).set_fill(C_STEEL, 1).set_stroke(width=0), Rectangle(width=2.2, height=2.6).set_fill(C_AMBER, 1).set_stroke(width=0))
        bars[0].move_to([-2.0, -1.2, 0])
        bars[1].move_to([2.0, -0.6, 0])
        bars[0].align_to(bars[1], DOWN)
        l0 = VGroup(L("$965B", 36), note("June round", 24)).arrange(DOWN, buff=0.06).next_to(bars[0], UP, buff=0.2)
        l1 = VGroup(L("$1.8T", 48, C_AMBER), note("end of day one", 24)).arrange(DOWN, buff=0.06).next_to(bars[1], UP, buff=0.2)
        self.span(0.0, 0.25, FadeIn(tk, scale=0.9))
        self.cue("bell", 0.0)
        self.span(0.25, 0.5, GrowFromEdge(bars[0], DOWN), FadeIn(l0))
        self.span(0.5, 0.85, GrowFromEdge(bars[1], DOWN), FadeIn(l1))
        self.cue("cheer", 0.0)
        self.finish_line(0.2)

        # c: multiple
        self.say("m10_c")
        self.play(FadeOut(VGroup(tk, bars, l0, l1)), run_time=0.4)
        eq = L("$1.8T  /  $50B  =  36x", 84, C_AMBER).move_to([0, 0.7, 0])
        fit(eq, max_w=12.4)
        cap = note("price divided by annual run-rate revenue", 30).move_to([0, -0.7, 0])
        self.span(0.0, 0.5, FadeIn(eq, scale=0.9))
        self.cue("swell", 0.0)
        self.span(0.5, 0.95, FadeIn(cap))
        self.finish_line(0.2)

        # d: what must you believe
        self.say("m10_d")
        self.play(FadeOut(VGroup(eq, cap)), run_time=0.4)
        l1_ = L("if investors eventually pay", 32, MUTED, NORMAL)
        l2_ = L("10x revenue", 64, C_CYAN)
        l3_ = L("revenue must reach", 32, MUTED, NORMAL)
        l4_ = L("$180B", 96, C_AMBER)
        l5_ = chip("3.6x today's run rate", C_GREEN, 32)
        col = VGroup(l1_, l2_, l3_, l4_, l5_).arrange(DOWN, buff=0.25).move_to([0, 0.0, 0])
        fit(col, max_h=6.0)
        self.span(0.0, 0.3, FadeIn(VGroup(l1_, l2_), shift=UP * 0.2))
        self.span(0.3, 0.65, FadeIn(VGroup(l3_, l4_), shift=UP * 0.2))
        self.cue("drum", 0.0)
        self.span(0.65, 0.95, FadeIn(l5_, scale=0.85))
        self.finish_line(0.2)

        # e: bull / bear
        self.say("m10_e")
        self.play(FadeOut(col), run_time=0.4)
        bull = VGroup(panel(5.8, 3.8, PANEL, C_GREEN), L("BULL CASE", 30, C_GREEN).shift(UP * 1.4),
                      note("growth keeps compounding", 26).shift(UP * 0.3), note("customers hard to swap out", 26).shift(DOWN * 0.3), note("real work, not demos", 26).shift(DOWN * 0.9))
        bear = VGroup(panel(5.8, 3.8, PANEL, C_RED), L("BEAR CASE", 30, C_RED).shift(UP * 1.4),
                      note("cheaper rivals", 26).shift(UP * 0.3), note("cost of chips", 26).shift(DOWN * 0.3), note("switch models in an afternoon", 26).shift(DOWN * 0.9))
        both = VGroup(bull, bear).arrange(RIGHT, buff=0.6).move_to([0, 0.0, 0])
        self.span(0.0, 0.45, FadeIn(bull, shift=RIGHT * 0.3))
        self.span(0.45, 0.9, FadeIn(bear, shift=LEFT * 0.3))
        self.finish_line(0.2)

        # f: first week
        self.say("m10_f")
        self.play(FadeOut(both), run_time=0.4)
        ch = Chart(8.6, 3.8, xr=(0, 10), yr=(70, 100), xticks=[(0, "day 1"), (5, "first week"), (10, "after")], yticks=[(83, "$83")], grid=True).move_to([0, -0.3, 0])
        xs = np.linspace(0, 10, 40)
        kx = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        ky = [92, 89, 84, 80, 77, 77, 79, 82, 85, 87, 88]
        ys = list(np.interp(xs, kx, ky))
        pth = ch.curve(xs, ys, C_AMBER, 6)
        off = DashedLine(ch.c2p(0, 83), ch.c2p(10, 83)).set_stroke(C_CYAN, 4)
        lo = L("offering price", 26, C_CYAN).move_to(ch.c2p(8.5, 83)).shift(DOWN * 0.45)
        ill = note("illustrative shape, not real prices", 22).move_to([0, -3.1, 0])
        self.span(0.0, 0.3, FadeIn(ch), Create(off), FadeIn(lo))
        self.span(0.3, 0.85, Create(pth))
        self.cue("buzz", 0.1)
        self.span(0.85, 0.98, FadeIn(ill))
        self.finish_line(0.5)


# ================================================================ 11  close
class M11Close(RS):
    BED = "wonder"

    def construct(self):
        tag = sec_tag(11, "THE PRICE OF A PROMISE")
        self.add(tag)
        self.say("m11_a")
        t1 = L("Going public adds a variable", 52).move_to([0, 1.2, 0])
        t2 = L("Every limit now has a cost shareholders can see", 36, C_AMBER).move_to([0, -0.1, 0])
        t3 = note("quarter by quarter", 34).move_to([0, -1.1, 0])
        fit(VGroup(t1, t2), max_w=12.6)
        self.span(0.0, 0.4, FadeIn(t1, shift=UP * 0.2))
        self.span(0.4, 0.8, FadeIn(t2, shift=UP * 0.2))
        self.span(0.8, 0.98, FadeIn(t3))
        self.finish_line(0.2)

        self.say("m11_b")
        self.play(FadeOut(VGroup(t1, t2, t3)), run_time=0.4)
        b1 = balance(0.0, 6.0).move_to([0, -0.2, 0])
        b2 = balance(0.12, 6.0).move_to([0, -0.2, 0])
        lg = L("pressure to grow", 30, C_AMBER).move_to([-3.2, 1.9, 0])
        lc = L("commitments", 30, C_CYAN).move_to([3.2, 1.9, 0])
        self.span(0.0, 0.3, FadeIn(b1), FadeIn(lg), FadeIn(lc))
        self.span(0.3, 0.55, Transform(b1, b2))
        self.cue("thud", 0.0)
        sup = chip("the founding bet: they support each other", C_GREEN, 26).move_to([0, -3.0, 0])
        self.span(0.6, 0.95, FadeIn(sup))
        self.finish_line(0.2)

        self.say("m11_c")
        q1 = L("Whether that holds at $1.8 trillion", 48).move_to([0, 0.8, 0])
        q2 = L("is not something a model can predict", 42, C_AMBER).move_to([0, -0.3, 0])
        q3 = note("it depends on choices, made under pressure, in public", 30).move_to([0, -1.4, 0])
        fit(VGroup(q1, q2, q3), max_w=12.6)
        self.span(0.0, 0.2, FadeOut(VGroup(b1, lg, lc, sup)))
        self.span(0.2, 0.55, FadeIn(q1, shift=UP * 0.2), FadeIn(q2, shift=UP * 0.2))
        self.span(0.6, 0.95, FadeIn(q3))
        self.finish_line(0.2)

        self.say("m11_d")
        self.play(FadeOut(VGroup(q1, q2, q3)), run_time=0.4)
        f1 = L("A promise is easy to keep", 54).move_to([0, 1.0, 0])
        f2 = L("while it costs nothing.", 54).next_to(f1, DOWN, buff=0.2)
        f3 = L("Now it has a price.", 64, C_AMBER).next_to(f2, DOWN, buff=0.6)
        wm = wordmark(22).to_corner(DL, buff=0.4)
        self.span(0.0, 0.35, FadeIn(f1, shift=UP * 0.2), FadeIn(f2, shift=UP * 0.2))
        self.span(0.45, 0.8, FadeIn(f3, scale=0.9))
        self.cue("heartbeat", 0.0)
        self.span(0.85, 0.98, FadeIn(wm))
        self.finish_line(1.0)
