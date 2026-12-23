"""Chapter 6 - The NVIDIA story (105 s)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.processor import block

STEP = 4.8


def milestone(x, year, l1, l2, color=NV_GREEN):
    dot = Dot([x, 0, 0], radius=0.16, color=color)
    ring = Circle(radius=0.3, stroke_color=color, stroke_width=2).move_to(dot)
    yr = T(year, 56, color, BOLD).move_to([x, 1.1, 0])
    a = T(l1, SZ_BODY, WHITE, BOLD).move_to([x, -0.95, 0])
    b = T(l2, SZ_LABEL, GREY).next_to(a, DOWN, buff=0.15)
    return VGroup(dot, ring, yr, a, b)


def stage_card(txt, color, w=2.7, h=1.7):
    r = RoundedRectangle(corner_radius=0.15, width=w, height=h,
                         stroke_color=color, stroke_width=2,
                         fill_color=color, fill_opacity=0.12)
    t = T(txt, SZ_BODY, WHITE, BOLD).move_to(r)
    if t.width > w - 0.3:
        t.scale_to_fit_width(w - 0.3)
    return VGroup(r, t)


class Ch06Nvidia(ChapterScene):
    KEY = "ch06"

    def construct(self):
        frame = self.camera.frame

        # --- Intro: the company
        self.at("The company is NVIDIA")
        word = T("NVIDIA", 96, NV_GREEN, BOLD)
        word_glow = glow(word, NV_GREEN, 2, 3)
        self.play(Write(word), FadeIn(word_glow), run_time=1.6)

        # --- Timeline A: 1993, 1999, 2006 with camera pan
        self.at("It was founded in 1993")
        self.play(FadeOut(word), FadeOut(word_glow), run_time=0.5)
        line = Line([-4.0, 0, 0], [STEP * 2 + 4.0, 0, 0], stroke_color=GREY,
                    stroke_width=3)
        m93 = milestone(0, "1993", "NVIDIA founded", "graphics computing")
        m99 = milestone(STEP, "1999", "GeForce 256", "marketed as the first GPU",
                        CYAN)
        m06 = milestone(STEP * 2, "2006", "CUDA introduced",
                        "general-purpose GPU computing", AMBER)
        self.play(Create(line), run_time=0.6)
        self.play(FadeIn(m93, shift=UP * 0.3), run_time=1.0)
        self.at("In 1999 it introduced")
        self.play(frame.animate.move_to([STEP, 0, 0]),
                  FadeIn(m99, shift=UP * 0.3), run_time=1.6)
        self.at("Then came a turning point")
        self.play(frame.animate.move_to([STEP * 2, 0, 0]),
                  FadeIn(m06, shift=UP * 0.3), run_time=1.6)
        self.play(Indicate(m06[2], color=AMBER, scale_factor=1.15), run_time=1.0)

        # --- CUDA explained
        self.at("CUDA is a software platform")
        tl_all = VGroup(line, m93, m99, m06)
        self.play(FadeOut(tl_all), frame.animate.move_to(ORIGIN), run_time=0.9)
        bar = title_bar("CUDA", AMBER)
        code = block("Your code\n(C++ / Python)", 3.0, 1.6, BLUE, SZ_LABEL)
        code[1].become(T("Your code\n(C++ / Python)", SZ_LABEL, WHITE).move_to(
            code[0]))
        cuda = block("CUDA", 2.4, 1.6, AMBER, SZ_HEAD)
        gpu_cells = VGroup(*[Square(0.22, stroke_width=1, stroke_color=NV_GREEN,
                                    fill_color=NV_GREEN, fill_opacity=0.3)
                             for _ in range(48)]).arrange_in_grid(6, 8,
                                                                  buff=0.05)
        gpu_box = SurroundingRectangle(gpu_cells, color=NV_GREEN, buff=0.25,
                                       corner_radius=0.12)
        gpu = VGroup(gpu_box, gpu_cells)
        code.move_to(LEFT * 5.0 + DOWN * 0.2)
        cuda.move_to(LEFT * 0.9 + DOWN * 0.2)
        gpu.move_to(RIGHT * 4.3 + DOWN * 0.2)
        a1 = Arrow(code.get_right(), cuda.get_left(), buff=0.1, color=CYAN,
                   stroke_width=4)
        a2 = Arrow(cuda.get_right(), gpu.get_left(), buff=0.1, color=CYAN,
                   stroke_width=4)
        gl = T("NVIDIA GPU", SZ_LABEL, NV_GREEN).next_to(gpu, DOWN, buff=0.3)
        self.play(FadeIn(bar), FadeIn(code, shift=RIGHT * 0.3), run_time=1.0)
        self.play(FadeIn(cuda), Create(a1), run_time=0.8)
        self.play(FadeIn(gpu), Create(a2), Write(gl), run_time=1.2)
        self.at("Before CUDA")
        old = T("Before: maths disguised as graphics", SZ_BODY, RED)
        old.to_edge(DOWN, buff=0.9)
        zig = VGroup(*[Line(code.get_right() + RIGHT * 0.2,
                            gpu.get_left() + LEFT * 0.2, stroke_color=RED,
                            stroke_width=2)])
        wob = ParametricFunction(
            lambda t: np.array([-3.4 + 6.8 * t, -2.0 + 0.45 * np.sin(14 * t), 0]),
            t_range=[0, 1], color=RED, stroke_width=3)
        self.play(Create(wob), Write(old), run_time=2.0)
        self.at("With CUDA, a developer")
        new = T("With CUDA: describe a task, run it on thousands of threads",
                SZ_BODY, NV_GREEN, BOLD)
        new.to_edge(DOWN, buff=0.9)
        self.play(FadeOut(old), FadeOut(wob), FadeIn(new, shift=UP * 0.2),
                  run_time=1.0)
        self.play(LaggedStart(*[Indicate(c, color=CYAN, scale_factor=1.35)
                                for c in gpu_cells], lag_ratio=0.03),
                  run_time=2.8)
        back = Arrow(gpu.get_bottom() + LEFT * 0.0, code.get_bottom(),
                     buff=0.1, color=NV_GREEN, stroke_width=3, path_arc=-0.7)
        res = T("results", SZ_LABEL, NV_GREEN).next_to(back, DOWN, buff=0.05)
        res.shift(UP * 0.1)
        self.play(Create(back), FadeIn(res), run_time=1.2)
        self.at("Suddenly the same chip")
        self.play(Circumscribe(gpu, color=NV_GREEN), run_time=1.4)

        # --- AlexNet 2012
        self.at("Then, in 2012")
        self.play(FadeOut(VGroup(code, cuda, gpu, a1, a2, gl, back, res, new,
                                 bar)), run_time=0.8)
        yr = T("2012", 88, CYAN, BOLD).move_to(UP * 1.4)
        an = T("AlexNet", 64, WHITE, BOLD).next_to(yr, DOWN, buff=0.3)
        sub = T("won a major image-recognition competition", SZ_BODY, GREY)
        sub.next_to(an, DOWN, buff=0.4)
        self.play(Write(yr), run_time=0.9)
        self.play(Write(an), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.at("It showed the world")
        gp = T("trained on GPUs", SZ_HEAD, NV_GREEN, BOLD).next_to(sub, DOWN,
                                                                   buff=0.5)
        self.play(FadeIn(gp, shift=UP * 0.2), run_time=0.9)
        self.play(Circumscribe(gp, color=NV_GREEN), run_time=1.2)

        # --- Four stages
        self.at("A GPU for graphics, then")
        self.play(FadeOut(VGroup(yr, an, sub, gp)), run_time=0.7)
        names = [("Graphics", BLUE), ("Scientific\ncomputing", CYAN),
                 ("Machine\nlearning", NV_GREEN), ("Generative\nAI", AMBER)]
        cards = VGroup(*[stage_card(n, c) for n, c in names]).arrange(
            RIGHT, buff=0.6)
        arrows = VGroup(*[Arrow(cards[i].get_right(), cards[i + 1].get_left(),
                                buff=0.08, color=WHITE, stroke_width=3,
                                max_tip_length_to_length_ratio=0.5)
                          for i in range(3)])
        stg = T("ONE GPU, FOUR STAGES", SZ_HEAD, WHITE, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(stg), run_time=0.6)
        for i, c in enumerate(cards):
            anims = [FadeIn(c, shift=RIGHT * 0.2)]
            if i > 0:
                anims.append(Create(arrows[i - 1]))
            self.play(*anims, run_time=1.2)
        self.play(*[Indicate(c, color=names[i][1], scale_factor=1.08)
                    for i, c in enumerate(cards)], run_time=1.2)

        # --- Timeline B: 2022, 2024, 2026
        self.at("From 2022 onwards")
        self.play(FadeOut(VGroup(cards, arrows, stg)), run_time=0.6)
        line2 = Line([-4.0, 0, 0], [STEP * 2 + 4.0, 0, 0], stroke_color=GREY,
                     stroke_width=3)
        m22 = milestone(0, "2022+", "Generative AI boom", "compute demand surges",
                        AMBER)
        m24 = milestone(STEP, "2024+", "Blackwell", "large-scale AI infrastructure",
                        CYAN)
        m26 = milestone(STEP * 2, "2026", "Vera Rubin", "platform begins shipping",
                        NV_GREEN)
        self.play(Create(line2), FadeIn(m22, shift=UP * 0.3), run_time=1.2)
        self.at("From 2024, the Blackwell")
        self.play(frame.animate.move_to([STEP, 0, 0]),
                  FadeIn(m24, shift=UP * 0.3), run_time=1.6)
        self.at("And in 2026")
        self.play(frame.animate.move_to([STEP * 2, 0, 0]),
                  FadeIn(m26, shift=UP * 0.3), run_time=1.6)
        self.play(Circumscribe(m26[2], color=NV_GREEN), run_time=1.2)

        # --- Ecosystem
        self.at("But NVIDIA's position")
        self.play(FadeOut(VGroup(line2, m22, m24, m26)),
                  frame.animate.move_to(ORIGIN), run_time=0.9)
        hub_c = Circle(radius=1.2, stroke_color=NV_GREEN, stroke_width=3,
                       fill_color=NV_GREEN, fill_opacity=0.12)
        hub_t = T("NVIDIA\nplatform", SZ_BODY, WHITE, BOLD).move_to(hub_c)
        hub = VGroup(hub_c, hub_t).shift(DOWN * 0.2)
        parts = ["CUDA", "Developer tools", "Networking", "Memory technologies",
                 "Complete platforms"]
        chips = VGroup()
        for i, n in enumerate(parts):
            a = PI / 2 + i * TAU / 5
            c = block(n, 3.0, 0.8, CYAN, SZ_LABEL)
            c.move_to(hub.get_center() + np.array([4.2 * np.cos(a),
                                                   2.5 * np.sin(a), 0]))
            chips.add(c)
        spokes = VGroup(*[Line(hub.get_center(), c.get_center(),
                               stroke_color=GREY, stroke_width=2,
                               stroke_opacity=0.6) for c in chips])
        self.play(FadeIn(hub, scale=0.8), Create(spokes), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in chips],
                              lag_ratio=0.3), run_time=2.0)
        self.at("CUDA, developer tools")
        self.play(*[Indicate(c, color=NV_GREEN) for c in chips], run_time=2.0)

        # --- Accuracy and wrap
        self.at("And to be clear")
        self.play(FadeOut(VGroup(hub, spokes, chips)), run_time=0.7)
        n1 = T("NVIDIA did not invent artificial intelligence", SZ_HEAD, AMBER,
               BOLD)
        n2 = T("or the idea of the GPU", SZ_HEAD, AMBER, BOLD)
        nn = VGroup(n1, n2).arrange(DOWN, buff=0.2).shift(UP * 0.9)
        self.play(Write(n1), Write(n2), run_time=2.0, lag_ratio=0.4)
        self.at("It built a platform")
        p1 = T("It built a platform at the right moment,", SZ_BODY, WHITE)
        p2 = T("and the world built on top of it.", SZ_BODY, NV_GREEN, BOLD)
        pp = VGroup(p1, p2).arrange(DOWN, buff=0.2).next_to(nn, DOWN, buff=0.8)
        self.play(FadeIn(p1, shift=UP * 0.2), run_time=1.0)
        self.play(FadeIn(p2, shift=UP * 0.2), run_time=1.0)
        self.finish()
