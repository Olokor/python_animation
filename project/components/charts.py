"""Animated two-bar comparison chart with units and quarter labels."""
from components.base import *


def bar_compare(title, labels, values, colors, unit="USD billions",
                height=4.0, width=1.8):
    """Returns (group, bars, value_labels, targets). Bars start at zero height
    and are grown by animating to targets via GrowFromEdge-style scaling."""
    vmax = max(values)
    base = Line(LEFT * 3.2, RIGHT * 3.2, stroke_color=GREY, stroke_width=2)
    bars, vlabels, names = VGroup(), VGroup(), VGroup()
    for i, (lab, v, col) in enumerate(zip(labels, values, colors)):
        h = height * v / vmax
        bar = Rectangle(width=width, height=h, stroke_width=0,
                        fill_color=col, fill_opacity=0.9)
        x = -1.6 + i * 3.2
        bar.move_to([x, h / 2, 0])
        bars.add(bar)
        vl = T("$%.1f B" % v, SZ_HEAD, WHITE, BOLD).next_to(bar, UP, buff=0.2)
        vlabels.add(vl)
        nm = T(lab, SZ_LABEL, WHITE).move_to([x, -0.45, 0])
        names.add(nm)
    t = T(title, SZ_BODY, WHITE, BOLD).move_to([0, height + 1.35, 0])
    u = T("Units: " + unit, SZ_SMALL, GREY).next_to(base, DOWN, buff=0.9)
    grp = VGroup(base, names, t, u)
    full = VGroup(grp, bars, vlabels)
    full.move_to(ORIGIN)
    return full, bars, vlabels, grp
