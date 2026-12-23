"""scenes_long.py - "The Math of the AI Bubble", long form (16:9). Charts, formulas, props.

Every scene extends RS (rscene.py): BED picks the background bed, self.cue("pop") adds a
sound effect at that moment. Narration lines drive the clock. ASCII only. No promotions.
Anything not measured is labelled "illustrative" on screen.
"""
from rscene import *  # noqa: F401,F403
from plotlib import *  # noqa: F401,F403
from bubble_lib import *  # noqa: F401,F403


# ================================================================ 1  hook
class B01Hook(RS):
    BED = "market"

    def construct(self):
        ttl = chip("META CAPITAL SPENDING", C_CYAN, 26).move_to([-2.2, 3.15, 0])
        vb = VBars([39.2, 72.2, 145.0], ["2024", "2025", "2026\nguided, top of range"], [C_CYAN, C_CYAN, C_AMBER],
                   scale=0.026, bw=1.7, gap=1.2, fmts=["$%.0fB", "$%.0fB", "$%.0fB"], vsize=40, lsize=24)
        vb.shift(DOWN * 2.5 + LEFT * 2.2)
        self.say("b1_a")
        self.span(0.0, 0.2, FadeIn(ttl), FadeIn(vb.base))
        self.span(0.2, 0.6, GrowFromEdge(vb.bars[0], DOWN), FadeIn(vb.vlabs[0]), FadeIn(vb.llabs[0]))
        self.span(0.6, 0.95, GrowFromEdge(vb.bars[1], DOWN), FadeIn(vb.vlabs[1]), FadeIn(vb.llabs[1]))
        self.cue("pop", 0.0)
        self.finish_line(0.2)

        self.say("b1_b")
        self.span(0.0, 0.45, GrowFromEdge(vb.bars[2], DOWN), FadeIn(vb.vlabs[2]), FadeIn(vb.llabs[2]))
        self.cue("swell", 0.0)
        m1 = chip("x 1.8", C_GREEN, 24).move_to([(vb.xs[0] + vb.xs[1]) / 2.0 - 2.2, -1.2, 0])
        m2 = chip("x 2.0", C_RED, 24).move_to([(vb.xs[1] + vb.xs[2]) / 2.0 - 2.2, 0.0, 0])
        self.span(0.5, 0.7, FadeIn(m1, scale=0.8))
        self.span(0.7, 0.9, FadeIn(m2, scale=0.8))
        self.cue("ding", 0.0)
        side = VGroup(note("2026 range: $125B to $145B", 24), note("2025 actual: $72.2B", 24), note("source: company reports", 20)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        side.move_to([2.5 + side.width / 2.0, 0.6, 0])
        self.span(0.75, 0.95, FadeIn(side))
        self.finish_line(0.2)

        self.say("b1_c")
        self.play(FadeOut(VGroup(ttl, vb, m1, m2, side)), run_time=0.4)
        tr = ValueTracker(0.0)
        big = counter(tr, "$%.1fB", 170, C_AMBER, [0, 1.3, 0])
        sub = L("Microsoft, one quarter (Oct-Dec 2025)", 34, MUTED, NORMAL).move_to([0, -0.2, 0])
        self.add(big)
        self.span(0.0, 0.4, tr.animate.set_value(37.5))
        freeze(big)
        self.span(0.35, 0.5, FadeIn(sub))
        tr2 = ValueTracker(0.0)
        day = counter(tr2, "= $%.0fM every day", 72, C_RED, [0, -1.7, 0])
        self.add(day)
        self.cue("tick", 0.0)
        self.span(0.55, 0.95, tr2.animate.set_value(408))
        freeze(day)
        self.finish_line(0.2)

        self.say("b1_d")
        self.play(FadeOut(VGroup(big, sub, day)), run_time=0.4)
        q1 = L("Bubble, or the early part of a build-out?", 52).move_to([0, 2.0, 0])
        fit(q1, max_w=12.6)
        q2 = L("Four numbers decide it.", 40, MUTED, NORMAL).move_to([0, 1.0, 0])
        chs = VGroup(chip("1  CHIP LIFE", C_CYAN, 30), chip("2  POWER", C_AMBER, 30), chip("3  WHO PAYS", C_GREEN, 30), chip("4  THE INDEX", C_VIOLET, 30)).arrange(RIGHT, buff=0.3).move_to([0, -0.6, 0])
        fit(chs, max_w=13.0)
        ch = chip("LET US DO THE MATH", ACCENT, 30).move_to([0, -2.4, 0])
        self.span(0.0, 0.35, FadeIn(q1, shift=UP * 0.2))
        self.span(0.35, 0.5, FadeIn(q2))
        for i in range(4):
            self.span(0.5 + 0.09 * i, 0.58 + 0.09 * i, FadeIn(chs[i], scale=0.85))
            self.cue("click", 0.0)
        self.span(0.9, 0.98, FadeIn(ch, scale=0.9))
        self.finish_line(0.5)


# ================================================================ 2  chip life
class B02ChipLife(RS):
    BED = "lab"

    def construct(self):
        tag = sec_tag(2, "THE HIDDEN VARIABLE")
        self.add(tag)

        # --- a: where the money goes
        top = note("Microsoft capital spending, Oct-Dec 2025: $37.5B", 28).move_to([0, 2.3, 0])
        w = 11.0
        seg1 = Rectangle(width=w * 2 / 3.0, height=1.3).set_fill(C_AMBER, 1).set_stroke(width=0)
        seg2 = Rectangle(width=w / 3.0, height=1.3).set_fill("#5B5446", 1).set_stroke(width=0)
        seg2.next_to(seg1, RIGHT, buff=0)
        bar = VGroup(seg1, seg2).move_to([0, 0.9, 0])
        t1 = L("chips and servers  ~ $25B", 32, BG).move_to(seg1)
        t2 = L("sites, buildings", 28, INK).move_to(seg2)
        fit(t2, max_w=seg2.width - 0.3)
        yr = VGroup(L("~ $100B a year", 76, C_AMBER), L("of short-lived equipment", 32, MUTED, NORMAL)).arrange(DOWN, buff=0.15).move_to([0, -1.5, 0])
        why = note("two thirds of $37.5B, times four quarters", 22).move_to([0, -3.0, 0])
        self.say("b2_a")
        self.span(0.0, 0.15, FadeIn(top))
        self.span(0.15, 0.45, FadeIn(bar), FadeIn(t1), FadeIn(t2))
        self.span(0.5, 0.85, FadeIn(yr, scale=0.9))
        self.cue("ding", 0.0)
        self.span(0.85, 0.98, FadeIn(why))
        self.finish_line(0.2)

        # --- b: building vs chip life
        self.say("b2_b")
        self.play(FadeOut(VGroup(top, bar, t1, t2, yr, why)), run_time=0.4)
        x0, sc = -5.2, 0.26          # axis start x and width per year
        axis = Line([x0, -0.7, 0], [x0 + 40 * sc, -0.7, 0]).set_stroke(MUTED, 3)
        ticks = VGroup()
        for yv in (0, 10, 20, 30, 40):
            ticks.add(Line([x0 + yv * sc, -0.7, 0], [x0 + yv * sc, -0.55, 0]).set_stroke(MUTED, 3))
            ticks.add(T(str(yv), 22, MUTED).move_to([x0 + yv * sc, -1.05, 0]))
        unit = note("years of useful life", 22).move_to([0, -1.6, 0])
        rb = Rectangle(width=20 * sc, height=0.8).set_fill(C_CYAN, 1).set_stroke(width=0).move_to([x0 + 30 * sc, 1.5, 0])
        rc = Rectangle(width=2 * sc, height=0.8).set_fill(C_RED, 1).set_stroke(width=0).move_to([x0 + 5 * sc, 0.2, 0])
        lb = L("Building: 20-40 years", 28).next_to(rb, UP, buff=0.15).align_to(rb, LEFT)
        lc = L("Chip: 4 to 6 years", 28, C_RED).next_to(rc, UP, buff=0.15).align_to(rc, LEFT)
        ill = chip("ILLUSTRATIVE RANGES", C_VIOLET, 22).move_to([0, -2.5, 0])
        self.span(0.0, 0.3, Create(axis), FadeIn(ticks), FadeIn(unit))
        self.span(0.3, 0.6, GrowFromEdge(rb, LEFT), FadeIn(lb), FadeIn(ill))
        self.span(0.65, 0.95, GrowFromEdge(rc, LEFT), FadeIn(lc))
        self.cue("whoosh", 0.0)
        self.finish_line(0.2)

        # --- c: the formula
        self.say("b2_c")
        self.play(FadeOut(VGroup(axis, ticks, unit, rb, rc, lb, lc, ill)), run_time=0.4)
        eq = fit(L("yearly charge  =  C x r / ( 1 - (1 + r) ^ -L )", 50, C_AMBER), max_w=13.0).move_to([0, 1.2, 0])
        legend = VGroup(chip("C = money spent", C_CYAN, 28), chip("r = cost of money", C_GREEN, 28), chip("L = years of life", C_RED, 28)).arrange(RIGHT, buff=0.35).move_to([0, -0.9, 0])
        fit(legend, max_w=13.0)
        nt = note("the standard annuity payment: what you must earn each year to get your money back plus r", 24).move_to([0, -2.3, 0])
        fit(nt, max_w=13.0)
        self.span(0.0, 0.5, FadeIn(eq, scale=0.95))
        self.cue("pop", 0.0)
        for i in range(3):
            self.span(0.5 + 0.12 * i, 0.6 + 0.12 * i, FadeIn(legend[i], shift=UP * 0.2))
        self.span(0.88, 0.98, FadeIn(nt))
        self.finish_line(0.2)

        # --- d: the curve
        self.say("b2_d")
        self.play(FadeOut(VGroup(eq, legend, nt)), run_time=0.4)
        ch = Chart(9.4, 4.3, xr=(2, 8), yr=(0, 60), xlabel="chip life, years", ylabel="break-even per year",
                   xticks=[(i, str(i)) for i in range(2, 9)], yticks=[(0, "0"), (20, "$20B"), (40, "$40B"), (60, "$60B")]).move_to([-1.0, -0.2, 0])
        xs = np.linspace(2, 8, 60)
        cv = ch.curve(xs, [charge(x) for x in xs], C_AMBER, 6)
        cap = note("per $100B of chips, cost of money r = 10%", 24).move_to([-1.0, 2.55, 0])
        self.span(0.0, 0.2, FadeIn(ch), FadeIn(cap))
        self.span(0.2, 0.45, Create(cv))
        pts = {}
        for life, col, off in ((6, C_GREEN, UP * 0.55 + RIGHT * 0.1), (4, C_AMBER, UP * 0.55 + RIGHT * 0.2), (3, C_RED, UP * 0.55 + RIGHT * 0.7)):
            d = ch.dot(life, charge(life), col, 0.15)
            lab = L("%d yrs: $%.1fB" % (life, charge(life)), 28, col).next_to(d, UR, buff=0.12)
            pts[life] = d
            self.span(0.45 + 0.17 * (6 - life) / 1.5 * 0.5, 0.55 + 0.17 * (6 - life) / 1.5 * 0.5, FadeIn(d, scale=1.5), FadeIn(lab))
            self.cue("click", 0.0)
        self.finish_line(0.2)

        # --- e: the punchline
        self.say("b2_e")
        a = Arrow(ch.c2p(6, charge(6)) + DOWN * 0.1, ch.c2p(3, charge(3)) + DOWN * 0.1, buff=0.3, stroke_width=6, color=C_RED)
        pc = chip("+75%", C_RED, 54, pad_x=0.5, pad_y=0.22).move_to([3.7, 1.9, 0])
        half = L("half the life", 36, INK).next_to(pc, DOWN, buff=0.25)
        self.span(0.0, 0.3, FadeIn(a))
        self.span(0.3, 0.6, FadeIn(pc, scale=0.7), FadeIn(half))
        self.cue("thud", 0.0)
        self.span(0.7, 0.98, Indicate(pc, scale_factor=1.1))
        self.finish_line(0.5)


# ================================================================ 3  accounting vs cash
class B03Accounting(RS):
    BED = "market"

    def construct(self):
        tag = sec_tag(3, "ACCOUNTING VS CASH")
        self.add(tag)
        base_y, k = -0.9, 0.085

        def stack(n, val, col, cx):
            bars = VGroup(*[Rectangle(width=0.7, height=val * k).set_fill(col, 1).set_stroke(width=0) for _ in range(n)]).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
            bars.move_to([cx, base_y + val * k / 2.0, 0])
            return bars

        hdr = note("same $100B of chips, expensed evenly over the assumed life", 26).move_to([0, 2.5, 0])
        s4 = stack(4, 25.0, C_RED, -3.5)
        s6 = stack(6, 100.0 / 6, C_GREEN, 3.4)
        l4 = VGroup(L("4-year life", 32, C_RED), L("$25.0B expense a year", 26, INK)).arrange(DOWN, buff=0.1).move_to([-3.5, base_y - 0.7, 0])
        l6 = VGroup(L("6-year life", 32, C_GREEN), L("$16.7B expense a year", 26, INK)).arrange(DOWN, buff=0.1).move_to([3.4, base_y - 0.7, 0])
        bl = Line([-6.4, base_y, 0], [6.4, base_y, 0]).set_stroke(MUTED, 3)
        self.say("b3_a")
        self.span(0.0, 0.15, FadeIn(hdr), Create(bl))
        self.span(0.15, 0.5, LaggedStart(*[GrowFromEdge(b, DOWN) for b in s4], lag_ratio=0.2), FadeIn(l4))
        self.span(0.5, 0.95, LaggedStart(*[GrowFromEdge(b, DOWN) for b in s6], lag_ratio=0.15), FadeIn(l6))
        self.cue("tick", 0.0)
        self.finish_line(0.2)

        self.say("b3_b")
        cash = chip("CASH SPENT: $100B EITHER WAY", C_AMBER, 30).move_to([0, -2.6, 0])
        prof = chip("REPORTED PROFIT: +$8.3B A YEAR", C_GREEN, 30).move_to([0, -3.4, 0])
        gap = DoubleArrow([-1.7, 25 * k + base_y + 0.15, 0], [-1.7, 16.7 * k + base_y + 0.15, 0], buff=0, stroke_width=4, color=C_GREEN)
        gl = L("$8.3B", 30, C_GREEN).next_to(gap, RIGHT, buff=0.1)
        self.span(0.0, 0.35, FadeIn(cash, scale=0.9))
        self.span(0.4, 0.8, FadeIn(prof, scale=0.9), FadeIn(gap), FadeIn(gl))
        self.cue("ding", 0.0)
        self.finish_line(0.2)

        self.say("b3_c")
        self.play(FadeOut(VGroup(hdr, bl, s4, s6, l4, l6, cash, prof, gap, gl)), run_time=0.4)
        big = fit(L("$176B", 130, C_AMBER), max_w=6.2).move_to([-3.4, 1.2, 0])
        sub = VGroup(L("understated depreciation", 32, INK), L("2026 to 2028, industry-wide", 28, MUTED, NORMAL), L("one investor's estimate", 28, C_RED)).arrange(DOWN, buff=0.12).move_to([-3.4, -1.1, 0])
        card = panel(5.8, 3.3, PANEL, LINE_C).move_to([3.7, 0.5, 0])
        c1 = L("Profit boost he claims", 28, MUTED, NORMAL).move_to(card.get_top() + DOWN * 0.55)
        c2 = L("Oracle  +26.9%", 40, C_AMBER).move_to(card.get_center() + UP * 0.1)
        c3 = L("Meta  +20.8%", 40, C_AMBER).move_to(card.get_center() + DOWN * 0.85)
        st = chip("CONTESTED", C_RED, 26).move_to([3.7, -2.0, 0])
        self.span(0.0, 0.45, FadeIn(big, scale=0.8))
        self.cue("thud", 0.0)
        self.span(0.4, 0.65, FadeIn(sub))
        self.span(0.6, 0.85, FadeIn(card), FadeIn(c1), FadeIn(c2), FadeIn(c3))
        self.span(0.85, 0.98, FadeIn(st, scale=0.8))
        self.finish_line(0.2)

        self.say("b3_d")
        self.play(FadeOut(VGroup(big, sub, card, c1, c2, c3, st)), run_time=0.4)
        rows = VGroup()
        for txt, col in (("Alphabet, 2023:  some servers 4 -> 6 years", C_GREEN),
                         ("Amazon, 2025:  some servers 6 -> 5 years", C_RED),
                         ("Nvidia, CoreWeave:  defend 4 to 6 years", C_CYAN)):
            p = panel(8.4, 1.0, PANEL, col)
            t = L(txt, 28)
            fit(t, max_w=7.9)
            t.move_to(p)
            rows.add(VGroup(p, t))
        rows.arrange(DOWN, buff=0.35).move_to([-2.2, 0.0, 0])
        bigL = L("L", 260, C_AMBER).move_to([4.7, 0.5, 0])
        cap = note("the one variable\neveryone argues over", 26).move_to([4.7, -1.9, 0])
        for i in range(3):
            self.span(0.0 + 0.2 * i, 0.15 + 0.2 * i, FadeIn(rows[i], shift=RIGHT * 0.3))
        self.cue("click", 0.0)
        self.span(0.7, 0.9, FadeIn(bigL, scale=0.7), FadeIn(cap))
        self.finish_line(0.5)


# ================================================================ 4  power
class B04Power(RS):
    BED = "tense"

    def construct(self):
        tag = sec_tag(4, "THE POWER QUEUE")
        self.add(tag)
        vb = VBars([85.5, 91.1, 438.0], ["record\nAug 2023", "record\nJul 2026", "requests\nin the queue"], [C_CYAN, C_CYAN, C_RED],
                   scale=0.0092, bw=1.7, gap=1.0, fmts=["%.1f GW", "%.1f GW", "%.0f GW"], vsize=34, lsize=24)
        vb.shift(DOWN * 2.35 + LEFT * 2.6)
        ttl = chip("TEXAS GRID (ERCOT)", C_AMBER, 24).move_to([-3.4, 2.8, 0])
        self.say("b4_a")
        self.span(0.0, 0.15, FadeIn(ttl), FadeIn(vb.base))
        self.span(0.15, 0.55, GrowFromEdge(vb.bars[0], DOWN), FadeIn(vb.vlabs[0]), FadeIn(vb.llabs[0]))
        self.span(0.6, 0.95, GrowFromEdge(vb.bars[1], DOWN), FadeIn(vb.vlabs[1]), FadeIn(vb.llabs[1]))
        self.finish_line(0.2)

        self.say("b4_b")
        self.span(0.0, 0.5, GrowFromEdge(vb.bars[2], DOWN), FadeIn(vb.vlabs[2]), FadeIn(vb.llabs[2]))
        self.cue("swell", 0.0)
        mult = L("4.8 x", 110, C_RED).move_to([4.2, 1.2, 0])
        mt = L("the new record", 30, MUTED, NORMAL).next_to(mult, DOWN, buff=0.15)
        nt = VGroup(note("requests are mostly data centers", 22), note("source: ERCOT, June 2026", 22)).arrange(DOWN, buff=0.15).move_to([4.2, -1.1, 0])
        self.span(0.55, 0.85, FadeIn(mult, scale=0.7), FadeIn(mt))
        self.cue("thud", 0.0)
        self.span(0.85, 0.98, FadeIn(nt))
        self.finish_line(0.2)

        self.say("b4_c")
        self.play(FadeOut(VGroup(ttl, vb, mult, mt, nt)), run_time=0.4)
        grid = VGroup(*[Square(0.34).set_fill("#2A2519", 1).set_stroke(LINE_C, 1.5) for _ in range(100)]).arrange_in_grid(10, 10, buff=0.07).move_to([-3.6, -0.2, 0])
        gcap = note("each square = 1% of the 438 GW queue", 22).move_to([-3.6, 2.45, 0])
        e1 = L("19.5% of 438 GW", 44, C_AMBER).move_to([3.4, 1.4, 0])
        e2 = L("= 85.5 GW", 56, C_AMBER).move_to([3.4, 0.4, 0])
        e3 = L("= the whole record peak", 32, INK).move_to([3.4, -0.55, 0])
        e4 = chip("about 1 request in 5", C_GREEN, 30).move_to([3.4, -1.7, 0])
        self.span(0.0, 0.2, FadeIn(grid), FadeIn(gcap))
        self.span(0.2, 0.6, LaggedStart(*[g.animate.set_fill(C_AMBER, 1) for g in grid[:20]], lag_ratio=0.08))
        self.cue("sparkle", 0.0)
        self.span(0.5, 0.7, FadeIn(e1))
        self.span(0.7, 0.85, FadeIn(e2, scale=0.9), FadeIn(e3))
        self.span(0.85, 0.98, FadeIn(e4, scale=0.9))
        self.finish_line(0.2)

        self.say("b4_d")
        self.play(FadeOut(VGroup(grid, gcap, e1, e2, e3, e4)), run_time=0.4)
        sc = 0.155
        d1 = Rectangle(width=25 * sc, height=1.2).set_fill(C_GREEN, 1).set_stroke(width=0)
        d2 = Rectangle(width=45 * sc, height=1.2).set_fill(C_AMBER, 1).set_stroke(width=0).next_to(d1, RIGHT, buff=0)
        grp = VGroup(d1, d2).move_to([0, 0.5, 0])
        t1 = L("25 GW", 44, BG).move_to(d1)
        t2 = L("45 GW", 44, BG).move_to(d2)
        c1 = VGroup(L("dated, through 2031", 28, C_GREEN), note("energization dates assigned", 22)).arrange(DOWN, buff=0.1).next_to(d1, DOWN, buff=0.35)
        c2 = VGroup(L("no dates offered yet", 28, C_AMBER), note("additional projects in the queue", 22)).arrange(DOWN, buff=0.1).next_to(d2, DOWN, buff=0.35)
        ttl2 = chip("DOMINION (VIRGINIA): NEW DATA CENTER PROJECTS", C_CYAN, 24).move_to([0, 2.5, 0])
        src = note("source: Dominion Energy large-load report", 20).move_to([0, -2.9, 0])
        self.span(0.0, 0.2, FadeIn(ttl2))
        self.span(0.2, 0.5, GrowFromEdge(d1, LEFT), FadeIn(t1), FadeIn(c1))
        self.span(0.5, 0.85, GrowFromEdge(d2, LEFT), FadeIn(t2), FadeIn(c2))
        self.cue("click", 0.0)
        self.span(0.85, 0.98, FadeIn(src))
        self.finish_line(0.2)

        self.say("b4_e")
        self.play(FadeOut(VGroup(ttl2, d1, d2, t1, t2, c1, c2, src)), run_time=0.4)
        pb = panel(6.6, 3.3, PANEL, C_GREEN).move_to([-3.5, 0.5, 0])
        pr = panel(6.6, 3.3, PANEL, C_RED).move_to([3.5, 0.5, 0])
        bt = VGroup(L("BULL", 44, C_GREEN), L("Even 1 in 5 is real,", 25), L("and demand is enormous.", 25)).arrange(DOWN, buff=0.18).move_to(pb)
        rt = VGroup(L("BEAR", 44, C_RED), L("Wires, transformers and", 25), L("turbines cannot arrive that fast.", 25)).arrange(DOWN, buff=0.18).move_to(pr)
        both = chip("BOTH CAN BE RIGHT ABOUT THE SAME NUMBER", C_AMBER, 28).move_to([0, -2.1, 0])
        fit(both, max_w=12.5)
        self.span(0.0, 0.3, FadeIn(pb), FadeIn(bt, shift=RIGHT * 0.2))
        self.span(0.35, 0.65, FadeIn(pr), FadeIn(rt, shift=LEFT * 0.2))
        self.cue("click", 0.0)
        self.span(0.75, 0.95, FadeIn(both, scale=0.9))
        self.finish_line(0.5)


# ================================================================ 5  waiting costs money
class B05Waiting(RS):
    BED = "lab"

    def construct(self):
        tag = sec_tag(5, "WAITING COSTS MONEY")
        self.add(tag)
        # --- a: chip waits for the grid
        chipb = VGroup(RoundedRectangle(corner_radius=0.15, width=2.4, height=2.4).set_fill(C_CYAN, 1).set_stroke(width=0), L("CHIP", 44, BG)).move_to([-4.2, 0.4, 0])
        gridb = VGroup(RoundedRectangle(corner_radius=0.15, width=2.4, height=2.4).set_fill("#5B5446", 1).set_stroke(width=0), L("GRID", 44, INK)).move_to([4.2, 0.4, 0])
        dash = DashedLine([-2.8, 0.4, 0], [2.8, 0.4, 0]).set_stroke(MUTED, 5)
        wt = L("waiting for a connection", 28, C_AMBER).move_to([0, 1.1, 0])
        vt = L("value ticking down", 28, C_RED, NORMAL).move_to([0, -0.4, 0])
        self.say("b5_a")
        self.span(0.0, 0.3, FadeIn(chipb), FadeIn(gridb))
        self.span(0.3, 0.6, Create(dash), FadeIn(wt))
        self.span(0.6, 0.9, FadeIn(vt))
        self.cue("heartbeat", 0.0)
        self.finish_line(0.2)

        # --- b: decay curve
        self.say("b5_b")
        self.play(FadeOut(VGroup(chipb, gridb, dash, wt, vt)), run_time=0.4)
        ch = Chart(9.6, 4.2, xr=(0, 7), yr=(0, 100), xlabel="years waiting for power", ylabel="value left",
                   xticks=[(i, str(i)) for i in range(0, 8)], yticks=[(0, "0"), (25, "25%"), (50, "50%"), (75, "75%"), (100, "100%")]).move_to([-1.2, -0.2, 0])
        xs = np.linspace(0, 7, 70)
        cv = ch.curve(xs, [100 * 0.5 ** (x / 2.0) for x in xs], C_CYAN, 6)
        ill = chip("ILLUSTRATIVE: HALF THE VALUE EVERY 2 YEARS", C_VIOLET, 22).move_to([-1.2, 2.65, 0])
        self.span(0.0, 0.2, FadeIn(ch), FadeIn(ill))
        self.span(0.2, 0.4, Create(cv))
        marks = VGroup()
        for yrs, lab, col in ((1, "1 yr: -29%", C_AMBER), (2, "2 yrs: -50%", C_RED), (3, "3 yrs: -65%", C_RED)):
            d = ch.dot(yrs, 100 * 0.5 ** (yrs / 2.0), col, 0.15)
            tl = L(lab, 30, col).next_to(d, UR, buff=0.12)
            marks.add(d, tl)
            a = 0.4 + 0.18 * (yrs - 1)
            self.span(a, a + 0.12, FadeIn(d, scale=1.5), FadeIn(tl))
            self.cue("click", 0.0)
        self.finish_line(0.2)

        # --- c: Dominion band
        self.say("b5_c")
        band = Rectangle(width=ch.c2p(7, 0)[0] - ch.c2p(4, 0)[0], height=ch.h).set_fill(C_RED, 0.22).set_stroke(width=0)
        band.move_to([(ch.c2p(7, 0)[0] + ch.c2p(4, 0)[0]) / 2.0, ch.c2p(0, 50)[1], 0])
        bl = VGroup(L("Dominion, 2024:", 26, C_RED), L("4 to 7 year waits", 26, C_RED), L("for large connections", 26, C_RED)).arrange(DOWN, buff=0.08).move_to(band.get_center() + UP * 1.2)
        fit(bl, max_w=band.width - 0.2)
        e7 = L("-91%", 40, C_RED).move_to(ch.c2p(6.2, 25))
        self.span(0.0, 0.35, FadeIn(band), FadeIn(bl))
        self.span(0.5, 0.8, FadeIn(e7, scale=0.8))
        self.cue("thud", 0.0)
        self.finish_line(0.2)

        # --- d: timeline
        self.say("b5_d")
        self.play(FadeOut(VGroup(ch, cv, ill, band, bl, e7, marks)), run_time=0.4)
        y = 0.4
        ln = Line([-5.8, y, 0], [5.8, y, 0]).set_stroke(MUTED, 5)
        pts = [(-5.8, "BUY", C_CYAN), (0.0, "PLUG IN", C_GREEN)]
        d1 = Dot([-5.8, y, 0], radius=0.2, color=C_CYAN)
        d2 = Dot([0.0, y, 0], radius=0.2, color=C_GREEN)
        l1 = L("BUY", 34, C_CYAN).next_to(d1, UP, buff=0.3)
        l2 = L("PLUG IN", 34, C_GREEN).next_to(d2, UP, buff=0.3)
        waitb = Rectangle(width=5.8, height=0.5).set_fill(C_RED, 0.5).set_stroke(width=0).move_to([-2.9, y - 0.8, 0])
        wl = L("waiting: value decays, no revenue", 24, C_RED).move_to(waitb)
        fit(wl, max_w=5.6)
        lifeb = Rectangle(width=5.8, height=0.5).set_fill(C_GREEN, 0.6).set_stroke(width=0).move_to([2.9, y - 0.8, 0])
        ll = L("useful life starts here", 24, INK).move_to(lifeb)
        fit(ll, max_w=5.6)
        key = chip("LINE UP THE POWER BEFORE THE CHIPS ARRIVE", C_AMBER, 28).move_to([0, -2.4, 0])
        fit(key, max_w=12.5)
        self.span(0.0, 0.3, Create(ln), FadeIn(d1), FadeIn(l1))
        self.span(0.3, 0.55, FadeIn(waitb), FadeIn(wl))
        self.span(0.55, 0.8, FadeIn(d2), FadeIn(l2), FadeIn(lifeb), FadeIn(ll))
        self.cue("chime_ok", 0.0)
        self.span(0.85, 0.98, FadeIn(key, scale=0.9))
        self.finish_line(0.5)


# ================================================================ 6  who pays
class B06WhoPays(RS):
    BED = "warm"

    def construct(self):
        tag = sec_tag(6, "WHO PAYS")
        self.add(tag)
        cx, cy = -3.0, -0.1
        nodes = VGroup(chip("SUPPLIER", C_CYAN, 26).move_to([cx, cy + 2.0, 0]), chip("invests $1", C_AMBER, 26).move_to([cx + 2.7, cy, 0]),
                       chip("CUSTOMER", C_GREEN, 26).move_to([cx, cy - 2.0, 0]), chip("buys $1\nof chips", C_VIOLET, 26).move_to([cx - 2.7, cy, 0]))
        arrows = VGroup(Arrow(nodes[0].get_right(), nodes[1].get_top(), buff=0.12, stroke_width=5, color=MUTED),
                        Arrow(nodes[1].get_bottom(), nodes[2].get_right(), buff=0.12, stroke_width=5, color=MUTED),
                        Arrow(nodes[2].get_left(), nodes[3].get_bottom(), buff=0.12, stroke_width=5, color=MUTED),
                        Arrow(nodes[3].get_top(), nodes[0].get_left(), buff=0.12, stroke_width=5, color=MUTED))
        lp = VGroup(nodes, arrows)
        self.say("b6_a")
        self.span(0.0, 0.3, FadeIn(nodes[0], scale=0.9))
        self.span(0.3, 0.5, FadeIn(arrows[0]), FadeIn(nodes[1]))
        self.cue("click", 0.0)
        self.span(0.5, 0.7, FadeIn(arrows[1]), FadeIn(nodes[2]))
        self.span(0.7, 0.95, FadeIn(arrows[2]), FadeIn(nodes[3]), FadeIn(arrows[3]))
        self.cue("whoosh", 0.0)
        self.finish_line(0.2)

        self.say("b6_b")
        r1 = chip("supplier books $1 of sales", C_GREEN, 28)
        r2 = chip("but the $1 began at the supplier", C_AMBER, 28)
        r3 = chip("outside money: $0", C_RED, 34)
        for r in (r1, r2, r3):
            fit(r, max_w=5.5)
        r1.move_to([4.15, 1.5, 0])
        r2.move_to([4.15, 0.3, 0])
        r3.move_to([4.15, -1.0, 0])
        self.span(0.0, 0.3, FadeIn(r1, shift=LEFT * 0.3))
        self.span(0.35, 0.65, FadeIn(r2, shift=LEFT * 0.3))
        self.span(0.7, 0.95, FadeIn(r3, scale=0.85))
        self.cue("ding", 0.0)
        self.finish_line(0.2)

        self.say("b6_c")
        self.play(FadeOut(VGroup(lp, r1, r2, r3)), run_time=0.4)
        eq = L("outside demand  =  1 - f", 54, C_AMBER).move_to([0, 2.5, 0])
        fl = note("f = share of orders funded by the supplier's own capital", 24).move_to([0, 1.75, 0])
        vb = VBars([100, 80, 50], ["f = 0", "f = 0.2", "f = 0.5"], [C_GREEN, C_AMBER, C_RED], scale=0.022, bw=2.0, gap=1.2,
                   fmts=["%.0f%% outside", "%.0f%% outside", "%.0f%% outside"], vsize=30, lsize=30)
        vb.shift(DOWN * 2.6)
        ill = chip("ILLUSTRATIVE", C_VIOLET, 22).move_to([5.6, 0.6, 0])
        self.span(0.0, 0.25, FadeIn(eq), FadeIn(fl), FadeIn(ill))
        self.span(0.25, 0.4, FadeIn(vb.base))
        for i in range(3):
            self.span(0.4 + 0.18 * i, 0.55 + 0.18 * i, GrowFromEdge(vb.bars[i], DOWN), FadeIn(vb.vlabs[i]), FadeIn(vb.llabs[i]))
        self.cue("pop", 0.0)
        self.finish_line(0.2)

        self.say("b6_d")
        self.play(FadeOut(VGroup(eq, fl, vb, ill)), run_time=0.4)
        big = L("f = ?", 220, C_AMBER).move_to([0, 1.0, 0])
        c1 = chip("vendor financing: an old tool, ordinary in small doses", C_GREEN, 28).move_to([0, -1.3, 0])
        c2 = chip("from outside the companies, nobody can see f exactly", C_RED, 28).move_to([0, -2.4, 0])
        fit(c1, max_w=12.5)
        fit(c2, max_w=12.5)
        self.span(0.0, 0.35, FadeIn(big, scale=0.8))
        self.cue("thud", 0.0)
        self.span(0.4, 0.65, FadeIn(c1))
        self.span(0.7, 0.95, FadeIn(c2))
        self.finish_line(0.5)


# ================================================================ 7  the index
class B07Index(RS):
    BED = "tense"

    def construct(self):
        tag = sec_tag(7, "THE INDEX")
        self.add(tag)
        w = 11.4
        s1 = Rectangle(width=w * 0.35, height=1.3).set_fill(C_AMBER, 1).set_stroke(width=0)
        s2 = Rectangle(width=w * 0.65, height=1.3).set_fill("#5B5446", 1).set_stroke(width=0).next_to(s1, RIGHT, buff=0)
        bar = VGroup(s1, s2).move_to([0, 1.0, 0])
        t1 = L("7 stocks: 35%", 32, BG).move_to(s1)
        fit(t1, max_w=s1.width - 0.2)
        t2 = L("the other 493 stocks: 65%", 32, INK).move_to(s2)
        top = note("share of the S&P 500 by market value, early June 2026", 26).move_to([0, 2.5, 0])
        rec = chip("HIGHEST SINCE THE INDEX BEGAN (1957)", C_RED, 26).move_to([0, -0.7, 0])
        self.say("b7_a")
        self.span(0.0, 0.15, FadeIn(top))
        self.span(0.15, 0.55, FadeIn(bar), FadeIn(t1), FadeIn(t2))
        self.cue("ding", 0.0)
        self.span(0.65, 0.95, FadeIn(rec, scale=0.9))
        self.finish_line(0.2)

        self.say("b7_b")
        grp = VGroup(bar, t1, t2, rec)
        self.play(FadeOut(top), grp.animate.scale(0.55).move_to([0, 2.7, 0]), run_time=0.5)
        pa = panel(5.8, 3.3, PANEL, C_AMBER).move_to([-3.3, -0.7, 0])
        pb = panel(5.8, 3.3, PANEL, C_RED).move_to([3.3, -0.7, 0])
        ta = VGroup(L("7 stocks fall 30%", 30), L("0.35 x 30%", 34, MUTED, NORMAL), L("-10.5%", 84, C_AMBER), note("index, rest flat", 22)).arrange(DOWN, buff=0.15).move_to(pa)
        tb = VGroup(L("7 stocks fall 50%", 30), L("0.35 x 50%", 34, MUTED, NORMAL), L("-17.5%", 84, C_RED), note("index, rest flat", 22)).arrange(DOWN, buff=0.15).move_to(pb)
        self.span(0.0, 0.4, FadeIn(pa), FadeIn(ta, scale=0.9))
        self.cue("click", 0.0)
        self.span(0.45, 0.85, FadeIn(pb), FadeIn(tb, scale=0.9))
        self.cue("thud", 0.0)
        self.finish_line(0.2)

        self.say("b7_c")
        self.play(FadeOut(VGroup(grp, pa, pb, ta, tb)), run_time=0.4)
        ch = Chart(7.6, 4.0, xr=(0, 85), yr=(0, 400), xlabel="loss", ylabel="gain needed to get back",
                   xticks=[(i, "%d%%" % i) for i in (0, 20, 40, 60, 80)], yticks=[(0, "0"), (100, "100%"), (200, "200%"), (300, "300%"), (400, "400%")]).move_to([-2.2, -0.5, 0])
        xs = np.linspace(0, 79, 80)
        cv = ch.curve(xs, [100 * (1.0 / (1 - x / 100.0) - 1) for x in xs], C_AMBER, 6)
        fm = L("gain needed  =  1 / (1 - loss) - 1", 36, C_AMBER).move_to([-2.2, 2.2, 0])
        self.span(0.0, 0.2, FadeIn(ch))
        self.span(0.2, 0.45, Create(cv))
        self.span(0.45, 0.65, FadeIn(fm))
        for lo, col in ((10, C_GREEN), (50, C_RED)):
            g = 100 * (1.0 / (1 - lo / 100.0) - 1)
            d = ch.dot(lo, g, col, 0.15)
            tl = L("-%d%% needs +%d%%" % (lo, round(g)), 26, col).next_to(d, UR if lo == 10 else UL, buff=0.1)
            a = 0.65 if lo == 10 else 0.8
            self.span(a, a + 0.14, FadeIn(d, scale=1.5), FadeIn(tl))
            self.cue("click", 0.0)
        self.finish_line(0.2)

        self.say("b7_d")
        d78 = ch.dot(78, 354.5, C_RED, 0.2)
        l78 = L("-78%", 40, C_RED).next_to(d78, LEFT, buff=0.15)
        r78 = L("+355%", 64, C_RED).move_to([4.6, 0.4, 0])
        n1 = chip("Nasdaq 2000-02: -78%", C_VIOLET, 26).move_to([4.6, -0.7, 0])
        n2 = chip("even again: ~15 years", C_RED, 26).move_to([4.6, -1.6, 0])
        for n in (n1, n2):
            fit(n, max_w=4.8)
        self.span(0.0, 0.3, FadeIn(d78, scale=2.0), FadeIn(l78))
        self.cue("thud", 0.0)
        self.span(0.3, 0.55, FadeIn(r78, scale=0.8))
        self.span(0.55, 0.75, FadeIn(n1))
        self.span(0.75, 0.95, FadeIn(n2))
        self.finish_line(0.5)


# ================================================================ 8  fiber vs chips
class B08Fiber(RS):
    BED = "warm"

    def construct(self):
        tag = sec_tag(8, "FIBER VERSUS CHIPS")
        self.add(tag)
        # --- a: dark fiber picture
        bundle = VGroup()
        for i in range(9):
            lit = i in (2, 6)
            ln = Line([-5.6, 0, 0], [5.6, 0, 0]).set_stroke(C_CYAN if lit else "#3A3A44", 8 if lit else 6)
            bundle.add(ln)
        bundle.arrange(DOWN, buff=0.22).move_to([0, 0.0, 0])
        ttl = L("Late 1990s: fiber optic cable", 40, INK).move_to([0, 2.5, 0])
        cap = note("much of the new capacity sat unused for years", 30).move_to([0, -2.5, 0])
        self.say("b8_a")
        self.span(0.0, 0.25, FadeIn(ttl))
        self.span(0.25, 0.6, LaggedStart(*[Create(l) for l in bundle], lag_ratio=0.1))
        self.cue("whoosh", 0.0)
        self.span(0.65, 0.95, FadeIn(cap))
        self.finish_line(0.2)

        # --- b: yearly hurdle bars
        self.say("b8_b")
        self.play(FadeOut(VGroup(bundle, ttl, cap)), run_time=0.4)
        vals = [charge(3), charge(4), charge(6), charge(25)]
        hb = HBars(vals, ["Chips, 3-year life", "Chips, 4-year life", "Chips, 6-year life", "Fiber, 25-year life"], [C_RED, C_AMBER, C_AMBER, C_GREEN],
                   scale=0.165, fmts=["$%.1fB"] * 4, bh=0.7, gap=0.4, vsize=32, lsize=28, label_w=3.7)
        hb.move_to([0.0, 0.3, 0])
        cap2 = note("yearly break-even per $100B, cost of money 10%", 26).move_to([0, 2.8, 0])
        self.span(0.0, 0.15, FadeIn(cap2), FadeIn(hb.axis))
        for i in range(4):
            self.span(0.15 + 0.17 * i, 0.3 + 0.17 * i, GrowFromEdge(hb.bars[i], LEFT), FadeIn(hb.vlabs[i]), FadeIn(hb.llabs[i]))
            self.cue("click", 0.0)
        ratio = chip("4-year chips vs 25-year fiber: 2.9 x the hurdle", C_RED, 28).move_to([0, -3.1, 0])
        fit(ratio, max_w=12.5)
        self.span(0.85, 0.98, FadeIn(ratio, scale=0.9))
        self.cue("thud", 0.0)
        self.finish_line(0.2)

        # --- c: waiting
        self.say("b8_c")
        self.play(FadeOut(VGroup(hb, cap2, ratio)), run_time=0.4)
        pl = panel(6.0, 3.4, PANEL, C_GREEN).move_to([-3.4, 0.2, 0])
        pr = panel(6.0, 3.4, PANEL, C_RED).move_to([3.4, 0.2, 0])
        tl = VGroup(L("FIBER", 48, C_GREEN), L("can wait for", 32), L("demand to catch up", 32)).arrange(DOWN, buff=0.2).move_to(pl)
        tr = VGroup(L("CHIPS", 48, C_RED), L("lose value", 32), L("while they wait", 32)).arrange(DOWN, buff=0.2).move_to(pr)
        self.span(0.0, 0.4, FadeIn(pl), FadeIn(tl, shift=RIGHT * 0.2))
        self.span(0.45, 0.85, FadeIn(pr), FadeIn(tr, shift=LEFT * 0.2))
        self.cue("click", 0.0)
        self.finish_line(0.2)

        # --- d: the bull's test
        self.say("b8_d")
        self.play(FadeOut(VGroup(pl, pr, tl, tr)), run_time=0.4)
        h1 = L("Bull's test: do chips get reused?", 44, C_GREEN).move_to([0, 2.4, 0])
        a1 = L("4 years", 50, C_AMBER).move_to([-4.2, 0.6, 0])
        ar = Arrow([-2.7, 0.6, 0], [2.7, 0.6, 0], buff=0, stroke_width=8, color=C_GREEN)
        a2 = L("6 years", 50, C_GREEN).move_to([4.2, 0.6, 0])
        b1 = L("$31.5B", 56, C_AMBER).move_to([-4.2, -0.6, 0])
        b2 = L("$23.0B", 56, C_GREEN).move_to([4.2, -0.6, 0])
        dn = chip("hurdle falls 27%", C_GREEN, 38, pad_x=0.5).move_to([0, -2.0, 0])
        self.span(0.0, 0.25, FadeIn(h1))
        self.span(0.25, 0.5, FadeIn(a1), FadeIn(b1))
        self.span(0.5, 0.7, FadeIn(ar), FadeIn(a2), FadeIn(b2))
        self.cue("ding", 0.0)
        self.span(0.75, 0.95, FadeIn(dn, scale=0.85))
        self.finish_line(0.5)


# ================================================================ 9  what you must believe
class B09Believe(RS):
    BED = "lab"

    def construct(self):
        tag = sec_tag(9, "WHAT YOU MUST BELIEVE")
        self.add(tag)
        a1 = chip("$100B of chips", C_CYAN, 34)
        a2 = chip("cost of money 10%", C_GREEN, 34)
        a3 = chip("50% margin (illustrative)", C_VIOLET, 34)
        row = VGroup(a1, a2, a3).arrange(RIGHT, buff=0.35).move_to([0, 1.4, 0])
        fit(row, max_w=13.0)
        eq = L("revenue needed  =  yearly charge / margin", 46, C_AMBER).move_to([0, -0.8, 0])
        fit(eq, max_w=12.8)
        self.say("b9_a")
        for i, a in enumerate((a1, a2, a3)):
            self.span(0.12 * i + 0.02, 0.12 * i + 0.16, FadeIn(a, shift=DOWN * 0.2))
            self.cue("click", 0.0)
        self.span(0.5, 0.9, FadeIn(eq, scale=0.95))
        self.finish_line(0.2)

        self.say("b9_b")
        self.play(FadeOut(VGroup(row, eq)), run_time=0.4)
        vals = [charge(6) / 0.5, charge(4) / 0.5, charge(3) / 0.5]
        hb = HBars(vals, ["Chips last 6 years", "Chips last 4 years", "Chips last 3 years"], [C_GREEN, C_AMBER, C_RED], scale=0.072,
                   fmts=["$%.0fB / yr"] * 3, bh=0.9, gap=0.5, vsize=36, lsize=30, label_w=3.8)
        hb.move_to([-0.2, 0.1, 0])
        cap = note("revenue needed per year to justify $100B of chips", 26).move_to([0, 2.7, 0])
        self.span(0.0, 0.12, FadeIn(cap), FadeIn(hb.axis))
        for i in range(3):
            self.span(0.12 + 0.25 * i, 0.3 + 0.25 * i, GrowFromEdge(hb.bars[i], LEFT), FadeIn(hb.vlabs[i]), FadeIn(hb.llabs[i]))
            self.cue("click", 0.0)
        self.finish_line(0.2)

        self.say("b9_c")
        self.play(FadeOut(VGroup(hb, cap)), run_time=0.4)
        hd = L("Microsoft's pace: about $100B a year on chips", 36, MUTED, NORMAL).move_to([0, 2.4, 0])
        fit(hd, max_w=12.8)
        ps = VGroup()
        for ttl, sub, col in (("CHIP LIFE", "how long they last", C_CYAN), ("POWER", "does it arrive on time", C_AMBER), ("WHO PAYS", "customers' own money", C_GREEN)):
            p = panel(4.0, 2.6, PANEL, col)
            t = VGroup(L(ttl, 44, col), L(sub, 26, INK, NORMAL)).arrange(DOWN, buff=0.2).move_to(p)
            fit(t, max_w=3.6)
            ps.add(VGroup(p, t))
        ps.arrange(RIGHT, buff=0.4).move_to([0, 0.2, 0])
        self.span(0.0, 0.2, FadeIn(hd))
        for i in range(3):
            self.span(0.25 + 0.22 * i, 0.4 + 0.22 * i, FadeIn(ps[i], shift=UP * 0.3))
            self.cue("pop", 0.0)
        self.finish_line(0.2)

        self.say("b9_d")
        x1 = VGroup(L("Life 6 -> 3 years", 30), L("x 1.75", 60, C_RED)).arrange(DOWN, buff=0.1)
        x2 = VGroup(L("Margin 50% -> 35%", 30), L("x 1.43", 60, C_AMBER)).arrange(DOWN, buff=0.1)
        x3 = VGroup(L("Both", 30), L("x 2.5", 80, C_RED)).arrange(DOWN, buff=0.1)
        res = VGroup(x1, x2, x3).arrange(RIGHT, buff=1.0).move_to([0, -2.3, 0])
        fit(res, max_w=12.8)
        nt = note("break-even revenue, illustrative examples", 22).move_to([0, -3.65, 0])
        self.span(0.0, 0.3, FadeIn(x1, shift=UP * 0.2), Indicate(ps[0], scale_factor=1.05))
        self.span(0.3, 0.6, FadeIn(x2, shift=UP * 0.2), Indicate(ps[2], scale_factor=1.05))
        self.span(0.6, 0.9, FadeIn(x3, scale=0.85), FadeIn(nt))
        self.cue("thud", 0.0)
        self.finish_line(0.5)


# ================================================================ 10  close
class B10Close(RS):
    BED = "warm"

    def construct(self):
        tag = sec_tag(10, "THE QUESTION")
        self.add(tag)
        b1 = chip("BUILD-OUT", C_GREEN, 46, pad_x=0.6, pad_y=0.28).move_to([-3.7, 1.3, 0])
        b2 = chip("BUBBLE", C_RED, 46, pad_x=0.6, pad_y=0.28).move_to([3.7, 1.3, 0])
        orr = L("or", 44, MUTED, NORMAL).move_to([0, 1.3, 0])
        sub = L("same spending, two names", 34, MUTED, NORMAL).move_to([0, -0.5, 0])
        self.say("b10_a")
        self.span(0.0, 0.35, FadeIn(b1, scale=0.85))
        self.span(0.35, 0.55, FadeIn(orr))
        self.span(0.55, 0.85, FadeIn(b2, scale=0.85))
        self.cue("click", 0.0)
        self.span(0.85, 0.98, FadeIn(sub))
        self.finish_line(0.2)

        self.say("b10_b")
        self.play(FadeOut(VGroup(b1, b2, orr, sub)), run_time=0.4)
        ch = Chart(9.0, 4.0, xr=(0, 6), yr=(0, 100), xlabel="time", ylabel="value", xticks=[], yticks=[], grid=False).move_to([-1.8, -0.3, 0])
        xs = np.linspace(0, 6, 60)
        wear = ch.curve(xs, [100 * 0.5 ** (x / 2.2) for x in xs], C_RED, 6)
        rev = ch.curve(xs, [100 / (1 + np.exp(-(x - 3.8) * 1.2)) for x in xs], C_GREEN, 6)
        sw = Line(LEFT * 0.3, RIGHT * 0.3).set_stroke(C_RED, 7).move_to([4.3, 1.5, 0])
        sg = Line(LEFT * 0.3, RIGHT * 0.3).set_stroke(C_GREEN, 7).move_to([4.3, 0.3, 0])
        tw = L("equipment\nwears out", 24, C_RED).move_to([5.6, 1.5, 0])
        tg = L("revenue\narrives", 24, C_GREEN).move_to([5.6, 0.3, 0])
        lw = VGroup(sw, tw)
        lr = VGroup(sg, tg)
        ill = chip("ILLUSTRATIVE", C_VIOLET, 22).move_to([5.5, 3.0, 0])
        key = L("Which line\nwins the race?", 28, C_AMBER).move_to([5.1, -1.0, 0])
        self.span(0.0, 0.15, FadeIn(ch), FadeIn(ill))
        self.span(0.15, 0.5, Create(wear), FadeIn(lw))
        self.span(0.5, 0.85, Create(rev), FadeIn(lr))
        self.cue("swell", 0.0)
        self.span(0.85, 0.98, FadeIn(key))
        self.finish_line(0.2)

        self.say("b10_c")
        self.play(FadeOut(VGroup(ch, wear, rev, lw, lr, ill, key)), run_time=0.4)
        q = L("Which number breaks first?", 64).move_to([0, 2.4, 0])
        fit(q, max_w=12.6)
        o1 = chip("CHIP LIFE", C_CYAN, 44, pad_x=0.6, pad_y=0.3)
        o2 = chip("POWER", C_AMBER, 44, pad_x=0.6, pad_y=0.3)
        o3 = chip("WHO PAYS", C_GREEN, 44, pad_x=0.6, pad_y=0.3)
        opts = VGroup(o1, o2, o3).arrange(RIGHT, buff=0.5).move_to([0, 0.2, 0])
        fit(opts, max_w=12.8)
        wm = wordmark(24).to_corner(DR, buff=0.5)
        self.span(0.0, 0.25, FadeIn(q, shift=UP * 0.2))
        for i, o in enumerate(opts):
            self.span(0.25 + 0.15 * i, 0.38 + 0.15 * i, FadeIn(o, scale=0.85))
            self.cue("click", 0.0)
        self.span(0.75, 0.9, Indicate(o1, scale_factor=1.08), FadeIn(wm))
        self.span(0.85, 0.95, Indicate(o2, scale_factor=1.08))
        self.span(0.92, 0.99, Indicate(o3, scale_factor=1.08))
        self.finish_line(1.0)
