from common import *
from s09 import PRINCIPLES


def mindscope_logo(s=1.0):
    up = ArcBetweenPoints(LEFT * 1.7, RIGHT * 1.7, angle=-1.6).set_stroke(GOLD, 6)
    dn = ArcBetweenPoints(LEFT * 1.7, RIGHT * 1.7, angle=1.6).set_stroke(GOLD, 6)
    iris = Circle(radius=0.62).set_stroke(GOLD, 5).set_fill(BG, 1)
    lens = Circle(radius=0.78).set_stroke(GOLD, 1.5, 0.5)
    pupil = Circle(radius=0.3).set_fill(GOLD, 1).set_stroke(width=0)
    glint = Circle(radius=0.08).set_fill(WHITE_, 1).set_stroke(width=0).move_to(pupil.get_center() + UR * 0.14)
    return VGroup(up, dn, lens, iris, pupil, glint).scale(s)


class S10(DocScene):
    KEY = "s10"

    def construct(self):
        # c1 what it won't do (1)
        with self.say() as d:
            p1 = T("automatically rich", 38, MUTED)
            p2 = T("no uncertainty", 38, MUTED)
            g = VGroup(p1, p2).arrange(DOWN, buff=0.6)
            self.play(FadeIn(p1), run_time=0.7)
            c1 = Line(p1.get_left(), p1.get_right(), color=RED_, stroke_width=4)
            self.play(Create(c1), run_time=0.5)
            self.wait(max(0, d * 0.3))
            self.play(FadeIn(p2), run_time=0.6)
            c2 = Line(p2.get_left(), p2.get_right(), color=RED_, stroke_width=4)
            self.play(Create(c2), run_time=0.5)

        # c2 (2)
        with self.say() as d:
            p3 = T("always the right decision", 38, MUTED).next_to(g, DOWN, buff=0.6)
            self.play(VGroup(g, c1, c2).animate.shift(UP * 0.6), run_time=0.5)
            p3.next_to(g, DOWN, buff=0.6)
            self.play(FadeIn(p3), run_time=0.6)
            c3 = Line(p3.get_left(), p3.get_right(), color=RED_, stroke_width=4)
            self.play(Create(c3), run_time=0.5)

        # c3 what it can do
        with self.say() as d:
            self.play(FadeOut(VGroup(g, c1, c2, p3, c3)), run_time=0.6)
            roles = ["a more informed consumer", "a more thoughtful worker", "a better entrepreneur", "a more critical observer"]
            rs = VGroup(*[VGroup(Dot(radius=0.09, color=GOLD), T(r, 36, WHITE_)).arrange(RIGHT, buff=0.3) for r in roles]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
            per = max(0.8, (d - 0.6) / 4)
            for r in rs:
                self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.6)
                self.wait(max(0, per - 0.6))

        # c4 harder to mislead
        with self.say() as d:
            self.play(FadeOut(rs), run_time=0.5)
            three = VGroup(T("incentives", 30, BLUE_LT), T("trade-offs", 30, BLUE_LT), T("hidden forces", 30, BLUE_LT)).arrange(RIGHT, buff=0.9).shift(UP * 1.2)
            self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in three], lag_ratio=0.3), run_time=1.4)
            self.wait(max(0, d * 0.4 - 1.4))
            hm = TB("much harder to mislead", 50, GOLD).shift(DOWN * 0.6)
            self.play(Write(hm), run_time=1.3)

        # c5 the real power
        with self.say() as d:
            glow = VGroup(*[Circle(radius=r).set_fill(GOLD, 0.07).set_stroke(width=0) for r in np.linspace(0.3, 3.2, 10)]).move_to(hm)
            glow.set_z_index(-1)
            self.play(FadeOut(three), FadeIn(glow, scale=0.3), hm.animate.scale(1.08), run_time=1.2)
            light = Circle(radius=0.12).set_fill(GOLD, 1).set_stroke(width=0).move_to(hm)
            self.play(FadeOut(hm, scale=0.6), glow.animate.scale(0.08), FadeIn(light), run_time=1.2)
            self.remove(glow)

        # c6 logo, orbiting principles, subscribe
        with self.say() as d:
            logo = mindscope_logo(1.0).move_to(UP * 0.4)
            self.play(FadeOut(light), Create(logo[0]), Create(logo[1]), run_time=1.0)
            self.play(GrowFromCenter(logo[3]), FadeIn(logo[2]), GrowFromCenter(logo[4]), FadeIn(logo[5]), run_time=0.8)
            orbit = VGroup()
            for i, n in enumerate(PRINCIPLES):
                a = i * TAU / 7
                lab = T(n, 20, MUTED).move_to(logo.get_center() + np.array([3.8 * np.cos(a), 2.3 * np.sin(a), 0]))
                orbit.add(lab)
            phase = ValueTracker(0)

            def upd(m):
                for i, lab in enumerate(m):
                    a = i * TAU / 7 + phase.get_value()
                    lab.move_to(logo.get_center() + np.array([3.8 * np.cos(a), 2.3 * np.sin(a), 0]))
            orbit.add_updater(upd)
            self.play(LaggedStart(*[FadeIn(o) for o in orbit], lag_ratio=0.1), phase.animate.increment_value(0.6), run_time=1.6)
            self.play(phase.animate.increment_value(max(0.6, d - 4.0) * 0.25), run_time=max(0.6, d - 4.0), rate_func=linear)

        # c7 tagline
        with self.say() as d:
            self.play(phase.animate.increment_value(0.5), FadeOut(orbit), logo.animate.scale(0.75).shift(UP * 0.6), run_time=1.0, rate_func=linear)
            orbit.clear_updaters()
            tag = T("The more you understand, the more clearly you see.", 32, WHITE_).next_to(logo, DOWN, buff=0.7)
            self.play(FadeIn(tag, shift=UP * 0.2), run_time=1.0)

        # c8 brand + subscribe
        with self.say() as d:
            self.play(FadeOut(tag), run_time=0.5)
            name = TB("MindScope", 64, WHITE_).next_to(logo, DOWN, buff=0.5)
            sub = T("Explore Ideas. Understand the World.", 28, GOLD).next_to(name, DOWN, buff=0.25)
            self.play(Write(name), run_time=1.0)
            self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.7)
            btn = VGroup(RoundedRectangle(corner_radius=0.3, width=3.0, height=0.7).set_fill(RED_, 1).set_stroke(width=0), TB("SUBSCRIBE", 26, WHITE_))
            btn[1].move_to(btn[0])
            btn.next_to(sub, DOWN, buff=0.5)
            self.play(FadeIn(btn, scale=0.7), run_time=0.6)
            cursor = Polygon([0, 0, 0], [0, -0.45, 0], [0.12, -0.33, 0], [0.24, -0.55, 0], [0.31, -0.51, 0], [0.19, -0.3, 0], [0.34, -0.3, 0]).set_fill(WHITE_, 1).set_stroke(BG, 1.5)
            cursor.move_to(btn.get_right() + RIGHT * 1.5 + DOWN * 0.6)
            self.play(FadeIn(cursor), cursor.animate.move_to(btn.get_center() + RIGHT * 0.3 + DOWN * 0.15), run_time=0.9)
            done = VGroup(RoundedRectangle(corner_radius=0.3, width=3.0, height=0.7).set_fill(PANEL_2, 1).set_stroke(MUTED, 1.5), TB("SUBSCRIBED ✓", 24, MUTED))
            done[1].move_to(done[0])
            done.move_to(btn)
            self.play(btn.animate.scale(0.92), run_time=0.15)
            self.play(FadeTransform(btn, done), run_time=0.4)
            self.play(FadeOut(cursor), run_time=0.4)
        self.play(FadeOut(VGroup(logo, name, sub, done)), run_time=1.5)
        self.gap(0.5)
