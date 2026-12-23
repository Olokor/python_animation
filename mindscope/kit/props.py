"""Sets and props. Every builder returns a VGroup positioned at ORIGIN."""
import numpy as np
from manim import (
    VGroup, VMobject, Line, Circle, Ellipse, Dot, Polygon, RoundedRectangle,
    Rectangle, Square, Triangle, Arc, ArcBetweenPoints, Annulus, AnnularSector,
    Sector, DashedLine, CapStyleType, DEGREES, PI, TAU, ORIGIN, UP, DOWN, LEFT,
    RIGHT, UL, UR, DL, DR, ManimColor, BOLD, NORMAL,
)
from .style import *


def _rr(w, h, r, fill, stroke=0, sc=None, op=1.0):
    return RoundedRectangle(corner_radius=r, width=w, height=h, fill_color=fill,
                            fill_opacity=op, stroke_width=stroke, stroke_color=sc or fill)


def _rect(w, h, fill, op=1.0, stroke=0, sc=None):
    return Rectangle(width=w, height=h, fill_color=fill, fill_opacity=op,
                     stroke_width=stroke, stroke_color=sc or fill)


def glow(radius=1.0, color=WARM, opacity=0.12, layers=6):
    """Soft radial glow: stacked circles, faint at the edge, stronger at the core."""
    g = VGroup()
    for i in range(layers):
        r = radius * (1 - i / layers)
        g.add(Circle(radius=r, fill_color=color, fill_opacity=opacity / layers * 1.6, stroke_width=0))
    return g


# =============================================================== money
def banknote(w=0.46, color=MONEY_IN):
    h = w * 0.5
    g = VGroup(
        _rr(w, h, 0.03, color.darker(0.15)),
        _rr(w * 0.86, h * 0.72, 0.02, color.darker(0.15), stroke=1.4, sc=color.lighter(0.4)),
        Circle(radius=h * 0.24, fill_color=color.lighter(0.35), fill_opacity=1, stroke_width=0),
    )
    return g


def coin(r=0.16, color=GOLD):
    return VGroup(
        Circle(radius=r, fill_color=color, fill_opacity=1, stroke_color=GOLD_DEEP, stroke_width=2),
        Circle(radius=r * 0.66, stroke_color=GOLD_DEEP, stroke_width=1.6),
    )


def coin_stack(n, r=0.22, color=GOLD):
    g = VGroup()
    for i in range(n):
        e = Ellipse(width=r * 2, height=r * 0.7, fill_color=color, fill_opacity=1,
                    stroke_color=GOLD_DEEP, stroke_width=1.5)
        e.shift(UP * i * r * 0.32)
        g.add(e)
    return g


def wallet(color=ALEX, label=None, w=1.4):
    h = w * 0.68
    body_ = _rr(w, h, 0.12, color.darker(0.25))
    flap = _rr(w * 0.48, h * 0.42, 0.08, color).move_to(body_.get_right() + LEFT * w * 0.2)
    clasp = Circle(radius=h * 0.07, fill_color=TEXT, fill_opacity=1, stroke_width=0).move_to(flap.get_center() + RIGHT * w * 0.12)
    stitch = RoundedRectangle(corner_radius=0.09, width=w * 0.9, height=h * 0.86,
                              stroke_color=color.lighter(0.3), stroke_width=1.5, fill_opacity=0)
    stitch.set_stroke(opacity=0.5)
    g = VGroup(body_, stitch, flap, clasp)
    if label:
        t = body(label, 20, TEXT, weight=BOLD).next_to(body_, DOWN, buff=0.14)
        g.add(t)
    return g


def receipt(label, amount, w=1.7, color=MONEY_OUT):
    h = 0.95
    pts = [[-w / 2, h / 2, 0], [w / 2, h / 2, 0]]
    n = 9
    for i in range(n + 1):
        x = w / 2 - i * w / n
        y = -h / 2 + (0.07 if i % 2 else 0)
        pts.append([x, y, 0])
    paper = Polygon(*pts, fill_color=CREAM, fill_opacity=1, stroke_width=0)
    t1 = body(label.upper(), 17, INK, weight=BOLD).move_to(paper).shift(UP * 0.2)
    t2 = mono(money(-amount, signed=True), 24, color).next_to(t1, DOWN, buff=0.1)
    fit_width(t1, w * 0.85)
    line = Line([-w * 0.38, 0.07, 0], [w * 0.38, 0.07, 0], stroke_color=MUTED, stroke_width=1)
    line.set_stroke(opacity=0.5)
    return VGroup(paper, t1, line, t2)


# =============================================================== devices
def phone(w=2.2, h=4.2, frame=ManimColor("#0B0F17")):
    body_ = _rr(w, h, 0.28, frame, stroke=2, sc=LINE)
    screen = _rr(w - 0.18, h - 0.32, 0.2, PANEL)
    notch = _rr(0.5, 0.08, 0.04, frame).move_to(screen.get_top() + DOWN * 0.12)
    g = VGroup(body_, screen, notch)
    g.screen = screen
    return g


