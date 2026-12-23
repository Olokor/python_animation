"""MindScope visual language: colors, type, and reusable vector illustrations.

Every helper returns plain Manim mobjects so scenes stay readable.
"""
from __future__ import annotations

import math
import os
from pathlib import Path

import numpy as np
from manim import *  # noqa: F401,F403

# ---------------------------------------------------------------- fonts ---
_FONT_DIR = Path(__file__).resolve().parent.parent / "assets" / "fonts"
try:  # register bundled Inter so local renders match the master
    import manimpango

    if _FONT_DIR.exists():
        for f in _FONT_DIR.glob("*.otf"):
            manimpango.register_font(str(f))
except Exception:  # pragma: no cover
    pass

FONT = "Inter"
FONT_DISPLAY = "Inter Display"

# --------------------------------------------------------------- colors ---
BG = "#06080E"
BG_PANEL = "#0E1320"
BG_CARD = "#141B2B"
LINE = "#26304A"
INK = "#E9EDF5"          # primary text
INK_DIM = "#8A93A8"      # secondary text
INK_FAINT = "#4A5368"
TRUTH = "#49D3FF"        # evidence / truth / critical thinking
TRUTH_DEEP = "#1A7FB0"
LIE = "#FF4D61"          # falsehood / misinformation
LIE_DEEP = "#8E1E2C"
EMO = "#FFB547"          # emotion / attention / creative thinking
EMO_DEEP = "#9A5B0E"
OK = "#5BE3A1"           # verified
VIOLET = "#9B8CFF"       # questions / curiosity

SAFE_W = config.frame_width - 1.2
SAFE_H = config.frame_height - 0.9


# ----------------------------------------------------------------- text ---
def T(text, size=36, color=INK, weight=NORMAL, font=FONT, **kw):
    return Text(text, font=font, font_size=size, color=color, weight=weight, **kw)


def H(text, size=64, color=INK, weight=BOLD):
    return Text(text, font=FONT_DISPLAY, font_size=size, color=color, weight=weight)


def spaced(text, size=26, color=INK_DIM, weight=MEDIUM, spacing=0.12):
    """Letter-spaced small caps style label."""
    t = Text(text, font=FONT, font_size=size, color=color, weight=weight)
    # widen glyph spacing manually
    chars = [c for c in t]
    if len(chars) > 1:
        for i, c in enumerate(chars):
            c.shift(RIGHT * spacing * i * size / 26 * 0.18)
        t.move_to(ORIGIN)
    return t


def fit(m, max_w=SAFE_W, max_h=SAFE_H):
    if m.width > max_w:
        m.scale_to_fit_width(max_w)
    if m.height > max_h:
        m.scale_to_fit_height(max_h)
    return m


def glow(m, color=TRUTH, layers=7, spread=0.035, opacity=0.13):
    """Soft halo: widened, transparent stroked copies behind a mobject."""
    g = VGroup()
    for i in range(layers, 0, -1):
        c = m.copy()
        c.set_fill(opacity=0)
        c.set_stroke(color, width=i * spread * 100, opacity=opacity * (1 - i / (layers + 1)) + 0.02)
        g.add(c)
    return g


def glow_text(text_m, color=TRUTH, layers=6):
    return VGroup(glow(text_m, color, layers=layers, spread=0.05, opacity=0.16), text_m)


def statement(lines, colors=None, size=60, highlight=None, hl_color=TRUTH):
    """Big centred key statement. `highlight` is a word to glow."""
    colors = colors or [INK] * len(lines)
    rows = VGroup(*[H(l, size=size, color=c) for l, c in zip(lines, colors)])
    rows.arrange(DOWN, buff=0.38)
    fit(rows, SAFE_W - 0.4)
    return rows


def rule(width=3.0, color=TRUTH, opacity=0.8):
    return Line(LEFT * width / 2, RIGHT * width / 2, stroke_color=color, stroke_width=2, stroke_opacity=opacity)


def tag(text, color=LIE, size=20):
    t = T(text, size=size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.35, height=t.height + 0.22,
                           stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.10)
    return VGroup(box, t.move_to(box))


