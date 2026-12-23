"""Illustrated objects: chips, graphics cards, monitors, offices, racks, data centers."""
import numpy as np
from manim import *

from config import *
from components.base import T, panel, glow, halo

GOLDPIN = "#C9A24B"


# ───────────────────────── chips ─────────────────────────
def die_pattern(size=1.0, seed=1, n=7, tint=GREEN):
    rng = np.random.default_rng(seed)
    g = VGroup()
    cell = size / n
    cols = [tint, GREEN_D, "#2E3A22", "#44505C", "#5E6B78", "#263238", GOLD_]
    i = 0
    while i < n:
        j = 0
        while j < n:
            w = int(rng.integers(1, 3)); h = int(rng.integers(1, 3))
            w = min(w, n - j); h = min(h, n - i)
            if rng.random() < 0.82:
                r = Rectangle(width=cell * w * 0.88, height=cell * 0.86,
                              fill_color=cols[int(rng.integers(0, len(cols)))],
                              fill_opacity=rng.uniform(0.55, 0.95), stroke_width=0)
                r.move_to([-size / 2 + cell * (j + w / 2), size / 2 - cell * (i + 0.5), 0])
                g.add(r)
            j += w
        i += 1
    return g


def chip(size=1.6, text="", color=GREEN, pins=9, seed=1, body="#1A1E23", die=True, text_size=None):
    """Top-down packaged chip with pins, die art and a label."""
    b = RoundedRectangle(width=size, height=size, corner_radius=size * 0.06, fill_color=body,
                         fill_opacity=1, stroke_color="#4A535D", stroke_width=2)
    pg = VGroup()
    pw, pl = size / (pins * 2.0), size * 0.09
    for k in range(pins):
        o = -size / 2 + size * (k + 0.5) / pins
        for (x, y, hz) in ((o, size / 2 + pl / 2, False), (o, -size / 2 - pl / 2, False),
                           (size / 2 + pl / 2, o, True), (-size / 2 - pl / 2, o, True)):
            r = Rectangle(width=pl if hz else pw, height=pw if hz else pl, fill_color=GOLDPIN,
                          fill_opacity=0.9, stroke_width=0).move_to([x, y, 0])
            pg.add(r)
    inner = RoundedRectangle(width=size * 0.72, height=size * 0.72, corner_radius=size * 0.03,
                             fill_color="#0E1114", fill_opacity=1, stroke_color=color, stroke_width=1.5)
    g = VGroup(pg, b, inner)
    if die:
        g.add(die_pattern(size * 0.64, seed, tint=color))
    dot = Dot([-size * 0.42, size * 0.42, 0], radius=size * 0.025, color="#6B747E")
    g.add(dot)
    if text:
        ts = text_size or size * 13
        plate = RoundedRectangle(width=size * 0.6, height=size * 0.22, corner_radius=0.04,
                                 fill_color="#0B0D0F", fill_opacity=0.88, stroke_width=0)
        t = T(text, ts, WHITE_, BOLD)
        if t.width > size * 0.54:
            t.scale_to_fit_width(size * 0.54)
        g.add(plate, t)
    return g


def traces(n=14, w=6.0, h=3.5, seed=2, color=GREEN, opacity=0.35):
    """Circuit-board style orthogonal traces with pads."""
    rng = np.random.default_rng(seed)
    g = VGroup()
    for _ in range(n):
        p = np.array([rng.uniform(-w / 2, w / 2), rng.uniform(-h / 2, h / 2), 0])
        pts = [p.copy()]
        for k in range(int(rng.integers(2, 5))):
            d = rng.uniform(0.4, 1.4) * rng.choice([-1, 1])
            p = p + (RIGHT if k % 2 == 0 else UP) * d
            p[0] = np.clip(p[0], -w / 2, w / 2); p[1] = np.clip(p[1], -h / 2, h / 2)
            pts.append(p.copy())
        path = VMobject().set_points_as_corners(pts).set_stroke(color, 2, opacity=opacity)
        pad = Dot(pts[-1], radius=0.05, color=color).set_opacity(opacity + 0.2)
        pad0 = Dot(pts[0], radius=0.035, color=color).set_opacity(opacity)
        g.add(VGroup(path, pad, pad0))
    return g


