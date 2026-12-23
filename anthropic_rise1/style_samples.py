"""style_samples.py - ONE moment (the walkout, end of 2020) in four visual styles.

Stills only (no video). Run:
    python render_styles.py            -> style_out/StyleA.png ... StyleD.png + contact sheet
Scenes: StyleA cinematic, StyleB whiteboard, StyleC cartoon, StyleD infographic.
ASCII only. New file: nothing existing was changed.
"""
import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from chars import *  # noqa: F401,F403

W_PX, H_PX = 1280, 720


def grid():
    xs = (np.arange(W_PX) / W_PX - 0.5) * FW
    ys = (0.5 - np.arange(H_PX) / H_PX) * FH
    return np.meshgrid(xs, ys)


def to_image(arr):
    arr = np.clip(arr, 0, 1)
    img = ImageMobject((arr * 255).astype("uint8"))
    img.set_height(FH)
    img.move_to(ORIGIN)
    img.set_z_index(-100)
    return img


def vignette(X, Y, strength=0.55):
    r = np.sqrt((X / (FW / 2)) ** 2 + (Y / (FH / 2)) ** 2)
    return 1.0 - strength * np.clip(r - 0.35, 0, 1) ** 1.6


def grain(amount, seed=1):
    rng = np.random.RandomState(seed)
    g = rng.normal(0, amount, (H_PX, W_PX))
    return g[..., None]


# ============================================================ A: cinematic
def cinema_bg():
    X, Y = grid()
    top = np.array([0.020, 0.030, 0.055])
    mid = np.array([0.060, 0.095, 0.150])
    t = np.clip((Y + 4) / 8.0, 0, 1)[..., None]
    img = top * t + mid * (1 - t) * 0.9
    # back wall: cool strip lights
    for k, yy in enumerate((1.6, 2.4, 3.0)):
        band = np.exp(-((Y - yy) / 0.03) ** 2)[..., None]
        img += band * np.array([0.10, 0.25, 0.38]) * (0.5 - 0.1 * k)
    # doorway light
    dx, dy = 4.9, -0.3
    d = np.sqrt((X - dx) ** 2 + ((Y - dy) * 0.55) ** 2)
    glow = np.exp(-d / 1.9)[..., None]
    img += glow * np.array([1.00, 0.72, 0.42]) * 0.95
    door_mask = ((np.abs(X - dx) < 0.85) & (Y > -2.3) & (Y < 2.4)).astype(float)[..., None]
    img = img * (1 - door_mask) + door_mask * np.array([1.0, 0.90, 0.72])
    # god rays
    ang = np.arctan2(Y - dy, X - dx)
    dist = np.sqrt((X - dx) ** 2 + (Y - dy) ** 2)
    rays = (0.5 + 0.5 * np.sin(ang * 17 + np.sin(ang * 5) * 2.0)) ** 2
    cone = np.exp(-((ang - np.pi) / 0.55) ** 2)
    rays = (rays * cone * np.exp(-dist / 7.0) * (dist > 0.9))[..., None]
    img += rays * np.array([1.0, 0.75, 0.45]) * 0.45
    # floor and reflection
    floor = (Y < -2.25)
    fl = np.where(floor, 1.0, 0.0)[..., None]
    refl = np.exp(-((Y + 3.1) / 0.9) ** 2) * np.exp(-((X - 0.5 * dx - 1.0) / 4.5) ** 2)
    img = img * (1 - 0.35 * fl) + fl * refl[..., None] * np.array([0.9, 0.6, 0.3]) * 0.55
    img *= vignette(X, Y)[..., None]
    img += grain(0.012)
    return to_image(img)