def stamp(text, color=LIE, size=40, angle=-12):
    t = T(text, size=size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.06, width=t.width + 0.5, height=t.height + 0.32,
                           stroke_color=color, stroke_width=5, fill_opacity=0)
    g = VGroup(box, t.move_to(box))
    g.rotate(angle * DEGREES)
    return g


def pill(text, color=TRUTH, size=26, fill=0.12, weight=BOLD, pad=0.45):
    t = T(text, size=size, color=color, weight=weight)
    box = RoundedRectangle(corner_radius=(t.height + 0.34) / 2, width=t.width + pad, height=t.height + 0.34,
                           stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=fill)
    return VGroup(box, t.move_to(box))


def label_box(text, color=TRUTH, size=28, w=None, h=0.9, fill=0.08):
    t = T(text, size=size, color=INK, weight=BOLD)
    w = w or t.width + 0.7
    box = RoundedRectangle(corner_radius=0.14, width=w, height=h, stroke_color=color, stroke_width=2.5,
                           fill_color=color, fill_opacity=fill)
    if t.width > w - 0.3:
        t.scale_to_fit_width(w - 0.3)
    return VGroup(box, t.move_to(box))


def flow_arrow(a, b, color=INK_DIM, buff=0.15, sw=3):
    return Arrow(a, b, buff=buff, stroke_width=sw, color=color, max_tip_length_to_length_ratio=0.18,
                 tip_length=0.18)


# ---------------------------------------------------------- background ---
def background_image(path: Path, portrait=False):
    """Generate (once) a subtle vignette + faint grid PNG used as backdrop."""
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        from PIL import Image

        W, Hh = (2160, 3840) if portrait else (3840, 2160)
        y, x = np.mgrid[0:Hh, 0:W].astype(np.float32)
        cx, cy = W / 2, Hh / 2
        r = np.sqrt(((x - cx) / (W * 0.5)) ** 2 + ((y - cy) / (Hh * 0.5)) ** 2)
        base = np.array([6, 8, 14], np.float32)
        centre = np.array([16, 22, 38], np.float32)
        t = np.clip(1 - r / 1.25, 0, 1) ** 1.6
        img = base + (centre - base) * t[..., None]
        grid = ((x % 160) < 2) | ((y % 160) < 2)
        img[grid] += 4 * t[grid][..., None]
        rng = np.random.default_rng(3)
        img += rng.normal(0, 1.1, img.shape)
        Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path)
    im = ImageMobject(str(path))
    if portrait:
        im.scale_to_fit_height(config.frame_height * 2.0)
    else:
        im.scale_to_fit_width(config.frame_width * 2.0)
    return im


# ------------------------------------------------------------- objects ---
def phone(height=5.6):
    w = height * 0.49
    body = RoundedRectangle(corner_radius=0.42, width=w, height=height, stroke_color="#3A4560", stroke_width=4,
                            fill_color="#0B0F18", fill_opacity=1)
    screen = RoundedRectangle(corner_radius=0.32, width=w - 0.22, height=height - 0.22, stroke_width=0,
                              fill_color="#101828", fill_opacity=1)
    notch = RoundedRectangle(corner_radius=0.09, width=w * 0.32, height=0.18, stroke_width=0,
                             fill_color="#05070B", fill_opacity=1).move_to(screen.get_top() + DOWN * 0.22)
    bar = RoundedRectangle(corner_radius=0.03, width=w * 0.34, height=0.06, stroke_width=0,
                           fill_color="#4A5368", fill_opacity=1).move_to(screen.get_bottom() + UP * 0.16)
    clock = T("7:02", size=44, color=INK, weight=LIGHT).move_to(screen.get_top() + DOWN * 0.85)
    date = T("Tuesday", size=16, color=INK_DIM).next_to(clock, DOWN, buff=0.08)
    g = VGroup(body, screen, notch, bar, clock, date)
    g.screen = screen
    return g


