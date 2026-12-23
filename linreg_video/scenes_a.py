"""Scenes 1 and 2: the hook, and what linear regression is."""
from common import *


class Scene1(TimedScene):
    SCENE_NAME = "scene1"

    def construct(self):
        # ---- two houses -------------------------------------------------
        h1 = make_house(1.8, CYAN)
        h2 = make_house(3.4, PURPLE)
        h1.move_to(LEFT * 3.3 + DOWN * 0.3)
        h2.move_to(RIGHT * 3.3)
        h2.align_to(h1, DOWN)
        ground = Line(LEFT * 6.3, RIGHT * 6.3, color=SOFT, stroke_width=2)
        ground.move_to(h1.get_bottom() + DOWN * 0.02)

        t1 = VGroup(label("100 sqm", 36, CYAN, BOLD),
                    label("$200,000", 34, TXT)).arrange(DOWN, buff=0.15)
        t2 = VGroup(label("200 sqm", 36, PURPLE, BOLD),
                    label("$350,000", 34, TXT)).arrange(DOWN, buff=0.15)
        t1.next_to(ground, DOWN, buff=0.35)
        t1.set_x(h1.get_x())
        t2.next_to(ground, DOWN, buff=0.35)
        t2.set_x(h2.get_x())

        self.play(Create(ground), FadeIn(h1, shift=UP * 0.4), run_time=1.6)
        self.play(Write(t1), run_time=1.4)
        self.wait_until("and the other")
        self.play(FadeIn(h2, shift=UP * 0.4, scale=0.8), run_time=1.6)
        self.play(Write(t2), run_time=1.4)

        self.wait_until("Naturally")
        q = label("Larger house, higher price?", 40, ORANGE, BOLD)
        q.to_edge(UP, buff=0.9)
        self.play(FadeIn(q, shift=DOWN * 0.3), run_time=1.0)
        self.play(Indicate(h2, color=PURPLE, scale_factor=1.06), run_time=1.2)
        self.wait(0.8)
        q2 = label("Can a computer learn this rule?", 40, CYAN, BOLD)
        q2.move_to(q)
        self.play(FadeTransform(q, q2), run_time=1.0)
        self.wait(1.5)

        self.wait_until("But how can")
        # ---- houses become data points ---------------------------------
        self.play(FadeOut(q2), FadeOut(ground), FadeOut(t1), FadeOut(t2),
                  run_time=0.8)
        ax, labs = make_axes()
        graph = VGroup(ax, labs).scale(0.86).move_to(DOWN * 1.2)
        # scaling a group scales the axes' coordinate system too, so use c2p after
        self.play(h1.animate.scale(0.25).move_to(ax.c2p(100, 200)),
                  h2.animate.scale(0.25).move_to(ax.c2p(200, 350)),
                  FadeIn(graph), run_time=1.6)
        dots = data_dots(ax)
        self.play(FadeOut(h1), FadeOut(h2),
                  LaggedStart(*[FadeIn(d, scale=2.0) for d in dots],
                              lag_ratio=0.03), run_time=3.0)
        self.wait_until("exactly what")
        line = line_on(ax, COEF, INTERCEPT)
        self.play(Create(line), run_time=1.6)
        self.wait(0.4)

        # ---- title -------------------------------------------------------
        self.wait_until("And today")
        title = label("LINEAR REGRESSION", 64, TXT, BOLD)
        title.set_color_by_gradient(CYAN, PURPLE)
        title.to_edge(UP, buff=0.55)
        sub = label("Predicting House Prices with Python", 30, SOFT)
        sub.next_to(title, DOWN, buff=0.25)
        self.play(Write(title), run_time=1.6)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=1.0)
        self.pad_to_end()