def bank_screen(ph, balance="$2,500.00", name="MyBank", accent=ALEX):
    s = ph.screen
    top = s.get_top()
    hdr = body(name, 20, TEXT, weight=BOLD).move_to(top + DOWN * 0.42)
    dot = Circle(radius=0.08, fill_color=accent, fill_opacity=1, stroke_width=0).next_to(hdr, LEFT, buff=0.1)
    lab = body("Available balance", 15, MUTED).move_to(top + DOWN * 0.95)
    bal = mono(balance, 34, TEXT).move_to(top + DOWN * 1.35)
    sep = Line(s.get_left() + RIGHT * 0.2, s.get_right() + LEFT * 0.2, stroke_color=LINE, stroke_width=1.2).move_to(top + DOWN * 1.78)
    g = VGroup(dot, hdr, lab, bal, sep)
    g.balance = bal
    return g


def notification(title, amount_text, color=MONEY_IN, w=3.2, icon_color=None):
    card = _rr(w, 0.66, 0.16, PANEL_HI, stroke=1, sc=LINE)
    ic = Circle(radius=0.17, fill_color=icon_color or color, fill_opacity=1, stroke_width=0).move_to(card.get_left() + RIGHT * 0.34)
    t = body(title, 17, TEXT, weight=BOLD).next_to(ic, RIGHT, buff=0.16)
    a = mono(amount_text, 20, color).move_to(card.get_right() + LEFT * 0.22, aligned_edge=RIGHT)
    fit_width(t, max(0.4, w - 0.85 - a.width))
    t.next_to(ic, RIGHT, buff=0.16)
    return VGroup(card, ic, t, a)


def laptop(w=2.2, screen_color=PANEL_HI):
    lid = _rr(w, w * 0.62, 0.08, ManimColor("#1D2433"), stroke=2, sc=LINE)
    scr = _rr(w * 0.9, w * 0.52, 0.04, screen_color).move_to(lid)
    base = Polygon([-w * 0.62, 0, 0], [w * 0.62, 0, 0], [w * 0.55, 0.12, 0], [-w * 0.55, 0.12, 0],
                   fill_color=STEEL, fill_opacity=1, stroke_width=0)
    base.next_to(lid, DOWN, buff=0)
    g = VGroup(lid, scr, base)
    g.screen = scr
    return g


def alarm_clock(text="6:00"):
    body_ = _rr(1.5, 0.95, 0.22, ManimColor("#20283A"), stroke=2, sc=LINE)
    disp = _rr(1.2, 0.6, 0.08, BG_DEEP).move_to(body_)
    t = mono(text, 34, MONEY_OUT).move_to(disp)
    feet = VGroup(_rr(0.16, 0.1, 0.03, LINE).move_to(body_.get_corner(DL) + RIGHT * 0.28 + DOWN * 0.03),
                  _rr(0.16, 0.1, 0.03, LINE).move_to(body_.get_corner(DR) + LEFT * 0.28 + DOWN * 0.03))
    g = VGroup(feet, body_, disp, t)
    g.digits = t
    return g


def gps(text="ROUTE NOT FOUND", color=MONEY_OUT):
    body_ = _rr(4.4, 2.8, 0.25, ManimColor("#0B0F17"), stroke=2, sc=LINE)
    scr = _rr(4.0, 2.4, 0.15, ManimColor("#13203A")).move_to(body_)
    roads = VGroup(
        Line(scr.get_left() + UP * 0.5, scr.get_right() + DOWN * 0.3, stroke_color=STEEL, stroke_width=10),
        Line(scr.get_bottom() + LEFT * 0.8, scr.get_top() + RIGHT * 0.4, stroke_color=STEEL, stroke_width=10),
    )
    roads.set_stroke(opacity=0.45)
    arrow = Triangle(fill_color=BLUE, fill_opacity=1, stroke_width=0).scale(0.16).move_to(scr.get_center() + DOWN * 0.45)
    banner = _rr(3.4, 0.6, 0.1, PANEL).move_to(scr.get_top() + DOWN * 0.45)
    t = mono(text, 26, color).move_to(banner)
    fit_width(t, 3.2)
    g = VGroup(body_, scr, roads, arrow, banner, t)
    g.label = t
    g.banner = banner
    g.arrow = arrow
    return g


# =============================================================== rooms
def window_city(w=2.6, h=2.0, lit=0.35, seed=3):
    rng = np.random.default_rng(seed)
    frame = _rr(w + 0.16, h + 0.16, 0.06, WOOD_DARK)
    sky = _rect(w, h, SKY_NIGHT)
    city = VGroup()
    x = -w / 2
    while x < w / 2 - 0.1:
        bw = rng.uniform(0.25, 0.5)
        bh = rng.uniform(0.4, h * 0.85)
        b = _rect(bw, bh, ManimColor("#1C2840")).move_to([x + bw / 2, -h / 2 + bh / 2, 0])
        city.add(b)
        for wy in np.arange(-h / 2 + 0.15, -h / 2 + bh - 0.1, 0.22):
            if rng.random() < lit:
                city.add(_rect(0.06, 0.08, WINDOW_LIT, op=0.8).move_to([x + bw / 2 + rng.uniform(-0.08, 0.08), wy, 0]))
        x += bw + 0.04
    bar_v = _rect(0.06, h, WOOD_DARK)
    bar_h = _rect(w, 0.06, WOOD_DARK)
    return VGroup(frame, sky, city, bar_v, bar_h)


