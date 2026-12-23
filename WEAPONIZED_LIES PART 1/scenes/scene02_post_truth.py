from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


def icon_books():
    bks = VGroup(*[S.closed_book(0.32, h, c) for h, c in [(0.9, S.TRUTH), (1.05, S.EMO), (0.8, S.VIOLET)]]).arrange(RIGHT, buff=0.04, aligned_edge=DOWN)
    return bks


def icon_tv():
    scr = RoundedRectangle(corner_radius=0.08, width=1.0, height=0.72, stroke_color=S.EMO, stroke_width=3, fill_color=S.BG_CARD, fill_opacity=1)
    ant = VGroup(Line(scr.get_top(), scr.get_top() + UP * 0.3 + LEFT * 0.2), Line(scr.get_top(), scr.get_top() + UP * 0.3 + RIGHT * 0.2)).set_stroke(S.EMO, 3)
    paper = S.card("news", w=0.9, h=0.62, seed=2).shift(RIGHT * 0.25 + DOWN * 0.3)
    return VGroup(ant, scr, S.text_lines(2, 0.6, 0.15, color=S.EMO, sw=3).move_to(scr), paper)


def icon_pc():
    mon = RoundedRectangle(corner_radius=0.06, width=1.1, height=0.75, stroke_color=S.VIOLET, stroke_width=3, fill_color=S.BG_CARD, fill_opacity=1)
    stand = Line(mon.get_bottom(), mon.get_bottom() + DOWN * 0.2, stroke_color=S.VIOLET, stroke_width=3)
    base = Line(LEFT * 0.25, RIGHT * 0.25, stroke_color=S.VIOLET, stroke_width=3).next_to(stand, DOWN, buff=0)
    globe = VGroup(Circle(radius=0.22, stroke_color=S.VIOLET, stroke_width=2), Ellipse(width=0.2, height=0.44, stroke_color=S.VIOLET, stroke_width=2),
                   Line(LEFT * 0.22, RIGHT * 0.22, stroke_color=S.VIOLET, stroke_width=2)).move_to(mon)
    return VGroup(mon, stand, base, globe)


def icon_phone():
    p = S.phone(1.15)
    p.remove(p[4], p[5])
    hearts = VGroup(*[S.T("♥", 18, S.LIE).move_to(p.get_center() + np.array([x, y, 0])) for x, y in [(0.0, 0.2), (0.0, -0.15)]])
    return VGroup(p, hearts)


def icon_web():
    nodes, edges, *_ = S.network(14, 1.3, 1.0, k=2, seed=4, node_r=0.05, color=S.TRUTH, edge_color=S.TRUTH_DEEP)
    return VGroup(edges, nodes)


