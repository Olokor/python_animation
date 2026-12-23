"""Linear supply & demand model shared by scenes 4 and 5.

Demand: P = 9 - 0.8 (Q - ds)      Supply: P = 1 + 0.8 (Q - ss)
ds > 0 shifts demand right, ss > 0 shifts supply right.
Base equilibrium: Q = 5, P = 5.
"""
from common import *


def d_price(q, ds=0.0):
    return 9 - 0.8 * (q - ds)


def s_price(q, ss=0.0):
    return 1 + 0.8 * (q - ss)


def d_qty(p, ds=0.0):
    return ds + (9 - p) / 0.8


def s_qty(p, ss=0.0):
    return ss + (p - 1) / 0.8


def equilibrium(ds=0.0, ss=0.0):
    q = 5 + 0.5 * (ds + ss)
    return q, d_price(q, ds)


def _rng(shift):
    return [max(0.3, shift - 0.875), min(9.7, shift + 10.875)]


class SDGraph:
    """Axes + live supply/demand curves + equilibrium marker."""

    def __init__(self, scene, x_len=6.4, y_len=4.6, center=ORIGIN):
        self.scene = scene
        self.axes_g = econ_axes(x_len, y_len, "Quantity", "Price").move_to(center)
        self.ax = self.axes_g[0]
        self.ds = ValueTracker(0)
        self.ss = ValueTracker(0)
        ax = self.ax
        self.demand = always_redraw(lambda: ax.plot(lambda q: d_price(q, self.ds.get_value()), x_range=_rng(self.ds.get_value()), color=BLUE_LT, stroke_width=5))
        self.supply = always_redraw(lambda: ax.plot(lambda q: s_price(q, self.ss.get_value()), x_range=_rng(self.ss.get_value()), color=GOLD, stroke_width=5))
        self.d_lab = always_redraw(lambda: T("D", 28, BLUE_LT, weight=BOLD).next_to(ax.c2p(min(9.7, self.ds.get_value() + 10.2), d_price(min(9.7, self.ds.get_value() + 10.2), self.ds.get_value())), UR, buff=0.08))
        self.s_lab = always_redraw(lambda: T("S", 28, GOLD, weight=BOLD).next_to(ax.c2p(min(9.7, self.ss.get_value() + 10.2), s_price(min(9.7, self.ss.get_value() + 10.2), self.ss.get_value())), UR, buff=0.08))

    def eq_point(self):
        q, p = equilibrium(self.ds.get_value(), self.ss.get_value())
        return self.ax.c2p(q, p)

    def eq_marker(self):
        ax = self.ax

        def build():
            q, p = equilibrium(self.ds.get_value(), self.ss.get_value())
            pt = ax.c2p(q, p)
            hl = DashedLine(ax.c2p(0, p), pt, color=MUTED, stroke_width=2, dash_length=0.08)
            vl = DashedLine(ax.c2p(q, 0), pt, color=MUTED, stroke_width=2, dash_length=0.08)
            dot = Dot(pt, radius=0.11, color=WHITE_)
            pl = M("P^*", 30, WHITE_).next_to(ax.c2p(0, p), LEFT, buff=0.12)
            ql = M("Q^*", 30, WHITE_).next_to(ax.c2p(q, 0), DOWN, buff=0.12)
            return VGroup(hl, vl, dot, pl, ql)
        return always_redraw(build)