def fan(r=0.6, blades=9, color="#2A3038"):
    ring = Circle(radius=r, stroke_color="#59636E", stroke_width=2, fill_color="#0C0E10", fill_opacity=1)
    bl = VGroup()
    for k in range(blades):
        a = TAU * k / blades
        b = ArcBetweenPoints(r * 0.2 * np.array([np.cos(a), np.sin(a), 0]),
                             r * 0.92 * np.array([np.cos(a + 0.5), np.sin(a + 0.5), 0]), angle=-0.7)
        b.set_stroke(color="#7A8591", width=max(2.0, r * 9))
        bl.add(b)
    hub = Circle(radius=r * 0.22, fill_color=GREEN, fill_opacity=1, stroke_width=0)
    g = VGroup(ring, bl, hub)
    g.blades = bl
    return g


def spin(f, speed=4.0):
    """Self-contained spin: rotates about a marker inside the blade group, so copies made by
    Transform/FadeIn (which also run updaters) never reference the original object."""
    if not getattr(f.blades, "_has_marker", False):
        f.blades.add(Dot(f[0].get_center(), radius=0.001).set_opacity(0))
        f.blades._has_marker = True
    f.blades.add_updater(lambda m, dt: m.rotate(-speed * dt, about_point=m[-1].get_center()))
    return f


def gpu_card(w=4.2, text="GeForce", accent=GREEN, fans=2):
    """Side-on graphics card: bracket, PCB, shroud, fans, gold fingers."""
    h = w * 0.36
    pcb = RoundedRectangle(width=w, height=h, corner_radius=0.05, fill_color="#10261A",
                           fill_opacity=1, stroke_color="#1F4A30", stroke_width=1.5)
    shroud = RoundedRectangle(width=w * 0.93, height=h * 0.84, corner_radius=0.12,
                              fill_color="#1D2126", fill_opacity=1, stroke_color="#515B66",
                              stroke_width=1.5).move_to(pcb).shift(RIGHT * w * 0.02 + UP * h * 0.04)
    stripe = Line(shroud.get_corner(DL) + RIGHT * 0.15 + UP * 0.1,
                  shroud.get_corner(DR) + LEFT * 0.15 + UP * 0.1).set_stroke(accent, 3)
    fs = VGroup()
    for k in range(fans):
        f = fan(h * 0.33)
        f.move_to(shroud.get_left() + RIGHT * (shroud.width * (k + 0.5) / fans) + UP * 0.03)
        fs.add(f)
    fingers = VGroup(*[Rectangle(width=w * 0.018, height=h * 0.1, fill_color=GOLDPIN, fill_opacity=1,
                                 stroke_width=0) for _ in range(16)]).arrange(RIGHT, buff=w * 0.012)
    fingers.next_to(pcb, DOWN, buff=0).shift(LEFT * w * 0.12)
    bracket = Rectangle(width=w * 0.03, height=h * 1.25, fill_color="#9AA3AD", fill_opacity=1,
                        stroke_width=0).next_to(pcb, LEFT, buff=0)
    lab = T(text, w * 4.2, WHITE_, BOLD)
    lab.move_to(shroud.get_corner(UR) + LEFT * (lab.width / 2 + 0.15) + DOWN * 0.16)
    g = VGroup(fingers, pcb, bracket, shroud, stripe, fs, lab)
    g.fans = fs
    return g


def exploded_chip(w=3.0, layers=("Package", "Die", "Interconnect", "Substrate")):
    """Isometric layer stack of a chip; returns group whose items can be spread apart."""
    g = VGroup()
    cols = ["#2A3038", GREEN, GOLD_, "#1F4A30"]
    for i, name in enumerate(layers):
        sl = iso_slab(w, w, 0.12, cols[i % 4])
        sl.shift(DOWN * i * 0.16)
        g.add(sl)
    return g


# ───────────────────────── isometric helpers ─────────────────────────
ISO_X = np.array([np.cos(PI / 6), -np.sin(PI / 6), 0])
ISO_Y = np.array([-np.cos(PI / 6), -np.sin(PI / 6), 0])
ISO_Z = np.array([0, 1, 0])


def iso(x, y, z=0):
    return x * ISO_X + y * ISO_Y + z * ISO_Z


def shade(color, k):
    return interpolate_color(ManimColor(color), ManimColor("#000000") if k < 0 else ManimColor("#FFFFFF"),
                             abs(k))


