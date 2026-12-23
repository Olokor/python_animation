"""chars.py - original characters, props and stages, all drawn from curves. ASCII only.

Nothing here copies a real logo or a real face. People are simple stylised busts
with a signature prop; the machine is our own friendly robot.

Gotcha (same as before): FadeIn copies a mobject, so updaters read children by
INDEX through their own argument m, never through saved references.

Figure children:  0 hair, 1 body, 2 neck, 3 head, 4 eyes, 5 brows, 6 mouth, 7 extras
Robot  children:  0 antenna, 1 body, 2 head, 3 screen, 4 eyes, 5 mouth, 6 arms, 7 extras
"""
import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403

SKIN_A, SKIN_B, SKIN_C, SKIN_D = "#EBBA92", "#C98F66", "#8F5C3E", "#F3D2B0"
INK_D = "#1A1411"
C_STEEL = "#7C8DA6"
C_TEAL = "#2DD4BF"


def _fill(m, color, op=1.0):
    m.set_fill(color, op).set_stroke(width=0)
    return m


# =============================================================== people
def _mouth(kind):
    if kind == "happy":
        m = ArcBetweenPoints([-0.14, 0, 0], [0.14, 0, 0], angle=1.5)
    elif kind == "sad":
        m = ArcBetweenPoints([-0.12, 0, 0], [0.12, 0, 0], angle=-1.5)
    elif kind == "open":
        m = Ellipse(width=0.16, height=0.2).set_fill(INK_D, 1)
    elif kind == "flat":
        m = Line([-0.1, 0, 0], [0.1, 0, 0])
    else:  # neutral smile
        m = ArcBetweenPoints([-0.1, 0, 0], [0.1, 0, 0], angle=0.7)
    m.set_stroke(INK_D, 4)
    if kind != "open":
        m.set_fill(opacity=0)
    return m


def _brows(kind):
    a = Line([-0.28, 0, 0], [-0.08, 0, 0])
    b = Line([0.08, 0, 0], [0.28, 0, 0])
    if kind == "worried":
        a.rotate(0.35)
        b.rotate(-0.35)
    elif kind == "angry":
        a.rotate(-0.35)
        b.rotate(0.35)
    elif kind == "up":
        a.shift(UP * 0.05)
        b.shift(UP * 0.05)
    g = VGroup(a, b).set_stroke(INK_D, 5)
    return g


def _idle_fig(m, dt):
    m._t += dt
    new = 0.028 * np.sin(m._t * 2.1 + m._ph)
    m.shift(UP * (new - m._off) * m._sc)
    m._off = new
    ph = (m._t + m._ph) % 3.6
    blink = ph < 0.13
    if blink and not m._bl:
        m[4].stretch(0.1, 1)
        m._bl = True
    elif (not blink) and m._bl:
        m[4].stretch(10.0, 1)
        m._bl = False


