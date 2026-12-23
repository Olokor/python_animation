"""Chapter 9 - The challenges and the future (90 s)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.processor import block


def card_frame(color):
    return RoundedRectangle(corner_radius=0.15, width=3.9, height=2.6,
                            stroke_color=color, stroke_width=2,
                            fill_color=color, fill_opacity=0.1)


def icon_energy(c):
    bolt = Polygon([0.15, 0.55, 0], [-0.3, -0.05, 0], [-0.02, -0.05, 0],
                   [-0.15, -0.55, 0], [0.3, 0.1, 0], [0.02, 0.1, 0],
                   stroke_width=2, stroke_color=c, fill_color=c,
                   fill_opacity=0.6)
    return bolt


def icon_heat(c):
    g = VGroup()
    for i in range(3):
        w = ParametricFunction(
            lambda t, o=i: np.array([-0.45 + 0.45 * o + 0.12 * np.sin(6 * t),
                                     -0.5 + 1.0 * t, 0]),
            t_range=[0, 1], color=c, stroke_width=4)
        g.add(w)
    return g


def icon_cost(c):
    ring = Circle(radius=0.5, stroke_color=c, stroke_width=3, fill_color=c,
                  fill_opacity=0.2)
    d = T("$", 44, c, BOLD).move_to(ring)
    return VGroup(ring, d)


def icon_compete(c):
    a = Square(0.45, stroke_color=BLUE, stroke_width=2, fill_color=BLUE,
               fill_opacity=0.5)
    b = Square(0.45, stroke_color=NV_GREEN, stroke_width=2,
               fill_color=NV_GREEN, fill_opacity=0.5)
    d = Square(0.45, stroke_color=c, stroke_width=2, fill_color=c,
               fill_opacity=0.5)
    return VGroup(a, b, d).arrange(RIGHT, buff=0.15)


def icon_software(c):
    return T("</>", 48, c, BOLD, mono=True)


def icon_supply(c):
    pts = [np.array(p) for p in
           [(-0.6, 0.3, 0), (0, 0.5, 0), (0.6, 0.2, 0), (-0.3, -0.4, 0),
            (0.4, -0.45, 0)]]
    lines = VGroup(*[Line(pts[i], pts[j], stroke_color=c, stroke_width=2,
                          stroke_opacity=0.7)
                     for i, j in [(0, 1), (1, 2), (0, 3), (3, 4), (2, 4),
                                  (1, 3)]])
    dots = VGroup(*[Dot(p, radius=0.08, color=c) for p in pts])
    return VGroup(lines, dots)


class Ch09Future(ChapterScene):
    KEY = "ch09"

    def make_card(self, icon, label, sub, color):
        fr = card_frame(color)
        icon.move_to(fr.get_center() + UP * 0.55)
        lab = T(label, SZ_BODY, WHITE, BOLD).move_to(fr.get_center() + DOWN * 0.3)
        sb = T(sub, SZ_SMALL + 2, GREY).move_to(fr.get_center() + DOWN * 0.85)
        if sb.width > 3.6:
            sb.scale_to_fit_width(3.6)
        return VGroup(fr, icon, lab, sb)

    def construct(self):
        # --- Intro
        self.at("It would be easy")
        bar = title_bar("THE CHALLENGES", AMBER)
        self.play(FadeIn(bar, shift=DOWN * 0.2), run_time=1.0)
        up = T("not a straight line upward", SZ_HEAD, WHITE, BOLD).shift(UP * 0.3)
        self.play(Write(up), run_time=1.6)
        self.at("It is not, so let us")
        self.play(FadeOut(up), run_time=0.5)

        specs = [
            (icon_energy, "Energy", "enormous electricity demand", AMBER),
            (icon_heat, "Cooling", "heat has to be removed", RED),
            (icon_cost, "Cost", "very expensive to build", CYAN),
            (icon_compete, "Competition", "AMD, Intel, Google, Amazon, more",
             BLUE),
            (icon_software, "Software", "optimization decides real speed",
             NV_GREEN),
            (icon_supply, "Supply chains", "complex global manufacturing",
             AMBER),
        ]
        cards = VGroup(*[self.make_card(f(c), l, s, c)
                         for f, l, s, c in specs])
        cards.arrange_in_grid(2, 3, buff=0.35).shift(DOWN * 0.3)
        prefixes = ["First, energy", "Second, cooling", "Third, cost",
                    "Fourth, competition", "Fifth, software",
                    "And sixth, supply"]
        descs = ["AI data centres need enormous", "High-performance processors",
                 "Building AI infrastructure", "AMD, Intel, Google",
                 "Hardware is only as fast", "Advanced chips depend"]
        for pfx, dsc, c, (_f, _l, _s, col) in zip(prefixes, descs, cards, specs):
            self.at(pfx)
            self.play(FadeIn(c, shift=UP * 0.3, scale=0.92), run_time=1.0)
            self.at(dsc)
            self.play(Indicate(c, color=col, scale_factor=1.05), run_time=1.4)

        # --- CPUs are not disappearing
        self.at("And what about the CPU")
        self.play(FadeOut(cards), FadeOut(bar), run_time=0.8)
        q = T("AND WHAT ABOUT THE CPU?", SZ_HEAD, WHITE, BOLD).move_to(UP * 0.3)
        self.play(Write(q), run_time=1.4)
        self.at("It is not disappearing")
        self.play(q.animate.scale(0.6).to_edge(UP, buff=0.7), run_time=0.8)
        nd = T("CPUs are not disappearing", SZ_HEAD, BLUE, BOLD).shift(UP * 0.2)
        self.play(FadeIn(nd, shift=UP * 0.2), run_time=1.0)
        self.at("Modern AI infrastructure")
        self.play(FadeOut(nd), run_time=0.4)
        cpu = block("CPU", 3.4, 2.0, BLUE, SZ_HEAD).move_to(LEFT * 3.0 + DOWN * 0.3)
        gpu = block("GPU", 3.4, 2.0, NV_GREEN, SZ_HEAD).move_to(RIGHT * 3.0 + DOWN * 0.3)
        ar = VGroup(Arrow(cpu.get_right() + UP * 0.3, gpu.get_left() + UP * 0.3,
                          buff=0.1, color=WHITE, stroke_width=4),
                    Arrow(gpu.get_left() + DOWN * 0.3, cpu.get_right() + DOWN * 0.3,
                          buff=0.1, color=WHITE, stroke_width=4))
        self.play(FadeIn(cpu, shift=RIGHT * 0.3), FadeIn(gpu, shift=LEFT * 0.3),
                  Create(ar), run_time=1.6)
        self.at("CPUs manage general-purpose")
        cl = T("general-purpose operations,\nsystem tasks, coordination", SZ_LABEL,
               BLUE).next_to(cpu, DOWN, buff=0.35)
        gl = T("highly parallel\nmathematical workloads", SZ_LABEL,
               NV_GREEN).next_to(gpu, DOWN, buff=0.35)
        self.play(FadeIn(cl, shift=UP * 0.1), run_time=1.2)
        self.play(FadeIn(gl, shift=UP * 0.1), run_time=1.2)
        self.play(Indicate(cpu, color=BLUE), Indicate(gpu, color=NV_GREEN),
                  run_time=1.2)

        # --- Specialized chips and the future
        self.at("In the future, we may")
        self.play(FadeOut(q), cpu.animate.move_to(LEFT * 4.6 + DOWN * 0.3),
                  gpu.animate.move_to(DOWN * 0.3),
                  FadeOut(ar), cl.animate.next_to(
                      cpu.copy().move_to(LEFT * 4.6 + DOWN * 0.3), DOWN, buff=0.35),
                  gl.animate.next_to(gpu.copy().move_to(DOWN * 0.3), DOWN,
                                     buff=0.35), run_time=1.2)
        acc = block("AI accelerator", 3.4, 2.0, AMBER, SZ_BODY)
        acc.move_to(RIGHT * 4.6 + DOWN * 0.3)
        al = T("specialized AI chips", SZ_LABEL, AMBER).next_to(acc, DOWN,
                                                                buff=0.35)
        self.play(FadeIn(acc, shift=LEFT * 0.4), FadeIn(al), run_time=1.6)
        self.at("CPUs, GPUs, and accelerators")
        links = VGroup(
            DoubleArrow(cpu.get_right() if False else LEFT * 2.9 + DOWN * 0.3,
                        LEFT * 1.7 + DOWN * 0.3, buff=0.0, color=WHITE,
                        stroke_width=3),
            DoubleArrow(RIGHT * 1.7 + DOWN * 0.3, RIGHT * 2.9 + DOWN * 0.3,
                        buff=0.0, color=WHITE, stroke_width=3))
        top = T("each doing what it does best", SZ_HEAD, WHITE, BOLD)
        top.to_edge(UP, buff=0.9)
        self.play(Create(links), Write(top), run_time=1.6)
        flow = VGroup(*[Dot(radius=0.08, color=CYAN) for _ in range(3)])
        path = Line(cpu.get_center(), acc.get_center())
        for i, d in enumerate(flow):
            d.move_to(path.get_start())
        self.add(flow)
        self.play(*[MoveAlongPath(d, path, rate_func=linear, run_time=2.4)
                    for d in flow], lag_ratio=0.0)
        self.play(Circumscribe(VGroup(cpu, gpu, acc), color=CYAN), run_time=1.6)
        self.finish()
