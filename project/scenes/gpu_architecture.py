"""Chapter 3 - Understanding the GPU (120 s)."""
import os
import sys
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.processor import gpu_die, block, chip_frame


def task_grid(n=10, side=0.3, buff=0.05):
    sq = VGroup(*[Square(side, stroke_width=1, stroke_color=GREY,
                         fill_color=GREY, fill_opacity=0.0)
                  for _ in range(n * n)])
    sq.arrange_in_grid(n, n, buff=buff)
    return sq


def set_done(grid, count, color):
    for i, s in enumerate(grid):
        if i < count:
            s.set_fill(color, 0.85).set_stroke(color, 1)
        else:
            s.set_fill(GREY, 0.0).set_stroke(GREY, 1)


def mini_worker(color):
    return VGroup(Circle(radius=0.14, stroke_width=0, fill_color=WHITE,
                         fill_opacity=0.9),
                  RoundedRectangle(corner_radius=0.08, width=0.4, height=0.4,
                                   stroke_width=0, fill_color=color,
                                   fill_opacity=0.9)).arrange(DOWN, buff=0.03)


class Ch03GPU(ChapterScene):
    KEY = "ch03"

    def construct(self):
        # --- Transition into the GPU die
        self.at("That is where the Graphics")
        flash = Rectangle(width=16, height=9, stroke_width=0,
                          fill_color=NV_GREEN, fill_opacity=0.0)
        self.add(flash)
        self.play(flash.animate.set_fill(opacity=0.35), run_time=0.4)
        self.play(flash.animate.set_fill(opacity=0.0), run_time=0.6)
        self.remove(flash)
        bar = title_bar("THE GPU", NV_GREEN)
        die = gpu_die(8, 14)
        die.shift(DOWN * 0.3)
        self.play(FadeIn(bar), FadeIn(die[0], scale=1.15), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(c) for c in die[1]], lag_ratio=0.01),
                  run_time=2.0)
        self.at("GPUs were originally created")
        game = T("Built to accelerate graphics", SZ_BODY, NV_GREEN)
        game.next_to(die, DOWN, buff=0.35)
        self.play(Write(game), run_time=1.2)
        self.play(LaggedStart(*[Indicate(c, color=CYAN, scale_factor=1.3)
                                for c in die[1][::5]], lag_ratio=0.03),
                  run_time=2.5)

        # --- Pixels: many similar calculations
        self.at("Think about what it takes")
        self.play(FadeOut(die), FadeOut(game), FadeOut(bar), run_time=0.7)
        bar = title_bar("ONE FRAME, MILLIONS OF PIXELS", NV_GREEN)
        random.seed(11)
        px = VGroup(*[Square(0.34, stroke_width=0.5, stroke_color=BG,
                             fill_color=interpolate_color(
                                 ManimColor(BLUE), ManimColor(CYAN),
                                 random.random()),
                             fill_opacity=0.9)
                      for _ in range(16 * 9)]).arrange_in_grid(9, 16, buff=0.0)
        px.shift(DOWN * 0.4)
        self.play(FadeIn(bar), FadeIn(px, lag_ratio=0.01), run_time=1.5)
        self.at("Your screen has millions")
        lbl = T("Each pixel needs its colour and brightness calculated",
                SZ_BODY, WHITE).next_to(px, DOWN, buff=0.35)
        self.play(Write(lbl), run_time=1.6)
        self.at("Those calculations are small")
        self.play(LaggedStart(*[p.animate.set_fill(NV_GREEN, 1.0)
                                for p in px[::3]], lag_ratio=0.02),
                  run_time=2.2)
        self.play(LaggedStart(*[p.animate.set_fill(CYAN, 0.9)
                                for p in px[::3]], lag_ratio=0.02),
                  run_time=1.2)
        self.at("So they can all be done")
        par = T("All in parallel", SZ_HEAD, NV_GREEN, BOLD).move_to(px)
        pbg = BackgroundRectangle(par, color=BG, fill_opacity=0.85, buff=0.3)
        self.play(FadeIn(pbg), Write(par), run_time=1.0)

        # --- Many small units vs few big cores
        self.at("Instead of a few powerful cores")
        self.play(FadeOut(px), FadeOut(par), FadeOut(pbg), FadeOut(lbl),
                  FadeOut(bar), run_time=0.7)
        bar = title_bar("FEW POWERFUL CORES VS THOUSANDS OF SMALL UNITS", NV_GREEN)
        bigs = VGroup(*[Square(1.1, stroke_color=BLUE, stroke_width=2,
                               fill_color=BLUE, fill_opacity=0.3)
                        for _ in range(4)]).arrange_in_grid(2, 2, buff=0.2)
        smalls = VGroup(*[Square(0.2, stroke_color=NV_GREEN, stroke_width=1,
                                 fill_color=NV_GREEN, fill_opacity=0.35)
                          for _ in range(120)]).arrange_in_grid(10, 12,
                                                                buff=0.06)
        bigs.move_to(LEFT * 3.4 + DOWN * 0.1)
        smalls.move_to(RIGHT * 3.0 + DOWN * 0.1)
        lb = T("CPU: a few powerful cores", SZ_LABEL, BLUE).next_to(
            bigs, DOWN, buff=0.5)
        ls = T("GPU: many simpler units", SZ_LABEL, NV_GREEN).next_to(
            smalls, DOWN, buff=0.35)
        self.play(FadeIn(bar), FadeIn(bigs, shift=RIGHT * 0.3), Write(lb),
                  run_time=1.4)
        self.play(LaggedStart(*[FadeIn(s) for s in smalls], lag_ratio=0.01),
                  Write(ls), run_time=2.2)

        # --- Analogy
        self.at("If a CPU is a small team")
        self.play(FadeOut(bigs), FadeOut(smalls), FadeOut(lb), FadeOut(ls),
                  FadeOut(bar), run_time=0.6)
        bar = title_bar("SMALL SKILLED TEAM VS HUGE WORKFORCE", NV_GREEN)
        team = VGroup(*[mini_worker(BLUE).scale(1.8) for _ in range(4)])
        team.arrange(RIGHT, buff=0.5).move_to(LEFT * 3.4 + DOWN * 0.2)
        crowd = VGroup(*[mini_worker(NV_GREEN) for _ in range(60)])
        crowd.arrange_in_grid(6, 10, buff=0.12).move_to(RIGHT * 3.2 + DOWN * 0.2)
        crowd.scale_to_fit_width(6.0)
        t1 = T("Small team of experts", SZ_LABEL, BLUE).next_to(team, DOWN,
                                                                buff=0.6)
        t2 = T("Huge workforce, similar tasks", SZ_LABEL, NV_GREEN).next_to(
            crowd, DOWN, buff=0.5)
        self.play(FadeIn(bar), LaggedStart(*[FadeIn(w) for w in team],
                                           lag_ratio=0.2), Write(t1),
                  run_time=1.6)
        self.play(LaggedStart(*[FadeIn(w, scale=0.5) for w in crowd],
                              lag_ratio=0.02), Write(t2), run_time=2.4)

        # --- The 100 task race
        self.at("Imagine one hundred small maths tasks")
        self.play(FadeOut(team), FadeOut(crowd), FadeOut(t1), FadeOut(t2),
                  FadeOut(bar), run_time=0.6)
        bar = title_bar("100 SMALL MATHS TASKS", NV_GREEN)
        gl = task_grid()
        gr = task_grid()
        gl.move_to(LEFT * 3.6 + DOWN * 0.05)
        gr.move_to(RIGHT * 3.6 + DOWN * 0.05)
        hl = T("CPU: 4 workers, batches of 4", SZ_LABEL, BLUE).next_to(
            gl, UP, buff=0.3)
        hr = T("GPU: many units, huge batches", SZ_LABEL, NV_GREEN).next_to(
            gr, UP, buff=0.3)
        self.play(FadeIn(bar), FadeIn(gl), FadeIn(gr), Write(hl), Write(hr),
                  run_time=1.6)
        self.at("A CPU, with a handful")
        tr = ValueTracker(0.0)
        cpu_steps = lambda: min(25, int(tr.get_value() / 0.48))
        gpu_steps = lambda: min(4, int(tr.get_value() / 1.5))
        gl.add_updater(lambda g: set_done(g, 4 * cpu_steps(), BLUE))
        gr.add_updater(lambda g: set_done(g, 25 * gpu_steps(), NV_GREEN))
        sl = always_redraw(lambda: T("CPU steps: %d" % cpu_steps(), SZ_LABEL,
                                     WHITE).next_to(gl, DOWN, buff=0.3))
        sr = always_redraw(lambda: T("GPU steps: %d" % gpu_steps(), SZ_LABEL,
                                     WHITE).next_to(gr, DOWN, buff=0.3))
        self.add(sl, sr)
        self.play(tr.animate.set_value(12.0), run_time=12.0, rate_func=linear)
        gl.clear_updaters()
        gr.clear_updaters()
        self.at("Watch how quickly")
        self.play(Indicate(sr, color=NV_GREEN), run_time=1.0)
        note = T("Illustration: works when tasks split into similar pieces",
                 SZ_SMALL, GREY).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.6)

        # --- Massively parallel
        self.at("This idea is called massively")
        self.play(FadeOut(gl), FadeOut(gr), FadeOut(hl), FadeOut(hr),
                  FadeOut(sl), FadeOut(sr), FadeOut(note), FadeOut(bar),
                  run_time=0.7)
        mp1 = T("MASSIVELY PARALLEL", 64, NV_GREEN, BOLD)
        mp2 = T("COMPUTING", 64, WHITE, BOLD)
        mp = VGroup(mp1, mp2).arrange(DOWN, buff=0.25)
        self.play(Write(mp1), Write(mp2), run_time=1.6)
        self.play(Indicate(mp1, color=CYAN), run_time=1.0)

        # --- Accuracy caveats
        self.at("But we need to be careful")
        self.play(mp.animate.scale(0.5).to_edge(UP, buff=0.5), run_time=0.8)
        specs = [("A GPU core is not the same thing", "A GPU core is not", "a CPU core"),
                 ("GPU units are simpler", "Different architectures", "and memory systems"),
                 ("Parallelism only helps", "Parallelism helps when work", "divides efficiently"),
                 ("A GPU is not automatically", "Not automatically faster", "for every task")]
        cards = VGroup()
        for _p, a, b in specs:
            r = RoundedRectangle(corner_radius=0.15, width=5.6, height=1.7,
                                 stroke_color=AMBER, stroke_width=2,
                                 fill_color=AMBER, fill_opacity=0.1)
            txt = VGroup(T(a, SZ_BODY, WHITE), T(b, SZ_BODY, AMBER, BOLD)
                         ).arrange(DOWN, buff=0.12).move_to(r)
            cards.add(VGroup(r, txt))
        cards.arrange_in_grid(2, 2, buff=0.5).shift(DOWN * 0.7)
        for (prefix, _a, _b), c in zip(specs, cards):
            self.at(prefix)
            self.play(FadeIn(c, shift=UP * 0.25), run_time=0.9)

        # --- Teaser question into the maths
        self.at("So the real question")
        self.play(FadeOut(cards), FadeOut(mp), run_time=0.7)
        qq1 = T("Does the maths behind AI split into", SZ_HEAD, WHITE, BOLD)
        qq2 = T("thousands of small, similar pieces?", SZ_HEAD, NV_GREEN, BOLD)
        qq = VGroup(qq1, qq2).arrange(DOWN, buff=0.2)
        self.play(Write(qq1), Write(qq2), run_time=2.4, lag_ratio=0.4)
        self.at("It does, and the proof")
        m = VGroup(*[T(str(v), SZ_HEAD, CYAN, BOLD) for v in (1, 2, 3, 4)])
        m.arrange_in_grid(2, 2, buff=0.5).next_to(qq, DOWN, buff=0.7)
        self.play(FadeIn(m, shift=UP * 0.3), run_time=1.2)
        self.finish()
