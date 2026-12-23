"""bubble_lib.py - small extra helpers for the AI-bubble math video. ASCII only.

VBars / HBars   simple bar charts with value labels (no LaTeX, no Axes needed)
L, freeze       text shortcut and a helper that stops a counter before it is faded
charge(L, r)    yearly break-even charge per 100 of equipment: r / (1 - (1+r)^-L) * 100
"""
from rscene import *  # noqa: F401,F403
from plotlib import *  # noqa: F401,F403


def L(text, size=30, color=None, weight=BOLD):
    return T(text, size, color or INK, weight=weight)


def freeze(m):
    m.clear_updaters()
    return m


def charge(life, r=0.10, cost=100.0):
    return cost * r / (1.0 - (1.0 + r) ** (-float(life)))


class VBars(VGroup):
    """Vertical bars standing on y = 0 (shift the group to place it)."""

    def __init__(self, vals, labels, colors, scale, bw=1.3, gap=0.8, fmts=None,
                 vsize=32, lsize=24):
        super().__init__()
        n = len(vals)
        fmts = fmts or ["%.1f"] * n
        total = n * bw + (n - 1) * gap
        x0 = -total / 2.0 + bw / 2.0
        self.base = Line([-total / 2.0 - 0.3, 0, 0], [total / 2.0 + 0.3, 0, 0]).set_stroke(MUTED, 3)
        self.bars, self.vlabs, self.llabs, self.xs = [], [], [], []
        self.add(self.base)
        for i, (v, lab, c) in enumerate(zip(vals, labels, colors)):
            x = x0 + i * (bw + gap)
            r = Rectangle(width=bw, height=max(0.03, v * scale)).set_fill(c, 1).set_stroke(width=0)
            r.move_to([x, 0, 0], aligned_edge=DOWN)
            vl = T(fmts[i] % v, vsize, INK, weight=BOLD).next_to(r, UP, buff=0.12)
            ll = T(lab, lsize, MUTED, weight=BOLD, line_spacing=0.8)
            fit(ll, max_w=bw + gap * 0.95)
            ll.move_to([x, -0.2 - ll.height / 2.0, 0])
            self.bars.append(r)
            self.vlabs.append(vl)
            self.llabs.append(ll)
            self.xs.append(x)
            self.add(r, vl, ll)


class HBars(VGroup):
    """Horizontal bars starting at x = 0; labels to the left, values at the bar end."""

    def __init__(self, vals, labels, colors, scale, bh=0.62, gap=0.36, fmts=None,
                 vsize=30, lsize=28, label_w=3.3):
        super().__init__()
        n = len(vals)
        fmts = fmts or ["%.1f"] * n
        self.bars, self.vlabs, self.llabs, self.ys = [], [], [], []
        self.axis = Line([0, bh, 0], [0, -(n - 1) * (bh + gap) - bh, 0]).set_stroke(MUTED, 3)
        self.add(self.axis)
        for i, (v, lab, c) in enumerate(zip(vals, labels, colors)):
            y = -i * (bh + gap)
            r = Rectangle(width=max(0.03, v * scale), height=bh).set_fill(c, 1).set_stroke(width=0)
            r.move_to([0, y, 0], aligned_edge=LEFT)
            vl = T(fmts[i] % v, vsize, INK, weight=BOLD)
            vl.next_to(r, RIGHT, buff=0.2)
            ll = T(lab, lsize, INK, weight=BOLD)
            fit(ll, max_w=label_w)
            ll.move_to([-0.25 - ll.width / 2.0, y, 0])
            self.bars.append(r)
            self.vlabs.append(vl)
            self.llabs.append(ll)
            self.ys.append(y)
            self.add(r, vl, ll)