def iso_slab(w, d, h, color, stroke="#0B0D0F", sw=1.0):
    top = Polygon(iso(0, 0, h), iso(w, 0, h), iso(w, d, h), iso(0, d, h),
                  fill_color=shade(color, 0.12), fill_opacity=1, stroke_color=stroke, stroke_width=sw)
    right = Polygon(iso(w, 0, 0), iso(w, d, 0), iso(w, d, h), iso(w, 0, h),
                    fill_color=shade(color, -0.25), fill_opacity=1, stroke_color=stroke, stroke_width=sw)
    left = Polygon(iso(0, d, 0), iso(w, d, 0), iso(w, d, h), iso(0, d, h),
                   fill_color=shade(color, -0.5), fill_opacity=1, stroke_color=stroke, stroke_width=sw)
    g = VGroup(left, right, top)
    g.top, g.right, g.left = top, right, left
    return g


def rack_iso(w=0.55, d=0.8, h=1.25, color="#252B32", leds=6, led_color=GREEN, seed=0):
    rng = np.random.default_rng(seed)
    g = iso_slab(w, d, h, color, sw=0.8)
    lg = VGroup()
    for k in range(leds):
        z = h * (k + 0.6) / (leds + 0.4)
        a, b = iso(w * 0.15, d, z), iso(w * 0.85, d, z)
        ln = Line(a, b).set_stroke(led_color if rng.random() < 0.8 else AMBER, 2,
                                   opacity=rng.uniform(0.55, 1.0))
        lg.add(ln)
    g.add(lg)
    g.leds = lg
    return g


def datacenter(rows=4, cols=6, gap_x=0.85, gap_y=1.25, **kw):
    """Grid of isometric racks, drawn back-to-front."""
    g = VGroup()
    k = 0
    for r in range(rows):
        for c in range(cols):
            rk = rack_iso(seed=k, **kw)
            rk.shift(iso(c * gap_x, r * gap_y, 0))
            g.add(rk)
            k += 1
    g.move_to(ORIGIN)
    return g


def server_rack(w=1.3, units=8, led=GREEN, seed=0):
    """Front-on rack with blade servers."""
    rng = np.random.default_rng(seed)
    uh = 0.26
    frame = RoundedRectangle(width=w + 0.16, height=units * uh + 0.2, corner_radius=0.05,
                             fill_color="#14181C", fill_opacity=1, stroke_color="#4A535D",
                             stroke_width=1.5)
    g = VGroup(frame)
    leds = VGroup()
    for u in range(units):
        y = frame.get_top()[1] - 0.1 - uh * (u + 0.5)
        blade = RoundedRectangle(width=w, height=uh * 0.84, corner_radius=0.03, fill_color="#232A31",
                                 fill_opacity=1, stroke_width=0).move_to([0, y, 0])
        vents = VGroup(*[Line(UP * 0.06, DOWN * 0.06).set_stroke("#0E1114", 2) for _ in range(9)]
                       ).arrange(RIGHT, buff=0.05).move_to([w * 0.12, y, 0])
        d1 = Dot([-w * 0.4, y, 0], radius=0.03, color=led if rng.random() < 0.85 else AMBER)
        d2 = Dot([-w * 0.32, y, 0], radius=0.03, color=led).set_opacity(rng.uniform(0.3, 1))
        leds.add(d1, d2)
        g.add(blade, vents)
    g.add(leds)
    g.leds = leds
    return g


def blink(leds, speed=3.0, seed=0):
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, TAU, len(leds))
    fr = rng.uniform(0.5, 1.6, len(leds))
    leds.tt = 0.0

    def upd(m, dt):
        m.tt += dt
        for i, d in enumerate(m):
            v = 0.55 + 0.45 * np.sin(m.tt * speed * fr[i] + ph[i])
            d.set_opacity(v) if d.get_fill_opacity() > 0 else d.set_stroke(opacity=v)
    leds.add_updater(upd)
    return leds


