"""scenes_short.py - 9:16 short, rebuilt as ONE clear picture: an oven must fill a jar
(the loan) before it breaks. 6-year oven: small coins fill it. 3-year oven: it cracks with
the jar half full, so each coin must be 75 percent bigger. Then oven -> chip, jar -> $145B.
Captions burned in, thin progress bar, ends on a two-option question. ASCII only."""
from story_lib import *  # noqa: F401,F403

KEYS = ["sh_a", "sh_b", "sh_c", "sh_d", "sh_e", "sh_f", "sh_g"]

JAR_X, JAR_B, JAR_H, JAR_W = 2.3, -3.2, 6.0, 2.8     # jar: centre x, bottom y, height, width
FILL_H = 5.2                                          # height of the "loan paid back" line


def jar():
    body = RoundedRectangle(corner_radius=0.3, width=JAR_W, height=JAR_H).set_fill(NPANEL, 0.6).set_stroke(SWHITE, 4)
    body.move_to([JAR_X, JAR_B + JAR_H / 2, 0])
    lid = RoundedRectangle(corner_radius=0.1, width=JAR_W * 0.8, height=0.3).set_fill(GOLD_DIM, 1).set_stroke(width=0).next_to(body, UP, buff=0.05)
    goal = DashedLine([JAR_X - JAR_W / 2, JAR_B + FILL_H, 0], [JAR_X + JAR_W / 2, JAR_B + FILL_H, 0], color=SGREEN, stroke_width=4, dash_length=0.15)
    gl = ST("loan paid back", 26, SGREEN, MEDIUM).next_to(goal, LEFT, buff=0.15)
    return VGroup(body, lid, goal, gl)


def coin_block(i, n, color):
    h = FILL_H / n
    r = Rectangle(width=JAR_W - 0.3, height=h).set_fill(color, 1).set_stroke(NAVY, 3)
    r.move_to([JAR_X, JAR_B + h * (i + 0.5), 0])
    return r


def drop(block, color_start=None):
    """Coin block falls in from above the jar."""
    return FadeIn(block, shift=DOWN * 2.5, scale=1.0, run_time=0.35)


