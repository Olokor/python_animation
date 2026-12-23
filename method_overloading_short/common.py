"""common.py - helpers shared by the overloading shorts (9:16). ASCII only."""
import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from parts import *  # noqa: F401,F403

PY = C_BLUE
JV = WARM


def head(title, tag):
    g = chrome(title, tag=tag)
    fit(g, max_w=FW - 0.8)
    g.move_to([-FW / 2 + 0.45 + g.width / 2, SAFE_TOP - 0.55, 0])
    return g


def tick(c, s=0.45, col=C_GREEN):
    c = np.array([c[0], c[1], 0.0])
    a, b, d = c + np.array([-0.55, 0.0, 0]) * s * 2, c + np.array([-0.15, -0.4, 0]) * s * 2, c + np.array([0.6, 0.5, 0]) * s * 2
    return VGroup(Line(a, b), Line(b, d)).set_stroke(col, 12)


def crossmark(c, s=0.4, col=C_RED):
    c = np.array([c[0], c[1], 0.0])
    k = s * 1.0
    return VGroup(Line(c + np.array([-k, -k, 0]), c + np.array([k, k, 0])),
                  Line(c + np.array([-k, k, 0]), c + np.array([k, -k, 0]))).set_stroke(col, 12)


def make_matrix(cy=1.6):
    """2 x 2 grid: rows = method / operator overloading, columns = Python / Java."""
    xs = [0.9, 3.1]
    ys = [cy + 1.0, cy - 1.0]
    heads = VGroup(chip("PYTHON", PY, size=24).move_to([xs[0], cy + 2.3, 0]),
                   chip("JAVA", JV, size=24).move_to([xs[1], cy + 2.3, 0]))
    labels = VGroup()
    for y, a, b in ((ys[0], "Method", "overloading"), (ys[1], "Operator", "overloading")):
        l = VGroup(T(a, 28, INK, weight=BOLD), T(b, 28, INK, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        l.move_to([-2.6, y, 0])
        l.align_to([-3.9, 0, 0], LEFT)
        labels.add(l)
    cells, centers = VGroup(), []
    for y in ys:
        for x in xs:
            cells.add(panel(1.85, 1.6).move_to([x, y, 0]))
            centers.append(np.array([x, y, 0.0]))
    return VGroup(heads, labels, cells), centers


# order of cells: (method,Python) (method,Java) (operator,Python) (operator,Java)
TRUTH = [False, True, True, False]


def marks_for(centers):
    return [tick(c) if ok else crossmark(c) for c, ok in zip(centers, TRUTH)]


def console_row(call, res, y, cs=30, rs=36):
    a = T(call, cs, INK, font=MONO).move_to([-3.6, y, 0], aligned_edge=LEFT)
    b = T("->", cs, MUTED, font=MONO).move_to([0.9, y, 0])
    c = T(res, rs, C_AMBER, weight=BOLD).move_to([1.7, y, 0], aligned_edge=LEFT)
    return VGroup(a, b, c)


