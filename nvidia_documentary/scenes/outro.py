"""Closing MindScope branding."""
from components.base import *
from scenes.intro import mindscope_mark, wordmark


class OUTRO(DocScene):
    SHOW_CHROME = False

    def build(self):
        mark = mindscope_mark(1.5).move_to([0, 1.5, 0])
        wm = wordmark(96).move_to([0, -0.5, 0])
        tg = T("Explore Ideas. Understand the World.", 30, GREY_L).move_to([0, -1.6, 0])
        rule = Line(LEFT * 2.2, RIGHT * 2.2).set_stroke(GREEN, 4).move_to([0, -1.05, 0])
        gl = halo(3.2, GREEN, 9, 0.014).move_to(mark)
        self.play(FadeIn(gl), Create(mark[1]), Create(mark[2]), GrowFromCenter(mark[3]), Create(mark[4]),
                  LaggedStart(*[FadeIn(t) for t in mark[0]], lag_ratio=0.05), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(ch, shift=UP * 0.3) for ch in wm], lag_ratio=0.06), run_time=1.2)
        self.play(Create(rule), FadeIn(tg, shift=UP * 0.2), run_time=0.9)
        self.play(Rotate(mark[0], PI, about_point=mark[1].get_center()), gl.animate.scale(1.15),
                  run_time=max(1.0, self.left() - 1.3), rate_func=smooth)
        self.play(VGroup(mark, wm, tg, rule).animate.scale(1.03), run_time=max(0.3, self.left() - 0.5), rate_func=linear)