def bed(w=4.2, color=ManimColor("#2F3A55")):
    frame = _rr(w, 0.55, 0.1, WOOD).shift(DOWN * 0.3)
    mattress = _rr(w - 0.2, 0.42, 0.14, ManimColor("#D7DCE6")).shift(UP * 0.12)
    head_b = _rr(0.3, 1.5, 0.1, WOOD_DARK).move_to([-w / 2 + 0.1, 0.3, 0])
    pillow = _rr(0.9, 0.36, 0.16, TEXT).move_to([-w / 2 + 0.75, 0.48, 0])
    blanket = _rr(w * 0.66, 0.5, 0.18, color).move_to([w * 0.13, 0.32, 0])
    legs = VGroup(_rect(0.12, 0.3, WOOD_DARK).move_to([-w / 2 + 0.25, -0.65, 0]),
                  _rect(0.12, 0.3, WOOD_DARK).move_to([w / 2 - 0.25, -0.65, 0]))
    g = VGroup(legs, frame, head_b, mattress, pillow)
    g.blanket = blanket
    return g


def room(warm=False, w=16, h=9):
    wall = _rect(w, h * 0.72, ManimColor("#1B2438") if not warm else ManimColor("#2A2632")).shift(UP * h * 0.14)
    floor = _rect(w, h * 0.28, ManimColor("#151C2B") if not warm else ManimColor("#221D25")).shift(DOWN * h * 0.36)
    skirting = _rect(w, 0.1, LINE).move_to(floor.get_top())
    g = VGroup(wall, floor, skirting)
    if warm:
        glow_ = glow(3.6, WARM, 0.12).shift(LEFT * 4.6 + UP * 1.2)
        g.add(glow_)
    return g


def floor_lamp(on=True):
    pole = _rect(0.07, 2.4, STEEL)
    shade = Polygon([-0.4, 0, 0], [0.4, 0, 0], [0.25, 0.55, 0], [-0.25, 0.55, 0], fill_color=WARM if on else LINE,
                    fill_opacity=1, stroke_width=0).next_to(pole, UP, buff=0)
    base = _rr(0.6, 0.1, 0.04, STEEL).next_to(pole, DOWN, buff=0)
    g = VGroup(pole, base, shade)
    if on:
        g.add(glow(1.4, WARM, 0.25).move_to(shade))
    return g


def plant(scale=1.0):
    pot = Polygon([-0.25, 0, 0], [0.25, 0, 0], [0.19, -0.4, 0], [-0.19, -0.4, 0], fill_color=ManimColor("#B5643C"),
                  fill_opacity=1, stroke_width=0)
    leaves = VGroup(*[
        Ellipse(width=0.22, height=0.6, fill_color=ManimColor("#3FA66A"), fill_opacity=1, stroke_width=0)
        .rotate(a * DEGREES).move_to([np.sin(a * DEGREES) * -0.18, 0.28 + np.cos(a * DEGREES) * 0.06, 0])
        for a in (-40, -15, 15, 40)
    ])
    return VGroup(leaves, pot).scale(scale)


def desk(w=3.4):
    top = _rr(w, 0.14, 0.04, WOOD)
    l1 = _rect(0.12, 1.2, WOOD_DARK).move_to([-w / 2 + 0.25, -0.67, 0])
    l2 = _rect(0.12, 1.2, WOOD_DARK).move_to([w / 2 - 0.25, -0.67, 0])
    front = _rr(w - 0.3, 0.9, 0.05, WOOD_DARK).move_to([0, -0.55, 0])
    return VGroup(l1, l2, front, top)


def calendar_page(text="MON", w=1.0):
    pg = _rr(w, w * 1.1, 0.06, CREAM)
    band = _rect(w, w * 0.28, MONEY_OUT).move_to(pg.get_top() + DOWN * w * 0.14)
    t = body(text, 22, INK, weight=BOLD).move_to(pg.get_center() + DOWN * w * 0.12)
    return VGroup(pg, band, t)


# =============================================================== city
def skyline(width=30, seed=1, color=ManimColor("#162036"), hmin=1.0, hmax=3.4, lit=0.0, win=WINDOW_LIT):
    rng = np.random.default_rng(seed)
    g = VGroup()
    x = -width / 2
    while x < width / 2:
        bw = rng.uniform(0.6, 1.5)
        bh = rng.uniform(hmin, hmax)
        g.add(_rect(bw, bh, color).move_to([x + bw / 2, bh / 2, 0]))
        if lit > 0:
            for wy in np.arange(0.3, bh - 0.2, 0.36):
                for wx in np.arange(x + 0.18, x + bw - 0.12, 0.28):
                    if rng.random() < lit:
                        g.add(_rect(0.1, 0.13, win, op=0.75).move_to([wx, wy, 0]))
        x += bw + rng.uniform(0.02, 0.2)
    return g


def street_layers(width=36):
    far = skyline(width, seed=2, color=ManimColor("#121B2E"), hmin=2.0, hmax=4.6, lit=0.06)
    mid = skyline(width, seed=5, color=ManimColor("#1A2540"), hmin=1.0, hmax=3.0, lit=0.12)
    road = _rect(width, 1.4, ManimColor("#121722"))
    pave = _rect(width, 0.5, ManimColor("#252C3C"))
    lines = VGroup(*[_rect(0.7, 0.07, ManimColor("#3B455C")).move_to([x, 0, 0]) for x in np.arange(-width / 2, width / 2, 1.8)])
    lamps = VGroup()
    for x in np.arange(-width / 2 + 1, width / 2, 4.5):
        pole = _rect(0.07, 2.6, ManimColor("#2D364B")).move_to([x, 1.3, 0])
        head_ = _rr(0.5, 0.1, 0.04, ManimColor("#2D364B")).move_to([x + 0.2, 2.6, 0])
        gl = glow(0.9, WINDOW_LIT, 0.18).move_to([x + 0.3, 2.45, 0])
        lamps.add(VGroup(pole, head_, gl))
    return far, mid, VGroup(road, lines.move_to(road), pave.next_to(road, UP, buff=0)), lamps