def walker(x, scale=1.0, phase=0.0, col="#05070B", carry=False):
    s = scale
    fl = -2.35
    base = np.array([x, fl, 0.0])
    sw = np.sin(phase)
    parts = VGroup()
    hip = base + np.array([0, 1.15 * s, 0])
    sh = base + np.array([0.0, 2.05 * s, 0])
    torso = Polygon(sh + [-0.26 * s, 0, 0], sh + [0.26 * s, 0, 0], hip + [0.2 * s, 0, 0], hip + [-0.2 * s, 0, 0])
    torso.set_fill(col, 1).set_stroke(col, 2)
    head = Circle(radius=0.19 * s).set_fill(col, 1).set_stroke(col, 1).move_to(sh + [0.03 * s, 0.34 * s, 0])
    for sgn in (-1, 1):
        foot = hip + np.array([sgn * sw * 0.42 * s, -1.15 * s + (0.07 * s if sgn * sw > 0 else 0), 0])
        parts.add(Line(hip, foot).set_stroke(col, 15 * s))
        parts.add(Dot(foot, radius=0.08 * s, color=col))
        hand = sh + np.array([-sgn * sw * 0.36 * s, -0.95 * s, 0])
        parts.add(Line(sh + [0, -0.05 * s, 0], hand).set_stroke(col, 11 * s))
    coat = Polygon(hip + [-0.2 * s, 0.1 * s, 0], hip + [0.2 * s, 0.1 * s, 0], hip + [0.3 * s, -0.55 * s, 0], hip + [-0.3 * s, -0.55 * s, 0])
    coat.set_fill(col, 1).set_stroke(col, 2)
    shoulders = Ellipse(width=0.62 * s, height=0.3 * s).set_fill(col, 1).set_stroke(col, 1).move_to(sh + [0, -0.06 * s, 0])
    neck = Line(sh, sh + [0.02 * s, 0.22 * s, 0]).set_stroke(col, 8 * s)
    if int(phase * 10) % 2 == 0:
        parts.add(coat)
    parts.add(torso, shoulders, neck, head)
    rim = parts.copy().set_color("#FFB86B").set_opacity(0.85).shift(RIGHT * 0.045 * max(s, 0.6))
    shadow = Polygon(base + [0, 0, 0], base + [-3.4 * s, -0.26, 0], base + [-3.4 * s, -0.5 * s, 0], base + [0.5 * s, -0.12, 0])
    shadow.set_fill("#000000", 0.35).set_stroke(width=0)
    out = VGroup(shadow, rim, parts)
    if carry:
        orb = VGroup(*[Circle(radius=r).set_fill("#FFC76B", o).set_stroke(width=0) for r, o in ((0.5, 0.05), (0.3, 0.12), (0.17, 0.35), (0.08, 1.0))])
        orb.move_to(sh + np.array([0.28 * s, -0.9 * s, 0]))
        out.add(orb)
    return out


class StyleA(CAScene):
    def construct(self):
        self.camera.background_color = "#04060A"
        self.add(cinema_bg())
        rng = np.random.RandomState(11)
        # back row: desks and monitors (cool light)
        for x in np.linspace(-6.6, 1.6, 6):
            d = Rectangle(width=1.5, height=0.1).set_fill("#070A10", 1).set_stroke(width=0).move_to([x, -1.55, 0])
            m = Rectangle(width=0.62, height=0.4).set_fill("#2B6C9A", 0.75).set_stroke(width=0).move_to([x, -1.18, 0])
            self.add(d, m)
        # eleven walkers with depth
        n = 11
        xs = np.linspace(-5.7, 3.5, n)
        for i, x in enumerate(xs):
            depth = 0.82 + 0.28 * ((i * 7) % 5) / 4.0
            col = "#04060A"
            self.add(walker(x + 0.12 * ((i * 3) % 3), scale=depth, phase=i * 1.3, col=col, carry=(i == n - 1)))
        # dust in the light
        for _ in range(90):
            x = rng.uniform(-1, 7)
            y = rng.uniform(-2.2, 3.2)
            r = rng.uniform(0.012, 0.04)
            self.add(Dot([x, y, 0], radius=r, color="#FFE2B0").set_opacity(rng.uniform(0.1, 0.6)))
        # foreground blurred desk edge
        fg = Polygon([-7.2, -4.1, 0], [7.2, -4.1, 0], [7.2, -3.35, 0], [3, -3.1, 0], [-4, -3.25, 0], [-7.2, -3.0, 0])
        fg.set_fill("#020305", 0.96).set_stroke(width=0)
        self.add(fg)
        # cinema bars + lower third
        for sgn in (1, -1):
            self.add(Rectangle(width=FW + 1, height=0.75).set_fill("#000000", 1).set_stroke(width=0).move_to([0, sgn * (FH / 2 - 0.37), 0]).set_z_index(40))
        l1 = T("DECEMBER 2020", 20, "#FFC76B", weight=BOLD).to_corner(DL, buff=0.95).set_z_index(50)
        l2 = T("Eleven researchers walk out", 34, "#F4EFE6", weight=BOLD).next_to(l1, UP, buff=0.12, aligned_edge=LEFT).set_z_index(50)
        self.add(l1, l2)
        self.add(T("A  M I N D S C O P E  S T O R Y", 14, "#8A8070").to_corner(UR, buff=0.95).set_z_index(50))


