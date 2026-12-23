"""scenes_short.py - the 9:16 short: one idea, hook in the first second, one question at the end.

Idea: "$200 million vs two rules". Big numbers, fast beats, burned-in captions, a thin
progress bar for retention. Content stays inside the safe zone. ASCII only. No promotions.
"""
from rscene import *  # noqa: F401,F403
from plotlib import *  # noqa: F401,F403

KEYS = ["sh_a", "sh_b", "sh_c", "sh_d", "sh_e", "sh_f", "sh_g"]


def L(text, size=40, color=None, weight=BOLD):
    return T(text, size, color or INK, weight=weight)


class MShort(RS):
    NARR = "short"
    CAPTIONS = True
    BED = "tense"

    def construct(self):
        top = SAFE_TOP - 1.6          # content block sits in the middle of the safe area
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
        a1 = L("$200M", 190, C_AMBER).move_to([0, top - 1.6, 0])
        a2 = L("OR", 60, MUTED, NORMAL).move_to([0, top - 3.7, 0])
        a3 = L("2 RULES", 150, C_CYAN).move_to([0, top - 5.6, 0])
        fit(VGroup(a1, a3), max_w=FW - 0.8)
        self.add(a1)
        self.say("sh_a")
        self.cue("thud", 0.0)
        self.span(0.0, 0.3, FadeIn(a2))
        self.span(0.3, 0.6, FadeIn(a3, scale=0.8))
        self.cue("whoosh", 0.0)
        self.span(0.75, 0.98, Indicate(a1, color=C_RED, scale_factor=1.08))
        self.finish_line(0.1)

        # ---- b: what happened
        self.say("sh_b")
        self.play(FadeOut(VGroup(a1, a2, a3)), run_time=0.3)
        ct = contract(2.6, 3.2, "PENTAGON").move_to([0, top - 3.0, 0])
        up = L("up to $200M", 80, C_AMBER).move_to([0, top - 5.8, 0])
        nm = chip("ANTHROPIC  -  JULY 2025", C_CYAN, 28).move_to([0, top - 0.7, 0])
        fit(VGroup(up), max_w=FW - 0.8)
        self.span(0.0, 0.3, FadeIn(nm, shift=DOWN * 0.2))
        self.span(0.2, 0.55, FadeIn(ct, shift=UP * 0.3))
        self.cue("paper", 0.0)
        self.span(0.55, 0.9, FadeIn(up, scale=0.85))
        self.finish_line(0.1)

        # ---- c: the two rules
        self.say("sh_c")
        self.play(FadeOut(VGroup(nm, ct, up)), run_time=0.3)
        cards = VGroup()
        for icon, txt in ((eye_icon(0.8, slash=True), "No mass surveillance\nof Americans"), (cross_icon(0.7, slash=True), "No weapons with no\nhuman in the loop")):
            p = panel(FW - 1.0, 4.0, PANEL, LINE_C)
            ic = icon.copy().move_to(p.get_top() + DOWN * 1.2)
            t = L(txt, 38).move_to(p.get_center() + DOWN * 0.8)
            cards.add(VGroup(p, ic, t))
        cards.arrange(DOWN, buff=0.4).move_to([0, top - 5.0, 0])
        tag = chip("THE TWO RULES", C_RED, 30).move_to([0, top - 0.5, 0])
        self.span(0.0, 0.15, FadeIn(tag))
        self.span(0.15, 0.5, FadeIn(cards[0], shift=RIGHT * 0.4))
        self.cue("click", 0.0)
        self.span(0.5, 0.9, FadeIn(cards[1], shift=LEFT * 0.4))
        self.cue("click", 0.0)
        self.finish_line(0.1)

        # ---- d: the label
        self.say("sh_d")
        self.play(FadeOut(VGroup(tag, cards)), run_time=0.3)
        q1 = L("Pentagon:", 40, MUTED, NORMAL).move_to([0, top - 1.0, 0])
        q2 = L('"any lawful purpose"', 54).move_to([0, top - 2.2, 0])
        st = stamp("SUPPLY\nCHAIN RISK", C_RED, 78, 0.1).move_to([0, top - 5.8, 0])
        fit(VGroup(q2), max_w=FW - 0.8)
        fit(st, max_w=FW - 1.0)
        self.span(0.0, 0.3, FadeIn(q1), FadeIn(q2))
        self.span(0.45, 0.7, FadeIn(st, scale=1.5))
        self.cue("thud", 0.0)
        self.finish_line(0.1)

        # ---- e: the math
        self.say("sh_e")
        self.play(FadeOut(VGroup(q1, q2, st)), run_time=0.3)
        eq = L("$200M of $50B a year", 46, MUTED).move_to([0, top - 1.2, 0])
        fit(eq, max_w=FW - 0.8)
        full = Rectangle(width=FW - 1.2, height=0.9).set_fill(C_AMBER, 0.28).set_stroke(C_AMBER, 3).move_to([0, top - 2.9, 0])
        sl = Rectangle(width=(FW - 1.2) * 0.004, height=0.9).set_fill(C_RED, 1).set_stroke(width=0).align_to(full, LEFT).align_to(full, DOWN)
        big = L("0.4%", 230, C_RED).move_to([0, top - 6.4, 0])
        tiny = L("tiny.", 70, C_RED, NORMAL).next_to(big, DOWN, buff=0.15)
        self.span(0.0, 0.2, FadeIn(eq))
        self.span(0.2, 0.4, FadeIn(full), FadeIn(sl))
        self.span(0.4, 0.7, FadeIn(big, scale=0.7))
        self.cue("drum", 0.0)
        self.span(0.75, 0.95, FadeIn(tiny))
        self.finish_line(0.1)

        # ---- f: the twist
        self.say("sh_f")
        self.play(FadeOut(VGroup(eq, full, sl, big, tiny)), run_time=0.3)
        tk = ticker("ANT", "NASDAQ").scale(1.2).move_to([0, top - 1.2, 0])
        v = L("$1.8T", 200, C_AMBER).move_to([0, top - 4.0, 0])
        s2 = L("valued, NOVEMBER 2026", 44, MUTED, NORMAL).move_to([0, top - 6.0, 0])
        fit(v, max_w=FW - 0.8)
        self.span(0.0, 0.25, FadeIn(tk, scale=0.9))
        self.cue("bell", 0.0)
        self.span(0.25, 0.65, FadeIn(v, scale=0.7))
        self.cue("cheer", 0.0)
        self.span(0.65, 0.95, FadeIn(s2))
        self.finish_line(0.1)

        # ---- g: the question
        self.say("sh_g")
        self.play(FadeOut(VGroup(tk, v, s2)), run_time=0.3)
        b1 = chip("PRINCIPLE", C_GREEN, 70, pad_x=0.8, pad_y=0.35).move_to([0, top - 2.2, 0])
        vs = L("or", 54, MUTED, NORMAL).move_to([0, top - 4.0, 0])
        b2 = chip("BRANDING", C_VIOLET, 70, pad_x=0.8, pad_y=0.35).move_to([0, top - 5.8, 0])
        self.span(0.0, 0.25, FadeIn(b1, scale=0.8))
        self.span(0.25, 0.5, FadeIn(vs), FadeIn(b2, scale=0.8))
        self.cue("pop", 0.0)
        self.span(0.55, 0.8, Indicate(b1, scale_factor=1.06))
        self.span(0.8, 0.98, Indicate(b2, scale_factor=1.06))
        self.finish_line(0.6)
