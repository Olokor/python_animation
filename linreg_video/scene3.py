"""Scene 3: generate the dataset with NumPy, then 1D vs 2D arrays."""
from common import *

DATA_CODE = '''import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# Generate house sizes
X = np.random.randint(50, 250, 100)

# Generate house prices
y = 50000 + (X * 1500) + np.random.normal(0, 20000, 100)

# Visualize the dataset
plt.scatter(X, y)
plt.xlabel("House Size (sqm)")
plt.ylabel("House Price ($)")
plt.title("House Size vs House Price")
plt.show()'''

RESHAPE_BEFORE = '''print(X.shape)
# (100,)'''

RESHAPE_AFTER = '''X = X.reshape(-1, 1)

print(X.shape)
# (100, 1)'''

SHAPES = '''X.shape       # (100, 1)
y.shape       # (100,)'''


def code_line(code, i):
    return code.code_lines[i]


def code_span(code, a, b):
    """Group of the non-blank lines a..b (inclusive); blank lines sit at the
    origin inside Manim's Paragraph, so they must be skipped."""
    return VGroup(*[code.code_lines[i] for i in range(a, b + 1)
                    if code.code_lines[i].width > 0])


class Scene3(TimedScene):
    SCENE_NAME = "scene3"

    def construct(self):
        self.part_dataset()
        self.part_shapes()
        self.pad_to_end()

    # ------------------------------------------------------------------
    def part_dataset(self):
        code = code_panel(DATA_CODE, width=6.6)
        code.to_edge(LEFT, buff=0.45).shift(UP * 0.1)
        self.play(FadeIn(code, shift=RIGHT * 0.3), run_time=1.2)

        # highlight generate lines while the narration describes them
        boxes = []
        for idx in (6, 9):
            b = SurroundingRectangle(code_line(code, idx), color=CYAN,
                                     buff=0.05, stroke_width=3)
            boxes.append(b)
        self.wait_until("Then we generate")
        self.play(Create(boxes[0]), run_time=0.8)
        note1 = label("100 random house sizes (50 to 249 sqm)", 24, CYAN)
        note1.next_to(code, DOWN, buff=0.3).align_to(code, LEFT)
        self.play(FadeIn(note1), run_time=0.8)
        self.wait(1.0)
        self.wait_until("Each price is")
        self.play(ReplacementTransform(boxes[0], boxes[1]),
                  FadeOut(note1), run_time=0.8)
        note2 = label("price = 50,000 + 1,500 x size + random noise", 24, ORANGE)
        note2.next_to(code, DOWN, buff=0.3).align_to(code, LEFT)
        self.play(FadeIn(note2), run_time=0.8)
        self.wait(1.2)
        self.play(FadeOut(boxes[1]), FadeOut(note2), run_time=0.5)

        # scatter plot appears on the right
        vis = SurroundingRectangle(code_span(code, 11, 16), color=PURPLE,
                                   buff=0.05, stroke_width=3)
        self.wait_until("Plotting it shows")
        self.play(Create(vis), run_time=0.8)
        ax, labs = make_axes()
        graph = VGroup(ax, labs).scale(0.62).to_edge(RIGHT, buff=0.25)
        graph.shift(UP * 0.1)
        ttl = label("House Size vs House Price", 26, TXT, BOLD)
        ttl.next_to(graph, UP, buff=0.25)
        dots = data_dots(ax)
        self.play(Create(ax), FadeIn(labs), FadeIn(ttl), run_time=1.6)
        self.play(LaggedStart(*[FadeIn(d, scale=2.0) for d in dots],
                              lag_ratio=0.03), run_time=3.2)
        self.wait(1.2)
        self.wait_until("Now for a critical detail")
        self.play(FadeOut(vis), FadeOut(code), FadeOut(graph), FadeOut(dots),
                  FadeOut(ttl), run_time=1.0)

    # ------------------------------------------------------------------
    def part_shapes(self):
        head = label("1D versus 2D arrays", 40, CYAN, BOLD).to_edge(UP, buff=0.4)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=0.8)

        c1 = code_panel(RESHAPE_BEFORE, width=4.8)
        c1.to_edge(LEFT, buff=0.5).shift(UP * 1.4)
        self.play(FadeIn(c1), run_time=0.8)

        # horizontal row of real values
        vals = [int(v) for v in X_RAW[:5]]
        row = VGroup(*[label(str(v), 34, CYAN, BOLD) for v in vals],
                     label("...", 34, SOFT, BOLD))
        row.arrange(RIGHT, buff=0.55)
        row.move_to(RIGHT * 2.6 + UP * 1.7)
        row_br = Brace(row, DOWN, color=CYAN)
        row_lbl = label("shape (100,)  one flat row of 100 values", 26, CYAN)
        row_lbl.next_to(row_br, DOWN, buff=0.15)
        self.wait_until("Right now, X is")
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in row],
                              lag_ratio=0.15), run_time=1.6)
        self.play(GrowFromCenter(row_br), FadeIn(row_lbl), run_time=1.0)
        self.wait(1.5)

        # reshape code and transformation to a column
        self.wait_until("So we reshape")
        c2 = code_panel(RESHAPE_AFTER, width=4.8)
        c2.to_edge(LEFT, buff=0.5).shift(DOWN * 1.1)
        self.play(FadeIn(c2), run_time=0.8)
        g = glow(code_line(c2, 0), ORANGE, 0.06)
        self.play(FadeIn(g), run_time=0.6)

        col_vals = VGroup(*[label(str(v), 32, CYAN, BOLD) for v in vals],
                          MathTex(r"\vdots", color=SOFT, font_size=44))
        col_vals.arrange(DOWN, buff=0.3)
        col_vals.move_to(LEFT * 0.3 + DOWN * 1.95)
        lb = Line(col_vals.get_corner(UL) + LEFT * 0.4 + UP * 0.05,
                  col_vals.get_corner(DL) + LEFT * 0.4 + DOWN * 0.05,
                  color=ORANGE, stroke_width=4)
        lb_top = Line(lb.get_start(), lb.get_start() + RIGHT * 0.2,
                      color=ORANGE, stroke_width=4)
        lb_bot = Line(lb.get_end(), lb.get_end() + RIGHT * 0.2,
                      color=ORANGE, stroke_width=4)
        rb = lb.copy().shift(RIGHT * (col_vals.width + 0.8))
        rb_top = Line(rb.get_start(), rb.get_start() + LEFT * 0.2,
                      color=ORANGE, stroke_width=4)
        rb_bot = Line(rb.get_end(), rb.get_end() + LEFT * 0.2,
                      color=ORANGE, stroke_width=4)
        brackets = VGroup(lb, lb_top, lb_bot, rb, rb_top, rb_bot)
        self.play(*[TransformFromCopy(row[i], col_vals[i]) for i in range(6)],
                  Create(brackets), run_time=2.4)

        self.wait_until("Each row is one house")
        rows_lbl = label("100 rows: one per house", 26, ORANGE)
        rows_lbl.next_to(brackets, RIGHT, buff=0.4).shift(UP * 0.5)
        cols_lbl = label("1 column: one feature", 26, ORANGE)
        cols_lbl.next_to(rows_lbl, DOWN, buff=0.3).align_to(rows_lbl, LEFT)
        self.play(FadeIn(rows_lbl, shift=LEFT * 0.2), run_time=0.8)
        self.play(FadeIn(cols_lbl, shift=LEFT * 0.2), run_time=0.8)
        shape2 = label("shape (100, 1)", 30, ORANGE, BOLD)
        shape2.next_to(cols_lbl, DOWN, buff=0.4).align_to(rows_lbl, LEFT)
        self.play(Write(shape2), run_time=0.9)
        self.wait(1.0)

        # sklearn rule
        rule = VGroup(
            label("Scikit-Learn needs X as", 28, TXT),
            MathTex(r"(\text{n\_samples},\ \text{n\_features})", color=GREEN,
                    font_size=46),
        ).arrange(DOWN, buff=0.2)
        rule_box = SurroundingRectangle(rule, color=GREEN, buff=0.3,
                                        corner_radius=0.15, stroke_width=3)
        rule_all = VGroup(rule_box, rule).to_edge(RIGHT, buff=0.5)
        rule_all.set_y(-1.9)
        self.play(FadeOut(row), FadeOut(row_br), FadeOut(row_lbl),
                  FadeOut(g), FadeOut(rows_lbl), FadeOut(cols_lbl),
                  FadeOut(shape2), run_time=0.8)
        self.play(Create(rule_box), FadeIn(rule), run_time=1.2)
        self.wait(1.2)

        self.wait_until("The target y stays")
        # X vs y shapes
        self.play(FadeOut(c1), FadeOut(c2), FadeOut(rule_all),
                  FadeOut(col_vals), FadeOut(brackets), run_time=0.8)
        c3 = code_panel(SHAPES, width=6.0).move_to(LEFT * 3.4 + DOWN * 0.2)
        self.play(FadeIn(c3), run_time=0.8)
        self.wait_until("So X has shape")
        tx = VGroup(label("X: 2D feature matrix", 28, CYAN, BOLD),
                    label("100 rows, 1 column", 24, SOFT)).arrange(
                        DOWN, aligned_edge=LEFT, buff=0.12)
        ty = VGroup(label("y: 1D target array", 28, ORANGE, BOLD),
                    label("100 prices, one per house", 24, SOFT)).arrange(
                        DOWN, aligned_edge=LEFT, buff=0.12)
        tx.move_to(RIGHT * 3.0 + UP * 0.7)
        ty.move_to(RIGHT * 3.0 + DOWN * 0.9)
        ty.align_to(tx, LEFT)
        self.play(FadeIn(tx, shift=LEFT * 0.2), run_time=0.9)
        self.play(FadeIn(ty, shift=LEFT * 0.2), run_time=0.9)
        self.wait(1.0)
        self.play(FadeOut(c3), FadeOut(tx), FadeOut(ty), FadeOut(head),
                  run_time=0.8)