# ───────────────────────── everyday objects ─────────────────────────
def monitor(w=2.4, h=1.6, crt=False, screen="#0A1218"):
    bezel = RoundedRectangle(width=w, height=h, corner_radius=0.12 if crt else 0.06,
                             fill_color="#C9C2B2" if crt else "#1C2026", fill_opacity=1,
                             stroke_color="#8F8878" if crt else "#4A535D", stroke_width=1.5)
    pad = 0.2 if crt else 0.1
    scr = RoundedRectangle(width=w - 2 * pad, height=h - 2 * pad, corner_radius=0.08 if crt else 0.03,
                           fill_color=screen, fill_opacity=1, stroke_width=0)
    if crt:
        scr.shift(UP * 0.03)
    neck = Rectangle(width=w * 0.14, height=0.22, fill_color=bezel.get_fill_color(), fill_opacity=1,
                     stroke_width=0).next_to(bezel, DOWN, buff=0)
    base = RoundedRectangle(width=w * 0.45, height=0.09, corner_radius=0.04,
                            fill_color=bezel.get_fill_color(), fill_opacity=1, stroke_width=0
                            ).next_to(neck, DOWN, buff=0)
    g = VGroup(neck, base, bezel, scr)
    g.screen = scr
    return g


def tower(h=1.5, color="#C9C2B2"):
    b = RoundedRectangle(width=h * 0.42, height=h, corner_radius=0.05, fill_color=color,
                         fill_opacity=1, stroke_color="#8F8878", stroke_width=1.5)
    d1 = Rectangle(width=h * 0.3, height=h * 0.07, fill_color="#8F8878", fill_opacity=1,
                   stroke_width=0).move_to(b.get_top() + DOWN * h * 0.14)
    d2 = d1.copy().shift(DOWN * h * 0.1)
    led = Dot(b.get_bottom() + UP * h * 0.2, radius=0.035, color=GREEN)
    return VGroup(b, d1, d2, led)


def desk(w=3.0, color="#3A2F27"):
    top = RoundedRectangle(width=w, height=0.14, corner_radius=0.04, fill_color=color, fill_opacity=1,
                           stroke_color="#5A4A3E", stroke_width=1)
    l1 = Rectangle(width=0.1, height=0.95, fill_color="#2A221C", fill_opacity=1, stroke_width=0
                   ).next_to(top, DOWN, buff=0).shift(LEFT * (w / 2 - 0.2))
    l2 = l1.copy().shift(RIGHT * (w - 0.4))
    return VGroup(l1, l2, top)


def workstation(crt=True, w=2.6):
    d = desk(w)
    m = monitor(1.3, 1.0, crt=crt).next_to(d[2], UP, buff=0).shift(LEFT * 0.3)
    t = tower(1.0).next_to(d[2], UP, buff=0).shift(RIGHT * 0.85)
    kb = RoundedRectangle(width=0.8, height=0.06, corner_radius=0.02, fill_color="#B5AE9E",
                          fill_opacity=1, stroke_width=0).next_to(d[2], UP, buff=0).shift(LEFT * 0.3)
    g = VGroup(d, t, m, kb)
    g.monitor = m
    return g


def window(w=2.2, h=1.5, night=False):
    fr = Rectangle(width=w, height=h, fill_color="#16202B" if night else "#1F3345", fill_opacity=1,
                   stroke_color="#5B6570", stroke_width=3)
    v = Line(fr.get_top(), fr.get_bottom()).set_stroke("#5B6570", 2)
    hl = Line(fr.get_left(), fr.get_right()).set_stroke("#5B6570", 2)
    sky = VGroup()
    if night:
        rng = np.random.default_rng(4)
        for _ in range(9):
            sky.add(Dot([rng.uniform(-w / 2 + 0.1, w / 2 - 0.1), rng.uniform(-h / 2 + 0.1, h / 2 - 0.1), 0],
                        radius=0.015, color=WHITE_).set_opacity(0.7))
    else:
        sky.add(Circle(radius=0.2, fill_color=GOLD_, fill_opacity=0.8, stroke_width=0
                       ).move_to(fr.get_corner(UR) + LEFT * 0.45 + DOWN * 0.4))
    return VGroup(fr, sky, v, hl)


def whiteboard(w=2.6, h=1.5):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.04, fill_color="#E9ECEF", fill_opacity=1,
                         stroke_color="#8C96A0", stroke_width=3)
    tray = Rectangle(width=w * 0.5, height=0.05, fill_color="#8C96A0", fill_opacity=1, stroke_width=0
                     ).next_to(b, DOWN, buff=0)
    g = VGroup(b, tray)
    g.board = b
    return g


