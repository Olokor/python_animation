"""Chapter 4 - CPU vs GPU: the mathematical proof (135 s)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.matrix_visualizer import matrix_grid, cell_of
from components.processor import block

A_VALS = [[1, 2], [3, 4]]
B_VALS = [[5, 6], [7, 8]]
C_VALS = [[19, 22], [43, 50]]
ROW_COL = [(0, 0), (0, 1), (1, 0), (1, 1)]
UNIT_COLS = [CYAN, NV_GREEN, AMBER, BLUE]


def eq_text(r, c, size=SZ_LABEL):
    a = A_VALS[r]
    b = [B_VALS[0][c], B_VALS[1][c]]
    prod = [a[0] * b[0], a[1] * b[1]]
    s = "C[%d,%d] = (%d x %d) + (%d x %d) = %d + %d = %d" % (
        r, c, a[0], b[0], a[1], b[1], prod[0], prod[1], C_VALS[r][c])
    return T(s, size, WHITE, mono=True)


class Ch04Matrix(ChapterScene):
    KEY = "ch04"

    def construct(self):
        # --- Meet the matrix
        self.at("Meet the matrix")
        bar = title_bar("MATRIX MULTIPLICATION", CYAN)
        self.play(FadeIn(bar, shift=DOWN * 0.2), run_time=1.0)
        grid = VGroup(*[Square(0.9, stroke_color=CYAN, stroke_width=2,
                               fill_color=CYAN, fill_opacity=0.12)
                        for _ in range(12)]).arrange_in_grid(3, 4, buff=0.08)
        grid.shift(DOWN * 0.3)
        rows = T("rows", SZ_BODY, NV_GREEN).next_to(grid, LEFT, buff=0.5)
        cols = T("columns", SZ_BODY, AMBER).next_to(grid, UP, buff=0.35)
        self.play(LaggedStart(*[FadeIn(s) for s in grid], lag_ratio=0.06),
                  run_time=1.6)
        self.at("A matrix is just a grid")
        self.play(Write(rows), Write(cols), run_time=1.0)
        self.play(LaggedStart(*[Indicate(grid[i], color=NV_GREEN)
                                for i in range(4)], lag_ratio=0.15),
                  run_time=1.6)

        # --- A and B
        self.at("Here is matrix A")
        self.play(FadeOut(grid), FadeOut(rows), FadeOut(cols), run_time=0.6)
        A = matrix_grid(A_VALS, color=CYAN, size=40, cell=0.9)
        B = matrix_grid(B_VALS, color=NV_GREEN, size=40, cell=0.9)
        C = matrix_grid([["?", "?"], ["?", "?"]], color=AMBER, size=40, cell=0.9)
        times = MathTex(r"\times", color=WHITE).scale(1.1)
        equals = MathTex(r"=", color=WHITE).scale(1.1)
        A.move_to(LEFT * 4.6 + UP * 1.2)
        times.move_to(LEFT * 3.0 + UP * 1.2)
        B.move_to(LEFT * 1.4 + UP * 1.2)
        equals.move_to(RIGHT * 0.3 + UP * 1.2)
        C.move_to(RIGHT * 2.0 + UP * 1.2)
        la = T("A", SZ_BODY, CYAN, BOLD).next_to(A, UP, buff=0.2)
        lb = T("B", SZ_BODY, NV_GREEN, BOLD).next_to(B, UP, buff=0.2)
        lc = T("C", SZ_BODY, AMBER, BOLD).next_to(C, UP, buff=0.2)
        self.play(FadeIn(A, shift=RIGHT * 0.3), Write(la), run_time=1.2)
        self.at("And here is matrix B")
        self.play(FadeIn(times), FadeIn(B, shift=RIGHT * 0.3), Write(lb),
                  run_time=1.2)
        self.at("Multiplying them gives")
        formula = MathTex(r"C = A \times B", color=WHITE).scale(1.1)
        formula.to_edge(RIGHT, buff=0.7).shift(UP * 1.5)
        self.play(FadeIn(equals), FadeIn(C), Write(lc), run_time=1.2)
        formula.next_to(C, RIGHT, buff=0.6)
        if formula.get_right()[0] > 6.6:
            formula.scale_to_fit_width(6.6 - formula.get_left()[0])
        self.play(Write(formula), run_time=1.2)

        # --- Build C[0,0]
        self.at("Let us build the top-left")
        frame_r = SurroundingRectangle(VGroup(cell_of(A, 0, 0), cell_of(A, 0, 1)),
                                       color=AMBER, buff=0.12)
        frame_c = SurroundingRectangle(VGroup(cell_of(B, 0, 0), cell_of(B, 1, 0)),
                                       color=AMBER, buff=0.12)
        self.play(Create(frame_r), Create(frame_c), run_time=1.2)
        self.at("Take the first row")
        e1 = T("row 1 of A  with  column 1 of B", SZ_BODY, AMBER)
        e1.move_to(DOWN * 0.3)
        self.play(FadeIn(e1, shift=UP * 0.2), run_time=0.8)
        self.at("Multiply one by five")
        calc = MathTex(r"(1 \times 5) + (2 \times 7)", color=WHITE).scale(1.3)
        calc.move_to(DOWN * 1.3)
        self.play(FadeOut(e1), Write(calc), run_time=1.6)
        self.play(Indicate(cell_of(A, 0, 0), color=AMBER),
                  Indicate(cell_of(B, 0, 0), color=AMBER), run_time=1.0)
        self.play(Indicate(cell_of(A, 0, 1), color=AMBER),
                  Indicate(cell_of(B, 1, 0), color=AMBER), run_time=1.0)
        self.at("Five plus fourteen")
        calc2 = MathTex(r"= 5 + 14 = 19", color=NV_GREEN).scale(1.3)
        calc2.next_to(calc, DOWN, buff=0.3)
        self.play(Write(calc2), run_time=1.2)
        new_c = T("19", 40, AMBER)
        new_c.move_to(cell_of(C, 0, 0))
        self.play(ReplacementTransform(cell_of(C, 0, 0), new_c),
                  FadeOut(frame_r), FadeOut(frame_c), run_time=1.0)
        C[1][0] = new_c

        # --- Four calculations in parallel on a GPU
        self.at("Now look at the other three")
        self.play(FadeOut(calc), FadeOut(calc2), run_time=0.6)
        units = VGroup()
        for i, (r, c) in enumerate(ROW_COL):
            eq = eq_text(r, c, 22)
            box = RoundedRectangle(corner_radius=0.1, width=eq.width + 0.5,
                                   height=0.6, stroke_color=UNIT_COLS[i],
                                   stroke_width=2, fill_color=UNIT_COLS[i],
                                   fill_opacity=0.12)
            eq.move_to(box)
            tag = T("unit %d" % (i + 1), SZ_SMALL, UNIT_COLS[i], BOLD)
            tag.next_to(box, LEFT, buff=0.15)
            units.add(VGroup(box, eq, tag))
        units.arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(DOWN * 1.9)
        units.shift(RIGHT * 0.5)
        self.play(LaggedStart(*[FadeIn(u, shift=RIGHT * 0.3) for u in units],
                              lag_ratio=0.2), run_time=1.6)
        self.at("Each one is its own")
        self.play(*[Indicate(u[0], color=UNIT_COLS[i])
                    for i, u in enumerate(units)], run_time=1.4)
        self.at("And none of them needs")
        nw = T("No waiting: each result is independent", SZ_BODY, WHITE, BOLD)
        nw.to_edge(DOWN, buff=0.2)
        self.play(FadeIn(nw, shift=UP * 0.2), run_time=0.8)
        self.at("A GPU can hand each")
        c_new = matrix_grid(C_VALS, color=AMBER, size=40, cell=0.9)
        c_new.move_to(C)
        self.play(FadeOut(nw), run_time=0.4)
        self.play(*[Flash(units[i][0].get_right(), color=UNIT_COLS[i],
                          line_length=0.2, flash_radius=0.4)
                    for i in range(4)], run_time=0.8)
        self.play(ReplacementTransform(C, c_new), run_time=1.4)
        C = c_new
        self.play(Indicate(C, color=AMBER, scale_factor=1.1), run_time=1.0)

        # --- Compare timelines: CPU vs GPU
        self.at("A CPU can still do this")
        self.play(FadeOut(units), FadeOut(A), FadeOut(B), FadeOut(C),
                  FadeOut(times), FadeOut(equals), FadeOut(la), FadeOut(lb),
                  FadeOut(lc), FadeOut(formula), run_time=0.8)
        lane_w = 1.8
        cpu_lab = T("CPU: few units, one after another", SZ_LABEL, BLUE)
        gpu_lab = T("GPU: many units, side by side", SZ_LABEL, NV_GREEN)
        cpu_lab.move_to(UP * 1.9 + LEFT * 3.0)
        gpu_lab.move_to(DOWN * 0.5 + LEFT * 3.2)
        cpu_bars = VGroup(*[Rectangle(width=lane_w, height=0.55,
                                      stroke_width=0, fill_color=BLUE,
                                      fill_opacity=0.9) for _ in range(4)])
        cpu_bars.arrange(RIGHT, buff=0.05).next_to(cpu_lab, DOWN, buff=0.35,
                                                   aligned_edge=LEFT)
        gpu_bars = VGroup(*[Rectangle(width=lane_w, height=0.4,
                                      stroke_width=0, fill_color=UNIT_COLS[i],
                                      fill_opacity=0.9) for i in range(4)])
        gpu_bars.arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(
            gpu_lab, DOWN, buff=0.35, aligned_edge=LEFT)
        axis = Line(cpu_bars.get_left() + DOWN * 3.9,
                    cpu_bars.get_left() + DOWN * 3.9 + RIGHT * 8.0,
                    stroke_color=GREY, stroke_width=2)
        tl = T("time", SZ_SMALL, GREY).next_to(axis, RIGHT, buff=0.15)
        self.play(Write(cpu_lab), Write(gpu_lab), run_time=1.2)
        self.play(*[GrowFromEdge(b, LEFT) for b in gpu_bars], run_time=1.2)
        self.play(LaggedStart(*[GrowFromEdge(b, LEFT) for b in cpu_bars],
                              lag_ratio=1.0), run_time=4.0)
        small = T("Simplified picture: real timing depends on the hardware",
                  SZ_SMALL, GREY).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(small), run_time=0.6)

        # --- Scale up
        self.at("Now scale this up")
        self.play(FadeOut(cpu_bars), FadeOut(gpu_bars), FadeOut(cpu_lab),
                  FadeOut(gpu_lab), FadeOut(small), run_time=0.7)
        tiny = matrix_grid(A_VALS, color=CYAN, size=36, cell=0.8)
        tiny.move_to(LEFT * 3.5 + UP * 0.2)
        big = VGroup(*[Square(0.18, stroke_width=0.5, stroke_color=CYAN,
                              fill_color=CYAN, fill_opacity=0.35)
                       for _ in range(18 * 18)]).arrange_in_grid(18, 18,
                                                                 buff=0.02)
        big.move_to(RIGHT * 3.0 + UP * 0.2)
        self.play(FadeIn(tiny), run_time=0.8)
        self.at("A neural network does not")
        self.play(LaggedStart(*[FadeIn(s) for s in big], lag_ratio=0.003),
                  run_time=2.0)
        self.at("It multiplies grids")
        l1 = T("1,000 x 1,000 matrices:", SZ_BODY, WHITE).to_edge(DOWN, buff=1.3)
        l2 = T("about 1 billion multiply-adds", SZ_HEAD, NV_GREEN, BOLD)
        l2.next_to(l1, DOWN, buff=0.2)
        self.play(Write(l1), Write(l2), run_time=2.0)
        layers = VGroup(*[Square(1.4, stroke_color=AMBER, stroke_width=2,
                                 fill_color=AMBER, fill_opacity=0.12)
                          for _ in range(3)])
        for i, s in enumerate(layers):
            s.move_to(tiny.get_center() + np.array([0.0, 0.0, 0.0]))
        self.play(FadeOut(tiny), run_time=0.4)
        tensor = layers.copy()
        for i, s in enumerate(tensor):
            s.move_to(LEFT * 3.5 + UP * 0.2 + np.array([0.3 * i, 0.3 * i, 0]))
        tens_lab = T("tensor: a matrix with extra dimensions", SZ_LABEL, AMBER)
        tens_lab.next_to(tensor, DOWN, buff=0.7)
        self.play(FadeIn(tensor, lag_ratio=0.3), Write(tens_lab), run_time=1.6)
        self.at("That is why matrix multiplication")
        key = T("MATRIX MATHS = THE HEART OF DEEP LEARNING", SZ_BODY, CYAN, BOLD)
        key.to_edge(UP, buff=1.4)
        self.play(Write(key), run_time=1.8)

        # --- Accuracy caveats
        self.at("Again, let us stay accurate")
        self.play(FadeOut(big), FadeOut(tensor), FadeOut(tens_lab), FadeOut(l1),
                  FadeOut(l2), FadeOut(key), run_time=0.7)
        acc = T("BE ACCURATE", SZ_HEAD, AMBER, BOLD).move_to(UP * 1.8)
        self.play(Write(acc), run_time=0.8)
        self.at("We are not saying")
        claim = T("Not a whole matrix multiplication in one step", SZ_BODY, WHITE)
        claim.next_to(acc, DOWN, buff=0.5)
        self.play(FadeIn(claim, shift=UP * 0.2), run_time=0.8)
        self.at("Real performance depends")
        factors = ["Matrix dimensions", "Memory bandwidth", "Precision",
                   "Hardware architecture", "Software optimization",
                   "Data transfer overhead"]
        chips = VGroup(*[block(f, 3.7, 0.8, AMBER, SZ_LABEL) for f in factors])
        chips.arrange_in_grid(2, 3, buff=0.35).shift(DOWN * 1.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips],
                              lag_ratio=0.6), run_time=4.0)

        # --- Tensor cores
        self.at("Because this maths is so central")
        self.play(FadeOut(chips), FadeOut(claim), FadeOut(acc), FadeOut(bar),
                  run_time=0.7)
        bar2 = title_bar("TENSOR CORES", NV_GREEN)
        self.play(FadeIn(bar2), run_time=0.6)
        core = RoundedRectangle(corner_radius=0.15, width=4.4, height=3.4,
                                stroke_color=NV_GREEN, stroke_width=3,
                                fill_color=BG_PANEL, fill_opacity=1)
        core.shift(DOWN * 0.3)
        cells = VGroup(*[Square(0.35, stroke_width=1, stroke_color=NV_GREEN,
                                fill_color=NV_GREEN, fill_opacity=0.3)
                         for _ in range(16)]).arrange_in_grid(4, 4, buff=0.08)
        cells.move_to(core.get_center() + UP * 0.3)
        tc = T("Tensor Core", SZ_LABEL, NV_GREEN, BOLD).next_to(core, UP, buff=0.2)
        self.play(FadeIn(core, scale=0.9), FadeIn(cells), Write(tc), run_time=1.6)
        self.at("A Tensor Core is built")
        mad = MathTex(r"D = A \times B + C", color=WHITE).scale(1.0)
        mad.move_to(core.get_bottom() + UP * 0.5)
        self.play(Write(mad), run_time=1.2)
        self.play(LaggedStart(*[Indicate(c, color=CYAN, scale_factor=1.3)
                                for c in cells], lag_ratio=0.05), run_time=2.4)
        cap = T("A block of multiply-and-add work per hardware step", SZ_LABEL,
                WHITE).next_to(core, DOWN, buff=0.3)
        self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.8)

        # --- Perfect match
        self.at("So the match is almost perfect")
        self.play(FadeOut(core), FadeOut(cells), FadeOut(tc), FadeOut(mad),
                  FadeOut(cap), FadeOut(bar2), run_time=0.7)
        def card(txt, col):
            r = RoundedRectangle(corner_radius=0.12, width=5.4, height=2.0,
                                 stroke_color=col, stroke_width=2,
                                 fill_color=col, fill_opacity=0.15)
            t = T(txt, SZ_BODY, WHITE, BOLD).move_to(r)
            return VGroup(r, t)
        left = card("AI needs huge amounts\nof matrix maths", CYAN)
        right = card("GPUs run huge amounts of\nsimilar maths in parallel", NV_GREEN)
        left.move_to(LEFT * 3.7 + UP * 0.2)
        right.move_to(RIGHT * 3.7 + UP * 0.2)
        link = Line(left.get_right(), right.get_left(), stroke_color=WHITE,
                    stroke_width=4)
        self.play(FadeIn(left, shift=RIGHT * 0.3), run_time=1.0)
        self.at("AI needs huge amounts")
        self.play(FadeIn(right, shift=LEFT * 0.3), Create(link), run_time=1.2)
        self.play(Circumscribe(VGroup(left, right), color=NV_GREEN), run_time=1.6)
        self.at("Next, let us see exactly")
        nxt = T("Next: where this maths lives inside a neural network", SZ_BODY,
                WHITE).to_edge(DOWN, buff=1.0)
        self.play(FadeIn(nxt, shift=UP * 0.2), run_time=0.8)
        self.finish()
