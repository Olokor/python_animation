"""scenes_short.py - "The Careful Bet" as a 9:16 short (about 60 seconds). Captions burned in."""
from rscene import *  # noqa: F401,F403
from scenes_long import eye_icon, cross_icon, stamp  # noqa: F401  (shared helpers)

FLOOR = -FH / 2 + FH * 0.30      # raised floor: captions live in the bottom 20 percent


def stand(m, x, dy=0.0):
    m.move_to([x, 0, 0])
    m.shift(UP * (FLOOR - m.get_bottom()[1] + dy))
    return m


def lab(text, size=34, color=None, weight=BOLD):
    return T(text, size, color or INK, weight=weight)


class AShort(RS):
    NARR = "short"
    CAPTIONS = True
    BED = "tense"

    def construct(self):
        st = stage("dark")
        self.add(st)
        top = SAFE_TOP - 0.6
        # a
        door_ = door(1.5, 2.6, lines=False).move_to([-2.4, FLOOR + 1.4, 0])
        eleven = VGroup(*[dot_person(C_STEEL, 1.0) for _ in range(11)]).arrange(RIGHT, buff=0.12).move_to([1.2, FLOOR + 0.4, 0])
        t11 = chip("ELEVEN RESEARCHERS", C_AMBER, 30).move_to([0, top - 0.6, 0])
        d = dario(scale=1.3)
        stand(d, 0.0, 1.8)
        cp = compass(0.4).move_to(d[1].get_center() + UP * 0.3)
        # b
        capb = bars_up(1, 1.4, 0.1, 5.2, C_GREEN).move_to([-1.8, FLOOR + 2.6, 0])
        undb = bars_up(1, 1.4, 0.1, 1.2, C_RED).move_to([1.8, FLOOR + 0.6, 0])
        cl = lab("CAPABILITY", 28, C_GREEN).next_to(capb, UP, buff=0.2)
        ul = lab("UNDERSTANDING", 24, C_RED).next_to(undb, UP, buff=0.2)
        # c
        tw = tower(4.0, 1.7, color="#3B4A68").move_to([0, FLOOR + 2.0, 0])
        bal = balance(0.0, 5.0).scale(0.9).move_to([0, top - 2.2, 0])
        cs = chip("SAFE", C_GREEN, 30).move_to([-2.0, top - 3.2, 0])
        cw = chip("STRONG", C_RED, 30).move_to([2.0, top - 3.2, 0])
        # d
        bot = Robot(scale=1.6)
        stand(bot, -1.6)
        sc = scroll(["Be helpful", "Be honest", "Avoid harm"], w=3.2, size=26).move_to([1.8, FLOOR + 2.6, 0])
        arr = CurvedArrow([-0.3, FLOOR + 3.4, 0], [0.4, FLOOR + 3.4, 0], color=C_GREEN, angle=-1.0)
        # e
        term = terminal([("> fix the bug", INK), ("  editing files...", MUTED), ("  tests pass", C_GREEN)], w=6.4, size=24, title="claude code").move_to([0, top - 2.0, 0])
        bars = bars_up(5, 0.8, 0.3, 3.4, C_GREEN, 1.7).move_to([0, FLOOR + 2.0, 0])
        # f
        dr = door(2.4, 3.6, lines=True).move_to([0, FLOOR + 2.0, 0])
        st_ = stamp("SUPPLY CHAIN RISK", C_RED, 40, 0.15).move_to([0, top - 1.0, 0])
        c1 = VGroup(eye_icon(0.3, True), lab("no mass surveillance", 26)).arrange(RIGHT, buff=0.3).move_to([0, top - 2.6, 0])
        c2 = VGroup(cross_icon(0.28, True), lab("no autonomous weapons", 26)).arrange(RIGHT, buff=0.3).move_to([0, top - 3.7, 0])
        # g
        tk = ticker("ANT", "$83.00").scale(1.4).move_to([0, top - 1.4, 0])
        amt = T("$81 billion", 80, C_AMBER, weight=BOLD).move_to([0, top - 3.6, 0])
        cr = crowd(12, spread=(7, 0.5), seed=4).move_to([0, FLOOR + 0.6, 0])
        # h
        d2 = dario(scale=1.5)
        stand(d2, 0.0, 1.2)
        q = question_mark(160, C_AMBER).move_to([0, top - 1.2, 0])
        wm = wordmark(24).move_to([0, FLOOR - 0.5, 0])

        self.say("sh_a")
        self.span(0.0, 0.3, FadeIn(door_), FadeIn(t11), FadeIn(d), FadeIn(cp))
        self.cue("whoosh")
        self.span(0.3, 0.8, FadeIn(eleven, shift=RIGHT * 0.5))
        self.say("sh_b")
        self.play(FadeOut(door_), FadeOut(eleven), FadeOut(t11), FadeOut(d), FadeOut(cp), run_time=0.3)
        self.cue("heartbeat")
        self.span(0.0, 0.5, FadeIn(capb, shift=UP * 1.0), FadeIn(cl))
        self.span(0.5, 0.9, FadeIn(undb), FadeIn(ul))
        self.say("sh_c")
        self.play(FadeOut(capb), FadeOut(undb), FadeOut(cl), FadeOut(ul), run_time=0.3)
        self.span(0.0, 0.3, FadeIn(tw, shift=UP * 0.5))
        self.cue("ding", 0.3)
        self.span(0.3, 0.7, FadeIn(bal), FadeIn(cs), FadeIn(cw))
        self.say("sh_d")
        self.play(FadeOut(tw), FadeOut(bal), FadeOut(cs), FadeOut(cw), run_time=0.3)
        self.span(0.0, 0.3, FadeIn(bot), FadeIn(sc))
        self.cue("tick", 0.3)
        self.span(0.4, 0.8, Create(arr))
        self.cue("chime_ok", 0.2)
        self.say("sh_e")
        self.play(FadeOut(bot), FadeOut(sc), FadeOut(arr), run_time=0.3)
        self.cue("keys")
        self.span(0.0, 0.35, FadeIn(term))
        self.span(0.35, 0.9, LaggedStart(*[FadeIn(b, shift=UP * 0.4) for b in bars], lag_ratio=0.3))
        self.say("sh_f")
        self.play(FadeOut(term), FadeOut(bars), run_time=0.3)
        self.cue("thud")
        self.span(0.0, 0.25, FadeIn(dr, shift=UP * 0.3))
        self.span(0.25, 0.5, FadeIn(c1), FadeIn(c2))
        self.cue("buzz", 0.1)
        self.span(0.6, 0.9, FadeIn(st_, scale=1.5))
        self.say("sh_g")
        self.play(FadeOut(dr), FadeOut(c1), FadeOut(c2), FadeOut(st_), run_time=0.3)
        self.cue("bell")
        self.span(0.0, 0.3, FadeIn(tk, scale=0.8))
        self.cue("cheer", 0.3)
        self.span(0.3, 0.65, FadeIn(amt, scale=0.85))
        self.span(0.65, 0.95, LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in cr], lag_ratio=0.1))
        self.say("sh_h")
        self.play(FadeOut(tk), FadeOut(amt), FadeOut(cr), run_time=0.3)
        self.span(0.0, 0.3, FadeIn(d2, shift=UP * 0.3), FadeIn(q))
        mood(d2, "flat", "worried")
        self.span(0.5, 0.9, FadeIn(wm))
        self.finish_line(0.6)
        self.clear_out()