class Figure(VGroup):
    """A stylised bust. mood(fig, 'happy'|'sad'|'open'|'flat'|'smile', brows='worried'...)."""

    def __init__(self, skin=SKIN_A, hair="short", hair_color="#3B2A20", shirt="#E8743B",
                 glasses=False, kid=False, scale=1.0, phase=0.0, headgear=None):
        super().__init__()
        hr = 0.5 * (1.12 if kid else 1.0)
        hc = np.array([0, 0.75, 0])
        hairs = VGroup()
        if hair == "short":
            hairs.add(_fill(Circle(radius=hr + 0.04), hair_color).move_to(hc + UP * 0.08))
        elif hair == "curly":
            for k in range(9):
                a = np.pi * (0.05 + 0.9 * k / 8.0)
                hairs.add(_fill(Circle(radius=0.2), hair_color).move_to(hc + np.array([np.cos(a), np.sin(a), 0]) * (hr + 0.0)))
            hairs.add(_fill(Circle(radius=hr + 0.02), hair_color).move_to(hc + UP * 0.05))
        elif hair == "long":
            hairs.add(_fill(Circle(radius=hr + 0.05), hair_color).move_to(hc + UP * 0.06))
            hairs.add(_fill(RoundedRectangle(corner_radius=0.25, width=1.3, height=1.3), hair_color).move_to(hc + DOWN * 0.45))
        elif hair == "bun":
            hairs.add(_fill(Circle(radius=hr + 0.04), hair_color).move_to(hc + UP * 0.08))
            hairs.add(_fill(Circle(radius=0.2), hair_color).move_to(hc + UP * (hr + 0.12)))
        elif hair == "grey":
            hairs.add(_fill(Circle(radius=hr + 0.03), "#B9B4AA").move_to(hc + UP * 0.07))
        else:
            hairs.add(Dot(radius=0.001, color=BG).set_opacity(0).move_to(hc))
        top = _fill(RoundedRectangle(corner_radius=0.5, width=1.5, height=1.4), shirt).move_to([0, -0.5, 0])
        base = _fill(Rectangle(width=1.5, height=0.5), shirt).move_to([0, -1.0, 0])
        body = VGroup(top, base)
        neck = _fill(Rectangle(width=0.28, height=0.3), skin).move_to([0, 0.2, 0])
        head = _fill(Circle(radius=hr), skin).move_to(hc)
        eyes = VGroup(_fill(Ellipse(width=0.13, height=0.17), INK_D).move_to(hc + np.array([-0.17, 0.05, 0])),
                      _fill(Ellipse(width=0.13, height=0.17), INK_D).move_to(hc + np.array([0.17, 0.05, 0])))
        brows = _brows("none").move_to(hc + UP * 0.33)
        mouth = _mouth("smile").move_to(hc + DOWN * 0.2)
        extras = VGroup()
        if glasses:
            for sx in (-1, 1):
                extras.add(Circle(radius=0.13).set_stroke(INK_D, 3).set_fill(opacity=0).move_to(hc + np.array([0.17 * sx, 0.05, 0])))
            extras.add(Line(hc + np.array([-0.04, 0.05, 0]), hc + np.array([0.04, 0.05, 0])).set_stroke(INK_D, 3))
        if headgear == "phones":
            extras.add(Arc(radius=hr + 0.08, start_angle=0.15, angle=np.pi - 0.3).set_stroke("#2B2B33", 9).shift(hc))
            for sx in (-1, 1):
                extras.add(_fill(RoundedRectangle(corner_radius=0.07, width=0.16, height=0.32), "#2B2B33").move_to(hc + np.array([(hr + 0.06) * sx, 0.02, 0])))
        if headgear == "hardhat":
            extras.add(_fill(Arc(radius=hr + 0.05, start_angle=0, angle=np.pi).set_fill("#F59E0B", 1).close_path(), "#F59E0B").shift(hc + UP * 0.4))
        self.add(hairs, body, neck, head, eyes, brows, mouth, extras)
        self.scale(scale)
        self._sc = scale
        self._t = 0.0
        self._ph = phase
        self._off = 0.0
        self._bl = False
        self.add_updater(_idle_fig)

    def head_center(self):
        return self[3].get_center()


def mood(fig, kind="smile", brows="none"):
    """Instantly change the face. Keeps size and position."""
    sc = fig._sc
    hc = fig[3].get_center()
    new = _mouth(kind).scale(sc).move_to(hc + DOWN * 0.2 * sc)
    fig[6].become(new)
    nb = _brows(brows).scale(sc).move_to(hc + UP * 0.33 * sc)
    fig[5].become(nb)
    return fig


def dario(kid=False, scale=1.0):
    f = Figure(skin=SKIN_A, hair="curly", hair_color="#4A3426", shirt="#E8743B", glasses=not kid,
               kid=kid, scale=scale * (0.62 if kid else 1.0))
    return f


def daniela(scale=1.0):
    return Figure(skin=SKIN_A, hair="long", hair_color="#5A3A2A", shirt="#5B8DEF", scale=scale, phase=1.1)


def sam(scale=1.0):
    return Figure(skin=SKIN_D, hair="short", hair_color="#C9A66B", shirt="#6B7280", scale=scale, phase=0.6)


