"""scenes_long.py - "Alex and the Oven" long form (16:9). Story first, numbers as the bridge.
Every scene extends SRS (moving camera + RS clock). ASCII only. No promotions.
Illustrative numbers are labelled on screen.
"""
from story_lib import *  # noqa: F401,F403


def wm():
    return ST("MINDSCOPE", 16, GOLD_DIM, BOLD).to_corner(DL, buff=0.3)


def money_row(label, val, color=GOLD, size=30):
    return VGroup(ST(label, size, SMUTE), STB(val, size + 4, color)).arrange(RIGHT, buff=0.3)


# ================================================================ 1  hook
class S01Hook(SRS):
    BED = "warm"

    def construct(self):
        self.add(wm())
        # --- a: bakery, line at the door
        ground = Line([-8, -2.3, 0], [8, -2.3, 0], color=NPANEL2, stroke_width=4)
        shop = bakery(2.6).move_to([-4.3, 0.0, 0]).align_to(ground, DOWN)
        a = baker().scale(2.4).next_to(shop, RIGHT, buff=0.3).align_to(ground, DOWN).shift(UP * 0.04)
        q = crowd(5, 1.6, buff=0.3).arrange(RIGHT, buff=0.3).next_to(a, RIGHT, buff=0.7).align_to(ground, DOWN).shift(UP * 0.04)
        nm = pill("ALEX", GOLD, 28).next_to(a, UP, buff=0.5)
        self.say("h_a")
        self.span(0.0, 0.2, FadeIn(ground), FadeIn(shop, shift=UP * 0.3))
        self.span(0.2, 0.4, FadeIn(a, shift=LEFT * 0.3), FadeIn(nm))
        self.span(0.4, 0.8, LaggedStart(*[FadeIn(p, shift=LEFT * 0.4) for p in q], lag_ratio=0.25))
        self.cue("pop", 0.0)
        self.finish_line(0.2)

        # --- b: the idea (big oven appears)
        idea = bubble("ten times more bread!", 26)
        idea.next_to(a, UP, buff=0.3).shift(RIGHT * 2.2)
        ov = Oven(3.0).move_to([2.2, 0.0, 0]).align_to(ground, DOWN)
        self.say("h_b")
        self.span(0.0, 0.25, FadeOut(nm), FadeIn(idea, scale=0.8))
        self.span(0.25, 0.6, FadeOut(q), self.zoom(a, 11.5))
        self.span(0.5, 0.8, FadeIn(ov, scale=0.5))
        self.span(0.8, 0.95, Indicate(ov, color=GOLD, scale_factor=1.06))
        self.cue("ding", 0.3)
        self.finish_line(0.2)

        # --- c: price tag + bank
        tag = pill("$100,000", GOLD, 40).next_to(ov, UP, buff=0.3)
        bk = bank_icon(1.5).move_to([-0.2, 2.2, 0])
        cn = VGroup(*[coin(0.22) for _ in range(5)])
        self.say("h_c")
        self.span(0.0, 0.25, FadeIn(tag, shift=DOWN * 0.2), FadeOut(idea))
        self.span(0.25, 0.45, FadeIn(bk, shift=DOWN * 0.3))
        path = Line(bk.get_bottom() + DOWN * 0.1, ov.get_top() + DOWN * 0.4)
        anims = []
        for i, c in enumerate(cn):
            c.move_to(bk.get_bottom())
            anims.append(Succession(Wait(i * 0.15), AnimationGroup(FadeIn(c, run_time=0.1), MoveAlongPath(c, path, run_time=0.8))))
        self.span(0.45, 0.9, AnimationGroup(*anims))
        self.cue("tick", 0.0)
        self.finish_line(0.2)

        # --- d: everyone has the same idea
        self.play(FadeOut(VGroup(cn, bk)), run_time=0.3)
        self.play(self.home(), run_time=0.6)
        self.say("h_d")
        shops = VGroup(*[bakery(1.1, False) for _ in range(5)]).arrange(RIGHT, buff=0.6).move_to([0, 2.2, 0])
        ovs = VGroup(*[Oven(1.6) for _ in range(5)]).arrange(RIGHT, buff=0.6).move_to([0, -0.7, 0])
        self.play(FadeOut(VGroup(shop, a, tag, ov)), run_time=0.3)
        self.span(0.0, 0.3, LaggedStart(*[FadeIn(s, shift=DOWN * 0.2) for s in shops], lag_ratio=0.2))
        self.span(0.3, 0.8, LaggedStart(*[FadeIn(o, scale=0.4) for o in ovs], lag_ratio=0.2))
        self.cue("pop", 0.3)
        self.finish_line(0.2)

        # --- e: swap to chips and tech
        self.say("h_e")
        names = ["META", "MSFT", "GOOG", "AMZN", "ORCL"]
        towers = VGroup(*[tower(1.5, 1.4 + 0.3 * i, SBLUE_LT, cols=2) for i in range(5)]).arrange(RIGHT, buff=0.7, aligned_edge=DOWN).move_to([0, 1.8, 0])
        chips = VGroup(*[chip_icon(1.1) for _ in range(5)]).arrange(RIGHT, buff=1.1).move_to([0, -1.4, 0])
        self.span(0.0, 0.5, *[Transform(ovs[i], chips[i]) for i in range(5)], *[Transform(shops[i], towers[i]) for i in range(5)])
        self.cue("swell", 0.0)
        lab = VGroup(*[ST(n, 24, SMUTE, BOLD).next_to(towers[i], DOWN, buff=0.15) for i, n in enumerate(names)])
        self.span(0.55, 0.9, FadeIn(lab))
        self.finish_line(0.2)

        # --- f: the real numbers
        self.say("h_f")
        self.play(FadeOut(VGroup(ovs, shops, lab)), run_time=0.3)
        c1 = VGroup(ST("META plans, this year", 28, SMUTE), STB("up to $145B", 54, GOLD)).arrange(DOWN, buff=0.15)
        c2 = VGroup(ST("MICROSOFT, one quarter", 28, SMUTE), STB("$37.5B", 54, SBLUE_LT)).arrange(DOWN, buff=0.15)
        p1 = VGroup(pnl(6.4, 3.2), c1)
        c1.move_to(p1[0])
        p2 = VGroup(pnl(6.4, 3.2), c2)
        c2.move_to(p2[0])
        grp = VGroup(p1, p2).arrange(RIGHT, buff=0.5).move_to([0, 0.6, 0])
        self.span(0.0, 0.45, FadeIn(p1, shift=UP * 0.3))
        self.span(0.45, 0.9, FadeIn(p2, shift=UP * 0.3))
        self.cue("pop", 0.0)
        self.finish_line(0.2)

        # --- g: the question
        self.say("h_g")
        q1 = STB("Smart expansion", 52, SGREEN)
        q2 = STB("Bubble", 52, SRED)
        vs = ST("or", 36, SMUTE)
        row = VGroup(q1, vs, q2).arrange(RIGHT, buff=0.5).move_to([0, -2.6, 0])
        self.span(0.0, 0.4, FadeIn(row))
        self.span(0.4, 0.95, Wiggle(row, scale_value=1.08, rotation_angle=0.02 * TAU))
        self.cue("heartbeat", 0.4)
        self.finish_line(0.3)
        self.clear_out()