# ============================================================ B: whiteboard
def wob(m, amp=0.018, seed=1):
    rng = np.random.RandomState(seed)
    for sm in m.family_members_with_points():
        sm.points = sm.points + rng.normal(0, amp, sm.points.shape) * np.array([1, 1, 0])
    return m


def paper_bg():
    X, Y = grid()
    base = np.array([0.965, 0.955, 0.93])
    img = np.ones((H_PX, W_PX, 3)) * base
    img *= vignette(X, Y, 0.10)[..., None]
    img += grain(0.012, 3)
    return to_image(img)


def stick(x, y=-2.2, col="#1F3A5F", s=1.0, seed=1, bag=False):
    head = Circle(radius=0.2 * s).move_to([x, y + 1.85 * s, 0])
    body = Line([x, y + 1.62 * s, 0], [x, y + 0.85 * s, 0])
    arms = VMobject().set_points_as_corners([[x - 0.45 * s, y + 1.05 * s, 0], [x, y + 1.45 * s, 0], [x + 0.45 * s, y + 1.1 * s, 0]])
    legs = VMobject().set_points_as_corners([[x - 0.35 * s, y, 0], [x, y + 0.85 * s, 0], [x + 0.38 * s, y + 0.02 * s, 0]])
    g = VGroup(head, body, arms, legs).set_stroke(col, 6).set_fill(opacity=0)
    if bag:
        g.add(RoundedRectangle(corner_radius=0.05, width=0.32 * s, height=0.4 * s).move_to([x - 0.36 * s, y + 0.95 * s, 0]).set_stroke(col, 5).set_fill("#F5D76E", 0.9))
    wob(g, 0.012, seed)
    return g


class StyleB(CAScene):
    def construct(self):
        self.camera.background_color = "#F6F3EC"
        self.add(paper_bg())
        ink = "#1F3A5F"
        red = "#D64545"
        # the lab building
        lab_box = Rectangle(width=4.3, height=3.0).set_stroke(ink, 6).set_fill("#FFFFFF", 0.0).move_to([-4.2, 0.5, 0])
        roof = Polygon([-6.55, 2.0, 0], [-4.2, 3.0, 0], [-1.85, 2.0, 0]).set_stroke(ink, 6).set_fill(opacity=0)
        win = VGroup(*[Square(0.55).set_stroke(ink, 4).move_to([-5.3 + 1.1 * i, 1.2 + 0.0, 0]) for i in range(3)])
        dr = Rectangle(width=0.9, height=1.5).set_stroke(ink, 5).move_to([-2.4, -0.45, 0])
        wob(VGroup(lab_box, roof, win, dr), 0.02, 4)
        label = T("FAMOUS LAB", 26, ink, weight=BOLD).move_to([-4.2, 0.1, 0]).rotate(-0.03)
        self.add(lab_box, roof, win, dr, label)
        # stream of stick people
        for i in range(11):
            self.add(stick(-1.8 + 0.5 * i, y=-2.25 + 0.05 * np.sin(i), col=[ink, red, "#2E8B57"][i % 3], s=0.82, seed=i, bag=(i == 10)))
        # arrow
        arr = CurvedArrow([-2.0, -2.9, 0], [5.6, -2.9, 0], angle=0.35, color=red).set_stroke(width=7)
        wob(arr, 0.01, 8)
        self.add(arr)
        # worry cloud
        cloud = VGroup(RoundedRectangle(corner_radius=0.55, width=4.6, height=1.35).move_to([1.5, 2.45, 0]),
                       Circle(radius=0.12).move_to([0.2, 1.62, 0]), Circle(radius=0.07).move_to([-0.15, 1.35, 0]))
        cloud.set_stroke(red, 5).set_fill("#FFFFFF", 1)
        wob(cloud, 0.012, 9)
        w1 = T("capability is rising", 22, red, weight=BOLD).move_to([1.5, 2.55, 0])
        w2 = T("faster than understanding", 22, red, weight=BOLD).move_to([1.5, 2.1, 0])
        self.add(cloud, w1, w2)
        trail = DashedLine([-1.7, 1.0, 0], [0.9, 1.9, 0], dash_length=0.18).set_stroke(red, 4)
        self.add(trail)
        # big number + highlighter
        hl = Rectangle(width=2.2, height=0.5).set_fill("#FFE66B", 0.85).set_stroke(width=0).move_to([4.7, 1.5, 0]).rotate(-0.04)
        n = T("11 left", 52, ink, weight=BOLD).move_to([4.7, 1.6, 0]).rotate(-0.04)
        self.add(hl, n)
        newco = VGroup(Rectangle(width=2.6, height=1.5), Line([-1.3, 0.75, 0], [0, 1.4, 0]), Line([1.3, 0.75, 0], [0, 1.4, 0])).set_stroke("#2E8B57", 6).move_to([5.4, -0.2, 0])
        wob(newco, 0.02, 12)
        self.add(newco, T("NEW HOME", 22, "#2E8B57", weight=BOLD).move_to([5.4, -0.3, 0]).rotate(0.03))
        self.add(T("Dec 2020", 28, "#6A6A6A").to_corner(DL, buff=0.5))
        self.add(T("MINDSCOPE", 16, "#8A8A8A").to_corner(UR, buff=0.5))


