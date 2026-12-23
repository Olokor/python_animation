"""Reusable chapter transitions."""
from components.base import *


def chapter_card(scene, number, name, color=NV_GREEN, hold=1.4):
    """Short cinematic chapter title. Costs about hold + 1.6 seconds."""
    n = T("CHAPTER %d" % number, SZ_LABEL, color, BOLD)
    t = T(name, SZ_TITLE, WHITE, BOLD)
    g = VGroup(n, t).arrange(DOWN, buff=0.25)
    if g.width > 12.5:
        g.scale_to_fit_width(12.5)
    line = Line(LEFT * 2, RIGHT * 2, stroke_color=color, stroke_width=4)
    line.next_to(g, DOWN, buff=0.3)
    scene.play(FadeIn(g, shift=UP * 0.3), Create(line), run_time=0.8)
    scene.wait(hold)
    scene.play(FadeOut(g, shift=UP * 0.3), FadeOut(line), run_time=0.6)


def flash_wipe(scene, color=CYAN, run_time=0.6):
    r = Rectangle(width=16, height=9, stroke_width=0,
                  fill_color=color, fill_opacity=0.0)
    scene.add(r)
    scene.play(r.animate.set_fill(opacity=0.5), run_time=run_time / 2)
    scene.play(r.animate.set_fill(opacity=0.0), run_time=run_time / 2)
    scene.remove(r)
