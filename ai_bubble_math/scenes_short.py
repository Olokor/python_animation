"""scenes_short.py - the 9:16 short: one idea, hook in the first second, one question at the end.

Idea: "$100B of chips - do they last 6 years or 3?" Big numbers, fast beats, burned-in
captions, a thin progress bar for retention. Content stays inside the safe zone.
ASCII only. No promotions.
"""
from rscene import *  # noqa: F401,F403
from plotlib import *  # noqa: F401,F403
from bubble_lib import *  # noqa: F401,F403

KEYS = ["sh_a", "sh_b", "sh_c", "sh_d", "sh_e", "sh_f", "sh_g"]


def S(text, size=40, color=None, weight=BOLD):
    return T(text, size, color or INK, weight=weight)


class BShort(RS):
    NARR = "short"
    CAPTIONS = True
    BED = "tense"

    def construct(self):
        top = SAFE_TOP - 2.2          # content block sits in the middle of the safe area
        # thin progress bar (retention cue)
        total = sum(line_seconds("short", k) for k in KEYS) + 0.2 * len(KEYS)
        pb = Rectangle(width=0.02, height=0.1).set_fill(ACCENT, 1).set_stroke(width=0)
        pb.move_to([-FW / 2 + 0.01, FH / 2 - 0.1, 0])
        pb.set_z_index(60)

        def grow(m, dt):
            w = max(0.02, FW * min(1.0, self._clock / total))
            m.become(Rectangle(width=w, height=0.1).set_fill(ACCENT, 1).set_stroke(width=0).move_to([-FW / 2 + w / 2, FH / 2 - 0.1, 0]).set_z_index(60))

        pb.add_updater(grow)
        self.add(pb)

        # ---- a: the hook (visible from frame one)
        a1 = S("$100B", 200, C_AMBER).move_to([0, top - 1.6, 0])
        a1b = S("OF CHIPS", 80, INK).move_to([0, top - 3.3, 0])
        a2 = chip("6 YEARS", C_GREEN, 80, pad_x=0.7, pad_y=0.3).move_to([0, top - 5.0, 0])
        a3 = S("or", 50, MUTED, NORMAL).move_to([0, top - 6.1, 0])
        a4 = chip("3 YEARS?", C_RED, 80, pad_x=0.7, pad_y=0.3).move_to([0, top - 7.2, 0])
        fit(VGroup(a1), max_w=FW - 0.8)
        self.add(a1, a1b)
        self.say("sh_a")
        self.cue("thud", 0.0)
        self.span(0.35, 0.55, FadeIn(a2, scale=0.8))
        self.span(0.55, 0.7, FadeIn(a3))
        self.span(0.7, 0.9, FadeIn(a4, scale=0.8))
        self.cue("whoosh", 0.0)
        self.finish_line(0.1)

        # ---- b: boring? not.
        self.say("sh_b")
        self.play(FadeOut(VGroup(a1, a1b, a2, a3, a4)), run_time=0.3)
        b1 = S("A boring\naccounting choice?", 78, MUTED).move_to([0, top - 2.2, 0])
        fit(b1, max_w=FW - 0.8)
        b2 = stamp("NOT BORING", C_RED, 100, 0.08).move_to([0, top - 5.6, 0])
        fit(b2, max_w=FW - 0.8)
        self.span(0.0, 0.45, FadeIn(b1))
        self.span(0.5, 0.8, FadeIn(b2, scale=1.6))
        self.cue("thud", 0.0)
        self.finish_line(0.1)

        # ---- c: 6 years -> $23B
        self.say("sh_c")
        self.play(FadeOut(VGroup(b1, b2)), run_time=0.3)
        base_y = top - 6.6
        k = 0.06
        axis = Line([-3.8, base_y, 0], [3.8, base_y, 0]).set_stroke(MUTED, 4)
        hd = chip("BREAK-EVEN PER YEAR", ACCENT, 30).move_to([0, top - 0.5, 0])
        g = Rectangle(width=2.2, height=charge(6) * k).set_fill(C_GREEN, 1).set_stroke(width=0).move_to([-1.8, base_y, 0], aligned_edge=DOWN)
        gl = S("6 yrs", 44, C_GREEN).next_to(axis, DOWN, buff=0.2).set_x(-1.8)
        gv = S("$23B", 80, C_GREEN).next_to(g, UP, buff=0.15)
        sub = note("per $100B of chips, 10% cost of money", 28).move_to([0, top - 1.3, 0])
        fit(sub, max_w=FW - 0.8)
        self.span(0.0, 0.2, FadeIn(hd), FadeIn(sub), Create(axis))
        self.span(0.2, 0.7, GrowFromEdge(g, DOWN), FadeIn(gl))
        self.span(0.7, 0.95, FadeIn(gv, scale=0.8))
        self.cue("ding", 0.0)
        self.finish_line(0.1)

        # ---- d: 3 years -> $40B
        self.say("sh_d")
        r = Rectangle(width=2.2, height=charge(3) * k).set_fill(C_RED, 1).set_stroke(width=0).move_to([1.8, base_y, 0], aligned_edge=DOWN)
        rl = S("3 yrs", 44, C_RED).next_to(axis, DOWN, buff=0.2).set_x(1.8)
        rv = S("$40B", 80, C_RED).next_to(r, UP, buff=0.15)
        pc = S("+75%", 110, C_RED).move_to([0, top - 2.35, 0])
        sm = S("same chips, same price", 38, MUTED, NORMAL).move_to([0, base_y - 1.3, 0])
        fit(sm, max_w=FW - 1.0)
        self.span(0.0, 0.45, GrowFromEdge(r, DOWN), FadeIn(rl))
        self.span(0.45, 0.65, FadeIn(rv, scale=0.8))
        self.cue("swell", 0.0)
        self.span(0.65, 0.9, FadeIn(pc, scale=0.6))
        self.cue("thud", 0.0)
        self.finish_line(0.1)

        # ---- e: everything rides on one number
        self.say("sh_e")
        self.play(FadeOut(VGroup(axis, hd, g, gl, gv, sub, r, rl, rv, pc, sm)), run_time=0.3)
        cards = VGroup()
        for who, num, sub2, col in (("META", "$145B", "planned this year (top of range)", C_CYAN), ("MICROSOFT", "$37.5B", "in one quarter", C_AMBER)):
            p = panel(FW - 1.0, 2.6, PANEL, col)
            t = VGroup(S(who, 34, col), S(num, 96, INK), S(sub2, 28, MUTED, NORMAL)).arrange(DOWN, buff=0.1).move_to(p)
            fit(t, max_w=FW - 1.6)
            cards.add(VGroup(p, t))
        cards.arrange(DOWN, buff=0.3).move_to([0, top - 2.2, 0])
        one = S("ALL ON ONE NUMBER:  L", 52, C_AMBER).move_to([0, top - 5.9, 0])
        fit(one, max_w=FW - 0.8)
        self.span(0.0, 0.3, FadeIn(cards[0], shift=RIGHT * 0.4))
        self.cue("click", 0.0)
        self.span(0.3, 0.6, FadeIn(cards[1], shift=LEFT * 0.4))
        self.cue("click", 0.0)
        self.span(0.7, 0.95, FadeIn(one, scale=0.85))
        self.cue("drum", 0.0)
        self.finish_line(0.1)

        # ---- f: two camps
        self.say("sh_f")
        self.play(FadeOut(VGroup(cards, one)), run_time=0.3)
        camps = VGroup()
        for who, txt, col in (("SOME INVESTORS", "lives are too long", C_RED), ("CHIPMAKERS", "4 to 6 years is fair", C_CYAN)):
            p = panel(FW - 1.0, 2.6, PANEL, col)
            t = VGroup(S(who, 36, col), S(txt, 60, INK)).arrange(DOWN, buff=0.25).move_to(p)
            fit(t, max_w=FW - 1.6)
            camps.add(VGroup(p, t))
        camps.arrange(DOWN, buff=0.5).move_to([0, top - 3.0, 0])
        vs = S("vs", 50, MUTED, NORMAL).move_to([0, top - 3.0, 0])
        self.span(0.0, 0.4, FadeIn(camps[0], shift=RIGHT * 0.4))
        self.cue("click", 0.0)
        self.span(0.45, 0.85, FadeIn(camps[1], shift=LEFT * 0.4))
        self.cue("click", 0.0)
        self.finish_line(0.1)

        # ---- g: the question
        self.say("sh_g")
        self.play(FadeOut(camps), run_time=0.3)
        q = S("Who is right?", 90, INK).move_to([0, top - 1.2, 0])
        fit(q, max_w=FW - 0.8)
        b1 = chip("6 YEARS", C_GREEN, 80, pad_x=0.8, pad_y=0.35).move_to([0, top - 3.2, 0])
        vs2 = S("or", 54, MUTED, NORMAL).move_to([0, top - 4.6, 0])
        b2 = chip("3 YEARS", C_RED, 80, pad_x=0.8, pad_y=0.35).move_to([0, top - 6.0, 0])
        self.span(0.0, 0.25, FadeIn(q, shift=UP * 0.2))
        self.span(0.25, 0.5, FadeIn(b1, scale=0.8))
        self.span(0.5, 0.6, FadeIn(vs2))
        self.span(0.6, 0.75, FadeIn(b2, scale=0.8))
        self.cue("pop", 0.0)
        self.span(0.75, 0.88, Indicate(b1, scale_factor=1.06))
        self.span(0.88, 0.99, Indicate(b2, scale_factor=1.06))
        self.finish_line(0.6)
