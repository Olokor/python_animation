"""Reusable illustrated props. Every function returns a VGroup centred at ORIGIN
unless noted, so callers position it with .move_to / .next_to."""

from __future__ import annotations

import numpy as np
from manim import (
    Annulus, Arc, ArcBetweenPoints, Circle, Dot, Ellipse, Line, DashedLine, Polygon,
    Rectangle, RoundedRectangle, Square, Triangle, VGroup, VMobject, Sector,
    PI, TAU, UP, DOWN, LEFT, RIGHT, ORIGIN, UL, UR, DL, DR,
)

from .style import (
    BG, BG2, BG3, GOLD, GOLD_DK, GREEN, RED, BLUE, BLUE_DK, WHITE, GREY, TEAL,
    ORANGE, SAND, SEA, SEA_DK, STONE, CLAY, WOOD, LEAF, PAPER, NOTE_GREEN,
    ManimColor, txt, bold, SMALL, BODY, H3,
)

DARK = ManimColor("#0A0F1C")


def _box(w, h, color, r=0.08, opacity=1.0, stroke=0, stroke_color=None):
    return RoundedRectangle(width=w, height=h, corner_radius=r, fill_color=color,
                            fill_opacity=opacity, stroke_width=stroke,
                            stroke_color=stroke_color or color)


# ================================================================== money
def dollar_bill(width=4.0):
    """A stylised one-dollar note. Deliberately not a reproduction of real artwork."""
    h = width * 0.42
    paper = _box(width, h, ManimColor("#C9D9B8"), r=0.06)
    inner = _box(width * 0.92, h * 0.84, ManimColor("#C9D9B8"), r=0.04, stroke=2.5,
                 stroke_color=ManimColor("#3E6B48"))
    inner.set_fill(opacity=0)
    oval = Ellipse(width=h * 0.62, height=h * 0.7, stroke_color=ManimColor("#3E6B48"), stroke_width=3,
                   fill_color=ManimColor("#B5CBA1"), fill_opacity=1)
    seal_l = Circle(radius=h * 0.12, stroke_color=ManimColor("#3E6B48"), stroke_width=2.5,
                    fill_color=ManimColor("#B5CBA1"), fill_opacity=1).shift(LEFT * width * 0.28)
    seal_r = Circle(radius=h * 0.12, stroke_color=ManimColor("#2E7D32"), stroke_width=2.5,
                    fill_color=ManimColor("#B5CBA1"), fill_opacity=1).shift(RIGHT * width * 0.28)
    nums = VGroup(*[bold("1", size=int(26 * width / 4), color=ManimColor("#2E4D34")).move_to(
        np.array([sx * width * 0.39, sy * h * 0.3, 0])) for sx in (-1, 1) for sy in (-1, 1)])
    lines = VGroup(*[Line(LEFT * width * 0.18, RIGHT * width * 0.18, stroke_width=1.5,
                          color=ManimColor("#5C8A64")).shift(UP * y * h) for y in (0.36, -0.36)])
    bill = VGroup(paper, inner, oval, seal_l, seal_r, nums, lines)
    bill.paper = paper
    return bill


def banknote(label="$100", width=2.4, color=NOTE_GREEN, ink=ManimColor("#2E4D34")):
    h = width * 0.45
    paper = _box(width, h, color, r=0.05)
    border = _box(width * 0.9, h * 0.8, color, r=0.04, stroke=2, stroke_color=ink).set_fill(opacity=0)
    oval = Ellipse(width=h * 0.55, height=h * 0.62, stroke_color=ink, stroke_width=2)
    lab = bold(label, size=int(30 * width / 2.4), color=ink).move_to(RIGHT * width * 0.27)
    lab2 = bold(label, size=int(18 * width / 2.4), color=ink).move_to(LEFT * width * 0.3 + UP * h * 0.22)
    return VGroup(paper, border, oval, lab, lab2)


def coin(radius=0.3, color=GOLD, label="$", label_color=GOLD_DK):
    disc = Circle(radius=radius, fill_color=color, fill_opacity=1, stroke_color=GOLD_DK, stroke_width=3)
    rim = Circle(radius=radius * 0.78, stroke_color=label_color, stroke_width=2, fill_color=color, fill_opacity=0)
    g = VGroup(disc, rim)
    if label:
        g.add(bold(label, size=max(12, int(radius * 70)), color=label_color))
    return g


def iron_coin(radius=0.22):
    disc = Circle(radius=radius, fill_color=ManimColor("#6E6E73"), fill_opacity=1,
                  stroke_color=ManimColor("#4A4A50"), stroke_width=2)
    hole = Square(side_length=radius * 0.6, fill_color=BG, fill_opacity=1, stroke_width=0)
    return VGroup(disc, hole)


def coin_string(n=8, radius=0.13):
    coins = VGroup(*[iron_coin(radius) for _ in range(n)]).arrange(DOWN, buff=-radius * 0.9)
    cord = Line(coins.get_top() + UP * 0.1, coins.get_bottom() + DOWN * 0.05, color=ManimColor("#A0522D"), stroke_width=2)
    return VGroup(cord, coins)


def gold_bar(width=1.2):
    h = width * 0.38
    top = Polygon([-width * 0.38, h * 0.5, 0], [width * 0.38, h * 0.5, 0], [width * 0.5, -h * 0.5, 0],
                  [-width * 0.5, -h * 0.5, 0], fill_color=GOLD, fill_opacity=1, stroke_color=GOLD_DK, stroke_width=2)
    shine = Line([-width * 0.25, h * 0.3, 0], [width * 0.05, h * 0.3, 0], color=WHITE, stroke_width=3, stroke_opacity=0.7)
    return VGroup(top, shine)


def gold_stack(n=6, width=1.0):
    bars = VGroup()
    per_row = 3
    for i in range(n):
        row, col = divmod(i, per_row)
        b = gold_bar(width).shift(RIGHT * (col - 1) * width * 1.05 + UP * row * width * 0.4 + RIGHT * (row % 2) * width * 0.5)
        bars.add(b)
    return bars.move_to(ORIGIN)


def coin_pile(n=7, radius=0.22):
    coins = VGroup()
    for i in range(n):
        e = Ellipse(width=radius * 2, height=radius * 0.7, fill_color=GOLD, fill_opacity=1,
                    stroke_color=GOLD_DK, stroke_width=2).shift(UP * i * radius * 0.28)
        coins.add(e)
    return coins.move_to(ORIGIN)


def receipt(text="CLAIM: 100 GOLD", width=1.8, seal=RED):
    h = width * 0.62
    paper = _box(width, h, PAPER, r=0.03)
    lines = VGroup(*[Line(LEFT * width * 0.35, RIGHT * width * 0.35, color=GREY, stroke_width=1.5).shift(DOWN * h * y)
                     for y in (0.12, 0.26)])
    label = bold(text, size=max(14, int(16 * width / 1.8)), color=ManimColor("#3B2F2F")).move_to(UP * h * 0.18)
    stamp = Circle(radius=h * 0.13, fill_color=seal, fill_opacity=0.85, stroke_width=0).move_to(RIGHT * width * 0.34 + DOWN * h * 0.3)
    return VGroup(paper, lines, label, stamp)


