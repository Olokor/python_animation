"""Glowing processor illustrations (CPU die, GPU die, server rack)."""
from components.base import *


def chip_frame(w, h, color=CYAN, label=None, pins=True):
    body = RoundedRectangle(corner_radius=0.15, width=w, height=h,
                            stroke_color=color, stroke_width=3,
                            fill_color=BG_PANEL, fill_opacity=1)
    parts = VGroup(*glow(body, color), body)
    if pins:
        pin_group = VGroup()
        for i in range(8):
            fx = -w / 2 + (i + 0.5) * w / 8
            for sgn in (1, -1):
                p = Line([fx, sgn * h / 2, 0], [fx, sgn * (h / 2 + 0.18), 0],
                         stroke_color=GREY, stroke_width=3)
                pin_group.add(p)
        parts.add(pin_group)
    if label:
        lab = T(label, SZ_SMALL, color).next_to(body, UP, buff=0.3)
        parts.add(lab)
    return parts


def block(label, w, h, color, size=SZ_SMALL):
    r = RoundedRectangle(corner_radius=0.08, width=w, height=h,
                         stroke_color=color, stroke_width=2,
                         fill_color=color, fill_opacity=0.18)
    t = T(label, size, WHITE)
    if t.width > w - 0.1:
        t.scale_to_fit_width(w - 0.1)
    t.move_to(r)
    return VGroup(r, t)


def cpu_die(n_cores=4):
    """CPU: cores, shared cache, control unit, ALU, registers."""
    frame = chip_frame(7.6, 4.6, BLUE)
    cores = VGroup()
    for i in range(n_cores):
        c = RoundedRectangle(corner_radius=0.08, width=1.6, height=2.0,
                             stroke_color=NV_GREEN, stroke_width=2,
                             fill_color=NV_GREEN, fill_opacity=0.12)
        cores.add(c)
    cores.arrange(RIGHT, buff=0.22).move_to(frame[1].get_center() + UP * 0.45)
    cache = block("Shared L3 Cache", 7.0, 0.7, AMBER).move_to(
        frame[1].get_bottom() + UP * 0.6)
    return VGroup(frame, cores, cache)


def core_detail(color=NV_GREEN):
    """Zoomed core: control unit, ALU, registers, L1 cache."""
    outer = RoundedRectangle(corner_radius=0.12, width=5.6, height=3.9,
                             stroke_color=color, stroke_width=3,
                             fill_color=BG_PANEL, fill_opacity=1)
    cu = block("Control Unit", 2.4, 1.0, CYAN, SZ_LABEL)
    alu = block("ALU", 2.4, 1.0, NV_GREEN, SZ_LABEL)
    reg = block("Registers", 2.4, 0.8, AMBER, SZ_LABEL)
    l1 = block("L1 Cache", 2.4, 0.8, BLUE, SZ_LABEL)
    grid = VGroup(VGroup(cu, alu).arrange(RIGHT, buff=0.25),
                  VGroup(reg, l1).arrange(RIGHT, buff=0.25)
                  ).arrange(DOWN, buff=0.3).move_to(outer)
    for g in grid:
        for b in g:
            b.scale_to_fit_width(2.4)
    return VGroup(outer, grid), dict(cu=cu, alu=alu, reg=reg, l1=l1)


def gpu_die(rows=8, cols=14, color=NV_GREEN):
    """GPU: a dense grid of small execution units."""
    frame = chip_frame(9.0, 5.0, color, pins=True)
    cells = VGroup()
    for r in range(rows):
        for c in range(cols):
            sq = Square(side_length=0.3, stroke_width=1, stroke_color=color,
                        fill_color=color, fill_opacity=0.25)
            cells.add(sq)
    cells.arrange_in_grid(rows, cols, buff=0.1).move_to(frame[1])
    return VGroup(frame, cells)


def server_rack(units=8, w=3.2, h=0.42, color=CYAN):
    rack_h = units * (h + 0.08) + 0.3
    frame = RoundedRectangle(corner_radius=0.08, width=w + 0.4, height=rack_h,
                             stroke_color=GREY, stroke_width=2,
                             fill_color=BG_PANEL, fill_opacity=1)
    rows = VGroup()
    for i in range(units):
        u = RoundedRectangle(corner_radius=0.04, width=w, height=h,
                             stroke_color=color, stroke_width=1.5,
                             fill_color=color, fill_opacity=0.15)
        led = Dot(radius=0.04, color=NV_GREEN).move_to(
            u.get_left() + RIGHT * 0.2)
        rows.add(VGroup(u, led))
    rows.arrange(DOWN, buff=0.08).move_to(frame)
    return VGroup(frame, rows)