# ============================================================ C: cartoon
def cartoon_bg():
    X, Y = grid()
    top = np.array([1.00, 0.80, 0.55])
    bot = np.array([0.50, 0.78, 0.92])
    t = np.clip((Y + 4) / 8.0, 0, 1)[..., None]
    img = bot * (1 - t) + top * t
    sun = np.exp(-(((X - 4.8) ** 2 + (Y - 2.4) ** 2)) / 1.5)[..., None]
    img += sun * np.array([0.5, 0.35, 0.1])
    img *= vignette(X, Y, 0.18)[..., None]
    return to_image(img)


class StyleC(CAScene):
    def construct(self):
        self.camera.background_color = "#F2B87A"
        self.add(cartoon_bg())
        ground = Rectangle(width=FW + 1, height=2.2).set_fill("#6B4F7A", 1).set_stroke(width=0).move_to([0, -3.3, 0])
        self.add(ground)
        # big open door with warm light
        frame = RoundedRectangle(corner_radius=0.9, width=2.6, height=5.0).set_fill("#FFF3C4", 1).set_stroke("#3A2A3F", 10).move_to([5.3, -0.3, 0])
        glow = VGroup(*[Circle(radius=r).set_fill("#FFE08A", o).set_stroke(width=0) for r, o in ((2.8, 0.10), (2.0, 0.16), (1.2, 0.3))]).move_to(frame.get_center())
        self.add(glow, frame)
        # hills and sun
        self.add(Circle(radius=0.8).set_fill("#FFD36B", 1).set_stroke(width=0).move_to([-5.5, 2.5, 0]))
        for x, c in ((-6.2, "#4E9E7A"), (-3.2, "#3F8B6A")):
            self.add(Circle(radius=2.2).set_fill(c, 1).set_stroke(width=0).move_to([x, -3.7, 0]).set_z_index(-1))
        # characters
        cast = [
            dict(skin=SKIN_C, hair="curly", hair_color="#2B1B16", shirt="#E8743B", glasses=False),
            dict(skin=SKIN_A, hair="long", hair_color="#7A3E1D", shirt="#2DD4BF", glasses=True),
            dict(skin=SKIN_B, hair="short", hair_color="#1A1411", shirt="#A78BFA", glasses=False),
            dict(skin=SKIN_D, hair="bun", hair_color="#3B2A20", shirt="#F43F5E", glasses=True),
            dict(skin=SKIN_A, hair="short", hair_color="#B9741F", shirt="#38BDF8", glasses=False),
        ]
        xs = [-5.4, -3.3, -1.3, 0.7, 2.6]
        moods = [("flat", "worried"), ("open", "up"), ("smile", "none"), ("flat", "worried"), ("smile", "up")]
        for i, (cfg, x) in enumerate(zip(cast, xs)):
            f = Figure(scale=1.0 - 0.04 * i, **cfg)
            mood(f, *moods[i])
            f.move_to([x, -1.55, 0])
            f.clear_updaters()
            sh = Ellipse(width=1.5, height=0.28).set_fill("#000000", 0.28).set_stroke(width=0).move_to([x, -2.75, 0])
            self.add(sh, f)
        # speech and thought bubbles
        b1 = speech_bubble("Something feels off.", 26, tail=DR, max_w=3.6).move_to([-4.5, 0.9, 0])
        b2 = speech_bubble("We can do this safely.", 26, tail=DL, max_w=3.6, fill="#E8FFF9").move_to([0.9, 1.5, 0])
        self.add(b1, b2)
        rb = Robot(scale=0.7)
        robot_mood(rb, "happy")
        rb.move_to([4.2, -2.0, 0]).clear_updaters()
        self.add(rb)
        t = T("Year 2020: the great walkout", 34, "#2B1A33", weight=BOLD).to_edge(UP, buff=0.5)
        self.add(t)
        self.add(T("MINDSCOPE", 16, "#2B1A33").to_corner(DR, buff=0.4))


