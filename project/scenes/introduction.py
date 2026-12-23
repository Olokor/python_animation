"""Chapter 1 - The AI Revolution (75 s)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.neural_network import starfield, proximity_edges
from components.processor import chip_frame, server_rack


def panel(color=CYAN, w=7.4, h=4.4):
    return RoundedRectangle(corner_radius=0.2, width=w, height=h,
                            stroke_color=color, stroke_width=3,
                            fill_color=BG_PANEL, fill_opacity=1)


def vig_chat(scene):
    fr = panel()
    user = RoundedRectangle(corner_radius=0.15, width=3.6, height=0.7,
                            stroke_width=0, fill_color=BLUE, fill_opacity=0.8)
    user.move_to(fr.get_top() + DOWN * 0.9 + RIGHT * 1.5)
    ut = T("Explain black holes", SZ_LABEL).move_to(user)
    bot = RoundedRectangle(corner_radius=0.15, width=5.8, height=1.5,
                           stroke_width=0, fill_color=NV_GREEN,
                           fill_opacity=0.25)
    bot.move_to(fr.get_center() + DOWN * 0.6 + LEFT * 0.5)
    l1 = T("A black hole is a region of space", SZ_LABEL)
    l2 = T("where gravity is so strong that", SZ_LABEL)
    l3 = T("nothing can escape from it.", SZ_LABEL)
    lines = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    lines.move_to(bot)
    scene.play(FadeIn(fr, scale=0.9), run_time=0.6)
    scene.play(FadeIn(user, shift=LEFT * 0.3), Write(ut), run_time=0.8)
    scene.play(FadeIn(bot), run_time=0.4)
    scene.play(Write(l1), Write(l2), Write(l3), run_time=2.2, lag_ratio=0.5)
    return VGroup(fr, user, ut, bot, lines)


def vig_image(scene):
    fr = panel(BLUE)
    prompt = T("prompt: a castle above the clouds", SZ_LABEL, CYAN)
    prompt.move_to(fr.get_top() + DOWN * 0.45)
    canvas = Rectangle(width=5.6, height=3.0, stroke_color=WHITE,
                       stroke_width=2, fill_color="#10233F", fill_opacity=1)
    canvas.move_to(fr.get_center() + DOWN * 0.3)
    sun = Circle(radius=0.45, stroke_width=0, fill_color=AMBER,
                 fill_opacity=0.9).move_to(canvas.get_center() + UP * 0.6 + RIGHT * 1.6)
    hills = VGroup(
        Polygon([-2.8, -1.5, 0], [-1.2, 0.2, 0], [0.4, -1.5, 0],
                stroke_width=0, fill_color="#1E6B52", fill_opacity=1),
        Polygon([-0.8, -1.5, 0], [1.0, 0.5, 0], [2.8, -1.5, 0],
                stroke_width=0, fill_color="#2E8B57", fill_opacity=1),
    ).move_to(canvas.get_bottom() + UP * 0.8)
    castle = VGroup(
        Rectangle(width=0.9, height=0.7, stroke_width=0, fill_color=WHITE,
                  fill_opacity=0.9),
        Triangle(stroke_width=0, fill_color=RED, fill_opacity=0.9).scale(0.28),
    ).arrange(UP, buff=0).move_to(canvas.get_center() + LEFT * 0.6 + DOWN * 0.1)
    scene.play(FadeIn(fr, scale=0.9), Write(prompt), run_time=0.8)
    scene.play(FadeIn(canvas), run_time=0.4)
    noise = VGroup(*[Square(side_length=0.35, stroke_width=0,
                            fill_color=random_bright_color(),
                            fill_opacity=0.35)
                     for _ in range(48)]).arrange_in_grid(6, 8, buff=0.0)
    noise.move_to(canvas)
    scene.play(FadeIn(noise), run_time=0.5)
    scene.play(FadeOut(noise), FadeIn(sun), FadeIn(hills), run_time=1.2)
    scene.play(FadeIn(castle, shift=UP * 0.2), run_time=0.8)
    return VGroup(fr, prompt, canvas, sun, hills, castle)


def vig_car(scene):
    fr = panel(NV_GREEN)
    road = Polygon([-1.6, -2.0, 0], [1.6, -2.0, 0], [0.4, 1.9, 0], [-0.4, 1.9, 0],
                   stroke_width=0, fill_color="#1B2430", fill_opacity=1)
    road.move_to(fr.get_center())
    dash = DashedLine(road.get_bottom() + UP * 0.2, road.get_top() + DOWN * 0.2,
                      stroke_color=AMBER, stroke_width=3)
    me = RoundedRectangle(corner_radius=0.1, width=0.7, height=1.1,
                          stroke_width=0, fill_color=CYAN, fill_opacity=0.9)
    me.move_to(road.get_bottom() + UP * 0.9)
    other = RoundedRectangle(corner_radius=0.08, width=0.5, height=0.8,
                             stroke_width=0, fill_color=GREY, fill_opacity=0.9)
    other.move_to(road.get_center() + UP * 0.9 + RIGHT * 0.1)
    person = Dot(radius=0.12, color=WHITE).move_to(
        fr.get_center() + RIGHT * 2.4 + DOWN * 0.3)
    box1 = SurroundingRectangle(other, color=NV_GREEN, buff=0.1)
    box2 = SurroundingRectangle(person, color=AMBER, buff=0.12)
    lab1 = T("car", SZ_SMALL, NV_GREEN).next_to(box1, UP, buff=0.05)
    lab2 = T("person", SZ_SMALL, AMBER).next_to(box2, UP, buff=0.05)
    scene.play(FadeIn(fr, scale=0.9), FadeIn(road), Create(dash), run_time=0.8)
    scene.play(FadeIn(me), FadeIn(other), FadeIn(person), run_time=0.5)
    arcs = VGroup(*[Arc(radius=0.9 + 0.5 * i, start_angle=PI / 3,
                        angle=PI / 3, stroke_color=CYAN, stroke_width=3)
                    .move_arc_center_to(me.get_top()) for i in range(3)])
    scene.play(LaggedStart(*[ShowPassingFlash(a, time_width=0.8) for a in arcs],
                           lag_ratio=0.3), run_time=1.4)
    scene.play(Create(box1), Create(box2), FadeIn(lab1), FadeIn(lab2),
               run_time=0.8)
    return VGroup(fr, road, dash, me, other, person, box1, box2, lab1, lab2)


def vig_medical(scene):
    fr = panel(CYAN)
    scan = RoundedRectangle(corner_radius=0.1, width=3.8, height=3.6,
                            stroke_color=GREY, stroke_width=2,
                            fill_color="#0A0A0A", fill_opacity=1)
    scan.move_to(fr.get_center())
    lung_l = Ellipse(width=1.2, height=2.2, stroke_width=0,
                     fill_color=WHITE, fill_opacity=0.22).move_to(
        scan.get_center() + LEFT * 0.8)
    lung_r = lung_l.copy().move_to(scan.get_center() + RIGHT * 0.8)
    spine = Line(scan.get_top() + DOWN * 0.3, scan.get_bottom() + UP * 0.3,
                 stroke_color=WHITE, stroke_width=4, stroke_opacity=0.4)
    spot = Circle(radius=0.28, stroke_color=AMBER, stroke_width=3).move_to(
        lung_r.get_center() + UP * 0.4)
    lab = T("flagged for review", SZ_LABEL, AMBER).next_to(scan, RIGHT, buff=0.1)
    lab.move_to(fr.get_bottom() + UP * 0.35)
    sweep = Line(scan.get_left(), scan.get_right(), stroke_color=NV_GREEN,
                 stroke_width=4).move_to(scan.get_top())
    scene.play(FadeIn(fr, scale=0.9), FadeIn(scan), run_time=0.7)
    scene.play(FadeIn(lung_l), FadeIn(lung_r), Create(spine), run_time=0.6)
    scene.play(sweep.animate.move_to(scan.get_bottom()), run_time=1.4,
               rate_func=linear)
    scene.play(FadeOut(sweep), Create(spot), Write(lab), run_time=0.9)
    return VGroup(fr, scan, lung_l, lung_r, spine, spot, lab)


def vig_datacentre(scene):
    racks = VGroup(*[server_rack(units=9, w=0.9, h=0.3,
                                 color=CYAN if i % 2 else BLUE)
                     for i in range(7)]).arrange(RIGHT, buff=0.3)
    racks.scale_to_fit_width(11.5).move_to(ORIGIN)
    floor = Line(LEFT * 6.5, RIGHT * 6.5, stroke_color=GREY, stroke_width=2)
    floor.next_to(racks, DOWN, buff=0.05)
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.4) for r in racks],
                           lag_ratio=0.12), Create(floor), run_time=1.6)
    leds = VGroup(*[row[1] for r in racks for row in r[1]])
    scene.play(LaggedStart(*[Indicate(l, color=NV_GREEN, scale_factor=2.0)
                             for l in leds[::3]], lag_ratio=0.05),
               run_time=1.6)
    return VGroup(racks, floor)


class Ch01Intro(ChapterScene):
    KEY = "ch01"

    def construct(self):
        # ---- Spark, expansion into a neural cloud (0 - 9 s)
        spark = Dot(radius=0.06, color=WHITE)
        halo = VGroup(*[Circle(radius=0.15 * (i + 1), stroke_width=0,
                               fill_color=CYAN, fill_opacity=0.12 / (i + 1))
                        for i in range(4)])
        self.wait(0.8)
        self.play(FadeIn(spark, scale=3), FadeIn(halo), run_time=1.0)
        self.play(halo.animate.scale(1.4), run_time=0.6)
        net = starfield(n=230)
        targets = [d.get_center() for d in net]
        for d in net:
            d.move_to(ORIGIN)
        self.add(net)
        self.play(FadeOut(halo), FadeOut(spark),
                  *[d.animate.move_to(p) for d, p in zip(net, targets)],
                  run_time=2.6, rate_func=rush_from)
        edges = proximity_edges(net)
        self.play(Create(edges, lag_ratio=0.02), run_time=1.6)
        q1 = T("How did a company famous for making graphics cards", 34, WHITE,
               BOLD)
        q2 = T("end up powering the AI revolution?", 34, NV_GREEN, BOLD)
        q = VGroup(q1, q2).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.7)
        back = BackgroundRectangle(q, color=BG, fill_opacity=0.8, buff=0.25)
        self.play(net.animate.set_opacity(0.45), edges.animate.set_opacity(0.3),
                  FadeIn(back), Write(q), run_time=2.0)
        self.cue(1)
        self.play(FadeOut(q), FadeOut(back), FadeOut(net), FadeOut(edges),
                  run_time=0.7)
        think = T("THINK ABOUT WHAT AI DOES FOR US TODAY", SZ_HEAD, WHITE, BOLD)
        self.play(Write(think), run_time=1.8)

        # ---- Five AI moments (cues 2 to 6)
        vignettes = [(2, vig_chat, "CHATBOTS"), (3, vig_image, "IMAGE GENERATION"),
                     (4, vig_car, "SELF-DRIVING"), (5, vig_medical, "MEDICAL IMAGING"),
                     (6, vig_datacentre, "DATA CENTRES")]
        prev = think
        for idx, fn, name in vignettes:
            self.cue(idx, -0.2)
            self.play(FadeOut(prev), run_time=0.5)
            tag = T(name, SZ_LABEL, NV_GREEN, BOLD).to_edge(UP, buff=0.5)
            self.play(FadeIn(tag), run_time=0.3)
            grp = fn(self)
            prev = VGroup(grp, tag)

        # ---- ALL OF THIS REQUIRES COMPUTING POWER (cue 7)
        self.cue(7, -0.3)
        self.play(FadeOut(prev), run_time=0.5)
        big1 = T("ALL OF THIS REQUIRES", 54, WHITE, BOLD)
        big2 = T("COMPUTING POWER.", 64, CYAN, BOLD)
        big = VGroup(big1, big2).arrange(DOWN, buff=0.25)
        g = glow(big2, CYAN, 2, 3)
        self.play(Write(big1), run_time=1.0)
        self.play(Write(big2), FadeIn(g), run_time=1.2)
        self.play(big.animate.shift(UP * 1.5).scale(0.7), FadeOut(g), run_time=0.7)

        # ---- Counter of operations (cue 8)
        self.cue(8, -0.2)
        ctr = DecimalNumber(0, num_decimal_places=0, group_with_commas=True,
                            font_size=84, color=NV_GREEN)
        unit = T("mathematical operations", SZ_BODY, GREY)
        cg = VGroup(ctr, unit).arrange(DOWN, buff=0.3).shift(DOWN * 0.6)
        self.play(FadeIn(cg), run_time=0.4)
        tr = ValueTracker(0)
        ctr.add_updater(lambda m: m.set_value(tr.get_value()))
        self.play(tr.animate.set_value(1_000_000_000_000), run_time=6.0,
                  rate_func=rush_into)
        ctr.clear_updaters()
        self.play(Indicate(ctr, color=CYAN, scale_factor=1.12), run_time=0.8)

        # ---- The question (cues 9, 10)
        self.cue(9, -0.2)
        self.play(FadeOut(cg), FadeOut(big), run_time=0.6)
        ql = T("THE QUESTION", SZ_LABEL, NV_GREEN, BOLD).move_to(UP * 1.9)
        qm = T("?", 150, CYAN, BOLD).move_to(DOWN * 0.1)
        self.play(FadeIn(ql), Write(qm), run_time=1.4)
        self.play(Indicate(qm, color=NV_GREEN, scale_factor=1.15), run_time=1.2)
        w1 = T("Why do AI companies need GPUs,", 44, WHITE, BOLD)
        w2 = T("not just traditional CPUs?", 44, NV_GREEN, BOLD)
        wq = VGroup(w1, w2).arrange(DOWN, buff=0.2)
        self.cue(10, -0.2)
        self.play(FadeOut(qm), FadeOut(ql), run_time=0.5)
        self.play(Write(w1), Write(w2), run_time=2.2, lag_ratio=0.4)

        # ---- Dramatic CPU versus GPU transition (cue 11)
        self.cue(11, -0.2)
        self.play(FadeOut(wq), run_time=0.5)
        cpu = chip_frame(3.2, 2.4, BLUE, "CPU")
        gpu = chip_frame(3.2, 2.4, NV_GREEN, "GPU")
        cpu.move_to(LEFT * 9)
        gpu.move_to(RIGHT * 9)
        vs = T("VS", 56, WHITE, BOLD)
        self.add(cpu, gpu)
        self.play(cpu.animate.move_to(LEFT * 3.2), gpu.animate.move_to(RIGHT * 3.2),
                  run_time=1.4, rate_func=rush_from)
        self.play(FadeIn(vs, scale=2.0), run_time=0.5)
        self.play(Circumscribe(cpu, color=BLUE), Circumscribe(gpu, color=NV_GREEN),
                  run_time=1.2)
        self.finish()