def plant(s=1.0):
    pot = Polygon([-0.16, 0, 0], [0.16, 0, 0], [0.2, 0.28, 0], [-0.2, 0.28, 0], fill_color="#8A5A3C",
                  fill_opacity=1, stroke_width=0)
    lv = VGroup(*[Ellipse(width=0.16, height=0.5, fill_color=c, fill_opacity=1, stroke_width=0
                          ).move_to([0, 0.5, 0]).rotate(a, about_point=[0, 0.28, 0])
                  for a, c in ((-0.6, "#2E7D4F"), (0.0, "#3A9A63"), (0.6, "#2E7D4F"), (-0.25, "#3A9A63"),
                               (0.3, "#327F52"))])
    return VGroup(lv, pot).scale(s)


def floor_line(w=FW, y=-2.4, color=LINE):
    return Line([-w / 2, y, 0], [w / 2, y, 0]).set_stroke(color, 2)


def room(y=-2.4, wall="#12161A"):
    """Simple interior: wall panel + floor."""
    w = Rectangle(width=FW + 1, height=FH + 1, fill_color=wall, fill_opacity=0.0, stroke_width=0)
    floor = Rectangle(width=FW + 1, height=FH / 2 + y + 0.6, fill_color="#0E1114", fill_opacity=0.9,
                      stroke_width=0)
    floor.move_to([0, y - floor.height / 2, 0])
    edge = floor_line(FW + 1, y, "#2F363D")
    return VGroup(w, floor, edge)


def diner_booth():
    """Diner table with two benches, cups and a hanging lamp."""
    table = RoundedRectangle(width=2.6, height=0.14, corner_radius=0.05, fill_color="#B9B2A2",
                             fill_opacity=1, stroke_width=0).move_to([0, -0.9, 0])
    post = Rectangle(width=0.16, height=1.0, fill_color="#6E737A", fill_opacity=1, stroke_width=0
                     ).next_to(table, DOWN, buff=0)
    foot = RoundedRectangle(width=1.0, height=0.08, corner_radius=0.03, fill_color="#6E737A",
                            fill_opacity=1, stroke_width=0).next_to(post, DOWN, buff=0)
    def bench(x):
        back = RoundedRectangle(width=0.35, height=2.2, corner_radius=0.14, fill_color="#8C2F2B",
                                fill_opacity=1, stroke_color="#B5443F", stroke_width=1.5)
        back.move_to([x, -1.05, 0])
        seat = RoundedRectangle(width=1.2, height=0.3, corner_radius=0.1, fill_color="#A53A35",
                                fill_opacity=1, stroke_width=0)
        seat.move_to([x - np.sign(x) * 0.45, -1.55, 0])
        return VGroup(back, seat)
    cups = VGroup()
    for x in (-0.8, 0.0, 0.75):
        c = RoundedRectangle(width=0.18, height=0.2, corner_radius=0.03, fill_color=WHITE_,
                             fill_opacity=1, stroke_width=0).move_to([x, -0.73, 0])
        hd = Arc(radius=0.06, start_angle=-PI / 2, angle=PI).set_stroke(WHITE_, 2.5).move_to(
            c.get_right() + RIGHT * 0.03)
        cups.add(VGroup(c, hd))
    lamp = VGroup(Line([0, 4, 0], [0, 1.9, 0]).set_stroke("#6E737A", 2),
                  Polygon([-0.5, 1.5, 0], [0.5, 1.5, 0], [0.22, 1.9, 0], [-0.22, 1.9, 0],
                          fill_color=AMBER, fill_opacity=1, stroke_width=0))
    light = Polygon([-0.5, 1.5, 0], [0.5, 1.5, 0], [2.3, -0.83, 0], [-2.3, -0.83, 0],
                    fill_color=AMBER, fill_opacity=0.07, stroke_width=0)
    g = VGroup(light, lamp, bench(-2.0), bench(2.0), post, foot, table, cups)
    g.cups = cups
    return g


def steam(pos, n=3):
    g = VGroup()
    for i in range(n):
        p = VMobject().set_points_smoothly([pos + RIGHT * (i - 1) * 0.05,
                                            pos + RIGHT * ((i - 1) * 0.05 + 0.05) + UP * 0.12,
                                            pos + RIGHT * ((i - 1) * 0.05 - 0.04) + UP * 0.24,
                                            pos + RIGHT * (i - 1) * 0.05 + UP * 0.36])
        p.set_stroke(WHITE_, 1.5, opacity=0.35)
        g.add(p)
    return g