def notification(title, sub, color=TRUTH, width=2.45):
    box = RoundedRectangle(corner_radius=0.14, width=width, height=0.62, stroke_width=1, stroke_color=LINE,
                           fill_color="#1B2336", fill_opacity=0.97)
    icon = RoundedRectangle(corner_radius=0.06, width=0.3, height=0.3, stroke_width=0, fill_color=color,
                            fill_opacity=1).move_to(box.get_left() + RIGHT * 0.28)
    t = T(title, size=13, color=INK, weight=BOLD)
    s = T(sub, size=10, color=INK_DIM)
    txt = VGroup(t, s).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
    if txt.width > width - 0.75:
        txt.scale_to_fit_width(width - 0.75)
    txt.next_to(icon, RIGHT, buff=0.14)
    return VGroup(box, icon, txt)


def text_lines(n=3, width=1.6, gap=0.16, color=INK_FAINT, sw=5, last=0.6, seed=0):
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(n):
        w = width * (last if i == n - 1 else rng.uniform(0.8, 1.0))
        g.add(Line(ORIGIN, RIGHT * w, stroke_color=color, stroke_width=sw).shift(DOWN * gap * i))
    return g


def card(kind, w=1.9, h=1.3, seed=0, accent=None):
    """Small media artifacts floating in the information world."""
    rng = np.random.default_rng(seed)
    accent = accent or [TRUTH, EMO, LIE, VIOLET, OK][seed % 5]
    box = RoundedRectangle(corner_radius=0.1, width=w, height=h, stroke_color=LINE, stroke_width=1.5,
                           fill_color=BG_CARD, fill_opacity=0.95)
    g = VGroup(box)
    tl = box.get_corner(UL) + np.array([0.15, -0.18, 0])
    if kind == "news":
        head = Line(ORIGIN, RIGHT * (w - 0.3), stroke_color=INK, stroke_width=7).move_to(tl, aligned_edge=LEFT)
        img = Rectangle(width=w * 0.38, height=h * 0.45, stroke_width=0, fill_color=accent, fill_opacity=0.35)
        img.move_to(box.get_corner(DL) + np.array([0.15 + w * 0.19, 0.15 + h * 0.225, 0]))
        lines = text_lines(4, w * 0.45, 0.13, sw=3.5, seed=seed).next_to(img, RIGHT, buff=0.12, aligned_edge=UP)
        g.add(head, img, lines)
    elif kind == "post":
        av = Circle(radius=0.13, stroke_width=0, fill_color=accent, fill_opacity=0.9).move_to(tl + RIGHT * 0.1 + DOWN * 0.05)
        name = Line(ORIGIN, RIGHT * 0.7, stroke_color=INK, stroke_width=4).next_to(av, RIGHT, buff=0.1)
        lines = text_lines(3, w - 0.35, 0.15, sw=4, seed=seed).next_to(av, DOWN, buff=0.18, aligned_edge=LEFT)
        heart = T("♥ " + str(rng.integers(2, 99)) + "K", size=12, color=LIE).move_to(box.get_corner(DR) + np.array([-0.35, 0.15, 0]))
        g.add(av, name, lines, heart)
    elif kind == "chart":
        n = 6
        vals = rng.uniform(0.2, 1.0, n)
        bars = VGroup(*[Rectangle(width=(w - 0.5) / n * 0.65, height=v * (h - 0.45), stroke_width=0, fill_color=accent,
                                  fill_opacity=0.85) for v in vals]).arrange(RIGHT, buff=(w - 0.5) / n * 0.35, aligned_edge=DOWN)
        bars.move_to(box.get_bottom() + UP * 0.18, aligned_edge=DOWN)
        axis = Line(bars.get_corner(DL) + LEFT * 0.05, bars.get_corner(DR) + RIGHT * 0.05, stroke_color=INK_DIM, stroke_width=2)
        g.add(bars, axis)
    elif kind == "video":
        thumb = Rectangle(width=w - 0.25, height=h - 0.42, stroke_width=0, fill_color=accent, fill_opacity=0.3).move_to(box.get_top() + DOWN * (0.12 + (h - 0.42) / 2))
        play = Triangle(fill_color=INK, fill_opacity=0.9, stroke_width=0).scale(0.12).rotate(-PI / 2).move_to(thumb)
        ring = Circle(radius=0.2, stroke_color=INK, stroke_width=2).move_to(thumb)
        meta = Line(ORIGIN, RIGHT * (w * 0.6), stroke_color=INK_FAINT, stroke_width=4).next_to(thumb, DOWN, buff=0.1, aligned_edge=LEFT)
        g.add(thumb, ring, play, meta)
    elif kind == "article":
        head = text_lines(2, w - 0.3, 0.16, color=INK, sw=5, last=0.7, seed=seed).move_to(tl, aligned_edge=UL)
        body = text_lines(4, w - 0.3, 0.12, sw=3, seed=seed + 1).next_to(head, DOWN, buff=0.16, aligned_edge=LEFT)
        g.add(head, body)
    elif kind == "quote":
        q = T("“", size=50, color=accent, weight=BOLD).move_to(tl + DOWN * 0.08 + RIGHT * 0.05)
        lines = text_lines(3, w - 0.6, 0.15, color=INK, sw=4, seed=seed).next_to(q, RIGHT, buff=0.1).align_to(q, UP).shift(DOWN * 0.15)
        g.add(q, lines)
    elif kind == "ad":
        badge = T("AD", size=14, color=BG, weight=BOLD)
        bb = RoundedRectangle(corner_radius=0.05, width=0.42, height=0.24, stroke_width=0, fill_color=EMO, fill_opacity=1)
        b = VGroup(bb, badge.move_to(bb)).move_to(tl + RIGHT * 0.12 + DOWN * 0.02)
        star = Star(5, outer_radius=0.28, stroke_width=0, fill_color=EMO, fill_opacity=0.8).move_to(box.get_center() + LEFT * 0.4 + DOWN * 0.08)
        lines = text_lines(2, 0.7, 0.18, color=INK, sw=5, seed=seed).next_to(star, RIGHT, buff=0.2)
        g.add(b, star, lines)
    return g