def shopfront(name="SHOP", color=ALEX, w=3.2, h=2.8, sign_color=None):
    wall = _rect(w, h, ManimColor("#222C42"))
    sign = _rr(w * 0.86, 0.5, 0.06, sign_color or PANEL).move_to(wall.get_top() + DOWN * 0.38)
    st = body(name, 20, TEXT, weight=BOLD).move_to(sign)
    fit_width(st, w * 0.8)
    stripes = VGroup()
    n = 7
    sw = w / n
    for i in range(n):
        stripes.add(Polygon([-w / 2 + i * sw, 0, 0], [-w / 2 + (i + 1) * sw, 0, 0],
                            [-w / 2 + (i + 1) * sw - 0.05, -0.45, 0], [-w / 2 + i * sw + 0.05, -0.45, 0],
                            fill_color=color if i % 2 == 0 else TEXT, fill_opacity=1, stroke_width=0))
    stripes.move_to(wall.get_top() + DOWN * 0.95)
    win = _rr(w * 0.48, h * 0.38, 0.05, ManimColor("#2E3E5E")).move_to(wall.get_bottom() + UP * h * 0.3 + LEFT * w * 0.2)
    door = _rr(w * 0.26, h * 0.5, 0.05, WOOD_DARK).move_to(wall.get_bottom() + UP * h * 0.25 + RIGHT * w * 0.3)
    knob = Dot(door.get_center() + LEFT * w * 0.08, radius=0.04, color=GOLD)
    g = VGroup(wall, sign, st, stripes, win, door, knob)
    g.window = win
    g.door = door
    g.sign = sign
    g.sign_text = st
    return g


def market_stall(color=GOLD, w=2.2):
    roof = VGroup(*[
        Polygon([-w / 2 + i * w / 5, 0, 0], [-w / 2 + (i + 1) * w / 5, 0, 0], [-w / 2 + (i + 1) * w / 5, -0.38, 0],
                [-w / 2 + i * w / 5, -0.3, 0], fill_color=color if i % 2 == 0 else CREAM, fill_opacity=1, stroke_width=0)
        for i in range(5)
    ]).shift(UP * 1.6)
    poles = VGroup(_rect(0.07, 1.6, WOOD_DARK).move_to([-w / 2 + 0.08, 0.8, 0]),
                   _rect(0.07, 1.6, WOOD_DARK).move_to([w / 2 - 0.08, 0.8, 0]))
    table = _rr(w, 0.65, 0.04, WOOD).move_to([0, 0.33, 0])
    goods = VGroup(*[Circle(radius=0.11, fill_color=c, fill_opacity=1, stroke_width=0).move_to([x, 0.77, 0])
                     for x, c in zip(np.linspace(-w / 2 + 0.3, w / 2 - 0.3, 6),
                                     [MONEY_OUT, GOLD, MONEY_IN, WARM, MONEY_OUT, GOLD])])
    return VGroup(poles, roof, table, goods)


def office_tower(floors=6, w=2.4, lit=True, color=ManimColor("#22304C")):
    g = VGroup()
    fh = 0.42
    for i in range(floors):
        f = _rect(w, fh - 0.04, color).move_to([0, i * fh + fh / 2, 0])
        g.add(f)
        if lit:
            for x in np.linspace(-w / 2 + 0.3, w / 2 - 0.3, 5):
                g.add(_rect(0.22, 0.18, WINDOW_LIT, op=0.7).move_to([x, i * fh + fh / 2, 0]))
    return g


def floor_block(w=2.4, color=ManimColor("#22304C")):
    fh = 0.42
    g = VGroup(_rect(w, fh - 0.04, color))
    for x in np.linspace(-w / 2 + 0.3, w / 2 - 0.3, 5):
        g.add(_rect(0.22, 0.18, WINDOW_LIT, op=0.7).move_to([x, 0, 0]))
    return g


# =============================================================== buildings
def house(color=ManimColor("#2D3B5C"), roof=ManimColor("#8E3B46"), w=2.6, h=1.9, lit=True, door_color=WOOD):
    walls = _rect(w, h, color)
    rf = Polygon([-w / 2 - 0.25, h / 2, 0], [w / 2 + 0.25, h / 2, 0], [0, h / 2 + w * 0.42, 0],
                 fill_color=roof, fill_opacity=1, stroke_width=0)
    chimney = _rect(0.25, 0.5, roof.darker(0.2)).move_to([w * 0.25, h / 2 + w * 0.28, 0])
    door = _rr(w * 0.2, h * 0.5, 0.04, door_color).move_to([0, -h / 2 + h * 0.25, 0])
    wc = WINDOW_LIT if lit else ManimColor("#14203A")
    w1 = _rr(w * 0.22, h * 0.26, 0.03, wc).move_to([-w * 0.3, h * 0.08, 0])
    w2 = _rr(w * 0.22, h * 0.26, 0.03, wc).move_to([w * 0.3, h * 0.08, 0])
    g = VGroup(chimney, walls, rf, door, w1, w2)
    g.windows = VGroup(w1, w2)
    g.door = door
    g.walls = walls
    return g