def father(scale=1.0):
    return Figure(skin=SKIN_B, hair="grey", shirt="#8A6B4F", glasses=True, scale=scale, phase=2.0)


def boris(scale=1.0):
    return Figure(skin=SKIN_C, hair="short", hair_color="#1F1713", shirt="#3B82A0", headgear="phones", scale=scale, phase=0.3)


def general(scale=1.0):
    """A generic official in a dark uniform, no insignia of any real service."""
    return Figure(skin=SKIN_B, hair="short", hair_color="#1B1B1B", shirt="#3F4A3C", scale=scale, phase=1.7)


def dot_person(color=None, scale=1.0):
    col = color or C_STEEL
    head = _fill(Circle(radius=0.16), SKIN_A).move_to([0, 0.34, 0])
    body = _fill(RoundedRectangle(corner_radius=0.16, width=0.42, height=0.5), col).move_to([0, -0.02, 0])
    return VGroup(body, head).scale(scale)


def crowd(n=12, cols=None, seed=3, spread=(5.5, 0.9), scale=1.0):
    rng = np.random.RandomState(seed)
    palette = cols or [C_AMBER, C_BLUE, C_GREEN, C_VIOLET, C_RED, C_CYAN]
    g = VGroup()
    for i in range(n):
        p = dot_person(palette[i % len(palette)], scale)
        p.move_to([(rng.rand() - 0.5) * spread[0], (rng.rand() - 0.5) * spread[1], 0])
        g.add(p)
    return g


# =============================================================== robot
def _idle_bot(m, dt):
    m._t += dt
    new = 0.03 * np.sin(m._t * 2.4 + m._ph)
    m.shift(UP * (new - m._off) * m._sc)
    m._off = new
    ph = (m._t + m._ph) % 3.0
    blink = ph < 0.12
    if blink and not m._bl:
        m[4].stretch(0.1, 1)
        m._bl = True
    elif (not blink) and m._bl:
        m[4].stretch(10.0, 1)
        m._bl = False
    m[0][1].set_fill(C_AMBER if int(m._t * 2) % 2 == 0 else "#7A5A12", 1)


class Robot(VGroup):
    """Our own friendly machine. kind='bot' or 'toaster' (a toaster that wants to be a bot)."""

    def __init__(self, color="#2DD4BF", scale=1.0, kind="bot", phase=0.0):
        super().__init__()
        ant = VGroup(Line([0, 1.05, 0], [0, 1.4, 0]).set_stroke(C_STEEL, 5),
                     _fill(Circle(radius=0.09), C_AMBER).move_to([0, 1.45, 0]))
        body = _fill(RoundedRectangle(corner_radius=0.22, width=1.5, height=1.0), color).move_to([0, -0.35, 0])
        body.add(_fill(RoundedRectangle(corner_radius=0.08, width=0.6, height=0.28), "#0F2B2A").move_to([0, -0.35, 0]))
        head = _fill(RoundedRectangle(corner_radius=0.25, width=1.3, height=0.95), color).move_to([0, 0.55, 0])
        screen = _fill(RoundedRectangle(corner_radius=0.15, width=1.0, height=0.62), "#0F2B2A").move_to([0, 0.55, 0])
        eyes = VGroup(_fill(RoundedRectangle(corner_radius=0.05, width=0.16, height=0.22), "#7CFFEA").move_to([-0.22, 0.6, 0]),
                      _fill(RoundedRectangle(corner_radius=0.05, width=0.16, height=0.22), "#7CFFEA").move_to([0.22, 0.6, 0]))
        mouth = ArcBetweenPoints([-0.16, 0.42, 0], [0.16, 0.42, 0], angle=1.2).set_stroke("#7CFFEA", 4)
        arms = VGroup(Line([-0.75, -0.2, 0], [-1.05, -0.55, 0]).set_stroke(C_STEEL, 9),
                      Line([0.75, -0.2, 0], [1.05, -0.55, 0]).set_stroke(C_STEEL, 9))
        extras = VGroup()
        if kind == "toaster":
            body = _fill(RoundedRectangle(corner_radius=0.2, width=1.5, height=1.0), "#B8B8C0").move_to([0, -0.35, 0])
            for sx in (-0.3, 0.3):
                body.add(_fill(RoundedRectangle(corner_radius=0.04, width=0.42, height=0.09), "#222").move_to([sx, -0.0, 0]))
            extras.add(_fill(Rectangle(width=0.3, height=0.2), "#E7C27D").move_to([0.3, 0.12, 0]))
        self.add(ant, body, head, screen, eyes, mouth, arms, extras)
        self.scale(scale)
        self._sc = scale
        self._t = 0.0
        self._ph = phase
        self._off = 0.0
        self._bl = False
        self.add_updater(_idle_bot)