def headline_card(text, color=INK, w=4.2, size=26, sub=None, accent=TRUTH):
    t = T(text, size=size, color=color, weight=BOLD)
    if t.width > w - 0.5:
        t.scale_to_fit_width(w - 0.5)
    items = [t]
    if sub:
        items.append(T(sub, size=16, color=INK_DIM))
    inner = VGroup(*items).arrange(DOWN, buff=0.12)
    box = RoundedRectangle(corner_radius=0.14, width=w, height=inner.height + 0.6, stroke_color=accent, stroke_width=2,
                           fill_color=BG_CARD, fill_opacity=0.97)
    bar = Rectangle(width=0.09, height=box.height - 0.3, stroke_width=0, fill_color=accent, fill_opacity=1).move_to(box.get_left() + RIGHT * 0.17)
    return VGroup(box, bar, inner.move_to(box).shift(RIGHT * 0.08))


def person(color=INK_DIM, scale=1.0, eyes=True):
    head = Circle(radius=0.32, stroke_width=0, fill_color=color, fill_opacity=1).shift(UP * 0.62)
    body = RoundedRectangle(corner_radius=0.32, width=0.9, height=0.95, stroke_width=0, fill_color=color, fill_opacity=1).shift(DOWN * 0.2)
    g = VGroup(body, head)
    if eyes:
        e = VGroup(Dot(radius=0.035, color=BG), Dot(radius=0.035, color=BG)).arrange(RIGHT, buff=0.14).move_to(head).shift(UP * 0.02)
        g.add(e)
    g.scale(scale)
    return g