def bank_building(w=3.0, h=2.6):
    base = _rect(w, 0.25, ManimColor("#5B6B86")).move_to([0, -h / 2, 0])
    body_ = _rect(w - 0.3, h - 0.6, ManimColor("#2B3756"))
    cols = VGroup(*[_rect(0.18, h - 0.85, ManimColor("#AEB8CC")).move_to([x, -0.12, 0])
                    for x in np.linspace(-w / 2 + 0.45, w / 2 - 0.45, 5)])
    ped = Polygon([-w / 2, h / 2 - 0.3, 0], [w / 2, h / 2 - 0.3, 0], [0, h / 2 + 0.45, 0],
                  fill_color=ManimColor("#AEB8CC"), fill_opacity=1, stroke_width=0)
    t = body("BANK", 22, INK, weight=BOLD).move_to(ped.get_center() + DOWN * 0.08)
    return VGroup(body_, cols, base, ped, t)


def car(color=MONEY_OUT, w=3.2):
    h = w * 0.3
    lower = _rr(w, h, 0.18, color)
    cabin = Polygon([-w * 0.28, h / 2, 0], [w * 0.22, h / 2, 0], [w * 0.1, h / 2 + h * 0.7, 0],
                    [-w * 0.18, h / 2 + h * 0.7, 0], fill_color=color.darker(0.1), fill_opacity=1, stroke_width=0)
    glass1 = Polygon([-w * 0.24, h / 2 + 0.04, 0], [-0.05, h / 2 + 0.04, 0], [-0.05, h / 2 + h * 0.62, 0],
                     [-w * 0.16, h / 2 + h * 0.62, 0], fill_color=ManimColor("#9FC7E8"), fill_opacity=0.85, stroke_width=0)
    glass2 = Polygon([0.03, h / 2 + 0.04, 0], [w * 0.18, h / 2 + 0.04, 0], [w * 0.08, h / 2 + h * 0.62, 0],
                     [0.03, h / 2 + h * 0.62, 0], fill_color=ManimColor("#9FC7E8"), fill_opacity=0.85, stroke_width=0)
    wheels = VGroup()
    for x in (-w * 0.3, w * 0.3):
        wheels.add(VGroup(Circle(radius=h * 0.38, fill_color=ManimColor("#0F131C"), fill_opacity=1, stroke_width=0),
                          Circle(radius=h * 0.17, fill_color=STEEL, fill_opacity=1, stroke_width=0)).move_to([x, -h / 2, 0]))
    light = _rr(0.18, 0.1, 0.03, WINDOW_LIT).move_to([w / 2 - 0.12, 0.05, 0])
    g = VGroup(cabin, glass1, glass2, lower, light, wheels)
    g.wheels = wheels
    return g


def bike(color=WARM, w=1.6):
    r = w * 0.22
    wl = Circle(radius=r, stroke_color=TEXT, stroke_width=4).move_to([-w * 0.32, 0, 0])
    wr = Circle(radius=r, stroke_color=TEXT, stroke_width=4).move_to([w * 0.32, 0, 0])
    frame = VGroup(Line(wl.get_center(), [0, r * 1.2, 0], stroke_color=color, stroke_width=6),
                   Line([0, r * 1.2, 0], wr.get_center(), stroke_color=color, stroke_width=6),
                   Line([-w * 0.05, 0, 0], [0, r * 1.2, 0], stroke_color=color, stroke_width=6))
    box = _rr(0.55, 0.45, 0.06, color).move_to([-w * 0.32, r * 1.6, 0])
    return VGroup(wl, wr, frame, box)


def kiosk(w=1.8):
    box = _rr(w, w * 1.15, 0.14, ManimColor("#E7ECF4"))
    panel = _rr(w * 0.8, 0.28, 0.05, ManimColor("#2B3756")).move_to(box.get_top() + DOWN * 0.3)
    door = Circle(radius=w * 0.3, fill_color=ManimColor("#9AB4D8"), fill_opacity=1, stroke_color=STEEL, stroke_width=5).move_to(box.get_center() + DOWN * 0.15)
    water = Sector(radius=w * 0.26, angle=PI, start_angle=PI, fill_color=BLUE, fill_opacity=0.7, stroke_width=0).move_to(door.get_center() + DOWN * w * 0.1)
    led = Dot(panel.get_right() + LEFT * 0.15, radius=0.05, color=MONEY_IN)
    g = VGroup(box, panel, led, door, water)
    g.drum = VGroup(door, water)
    return g


def pillar(label, color, h=4.6, w=2.0):
    shaft = _rect(w * 0.72, h, PANEL)
    flutes = VGroup(*[_rect(0.05, h - 0.2, color, op=0.35).move_to([x, 0, 0]) for x in np.linspace(-w * 0.25, w * 0.25, 4)])
    cap = _rr(w, 0.3, 0.05, color).move_to(shaft.get_top())
    base = _rr(w, 0.3, 0.05, color).move_to(shaft.get_bottom())
    t = head(label, 30, color).next_to(cap, UP, buff=0.25)
    g = VGroup(shaft, flutes, base, cap, t)
    g.cap, g.base, g.label = cap, base, t
    return g