def card(width=2.6):
    h = width * 0.62
    body = _box(width, h, BLUE_DK, r=0.14)
    chip = _box(width * 0.16, h * 0.22, GOLD, r=0.04).move_to(LEFT * width * 0.3 + UP * h * 0.05)
    stripe = Line(LEFT * width * 0.4, LEFT * width * 0.05, color=WHITE, stroke_width=3).shift(DOWN * h * 0.25)
    dots = VGroup(*[Dot(radius=0.025, color=WHITE) for _ in range(4)]).arrange(RIGHT, buff=0.05).move_to(RIGHT * width * 0.25 + DOWN * h * 0.25)
    return VGroup(body, chip, stripe, dots)


# ================================================================== tech
def phone(width=2.2, screen_color=ManimColor("#0F1F3D")):
    h = width * 2.0
    shell = _box(width, h, ManimColor("#1C1C24"), r=0.25, stroke=3, stroke_color=GREY)
    screen = _box(width * 0.88, h * 0.88, screen_color, r=0.18)
    notch = _box(width * 0.3, h * 0.025, ManimColor("#1C1C24"), r=0.02).move_to(screen.get_top() + DOWN * 0.08)
    g = VGroup(shell, screen, notch)
    g.screen = screen
    return g


def phone_banking(balance_text="$2,450.18", width=2.2):
    p = phone(width)
    s = p.screen
    header = txt("Balance", size=int(20 * width / 2.2), color=GREY).move_to(s.get_top() + DOWN * s.height * 0.18)
    bal = bold(balance_text, size=int(34 * width / 2.2), color=WHITE).next_to(header, DOWN, buff=0.1)
    rows = VGroup(*[_box(s.width * 0.8, s.height * 0.07, BG3, r=0.04) for _ in range(3)]).arrange(DOWN, buff=0.12)
    rows.next_to(bal, DOWN, buff=0.4)
    p.add(header, bal, rows)
    p.header, p.balance, p.rows = header, bal, rows
    return p


def card_terminal():
    body = _box(1.4, 2.0, ManimColor("#2B2D42"), r=0.12)
    screen = _box(1.1, 0.6, ManimColor("#14213D"), r=0.05).move_to(body.get_top() + DOWN * 0.45)
    keys = VGroup(*[_box(0.25, 0.16, GREY, r=0.03) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.08)
    keys.move_to(body.get_center() + DOWN * 0.35)
    g = VGroup(body, screen, keys)
    g.screen = screen
    return g


def monitor(width=2.6):
    h = width * 0.62
    frame = _box(width, h, ManimColor("#1C1C24"), r=0.08)
    screen = _box(width * 0.92, h * 0.86, ManimColor("#0F1F3D"), r=0.05)
    stand = Rectangle(width=width * 0.1, height=h * 0.25, fill_color=GREY, fill_opacity=1, stroke_width=0).next_to(frame, DOWN, buff=0)
    base = _box(width * 0.4, 0.08, GREY, r=0.03).next_to(stand, DOWN, buff=0)
    g = VGroup(frame, screen, stand, base)
    g.screen = screen
    return g


def tv(width=4.0):
    h = width * 0.78
    cabinet = _box(width, h, ManimColor("#5C4033"), r=0.25)
    screen = _box(width * 0.72, h * 0.72, ManimColor("#101418"), r=0.3).shift(LEFT * width * 0.08)
    knobs = VGroup(*[Circle(radius=width * 0.04, fill_color=GREY, fill_opacity=1, stroke_width=0) for _ in range(2)]
                   ).arrange(DOWN, buff=width * 0.08).move_to(RIGHT * width * 0.38 + UP * h * 0.1)
    legs = VGroup(Line(cabinet.get_corner(DL) + RIGHT * 0.4, cabinet.get_corner(DL) + RIGHT * 0.25 + DOWN * 0.4, color=ManimColor("#3E2B22"), stroke_width=8),
                  Line(cabinet.get_corner(DR) + LEFT * 0.4, cabinet.get_corner(DR) + LEFT * 0.25 + DOWN * 0.4, color=ManimColor("#3E2B22"), stroke_width=8))
    g = VGroup(legs, cabinet, screen, knobs)
    g.screen = screen
    return g


# ================================================================== buildings
def bank_building(width=2.6, color=BLUE):
    base = Rectangle(width=width, height=width * 0.12, fill_color=color, fill_opacity=1, stroke_width=0)
    cols = VGroup(*[Rectangle(width=width * 0.09, height=width * 0.45, fill_color=color, fill_opacity=0.85, stroke_width=0)
                    for _ in range(5)]).arrange(RIGHT, buff=width * 0.1)
    cols.next_to(base, UP, buff=0)
    beam = Rectangle(width=width * 0.95, height=width * 0.07, fill_color=color, fill_opacity=1, stroke_width=0).next_to(cols, UP, buff=0)
    roof = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).stretch_to_fit_width(width).stretch_to_fit_height(width * 0.25)
    roof.next_to(beam, UP, buff=0)
    g = VGroup(base, cols, beam, roof).move_to(ORIGIN)
    g.columns, g.roof = cols, roof
    return g


def house(width=1.6, wall=BG3, roof_c=ManimColor("#3B4A6B")):
    walls = Rectangle(width=width, height=width * 0.7, fill_color=wall, fill_opacity=1, stroke_width=0)
    roof = Triangle(fill_color=roof_c, fill_opacity=1, stroke_width=0).stretch_to_fit_width(width * 1.15).stretch_to_fit_height(width * 0.45)
    roof.next_to(walls, UP, buff=0)
    door = Rectangle(width=width * 0.22, height=width * 0.36, fill_color=DARK, fill_opacity=1, stroke_width=0)
    door.align_to(walls, DOWN)
    win = Square(side_length=width * 0.18, fill_color=GOLD, fill_opacity=0.5, stroke_width=0).move_to(walls.get_center() + RIGHT * width * 0.27 + UP * width * 0.08)
    return VGroup(walls, roof, door, win).move_to(ORIGIN)


def hut(width=1.8):
    walls = Rectangle(width=width * 0.8, height=width * 0.45, fill_color=WOOD, fill_opacity=1, stroke_width=0)
    roof = Polygon([-width * 0.6, 0, 0], [width * 0.6, 0, 0], [0, width * 0.45, 0], fill_color=SAND, fill_opacity=1, stroke_width=0)
    roof.next_to(walls, UP, buff=-0.02)
    stripes = VGroup(*[Line(roof.get_bottom() + RIGHT * x, roof.get_top() + RIGHT * x * 0.2, color=GOLD_DK, stroke_width=1.5)
                       for x in np.linspace(-width * 0.45, width * 0.45, 7)])
    door = Rectangle(width=width * 0.18, height=width * 0.28, fill_color=DARK, fill_opacity=1, stroke_width=0).align_to(walls, DOWN)
    return VGroup(walls, roof, stripes, door).move_to(ORIGIN)