def building(w=3.0, h=1.2, color="#1C2228", stripes=5):
    b = Rectangle(width=w, height=h, fill_color=color, fill_opacity=1, stroke_color="#4A535D",
                  stroke_width=1.5)
    g = VGroup(b)
    for i in range(stripes):
        x = -w / 2 + w * (i + 0.5) / stripes
        g.add(Rectangle(width=w / stripes * 0.5, height=h * 0.12, fill_color=GREEN, fill_opacity=0.6,
                        stroke_width=0).move_to([x, h * 0.2, 0]))
        g.add(Rectangle(width=w / stripes * 0.6, height=h * 0.2, fill_color="#2B333B", fill_opacity=1,
                        stroke_width=0).move_to([x, h / 2 + h * 0.1, 0]))
    return g


def car(w=2.2, color=WHITE_):
    body = RoundedRectangle(width=w, height=w * 0.22, corner_radius=0.1, fill_color=color,
                            fill_opacity=1, stroke_width=0)
    cab = Polygon([-w * 0.28, w * 0.11, 0], [w * 0.22, w * 0.11, 0], [w * 0.1, w * 0.3, 0],
                  [-w * 0.18, w * 0.3, 0], fill_color=color, fill_opacity=1, stroke_width=0)
    cab.round_corners(0.06)
    win = Polygon([-w * 0.22, w * 0.13, 0], [w * 0.15, w * 0.13, 0], [w * 0.07, w * 0.27, 0],
                  [-w * 0.15, w * 0.27, 0], fill_color="#1F2B36", fill_opacity=1, stroke_width=0)
    wh = VGroup(*[VGroup(Circle(radius=w * 0.09, fill_color="#0C0E10", fill_opacity=1,
                                stroke_color="#5B6570", stroke_width=2),
                         Dot(radius=w * 0.03, color="#8C96A0")).move_to([x, -w * 0.11, 0])
                  for x in (-w * 0.3, w * 0.3)])
    sensor = RoundedRectangle(width=w * 0.1, height=w * 0.04, corner_radius=0.02, fill_color=GREEN,
                              fill_opacity=1, stroke_width=0).move_to([-w * 0.04, w * 0.32, 0])
    return VGroup(cab, win, body, wh, sensor)


def gamepad(w=1.4, color="#30363D"):
    body = RoundedRectangle(width=w, height=w * 0.55, corner_radius=w * 0.22, fill_color=color,
                            fill_opacity=1, stroke_color="#59636E", stroke_width=1.5)
    dpad = VGroup(Rectangle(width=w * 0.2, height=w * 0.07), Rectangle(width=w * 0.07, height=w * 0.2)
                  ).set_fill("#0C0E10", 1).set_stroke(width=0).move_to(body.get_left() + RIGHT * w * 0.27)
    btn = VGroup(*[Dot(radius=w * 0.045, color=c).move_to(
        body.get_right() + LEFT * w * 0.27 + w * 0.09 * np.array([np.cos(a), np.sin(a), 0]))
        for a, c in ((0, RED_), (PI / 2, AMBER), (PI, BLUE_), (-PI / 2, GREEN))])
    return VGroup(body, dpad, btn)


def coin_stack(n=5, w=0.5, color=GOLD_):
    g = VGroup()
    for i in range(n):
        c = Ellipse(width=w, height=w * 0.32, fill_color=color, fill_opacity=1, stroke_color="#8C7430",
                    stroke_width=1.5).shift(UP * i * w * 0.16)
        g.add(c)
    return g


def document(w=1.2, h=1.5, lines=6, title=None, color="#E9ECEF"):
    pg = RoundedRectangle(width=w, height=h, corner_radius=0.04, fill_color=color, fill_opacity=1,
                          stroke_color="#9AA3AD", stroke_width=1.5)
    g = VGroup(pg)
    y0 = h / 2 - 0.22
    if title:
        t = T(title, 13, "#20262C", BOLD).move_to([0, y0, 0])
        if t.width > w * 0.85:
            t.scale_to_fit_width(w * 0.85)
        g.add(t); y0 -= 0.24
    for i in range(lines):
        ln = Line([-w * 0.36, y0 - i * 0.14, 0], [w * (0.36 if i % 3 else 0.2), y0 - i * 0.14, 0])
        g.add(ln.set_stroke("#9AA3AD", 2))
    return g


