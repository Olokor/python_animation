from manim import *
import numpy as np

from mindscope import style as S
from mindscope import ep02_kit as K
from mindscope.ep02_base import Ep2Scene


def line_axes(x_len=8.5, y_len=4.4, y_max=10, y_step=2, labels=True, x_n=8, x_labels=None, y_unit=""):
    ax = Axes(x_range=[0, x_n, 1], y_range=[0, y_max, y_step], x_length=x_len, y_length=y_len, tips=False,
              axis_config={"stroke_color": K.GREY, "stroke_width": 2.5, "include_ticks": False})
    g = VGroup(ax)
    if labels:
        for v in np.arange(0, y_max + 1e-9, y_step):
            g.add(S.T(f"{v:g}{y_unit}", 18, K.GREY).next_to(ax.c2p(0, v), LEFT, buff=0.15))
            g.add(Line(ax.c2p(0, v), ax.c2p(x_n, v), stroke_color=S.LINE, stroke_width=1, stroke_opacity=0.6))
    if x_labels:
        for i, t in enumerate(x_labels):
            g.add(S.T(t, 16, K.GREY).next_to(ax.c2p(i + 0.5, 0), DOWN, buff=0.15))
    g.ax = ax
    return g


class E2S3_Charts(Ep2Scene):
    MOOD = "drive"

    def construct(self):
        self.mood("drive")
        # ---------------- table -> picture ------------------------------------
        rng = np.random.default_rng(7)
        vals = np.round(np.cumsum(rng.normal(1.2, 1.6, 24)) + 20, 1)
        cells = VGroup(*[S.T(f"{v:.1f}", 22, K.CYAN) for v in vals]).arrange_in_grid(4, 6, buff=(0.7, 0.45)).shift(UP * 0.2)
        grid = SurroundingRectangle(cells, color=S.LINE, buff=0.3, corner_radius=0.1)
        with self.say("e2_s3_01") as tr:
            self.tag_chapter("PART 02", "When Charts Distort Reality", K.CYAN, hold=0.6)
            self.play(FadeIn(grid), LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cells], lag_ratio=0.03), run_time=1.4)
            ax = line_axes(9.5, 4.2, 50, 10, labels=False, x_n=24).shift(DOWN * 0.2)
            dots = VGroup(*[Dot(ax.ax.c2p(i + 0.5, v), radius=0.07, color=K.CYAN) for i, v in enumerate(vals)])
            self.play(FadeOut(grid), Create(ax), *[ReplacementTransform(c, d) for c, d in zip(cells, dots)], run_time=max(1.2, tr.get_remaining_duration() - 0.2))
        path = VMobject(stroke_color=K.CYAN, stroke_width=4).set_points_as_corners([d.get_center() for d in dots])
        with self.say("e2_s3_02") as tr:
            self.play(Create(path), run_time=1.0)
            p1 = S.pill("USEFUL", K.GREEN, 24).move_to(UP * 2.7 + LEFT * 2)
            p2 = S.pill("EASY TO ABUSE", K.RED, 24).move_to(UP * 2.7 + RIGHT * 2)
            self.play(FadeIn(p1, shift=DOWN * 0.2), run_time=0.4)
            self.play(FadeIn(p2, shift=DOWN * 0.2), run_time=0.4)
        self.play(FadeOut(VGroup(ax, dots, path, p1, p2)), run_time=0.5)

        # ---------------- unlabeled axes -----------------------------------------
        months = 72
        sales = 2 + np.cumsum(np.abs(rng.normal(0.08, 0.25, months)))
        ax2 = Axes(x_range=[0, months, 12], y_range=[0, float(sales.max()) * 1.1, 1], x_length=9, y_length=4.2, tips=False,
                   axis_config={"stroke_color": K.GREY, "stroke_width": 2.5, "include_ticks": False}).shift(DOWN * 0.4)
        yrs = VGroup(*[S.T(str(2010 + i), 18, K.GREY).next_to(ax2.c2p(i * 12 + 6, 0), DOWN, buff=0.15) for i in range(6)])
        line2 = VMobject(stroke_color=K.ORANGE, stroke_width=4).set_points_as_corners([ax2.c2p(i, v) for i, v in enumerate(sales)])
        qs = VGroup(*[S.T("?", 34, K.RED, weight=BOLD).next_to(ax2.c2p(0, y), LEFT, buff=0.2) for y in np.linspace(0.5, float(sales.max()), 4)])
        tag = K.illus_tag("ILLUSTRATIVE RECREATION").to_corner(UR, buff=0.45)
        with self.say("e2_s3_03") as tr:
            self.play(FadeIn(tag), Create(ax2), FadeIn(yrs), run_time=0.8)
            self.play(Create(line2), run_time=max(1.0, tr.duration * 0.45), rate_func=linear)
            self.play(LaggedStart(*[FadeIn(q, scale=1.6) for q in qs], lag_ratio=0.2), run_time=0.9)
        cap = S.T("“It's been another great year.”", 34, K.WHITE, slant=ITALIC).to_edge(UP, buff=1.1)
        with self.say("e2_s3_04") as tr:
            self.wait(max(0.1, tr.duration * 0.55))
            self.play(FadeIn(cap, shift=DOWN * 0.2), run_time=0.7)
            what = S.T("units? dollars? 50 cents or 500 million?", 22, K.RED).next_to(ax2, DOWN, buff=0.75)
            self.play(FadeIn(what), run_time=0.5)
        self.play(FadeOut(VGroup(ax2, yrs, line2, qs, cap, what, tag)), run_time=0.5)

        # ---------------- the tax-rate bars ---------------------------------------
        bars = K.LiveBars([35.0, 39.6], ["CURRENT LAW", "IF THE CUT EXPIRES"], [K.BLUE, K.RED], lo=34.0, hi=40.0, height=4.4, bar_w=2.0, gap=1.6, ticks=4).place([-1.3, -0.25, 0])
        src = K.source_tag("FROM THE BOOK · 2012 TV GRAPHIC, REDRAWN").to_corner(UR, buff=0.45)
        ratio = always_redraw(lambda: VGroup(S.T("bar height ratio", 20, K.GREY),
                                             K.num(f"{(39.6 - bars.lo.get_value()) / (35 - bars.lo.get_value()):.1f}×", 64,
                                                   K.RED if bars.lo.get_value() > 20 else K.GREEN)).arrange(DOWN, buff=0.1).move_to([4.9, 0.6, 0]))
        with self.say("e2_s3_05") as tr:
            self.play(FadeIn(src), FadeIn(bars), run_time=1.0)
        with self.say("e2_s3_06") as tr:
            labs = VGroup(S.T("today", 22, K.BLUE, weight=BOLD), S.T("if it expires", 22, K.RED, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([4.9, 2.4, 0])
            self.play(FadeIn(labs, shift=LEFT * 0.2), run_time=0.8)
        with self.say("e2_s3_07") as tr:
            self.play(Indicate(bars.body, scale_factor=1.02, color=None), run_time=0.8)
        with self.say("e2_s3_08") as tr:
            lo_box = SurroundingRectangle(S.T("34%", 18).move_to(bars.origin + bars.get_shift() + LEFT * 0.45), color=K.RED, buff=0.12)
            self.play(Create(lo_box), run_time=0.6)
            self.play(FadeIn(ratio, scale=1.2), run_time=0.7)
        with self.say("e2_s3_09") as tr:
            self.play(FadeOut(lo_box), run_time=0.3)
            self.sfx("swell", -8)
            self.play(bars.lo.animate.set_value(0.0), run_time=max(2.0, tr.duration * 0.55), rate_func=rate_functions.ease_in_out_cubic)
            note = VGroup(S.T("+4.6 percentage points", 24, K.WHITE, weight=BOLD), S.T("= 13% more than 35", 22, K.ORANGE)).arrange(DOWN, buff=0.1).move_to([4.9, -1.2, 0])
            self.play(FadeIn(note, shift=UP * 0.2), run_time=0.6)
        with self.say("e2_s3_10") as tr:
            self.play(Circumscribe(ratio, color=K.GREEN), run_time=1.0)
        ratio.clear_updaters()
        bars.freeze()
        self.play(FadeOut(VGroup(bars, ratio, note, src, labs)), run_time=0.5)

        # ---------------- when zooming in is fine -------------------------------
        def mini(title, ok, build):
            box = RoundedRectangle(corner_radius=0.16, width=5.8, height=4.4, stroke_color=K.GREEN if ok else K.RED, stroke_width=2.5,
                                   fill_color=K.GREEN if ok else K.RED, fill_opacity=0.05)
            t = S.T(title, 20, K.WHITE, weight=BOLD).next_to(box.get_top(), DOWN, buff=0.3).align_to(box, LEFT).shift(RIGHT * 0.35)
            body = build().move_to(box).shift(DOWN * 0.25)
            mark = (S.check_mark(K.GREEN, 0.5) if ok else S.cross_mark(K.RED, 0.45)).move_to(box.get_corner(UR) + np.array([-0.45, -0.45, 0]))
            return VGroup(box, t, body, mark)

        def temp_chart():
            ax = Axes(x_range=[0, 7, 1], y_range=[36, 38, 0.5], x_length=4.4, y_length=2.4, tips=False,
                      axis_config={"stroke_color": K.GREY, "stroke_width": 2, "include_ticks": False})
            tv = [36.6, 36.8, 37.4, 37.9, 37.6, 37.0, 36.7]
            ln = VMobject(stroke_color=K.CYAN, stroke_width=4).set_points_smoothly([ax.c2p(i, v) for i, v in enumerate(tv)])
            labs = VGroup(*[S.T(f"{v:g}°C", 14, K.GREY).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (36, 37, 38)])
            return VGroup(ax, ln, labs)

        def tax_chart():
            ax = Axes(x_range=[0, 2, 1], y_range=[34, 40, 2], x_length=3.4, y_length=2.4, tips=False,
                      axis_config={"stroke_color": K.GREY, "stroke_width": 2, "include_ticks": False})
            b1 = Rectangle(width=0.8, height=ax.c2p(0, 35)[1] - ax.c2p(0, 34)[1], stroke_width=0, fill_color=K.BLUE, fill_opacity=0.9).move_to(ax.c2p(0.5, 34), aligned_edge=DOWN)
            b2 = Rectangle(width=0.8, height=ax.c2p(0, 39.6)[1] - ax.c2p(0, 34)[1], stroke_width=0, fill_color=K.RED, fill_opacity=0.9).move_to(ax.c2p(1.5, 34), aligned_edge=DOWN)
            labs = VGroup(*[S.T(f"{v}%", 14, K.GREY).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (34, 37, 40)])
            return VGroup(ax, b1, b2, labs)

        m1 = mini("Body temperature (illustrative)", True, temp_chart).shift(LEFT * 3.2 + DOWN * 0.3)
        m2 = mini("Tax rate, axis at 34%", False, tax_chart).shift(RIGHT * 3.2 + DOWN * 0.3)
        r1 = S.T("0 °C isn't a meaningful baseline,\nzooming in shows real variation", 18, K.GREEN, line_spacing=0.8).next_to(m1, DOWN, buff=0.2)
        r2 = S.T("the quantity can be zero, and bar height\nreads as the size of the change", 18, K.RED, line_spacing=0.8).next_to(m2, DOWN, buff=0.2)
        with self.say("e2_s3_11") as tr:
            self.play(FadeIn(m1, shift=UP * 0.2), run_time=0.9)
            self.play(FadeIn(r1), run_time=0.5)
        with self.say("e2_s3_12") as tr:
            self.play(FadeIn(m2, shift=UP * 0.2), run_time=0.9)
            self.play(FadeIn(r2), run_time=0.5)
        self.play(FadeOut(VGroup(m1, m2, r1, r2)), run_time=0.5)

        # ---------------- quarterly vs cumulative --------------------------------
        q = [120, 135, 150, 160, 175, 190, 200, 176]
        qlabels = [f"Q{i % 4 + 1}" for i in range(8)]
        tag2 = K.illus_tag("ILLUSTRATIVE DATA · THE BOOK'S FICTIONAL 'FRABEZOID' COMPANY").to_corner(UR, buff=0.45)
        axq = line_axes(9.0, 4.2, 250, 50, x_n=8, x_labels=qlabels).shift(DOWN * 0.35)
        ptsq = [axq.ax.c2p(i + 0.5, v) for i, v in enumerate(q)]
        lineq = VMobject(stroke_color=K.CYAN, stroke_width=5).set_points_as_corners(ptsq)
        dq = VGroup(*[Dot(p, radius=0.08, color=K.CYAN) for p in ptsq])
        drop = Line(ptsq[-2], ptsq[-1], stroke_color=K.RED, stroke_width=7)
        dlab = S.T("−12%", 30, K.RED, weight=BOLD).next_to(drop, RIGHT, buff=0.15)
        ttl = S.T("SALES PER QUARTER", 24, K.CYAN, weight=BOLD).next_to(axq, UP, buff=0.25)
        with self.say("e2_s3_13") as tr:
            self.play(FadeIn(tag2), Create(axq), FadeIn(ttl), run_time=0.8)
            self.play(Create(lineq), LaggedStart(*[FadeIn(d) for d in dq], lag_ratio=0.1), run_time=max(1.0, tr.duration - 1.6), rate_func=linear)
            self.play(Create(drop), FadeIn(dlab), run_time=0.6)
        with self.say("e2_s3_14") as tr:
            podium = S.pill("PRESS CONFERENCE TOMORROW", K.RED, 20).next_to(ttl, RIGHT, buff=0.5)
            self.play(FadeIn(podium, shift=LEFT * 0.2), Indicate(drop, color=K.RED), run_time=1.0)
        cum = np.cumsum(q)
        axc = line_axes(9.0, 4.2, 1400, 350, x_n=8, x_labels=qlabels).shift(DOWN * 0.35)
        ptsc = [axc.ax.c2p(i + 0.5, v) for i, v in enumerate(cum)]
        linec = VMobject(stroke_color=K.GREEN, stroke_width=5).set_points_as_corners(ptsc)
        dc = VGroup(*[Dot(p, radius=0.08, color=K.GREEN) for p in ptsc])
        ttl2 = S.T("CUMULATIVE SALES (RUNNING TOTAL)", 24, K.GREEN, weight=BOLD).next_to(axc, UP, buff=0.25)
        with self.say("e2_s3_15") as tr:
            self.play(FadeOut(podium), FadeOut(drop), FadeOut(dlab), run_time=0.4)
            self.play(FadeOut(axq), FadeIn(axc), FadeOut(ttl), FadeIn(ttl2), run_time=0.6)
            self.play(Transform(lineq, linec), Transform(dq, dc), run_time=max(1.0, tr.duration - 1.4), rate_func=rate_functions.ease_in_out_cubic)
        axq, ttl = axc, ttl2
        seg_prev = Line(ptsc[-3], ptsc[-2], stroke_color=K.YELLOW, stroke_width=7)
        seg_last = Line(ptsc[-2], ptsc[-1], stroke_color=K.RED, stroke_width=7)
        frame = self.camera.frame
        with self.say("e2_s3_16") as tr:
            self.play(Create(seg_prev), Create(seg_last), run_time=0.7)
            frame.save_state()
            tops = VGroup(ttl, tag2, self.chapter_tag)
            self.play(FadeOut(tops), frame.animate.scale(0.5).move_to(ptsc[-2]), run_time=1.2)
            fl = S.T("slightly flatter", 13, K.RED).next_to(seg_last, RIGHT, buff=0.1)
            self.play(FadeIn(fl), run_time=0.4)
            self.wait(max(0.1, tr.get_remaining_duration() - 1.0))
            self.play(Restore(frame), FadeOut(fl), FadeIn(tops), run_time=0.9)
        with self.say("e2_s3_17") as tr:
            cook = VGroup(S.T("Apple keynote, 2013", 24, K.WHITE, weight=BOLD), S.T("cumulative iPhone sales chart", 20, S.INK_DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            cbox = SurroundingRectangle(cook, color=K.PURPLE, buff=0.25, corner_radius=0.12)
            cg = VGroup(cbox, cook).move_to([-3.4, 1.6, 0])
            self.play(FadeIn(cg, shift=RIGHT * 0.2), run_time=0.7)
        self.play(FadeOut(VGroup(axq, lineq, dq, ttl, seg_prev, seg_last, cg, tag2)), run_time=0.5)

        # ---------------- three checks -------------------------------------------
        checks = VGroup(K.checkline("Are the axes labeled?", K.CYAN, 34), K.checkline("Where does each axis start?", K.ORANGE, 34),
                        K.checkline("What exactly is plotted?", K.MAGENTA, 34)).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        with self.say("e2_s3_18") as tr:
            per = tr.duration / 3
            for c in checks:
                self.play(FadeIn(c, shift=RIGHT * 0.3), run_time=min(0.5, per * 0.4))
                ck = S.check_mark(K.GREEN, 0.3).move_to(c[0])
                self.play(Create(ck), run_time=min(0.4, per * 0.3))
                c.add(ck)
        self.play(FadeOut(checks), run_time=0.5)
        self.narrated_statement("e2_s3_19", ["THE CHART IS NOT THE DATA.", "IT IS A REPRESENTATION OF THE DATA."], [K.WHITE, K.CYAN], size=58, glow_idx=1, glow_color=K.CYAN)
        self.end_scene()
