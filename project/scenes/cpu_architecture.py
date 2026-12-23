"""Chapter 2 - Understanding the CPU (105 s)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.processor import cpu_die, core_detail, block


def worker(color, shape):
    head = Circle(radius=0.25, stroke_width=0, fill_color=WHITE,
                  fill_opacity=0.9)
    body = RoundedRectangle(corner_radius=0.15, width=0.9, height=0.9,
                            stroke_width=0, fill_color=color, fill_opacity=0.9)
    body.next_to(head, DOWN, buff=0.05)
    tool = shape.set_stroke(color, 3).set_fill(color, 0.35).scale(0.28)
    tool.next_to(head, UP, buff=0.2)
    return VGroup(tool, head, body)


class Ch02CPU(ChapterScene):
    KEY = "ch02"

    def construct(self):
        # --- CPU die appears
        self.at("Let us begin")
        bar = title_bar("THE CPU", BLUE)
        die = cpu_die(4)
        tag = T("Central Processing Unit", SZ_BODY, CYAN)
        tag.next_to(die, DOWN, buff=0.35)
        die.shift(UP * 0.1)
        tag.next_to(die, DOWN, buff=0.35)
        self.play(FadeIn(bar, shift=DOWN * 0.2), FadeIn(die, scale=0.8),
                  run_time=1.4)
        self.play(Write(tag), run_time=1.0)
        self.at("The CPU is the general-purpose")
        self.play(Indicate(die[0][3], color=CYAN, scale_factor=1.05),
                  run_time=1.2)
        self.at("It runs your apps")
        cores = die[1]
        self.play(LaggedStart(*[Indicate(c, color=NV_GREEN) for c in cores],
                              lag_ratio=0.25), run_time=2.0)

        # --- Zoom into one core
        self.at("Inside a CPU core")
        det, parts = core_detail()
        det.move_to(ORIGIN + DOWN * 0.2)
        self.play(FadeOut(tag), FadeOut(die[0]), FadeOut(die[2]),
                  ReplacementTransform(cores[0], det[0]),
                  FadeOut(cores[1:]), run_time=1.2)
        self.play(FadeIn(det[1]), run_time=0.8)
        caption = None
        notes = [("The control unit reads each instruction and directs the work.",
                  "Control Unit", "Reads and directs instructions", CYAN),
                 ("The Arithmetic Logic Unit", "ALU", "Does the maths and logic", NV_GREEN),
                 ("Registers are tiny", "Registers", "Tiny, ultra-fast storage", AMBER),
                 ("And the cache", "L1 Cache", "Keeps hot data close", BLUE)]
        keys = ["cu", "alu", "reg", "l1"]
        for (prefix, name, desc, col), k in zip(notes, keys):
            self.at(prefix)
            new_cap = T("%s: %s" % (name, desc), SZ_BODY, col)
            new_cap.next_to(det, DOWN, buff=0.4)
            anims = [Circumscribe(parts[k], color=col, run_time=1.2)]
            if caption is None:
                anims.append(FadeIn(new_cap, shift=UP * 0.2))
            else:
                anims.append(ReplacementTransform(caption, new_cap))
            self.play(*anims)
            caption = new_cap

        # --- Analogy: small team of skilled workers
        self.at("A CPU is like a small team")
        self.play(FadeOut(det), FadeOut(caption), FadeOut(bar), run_time=0.8)
        bar2 = title_bar("A SMALL TEAM OF SKILLED WORKERS", BLUE)
        shapes = [Square(), Triangle(), Star(n=5), Circle()]
        cols = [CYAN, NV_GREEN, AMBER, BLUE]
        team = VGroup(*[worker(c, s) for c, s in zip(cols, shapes)])
        team.arrange(RIGHT, buff=1.9).shift(DOWN * 0.2)
        self.play(FadeIn(bar2), LaggedStart(*[FadeIn(w, shift=UP * 0.3)
                                              for w in team], lag_ratio=0.25),
                  run_time=2.0)
        self.at("Each worker")
        skills = ["Spreadsheets", "Web pages", "Video", "Game logic"]
        sl = VGroup(*[T(s, SZ_LABEL, c).next_to(w, DOWN, buff=0.25)
                      for s, c, w in zip(skills, cols, team)])
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.1) for s in sl],
                              lag_ratio=0.2), run_time=1.6)

        # --- Sequential chain
        self.at("Give a CPU a chain")
        self.play(FadeOut(team), FadeOut(sl), FadeOut(bar2), run_time=0.7)
        bar3 = title_bar("TASKS IN SEQUENCE", BLUE)
        boxes = VGroup(*[block("Task %d" % (i + 1), 2.2, 1.0, BLUE, SZ_BODY)
                         for i in range(4)]).arrange(RIGHT, buff=0.9)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(),
                                buff=0.08, color=CYAN, stroke_width=4,
                                max_tip_length_to_length_ratio=0.5)
                          for i in range(3)])
        boxes.shift(DOWN * 0.2)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(),
                                buff=0.08, color=CYAN, stroke_width=4,
                                max_tip_length_to_length_ratio=0.5)
                          for i in range(3)])
        token = Dot(radius=0.18, color=NV_GREEN).move_to(
            boxes[0].get_center() + UP * 1.1)
        self.play(FadeIn(bar3), LaggedStart(*[FadeIn(b) for b in boxes],
                                            lag_ratio=0.2),
                  Create(arrows), FadeIn(token), run_time=1.6)
        for i in range(4):
            self.play(token.animate.move_to(boxes[i].get_center() + UP * 1.1),
                      run_time=0.5)
            self.play(boxes[i][0].animate.set_fill(NV_GREEN, 0.6), run_time=0.5)
        done = T("Fast and efficient, step by step", SZ_BODY, WHITE)
        done.next_to(boxes, DOWN, buff=0.9)
        self.play(FadeIn(done, shift=UP * 0.2), run_time=0.8)

        # --- Myth
        self.at("Now, a common myth")
        self.play(FadeOut(boxes), FadeOut(arrows), FadeOut(token),
                  FadeOut(done), FadeOut(bar3), run_time=0.7)
        myth = T('MYTH: "A CPU does one thing at a time"', SZ_HEAD, AMBER, BOLD)
        self.play(Write(myth), run_time=1.5)
        self.at("That is not true")
        x = Cross(myth, stroke_color=RED, stroke_width=8)
        self.play(Create(x), run_time=0.6)
        self.play(Indicate(myth, color=RED), run_time=0.6)

        # --- Multicore
        self.at("Modern CPUs have multiple cores")
        self.play(FadeOut(myth), FadeOut(x), run_time=0.6)
        bar4 = title_bar("MULTICORE: WORK IN PARALLEL", BLUE)
        cs = VGroup(*[block("Core %d" % (i + 1), 2.3, 1.5, NV_GREEN, SZ_BODY)
                      for i in range(4)]).arrange(RIGHT, buff=0.45)
        cs.shift(DOWN * 1.2)
        self.play(FadeIn(bar4), LaggedStart(*[FadeIn(c, shift=UP * 0.2)
                                              for c in cs], lag_ratio=0.15),
                  run_time=1.4)
        toks = VGroup(*[Dot(radius=0.14, color=CYAN).move_to(
            c.get_center() + UP * 0.1) for c in cs])
        self.play(FadeIn(toks), run_time=0.4)
        self.play(*[Rotate(t, angle=TAU, about_point=c.get_center(),
                           rate_func=linear)
                    for t, c in zip(toks, cs)], run_time=2.0)
        self.at("A workload can be divided")
        self.play(FadeOut(toks), run_time=0.3)
        big = block("ONE BIG WORKLOAD", 10.0, 0.9, AMBER, SZ_BODY)
        big.move_to(UP * 1.7)
        self.play(FadeIn(big, shift=DOWN * 0.2), run_time=0.8)
        pieces = VGroup(*[block("1/4", 2.0, 0.8, AMBER, SZ_BODY)
                          for _ in range(4)])
        for p, c in zip(pieces, cs):
            p.move_to(big.get_center())
        self.add(pieces)
        self.play(FadeOut(big[1]), run_time=0.2)
        self.play(*[p.animate.next_to(c, UP, buff=0.5)
                    for p, c in zip(pieces, cs)], FadeOut(big[0]),
                  run_time=1.4)
        self.play(*[c[0].animate.set_fill(NV_GREEN, 0.55) for c in cs],
                  run_time=1.0)

        # --- Performance is more than clock speed and cores
        self.at("CPU performance is not simply")
        self.play(FadeOut(cs), FadeOut(pieces), FadeOut(bar4), run_time=0.7)
        bar5 = title_bar("WHAT DETERMINES CPU PERFORMANCE?", BLUE)
        centre = T("PERFORMANCE", SZ_HEAD, WHITE, BOLD)
        ring = Circle(radius=1.25, stroke_color=CYAN, stroke_width=3)
        hub = VGroup(ring, centre.scale_to_fit_width(2.0)).shift(DOWN * 0.3)
        names = ["Clock speed", "Core count", "Cache size", "Memory access",
                 "Software"]
        ang = [PI / 2 + i * TAU / 5 for i in range(5)]
        chips = VGroup()
        for n, a in zip(names, ang):
            c = block(n, 2.6, 0.7, CYAN, SZ_LABEL)
            c.move_to(hub.get_center() + np.array([3.8 * np.cos(a),
                                                   2.2 * np.sin(a), 0]))
            chips.add(c)
        links = VGroup(*[Line(hub.get_center(), c.get_center(), stroke_width=2,
                              stroke_color=GREY, stroke_opacity=0.6)
                         for c in chips])
        self.play(FadeIn(bar5), FadeIn(hub), Create(links), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in chips],
                              lag_ratio=0.25), run_time=1.6)
        self.at("Cache size, memory access")
        self.play(Indicate(chips[2], color=AMBER), Indicate(chips[3], color=AMBER),
                  Indicate(chips[4], color=AMBER), run_time=1.6)
        self.finish()