def stage_floor(w=18):
    f = Polygon([-w / 2, 0, 0], [w / 2, 0, 0], [w / 2 - 2.5, 1.2, 0], [-w / 2 + 2.5, 1.2, 0],
                fill_color=ManimColor("#151D2E"), fill_opacity=1, stroke_width=0)
    lines = VGroup(*[Line([x, 0, 0], [x * 0.75, 1.2, 0], stroke_color=LINE, stroke_width=1.2) for x in np.linspace(-w / 2 + 1, w / 2 - 1, 11)])
    lines.set_stroke(opacity=0.5)
    return VGroup(f, lines)


def spotlight(width_top=0.4, width_bottom=3.4, h=6, color=WARM, op=0.12):
    return Polygon([-width_top / 2, h, 0], [width_top / 2, h, 0], [width_bottom / 2, 0, 0], [-width_bottom / 2, 0, 0],
                   fill_color=color, fill_opacity=op, stroke_width=0)


# =============================================================== notebook & cards
def notebook_page(w=6.4, h=4.2):
    page = _rr(w, h, 0.18, CREAM)
    rings = VGroup(*[Circle(radius=0.09, fill_color=BG, fill_opacity=1, stroke_color=STEEL, stroke_width=2)
                     .move_to([-w / 2 + 0.35, y, 0]) for y in np.linspace(h / 2 - 0.45, -h / 2 + 0.45, 7)])
    lines = VGroup(*[Line([-w / 2 + 0.8, y, 0], [w / 2 - 0.4, y, 0], stroke_color=ManimColor("#C9D6E8"), stroke_width=1.5)
                     for y in np.arange(h / 2 - 0.9, -h / 2 + 0.3, -0.45)])
    margin = Line([-w / 2 + 1.2, h / 2 - 0.1, 0], [-w / 2 + 1.2, -h / 2 + 0.1, 0], stroke_color=ManimColor("#E7A0A0"), stroke_width=1.5)
    return VGroup(page, lines, margin, rings)


def speech_bubble(text, w=None, color=TEXT, fill=PANEL_HI, tail="left", size=26):
    t = body(text, size, color, weight=BOLD)
    ww = w or t.width + 0.6
    b = _rr(ww, t.height + 0.5, 0.25, fill, stroke=2, sc=LINE)
    sgn = -1 if tail == "left" else 1
    tl = Polygon(b.get_bottom() + RIGHT * sgn * ww * 0.18 + UP * 0.02,
                 b.get_bottom() + RIGHT * sgn * ww * 0.32 + UP * 0.02,
                 b.get_bottom() + RIGHT * sgn * ww * 0.12 + DOWN * 0.35,
                 fill_color=fill, fill_opacity=1, stroke_width=0)
    t.move_to(b)
    g = VGroup(tl, b, t)
    g.text = t
    g.box = b
    return g


def padlock(color=MONEY_OUT, s=1.0):
    shackle = Arc(radius=0.22 * s, start_angle=0, angle=PI, stroke_color=STEEL, stroke_width=9 * s).shift(UP * 0.18 * s)
    body_ = _rr(0.62 * s, 0.5 * s, 0.08 * s, color)
    hole = Circle(radius=0.05 * s, fill_color=BG, fill_opacity=1, stroke_width=0).move_to(body_)
    return VGroup(shackle, body_, hole)


def stamp(text, color=MONEY_OUT, size=34):
    t = head(text, size, color)
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.5, height=t.height + 0.4,
                           stroke_color=color, stroke_width=6, fill_opacity=0)
    g = VGroup(box, t.move_to(box)).rotate(-8 * DEGREES)
    return g


def icon_circle(color, r=0.32, inner=None):
    c = Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0)
    g = VGroup(c)
    if inner is not None:
        g.add(inner.scale_to_fit_height(r * 1.1).move_to(c))
    return g


def gauge(r=1.6, label="", color=GOLD):
    bg = AnnularSector(inner_radius=r * 0.78, outer_radius=r, angle=PI, start_angle=0, fill_color=PANEL_HI, fill_opacity=1, stroke_width=0)
    ticks = VGroup(*[Line([np.cos(a) * r * 0.66, np.sin(a) * r * 0.66, 0], [np.cos(a) * r * 0.74, np.sin(a) * r * 0.74, 0],
                          stroke_color=MUTED, stroke_width=2) for a in np.linspace(0, PI, 11)])
    mark = Line([-r * 1.02, 0, 0], [-r * 0.72, 0, 0], stroke_color=color, stroke_width=6).rotate(-PI, about_point=ORIGIN)
    hub = Circle(radius=0.1, fill_color=TEXT, fill_opacity=1, stroke_width=0)
    g = VGroup(bg, ticks, mark, hub)
    if label:
        g.add(body(label, 20, MUTED, weight=BOLD).next_to(hub, DOWN, buff=0.25))
    g.r = r
    return g


def gauge_needle(r, frac, color=TEXT):
    a = PI * (1 - frac)
    return Line(ORIGIN, [np.cos(a) * r * 0.7, np.sin(a) * r * 0.7, 0], stroke_color=color, stroke_width=6)


def funnel(widths=(6.0, 4.6, 3.3, 2.1, 1.2), band_h=0.95, colors=None):
    colors = colors or [ManimColor("#2F4A7A"), ManimColor("#3B5C95"), ManimColor("#4C70B0"), GOLD]
    g = VGroup()
    y = 0
    for i in range(len(widths) - 1):
        a, b = widths[i], widths[i + 1]
        p = Polygon([-a / 2, y, 0], [a / 2, y, 0], [b / 2, y - band_h, 0], [-b / 2, y - band_h, 0],
                    fill_color=colors[i], fill_opacity=1, stroke_color=BG, stroke_width=4)
        g.add(p)
        y -= band_h
    return g