def timber_house(width=2.0, height=3.0, tint=ManimColor("#3A2E2A")):
    lower = Rectangle(width=width, height=height * 0.45, fill_color=ManimColor("#D8C7A8"), fill_opacity=1, stroke_width=0)
    upper = Rectangle(width=width * 1.12, height=height * 0.4, fill_color=ManimColor("#E3D4B5"), fill_opacity=1, stroke_width=0)
    upper.next_to(lower, UP, buff=0)
    beams = VGroup()
    for part in (lower, upper):
        for x in np.linspace(-part.width / 2, part.width / 2, 4):
            beams.add(Line(part.get_bottom() + RIGHT * x, part.get_top() + RIGHT * x, color=tint, stroke_width=5))
        beams.add(Line(part.get_corner(DL), part.get_corner(UR), color=tint, stroke_width=3))
    roof = Polygon(upper.get_corner(UL) + LEFT * 0.1, upper.get_corner(UR) + RIGHT * 0.1, upper.get_top() + UP * height * 0.3,
                   fill_color=ManimColor("#5B3A29"), fill_opacity=1, stroke_width=0)
    win = Rectangle(width=width * 0.25, height=height * 0.12, fill_color=GOLD, fill_opacity=0.55, stroke_width=0).move_to(upper)
    return VGroup(lower, upper, beams, roof, win).move_to(ORIGIN)


def song_building(width=2.6):
    wall = Rectangle(width=width, height=width * 0.5, fill_color=ManimColor("#7A2E2E"), fill_opacity=1, stroke_width=0)
    roof = VMobject(fill_color=ManimColor("#2E3B33"), fill_opacity=1, stroke_width=0)
    w = width * 0.7
    roof.set_points_smoothly([[-w - 0.3, 0.15, 0], [-w * 0.6, 0.0, 0], [0, 0.45, 0], [w * 0.6, 0.0, 0], [w + 0.3, 0.15, 0]])
    roof.add_line_to(np.array([w * 0.6, -0.15, 0]))
    roof.add_line_to(np.array([-w * 0.6, -0.15, 0]))
    roof.add_line_to(np.array([-w - 0.3, 0.15, 0]))
    roof.next_to(wall, UP, buff=-0.05)
    door = Rectangle(width=width * 0.25, height=width * 0.32, fill_color=DARK, fill_opacity=1, stroke_width=0).align_to(wall, DOWN)
    lantern = VGroup(Line(UP * 0.25, ORIGIN, color=GREY, stroke_width=2),
                     Ellipse(width=0.22, height=0.3, fill_color=RED, fill_opacity=1, stroke_width=0).shift(DOWN * 0.12))
    lanterns = VGroup(lantern.copy().move_to(wall.get_corner(UL) + RIGHT * 0.3 + DOWN * 0.2),
                      lantern.copy().move_to(wall.get_corner(UR) + LEFT * 0.3 + DOWN * 0.2))
    return VGroup(wall, roof, door, lanterns).move_to(ORIGIN)


def ziggurat(width=4.0, color=ManimColor("#3B3A4A")):
    tiers = VGroup(*[Rectangle(width=width * f, height=width * 0.12, fill_color=color, fill_opacity=1, stroke_width=0)
                     for f in (1.0, 0.75, 0.5, 0.28)]).arrange(UP, buff=0)
    stairs = Rectangle(width=width * 0.1, height=width * 0.48, fill_color=BG3, fill_opacity=1, stroke_width=0).align_to(tiers, DOWN)
    return VGroup(tiers, stairs).move_to(ORIGIN)


def stall(width=2.2, cloth=CLAY):
    table = Rectangle(width=width, height=0.15, fill_color=WOOD, fill_opacity=1, stroke_width=0)
    legs = VGroup(Line(table.get_corner(DL) + RIGHT * 0.1, table.get_corner(DL) + RIGHT * 0.1 + DOWN * 0.7, color=WOOD, stroke_width=6),
                  Line(table.get_corner(DR) + LEFT * 0.1, table.get_corner(DR) + LEFT * 0.1 + DOWN * 0.7, color=WOOD, stroke_width=6))
    poles = VGroup(Line(table.get_corner(UL), table.get_corner(UL) + UP * 1.3, color=WOOD, stroke_width=5),
                   Line(table.get_corner(UR), table.get_corner(UR) + UP * 1.3, color=WOOD, stroke_width=5))
    awning = Polygon(table.get_corner(UL) + UP * 1.3 + LEFT * 0.15, table.get_corner(UR) + UP * 1.3 + RIGHT * 0.15,
                     table.get_corner(UR) + UP * 1.0 + RIGHT * 0.25, table.get_corner(UL) + UP * 1.0 + LEFT * 0.25,
                     fill_color=cloth, fill_opacity=1, stroke_width=0)
    return VGroup(legs, table, poles, awning).move_to(ORIGIN)


def vault_door(radius=1.2):
    outer = Circle(radius=radius, fill_color=ManimColor("#5C677D"), fill_opacity=1, stroke_color=GREY, stroke_width=6)
    inner = Circle(radius=radius * 0.75, stroke_color=ManimColor("#33415C"), stroke_width=4)
    wheel = VGroup(*[Line(ORIGIN, UP * radius * 0.45, color=WHITE, stroke_width=6).rotate(a, about_point=ORIGIN)
                     for a in np.linspace(0, TAU, 6, endpoint=False)], Circle(radius=0.1, fill_color=WHITE, fill_opacity=1))
    return VGroup(outer, inner, wheel)


def vault_grid(n=100, cols=10, radius=0.11, gap=0.06):
    coins = VGroup(*[coin(radius, label=None) for _ in range(n)])
    coins.arrange_in_grid(rows=int(np.ceil(n / cols)), cols=cols, buff=gap)
    frame = _box(coins.width + 0.5, coins.height + 0.5, BG2, r=0.1, stroke=5, stroke_color=GREY)
    frame.move_to(coins)
    g = VGroup(frame, coins)
    g.coins = coins
    return g


def lock_icon(size=0.5, color=GREY):
    body = _box(size, size * 0.75, color, r=0.06)
    shackle = Arc(radius=size * 0.3, start_angle=0, angle=PI, color=color, stroke_width=6).next_to(body, UP, buff=-0.02)
    return VGroup(shackle, body)