# ============================================================ D: infographic
def info_bg():
    X, Y = grid()
    img = np.ones((H_PX, W_PX, 3)) * np.array([0.055, 0.065, 0.085])
    gx = ((np.abs((X * 2) % 1.0 - 0.5) > 0.495) | (np.abs((Y * 2) % 1.0 - 0.5) > 0.495)).astype(float)
    img += gx[..., None] * 0.035
    img *= vignette(X, Y, 0.35)[..., None]
    return to_image(img)


class StyleD(CAScene):
    def construct(self):
        self.camera.background_color = "#0E1118"
        self.add(info_bg())
        amber, cyan, ink = "#F5B93E", "#38BDF8", "#E6EAF2"
        # two entity cards
        a = RoundedRectangle(corner_radius=0.25, width=4.0, height=3.0).set_fill("#151B28", 1).set_stroke("#2B3750", 3).move_to([-4.2, 0.4, 0])
        b = RoundedRectangle(corner_radius=0.25, width=4.0, height=3.0).set_fill("#151B28", 1).set_stroke(amber, 4).move_to([4.2, 0.4, 0])
        self.add(a, b)
        self.add(T("OPENAI", 26, "#8A96B8", weight=BOLD).move_to(a.get_top() + DOWN * 0.45))
        self.add(T("ANTHROPIC", 26, amber, weight=BOLD).move_to(b.get_top() + DOWN * 0.45))
        self.add(T("GPT-3: ~100x larger", 20, "#8A96B8").move_to(a.get_center() + UP * 0.2))
        for i, h in enumerate((0.12, 0.9)):
            self.add(Rectangle(width=0.5, height=h).set_fill(cyan if i else "#4A5568", 1).set_stroke(width=0).move_to(a.get_bottom() + UP * (0.2 + h / 2) + RIGHT * (-0.4 + 0.8 * i)))
        self.add(T("Founded 2021", 20, ink).move_to(b.get_center() + DOWN * 0.3))
        self.add(T("Public benefit corp", 18, "#8A96B8").move_to(b.get_center() + DOWN * 0.75))
        # people flowing across
        for i in range(11):
            t = i / 10.0
            x = -1.7 + 3.4 * t
            y = 0.3
            p = dot_person(amber, 0.72).move_to([x, y, 0])
            p.set_opacity(0.35 + 0.65 * t)
            self.add(p)
            if i < 10:
                self.add(Line([x + 0.2, y, 0], [x + 0.28, y, 0]).set_stroke(amber, 2).set_opacity(0.4))
        self.add(Arrow([-2.15, 1.4, 0], [2.15, 1.4, 0], buff=0, color=amber, stroke_width=6, max_tip_length_to_length_ratio=0.06))
        big = T("11", 120, amber, weight=BOLD).move_to([-0.6, 2.75, 0])
        self.add(big, T("researchers", 26, ink).next_to(big, RIGHT, buff=0.3, aligned_edge=DOWN))
        # timeline
        y0 = -2.7
        self.add(Line([-6.2, y0, 0], [6.2, y0, 0]).set_stroke("#2B3750", 4))
        for x, yr, tx in ((-5.0, "2016", "joins OpenAI"), (-1.5, "2020", "GPT-3, then the exit"), (2.2, "2021", "Anthropic founded"), (5.4, "2026", "listed on Nasdaq")):
            self.add(Dot([x, y0, 0], radius=0.12, color=amber if yr in ("2020", "2021") else cyan))
            self.add(T(yr, 22, ink, weight=BOLD).move_to([x, y0 + 0.45, 0]))
            self.add(T(tx, 16, "#8A96B8").move_to([x, y0 - 0.4, 0]))
        self.add(T("THE WALKOUT, IN NUMBERS", 16, "#6A7590").to_corner(UL, buff=0.5))
        self.add(T("MINDSCOPE", 16, "#6A7590").to_corner(UR, buff=0.5))