class Scene02_PostTruth(NarratedScene):
    SCENE_KEY = "s2"
    MOOD = "dark"

    def construct(self):
        self.mood("dark")
        self.chapter("PART ONE", "What Happened to Truth?")

        # ---------------- timeline (accelerating spacing) -------------------
        xs = [-5.4, -2.5, 0.2, 2.65, 5.0]
        labels = ["Libraries\n& books", "Newspapers\n& TV", "Computers\n& Internet", "Smartphones\n& social media", "Today's\necosystem"]
        eras = ["centuries", "1900s", "1990s", "2007+", "now"]
        icons = [icon_books(), icon_tv(), icon_pc(), icon_phone(), icon_web()]
        axis = Line([-6.6, -0.6, 0], [6.6, -0.6, 0], stroke_color=S.INK_FAINT, stroke_width=3)
        ticks = VGroup(*[Dot([x, -0.6, 0], radius=0.09, color=S.TRUTH) for x in xs])
        items = VGroup()
        for x, ic, lab, era in zip(xs, icons, labels, eras):
            ic.scale_to_fit_height(1.05).move_to([x, 0.55, 0])
            l = S.T(lab, 18, S.INK, weight=MEDIUM, line_spacing=0.8).move_to([x, -1.3, 0])
            e = S.T(era, 16, S.INK_DIM).next_to(l, DOWN, buff=0.1)
            items.add(VGroup(ic, l, e))
        rng = np.random.default_rng(3)
        particles = VGroup()

        def burst(x0, count, spread):
            return VGroup(*[Dot([x0 + rng.uniform(-spread, spread), rng.uniform(1.4, 3.6), 0], radius=0.025,
                                color=rng.choice([S.TRUTH, S.EMO, S.INK_DIM]), fill_opacity=rng.uniform(0.3, 0.9)) for _ in range(count)])

        with self.say("s2_01") as tr:
            self.play(Create(axis), run_time=0.8)
            per = (tr.duration - 0.8) / 5
            for i, (t, it) in enumerate(zip(ticks, items)):
                b = burst(xs[i], [3, 8, 18, 40, 70][i], [0.6, 0.7, 0.8, 0.9, 1.4][i])
                particles.add(b)
                self.sfx("tick", -10)
                self.play(FadeIn(t, scale=2), FadeIn(it, shift=UP * 0.2), LaggedStart(*[FadeIn(d, scale=0.3) for d in b], lag_ratio=0.02),
                          run_time=max(0.4, per * (1.0 - 0.15 * i)))
            counter_lbl = S.T("information created each day", 18, S.INK_DIM).to_corner(UR, buff=0.6)

        with self.say("s2_02") as tr:
            hrs = S.pill("HOURS", S.EMO, 20).next_to(items[0], UP, buff=1.05)
            secs = S.pill("SECONDS", S.TRUTH, 20).next_to(items[3], UP, buff=1.05)
            arr = CurvedArrow(hrs.get_right() + RIGHT * 0.1, secs.get_left() + LEFT * 0.1, angle=-0.5, color=S.INK_DIM, stroke_width=2.5)
            self.play(FadeIn(hrs, shift=DOWN * 0.2), run_time=0.6)
            self.play(Create(arr), run_time=1.0)
            self.play(FadeIn(secs, shift=DOWN * 0.2), run_time=0.6)

        with self.say("s2_03") as tr:
            self.play(FadeOut(VGroup(hrs, secs, arr, particles)), VGroup(axis, ticks, items).animate.scale(0.55).to_edge(DOWN, buff=0.35).set_opacity(0.35),
                      run_time=tr.duration)

        # --------------- access ≠ informed ≠ understanding --------------------
        acc = S.label_box("ACCESS", S.INK_DIM, 30, w=3.3)
        inf = S.label_box("INFORMED", S.EMO, 30, w=3.3)
        und = S.label_box("UNDERSTANDING", S.TRUTH, 30, w=3.6)
        row = VGroup(acc, inf, und).arrange(RIGHT, buff=1.15).shift(UP * 0.8)
        n1 = S.H("≠", 56, S.LIE).move_to((acc.get_right() + inf.get_left()) / 2)
        n2 = S.H("≠", 56, S.LIE).move_to((inf.get_right() + und.get_left()) / 2)
        with self.say("s2_04") as tr:
            self.play(FadeIn(acc, shift=RIGHT * 0.3), run_time=0.7)
            self.play(FadeIn(inf, shift=RIGHT * 0.3), run_time=0.7)
            self.wait(tr.duration * 0.35)
            self.sfx("pop", -8)
            self.play(FadeIn(n1, scale=1.6), run_time=0.5)
        with self.say("s2_05") as tr:
            self.play(FadeIn(und, shift=RIGHT * 0.3), run_time=0.8)
            self.wait(tr.duration * 0.45)
            self.sfx("pop", -8)
            self.play(FadeIn(n2, scale=1.6), run_time=0.5)
        self.play(FadeOut(VGroup(acc, inf, und, n1, n2, axis, ticks, items)), run_time=0.7)

        # --------------- dictionary entry -------------------------------------
        entry = VGroup(
            S.H("post-truth", 84, S.INK),
            S.T("adjective", 26, S.INK_DIM, slant=ITALIC),
        ).arrange(RIGHT, buff=0.4, aligned_edge=DOWN)
        badge = S.pill("OXFORD DICTIONARIES  ·  WORD OF THE YEAR 2016", S.EMO, 20)
        ent = VGroup(badge, entry).arrange(DOWN, buff=0.45).shift(UP * 2.3)
        with self.say("s2_06") as tr:
            self.play(FadeIn(entry, shift=UP * 0.2), run_time=1.0)
            self.wait(tr.duration * 0.35)
            self.sfx("pop", -6)
            self.play(FadeIn(badge, scale=1.2), run_time=0.6)

        # --------------- balance scale ----------------------------------------
        pivot = np.array([0, -1.15, 0])
        post = Line(pivot + DOWN * 1.75, pivot, stroke_color=S.INK_DIM, stroke_width=6)
        base = Line(pivot + DOWN * 1.75 + LEFT * 0.8, pivot + DOWN * 1.75 + RIGHT * 0.8, stroke_color=S.INK_DIM, stroke_width=6)
        tilt = ValueTracker(0)
        L = 3.4

        def beam_f():
            a = tilt.get_value()
            d = np.array([np.cos(a), np.sin(a), 0]) * L
            return Line(pivot - d, pivot + d, stroke_color=S.INK, stroke_width=6)

        beam = always_redraw(beam_f)

        def pan(side, color, text):
            def f():
                a = tilt.get_value()
                end = pivot + side * np.array([np.cos(a), np.sin(a), 0]) * L
                tray = Arc(radius=0.85, start_angle=PI + 0.35, angle=PI - 0.7, stroke_color=color, stroke_width=5).move_to(end + DOWN * 1.0)
                strings = VGroup(Line(end, tray.get_start(), stroke_color=S.INK_FAINT, stroke_width=2), Line(end, tray.get_end(), stroke_color=S.INK_FAINT, stroke_width=2))
                lab = S.T(text, 22, color, weight=BOLD).next_to(tray, DOWN, buff=0.2)
                return VGroup(strings, tray, lab)
            return always_redraw(f)

        left = pan(-1, S.TRUTH, "OBJECTIVE FACTS")
        right = pan(1, S.EMO, "EMOTION & PERSONAL BELIEF")
        heart = S.T("♥", 40, S.EMO)
        heart.add_updater(lambda m: m.move_to(right[1].get_center() + UP * 0.05))
        with self.say("s2_07") as tr:
            self.play(Create(base), Create(post), FadeIn(beam), FadeIn(left), FadeIn(right), run_time=1.2)
            self.wait(tr.duration * 0.3)
            self.play(FadeIn(heart, scale=0.4), run_time=0.5)
            self.sfx("thud", -8)
            self.play(tilt.animate.set_value(-0.27), run_time=tr.duration * 0.35, rate_func=rate_functions.ease_out_back)

        with self.say("s2_08") as tr:
            self.play(self.camera.frame.animate.scale(0.9).shift(DOWN * 0.3), run_time=tr.duration + 0.8, rate_func=smooth)
        for m in (beam, left, right, heart):
            m.clear_updaters()
        self.play(FadeOut(VGroup(beam, left, right, heart, base, post, ent)), self.camera.frame.animate.scale(1 / 0.9).move_to(ORIGIN), run_time=0.8)

        # --------------- two characters ---------------------------------------
        a = S.person(S.EMO, 1.3).move_to([-3.6, -1.4, 0])
        b = S.person(S.TRUTH, 1.3).move_to([3.6, -1.4, 0])
        ba = S.bubble("I believe it because it feels right.", size=24, border=S.EMO).next_to(a, UP, buff=0.3).shift(RIGHT * 0.9)
        bb = S.bubble("What evidence supports it?", size=24, border=S.TRUTH, point="down-right").next_to(b, UP, buff=0.3).shift(LEFT * 0.7)
        aura = VGroup(*[Circle(radius=0.9 + 0.35 * k, stroke_color=S.EMO, stroke_width=3, stroke_opacity=0.5 - 0.12 * k).move_to(a) for k in range(3)])
        hearts = VGroup(*[S.T(c, 26, S.EMO).move_to(a.get_center() + np.array([np.cos(t) * 1.5, np.sin(t) * 1.3, 0]))
                          for c, t in zip("♥!♥?♥!", np.linspace(0.3, TAU - 0.3, 6))])
        with self.say("s2_09") as tr:
            self.play(FadeIn(a, shift=UP * 0.3), run_time=0.7)
            self.play(FadeIn(ba, shift=UP * 0.2), run_time=0.7)
            self.play(LaggedStart(*[Create(c) for c in aura], lag_ratio=0.2), LaggedStart(*[FadeIn(h, scale=0.5) for h in hearts], lag_ratio=0.1), run_time=1.6)
            self.play(*[c.animate.scale(1.08).set_stroke(opacity=0.15) for c in aura], rate_func=there_and_back, run_time=max(0.4, tr.get_remaining_duration()))

        docs = VGroup(S.doc_icon(0.55, S.TRUTH, check=True), S.card("chart", 1.1, 0.8, seed=1, accent=S.TRUTH), S.doc_icon(0.55, S.TRUTH))
        docs.arrange(RIGHT, buff=0.25).next_to(b, DOWN, buff=0.25).shift(UP * 0.0)
        docs.move_to([3.6, -3.25, 0])
        mag = S.magnifier(0.32).move_to(docs[0])
        with self.say("s2_10") as tr:
            self.play(FadeIn(b, shift=UP * 0.3), run_time=0.7)
            self.play(FadeIn(bb, shift=UP * 0.2), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.3) for d in docs], lag_ratio=0.25), run_time=1.0)
            self.play(FadeIn(mag), run_time=0.3)
            self.play(mag.animate.move_to(docs[1]), run_time=0.9)
            self.play(mag.animate.move_to(docs[2]), run_time=0.9)

        # --------------- the two pipelines ------------------------------------
        self.play(FadeOut(VGroup(a, b, ba, bb, aura, hearts, docs, mag)), run_time=0.6)
        top_steps = [S.label_box(t, S.EMO, 26, w=3.0, h=0.85) for t in ("BELIEF", "EMOTION", "ACCEPTANCE")]
        bot_steps = [S.label_box(t, S.TRUTH, 26, w=3.0, h=0.85) for t in ("EVIDENCE", "INVESTIGATION", "CONCLUSION")]
        top = VGroup(*top_steps).arrange(RIGHT, buff=1.2).shift(UP * 1.4)
        bot = VGroup(*bot_steps).arrange(RIGHT, buff=1.2).shift(DOWN * 1.2)
        ta = VGroup(*[S.flow_arrow(top[i].get_right(), top[i + 1].get_left(), S.EMO) for i in range(2)])
        ba_ = VGroup(*[S.flow_arrow(bot[i].get_right(), bot[i + 1].get_left(), S.TRUTH) for i in range(2)])
        fast = S.T("fast · automatic", 20, S.EMO).next_to(top, UP, buff=0.3)
        slow = S.T("deliberate · checked at every step", 20, S.TRUTH).next_to(bot, DOWN, buff=0.35)
        with self.say("s2_11") as tr:
            self.sfx("whoosh", -10)
            self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.4) for m in [top[0], ta[0], top[1], ta[1], top[2]]], lag_ratio=0.15), run_time=1.0)
            self.play(FadeIn(fast), run_time=0.4)
            self.play(FadeIn(bot[0]), run_time=0.5)
            for i in range(2):
                probe = Dot(bot[i].get_right(), radius=0.08, color=S.TRUTH)
                self.play(Create(ba_[i]), probe.animate.move_to(bot[i + 1].get_left()), run_time=0.8)
                ck = S.check_mark(S.OK, 0.28).next_to(bot[i + 1], UP, buff=0.12)
                self.play(FadeIn(bot[i + 1]), FadeIn(ck, scale=1.4), FadeOut(probe), run_time=0.5)
            self.play(FadeIn(slow), run_time=0.4)
        self.wait(1.2)
        self.play(FadeOut(VGroup(top, bot, ta, ba_, fast, slow)), *[FadeOut(m) for m in self.mobjects if isinstance(m, VMobject) and m not in (self.bg,)], run_time=0.7)

        self.show_statement(["THE QUESTION IS NOT JUST WHAT YOU BELIEVE.", "IT IS WHY YOU BELIEVE IT."], [S.INK_DIM, S.INK], size=52, glow_idx=1, hold=3.0)
        self.end_scene()