def bubble(text, color=INK, width=None, size=24, point="down-left", border=INK_DIM):
    t = T(text, size=size, color=color, weight=MEDIUM)
    if width and t.width > width:
        t.scale_to_fit_width(width)
    box = RoundedRectangle(corner_radius=0.2, width=t.width + 0.6, height=t.height + 0.45, stroke_color=border, stroke_width=2,
                           fill_color=BG_PANEL, fill_opacity=0.98)
    if point == "down-left":
        p = box.get_corner(DL) + RIGHT * 0.45
        tail = Polygon(p, p + RIGHT * 0.35, p + DOWN * 0.32 + LEFT * 0.05, stroke_color=border, stroke_width=2, fill_color=BG_PANEL, fill_opacity=0.98)
    else:
        p = box.get_corner(DR) + LEFT * 0.45
        tail = Polygon(p, p + LEFT * 0.35, p + DOWN * 0.32 + RIGHT * 0.05, stroke_color=border, stroke_width=2, fill_color=BG_PANEL, fill_opacity=0.98)
    cover = Line(tail.get_vertices()[0], tail.get_vertices()[1], stroke_color=BG_PANEL, stroke_width=4)
    return VGroup(tail, box, cover, t.move_to(box))


def magnifier(r=0.55, color=TRUTH):
    lens = Circle(radius=r, stroke_color=color, stroke_width=7, fill_color=color, fill_opacity=0.08)
    shine = Arc(radius=r * 0.7, start_angle=100 * DEGREES, angle=60 * DEGREES, stroke_color=INK, stroke_width=3, stroke_opacity=0.6)
    handle = Line(ORIGIN, RIGHT * r * 1.1, stroke_color=color, stroke_width=14).rotate(-45 * DEGREES, about_point=ORIGIN)
    handle.shift(lens.point_at_angle(-45 * DEGREES) - handle.get_start())
    return VGroup(handle, lens, shine)


def doc_icon(w=0.7, color=INK_DIM, check=False):
    h = w * 1.3
    c = w * 0.28
    pts = [LEFT * w / 2 + UP * h / 2, RIGHT * (w / 2 - c) + UP * h / 2, RIGHT * w / 2 + UP * (h / 2 - c), RIGHT * w / 2 + DOWN * h / 2, LEFT * w / 2 + DOWN * h / 2]
    body = Polygon(*pts, stroke_color=color, stroke_width=2.5, fill_color=BG_CARD, fill_opacity=1)
    lines = text_lines(3, w * 0.6, h * 0.17, color=color, sw=2.5).move_to(body).shift(DOWN * 0.05)
    g = VGroup(body, lines)
    if check:
        ck = check_mark(OK, 0.3).move_to(body.get_corner(DR) + np.array([0, 0.05, 0]))
        g.add(ck)
    return g


def check_mark(color=OK, s=0.4, sw=6):
    return VMobject(stroke_color=color, stroke_width=sw).set_points_as_corners(
        [LEFT * s * 0.5, DOWN * s * 0.4 + LEFT * s * 0.1, UP * s * 0.45 + RIGHT * s * 0.55])


def cross_mark(color=LIE, s=0.4, sw=6):
    return VGroup(Line(UL * s / 2, DR * s / 2, stroke_color=color, stroke_width=sw), Line(UR * s / 2, DL * s / 2, stroke_color=color, stroke_width=sw))


def open_book(w=3.2, color=TRUTH):
    h = w * 0.42
    left = Polygon(ORIGIN + DOWN * 0.05, LEFT * w * 0.26 + UP * 0.06, LEFT * w / 2, LEFT * w / 2 + UP * h,
                   LEFT * w * 0.26 + UP * (h + 0.1), UP * (h - 0.05), stroke_color=color, stroke_width=3,
                   fill_color=BG_CARD, fill_opacity=1)
    right = left.copy().flip(UP, about_point=ORIGIN)
    ll = VGroup(*[Line(LEFT * w * 0.43, LEFT * w * 0.07, stroke_color=color, stroke_width=2, stroke_opacity=0.5).shift(UP * (0.25 + i * h * 0.17)) for i in range(5)])
    rl = ll.copy().flip(UP, about_point=ORIGIN)
    spine = Line(DOWN * 0.05, UP * (h - 0.05), stroke_color=color, stroke_width=3)
    g = VGroup(left, right, ll, rl, spine).move_to(ORIGIN)
    return g