def robot_mood(bot, kind="happy"):
    sc = bot._sc
    c = bot[2].get_center()
    if kind == "happy":
        m = ArcBetweenPoints([-0.16, 0, 0], [0.16, 0, 0], angle=1.2)
    elif kind == "sad":
        m = ArcBetweenPoints([-0.14, 0, 0], [0.14, 0, 0], angle=-1.2)
    elif kind == "open":
        m = Ellipse(width=0.2, height=0.22).set_fill("#7CFFEA", 1)
    else:
        m = Line([-0.14, 0, 0], [0.14, 0, 0])
    m.set_stroke("#7CFFEA", 4)
    if kind != "open":
        m.set_fill(opacity=0)
    bot[5].become(m.scale(sc).move_to(c + DOWN * 0.13 * sc))
    return bot


# =============================================================== props
def compass(r=0.45):
    ring = Circle(radius=r).set_stroke("#D9B26A", 5).set_fill("#1B1712", 1)
    ticks = VGroup(*[Line(np.array([np.cos(a), np.sin(a), 0]) * r * 0.78, np.array([np.cos(a), np.sin(a), 0]) * r * 0.9).set_stroke("#D9B26A", 2)
                     for a in np.linspace(0, TAU, 12, endpoint=False)])
    needle = VGroup(Polygon([0, r * 0.7, 0], [-0.07, 0, 0], [0.07, 0, 0]).set_fill(C_RED, 1).set_stroke(width=0),
                    Polygon([0, -r * 0.7, 0], [-0.07, 0, 0], [0.07, 0, 0]).set_fill(INK, 1).set_stroke(width=0))
    return VGroup(ring, ticks, needle, Dot(radius=0.04, color="#D9B26A"))


def swing_compass(c, angle, t=0.8):
    return Rotate(c[2], angle=angle, about_point=c[0].get_center(), run_time=t)


def stopped_clock(r=0.55):
    face = Circle(radius=r).set_stroke(MUTED, 5).set_fill(PANEL, 1)
    ticks = VGroup(*[Line(np.array([np.cos(a), np.sin(a), 0]) * r * 0.8, np.array([np.cos(a), np.sin(a), 0]) * r * 0.92).set_stroke(MUTED, 3)
                     for a in np.linspace(0, TAU, 12, endpoint=False)])
    h1 = Line(ORIGIN, np.array([0.0, r * 0.55, 0])).set_stroke(INK, 5)
    h2 = Line(ORIGIN, np.array([r * 0.4, -r * 0.1, 0])).set_stroke(INK, 5)
    return VGroup(face, ticks, h1, h2)


def speech_bubble(text, size=26, color=None, tail=DL, max_w=4.2, fill=None):
    col = color or INK
    t = T(text, size, color or "#1A1411", weight=BOLD)
    fit(t, max_w=max_w)
    pad = 0.28
    box = RoundedRectangle(corner_radius=0.3, width=t.width + 2 * pad, height=t.height + 2 * pad)
    box.set_fill(fill or "#F4EFE6", 1).set_stroke(width=0)
    box.move_to(t)
    d = np.array(tail, dtype=float)
    base = box.get_center() + np.array([d[0] * box.width * 0.25, d[1] * box.height / 2.0, 0])
    tri = Polygon(base + np.array([-0.16, 0, 0]), base + np.array([0.16, 0, 0]),
                  base + np.array([d[0] * 0.35, d[1] * 0.45, 0]))
    tri.set_fill(fill or "#F4EFE6", 1).set_stroke(width=0)
    return VGroup(tri, box, t)