# ================================================================ 2  question one: the oven's life
class S02OvenLife(SRS):
    BED = "warm"

    def construct(self):
        self.add(wm())
        ch = chapter("one", "How long will it last?", "the oven's life")
        self.say("l_a")
        self.span(0.0, 0.5, FadeIn(ch, shift=UP * 0.2))
        self.finish_line(0.3)
        self.play(FadeOut(ch), run_time=0.3)

        # --- b: oven ages
        ov = Oven(3.0).move_to([-3.6, 0.0, 0])
        yrs = ST("year 0", 28, GOLD).next_to(ov, DOWN, buff=0.4)
        self.say("l_b")
        self.span(0.0, 0.25, FadeIn(ov, scale=0.6), FadeIn(yrs))
        cr = ov.crack_lines()
        rs = ov.rust_spots()
        self.span(0.3, 0.9, AnimationGroup(*age_oven(ov), Create(cr), FadeIn(rs)), Transform(yrs, ST("year 6", 28, SRED).move_to(yrs)))
        self.cue("crack", 0.35)
        self.finish_line(0.2)

        # --- c: cost to earn back (loan, six years)
        panel = pnl(6.6, 4.6).move_to([3.4, 0.0, 0])
        r1 = money_row("oven price", "$100,000", GOLD, 28)
        r2 = money_row("loan interest", "10% a year", SMUTE, 28)
        r3 = money_row("expected life", "6 years", SBLUE_LT, 28)
        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(panel).shift(UP * 0.2)
        self.say("l_c")
        self.span(0.0, 0.2, FadeIn(panel))
        self.span(0.2, 0.4, FadeIn(r1, shift=LEFT * 0.2))
        self.span(0.4, 0.6, FadeIn(r2, shift=LEFT * 0.2))
        self.span(0.6, 0.8, FadeIn(r3, shift=LEFT * 0.2))
        self.cue("tick", 0.0)
        self.finish_line(0.2)

        # --- d: 23 thousand a year (blocks)
        self.say("l_d")
        out = VGroup(r1, r2, r3)
        big6 = STB("$23K", 80, GOLD)
        sub6 = ST("a year to break even (6 yr oven)", 26, SMUTE)
        res6 = VGroup(big6, sub6).arrange(DOWN, buff=0.2).move_to(panel)
        self.span(0.0, 0.2, FadeOut(out))
        self.span(0.2, 0.6, FadeIn(res6, scale=0.7))
        self.cue("ding", 0.2)
        self.finish_line(0.2)

        # --- e: three years
        self.say("l_e")
        life = life_bar(5.4, 6).move_to([-3.6, -3.1, 0])
        self.span(0.0, 0.2, FadeIn(life))
        big3 = STB("$40K", 80, SRED)
        sub3 = ST("a year (3 yr oven)", 26, SMUTE)
        res3 = VGroup(big3, sub3).arrange(DOWN, buff=0.2).move_to(panel)
        self.span(0.25, 0.5, FadeOut(res6), life[3:].animate.set_fill(RUST, 1))
        self.span(0.5, 0.75, FadeIn(res3, scale=0.7))
        self.cue("buzz", 0.5)
        pc = pill("+75% pressure", SRED, 34).next_to(panel, DOWN, buff=0.35)
        self.span(0.75, 0.95, FadeIn(pc, scale=0.8), Wiggle(pc))
        self.finish_line(0.2)

        # --- f: remember
        self.say("l_f")
        key = STB("short life  =  high hurdle", 44, GOLD).move_to([0, 3.0, 0])
        self.play(FadeOut(VGroup(ov, yrs, cr, rs, life, panel, res3, pc)), run_time=0.35)
        key.move_to(ORIGIN)
        self.span(0.0, 0.6, Write(key))
        self.cue("chime_ok", 0.3)
        self.finish_line(0.2)

        # --- g: chips
        self.say("l_g")
        chipg = chip_icon(1.5).move_to([-3.4, 0.2, 0])
        newc = chip_icon(1.5, GOLD).move_to([3.4, 0.2, 0])
        old = ST("old chip", 26, SMUTE).next_to(chipg, DOWN, buff=0.5)
        new = ST("new, faster chip", 26, GOLD).next_to(newc, DOWN, buff=0.5)
        arr = Arrow(chipg.get_right() + RIGHT * 0.3, newc.get_left() + LEFT * 0.3, color=GOLD, buff=0.1)
        self.span(0.0, 0.25, key.animate.shift(UP * 3.0).scale(0.7))
        self.span(0.1, 0.35, FadeIn(chipg), FadeIn(old))
        self.span(0.35, 0.55, FadeIn(newc, shift=LEFT * 0.4), FadeIn(new), GrowArrow(arr))
        q = STB("4 years?  6 years?", 48, SWHITE).move_to([0, -2.6, 0])
        self.span(0.65, 0.9, FadeIn(q), chipg.animate.set_opacity(0.35))
        self.cue("whoosh", 0.35)
        self.finish_line(0.3)
        self.clear_out()