def closed_book(w=1.1, h=1.5, color=TRUTH):
    cover = RoundedRectangle(corner_radius=0.06, width=w, height=h, stroke_color=color, stroke_width=3, fill_color=BG_CARD, fill_opacity=1)
    spine = Rectangle(width=0.12, height=h, stroke_width=0, fill_color=color, fill_opacity=0.8).move_to(cover.get_left() + RIGHT * 0.06)
    title = text_lines(2, w * 0.55, 0.14, color=color, sw=3).move_to(cover).shift(UP * 0.25 + RIGHT * 0.05)
    return VGroup(cover, spine, title)


def network(n=60, w=12, h=6.4, k=3, seed=1, node_r=0.06, color=INK_FAINT, edge_color=LINE, jitter=True):
    """Random geometric graph. Returns (nodes VGroup, edges VGroup, adjacency list, positions)."""
    rng = np.random.default_rng(seed)
    # Poisson-ish sampling for even spread
    pts = []
    tries = 0
    min_d = math.sqrt(w * h / n) * 0.62
    while len(pts) < n and tries < n * 400:
        p = np.array([rng.uniform(-w / 2, w / 2), rng.uniform(-h / 2, h / 2), 0])
        if all(np.linalg.norm(p - q) > min_d for q in pts):
            pts.append(p)
        tries += 1
    pts = np.array(pts)
    n = len(pts)
    adj = [set() for _ in range(n)]
    for i in range(n):
        d = np.linalg.norm(pts - pts[i], axis=1)
        for j in np.argsort(d)[1:k + 1]:
            adj[i].add(int(j))
            adj[int(j)].add(i)
    nodes = VGroup(*[Dot(p, radius=node_r, color=color) for p in pts])
    edges = VGroup()
    edge_index = {}
    for i in range(n):
        for j in adj[i]:
            if i < j:
                edge_index[(i, j)] = len(edges)
                edges.add(Line(pts[i], pts[j], stroke_color=edge_color, stroke_width=1.6))
    return nodes, edges, [sorted(a) for a in adj], pts, edge_index


def bfs_layers(adj, start):
    seen = {start}
    layers = [[start]]
    while True:
        nxt = []
        for u in layers[-1]:
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    nxt.append(v)
        if not nxt:
            break
        layers.append(nxt)
    return layers


def brain(scale=1.0, color=TRUTH):
    """Stylised brain: lobed outline, mid fissure, gyri curves, faux depth shading."""
    lobes = [(-1.25, 0.25, 0.95), (-0.55, 0.85, 0.9), (0.45, 0.9, 0.95), (1.25, 0.35, 0.95), (1.05, -0.45, 0.8),
             (0.15, -0.35, 1.0), (-0.95, -0.45, 0.85), (1.65, -0.15, 0.55)]
    circles = [Circle(radius=r).move_to([x, y, 0]) for x, y, r in lobes]
    shape = circles[0]
    for c in circles[1:]:
        shape = Union(shape, c)
    shape.set_stroke(color, width=4).set_fill(color, opacity=0.06)
    depth = shape.copy().set_stroke(width=0).set_fill(color, opacity=0.06).scale(0.86).shift(DOWN * 0.08 + RIGHT * 0.05)
    cereb = Ellipse(width=1.15, height=0.62, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.08).move_to([1.15, -0.98, 0])
    stem = Polygon([0.3, -0.9, 0], [0.62, -0.9, 0], [0.56, -1.65, 0], [0.38, -1.65, 0], stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.08)
    gyri = VGroup()
    rng = np.random.default_rng(7)
    specs = [(-1.5, 0.6, 1.0, 20), (-0.9, 1.15, 1.1, -10), (0.2, 1.25, 1.2, 5), (1.0, 0.75, 1.0, -25), (-1.2, -0.25, 1.0, 10),
             (-0.2, 0.25, 1.4, 0), (0.9, -0.1, 1.1, -15), (-0.3, -0.75, 1.0, 5), (0.6, -0.65, 0.8, 20)]
    for x, y, L, ang in specs:
        ph = rng.uniform(0, 3)
        f = ParametricFunction(lambda t, L=L, ph=ph: np.array([t * L, 0.08 * math.sin(t * 6.5 / max(L, 0.6) * 2 + ph), 0]),
                               t_range=[-0.5, 0.5, 0.01], stroke_color=color, stroke_width=2.4, stroke_opacity=0.5)
        f.rotate(ang * DEGREES).move_to([x, y, 0])
        gyri.add(f)
    cereb = Difference(cereb, shape).set_stroke(color, 3).set_fill(color, 0.08)
    stem = Difference(stem, Union(shape, Ellipse(width=1.15, height=0.62).move_to([1.15, -0.98, 0]))).set_stroke(color, 3).set_fill(color, 0.08)
    g = VGroup(depth, cereb, stem, shape, gyri).move_to(ORIGIN).scale(scale)
    g.outline = shape
    return g


