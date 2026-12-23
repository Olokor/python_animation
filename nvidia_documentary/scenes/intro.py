"""MindScope ident + film title."""
from components.base import *


def mindscope_mark(size=1.0):
    ring = Circle(radius=0.62, stroke_color=GREEN, stroke_width=7)
    inner = Circle(radius=0.36, stroke_color=WHITE_, stroke_width=3)
    dot = Dot(radius=0.11, color=GREEN)
    ticks = VGroup(*[Line(UP * 0.72, UP * 0.86).set_stroke(GREY_, 3).rotate(a, about_point=ORIGIN)
                     for a in np.arange(0, TAU, TAU / 12)])
    handle = Line(0.62 * np.array([0.707, -0.707, 0]), 1.05 * np.array([0.707, -0.707, 0])
                  ).set_stroke(GREEN, 9)
    return VGroup(ticks, ring, inner, dot, handle).scale(size)


def wordmark(size=70):
    return T("MINDscope", size, WHITE_, BOLD, font=FONT_DISPLAY, t2c={"scope": GREEN})


class INTRO(DocScene):
    SHOW_CHROME = False

    def build(self):
        mark = mindscope_mark(1.0).move_to(LEFT * 2.5)
        wm = wordmark().next_to(mark, RIGHT, buff=0.5)
        tg = T("Explore Ideas. Understand the World.", 22, GREY_L).next_to(wm, DOWN, buff=0.22,
                                                                       aligned_edge=LEFT)
        grp = VGroup(mark, wm, tg).move_to(ORIGIN)
        self.play(Create(mark[1]), Create(mark[2]), GrowFromCenter(mark[3]), Create(mark[4]),
                  LaggedStart(*[FadeIn(t) for t in mark[0]], lag_ratio=0.05), run_time=1.0)
        self.play(FadeIn(wm, shift=RIGHT * 0.3), Rotate(mark[0], PI / 3, about_point=mark[1].get_center()),
                  run_time=0.8)
        self.play(FadeIn(tg, shift=UP * 0.1), run_time=0.5)
        self.play(Rotate(mark[0], PI / 6, about_point=mark[1].get_center()), run_time=0.7)
        self.wipe(run_time=0.6)
        k = kicker("A MINDSCOPE DOCUMENTARY")
        h1 = headline("How NVIDIA Built", 64)
        h2 = headline("the AI Revolution", 64, GREEN)
        blk = VGroup(k, h1, h2).arrange(DOWN, buff=0.22)
        self.play(FadeIn(k), FadeIn(h1, shift=UP * 0.3), run_time=0.6)
        self.play(FadeIn(h2, shift=UP * 0.3), run_time=0.6)
        self.play(blk.animate.scale(1.04), run_time=max(0.3, self.left() - 0.5), rate_func=linear)