# ================================================================ 3  the accountant
class S03Accountant(SRS):
    BED = "market"

    def construct(self):
        self.add(wm())
        acc = person("#9AA6B8", SRED, 2.6).move_to([-5.2, -0.6, 0])
        glasses = VGroup(Circle(radius=0.07, color=SWHITE, stroke_width=3), Circle(radius=0.07, color=SWHITE, stroke_width=3)).arrange(RIGHT, buff=0.05).move_to(acc[1])
        acc.add(glasses)
        lab = pill("THE ACCOUNTANT", SMUTE, 22).next_to(acc, DOWN, buff=0.3)
        alx = baker().scale(2.6).move_to([-2.6, -0.6, 0])
        self.say("a_a")
        self.span(0.0, 0.4, FadeIn(alx, shift=RIGHT * 0.3))
        self.span(0.4, 0.8, FadeIn(acc, shift=LEFT * 0.3), FadeIn(lab))
        self.cue("pop", 0.4)
        self.finish_line(0.2)

        # --- b: spread the cost
        ov = Oven(2.6).move_to([1.8, -0.5, 0])
        slices = VGroup(*[Rectangle(width=0.9, height=0.5).set_fill(GOLD, 0.85).set_stroke(NAVY, 2) for _ in range(4)]).arrange(RIGHT, buff=0.05).move_to([4.4, 2.4, 0])
        self.say("a_b")
        self.span(0.0, 0.3, FadeIn(ov, scale=0.6))
        self.span(0.3, 0.8, LaggedStart(*[FadeIn(s, shift=DOWN * 0.4) for s in slices], lag_ratio=0.25))
        t = ST("each slice = a yearly expense", 26, GOLD).next_to(slices, DOWN, buff=0.3)
        self.span(0.75, 0.95, FadeIn(t))
        self.cue("tick", 0.4)
        self.finish_line(0.2)

        # --- c: 4 vs 6 years
        self.say("a_c")
        self.play(FadeOut(VGroup(slices, t, ov)), run_time=0.3)
        b4 = Rectangle(width=2.0, height=2.5).set_fill(GOLD, 0.9).set_stroke(width=0)
        b6 = Rectangle(width=2.0, height=1.67).set_fill(SBLUE, 0.9).set_stroke(width=0)
        g = VGroup(VGroup(b4, ST("$25.0K", 32, SWHITE, BOLD).move_to(b4), ST("4 year life", 24, SMUTE)),
                   VGroup(b6, ST("$16.7K", 32, SWHITE, BOLD).move_to(b6), ST("6 year life", 24, SMUTE)))
        for gg, bb in zip(g, (b4, b6)):
            gg[2].next_to(bb, DOWN, buff=0.2)
        g[0].move_to([2.2, 0.3, 0])
        g[1].move_to([5.2, 0.3, 0])
        # align bottoms
        g[1].shift(DOWN * (g[1][0].get_bottom()[1] - g[0][0].get_bottom()[1]) * 1.0)
        ttl = ST("yearly expense, same oven", 26, SMUTE).move_to([3.7, 2.9, 0])
        self.span(0.0, 0.35, FadeIn(ttl), GrowFromEdge(b4, DOWN), FadeIn(g[0][1:]))
        self.span(0.35, 0.8, GrowFromEdge(b6, DOWN), FadeIn(g[1][1:]))
        self.finish_line(0.2)

        # --- d: looks more profitable
        self.say("a_d")
        gap = pill("$8.3K higher profit on paper", SGREEN, 28).move_to([3.7, -2.7, 0])
        arrow = Arrow(b4.get_top() + UP * 0.1, b6.get_top() + UP * 0.1, color=SGREEN, buff=0.05) if False else None
        self.span(0.0, 0.3, FadeIn(gap, scale=0.8))
        self.span(0.3, 0.7, Indicate(b6, color=SGREEN, scale_factor=1.05))
        cash = VGroup(ST("cash spent:", 28, SMUTE), STB("the same", 34, GOLD)).arrange(RIGHT, buff=0.2).move_to([-3.6, 2.6, 0])
        self.span(0.5, 0.9, FadeIn(cash))
        self.cue("ding", 0.0)
        self.finish_line(0.2)

        # --- e: Burry
        self.say("a_e")
        self.play(FadeOut(VGroup(acc, lab, alx, g, ttl, gap, cash)), run_time=0.4)
        cd = pnl(8.6, 3.4)
        n1 = STB("Michael Burry", 36, GOLD)
        n2 = ST("estimates the profit boost at", 28, SMUTE)
        n3 = STB("$176B", 92, SRED)
        n4 = ST("his estimate, not an audited fact", 22, SMUTE)
        cdg = VGroup(n1, n2, n3, n4).arrange(DOWN, buff=0.15).move_to(cd)
        card = VGroup(cd, cdg).move_to([0, 0.2, 0])
        self.span(0.0, 0.4, FadeIn(card, scale=0.85))
        self.cue("swell", 0.2)
        self.span(0.5, 0.9, Indicate(n3, color=SRED))
        self.finish_line(0.2)

        # --- f: the companies disagree (timeline)
        self.say("a_f")
        self.play(FadeOut(card), run_time=0.3)
        rowsd = [("Alphabet", "servers: 4 yrs  ->  6 yrs", SBLUE_LT, "longer"),
                 ("Amazon", "servers: 6 yrs  ->  5 yrs", SGREEN, "shorter"),
                 ("Nvidia", "4 to 6 years is fair", GOLD, "defends")]
        cards = VGroup()
        for n, d, c, tg in rowsd:
            bx = pnl(11.0, 1.1, stroke=c)
            nn = STB(n, 32, c).move_to(bx.get_left() + RIGHT * 2.0)
            dd = ST(d, 30, SWHITE).move_to(bx.get_center() + RIGHT * 0.6)
            tt = pill(tg, c, 20).move_to(bx.get_right() + LEFT * 1.1)
            cards.add(VGroup(bx, nn, dd, tt))
        cards.arrange(DOWN, buff=0.3).move_to([0, 0.2, 0])
        self.span(0.0, 0.3, FadeIn(cards[0], shift=UP * 0.2))
        self.span(0.3, 0.6, FadeIn(cards[1], shift=UP * 0.2))
        self.span(0.6, 0.9, FadeIn(cards[2], shift=UP * 0.2))
        self.cue("click", 0.0)
        self.finish_line(0.2)

        # --- g: nobody can look inside
        self.say("a_g")
        ov2 = Oven(2.0).move_to([0, -2.6, 0]).set_opacity(0.0)
        q = STB("Who is right?", 56, GOLD).move_to([0, -2.7, 0])
        self.span(0.0, 0.35, cards.animate.set_opacity(0.45).shift(UP * 0.3))
        self.span(0.35, 0.8, FadeIn(q, scale=0.8))
        self.span(0.6, 0.95, Wiggle(q))
        self.cue("heartbeat", 0.3)
        self.finish_line(0.3)
        self.clear_out()