def tshirt(color=EMO, s=1.0):
    pts = [[-0.35, 0.55], [-0.15, 0.55], [0, 0.42], [0.15, 0.55], [0.35, 0.55], [0.7, 0.25], [0.52, 0.05], [0.38, 0.15],
           [0.38, -0.6], [-0.38, -0.6], [-0.38, 0.15], [-0.52, 0.05], [-0.7, 0.25]]
    shirt = Polygon(*[[x, y, 0] for x, y in pts], stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.15)
    n = T("7", size=40, color=color, weight=BOLD).move_to([0, -0.1, 0])
    return VGroup(shirt, n).scale(s)


def building(w=2.6, h=1.9, color=INK_DIM):
    body = Rectangle(width=w, height=h, stroke_color=color, stroke_width=3, fill_color=BG_CARD, fill_opacity=1)
    awning = Polygon(body.get_corner(UL) + DOWN * 0.15, body.get_corner(UR) + DOWN * 0.15, body.get_corner(UR) + DOWN * 0.55 + RIGHT * 0.15,
                     body.get_corner(UL) + DOWN * 0.55 + LEFT * 0.15, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.18)
    door = Rectangle(width=0.5, height=0.85, stroke_color=color, stroke_width=3).move_to(body.get_bottom() + UP * 0.425)
    win1 = Rectangle(width=0.7, height=0.55, stroke_color=color, stroke_width=2).move_to(body.get_center() + LEFT * 0.75 + DOWN * 0.25)
    win2 = win1.copy().shift(RIGHT * 1.5)
    return VGroup(body, awning, door, win1, win2)


def browser(w=5.2, h=3.6, title_color=TRUTH, seed=0, logo_text="Institute"):
    frame = RoundedRectangle(corner_radius=0.14, width=w, height=h, stroke_color=LINE, stroke_width=2, fill_color=BG_PANEL, fill_opacity=1)
    top = Rectangle(width=w - 0.02, height=0.36, stroke_width=0, fill_color="#1A2133", fill_opacity=1).move_to(frame.get_top() + DOWN * 0.19)
    dots = VGroup(*[Dot(radius=0.045, color=c) for c in ["#FF5F57", "#FEBC2E", "#28C840"]]).arrange(RIGHT, buff=0.08).move_to(top.get_left() + RIGHT * 0.3)
    url = RoundedRectangle(corner_radius=0.08, width=w * 0.55, height=0.2, stroke_width=0, fill_color="#0B0F18", fill_opacity=1).move_to(top)
    logo_c = Circle(radius=0.18, stroke_color=title_color, stroke_width=3, fill_opacity=0).move_to(frame.get_corner(UL) + np.array([0.45, -0.75, 0]))
    logo_i = Square(0.16, stroke_width=0, fill_color=title_color, fill_opacity=1).rotate(PI / 4).move_to(logo_c)
    brand = T(logo_text, size=18, color=INK, weight=BOLD).next_to(logo_c, RIGHT, buff=0.12)
    nav = VGroup(*[Line(ORIGIN, RIGHT * 0.38, stroke_color=INK_FAINT, stroke_width=3) for _ in range(3)]).arrange(RIGHT, buff=0.18)
    nav.move_to(frame.get_right() + LEFT * 1.0).match_y(logo_c)
    headline = text_lines(2, w * 0.52, 0.22, color=INK, sw=8, last=0.75).move_to(frame.get_left() + RIGHT * 0.32, aligned_edge=LEFT).shift(UP * 0.18)
    body = text_lines(3, w * 0.48, 0.15, sw=3.5, seed=seed).next_to(headline, DOWN, buff=0.22, aligned_edge=LEFT)
    hero = RoundedRectangle(corner_radius=0.08, width=w * 0.33, height=h * 0.42, stroke_width=0, fill_color=title_color, fill_opacity=0.22)
    hero.move_to(frame.get_right() + LEFT * (0.3 + w * 0.165)).shift(DOWN * 0.05)
    bars = VGroup(*[Rectangle(width=0.18, height=v, stroke_width=0, fill_color=title_color, fill_opacity=0.9) for v in [0.35, 0.55, 0.5, 0.8, 0.95]])
    bars.arrange(RIGHT, buff=0.1, aligned_edge=DOWN).move_to(hero.get_bottom() + UP * 0.15, aligned_edge=DOWN)
    badge = pill("✓ VERIFIED", color=OK, size=13, fill=0.15, pad=0.3).next_to(body, DOWN, buff=0.25, aligned_edge=LEFT)
    g = VGroup(frame, top, dots, url, logo_c, logo_i, brand, nav, headline, body, hero, bars, badge)
    g.parts = dict(frame=frame, logo=VGroup(logo_c, logo_i, brand), headline=headline, hero=VGroup(hero, bars), badge=badge, body=body)
    return g


