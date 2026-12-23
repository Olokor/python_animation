"""Matrix helpers: bracketed integer grids built from Text (fast, no LaTeX)."""
from components.base import *


def matrix_grid(values, color=WHITE, size=SZ_HEAD, cell=1.0):
    rows = len(values)
    cols = len(values[0])
    cells = VGroup()
    for r in range(rows):
        for c in range(cols):
            t = T(str(values[r][c]), size, color)
            t.move_to([c * cell, -r * cell, 0])
            cells.add(t)
    cells.move_to(ORIGIN)
    h = rows * cell * 0.62 + 0.2
    left = VGroup(Line([0, h, 0], [0, -h, 0]), Line([0, h, 0], [0.18, h, 0]),
                  Line([0, -h, 0], [0.18, -h, 0]))
    right = left.copy().flip(RIGHT)
    left.set_stroke(color, 3).next_to(cells, LEFT, buff=0.2)
    right.set_stroke(color, 3).next_to(cells, RIGHT, buff=0.2)
    return VGroup(left, cells, right)


def cell_of(mat, r, c, cols=2):
    return mat[1][r * cols + c]
