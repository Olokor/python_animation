from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


class Scene04_InternetCredibility(NarratedScene):
    SCENE_KEY = "s4"
    MOOD = "dark"

    def construct(self):
        self.mood("dark")
        self.chapter("PART THREE", "The Internet Does Not Guarantee Credibility")

        A = S.browser(5.9, 3.9, S.TRUTH, seed=1, logo_text="Research Institute")
        B = S.browser(5.9, 3.9, S.TRUTH, seed=1, logo_text="Research Institute")
        A.move_to(LEFT * 3.35 + UP * 0.2)
        B.move_to(RIGHT * 3.35 + UP * 0.2)
        la = S.T("SITE A", 24, S.INK_DIM, weight=BOLD).next_to(A, DOWN, buff=0.35)
        lb = S.T("SITE B", 24, S.INK_DIM, weight=BOLD).next_to(B, DOWN, buff=0.35)

        with self.say("s4_01") as tr:
            self.play(FadeIn(A, shift=RIGHT * 0.4), FadeIn(B, shift=LEFT * 0.4), run_time=1.2)
            self.play(FadeIn(la), FadeIn(lb), run_time=0.5)

        da = S.T("research organization", 20, S.TRUTH).next_to(la, DOWN, buff=0.12)
        db = S.T("built to push a fabricated story", 20, S.LIE).next_to(lb, DOWN, buff=0.12)
        with self.say("s4_02") as tr:
            self.play(A[0].animate.set_stroke(S.TRUTH, 3), FadeIn(da), run_time=0.8)
        with self.say("s4_03") as tr:
            self.play(A[0].animate.set_stroke(S.LINE, 2), B[0].animate.set_stroke(S.LIE, 3), FadeIn(db), run_time=0.8)

        eq = S.H("=", 70, S.INK_DIM).move_to((A.get_right() + B.get_left()) / 2)
        with self.say("s4_04") as tr:
            self.play(B[0].animate.set_stroke(S.LINE, 2), FadeIn(eq, scale=1.5), run_time=0.7)
            self.play(Indicate(A, scale_factor=1.03, color=None), Indicate(B, scale_factor=1.03, color=None), run_time=1.0)

        # callouts on identical features (both sides at once)
        feats = [("DESIGN", "frame"), ("GRAPHICS", "hero"), ("LOGO", "logo"), ("HEADLINE", "headline")]
        with self.say("s4_05") as tr:
            per = tr.duration / 4
            marks = VGroup()
            for name, key in feats:
                hs = VGroup()
                for site in (A, B):
                    part = site.parts[key]
                    r = SurroundingRectangle(part, color=S.EMO, buff=0.06, stroke_width=2.5, corner_radius=0.06)
                    hs.add(r)
                t = S.T(name, 18, S.EMO, weight=BOLD).next_to(hs[0], UP, buff=0.06).align_to(hs[0], LEFT)
                t2 = t.copy().next_to(hs[1], UP, buff=0.06).align_to(hs[1], LEFT)
                if key == "frame":
                    t.next_to(A, UP, buff=0.1).align_to(A, LEFT)
                    t2.next_to(B, UP, buff=0.1).align_to(B, LEFT)
                self.sfx("tick", -12)
                self.play(Create(hs), FadeIn(t), FadeIn(t2), run_time=min(0.6, per * 0.5))
                self.wait(max(0.05, per * 0.5 - 0.3))
                self.play(FadeOut(hs), FadeOut(t), FadeOut(t2), run_time=0.3)

        q = S.H("?", 110, S.EMO).move_to(eq)
        with self.say("s4_06") as tr:
            self.play(ReplacementTransform(eq, q), run_time=0.7)
            self.play(q.animate.scale(1.12), rate_func=there_and_back, run_time=1.0)

        with self.say("s4_07") as tr:
            self.play(FadeOut(q), VGroup(A, B, la, lb, da, db).animate.scale(0.5).set_opacity(0.0), run_time=tr.duration * 0.8)
        self.remove(A, B, la, lb, da, db)

        # ---------------- the past: obvious differences -----------------------
        paper = S.card("news", 3.0, 2.2, seed=3, accent=S.TRUTH)
        book = S.closed_book(1.4, 2.0, S.TRUTH)
        pro = VGroup(paper, book).arrange(RIGHT, buff=0.4)
        rng = np.random.default_rng(2)
        flyer_box = Polygon(*[np.array([x, y, 0]) + rng.normal(0, 0.05, 3) * np.array([1, 1, 0]) for x, y in [(-1.3, 1.1), (1.25, 1.15), (1.35, -1.05), (-1.2, -1.15)]],
                            stroke_color=S.INK_DIM, stroke_width=2.5, fill_color="#1A1A1A", fill_opacity=1)
        scrawl = VGroup(*[VMobject(stroke_color=S.INK_DIM, stroke_width=3).set_points_smoothly(
            [np.array([x, y + rng.normal(0, 0.05), 0]) for x in np.linspace(-0.9, 0.9 - 0.4 * (i == 3), 7)]) for i, y in enumerate([0.6, 0.2, -0.2, -0.6])])
        excl = S.T("!!!", 40, S.LIE, weight=BOLD).move_to([0.95, 0.75, 0]).rotate(0.2)
        flyer = VGroup(flyer_box, scrawl, excl)
        then = VGroup(pro, flyer).arrange(RIGHT, buff=2.0).shift(UP * 0.2)
        lp = S.T("professional", 22, S.TRUTH).next_to(pro, DOWN, buff=0.35)
        lf = S.T("obviously unreliable", 22, S.LIE).next_to(flyer, DOWN, buff=0.35)
        era = S.spaced("BEFORE THE INTERNET", 22, S.INK_DIM, weight=BOLD).to_edge(UP, buff=1.0)
        with self.say("s4_08") as tr:
            self.play(FadeIn(era), FadeIn(pro, shift=UP * 0.2), FadeIn(lp), run_time=1.0)
            self.wait(tr.duration * 0.3)
            self.play(FadeIn(flyer, shift=UP * 0.2), FadeIn(lf), run_time=0.9)

        polished = S.browser(3.4, 2.4, S.TRUTH, seed=4, logo_text="Daily Truth").move_to(flyer)
        with self.say("s4_09") as tr:
            self.sfx("whoosh", -8)
            self.play(Transform(flyer, polished), Transform(lf, S.T("looks just as professional", 22, S.EMO).next_to(polished, DOWN, buff=0.35)),
                      Transform(era, S.spaced("AFTER THE INTERNET", 22, S.INK_DIM, weight=BOLD).to_edge(UP, buff=1.0)), run_time=1.2)
        self.play(FadeOut(VGroup(pro, lp, flyer, lf, era)), run_time=0.6)

        # ---------------- x-ray reveal of two sites ----------------------------
        A = S.browser(5.6, 3.6, S.TRUTH, seed=1, logo_text="Research Institute").move_to(LEFT * 3.4 + UP * 0.4)
        B = S.browser(5.6, 3.6, S.TRUTH, seed=1, logo_text="Research Institute").move_to(RIGHT * 3.4 + UP * 0.4)
        self.play(FadeIn(A), FadeIn(B), run_time=0.6)

        def underlay(site, good):
            items = (["Sources: 14 cited studies", "Methodology published", "Named authors · credentials", "Data available to check"] if good
                     else ["Sources: none", "Methodology: none", "Author: anonymous", "Claims cannot be checked"])
            col = S.OK if good else S.LIE
            rows = VGroup()
            for t in items:
                icon = S.check_mark(col, 0.26) if good else S.cross_mark(col, 0.24)
                rows.add(VGroup(icon, S.T(t, 22, S.INK)).arrange(RIGHT, buff=0.22))
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            box = RoundedRectangle(corner_radius=0.14, width=site.width, height=site.height, stroke_color=col, stroke_width=2.5,
                                   fill_color=col, fill_opacity=0.06).move_to(site)
            hdr = S.T("WHAT'S UNDERNEATH", 16, col, weight=BOLD).move_to(box.get_top() + DOWN * 0.3)
            return VGroup(box, hdr, rows.move_to(box).shift(DOWN * 0.2))

        uA, uB = underlay(A, True), underlay(B, False)
        with self.say("s4_10") as tr:
            self.sfx("scan", -6)
            self.play(A.animate.shift(UP * 4.6).set_opacity(0.0), FadeIn(uA), run_time=1.3)
            self.play(B.animate.shift(UP * 4.6).set_opacity(0.0), FadeIn(uB), run_time=1.3)
        self.remove(A, B)
        self.play(FadeOut(VGroup(uA, uB)), run_time=0.6)

        # ---------------- misleading chart (truncated axis) ------------------
        lo = ValueTracker(49.0)
        vals = [50, 52]
        base_y = -2.3
        top_h = 4.2

        def bar_group():
            low = lo.get_value()
            g = VGroup()
            for i, (v, c) in enumerate(zip(vals, [S.TRUTH, S.EMO])):
                h = (v - low) / (53 - low) * top_h
                r = Rectangle(width=1.2, height=max(0.02, h), stroke_width=0, fill_color=c, fill_opacity=0.9)
                r.move_to([-1.0 + i * 2.0, base_y, 0], aligned_edge=DOWN)
                lab = S.T(f"{v}%", 26, S.INK, weight=BOLD).next_to(r, UP, buff=0.12)
                g.add(r, lab)
            ax = Line([-2.2, base_y, 0], [2.2, base_y, 0], stroke_color=S.INK_DIM, stroke_width=3)
            yl = S.T(f"axis starts at {int(round(low))}%", 20, S.LIE if low > 1 else S.OK).next_to(ax, DOWN, buff=0.25)
            return VGroup(ax, g, yl)
        chart = always_redraw(bar_group)
        ctitle = S.T("Support has SURGED!", 34, S.EMO, weight=BOLD).to_edge(UP, buff=1.1)
        with self.say("s4_11") as tr:
            self.play(FadeIn(chart), FadeIn(ctitle), run_time=0.8)
            self.wait(max(0.2, tr.duration * 0.35))
            self.sfx("swell", -10)
            self.play(lo.animate.set_value(0), run_time=max(1.2, tr.duration * 0.45), rate_func=smooth)
            self.play(Transform(ctitle, S.T("A 2-point difference.", 34, S.INK, weight=BOLD).to_edge(UP, buff=1.1)), run_time=0.5)
        chart.clear_updaters()
        self.play(FadeOut(VGroup(chart, ctitle)), run_time=0.5)

        # ---------------- confident speaker ----------------------------------
        sp = S.person(S.EMO, 1.3).move_to(LEFT * 2.6 + DOWN * 1.0)
        mega = Polygon([0, 0.16, 0], [0.7, 0.42, 0], [0.7, -0.42, 0], [0, -0.16, 0], stroke_color=S.EMO, stroke_width=3, fill_color=S.EMO, fill_opacity=0.3)
        mega.next_to(sp, RIGHT, buff=0.05).shift(UP * 0.35)
        waves = VGroup(*[Arc(radius=0.3 + 0.25 * k, start_angle=-0.6, angle=1.2, stroke_color=S.EMO, stroke_width=3).move_to(mega.get_right() + RIGHT * (0.2 + 0.15 * k)) for k in range(3)])
        bub = S.bubble("I am 100% certain.", size=30, border=S.EMO).next_to(sp, UP, buff=0.3).shift(RIGHT * 1.6)
        wrong = S.stamp("WRONG", S.LIE, 48, angle=-10).move_to(RIGHT * 3.4 + DOWN * 0.3)
        with self.say("s4_12") as tr:
            self.play(FadeIn(sp), FadeIn(mega), run_time=0.6)
            self.play(LaggedStart(*[Create(w) for w in waves], lag_ratio=0.25), FadeIn(bub, shift=UP * 0.2), run_time=1.0)
            self.sfx("stamp", -6)
            self.play(FadeIn(wrong, scale=1.7), run_time=0.45)
        self.play(FadeOut(VGroup(sp, mega, waves, bub, wrong)), run_time=0.5)

        # ---------------- viral post -----------------------------------------
        shares = ValueTracker(0)
        post = S.headline_card("This changes everything. Share now!", S.INK, w=6.4, size=28, accent=S.EMO).shift(UP * 0.7)
        cnt = always_redraw(lambda: S.T(f"↻ {int(shares.get_value()):,} shares", 30, S.EMO, weight=BOLD).next_to(post, DOWN, buff=0.4))
        false = S.stamp("FALSE", S.LIE, 64, angle=-10).move_to(post).shift(DOWN * 0.2)
        with self.say("s4_13") as tr:
            self.play(FadeIn(post, shift=UP * 0.2), FadeIn(cnt), run_time=0.7)
            self.play(shares.animate.set_value(48213), run_time=tr.duration * 0.55, rate_func=rate_functions.ease_in_quad)
            self.sfx("stamp", -4)
            self.play(FadeIn(false, scale=1.7), run_time=0.45)
        cnt.clear_updaters()
        self.play(FadeOut(VGroup(post, cnt, false)), run_time=0.5)

        # ---------------- three statements -----------------------------------
        rows = []
        pairs = [("APPEARANCE", "CREDIBILITY"), ("POPULARITY", "ACCURACY"), ("CONFIDENCE", "EXPERTISE")]
        grp = VGroup()
        for l, r in pairs:
            row = VGroup(S.H(l, 54, S.INK), S.H("≠", 54, S.LIE), S.H(r, 54, S.TRUTH)).arrange(RIGHT, buff=0.4)
            grp.add(row)
        grp.arrange(DOWN, buff=0.55)
        for row in grp:
            row.shift((row[1].get_center()[0]) * LEFT)  # align on the ≠ sign
        for sid, row in zip(("s4_14", "s4_15", "s4_16"), grp):
            with self.say(sid) as tr:
                self.sfx("impact", -10)
                self.play(FadeIn(row[0], shift=RIGHT * 0.3), FadeIn(row[1], scale=1.6), FadeIn(row[2], shift=LEFT * 0.3), run_time=0.9)
        self.wait(1.0)

        # ---------------- transition: into a share network ---------------------
        nodes, edges, adj, pts, _ = S.network(46, 12.5, 6.8, k=3, seed=8, node_r=0.07)
        self.play(FadeOut(grp, scale=0.85), run_time=0.7)
        self.play(LaggedStart(*[GrowFromCenter(n) for n in nodes], lag_ratio=0.01), Create(edges), run_time=1.3)
        self.wait(0.6)
        self.end_scene()