# ================================================================== island
def rai_stone(radius=1.0, color=STONE):
    ring = Annulus(inner_radius=radius * 0.22, outer_radius=radius, fill_color=color, fill_opacity=1, stroke_width=0)
    edge = Circle(radius=radius, stroke_color=ManimColor("#9E9787"), stroke_width=3)
    hole_edge = Circle(radius=radius * 0.22, stroke_color=ManimColor("#9E9787"), stroke_width=3)
    specks = VGroup(*[Dot(radius=radius * 0.025, color=ManimColor("#A8A090")).move_to(
        np.array([np.cos(a), np.sin(a), 0]) * radius * r) for a, r in zip(np.linspace(0, TAU, 14), np.tile([0.45, 0.7, 0.85], 5))])
    return VGroup(ring, edge, hole_edge, specks)


def palm_tree(height=3.0):
    trunk = VMobject(stroke_color=WOOD, stroke_width=14, fill_opacity=0)
    trunk.set_points_smoothly([ORIGIN, [0.15, height * 0.35, 0], [0.05, height * 0.7, 0], [0.3, height, 0]])
    top = np.array([0.3, height, 0])
    fronds = VGroup()
    for a in (0.3, 0.9, 1.6, 2.3, 2.9):
        end = top + np.array([np.cos(a), np.sin(a) * 0.4 - 0.35, 0]) * height * 0.38
        f = ArcBetweenPoints(top, end, angle=-0.9 if np.cos(a) > 0 else 0.9, color=LEAF, stroke_width=12)
        fronds.add(f)
    return VGroup(trunk, fronds).move_to(ORIGIN)


def wave_line(width=14, amp=0.08, freq=3.0, phase=0.0, color=SEA, stroke=4):
    xs = np.linspace(-width / 2, width / 2, 120)
    pts = [np.array([x, amp * np.sin(freq * x + phase), 0]) for x in xs]
    w = VMobject(stroke_color=color, stroke_width=stroke)
    w.set_points_smoothly(pts)
    return w


def hill(width=8, height=2.0, color=BG2):
    h = VMobject(fill_color=color, fill_opacity=1, stroke_width=0)
    pts = [np.array([x, height * np.exp(-(x / (width * 0.32)) ** 2), 0]) for x in np.linspace(-width / 2, width / 2, 40)]
    h.set_points_smoothly(pts)
    h.add_line_to(np.array([width / 2, -0.01, 0]))
    h.add_line_to(np.array([-width / 2, -0.01, 0]))
    h.add_line_to(pts[0])
    return h


def canoe(width=2.4, color=WOOD):
    hull = Polygon([-width / 2, 0.15, 0], [width / 2, 0.15, 0], [width * 0.38, -0.2, 0], [-width * 0.38, -0.2, 0],
                   fill_color=color, fill_opacity=1, stroke_width=0)
    outrigger = Line([-width * 0.3, -0.35, 0], [width * 0.3, -0.35, 0], color=ManimColor("#6B4423"), stroke_width=6)
    struts = VGroup(Line([-width * 0.2, -0.05, 0], [-width * 0.2, -0.35, 0], color=ManimColor("#6B4423"), stroke_width=3),
                    Line([width * 0.2, -0.05, 0], [width * 0.2, -0.35, 0], color=ManimColor("#6B4423"), stroke_width=3))
    return VGroup(outrigger, struts, hull)


def raft(width=3.0):
    logs = VGroup(*[RoundedRectangle(width=width, height=0.16, corner_radius=0.08, fill_color=WOOD, fill_opacity=1,
                                     stroke_color=ManimColor("#5A3A1B"), stroke_width=2) for _ in range(3)]).arrange(DOWN, buff=0.02)
    return logs


def seaweed(height=1.2, color=LEAF):
    s = VMobject(stroke_color=color, stroke_width=6)
    s.set_points_smoothly([np.array([0.12 * np.sin(y * 4), y, 0]) for y in np.linspace(0, height, 8)])
    return s


# ================================================================== goods
def bread(size=0.7):
    loaf = Ellipse(width=size * 1.4, height=size * 0.75, fill_color=ManimColor("#D49A5A"), fill_opacity=1, stroke_width=0)
    cuts = VGroup(*[Line(LEFT * 0.08 + DOWN * 0.08, RIGHT * 0.08 + UP * 0.08, color=ManimColor("#A8692E"), stroke_width=3).shift(RIGHT * x * size)
                    for x in (-0.3, 0, 0.3)])
    return VGroup(loaf, cuts)