def shield(color=TRUTH, s=1.0):
    pts = [[0, 1.0], [0.8, 0.7], [0.75, -0.1], [0, -1.0], [-0.75, -0.1], [-0.8, 0.7]]
    sh = Polygon(*[[x, y, 0] for x, y in pts], stroke_color=color, stroke_width=5, fill_color=color, fill_opacity=0.1)
    return VGroup(sh, check_mark(color, 0.7, 7).move_to(sh).shift(UP * 0.05)).scale(s)


def silhouette(color="#C9D3E6", s=1.0):
    head = Circle(radius=0.28, stroke_width=0, fill_color=color, fill_opacity=1).shift(UP * 1.25)
    torso = Polygon([-0.38, 0.9, 0], [0.38, 0.9, 0], [0.32, -0.15, 0], [-0.32, -0.15, 0], stroke_width=0, fill_color=color, fill_opacity=1)
    legL = Polygon([-0.3, -0.15, 0], [-0.02, -0.15, 0], [-0.12, -1.3, 0], [-0.34, -1.3, 0], stroke_width=0, fill_color=color, fill_opacity=1)
    legR = legL.copy().flip(UP, about_point=ORIGIN)
    arm = Line([0.33, 0.75, 0], [0.85, 0.35, 0], stroke_color=color, stroke_width=16)
    arm2 = Line([-0.33, 0.75, 0], [-0.5, 0.0, 0], stroke_color=color, stroke_width=16)
    mag = magnifier(0.3, TRUTH).move_to([1.15, 0.55, 0])
    return VGroup(legL, legR, torso, arm2, arm, head, mag).scale(s)


def mindscope_logo(size=1.0):
    outer = Circle(radius=0.9, stroke_color=TRUTH, stroke_width=6)
    inner = Circle(radius=0.55, stroke_color=TRUTH, stroke_width=3, stroke_opacity=0.6)
    pupil = Dot(radius=0.18, color=TRUTH)
    ticks = VGroup(*[Line(UP * 0.98, UP * 1.2, stroke_color=TRUTH, stroke_width=5).rotate(a, about_point=ORIGIN) for a in [0, PI / 2, PI, 3 * PI / 2]])
    arc = Arc(radius=0.72, start_angle=110 * DEGREES, angle=70 * DEGREES, stroke_color=INK, stroke_width=4, stroke_opacity=0.8)
    return VGroup(outer, inner, pupil, ticks, arc).scale(size)


def drift_updater(speed=0.15, seed=0, bounds=(8.5, 5.0)):
    rng = np.random.default_rng(seed)
    v = rng.normal(0, 1, 3)
    v[2] = 0
    v = v / (np.linalg.norm(v) + 1e-9) * speed

    def upd(m, dt):
        m.shift(v * dt)
    return upd
