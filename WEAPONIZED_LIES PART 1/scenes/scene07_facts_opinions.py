from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


class Scene07_FactsAndOpinions(NarratedScene):
    SCENE_KEY = "s7"
    MOOD = "soft"

    def construct(self):
        self.mood("soft")
        self.chapter("PART SIX", "Opinion or Fact?")

        a = S.person(S.EMO, 1.2).move_to(LEFT * 4.6 + DOWN * 1.6)
        b = S.person(S.VIOLET, 1.2).move_to(RIGHT * 4.6 + DOWN * 1.6)
        with self.say("s7_01") as tr:
            self.play(FadeIn(a, shift=RIGHT * 0.3), FadeIn(b, shift=LEFT * 0.3), run_time=1.0)

        op = S.pill("OPINIONS", S.EMO, 26).to_edge(UP, buff=0.7)
        with self.say("s7_02") as tr:
            self.play(FadeIn(op, shift=DOWN * 0.2), run_time=0.7)

        # three everyday opinion domains (neutral icons)
        def ballot():
            box = RoundedRectangle(corner_radius=0.1, width=2.6, height=1.5, stroke_color=S.INK_DIM, stroke_width=2.5, fill_color=S.BG_CARD, fill_opacity=1)
            rows = VGroup(*[VGroup(Square(0.26, stroke_color=S.INK_DIM, stroke_width=2), S.T(f"Candidate {c}", 20, S.INK)).arrange(RIGHT, buff=0.2) for c in "AB"])
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(box)
            return VGroup(box, rows)

        def strategy():
            g = VGroup(S.label_box("PLAN A", S.EMO, 20, w=1.5, h=0.6), S.label_box("PLAN B", S.VIOLET, 20, w=1.5, h=0.6)).arrange(RIGHT, buff=0.3)
            return g

        def event():
            ev = Circle(radius=0.32, stroke_color=S.INK_DIM, stroke_width=3, fill_color=S.INK_DIM, fill_opacity=0.2)
            l1 = DashedLine(ev.get_left(), ev.get_left() + LEFT * 1.0 + DOWN * 0.4, stroke_color=S.EMO)
            l2 = DashedLine(ev.get_right(), ev.get_right() + RIGHT * 1.0 + DOWN * 0.4, stroke_color=S.VIOLET)
            return VGroup(ev, l1, l2, S.T("one event, two readings", 18, S.INK_DIM).next_to(ev, UP, buff=0.15))

        icons = VGroup(ballot(), strategy(), event()).arrange(RIGHT, buff=1.0).move_to(UP * 2.0)
        with self.say("s7_03") as tr:
            ck = S.check_mark(S.EMO, 0.25).move_to(icons[0][1][0][0])
            self.play(FadeIn(icons[0], shift=UP * 0.2), run_time=0.7)
            self.play(Create(ck), run_time=0.4)
        ba = S.bubble("I think this is the best solution.", size=22, border=S.EMO).next_to(a, UP, buff=0.25).shift(RIGHT * 1.0)
        bb = S.bubble("I disagree. I think there is a better option.", size=22, border=S.VIOLET, point="down-right").next_to(b, UP, buff=0.25).shift(LEFT * 1.6)
        with self.say("s7_04") as tr:
            self.play(FadeIn(icons[1], shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(ba, shift=UP * 0.15), run_time=0.6)
            self.play(FadeIn(bb, shift=UP * 0.15), run_time=0.6)
        with self.say("s7_05") as tr:
            self.play(FadeIn(icons[2], shift=UP * 0.2), run_time=0.8)

        # balanced opinions
        self.play(FadeOut(VGroup(icons, ck, ba, bb)), run_time=0.5)
        beam = Line(LEFT * 3, RIGHT * 3, stroke_color=S.INK, stroke_width=6).shift(UP * 0.8)
        post = Line(beam.get_center(), beam.get_center() + DOWN * 1.6, stroke_color=S.INK_DIM, stroke_width=6)
        pa = S.pill("OPINION A", S.EMO, 20).next_to(beam.get_left(), DOWN, buff=0.2)
        pb = S.pill("OPINION B", S.VIOLET, 20).next_to(beam.get_right(), DOWN, buff=0.2)
        bal = S.T("both are allowed to exist", 22, S.INK_DIM).next_to(post, DOWN, buff=0.25)
        self.play(Create(post), Create(beam), FadeIn(pa), FadeIn(pb), FadeIn(bal), run_time=1.0)
        self.play(Rotate(VGroup(beam, pa, pb), 0.06, about_point=beam.get_center()), rate_func=there_and_back, run_time=1.2)

        # facts are different
        div = Line(UP * 3.6, DOWN * 3.6, stroke_color=S.TRUTH, stroke_width=3)
        with self.say("s7_06") as tr:
            self.play(FadeOut(VGroup(beam, post, pa, pb, bal, a, b)), run_time=0.5)
            self.play(Transform(op, S.pill("FACTS", S.TRUTH, 26).to_edge(UP, buff=0.7)), run_time=0.8)

        claim = S.headline_card("Water boils at 100 °C at sea level.", S.INK, w=7.2, size=30, accent=S.TRUTH).shift(UP * 1.4)
        ev_items = ["measurable", "repeatable", "independently checkable"]
        evp = VGroup(*[VGroup(S.check_mark(S.OK, 0.26), S.T(t, 26, S.INK)).arrange(RIGHT, buff=0.2) for t in ev_items]).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        panel = VGroup(RoundedRectangle(corner_radius=0.14, width=6.0, height=2.3, stroke_color=S.OK, stroke_width=2, fill_color=S.OK, fill_opacity=0.05), evp)
        evp.move_to(panel[0]).shift(RIGHT * 0.3)
        ptitle = S.T("EVIDENCE", 16, S.OK, weight=BOLD).next_to(panel[0], UP, buff=0.1).align_to(panel[0], LEFT)
        panel.add(ptitle)
        panel.next_to(claim, DOWN, buff=0.55)
        with self.say("s7_07") as tr:
            self.play(FadeIn(claim, shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(panel[0]), FadeIn(ptitle), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in evp], lag_ratio=0.3), run_time=1.5)
        self.play(FadeOut(VGroup(claim, panel)), run_time=0.5)

        # same evidence, two interpretations
        ax = Axes(x_range=[0, 8, 1], y_range=[0, 6, 1], x_length=5.0, y_length=2.6, tips=False,
                  axis_config={"stroke_color": S.INK_DIM, "stroke_width": 2, "include_ticks": False}).shift(UP * 0.7)
        g = ax.plot(lambda x: 5.2 * (1 - np.exp(-0.45 * x)), x_range=[0, 8], color=S.TRUTH, stroke_width=5)
        a2 = S.person(S.EMO, 0.9).move_to(LEFT * 5.0 + DOWN * 2.2)
        b2 = S.person(S.VIOLET, 0.9).move_to(RIGHT * 5.0 + DOWN * 2.2)
        i1 = S.bubble("It's rising fast.", size=20, border=S.EMO).next_to(a2, UP, buff=0.2).shift(RIGHT * 0.6)
        i2 = S.bubble("It's levelling off.", size=20, border=S.VIOLET, point="down-right").next_to(b2, UP, buff=0.2).shift(LEFT * 0.6)
        same = S.T("same data", 20, S.TRUTH).next_to(ax, UP, buff=0.15)
        with self.say("s7_08") as tr:
            self.play(Create(ax), Create(g), FadeIn(same), FadeIn(a2), FadeIn(b2), run_time=1.4)
            self.play(FadeIn(i1, shift=UP * 0.15), run_time=0.6)
            self.play(FadeIn(i2, shift=UP * 0.15), run_time=0.6)
        ok = S.pill("REASONABLE DISAGREEMENT", S.OK, 20).next_to(ax, DOWN, buff=0.35)
        with self.say("s7_09") as tr:
            self.play(FadeIn(ok, scale=1.2), run_time=0.8)
        self.play(FadeOut(VGroup(ax, g, same, a2, b2, i1, i2, ok)), run_time=0.6)

        # confidence rises, truth stays at zero
        conf = ValueTracker(0.05)
        unsup = S.T("“It's true. Everyone knows it.”", 30, S.EMO, weight=BOLD).shift(UP * 2.2)

        def bar(label, val_fn, color, x):
            def f():
                v = val_fn()
                frame = Rectangle(width=0.9, height=3.4, stroke_color=S.LINE, stroke_width=2).move_to([x, -0.9, 0])
                fill = Rectangle(width=0.9, height=max(0.02, 3.4 * v), stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(frame.get_bottom(), aligned_edge=DOWN)
                lab = S.T(label, 22, color, weight=BOLD).next_to(frame, DOWN, buff=0.2)
                return VGroup(frame, fill, lab)
            return always_redraw(f)
        b_conf = bar("CONFIDENCE", lambda: conf.get_value(), S.EMO, -1.6)
        b_true = bar("TRUTH", lambda: 0.0, S.TRUTH, 1.6)
        with self.say("s7_10") as tr:
            self.play(FadeIn(unsup), FadeIn(b_conf), FadeIn(b_true), run_time=0.8)
            reps = 4
            for k in range(reps):
                self.sfx("tick", -12 + k * 2)
                self.play(unsup.animate.scale(1.1), conf.animate.set_value(0.25 + 0.24 * k), run_time=(tr.duration - 1.5) / reps)
            zero = S.T("still 0", 22, S.TRUTH).next_to(b_true, UP, buff=0.1).shift(DOWN * 3.2)
            self.play(FadeIn(zero), run_time=0.5)
        b_conf.clear_updaters(); b_true.clear_updaters()
        self.play(FadeOut(VGroup(unsup, b_conf, b_true, zero)), run_time=0.6)

        # know vs assume sorting
        hdr = S.T("CRITICAL THINKING", 40, S.TRUTH, weight=BOLD).shift(UP * 0.3)
        with self.say("s7_11") as tr:
            self.play(Transform(op, S.pill("WHY IT MATTERS", S.TRUTH, 26).to_edge(UP, buff=0.7)), FadeIn(hdr, scale=1.1), run_time=1.0)
        kb = S.label_box("WHAT WE KNOW", S.TRUTH, 26, w=4.6, h=0.8).move_to(LEFT * 3.4 + UP * 1.0)
        ab = S.label_box("WHAT WE ASSUME", S.EMO, 26, w=4.6, h=0.8).move_to(RIGHT * 3.4 + UP * 1.0)
        chips = [("measured twice", True), ("“probably true”", False), ("documented source", True), ("“everyone says so”", False)]
        chip_m = VGroup(*[S.pill(t, S.INK_DIM, 20, fill=0.06, weight=MEDIUM) for t, _ in chips]).arrange(RIGHT, buff=0.3).shift(DOWN * 0.6)
        with self.say("s7_12") as tr:
            self.play(FadeOut(hdr), FadeIn(kb), FadeIn(ab), FadeIn(chip_m, lag_ratio=0.2), run_time=1.0)
            li, ri = 0, 0
            anims = []
            for (t, known), c in zip(chips, chip_m):
                if known:
                    tgt = kb.get_bottom() + DOWN * (0.6 + 0.6 * li); li += 1
                    anims.append(c.animate.move_to(tgt).set_color(S.TRUTH))
                else:
                    tgt = ab.get_bottom() + DOWN * (0.6 + 0.6 * ri); ri += 1
                    anims.append(c.animate.move_to(tgt).set_color(S.EMO))
            self.play(LaggedStart(*anims, lag_ratio=0.25), run_time=max(1.2, tr.duration - 1.2))
        self.play(FadeOut(VGroup(kb, ab, chip_m)), run_time=0.5)

        # assertion -> evidence scale
        stops = ["ASSERTION", "SOURCE\nNAMED", "EVIDENCE\nCHECKED", "EVIDENCE-SUPPORTED\nCONCLUSION"]
        track = Line(LEFT * 5.6, RIGHT * 5.6, stroke_width=10).set_color_by_gradient(S.EMO, S.TRUTH).shift(DOWN * 0.2)
        xs = np.array([-5.4, -1.9, 1.5, 5.4])
        pins = VGroup(*[Dot([x, -0.2, 0], radius=0.12, color=S.INK) for x in xs])
        labs = VGroup(*[S.T(t, 18, S.INK, weight=BOLD, line_spacing=0.8).next_to(p, DOWN, buff=0.3) for t, p in zip(stops, pins)])
        labs[0].align_to(pins[0], LEFT).shift(LEFT * 0.1)
        labs[-1].align_to(pins[-1], RIGHT).shift(RIGHT * 0.1)
        marker = Triangle(fill_color=S.INK, fill_opacity=1, stroke_width=0).scale(0.2).rotate(PI).next_to(pins[0], UP, buff=0.1)
        mclaim = S.pill("a claim", S.EMO, 20).next_to(marker, UP, buff=0.1)
        with self.say("s7_13") as tr:
            self.play(Create(track), FadeIn(pins), FadeIn(labs), FadeIn(marker), FadeIn(mclaim), run_time=1.2)
            for i in range(1, 4):
                col = [S.EMO, S.EMO, S.TRUTH, S.TRUTH][i]
                self.play(VGroup(marker, mclaim).animate.shift(RIGHT * (xs[i] - xs[i - 1])), run_time=(tr.duration - 1.5) / 3 * 0.8)
                self.play(mclaim[0].animate.set_stroke(col).set_fill(col, 0.12), mclaim[1].animate.set_color(col), pins[i].animate.set_color(col), run_time=0.25)
        self.wait(0.5)
        self.play(FadeOut(VGroup(track, pins, labs, marker, mclaim, op)), run_time=0.6)

        self.show_statement(["OPINIONS CAN DIFFER.", "FACTS REQUIRE EVIDENCE."], [S.EMO, S.INK], size=64, glow_idx=1, hold=2.8)
        self.end_scene()