def chess_piece(color=TEXT, s=1.0):
    base = _rr(0.7 * s, 0.16 * s, 0.05 * s, color)
    body_ = Polygon([-0.22 * s, 0.08 * s, 0], [0.22 * s, 0.08 * s, 0], [0.12 * s, 0.6 * s, 0], [-0.12 * s, 0.6 * s, 0],
                    fill_color=color, fill_opacity=1, stroke_width=0)
    head_ = Circle(radius=0.17 * s, fill_color=color, fill_opacity=1, stroke_width=0).move_to([0, 0.75 * s, 0])
    return VGroup(base, body_, head_)


def solar_lamp(on=False, s=1.0):
    panel = _rr(1.0 * s, 0.14 * s, 0.03 * s, ManimColor("#2B4C8C")).shift(UP * 0.95 * s)
    grid = VGroup(*[Line([x * s, 0.88 * s, 0], [x * s, 1.02 * s, 0], stroke_color=ManimColor("#7FA6E8"), stroke_width=1) for x in np.linspace(-0.4, 0.4, 5)])
    globe = Circle(radius=0.42 * s, fill_color=WINDOW_LIT if on else ManimColor("#3A4560"), fill_opacity=1,
                   stroke_color=TEXT, stroke_width=2).shift(UP * 0.3 * s)
    base = _rr(0.7 * s, 0.22 * s, 0.05 * s, STEEL).shift(DOWN * 0.18 * s)
    g = VGroup(panel, grid, globe, base)
    g.globe = globe
    return g


def cake(color=ManimColor("#F4A6C0"), s=1.0):
    base = _rr(0.8 * s, 0.4 * s, 0.06 * s, color)
    icing = _rr(0.86 * s, 0.12 * s, 0.05 * s, CREAM).move_to(base.get_top())
    cherry = Circle(radius=0.07 * s, fill_color=MONEY_OUT, fill_opacity=1, stroke_width=0).next_to(icing, UP, buff=0)
    return VGroup(base, icing, cherry)


def star_row(n, total=5, size=0.22, color=GOLD):
    from manim import Star
    g = VGroup()
    for i in range(total):
        st = Star(5, outer_radius=size, inner_radius=size * 0.45, fill_color=color if i < n else LINE,
                  fill_opacity=1, stroke_width=0)
        g.add(st)
    return g.arrange(RIGHT, buff=0.08)


def thermometer_flag(text, color=MONEY_OUT):
    pole = Line(ORIGIN, UP * 0.9, stroke_color=TEXT, stroke_width=3)
    flag = Polygon(UP * 0.9, UP * 0.9 + RIGHT * 0.5 + DOWN * 0.15, UP * 0.6, fill_color=color, fill_opacity=1, stroke_width=0)
    t = body(text, 16, TEXT, weight=BOLD).next_to(flag, RIGHT, buff=0.1)
    return VGroup(pole, flag, t)


def bar_meter(w=3.0, h=0.32, frac=0.0, color=GOLD, back=PANEL_HI):
    bg = _rr(w, h, h / 2, back)
    fg = _rr(max(w * frac, h), h, h / 2, color).align_to(bg, LEFT)
    if frac <= 0:
        fg.set_opacity(0)
    return VGroup(bg, fg)


def box_crate(color=WOOD, s=0.5):
    b = _rect(s, s, color, stroke=2, sc=WOOD_DARK)
    x1 = Line(b.get_corner(UL), b.get_corner(DR), stroke_color=WOOD_DARK, stroke_width=2)
    x2 = Line(b.get_corner(UR), b.get_corner(DL), stroke_color=WOOD_DARK, stroke_width=2)
    return VGroup(b, x1, x2)


def globe_icon(r=1.4):
    c = Circle(radius=r, fill_color=ManimColor("#17305A"), fill_opacity=1, stroke_color=BLUE, stroke_width=3)
    lat = VGroup(*[Ellipse(width=2 * r * np.sqrt(1 - (y / r) ** 2), height=0.08, stroke_color=BLUE, stroke_width=1.5).move_to([0, y, 0])
                   for y in np.linspace(-r * 0.7, r * 0.7, 5)])
    lon = VGroup(*[Ellipse(width=2 * r * k, height=2 * r, stroke_color=BLUE, stroke_width=1.5) for k in (0.3, 0.65)])
    lat.set_stroke(opacity=0.5)
    lon.set_stroke(opacity=0.5)
    return VGroup(c, lat, lon)


# =============================================================== icons
def icon_ledger(color=TEXT, s=1.0):
    page = _rr(0.8 * s, 1.0 * s, 0.06 * s, CREAM)
    lines = VGroup(*[Line([-0.28 * s, y * s, 0], [0.28 * s, y * s, 0], stroke_color=MUTED, stroke_width=2)
                     for y in (0.25, 0.08, -0.09, -0.26)])
    col = Line([0.08 * s, 0.38 * s, 0], [0.08 * s, -0.38 * s, 0], stroke_color=MONEY_OUT, stroke_width=2)
    return VGroup(page, lines, col)