def thumb(up=True, s=0.5):
    col = C_GREEN if up else C_RED
    c = Circle(radius=s).set_fill(col, 1).set_stroke(width=0)
    arrow = Polygon([0, 0.28, 0], [-0.24, -0.02, 0], [-0.09, -0.02, 0], [-0.09, -0.26, 0],
                    [0.09, -0.26, 0], [0.09, -0.02, 0], [0.24, -0.02, 0])
    arrow.set_fill(BG, 1).set_stroke(width=0)
    if not up:
        arrow.rotate(PI)
    return VGroup(c, arrow.scale(s / 0.5))


def battery(level=1.0, w=2.6, h=0.9):
    shell = RoundedRectangle(corner_radius=0.14, width=w, height=h).set_stroke(INK, 5).set_fill(opacity=0)
    nub = _fill(Rectangle(width=0.16, height=h * 0.4), INK).next_to(shell, RIGHT, buff=0)
    col = C_GREEN if level > 0.5 else (C_AMBER if level > 0.25 else C_RED)
    fw = max(0.05, (w - 0.24) * level)
    fillb = _fill(RoundedRectangle(corner_radius=0.08, width=fw, height=h - 0.24), col)
    fillb.move_to(shell.get_left() + RIGHT * (0.12 + fw / 2.0))
    return VGroup(shell, fillb, nub)


def set_battery(b, level):
    new = battery(level, b[0].width, b[0].height).move_to(b)
    return Transform(b, new)


def coin(r=0.35, label="$"):
    c = Circle(radius=r).set_fill(C_AMBER, 1).set_stroke("#B8860B", 4)
    t = T(label, int(r * 70), "#7A5A12", weight=BOLD).move_to(c)
    return VGroup(c, t)


def crack(length=2.0, seed=1):
    rng = np.random.RandomState(seed)
    pts = [np.array([0, length / 2, 0])]
    for i in range(7):
        pts.append(np.array([(rng.rand() - 0.5) * 0.5, length / 2 - (i + 1) * length / 7.0, 0]))
    m = VMobject().set_points_as_corners(pts).set_stroke(C_RED, 6)
    return m


def scroll(lines, w=3.6, size=22, color=None):
    rows = VGroup()
    for ln in lines:
        box = Square(side_length=0.26).set_stroke(C_GREEN, 3).set_fill(opacity=0)
        tick = VMobject().set_points_as_corners([[-0.08, 0, 0], [-0.02, -0.08, 0], [0.1, 0.1, 0]]).set_stroke(C_GREEN, 4).move_to(box)
        txt = T(ln, size, "#2B2218")
        rows.add(VGroup(VGroup(box, tick), txt).arrange(RIGHT, buff=0.2))
    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
    paper = _fill(RoundedRectangle(corner_radius=0.12, width=max(w, rows.width + 0.8), height=rows.height + 0.8), "#EAD9B5")
    rows.move_to(paper)
    rolls = VGroup(*[_fill(RoundedRectangle(corner_radius=0.1, width=paper.width + 0.3, height=0.24), "#C9AE78")
                     .move_to(paper.get_top() if k == 0 else paper.get_bottom()) for k in range(2)])
    return VGroup(paper, rolls, rows)


def book(w=0.5, h=1.0, color=None):
    return _fill(Rectangle(width=w, height=h), color or C_VIOLET)