def bolt(s=1.0, color=AMBER):
    return Polygon([0.1, 0.5, 0], [-0.22, -0.05, 0], [0.0, -0.05, 0], [-0.1, -0.5, 0], [0.24, 0.08, 0],
                   [0.02, 0.08, 0], fill_color=color, fill_opacity=1, stroke_width=0).scale(s)


def cloud(w=1.6, color="#2B333B"):
    g = VGroup(*[Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0).move_to([x, y, 0])
                 for x, y, r in ((-0.45, 0, 0.3), (0, 0.15, 0.42), (0.45, 0, 0.32), (0, -0.1, 0.34))])
    g.add(RoundedRectangle(width=1.3, height=0.36, corner_radius=0.18, fill_color=color,
                           fill_opacity=1, stroke_width=0).move_to([0, -0.14, 0]))
    return g.scale(w / 1.6)


def photo_card(kind="cat", s=1.0):
    """Tiny illustrated 'photograph' used for ImageNet scenes."""
    bgc = {"cat": "#3A5A78", "dog": "#5A7A3A", "car": "#6B4A7A", "ship": "#2F6F8F", "bird": "#8F6F2F",
           "cup": "#7A3A4A"}.get(kind, "#44505C")
    fr = RoundedRectangle(width=1.0, height=1.0, corner_radius=0.06, fill_color=bgc, fill_opacity=1,
                          stroke_color=WHITE_, stroke_width=2.5)
    art = VGroup()
    if kind == "cat":
        art.add(Circle(radius=0.26, fill_color="#E0A458", fill_opacity=1, stroke_width=0).shift(DOWN * 0.05))
        for sx in (-1, 1):
            art.add(Polygon([sx * 0.24, 0.1, 0], [sx * 0.08, 0.17, 0], [sx * 0.2, 0.36, 0],
                            fill_color="#E0A458", fill_opacity=1, stroke_width=0))
            art.add(Dot([sx * 0.1, 0.0, 0], radius=0.035, color="#17181A"))
        art.add(Triangle(fill_color="#D46A6A", fill_opacity=1, stroke_width=0).scale(0.035).rotate(PI
                ).move_to([0, -0.1, 0]))
    elif kind == "dog":
        art.add(Ellipse(width=0.46, height=0.5, fill_color="#B98A5E", fill_opacity=1, stroke_width=0
                        ).shift(DOWN * 0.03))
        for sx in (-1, 1):
            art.add(Ellipse(width=0.16, height=0.34, fill_color="#7A5230", fill_opacity=1,
                            stroke_width=0).move_to([sx * 0.26, 0.05, 0]).rotate(sx * 0.3))
            art.add(Dot([sx * 0.09, 0.04, 0], radius=0.035, color="#17181A"))
        art.add(Ellipse(width=0.1, height=0.07, fill_color="#17181A", fill_opacity=1, stroke_width=0
                        ).move_to([0, -0.12, 0]))
    elif kind == "car":
        art.add(car(0.72, "#F0D36B"))
    elif kind == "ship":
        art.add(Polygon([-0.32, -0.05, 0], [0.32, -0.05, 0], [0.22, -0.22, 0], [-0.22, -0.22, 0],
                        fill_color=WHITE_, fill_opacity=1, stroke_width=0))
        art.add(Polygon([0, 0.3, 0], [0, -0.02, 0], [0.24, -0.02, 0], fill_color=RED_, fill_opacity=1,
                        stroke_width=0))
    elif kind == "bird":
        art.add(Ellipse(width=0.4, height=0.3, fill_color="#3B82C4", fill_opacity=1, stroke_width=0))
        art.add(Circle(radius=0.12, fill_color="#3B82C4", fill_opacity=1, stroke_width=0
                       ).move_to([0.2, 0.14, 0]))
        art.add(Triangle(fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.05).rotate(-PI / 2
                ).move_to([0.36, 0.14, 0]))
        art.add(Dot([0.23, 0.17, 0], radius=0.02, color="#17181A"))
    else:
        art.add(RoundedRectangle(width=0.32, height=0.36, corner_radius=0.05, fill_color=WHITE_,
                                 fill_opacity=1, stroke_width=0))
        art.add(Arc(radius=0.1, start_angle=-PI / 2, angle=PI).set_stroke(WHITE_, 4).shift(RIGHT * 0.2))
    return VGroup(fr, art).scale(s)