class SShort(SRS):
    NARR = "short"
    CAPTIONS = True
    BED = "tense"
    BREATHE = False      # keep the progress bar and captions fixed in place

    def construct(self):
        total = sum(line_seconds("short", k) for k in KEYS) + 0.2 * len(KEYS)
        pb = Rectangle(width=0.02, height=0.1).set_fill(GOLD, 1).set_stroke(width=0).move_to([-FW / 2 + 0.01, FH / 2 - 0.1, 0]).set_z_index(60)

        def grow(m, dt):
            w = max(0.02, FW * min(1.0, self._clock / total))
            m.become(Rectangle(width=w, height=0.1).set_fill(GOLD, 1).set_stroke(width=0).move_to([-FW / 2 + w / 2, FH / 2 - 0.1, 0]).set_z_index(60))
        pb.add_updater(grow)
        self.add(pb)

        # ---- a: frame one = the oven and the price. Then the debt lands on the baker.
        ov = Oven(3.4).move_to([0.6, 0.8, 0])
        price = STB("$100,000", 90, GOLD).move_to([0, 5.3, 0])
        al = baker().scale(2.6).next_to(ov, LEFT, buff=0.35).align_to(ov, DOWN)
        self.add(ov, price, al)
        debt = pill("BORROWED", SRED, 40).next_to(al, UP, buff=0.4)
        self.say("sh_a")
        self.span(0.0, 0.35, Wiggle(price, scale_value=1.12))
        self.cue("pop", 0.0)
        self.span(0.55, 0.85, FadeIn(debt, shift=DOWN * 0.8, scale=1.6))
        self.cue("thud", 0.55)
        self.finish_line(0.15)

        # ---- b: oven slides left, the jar arrives
        self.say("sh_b")
        j = jar()
        self.span(0.0, 0.3, VGroup(ov, al, debt).animate.scale(0.62).move_to([-2.4, -0.2, 0]))
        self.span(0.3, 0.6, FadeIn(j, shift=LEFT * 1.5, scale=0.9))
        self.cue("whoosh", 0.3)
        # one trial coin flies from oven into jar
        c = coin(0.35).move_to(ov.glow.get_center())
        arc = ArcBetweenPoints(ov.get_top(), [JAR_X, JAR_B + 0.6, 0], angle=-1.2)
        self.span(0.65, 0.95, MoveAlongPath(c, arc), rate_func=smooth)
        self.cue("ding", 0.85)
        self.remove(c)
        self.finish_line(0.15)

        # ---- c: 6-year oven: 6 small blocks reach the line. year counter ticks.
        self.say("sh_c")
        yr = STB("YEAR 0", 64, SWHITE).move_to([0, 5.3, 0])
        self.span(0.0, 0.1, FadeOut(price), FadeIn(yr))
        b6 = [coin_block(i, 6, SBLUE) for i in range(6)]
        tag6 = pill("$23K a year", SBLUE_LT, 40).move_to([-2.3, 3.0, 0])
        for i in range(6):
            a = 0.1 + i * 0.1
            self.span(a, a + 0.09, drop(b6[i]), Transform(yr, STB("YEAR %d" % (i + 1), 64, SWHITE).move_to(yr)))
            self.cue("tick", 0.0)
        ok = STB("EASY", 70, SGREEN).move_to([JAR_X, JAR_B + JAR_H + 0.9, 0])
        self.span(0.75, 0.95, FadeIn(tag6), FadeIn(ok, scale=1.8))
        self.cue("chime_ok", 0.75)
        self.finish_line(0.15)

        # ---- d: 3-year oven: cracks at year 3, jar half full, coins must grow
        self.say("sh_d")
        self.span(0.0, 0.08, FadeOut(VGroup(*b6), shift=UP * 0.5), FadeOut(ok), FadeOut(tag6),
                  Transform(yr, STB("YEAR 0", 64, SWHITE).move_to(yr)))
        b3s = [coin_block(i, 6, SBLUE) for i in range(3)]
        for i in range(3):
            a = 0.1 + i * 0.07
            self.span(a, a + 0.06, drop(b3s[i]), Transform(yr, STB("YEAR %d" % (i + 1), 64, SWHITE).move_to(yr)))
            self.cue("tick", 0.0)
        cr = ov.crack_lines()
        self.span(0.32, 0.4, Create(cr), *age_oven(ov), Transform(yr, STB("BROKEN", 64, SRED).move_to(yr)))
        self.cue("crack", 0.32)
        gap = Brace(Line([0, JAR_B + FILL_H / 2, 0], [0, JAR_B + FILL_H, 0]), RIGHT, color=SRED).next_to([JAR_X + JAR_W / 2, JAR_B + FILL_H * 0.75, 0], RIGHT, buff=0.05)
        half = ST("half\nmissing", 26, SRED, BOLD).next_to(gap, RIGHT, buff=0.08)
        self.span(0.42, 0.55, FadeIn(gap), FadeIn(half))
        b3 = [coin_block(i, 3, SRED) for i in range(3)]
        self.span(0.6, 0.78, *[ReplacementTransform(b3s[i], b3[i]) for i in range(3)], FadeOut(gap), FadeOut(half))
        self.cue("buzz", 0.6)
        tag3 = pill("$40K a year", SRED, 40).move_to([-2.3, 2.7, 0])
        big = STB("+75%", 100, SRED).move_to([-2.2, 4.0, 0])
        self.span(0.8, 0.95, FadeIn(tag3), FadeIn(big, scale=2.0))
        self.finish_line(0.15)

        # ---- e: the oven becomes a chip, the jar becomes $145B
        self.say("sh_e")
        ch = chip_icon(2.2).move_to(ov.get_center())
        self.span(0.0, 0.1, FadeOut(VGroup(tag3, big, cr)))
        self.span(0.1, 0.4, ReplacementTransform(ov, ch), FadeOut(al), FadeOut(debt),
                  Transform(yr, STB("BIG TECH", 64, SBLUE_LT).move_to(yr)))
        self.cue("whoosh", 0.1)
        jl = STB("$145B", 80, GOLD).move_to([JAR_X, JAR_B + FILL_H / 2, 0])
        sub = ST("Meta's plan for\nthis year, at most", 26, SMUTE).next_to(j, UP, buff=0.6).shift(LEFT * 0.4)
        self.span(0.55, 0.85, FadeOut(VGroup(*b3)), FadeIn(jl, scale=1.8), FadeIn(sub))
        self.cue("swell", 0.55)
        self.finish_line(0.15)

        # ---- f: the chip's life decides the profit
        self.say("sh_f")
        life = life_bar(7.6, 6).move_to([0, -4.3, 0])
        y6 = ST("6 years: profits look healthy", 30, SGREEN).next_to(life, UP, buff=0.2)
        self.span(0.0, 0.1, FadeIn(life, scale=1.0))
        self.span(0.1, 0.45, *[life[i].animate.set_fill(SGREEN, 1) for i in range(6)], FadeIn(y6))
        y3 = ST("3 years?", 30, SRED, BOLD).next_to(life, UP, buff=0.2)
        self.span(0.6, 0.9, *[life[i].animate.set_fill(RUST, 1) for i in range(3, 6)], Transform(y6, y3), Wiggle(ch))
        self.cue("crack", 0.6)
        self.finish_line(0.15)

        # ---- g: two choices, full screen
        self.say("sh_g")
        self.span(0.0, 0.12, FadeOut(VGroup(ch, j, jl, sub, life, y6, yr)))
        qq = STB("Who is right?", 76, GOLD).move_to([0, 5.0, 0])
        o1 = VGroup(pnl(7.4, 2.6, stroke=SGREEN), STB("6 YEARS", 84, SGREEN))
        o2 = VGroup(pnl(7.4, 2.6, stroke=SRED), STB("3 YEARS", 84, SRED))
        for o in (o1, o2):
            o[1].move_to(o[0])
        VGroup(o1, o2).arrange(DOWN, buff=0.5).move_to([0, 1.2, 0])
        cm = ST("pick one in the comments", 38, SMUTE).move_to([0, -2.3, 0])
        self.span(0.12, 0.35, FadeIn(qq, scale=1.5))
        self.span(0.35, 0.55, FadeIn(o1, shift=RIGHT * 2))
        self.span(0.55, 0.75, FadeIn(o2, shift=LEFT * 2))
        self.span(0.8, 0.98, FadeIn(cm))
        self.cue("heartbeat", 0.35)
        self.finish_line(0.4)