def milk(size=0.7):
    body = Rectangle(width=size * 0.6, height=size, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    top = Polygon(body.get_corner(UL), body.get_corner(UR), body.get_top() + UP * size * 0.25, fill_color=ManimColor("#DDE3EA"),
                  fill_opacity=1, stroke_width=0)
    label = Rectangle(width=size * 0.6, height=size * 0.25, fill_color=BLUE, fill_opacity=1, stroke_width=0).move_to(body)
    return VGroup(body, top, label).move_to(ORIGIN)


def rice(size=0.7):
    sack = RoundedRectangle(width=size * 0.8, height=size, corner_radius=size * 0.2, fill_color=ManimColor("#EADBC8"),
                            fill_opacity=1, stroke_width=0)
    tie_ = Rectangle(width=size * 0.5, height=size * 0.08, fill_color=CLAY, fill_opacity=1, stroke_width=0).move_to(sack.get_top() + DOWN * size * 0.15)
    grains = VGroup(*[Ellipse(width=0.06, height=0.03, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(
        sack.get_center() + np.array([dx, dy, 0]) * size) for dx, dy in ((-0.15, -0.1), (0.1, 0), (0, -0.25), (0.15, -0.2))])
    return VGroup(sack, tie_, grains)


def fuel_can(size=0.7):
    body = RoundedRectangle(width=size * 0.75, height=size, corner_radius=0.06, fill_color=RED, fill_opacity=1, stroke_width=0)
    spout = Line(body.get_corner(UR) + LEFT * 0.08, body.get_corner(UR) + UP * size * 0.25 + RIGHT * 0.05, color=GREY, stroke_width=6)
    handle = Rectangle(width=size * 0.3, height=size * 0.08, fill_color=BG, fill_opacity=1, stroke_width=0).move_to(body.get_top() + DOWN * size * 0.15)
    return VGroup(body, spout, handle)


def apple(size=0.6):
    a = Circle(radius=size / 2, fill_color=RED, fill_opacity=1, stroke_width=0)
    stem = Line(a.get_top(), a.get_top() + UP * 0.12, color=WOOD, stroke_width=4)
    leaf = Ellipse(width=0.16, height=0.07, fill_color=LEAF, fill_opacity=1, stroke_width=0).move_to(a.get_top() + UP * 0.08 + RIGHT * 0.08)
    return VGroup(a, stem, leaf)


def eggs(size=0.7):
    box = Rectangle(width=size * 1.1, height=size * 0.35, fill_color=ManimColor("#C8B89A"), fill_opacity=1, stroke_width=0)
    es = VGroup(*[Ellipse(width=size * 0.25, height=size * 0.32, fill_color=WHITE, fill_opacity=1, stroke_width=0) for _ in range(3)]
                ).arrange(RIGHT, buff=0.04).next_to(box, UP, buff=-0.1)
    return VGroup(es, box)


def cheese(size=0.7):
    w = Polygon([-size / 2, -size * 0.3, 0], [size / 2, -size * 0.3, 0], [size / 2, size * 0.1, 0], [-size / 2, size * 0.3, 0],
                fill_color=GOLD, fill_opacity=1, stroke_width=0)
    holes = VGroup(*[Circle(radius=size * 0.06, fill_color=GOLD_DK, fill_opacity=1, stroke_width=0).shift(np.array([x, y, 0]) * size)
                     for x, y in ((-0.2, 0), (0.15, -0.1), (0.25, 0.08))])
    return VGroup(w, holes)


def coffee(size=0.7):
    jar = RoundedRectangle(width=size * 0.6, height=size * 0.85, corner_radius=0.08, fill_color=ManimColor("#5D4037"), fill_opacity=1, stroke_width=0)
    lid = Rectangle(width=size * 0.65, height=size * 0.15, fill_color=GREY, fill_opacity=1, stroke_width=0).next_to(jar, UP, buff=0)
    return VGroup(jar, lid)


def fish(size=0.8, color=ManimColor("#7FB3D5")):
    body = Ellipse(width=size, height=size * 0.42, fill_color=color, fill_opacity=1, stroke_width=0)
    tail = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(size * 0.22).rotate(-PI / 2).next_to(body, LEFT, buff=-0.05)
    eye = Dot(body.get_center() + RIGHT * size * 0.28 + UP * size * 0.05, radius=0.03, color=DARK)
    return VGroup(tail, body, eye)


def wheat(size=0.9):
    stalk = Line(DOWN * size / 2, UP * size / 2, color=GOLD_DK, stroke_width=4)
    grains = VGroup()
    for i, y in enumerate(np.linspace(0, size * 0.45, 5)):
        for s in (-1, 1):
            grains.add(Ellipse(width=0.1, height=0.18, fill_color=GOLD, fill_opacity=1, stroke_width=0)
                       .rotate(s * 0.5).move_to(UP * y + RIGHT * s * 0.07))
    return VGroup(stalk, grains)


def plough(size=1.0):
    beam = Line(LEFT * size * 0.6 + UP * size * 0.3, RIGHT * size * 0.4, color=WOOD, stroke_width=8)
    blade = Polygon(RIGHT * size * 0.3, RIGHT * size * 0.55 + DOWN * size * 0.3, RIGHT * size * 0.2 + DOWN * size * 0.2,
                    fill_color=GREY, fill_opacity=1, stroke_width=0)
    handle = Line(LEFT * size * 0.6 + UP * size * 0.3, LEFT * size * 0.75 + UP * size * 0.6, color=WOOD, stroke_width=6)
    return VGroup(beam, blade, handle)


def silk_bolt(size=0.9):
    roll = RoundedRectangle(width=size * 1.2, height=size * 0.5, corner_radius=size * 0.25, fill_color=ManimColor("#C0392B"),
                            fill_opacity=1, stroke_width=0)
    bands = VGroup(*[Line(UP * size * 0.25, DOWN * size * 0.25, color=GOLD, stroke_width=3).shift(RIGHT * x * size) for x in (-0.3, 0.3)])
    return VGroup(roll, bands)


def rice_basket(size=0.8):
    base = Polygon([-size * 0.5, size * 0.2, 0], [size * 0.5, size * 0.2, 0], [size * 0.38, -size * 0.3, 0], [-size * 0.38, -size * 0.3, 0],
                   fill_color=ManimColor("#A67C52"), fill_opacity=1, stroke_width=0)
    mound = Arc(radius=size * 0.5, start_angle=0, angle=PI, fill_color=ManimColor("#F5F0E6"), fill_opacity=1, stroke_width=0)
    mound.stretch(0.45, 1).next_to(base, UP, buff=-0.02)
    weave = VGroup(*[Line(LEFT * size * 0.42, RIGHT * size * 0.42, color=ManimColor("#7A5A3A"), stroke_width=2).shift(UP * y * size)
                     for y in (0.05, -0.12)])
    return VGroup(mound, base, weave)


def basket(width=2.4):
    body = Polygon([-width / 2, 0.4, 0], [width / 2, 0.4, 0], [width * 0.4, -0.45, 0], [-width * 0.4, -0.45, 0],
                   fill_color=ManimColor("#8E6B4A"), fill_opacity=1, stroke_color=ManimColor("#5E4430"), stroke_width=3)
    weave = VGroup(*[Line([-width / 2 + 0.05 + 0.04 * i, 0.4 - 0.28 * i, 0], [width / 2 - 0.05 - 0.04 * i, 0.4 - 0.28 * i, 0],
                          color=ManimColor("#5E4430"), stroke_width=2) for i in range(1, 3)])
    handle = Arc(radius=width * 0.42, start_angle=0.15, angle=PI - 0.3, color=ManimColor("#5E4430"), stroke_width=6).move_to(UP * (0.4 + width * 0.2))
    g = VGroup(handle, body, weave)
    g.rim_y = 0.4
    return g


def price_tag(text="$5", color=GOLD, size=SMALL, text_color=None):
    label = bold(text, size=size, color=text_color or DARK)
    body = _box(label.width + 0.35, label.height + 0.25, color, r=0.08)
    hole = Dot(body.get_left() + RIGHT * 0.1, radius=0.04, color=DARK)
    label.move_to(body).shift(RIGHT * 0.05)
    return VGroup(body, hole, label)


# ================================================================== measuring
def ruler(length=4.0, color=GOLD):
    body = _box(length, 0.42, color, r=0.04)
    ticks = VGroup()
    n = 20
    for i in range(n + 1):
        h = 0.2 if i % 5 == 0 else 0.1
        x = -length / 2 + length * i / n
        ticks.add(Line([x, 0.21, 0], [x, 0.21 - h, 0], color=DARK, stroke_width=2))
    g = VGroup(body, ticks)
    g.ticks = ticks
    return g


def table_prop(width=2.4):
    top = Rectangle(width=width, height=0.14, fill_color=WOOD, fill_opacity=1, stroke_width=0)
    legs = VGroup(*[Line(top.get_bottom() + RIGHT * x, top.get_bottom() + RIGHT * x + DOWN * 0.9, color=WOOD, stroke_width=8)
                    for x in (-width * 0.42, width * 0.42)])
    return VGroup(top, legs).move_to(ORIGIN)


def clock_face(radius=1.0):
    face = Circle(radius=radius, fill_color=BG2, fill_opacity=1, stroke_color=WHITE, stroke_width=4)
    ticks = VGroup(*[Line(UP * radius * 0.82, UP * radius * 0.95, color=WHITE, stroke_width=3).rotate(a, about_point=ORIGIN)
                     for a in np.linspace(0, TAU, 12, endpoint=False)])
    hour = Line(ORIGIN, UP * radius * 0.45, color=WHITE, stroke_width=6)
    minute = Line(ORIGIN, UP * radius * 0.75, color=GOLD, stroke_width=4)
    g = VGroup(face, ticks, hour, minute, Dot(radius=0.05, color=GOLD))
    g.minute, g.hour = minute, hour
    return g


def calendar_page(label="2026", width=1.4):
    page = _box(width, width * 1.1, WHITE, r=0.06)
    band = Rectangle(width=width, height=width * 0.28, fill_color=RED, fill_opacity=1, stroke_width=0).align_to(page, UP)
    rings = VGroup(*[Circle(radius=0.05, color=GREY, stroke_width=3).move_to(band.get_top() + RIGHT * x) for x in (-width * 0.25, width * 0.25)])
    num = bold(label, size=int(34 * width / 1.4), color=DARK).move_to(page.get_center() + DOWN * width * 0.12)
    g = VGroup(page, band, rings, num)
    g.num = num
    return g


def balance_scale(width=3.0):
    post = Line(DOWN * 1.2, UP * 0.9, color=GREY, stroke_width=8)
    base = _box(1.2, 0.15, GREY, r=0.04).move_to(DOWN * 1.25)
    beam = Line(LEFT * width / 2, RIGHT * width / 2, color=GREY, stroke_width=6).move_to(UP * 0.9)
    pans = VGroup()
    for s in (-1, 1):
        anchor = beam.get_center() + RIGHT * s * width / 2
        ropes = VGroup(Line(anchor, anchor + DOWN * 0.8 + LEFT * 0.35, color=GREY, stroke_width=2),
                       Line(anchor, anchor + DOWN * 0.8 + RIGHT * 0.35, color=GREY, stroke_width=2))
        pan = Arc(radius=0.4, start_angle=PI, angle=PI, color=GREY, stroke_width=5).move_to(anchor + DOWN * 0.9)
        pans.add(VGroup(ropes, pan))
    g = VGroup(base, post, beam, pans)
    g.beam, g.pans = beam, pans
    return g


def clay_tablet(width=1.6, rows=4):
    slab = _box(width, width * 1.25, CLAY, r=0.15, stroke=3, stroke_color=ManimColor("#8B5A2B"))
    marks = VGroup()
    rng = np.random.default_rng(3)
    for r in range(rows):
        y = slab.get_top()[1] - width * 0.25 - r * width * 0.25
        x = -width * 0.35
        while x < width * 0.33:
            w = Triangle(fill_color=ManimColor("#6B3E1E"), fill_opacity=1, stroke_width=0).scale(0.05 * width / 1.6)
            w.rotate(rng.choice([0, PI / 2, -PI / 2, PI])).move_to([x, y, 0])
            tail = Line([x, y, 0], [x + 0.09 * width / 1.6, y, 0], color=ManimColor("#6B3E1E"), stroke_width=2)
            marks.add(VGroup(w, tail))
            x += rng.uniform(0.12, 0.22) * width / 1.6
    g = VGroup(slab, marks)
    g.slab, g.marks = slab, marks
    return g


def shekel_weight(size=0.6):
    body = Polygon([-size * 0.35, -size * 0.3, 0], [size * 0.35, -size * 0.3, 0], [size * 0.25, size * 0.25, 0], [-size * 0.25, size * 0.25, 0],
                   fill_color=ManimColor("#BFC5CC"), fill_opacity=1, stroke_width=0)
    knob = Circle(radius=size * 0.1, fill_color=ManimColor("#BFC5CC"), fill_opacity=1, stroke_width=0).next_to(body, UP, buff=-0.02)
    return VGroup(knob, body)


def lydian_coin(radius=0.45):
    blob = Ellipse(width=radius * 2.1, height=radius * 1.8, fill_color=ManimColor("#D4B062"), fill_opacity=1,
                   stroke_color=GOLD_DK, stroke_width=3)
    head = Circle(radius=radius * 0.35, stroke_color=GOLD_DK, stroke_width=3).shift(LEFT * radius * 0.1)
    mane = VGroup(*[Line(ORIGIN, RIGHT * radius * 0.25, color=GOLD_DK, stroke_width=2).rotate(a).shift(head.get_center() + np.array([np.cos(a), np.sin(a), 0]) * radius * 0.35)
                    for a in np.linspace(0.5, 2.5, 5)])
    jaw = Arc(radius=radius * 0.2, start_angle=-PI / 2, angle=PI / 2, color=GOLD_DK, stroke_width=3).move_to(head.get_center() + RIGHT * radius * 0.35 + DOWN * radius * 0.1)
    return VGroup(blob, head, mane, jaw)


# ================================================================== diagrams
def t_account(width=10.0, height=4.6, left="BANK ASSETS", right="BANK LIABILITIES"):
    frame = _box(width, height, BG2, r=0.15)
    head_l = _box(width / 2 - 0.15, 0.8, BLUE, r=0.08).move_to(frame.get_corner(UL) + np.array([width / 4, -0.55, 0]))
    head_r = _box(width / 2 - 0.15, 0.8, BLUE, r=0.08).move_to(frame.get_corner(UR) + np.array([-width / 4, -0.55, 0]))
    lab_l = bold(left, size=BODY).move_to(head_l)
    lab_r = bold(right, size=BODY).move_to(head_r)
    divider = Line(frame.get_top() + DOWN * 1.1, frame.get_bottom() + UP * 0.3, color=GREY, stroke_width=3)
    g = VGroup(frame, head_l, head_r, lab_l, lab_r, divider)
    g.left_slot = frame.get_center() + LEFT * width / 4 + UP * 0.2
    g.right_slot = frame.get_center() + RIGHT * width / 4 + UP * 0.2
    g.left_total = frame.get_center() + LEFT * width / 4 + DOWN * (height / 2 - 0.6)
    g.right_total = frame.get_center() + RIGHT * width / 4 + DOWN * (height / 2 - 0.6)
    return g


def chain(start, end, link_w=0.42, color=GOLD, stroke=5):
    """A chain of alternating links from start to end."""
    start, end = np.array(start, float), np.array(end, float)
    vec = end - start
    length = np.linalg.norm(vec)
    n = max(2, int(length / (link_w * 0.75)))
    ang = np.arctan2(vec[1], vec[0])
    links = VGroup()
    for i in range(n):
        p = start + vec * (i + 0.5) / n
        if i % 2 == 0:
            l = Ellipse(width=link_w, height=link_w * 0.5, stroke_color=color, stroke_width=stroke)
        else:
            l = Line(LEFT * link_w * 0.4, RIGHT * link_w * 0.4, color=color, stroke_width=stroke + 3)
        links.add(l.rotate(ang).move_to(p))
    return links


def world_map(scale=1.0, color=BG3, outline=GREY):
    """Very simplified continents on a ~12x6 unit canvas (equirectangular-ish)."""
    shapes = {
        "north_america": [(-6.0, 2.6), (-4.6, 2.9), (-3.2, 2.6), (-2.6, 1.6), (-3.4, 0.9), (-3.9, 0.3), (-4.4, 0.4), (-5.0, 1.2), (-5.9, 1.6)],
        "south_america": [(-3.6, 0.1), (-2.7, -0.2), (-2.2, -0.9), (-2.7, -2.0), (-3.2, -2.8), (-3.5, -1.8), (-3.8, -0.8)],
        "europe": [(-0.9, 2.5), (0.6, 2.7), (1.2, 2.1), (0.7, 1.5), (-0.1, 1.4), (-0.8, 1.7)],
        "africa": [(-0.9, 1.2), (0.6, 1.3), (1.4, 0.4), (1.2, -0.8), (0.6, -2.1), (0.1, -2.2), (-0.2, -0.8), (-1.0, 0.2)],
        "asia": [(1.2, 2.8), (3.6, 3.0), (5.4, 2.4), (5.2, 1.3), (4.4, 0.4), (3.4, -0.1), (2.5, 0.6), (1.6, 1.0), (1.2, 1.6)],
        "australia": [(3.9, -1.3), (5.2, -1.2), (5.6, -2.0), (4.9, -2.6), (4.0, -2.3)],
    }
    g = VGroup()
    named = {}
    for name, pts in shapes.items():
        poly = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=color, fill_opacity=1,
                       stroke_color=outline, stroke_width=1.5)
        poly.round_corners(radius=0.18)
        named[name] = poly
        g.add(poly)
    g.scale(scale)
    g.named = named
    return g


def map_point(m, lon_lat):
    """Convert a rough (x, y) on the unscaled map canvas to scene coords for map m."""
    x, y = lon_lat
    canvas_center = np.array([-0.2, 0.1, 0])   # centre of the unscaled continent extents
    return m.get_center() + (np.array([x, y, 0]) - canvas_center) * (m.width / 11.6)


def ship(width=1.2, color=GREY):
    hull = Polygon([-width / 2, 0, 0], [width / 2, 0, 0], [width * 0.38, -width * 0.18, 0], [-width * 0.42, -width * 0.18, 0],
                   fill_color=color, fill_opacity=1, stroke_width=0)
    cabin = Rectangle(width=width * 0.3, height=width * 0.15, fill_color=WHITE, fill_opacity=1, stroke_width=0).next_to(hull, UP, buff=0).shift(LEFT * width * 0.1)
    stack = Rectangle(width=width * 0.08, height=width * 0.18, fill_color=RED, fill_opacity=1, stroke_width=0).next_to(cabin, UP, buff=0)
    return VGroup(hull, cabin, stack)


def document_icon(title_lines=("BANK OF ENGLAND", "QUARTERLY BULLETIN", "2014"), width=2.6):
    page = _box(width, width * 1.3, WHITE, r=0.06)
    fold = Polygon(page.get_corner(UR), page.get_corner(UR) + LEFT * 0.35, page.get_corner(UR) + DOWN * 0.35,
                   fill_color=GREY, fill_opacity=1, stroke_width=0)
    titles = VGroup(*[bold(t, size=18, color=DARK) for t in title_lines]).arrange(DOWN, buff=0.08)
    titles.move_to(page.get_top() + DOWN * 0.6)
    lines = VGroup(*[Line(LEFT * width * 0.38, RIGHT * width * (0.38 - 0.1 * (i % 2)), color=GREY, stroke_width=2) for i in range(7)]
                   ).arrange(DOWN, buff=0.17, aligned_edge=LEFT).next_to(titles, DOWN, buff=0.3)
    return VGroup(page, fold, titles, lines)


def shield(size=0.6, color=BLUE):
    s = Polygon([-size / 2, size / 2, 0], [size / 2, size / 2, 0], [size / 2, 0, 0], [0, -size * 0.6, 0], [-size / 2, 0, 0],
                fill_color=color, fill_opacity=1, stroke_width=0)
    s.round_corners(radius=0.05)
    return VGroup(s)


def drop(size=0.6, color=TEAL):
    d = VMobject(fill_color=color, fill_opacity=1, stroke_width=0)
    d.set_points_smoothly([[0, size * 0.55, 0], [size * 0.3, 0, 0], [0, -size * 0.35, 0], [-size * 0.3, 0, 0], [0, size * 0.55, 0]])
    return VGroup(d)


def warning(size=0.6, color=ORANGE):
    t = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(size * 0.6)
    mark = bold("!", size=int(size * 50), color=DARK).move_to(t.get_center() + DOWN * size * 0.05)
    return VGroup(t, mark)


def person_q(size=0.6, color=GREEN):
    head = Circle(radius=size * 0.2, fill_color=color, fill_opacity=1, stroke_width=0).shift(UP * size * 0.2)
    body = Arc(radius=size * 0.32, start_angle=0, angle=PI, fill_color=color, fill_opacity=1, stroke_width=0).shift(DOWN * size * 0.3)
    q = bold("?", size=int(size * 40), color=WHITE).next_to(head, RIGHT, buff=0.02).shift(UP * 0.1)
    return VGroup(head, body, q)


def percent_dial(size=0.6, color=GOLD):
    ring = Circle(radius=size * 0.45, stroke_color=color, stroke_width=5)
    p = bold("%", size=int(size * 45), color=color)
    return VGroup(ring, p)


def gavel(size=0.6, color=WOOD):
    head = RoundedRectangle(width=size * 0.7, height=size * 0.3, corner_radius=0.05, fill_color=color, fill_opacity=1, stroke_width=0).rotate(0.6)
    handle = Line(ORIGIN, DR * size * 0.55, color=color, stroke_width=6)
    block = Rectangle(width=size * 0.6, height=size * 0.12, fill_color=color, fill_opacity=1, stroke_width=0).shift(DOWN * size * 0.45 + LEFT * size * 0.1)
    return VGroup(handle, head.shift(UP * size * 0.05), block)


def jar(width=1.6, color=BLUE, fill=0.55):
    glass = RoundedRectangle(width=width, height=width * 1.3, corner_radius=0.2, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
    lid = _box(width * 0.85, width * 0.15, GREY, r=0.04).next_to(glass, UP, buff=0)
    content = RoundedRectangle(width=width - 0.12, height=(width * 1.3 - 0.12) * fill, corner_radius=0.15,
                               fill_color=color, fill_opacity=0.85, stroke_width=0).align_to(glass, DOWN).shift(UP * 0.06)
    g = VGroup(content, glass, lid)
    g.glass, g.content = glass, content
    return g


def plant(size=0.8, color=GREEN):
    stem = Line(DOWN * size * 0.4, UP * size * 0.3, color=color, stroke_width=5)
    leaves = VGroup(Ellipse(width=size * 0.45, height=size * 0.2, fill_color=color, fill_opacity=1, stroke_width=0).rotate(0.5).move_to(UP * size * 0.1 + RIGHT * size * 0.18),
                    Ellipse(width=size * 0.45, height=size * 0.2, fill_color=color, fill_opacity=1, stroke_width=0).rotate(-0.5).move_to(UP * size * 0.25 + LEFT * size * 0.18))
    return VGroup(stem, leaves)


def lightbulb(size=0.8, color=GOLD):
    bulb = Circle(radius=size * 0.35, fill_color=color, fill_opacity=1, stroke_width=0).shift(UP * size * 0.12)
    base = _box(size * 0.3, size * 0.25, GREY, r=0.03).next_to(bulb, DOWN, buff=-0.05)
    rays = VGroup(*[Line(UP * size * 0.5, UP * size * 0.65, color=color, stroke_width=3).rotate(a, about_point=bulb.get_center())
                    for a in np.linspace(-1.2, 1.2, 5)])
    return VGroup(rays, bulb, base)


def bank_icon(size=0.8, color=BLUE):
    return bank_building(size, color)


def cash_box(width=1.6):
    box = _box(width, width * 0.6, ManimColor("#5D6D7E"), r=0.08)
    lid = _box(width * 1.04, width * 0.14, ManimColor("#4A5867"), r=0.04).next_to(box, UP, buff=0)
    notes = VGroup(*[banknote("$", width=width * 0.5).rotate(r) for r in (0.15, -0.1)]).next_to(lid, UP, buff=-0.15)
    return VGroup(notes, box, lid)


def crown(size=0.8, color=GOLD):
    c = Polygon([-size / 2, -size * 0.25, 0], [size / 2, -size * 0.25, 0], [size / 2, size * 0.25, 0], [size * 0.25, 0, 0],
                [0, size * 0.32, 0], [-size * 0.25, 0, 0], [-size / 2, size * 0.25, 0], fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(c)


def gold_bag(size=0.7):
    bag = VMobject(fill_color=ManimColor("#8D6E63"), fill_opacity=1, stroke_width=0)
    bag.set_points_smoothly([[0, size * 0.35, 0], [size * 0.45, -size * 0.1, 0], [0, -size * 0.45, 0], [-size * 0.45, -size * 0.1, 0], [0, size * 0.35, 0]])
    tie_ = Rectangle(width=size * 0.3, height=size * 0.08, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(UP * size * 0.32)
    sign = bold("£", size=int(size * 40), color=GOLD).move_to(DOWN * size * 0.08)
    return VGroup(bag, tie_, sign)


def printing_press(width=2.4):
    frame = _box(width, width * 0.7, ManimColor("#4A4E69"), r=0.06)
    plate = _box(width * 0.7, width * 0.12, GREY, r=0.03).move_to(frame.get_top() + DOWN * width * 0.15)
    sheet = _box(width * 0.6, width * 0.25, NOTE_GREEN, r=0.02).move_to(frame.get_bottom() + UP * width * 0.18)
    g = VGroup(frame, plate, sheet)
    g.plate, g.sheet = plate, sheet
    return g


def fence(width=6.0, height=0.8, color=GREY):
    posts = VGroup(*[Line(DOWN * height / 2, UP * height / 2, color=color, stroke_width=5).shift(RIGHT * x)
                     for x in np.linspace(-width / 2, width / 2, 13)])
    rails = VGroup(*[Line(LEFT * width / 2, RIGHT * width / 2, color=color, stroke_width=4).shift(UP * y) for y in (height * 0.25, -height * 0.2)])
    return VGroup(posts, rails)


def sun_icon(radius=0.35, color=GOLD):
    core = Circle(radius=radius, fill_color=color, fill_opacity=1, stroke_width=0)
    rays = VGroup(*[Line(UP * radius * 1.3, UP * radius * 1.7, color=color, stroke_width=4).rotate(a, about_point=ORIGIN)
                    for a in np.linspace(0, TAU, 8, endpoint=False)])
    return VGroup(core, rays)


def skyline(width=14, color=BG2, seed=5):
    rng = np.random.default_rng(seed)
    blds = VGroup()
    x = -width / 2
    while x < width / 2:
        w = rng.uniform(0.6, 1.4)
        h = rng.uniform(1.0, 3.2)
        b = Rectangle(width=w, height=h, fill_color=color, fill_opacity=1, stroke_width=0)
        b.move_to([x + w / 2, h / 2, 0])
        wins = VGroup(*[Square(side_length=0.08, fill_color=GOLD, fill_opacity=rng.uniform(0.15, 0.6), stroke_width=0)
                        .move_to([x + w / 2 + dx, dy, 0]) for dx in (-w * 0.25, w * 0.25) for dy in np.arange(0.4, h - 0.2, 0.45)])
        blds.add(VGroup(b, wins))
        x += w + 0.05
    return blds.move_to(ORIGIN)


def shop_backdrop(wall=BG2, sign="GROCERY"):
    """A simple shop interior: back wall, shelves with goods, a counter and a sign."""
    wall_r = Rectangle(width=16, height=9, fill_color=wall, fill_opacity=1, stroke_width=0)
    floor = Rectangle(width=16, height=2.0, fill_color=ManimColor("#1A2438"), fill_opacity=1, stroke_width=0).move_to(DOWN * 3.5)
    shelves = VGroup()
    for y in (1.6, 0.4):
        board = Rectangle(width=6.0, height=0.12, fill_color=WOOD, fill_opacity=1, stroke_width=0).move_to([3.6, y, 0])
        items = VGroup(*[f(0.5) for f in (apple, milk, rice, coffee, cheese, bread)]).arrange(RIGHT, buff=0.35)
        items.next_to(board, UP, buff=0.02)
        shelves.add(VGroup(board, items))
    counter = _box(5.0, 1.6, ManimColor("#3B2F2F"), r=0.05).move_to([-3.5, -1.8, 0])
    top = Rectangle(width=5.3, height=0.15, fill_color=WOOD, fill_opacity=1, stroke_width=0).next_to(counter, UP, buff=0)
    sign_t = bold(sign, size=BODY, color=GOLD)
    sign_b = _box(sign_t.width + 0.6, sign_t.height + 0.35, BG, r=0.08, stroke=2, stroke_color=GOLD).move_to(sign_t)
    sign_g = VGroup(sign_b, sign_t).move_to([-3.5, 2.9, 0])
    g = VGroup(wall_r, floor, shelves, counter, top, sign_g)
    g.counter_top = top
    g.shelves = shelves
    return g