def shelf(cols=9, rows=2, w=5.0, seed=2):
    rng = np.random.RandomState(seed)
    g = VGroup()
    pal = [C_RED, C_BLUE, C_AMBER, C_GREEN, C_VIOLET, C_CYAN, WARM]
    for r in range(rows):
        x = -w / 2
        while x < w / 2 - 0.3:
            bw = 0.22 + rng.rand() * 0.15
            bh = 0.8 + rng.rand() * 0.4
            b = _fill(Rectangle(width=bw, height=bh), pal[rng.randint(len(pal))])
            b.move_to([x + bw / 2, r * 1.5 + bh / 2, 0])
            g.add(b)
            x += bw + 0.03
        g.add(_fill(Rectangle(width=w, height=0.1), "#6B4F34").move_to([0, r * 1.5 - 0.05, 0]))
    return g.move_to(ORIGIN)


def cup(w=0.9, h=1.0):
    body = _fill(Polygon([-w / 2, h / 2, 0], [w / 2, h / 2, 0], [w * 0.36, -h / 2, 0], [-w * 0.36, -h / 2, 0]), "#D8D0C0")
    handle = Arc(radius=0.25, start_angle=-PI / 2, angle=PI).set_stroke("#D8D0C0", 7).move_to([w / 2 + 0.1, 0, 0])
    return VGroup(handle, body)