# ================================================================ 4  question two: power
class S04Power(SRS):
    BED = "tense"

    def construct(self):
        self.add(wm())
        ch = chapter("two", "Is there power?", "an oven needs electricity")
        self.say("p_a")
        self.span(0.0, 0.5, FadeIn(ch, shift=UP * 0.2))
        self.finish_line(0.3)
        self.play(FadeOut(ch), run_time=0.3)

        # --- b/c: oven waits in the dark
        ground = Line([-8, -2.0, 0], [8, -2.0, 0], color=NPANEL2, stroke_width=4)
        ov = Oven(3.0).move_to([-4.2, -0.7, 0]).align_to(ground, DOWN)
        p1 = pole(4.2).move_to([1.2, 0.1, 0]).align_to(ground, DOWN)
        p2 = pole(4.2).move_to([5.8, 0.1, 0]).align_to(ground, DOWN)
        w1 = wire(p1.tl + p1.get_center() * 0, p2.tl, 0.4)
        w1 = wire(p1.get_center() + p1.tl - p1.get_center() + UP * 0, p2.get_center() + p2.tl - p2.get_center(), 0.4)
        w1 = wire([p1.get_center()[0] - 0.6, p1.get_center()[1] + 1.85, 0], [p2.get_center()[0] - 0.6, p2.get_center()[1] + 1.85, 0], 0.5)
        w2 = wire([p1.get_center()[0] + 0.6, p1.get_center()[1] + 1.85, 0], [p2.get_center()[0] + 0.6, p2.get_center()[1] + 1.85, 0], 0.5)
        bk = bolt(1.0).move_to([3.5, 1.9, 0])
        al = alex(2.2).next_to(ov, RIGHT, buff=0.4).align_to(ground, DOWN).shift(UP * 0.04)
        self.say("p_b")
        self.span(0.0, 0.25, FadeIn(ground), FadeIn(ov), FadeIn(al))
        self.span(0.25, 0.55, FadeIn(VGroup(p1, p2)), Create(w1), Create(w2))
        ph = bubble("Connected in... five years.", 24, SWHITE, GOLD).move_to([3.5, 2.6, 0])
        self.span(0.55, 0.9, FadeIn(ph, scale=0.8), FadeIn(bk))
        self.cue("buzz", 0.55)
        self.finish_line(0.2)

        self.say("p_c")
        self.play(FadeOut(VGroup(ph, bk)), run_time=0.2)
        dark = Rectangle(width=FW, height=FH).set_fill(NAVY, 0.55).set_stroke(width=0)
        cl = clock(0.7).move_to([-3.8, 2.4, 0])
        yr = ST("waiting...", 28, SRED).next_to(cl, RIGHT, buff=0.3)
        self.span(0.0, 0.3, ov.glow.animate.set_fill("#3A2A22", 0.9), FadeIn(cl), FadeIn(yr))
        self.span(0.3, 0.95, Rotate(cl.hand, angle=-TAU * 5, about_point=cl[3].get_center(), rate_func=linear))
        self.cue("tick", 0.3)
        self.finish_line(0.2)

        # --- d: decay curve (illustrative)
        self.say("p_d")
        self.play(FadeOut(VGroup(ground, ov, p1, p2, w1, w2, al, cl, yr)), run_time=0.3)
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 100, 25], x_length=8.0, y_length=4.2, tips=False,
                  axis_config={"color": SMUTE, "stroke_width": 2, "include_numbers": False}).move_to([-1.4, -0.2, 0])
        curve = ax.plot(lambda x: 100 * 0.5 ** (x / 2.0), x_range=[0, 5], color=GOLD, stroke_width=6)
        xl = ST("years waiting", 22, SMUTE).next_to(ax, DOWN, buff=0.25)
        yl = ST("value left (illustrative)", 22, SMUTE).next_to(ax, UP, buff=0.2).align_to(ax, LEFT)
        dot = Dot(ax.c2p(5, 100 * 0.5 ** 2.5), color=SRED, radius=0.12)
        tg = pill("under 20%", SRED, 30).next_to(dot, UP, buff=0.35).shift(LEFT * 0.4)
        self.span(0.0, 0.2, FadeIn(ax), FadeIn(xl), FadeIn(yl))
        self.span(0.2, 0.75, Create(curve))
        self.span(0.75, 0.95, FadeIn(dot), FadeIn(tg, scale=0.8))
        self.cue("whoosh", 0.2)
        self.finish_line(0.2)

        # --- e: Virginia / Dominion
        self.say("p_e")
        self.play(FadeOut(VGroup(ax, curve, xl, yl, dot, tg)), run_time=0.3)
        va = pnl(9.2, 3.4)
        h1 = ST("Virginia - utility Dominion", 28, SMUTE)
        h2 = STB("4 to 7 years", 90, GOLD)
        h3 = ST("expected wait for big data center connections", 24, SMUTE)
        vg = VGroup(h1, h2, h3).arrange(DOWN, buff=0.15).move_to(va)
        card = VGroup(va, vg).move_to([0, 0.3, 0])
        self.span(0.0, 0.5, FadeIn(card, scale=0.85))
        self.cue("ding", 0.2)
        self.finish_line(0.2)

        # --- f: Texas grid, 10x10
        self.say("p_f")
        self.play(FadeOut(card), run_time=0.3)
        q = VGroup(*[Square(0.34).set_fill(NPANEL2, 1).set_stroke(NAVY, 2) for _ in range(100)]).arrange_in_grid(rows=10, cols=10, buff=0.04)
        q.move_to([-3.5, 0.0, 0])
        rec = VGroup(*q[:21]).copy()
        t1 = VGroup(STB("438 GW", 56, GOLD), ST("requests in the Texas grid queue", 24, SMUTE)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([3.0, 1.2, 0])
        t2 = VGroup(STB("91 GW", 56, SBLUE_LT), ST("all-time record demand (the filled blocks)", 24, SMUTE)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([3.0, -0.8, 0])
        self.span(0.0, 0.3, FadeIn(q), FadeIn(t1))
        self.span(0.45, 0.8, *[q[i].animate.set_fill(SBLUE_LT, 1) for i in range(21)], FadeIn(t2))
        self.cue("pop", 0.45)
        self.finish_line(0.2)

        # --- g: only one in five real -> double
        self.say("p_g")
        self.span(0.0, 0.35, *[q[i].animate.set_fill(GOLD, 1) for i in range(21, 42)])
        t3 = pill("1 in 5 real = grid must double", SRED, 30).move_to([3.0, -2.7, 0])
        self.span(0.4, 0.7, FadeIn(t3, scale=0.8))
        icons = VGroup(wire([2.0, -1.8, 0], [4.0, -1.8, 0], 0.3, SMUTE, 4), ST("wires, transformers, turbines: slow", 22, SMUTE)).arrange(DOWN, buff=0.1).move_to([3.0, -3.3, 0]) if False else None
        self.span(0.7, 0.95, Wiggle(t3))
        self.cue("buzz", 0.4)
        self.finish_line(0.2)

        # --- h: bull vs bear
        self.say("p_h")
        self.play(FadeOut(VGroup(q, t1, t2, t3)), run_time=0.3)
        bull = VGroup(pnl(5.8, 3.4, stroke=SGREEN), STB("BULL", 36, SGREEN), ST("demand is enormous", 28, SWHITE))
        bear = VGroup(pnl(5.8, 3.4, stroke=SRED), STB("BEAR", 36, SRED), ST("the power line is the limit", 28, SWHITE))
        for pn in (bull, bear):
            VGroup(pn[1], pn[2]).arrange(DOWN, buff=0.3).move_to(pn[0])
        both = VGroup(bull, bear).arrange(RIGHT, buff=0.5).move_to([0, 0.3, 0])
        self.span(0.0, 0.35, FadeIn(bull, shift=RIGHT * 0.3))
        self.span(0.35, 0.7, FadeIn(bear, shift=LEFT * 0.3))
        bt = STB("both can be right about the same number", 30, GOLD).move_to([0, -2.4, 0])
        self.span(0.7, 0.95, FadeIn(bt))
        self.cue("chime_ok", 0.7)
        self.finish_line(0.3)
        self.clear_out()


# ================================================================ 5  question three: who pays
class S05WhoPays(SRS):
    BED = "market"

    def construct(self):
        self.add(wm())
        ch = chapter("three", "Who is paying?", "follow the coins")
        self.say("w_a")
        self.span(0.0, 0.5, FadeIn(ch, shift=UP * 0.2))
        self.finish_line(0.3)
        self.play(FadeOut(ch), run_time=0.3)

        # layout: maker (left), Alex (right), coins loop
        mk = factory_icon(1.7).move_to([-4.2, -0.2, 0])
        mkl = pill("OVEN MAKER", GOLD, 20).next_to(mk, DOWN, buff=0.3)
        al = baker().scale(2.2).move_to([4.2, -0.2, 0])
        all_ = pill("ALEX", GOLD, 20).next_to(al, DOWN, buff=0.3)
        self.say("w_b")
        self.span(0.0, 0.3, FadeIn(mk), FadeIn(mkl))
        self.span(0.3, 0.55, FadeIn(al), FadeIn(all_))
        sp = bubble("I'll lend you the money. Just buy my ovens.", 24, SWHITE, GOLD).move_to([-0.6, 2.4, 0])
        self.span(0.55, 0.95, FadeIn(sp, scale=0.8))
        self.finish_line(0.2)

        # --- c: ten ovens, sales jump
        self.say("w_c")
        ovs = VGroup(*[Oven(0.7) for _ in range(5)]).arrange(RIGHT, buff=0.15).move_to([4.0, -2.4, 0]) if False else None
        ten = pill("10 ovens", GOLD, 30).move_to([0.0, -2.4, 0])
        bars = VGroup(*[Rectangle(width=0.5, height=h).set_fill(SGREEN, 0.9).set_stroke(width=0) for h in (0.4, 0.6, 1.1)]).arrange(RIGHT, buff=0.15, aligned_edge=DOWN).next_to(mk, UP, buff=0.5).shift(RIGHT * 0.3)
        boss = bubble("Demand is exploding!", 26, SWHITE, SGREEN, "right").next_to(bars, RIGHT, buff=0.4).shift(UP * 0.1)
        self.span(0.0, 0.25, FadeOut(sp), FadeIn(ten))
        self.span(0.25, 0.7, LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.3))
        self.span(0.7, 0.95, FadeIn(boss, scale=0.8))
        self.cue("ding", 0.7)
        self.finish_line(0.2)

        # --- d: the coin loop
        self.say("w_d")
        self.play(FadeOut(VGroup(boss, ten, bars)), run_time=0.2)
        top = ArcBetweenPoints(mk.get_top() + UP * 0.1, al.get_top() + UP * 0.1, angle=-1.0).set_stroke(GOLD_DIM, 3)
        bot = ArcBetweenPoints(al.get_bottom() + DOWN * 0.9, mk.get_bottom() + DOWN * 0.9, angle=-1.0).set_stroke(GOLD_DIM, 3)
        l1 = ST("loan", 28, GOLD).next_to(top, UP, buff=0.1)
        l2 = ST("payment for ovens", 28, SBLUE_LT).next_to(bot, DOWN, buff=0.1)
        self.span(0.0, 0.2, Create(top), Create(bot), FadeIn(l1), FadeIn(l2))
        for i in range(3):
            self.span(0.25 + 0.22 * i, 0.5 + 0.22 * i, flow(top, GOLD, 8, 0.8), flow(bot, SBLUE_LT, 8, 0.8))
        self.cue("whoosh", 0.25)
        self.finish_line(0.2)

        # --- e: normal in small amounts
        self.say("w_e")
        nt = pill("lending to customers: old and normal, in small amounts", SGREEN, 26).move_to([0, 0.2, 0]).set_opacity(0)
        nt = pill("lending to customers is normal in small amounts", SGREEN, 28).move_to([0, 0.2, 0]).shift(DOWN * 0.0)
        self.span(0.0, 0.4, FadeIn(nt, scale=0.9))
        self.finish_line(0.2)

        # --- f: how big is the loop (half real)
        self.say("w_f")
        self.play(FadeOut(VGroup(nt, top, bot, l1, l2, mk, mkl, al, all_)), run_time=0.3)
        bar_all = VGroup(*[Rectangle(width=1.0, height=1.4).set_fill(SBLUE_LT, 1).set_stroke(NAVY, 3) for _ in range(10)]).arrange(RIGHT, buff=0).move_to([0, 0.5, 0])
        ttl = ST("all orders of the oven maker", 26, SMUTE).next_to(bar_all, UP, buff=0.3)
        self.span(0.0, 0.25, FadeIn(bar_all), FadeIn(ttl))
        self.span(0.3, 0.7, *[bar_all[i].animate.set_fill(GOLD, 1) for i in range(5)])
        k1 = VGroup(Brace(bar_all[:5], DOWN, color=GOLD), ST("paid with the maker's own money", 24, GOLD)).move_to([0, 0, 0])
        b1 = Brace(bar_all[:5], DOWN, color=GOLD)
        t1 = ST("funded by the maker", 26, GOLD).next_to(b1, DOWN, buff=0.15)
        b2 = Brace(bar_all[5:], DOWN, color=SBLUE_LT)
        t2 = ST("real outside demand", 26, SBLUE_LT).next_to(b2, DOWN, buff=0.15)
        self.span(0.65, 0.95, FadeIn(b1), FadeIn(t1), FadeIn(b2), FadeIn(t2))
        self.cue("click", 0.65)
        self.finish_line(0.2)

        # --- g: nobody can see the loop
        self.say("w_g")
        eye = STB("?", 90, GOLD).move_to([0, -2.9, 0]) if False else None
        q = STB("Nobody outside can see the size of that loop", 34, GOLD).move_to([0, -2.7, 0])
        self.span(0.0, 0.4, FadeIn(q))
        self.span(0.4, 0.95, Wiggle(bar_all[:5]))
        self.cue("heartbeat", 0.3)
        self.finish_line(0.3)
        self.clear_out()


# ================================================================ 6  question four: the index
class S06Index(SRS):
    BED = "tense"

    def construct(self):
        self.add(wm())
        ch = chapter("four", "Who gets hurt?", "if the bakers fail")
        self.say("i_a")
        self.span(0.0, 0.5, FadeIn(ch, shift=UP * 0.2))
        self.finish_line(0.3)
        self.play(FadeOut(ch), run_time=0.3)

        # --- b: seven bakeries = 35% of the town market (20 blocks wide grid)
        grid = VGroup(*[Square(0.5).set_fill(NPANEL2, 1).set_stroke(NAVY, 2) for _ in range(100)]).arrange_in_grid(rows=10, cols=10, buff=0.04).move_to([-4.0, 0.0, 0])
        seven = VGroup(*grid[:35])
        self.say("i_b")
        self.span(0.0, 0.3, FadeIn(grid))
        self.span(0.3, 0.7, *[seven[i].animate.set_fill(GOLD, 1) for i in range(35)])
        self.cue("pop", 0.3)
        t = VGroup(STB("35%", 92, GOLD), ST("of the market is just 7 bakeries", 30, SWHITE), ST("close to the real number for big tech", 24, SMUTE)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(grid, RIGHT, buff=0.8)
        self.span(0.5, 0.9, FadeIn(t, shift=LEFT * 0.3))
        self.finish_line(0.2)

        # --- c: they fall 30% -> market falls 10.5%
        self.say("i_c")
        self.span(0.0, 0.4, *[seven[i].animate.set_fill(SRED, 1) for i in range(35)])
        self.cue("thud", 0.0)
        self.span(0.4, 0.6, Wiggle(seven))
        t2 = VGroup(ST("7 fall 30%  =>", 30, SWHITE), STB("market falls 10.5%", 46, SRED), ST("0.35 x 30% = 10.5%", 26, SMUTE)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(grid, RIGHT, buff=0.8)
        self.span(0.6, 0.9, FadeOut(t), FadeIn(t2))
        self.finish_line(0.2)

        # --- d: climbing back is harder
        self.say("i_d")
        self.play(FadeOut(VGroup(grid, t2)), run_time=0.3)
        h = 2.8
        start = Rectangle(width=1.4, height=h).set_fill(SBLUE, 1).set_stroke(width=0)
        down = Rectangle(width=1.4, height=h * 0.5).set_fill(SRED, 1).set_stroke(width=0)
        up = Rectangle(width=1.4, height=h).set_fill(SGREEN, 1).set_stroke(width=0)
        g = VGroup(start, down, up).arrange(RIGHT, buff=1.6, aligned_edge=DOWN).move_to([0, -0.5, 0])
        lbs = [ST("start: 100", 24, SMUTE).next_to(start, DOWN, buff=0.2), ST("after -50%: 50", 24, SRED).next_to(down, DOWN, buff=0.2), ST("needs +100%", 24, SGREEN).next_to(up, DOWN, buff=0.2)]
        self.span(0.0, 0.3, GrowFromEdge(start, DOWN), FadeIn(lbs[0]))
        self.span(0.3, 0.6, GrowFromEdge(down, DOWN), FadeIn(lbs[1]))
        self.span(0.6, 0.9, GrowFromEdge(up, DOWN), FadeIn(lbs[2]))
        self.cue("whoosh", 0.3)
        self.finish_line(0.2)

        # --- e: dot-com
        self.say("i_e")
        self.play(FadeOut(VGroup(g, *lbs)), run_time=0.3)
        ax = Axes(x_range=[0, 20, 5], y_range=[0, 100, 25], x_length=11.0, y_length=5.0, tips=False, axis_config={"color": SMUTE, "stroke_width": 2}).move_to([0, -0.2, 0])
        pts = [(0, 100), (2, 22), (6, 25), (10, 45), (15, 100)]
        poly = VMobject().set_points_smoothly([ax.c2p(x, y) for x, y in pts]).set_stroke(GOLD, 6)
        dp = Dot(ax.c2p(2, 22), color=SRED, radius=0.12)
        l1 = pill("Nasdaq -78%", SRED, 30).next_to(dp, RIGHT, buff=0.4).shift(UP * 0.8)
        l2 = pill("about 15 years to get back", SGREEN, 32).move_to([3.0, 2.6, 0])
        yl = ST("illustrative path, not exact index levels", 20, SMUTE).next_to(ax, DOWN, buff=0.25)
        self.span(0.0, 0.15, FadeIn(ax), FadeIn(yl))
        self.span(0.15, 0.7, Create(poly))
        self.span(0.3, 0.45, FadeIn(dp), FadeIn(l1))
        self.span(0.7, 0.95, FadeIn(l2, scale=0.8))
        self.cue("crack", 0.3)
        self.finish_line(0.2)

        # --- f: retirement funds
        self.say("i_f")
        self.play(FadeOut(VGroup(ax, poly, dp, l1, l2, yl)), run_time=0.3)
        ppl = crowd(8, 1.9, buff=0.4).move_to([0, 0.6, 0])
        fund = pill("your retirement fund holds the same seven", GOLD, 30).move_to([0, -1.2, 0])
        self.span(0.0, 0.4, LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in ppl], lag_ratio=0.1))
        self.span(0.4, 0.8, FadeIn(fund, scale=0.85))
        self.span(0.8, 0.95, Wiggle(fund))
        self.cue("heartbeat", 0.4)
        self.finish_line(0.3)
        self.clear_out()


# ================================================================ 7  history's test
class S07History(SRS):
    BED = "wonder"

    def construct(self):
        self.add(wm())
        # --- a: fiber across the world
        ttl = pill("LATE 1990s", GOLD, 24).move_to([0, 3.2, 0])
        ground = Line([-8, -1.5, 0], [8, -1.5, 0], color=NPANEL2, stroke_width=4)
        a = tower(1.1, 1.6, SBLUE_LT).move_to([-5.0, -0.6, 0]).align_to(ground, DOWN)
        b = tower(1.1, 2.2, GOLD).move_to([5.0, -0.3, 0]).align_to(ground, DOWN)
        cab = Line([-4.4, -1.2, 0], [4.4, -1.2, 0], color=GOLD, stroke_width=6)
        self.say("f_a")
        self.span(0.0, 0.2, FadeIn(ttl), FadeIn(ground), FadeIn(a), FadeIn(b))
        self.span(0.2, 0.7, Create(cab))
        self.span(0.5, 0.95, flow(cab, SWHITE, 10, 1.2))
        self.cue("whoosh", 0.5)
        self.finish_line(0.2)

        # --- b: many went broke, cable unused
        self.say("f_b")
        dim = VGroup(*[Rectangle(width=0.15, height=0.3).set_fill(NPANEL2, 1).set_stroke(SMUTE, 1) for _ in range(1)])
        cross = pill("many went broke", SRED, 30).move_to([0, 1.2, 0])
        idle = pill("cable sat unused", SMUTE, 28).move_to([0, -2.3, 0])
        self.span(0.0, 0.4, FadeIn(cross, scale=0.85), cab.animate.set_stroke(SMUTE, 4))
        self.span(0.4, 0.8, FadeIn(idle))
        self.cue("buzz", 0.0)
        self.finish_line(0.2)

        # --- c: fiber lasts decades
        self.say("f_c")
        self.play(FadeOut(VGroup(cross, idle, a, b, ttl, ground)), run_time=0.3)
        self.span(0.0, 0.3, cab.animate.move_to([0, 1.8, 0]).set_stroke(GOLD, 6))
        life = life_bar(10.0, 25).move_to([0, 0.6, 0])
        life.scale_to_fit_width(10.0)
        lt = ST("fiber: a 25 year life", 28, GOLD).next_to(life, UP, buff=0.3)
        self.span(0.2, 0.5, FadeIn(life), FadeIn(lt))
        res = VGroup(STB("$11K", 80, SGREEN), ST("a year to break even (25 yr life)", 26, SMUTE)).arrange(DOWN, buff=0.15).move_to([0, -1.8, 0])
        self.span(0.55, 0.9, FadeIn(res, scale=0.8))
        self.cue("chime_ok", 0.55)
        self.finish_line(0.2)

        # --- d: chip loses value while waiting
        self.say("f_d")
        self.play(FadeOut(VGroup(cab, life, lt, res)), run_time=0.3)
        ch = chip_icon(1.8).move_to([-3.0, 0.4, 0])
        cl = ST("a chip loses value while it waits", 30, SRED).next_to(ch, DOWN, buff=0.5)
        fib = Line([2.0, 0.4, 0], [5.0, 0.4, 0], color=GOLD, stroke_width=8)
        fl = ST("fiber waits for free", 30, SGREEN).next_to(fib, DOWN, buff=0.7)
        self.span(0.0, 0.3, FadeIn(ch), FadeIn(fib))
        self.span(0.3, 0.7, ch.animate.set_opacity(0.3), FadeIn(cl), FadeIn(fl))
        be = pill("the bear's best argument", SRED, 26).move_to([0, -2.4, 0])
        self.span(0.7, 0.95, FadeIn(be, scale=0.85))
        self.cue("thud", 0.3)
        self.finish_line(0.2)

        # --- e: bull reply
        self.say("f_e")
        self.play(FadeOut(VGroup(ch, cl, fib, fl, be)), run_time=0.3)
        bull = bubble("chips get reused for newer jobs", 30, SWHITE, SGREEN).move_to([0, 2.2, 0])
        l4 = life_bar(5.0, 6).move_to([0, 0.4, 0])
        self.span(0.0, 0.3, FadeIn(bull, scale=0.85))
        self.span(0.3, 0.5, FadeIn(l4))
        l4[:4].set_fill(GOLD, 1)
        self.span(0.5, 0.8, l4[4:].animate.set_fill(GOLD, 1))
        res2 = VGroup(STB("-27%", 80, SGREEN), ST("hurdle, if life stretches from 4 to 6 years", 26, SMUTE)).arrange(DOWN, buff=0.15).move_to([0, -2.0, 0])
        self.span(0.65, 0.95, FadeIn(res2, scale=0.8))
        self.cue("ding", 0.65)
        self.finish_line(0.3)
        self.clear_out()


# ================================================================ 8  what you must believe
class S08Believe(SRS):
    BED = "wonder"

    def construct(self):
        self.add(wm())
        al = baker().scale(2.4).move_to([-5.6, -1.6, 0])
        self.say("c_a")
        q = STB("What would you have to believe?", 46, GOLD).move_to([1.2, 1.2, 0])
        self.span(0.0, 0.3, FadeIn(al, shift=RIGHT * 0.3))
        self.span(0.2, 0.7, Write(q))
        self.finish_line(0.2)

        # --- b: needed revenue (50% margin, illustrative)
        self.say("c_b")
        self.play(FadeOut(q), run_time=0.2)
        ttl = ST("yearly sales needed per $100K oven (50% margin, illustrative)", 24, SMUTE).move_to([0.8, 3.0, 0])
        b6 = Rectangle(width=2.2, height=2.3).set_fill(SBLUE, 1).set_stroke(width=0)
        b3 = Rectangle(width=2.2, height=4.0).set_fill(SRED, 1).set_stroke(width=0)
        g = VGroup(b6, b3).arrange(RIGHT, buff=1.2, aligned_edge=DOWN).move_to([1.5, -0.4, 0])
        v6 = STB("$46K", 36, SWHITE).move_to(b6)
        v3 = STB("$80K", 36, SWHITE).move_to(b3)
        l6 = ST("6 year oven", 24, SMUTE).next_to(b6, DOWN, buff=0.2)
        l3 = ST("3 year oven", 24, SMUTE).next_to(b3, DOWN, buff=0.2)
        self.span(0.0, 0.2, FadeIn(ttl))
        self.span(0.2, 0.55, GrowFromEdge(b6, DOWN), FadeIn(v6), FadeIn(l6))
        self.span(0.55, 0.9, GrowFromEdge(b3, DOWN), FadeIn(v3), FadeIn(l3))
        self.cue("pop", 0.2)
        self.finish_line(0.2)

        # --- c: two changes -> 2.5x
        self.say("c_c")
        self.play(FadeOut(VGroup(g, v6, v3, l6, l3, ttl)), run_time=0.3)
        p1 = VGroup(pnl(3.5, 2.6, stroke=GOLD), STB("x 1.75", 56, GOLD), ST("shorter life\n6 to 3 years", 24, SMUTE))
        p2 = VGroup(pnl(3.5, 2.6, stroke=SBLUE_LT), STB("x 1.43", 56, SBLUE_LT), ST("thinner margin\n50% to 35%", 24, SMUTE))
        p3 = VGroup(pnl(3.5, 2.6, stroke=SRED), STB("x 2.5", 56, SRED), ST("both together", 24, SMUTE))
        for p in (p1, p2, p3):
            VGroup(p[1], p[2]).arrange(DOWN, buff=0.25).move_to(p[0])
        row = VGroup(p1, p2, p3).arrange(RIGHT, buff=0.35).move_to([1.4, 0.4, 0])
        self.span(0.0, 0.3, FadeIn(p1, shift=UP * 0.2))
        self.span(0.3, 0.6, FadeIn(p2, shift=UP * 0.2))
        self.span(0.6, 0.9, FadeIn(p3, scale=0.85))
        self.cue("swell", 0.6)
        self.finish_line(0.2)

        # --- d/e: boom or bubble
        self.say("c_d")
        self.play(FadeOut(row), run_time=0.3)
        bm = pill("build-out", SGREEN, 40).move_to([-1.8, 1.0, 0])
        bb = pill("bubble", SRED, 40).move_to([3.0, 1.0, 0])
        self.span(0.0, 0.4, FadeIn(bm, scale=0.8), FadeIn(bb, scale=0.8))
        arr = DoubleArrow(bm.get_right() + RIGHT * 0.15, bb.get_left() + LEFT * 0.15, color=GOLD, buff=0.05)
        self.span(0.4, 0.8, GrowFromCenter(arr))
        self.finish_line(0.2)

        self.say("c_e")
        key = VGroup(ST("the difference:", 30, SMUTE), STB("does the money arrive\nbefore the oven wears out?", 40, GOLD)).arrange(DOWN, buff=0.25).move_to([1.8, -1.6, 0])
        self.span(0.0, 0.5, FadeIn(key, shift=UP * 0.2))
        self.cue("chime_ok", 0.3)
        self.finish_line(0.2)

        # --- f: the question
        self.say("c_f")
        self.play(FadeOut(VGroup(bm, bb, arr, key, al)), run_time=0.3)
        o1 = VGroup(pnl(3.8, 3.0, stroke=GOLD), Oven(1.2), ST("the oven's life", 28, GOLD))
        o2 = VGroup(pnl(3.8, 3.0, stroke=SBLUE_LT), bolt(1.4, SBLUE_LT), ST("the power line", 28, SBLUE_LT))
        o3 = VGroup(pnl(3.8, 3.0, stroke=SGREEN), coin(0.5), ST("who pays for orders", 26, SGREEN))
        for o in (o1, o2, o3):
            VGroup(o[1], o[2]).arrange(DOWN, buff=0.35).move_to(o[0])
        opts = VGroup(o1, o2, o3).arrange(RIGHT, buff=0.4).move_to([0, 0.5, 0])
        qq = STB("Which one breaks first?", 48, SWHITE).move_to([0, 3.0, 0])
        cm = ST("Pick one, and make your case in the comments.", 28, SMUTE).move_to([0, -2.4, 0])
        self.span(0.0, 0.3, FadeIn(qq))
        self.span(0.3, 0.55, FadeIn(o1, shift=UP * 0.2))
        self.span(0.55, 0.7, FadeIn(o2, shift=UP * 0.2))
        self.span(0.7, 0.85, FadeIn(o3, shift=UP * 0.2))
        self.span(0.85, 0.98, FadeIn(cm))
        self.cue("heartbeat", 0.3)
        self.finish_line(0.5)