def icon_chart(color=MONEY_IN, s=1.0):
    axes = VGroup(Line([-0.45 * s, -0.4 * s, 0], [-0.45 * s, 0.42 * s, 0], stroke_color=MUTED, stroke_width=3),
                  Line([-0.45 * s, -0.4 * s, 0], [0.45 * s, -0.4 * s, 0], stroke_color=MUTED, stroke_width=3))
    pts = [[-0.38, -0.3], [-0.15, -0.1], [0.05, -0.18], [0.35, 0.3]]
    ln = VMobject(stroke_color=color, stroke_width=5).set_points_as_corners([[x * s, y * s, 0] for x, y in pts])
    tip = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.08 * s).rotate(-35 * DEGREES).move_to([0.38 * s, 0.33 * s, 0])
    return VGroup(axes, ln, tip)


def icon_scales(color=GOLD, s=1.0):
    post = Line([0, -0.42 * s, 0], [0, 0.4 * s, 0], stroke_color=color, stroke_width=4)
    beam = Line([-0.45 * s, 0.3 * s, 0], [0.45 * s, 0.3 * s, 0], stroke_color=color, stroke_width=4)
    base = _rr(0.5 * s, 0.08 * s, 0.03, color).move_to([0, -0.44 * s, 0])
    pans = VGroup(*[Arc(radius=0.17 * s, start_angle=PI, angle=PI, stroke_color=color, stroke_width=4).move_to([x * s, 0.0, 0])
                    for x in (-0.42, 0.42)])
    strings = VGroup(*[Line([x * s, 0.3 * s, 0], [x * s, 0.08 * s, 0], stroke_color=color, stroke_width=2) for x in (-0.42, 0.42)])
    return VGroup(post, beam, base, strings, pans)


def icon_stall(s=1.0):
    return market_stall(GOLD, 2.2).scale(0.42 * s)


def icon_plate(s=1.0):
    bubble = Circle(radius=0.3 * s, fill_color=PANEL_HI, fill_opacity=1, stroke_color=LINE, stroke_width=2)
    bowl = Sector(radius=0.17 * s, angle=PI, start_angle=PI, fill_color=WARM, fill_opacity=1, stroke_width=0).move_to(bubble.get_center() + DOWN * 0.03 * s)
    steam = VGroup(*[Line([x * s, 0.02 * s, 0], [x * s, 0.16 * s, 0], stroke_color=MUTED, stroke_width=2) for x in (-0.06, 0.06)]).move_to(bubble.get_center() + UP * 0.1 * s)
    return VGroup(bubble, bowl, steam)


def zzz(s=1.0):
    return VGroup(*[Text("z", font=HAND, font_size=int(30 * s * (1 + i * 0.3)), color=MUTED).shift(RIGHT * 0.18 * i * s + UP * 0.2 * i * s) for i in range(3)])


def pocket_badge(inflow=True, s=1.0, neutral=False):
    """The Pocket Test: a wallet with a green arrow in or a red arrow out."""
    from manim import Arrow
    w = wallet(STEEL, w=0.9 * s)
    c = MUTED if neutral else (MONEY_IN if inflow else MONEY_OUT)
    if inflow:
        ar = Arrow(UP * 0.9 * s + LEFT * 0.0, UP * 0.15 * s, buff=0, color=c, stroke_width=8 * s, max_tip_length_to_length_ratio=0.4)
    else:
        ar = Arrow(UP * 0.15 * s, UP * 0.9 * s, buff=0, color=c, stroke_width=8 * s, max_tip_length_to_length_ratio=0.4)
    ar.next_to(w, UP, buff=0.02)
    return VGroup(w, ar)


def credit_card(s=1.0, color=ManimColor("#3A4C7A")):
    c = _rr(1.3 * s, 0.82 * s, 0.08 * s, color)
    stripe = _rect(1.3 * s, 0.14 * s, INK).move_to(c.get_top() + DOWN * 0.22 * s)
    chip = _rr(0.22 * s, 0.17 * s, 0.03 * s, GOLD).move_to(c.get_center() + LEFT * 0.35 * s + DOWN * 0.05 * s)
    return VGroup(c, stripe, chip)


def book_icon(s=1.0, color=JORDAN):
    cover = _rr(0.8 * s, 1.05 * s, 0.05 * s, color)
    spine = _rect(0.1 * s, 1.05 * s, color.darker(0.3)).align_to(cover, LEFT)
    lines = VGroup(*[Line([-0.18 * s, y * s, 0], [0.25 * s, y * s, 0], stroke_color=CREAM, stroke_width=2) for y in (0.25, 0.12)])
    return VGroup(cover, spine, lines)


def ride_app(phone_w=2.2, earn="+$1,400"):
    ph = phone(phone_w, phone_w * 1.9)
    hdr = body("RideGo · Driver", 16, TEXT, weight=BOLD).move_to(ph.screen.get_top() + DOWN * 0.35)
    lab = body("Net this month", 14, MUTED).move_to(ph.screen.get_top() + DOWN * 0.8)
    val = mono(earn, 30, MONEY_IN).move_to(ph.screen.get_top() + DOWN * 1.2)
    mapb = _rr(phone_w - 0.5, phone_w * 0.8, 0.1, ManimColor("#14223C")).move_to(ph.screen.get_center() + DOWN * 0.7)
    route = VMobject(stroke_color=BLUE, stroke_width=4).set_points_smoothly(
        [mapb.get_corner(DL) + RIGHT * 0.3 + UP * 0.3, mapb.get_center() + LEFT * 0.1, mapb.get_corner(UR) + LEFT * 0.3 + DOWN * 0.3])
    return VGroup(ph, hdr, lab, val, mapb, route)