def terminal(lines, w=6.0, size=22, title="terminal"):
    rows = VGroup(*[T(l, size, c, font=MONO) for l, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    pw, ph = max(w, rows.width + 0.8), rows.height + 1.0
    card = _fill(RoundedRectangle(corner_radius=0.2, width=pw, height=ph), "#0D1117")
    card.set_stroke(LINE_C, 2)
    bar = VGroup(*[Dot(radius=0.06, color=c) for c in (C_RED, C_AMBER, C_GREEN)]).arrange(RIGHT, buff=0.12)
    bar.move_to(card.get_corner(UL) + np.array([0.5, -0.3, 0]))
    ttl = T(title, 16, MUTED, font=MONO).move_to(card.get_top() + DOWN * 0.3)
    rows.move_to(card.get_center() + DOWN * 0.2).align_to(card, LEFT).shift(RIGHT * 0.4)
    return VGroup(card, bar, ttl, rows)


def test_light(color=C_RED, r=0.3):
    return VGroup(Circle(radius=r + 0.08).set_fill("#222", 1).set_stroke(MUTED, 3),
                  _fill(Circle(radius=r), color))


def door(w=2.4, h=3.6, lines=True):
    frame = _fill(Rectangle(width=w + 0.3, height=h + 0.2), "#3A3126")
    panel_ = _fill(Rectangle(width=w, height=h), "#5A4630").move_to(frame.get_center() + DOWN * 0.05)
    knob = _fill(Circle(radius=0.09), C_AMBER).move_to(panel_.get_right() + LEFT * 0.3)
    g = VGroup(frame, panel_, knob)
    if lines:
        for y in (0.45, -0.45):
            g.add(Line([-w / 2 - 0.5, y, 0], [w / 2 + 0.5, y, 0]).set_stroke(C_RED, 8))
    return g


def balance(tilt=0.0, w=4.4):
    post = _fill(Rectangle(width=0.18, height=2.0), C_STEEL).move_to([0, -0.9, 0])
    base = _fill(RoundedRectangle(corner_radius=0.1, width=1.6, height=0.2), C_STEEL).move_to([0, -1.95, 0])
    beam = _fill(RoundedRectangle(corner_radius=0.06, width=w, height=0.14), INK)
    beam.rotate(tilt)
    ends = []
    for sx in (-1, 1):
        e = beam.get_center() + np.array([sx * (w / 2.0) * np.cos(tilt), sx * (w / 2.0) * np.sin(tilt), 0])
        ends.append(e)
    pans = VGroup()
    for e in ends:
        pans.add(Line(e, e + DOWN * 0.9 + LEFT * 0.5).set_stroke(MUTED, 2),
                 Line(e, e + DOWN * 0.9 + RIGHT * 0.5).set_stroke(MUTED, 2),
                 _fill(Rectangle(width=1.3, height=0.1), INK).move_to(e + DOWN * 0.9))
    return VGroup(post, base, beam, pans)


def tower(h=3.0, w=1.3, color="#4A5568", lit=True):
    body = _fill(Rectangle(width=w, height=h), color)
    wins = VGroup()
    for r in range(int(h / 0.55)):
        for c in range(2):
            on = lit and ((r * 3 + c * 5) % 4 != 0)
            wins.add(_fill(Rectangle(width=0.28, height=0.3), C_AMBER if on else "#2A3140")
                     .move_to(body.get_bottom() + np.array([-0.3 + c * 0.6, 0.45 + r * 0.55, 0])))
    return VGroup(body, wins)


def skyline(width=14.0, seed=5, color="#1B2230", base_y=-2.6):
    rng = np.random.RandomState(seed)
    g = VGroup()
    x = -width / 2
    while x < width / 2:
        bw = 0.7 + rng.rand() * 1.0
        bh = 0.8 + rng.rand() * 2.6
        g.add(_fill(Rectangle(width=bw, height=bh), color).move_to([x + bw / 2, base_y + bh / 2, 0]))
        x += bw
    return g


def bars_up(n=5, w=0.5, gap=0.2, maxh=3.0, color=None, grow=1.6):
    g = VGroup()
    for i in range(n):
        h = maxh * (grow ** i) / (grow ** (n - 1))
        g.add(_fill(Rectangle(width=w, height=max(h, 0.15)), color or C_GREEN))
    g.arrange(RIGHT, buff=gap, aligned_edge=DOWN)
    return g


def stock_line(w=5.0, h=2.2, seed=4, up=True, color=None):
    rng = np.random.RandomState(seed)
    xs = np.linspace(0, w, 28)
    base = np.linspace(0, h * 0.7 if up else -h * 0.3, 28)
    ys = base + np.cumsum((rng.rand(28) - 0.5) * 0.3)
    pts = [np.array([x, y, 0]) for x, y in zip(xs, ys)]
    m = VMobject().set_points_as_corners(pts).set_stroke(color or (C_GREEN if up else C_RED), 6)
    axes = VGroup(Line([0, -0.3, 0], [0, h, 0]).set_stroke(LINE_C, 3), Line([0, -0.3, 0], [w, -0.3, 0]).set_stroke(LINE_C, 3))
    g = VGroup(axes, m)
    return g.move_to(ORIGIN)


def ticker(sym="ANT", price="$83.00", color=None):
    card = _fill(RoundedRectangle(corner_radius=0.15, width=3.4, height=1.2), "#0D1117").set_stroke(LINE_C, 2)
    a = T(sym, 40, color or C_AMBER, font=MONO, weight=BOLD)
    b = T(price, 32, INK, font=MONO)
    VGroup(a, b).arrange(RIGHT, buff=0.4).move_to(card)
    return VGroup(card, a, b)


def bell(r=0.6):
    """Bell silhouette: narrow at the top, flared at the lip."""
    top, bot = r, -r * 0.7
    pts_r, pts_l = [], []
    for s in np.linspace(0, 1, 24):
        y = top + (bot - top) * s
        hw = r * (0.22 + 0.78 * s ** 2.0)
        pts_r.append([hw, y, 0])
        pts_l.append([-hw, y, 0])
    body = _fill(Polygon(*(pts_r + pts_l[::-1])), C_AMBER)
    lip = _fill(RoundedRectangle(corner_radius=0.05, width=r * 2.1, height=0.12), "#B8860B").move_to([0, bot, 0])
    clap = _fill(Circle(radius=0.09), "#B8860B").move_to([0, bot - 0.14, 0])
    knob = _fill(Circle(radius=0.08), "#B8860B").move_to([0, top + 0.06, 0])
    return VGroup(knob, body, lip, clap)


def laptop(w=2.0):
    screen = _fill(RoundedRectangle(corner_radius=0.08, width=w, height=w * 0.62), "#0D1117").set_stroke(C_STEEL, 4)
    base = _fill(RoundedRectangle(corner_radius=0.06, width=w * 1.2, height=0.12), C_STEEL).next_to(screen, DOWN, buff=0)
    return VGroup(screen, base)


def question_mark(size=90, color=None):
    return T("?", size, color or C_AMBER, weight=BOLD)


def reel(words, w=3.6):
    """Slot-machine style word reel: one box showing the first word."""
    box = _fill(RoundedRectangle(corner_radius=0.14, width=w, height=0.8), "#0D1117").set_stroke(C_AMBER, 3)
    t = T(words[0], 32, C_AMBER, font=MONO, weight=BOLD).move_to(box)
    return VGroup(box, t)


# =============================================================== stages
def _drift(m, dt):
    m._t += dt
    for i, d in enumerate(m):
        y = d.get_center()[1] + m._v[i] * dt
        if y > m._top:
            y = m._bot
        d.move_to([d.get_center()[0], y, 0])


def dust(n=26, seed=7, color=None, w=None, h=None, speed=0.12):
    rng = np.random.RandomState(seed)
    w = w or FW
    h = h or FH
    g = VGroup()
    for i in range(n):
        d = Dot(radius=0.02 + rng.rand() * 0.035, color=color or INK).set_opacity(0.10 + rng.rand() * 0.18)
        d.move_to([(rng.rand() - 0.5) * w, (rng.rand() - 0.5) * h, 0])
        g.add(d)
    g._t = 0.0
    g._v = [speed * (0.4 + rng.rand()) for _ in range(n)]
    g._top = h / 2
    g._bot = -h / 2
    g.add_updater(_drift)
    return g


def stage(kind="home", floor=True):
    """Layered backdrop. Returns a Group; send it to the back with set_z_index(-10)."""
    pal = {
        "home":   ("#2A2118", "#3D2E20", "#5A4630"),
        "lab":    ("#10161F", "#1A2332", "#2B3648"),
        "dark":   ("#0A0908", "#16110D", "#2A1E18"),
        "city":   ("#0D1420", "#1B2740", "#2B3C5E"),
        "night":  ("#070A12", "#101A30", "#1E2C4A"),
        "gold":   ("#1A130B", "#33240F", "#5C4017"),
        "market": ("#0A1018", "#12202E", "#1C3347"),
    }[kind]
    sky = Rectangle(width=FW + 0.2, height=FH + 0.2).set_fill([pal[0], pal[1]], 1).set_stroke(width=0)
    sky.set_z_index(-20)
    g = Group(sky)
    if floor:
        fl = _fill(Rectangle(width=FW + 0.2, height=FH * 0.22), pal[2]).move_to([0, -FH / 2 + FH * 0.11, 0])
        fl.set_z_index(-15)
        g.add(fl)
    if kind in ("city", "market"):
        sk = skyline(FW + 1, seed=9, color=pal[1] if kind == "market" else "#16203A", base_y=-FH / 2 + FH * 0.22)
        sk.set_z_index(-18)
        g.add(sk)
    if kind == "night":
        rng = np.random.RandomState(11)
        stars = VGroup(*[Dot(radius=0.015 + rng.rand() * 0.03, color=INK).set_opacity(0.3 + rng.rand() * 0.5)
                         .move_to([(rng.rand() - 0.5) * FW, rng.rand() * FH / 2, 0]) for _ in range(60)])
        stars.set_z_index(-19)
        g.add(stars)
    if kind == "lab":
        for k, x in enumerate((-4.5, 0.0, 4.5)):
            wnd = _fill(RoundedRectangle(corner_radius=0.1, width=2.2, height=2.4), "#1E2B40").move_to([x, 0.8, 0])
            wnd.set_z_index(-19)
            g.add(wnd)
    d = dust(color=INK)
    d.set_z_index(-14)
    g.add(d)
    return g


def year_tag(text, sub=None):
    a = T(text, 54, ACCENT, weight=BOLD)
    g = VGroup(a)
    if sub:
        g.add(T(sub, 22, MUTED, font=MONO))
    g.arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    g.to_corner(UL, buff=0.5)
    return g


def note_tag(text, y=None):
    t = T(text, 22, MUTED)
    t.move_to([0, (y if y is not None else -FH / 2 + 0.45), 0])
    return t