class Scene2(TimedScene):
    SCENE_NAME = "scene2"

    def construct(self):
        ax, labs = make_axes()
        graph = VGroup(ax, labs).scale(0.78).to_edge(LEFT, buff=0.55)
        graph.shift(DOWN * 0.15)
        dots = data_dots(ax)
        head = label("Supervised learning: predict a number", 32, CYAN, BOLD)
        head.to_edge(UP, buff=0.45)

        self.play(FadeIn(head, shift=DOWN * 0.2), Create(ax), run_time=1.6)
        self.play(FadeIn(labs), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(d, scale=1.8) for d in dots],
                              lag_ratio=0.02), run_time=2.4)

        self.wait_until("In our example")
        self.play(Indicate(labs, color=ORANGE, scale_factor=1.05), run_time=1.5)
        self.wait_until("The model tries")
        trial = line_on(ax, COEF, INTERCEPT)
        self.play(Create(trial), run_time=2.0)
        feat = label("feature: house size", 24, CYAN)
        feat.next_to(ax, DOWN, buff=0.05).shift(DOWN * 0.7)
        # ---- equation ------------------------------------------------
        eq = MathTex(r"\hat{y}", "=", "m", "x", "+", "c", font_size=76)
        eq[0].set_color(ORANGE)
        eq[2].set_color(PURPLE)
        eq[3].set_color(CYAN)
        eq[5].set_color(GREEN)
        eq.move_to(RIGHT * 4.1 + UP * 2.3)
        self.wait_until("The equation is")
        self.play(Write(eq), FadeOut(trial), run_time=2.0)

        legend = VGroup(
            VGroup(MathTex("x", color=CYAN, font_size=44),
                   label("input feature (house size)", 24)),
            VGroup(MathTex("m", color=PURPLE, font_size=44),
                   label("slope, or coefficient", 24)),
            VGroup(MathTex("c", color=GREEN, font_size=44),
                   label("intercept", 24)),
            VGroup(MathTex(r"\hat{y}", color=ORANGE, font_size=44),
                   label("predicted house price", 24)),
        )
        for row in legend:
            row.arrange(RIGHT, buff=0.35)
        legend.arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        legend.next_to(eq, DOWN, buff=0.6).align_to(eq, LEFT).shift(LEFT * 0.4)
        for k, (row, part) in enumerate(zip(legend, [eq[3], eq[2], eq[5], eq[0]])):
            self.wait_until(["Here x is", "The letter m", "The letter c", "And y hat"][k])
            self.play(Indicate(part, scale_factor=1.35),
                      FadeIn(row, shift=RIGHT * 0.3), run_time=1.3)
        self.wait(0.5)

        # ---- slope and intercept playground ----------------------------
        m_t = ValueTracker(500)
        c_t = ValueTracker(0)

        def current_line():
            return ax.plot(lambda x: (m_t.get_value() * x + c_t.get_value()) / 1000.0,
                           x_range=[0, 250], color=ORANGE, stroke_width=5)

        line = always_redraw(current_line)

        def slope_marker():
            m, c = m_t.get_value(), c_t.get_value()
            x0, x1 = 120, 200
            y0, y1 = (m * x0 + c) / 1000.0, (m * x1 + c) / 1000.0
            run = DashedLine(ax.c2p(x0, y0), ax.c2p(x1, y0), color=PURPLE,
                             stroke_width=3)
            rise = DashedLine(ax.c2p(x1, y0), ax.c2p(x1, y1), color=PURPLE,
                              stroke_width=3)
            m_lbl = MathTex("m", color=PURPLE, font_size=40)
            m_lbl.next_to(rise, RIGHT, buff=1.0)
            arrow = Arrow(m_lbl.get_left() + LEFT * 0.05, rise.get_center()
                          + RIGHT * 0.08, color=PURPLE, buff=0.05,
                          stroke_width=3, max_tip_length_to_length_ratio=0.3)
            return VGroup(run, rise, m_lbl, arrow)

        def intercept_marker():
            c = c_t.get_value()
            d = Dot(ax.c2p(0, c / 1000.0), radius=0.1, color=GREEN)
            ring = Circle(radius=0.2, color=GREEN, stroke_width=3).move_to(d)
            c_lbl = MathTex("c", color=GREEN, font_size=40)
            c_lbl.next_to(ring, UP + RIGHT, buff=0.3)
            arrow = Arrow(c_lbl.get_bottom() + DOWN * 0.02,
                          ring.get_top() + RIGHT * 0.1 + UP * 0.02,
                          color=GREEN, buff=0.03, stroke_width=3,
                          max_tip_length_to_length_ratio=0.35)
            return VGroup(d, ring, c_lbl, arrow)

        slope_mk = always_redraw(slope_marker)
        icpt_mk = always_redraw(intercept_marker)
        self.wait_until("Change the slope")
        self.play(Create(line), FadeIn(slope_mk), FadeIn(icpt_mk), run_time=1.2)
        tag = label("Change the slope m: the line tilts", 26, PURPLE, BOLD)
        tag.to_edge(DOWN, buff=0.35).set_x(graph.get_x() + 0.6)
        self.play(FadeIn(tag), m_t.animate.set_value(1600), run_time=3.0,
                  rate_func=smooth)
        self.play(m_t.animate.set_value(900), run_time=1.5)
        self.wait_until("Change the intercept")
        tag2 = label("Change the intercept c: the line shifts", 26, GREEN, BOLD)
        tag2.move_to(tag)
        self.play(FadeTransform(tag, tag2), run_time=0.8)
        self.play(c_t.animate.set_value(80000), run_time=2.2)
        self.play(c_t.animate.set_value(10000), run_time=1.2)

        self.wait_until("The model learns the best")
        tag3 = label("Training finds the best m and c", 26, ORANGE, BOLD)
        tag3.move_to(tag2)
        self.play(FadeTransform(tag2, tag3), run_time=0.8)
        self.play(m_t.animate.set_value(COEF), c_t.animate.set_value(INTERCEPT),
                  run_time=3.0, rate_func=smooth)
        self.play(Flash(ax.c2p(150, (COEF * 150 + INTERCEPT) / 1000.0),
                        color=ORANGE, flash_radius=0.5), run_time=1.0)
        self.pad_to_end()
