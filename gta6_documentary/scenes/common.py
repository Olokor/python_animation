"""Shared theme, helpers and base scene for MindScope scenes.

ASCII only. No LaTeX is required (only Text objects are used).
"""
import json
import random
from pathlib import Path

import numpy as np
from manim import *

# ------------------------------------------------- easing compatibility
# Some Manim versions do not export these names through "from manim import *".
# Try the official ones first and only define a fallback when missing.
try:
    from manim.utils.rate_functions import ease_in_out_sine  # noqa: F401
except Exception:  # noqa: BLE001
    def ease_in_out_sine(t):
        return -(np.cos(np.pi * t) - 1.0) / 2.0

try:
    from manim.utils.rate_functions import ease_out_cubic  # noqa: F401
except Exception:  # noqa: BLE001
    def ease_out_cubic(t):
        return 1.0 - (1.0 - t) ** 3

# ---------------------------------------------------------------- palette
NAVY = "#0B1030"
BLACK = "#05060F"
PURPLE = "#7B2FF7"
CYAN = "#22D3EE"
ORANGE = "#FF8A3D"
GOLD = "#F5C542"
WHITE = "#F2F4FF"
DIM = "#8A90B8"
PANEL = "#12183F"

ROOT = Path(__file__).resolve().parent.parent
TIMINGS_FILE = ROOT / "assets" / "audio" / "timings.json"


def load_segments(chapter):
    """Return {segment_key: duration_seconds} measured from the real audio."""
    if not TIMINGS_FILE.exists():
        raise FileNotFoundError(
            "timings.json not found at %s. Run: python main.py audio" % TIMINGS_FILE
        )
    data = json.loads(TIMINGS_FILE.read_text(encoding="utf-8"))
    if chapter not in data:
        raise KeyError("Chapter '%s' missing from timings.json" % chapter)
    return data[chapter]["segments"]


# ------------------------------------------------------------- base scene
class DocScene(MovingCameraScene):
    """Scene whose pacing is driven by measured narration durations."""

    chapter = None

    def setup(self):
        super().setup()
        self.camera.background_color = BLACK
        self.segments = load_segments(self.chapter)
        self._cum = {}
        total = 0.0
        for key, dur in self.segments.items():
            total += dur
            self._cum[key] = total
        self.camera.frame.save_state()

    def now(self):
        try:
            return float(self.time)
        except AttributeError:
            return float(self.renderer.time)

    def begin(self, key):
        if key not in self._cum:
            raise KeyError("Unknown segment '%s' in chapter '%s'" % (key, self.chapter))
        self.camera.frame.restore()

    def remaining(self, key):
        return self._cum[key] - self.now()

    def end_seg(self, key):
        """Hold until the narration of this segment has finished."""
        rem = self.remaining(key)
        if rem > 0.02:
            self.wait(rem)
        elif rem < -0.25:
            print("[sync warning] %s/%s overran by %.2fs" % (self.chapter, key, -rem))

    def drift(self, key, zoom=0.96):
        """Slow camera push-in that fills the rest of a segment."""
        rem = self.remaining(key)
        if rem > 0.4:
            self.play(self.camera.frame.animate.scale(zoom), run_time=rem, rate_func=linear)

    def live(self):
        return [m for m in self.mobjects if m is not self.camera.frame]

    def clear_all(self, run_time=0.6):
        items = self.live()
        if items:
            self.play(*[FadeOut(m) for m in items], run_time=run_time)

    def swap(self, *new, run_time=0.5):
        """Fade out everything on screen while fading in the new mobjects."""
        old = self.live()
        anims = [FadeOut(m) for m in old] + [FadeIn(m) for m in new]
        if anims:
            self.play(*anims, run_time=run_time)

    def show_tag(self, num, title):
        tag = chapter_tag(num, title)
        self.play(FadeIn(tag, shift=RIGHT * 0.2), run_time=0.7)
        return tag


# ---------------------------------------------------------------- text
def fit(mob, max_w=None, max_h=None):
    max_w = max_w or (config.frame_width - 1.0)
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    if max_h is not None and mob.height > max_h:
        mob.scale_to_fit_height(max_h)
    return mob


def txt(s, size=36, color=WHITE, bold=False, max_w=None):
    t = Text(s, font_size=size, color=color, weight=BOLD if bold else NORMAL)
    return fit(t, max_w)


def glow_text(t, color=GOLD):
    halo = VGroup(
        t.copy().set_opacity(0.12).scale(1.06),
        t.copy().set_opacity(0.2).scale(1.025),
    )
    for h in halo:
        h.set_color(color)
    return VGroup(halo, t)


def chapter_tag(num, title):
    a = txt(num, 22, GOLD, True)
    b = txt(title, 22, DIM)
    return VGroup(a, b).arrange(RIGHT, buff=0.25).to_corner(UL, buff=0.45)


def source_note(s):
    return txt(s, 18, DIM).to_corner(DR, buff=0.35)


# --------------------------------------------------------------- shapes
def card(title, body=None, w=3.6, h=2.0, color=CYAN, size=28):
    box = RoundedRectangle(
        corner_radius=0.18, width=w, height=h,
        stroke_color=color, stroke_width=2.5,
        fill_color=PANEL, fill_opacity=0.92,
    )
    items = [txt(title, size, WHITE, True, max_w=w - 0.4)]
    if body:
        items.append(txt(body, 20, DIM, max_w=w - 0.4))
    inner = VGroup(*items).arrange(DOWN, buff=0.15).move_to(box)
    return VGroup(box, inner)


def flow_row(titles, w=2.4, h=1.5, color=CYAN, size=24):
    """Row of cards joined by arrows. Returns (cards, arrows)."""
    cards = VGroup(*[card(t, None, w, h, color, size) for t in titles]).arrange(RIGHT, buff=0.55)
    fit(cards, config.frame_width - 1.0)
    arrows = VGroup(*[
        Arrow(cards[i].get_right(), cards[i + 1].get_left(), buff=0.08,
              color=DIM, stroke_width=4, max_tip_length_to_length_ratio=0.5)
        for i in range(len(cards) - 1)
    ])
    return cards, arrows


def starfield(n=60, seed=3, color=CYAN):
    rng = random.Random(seed)
    dots = VGroup()
    for _ in range(n):
        d = Dot(point=[rng.uniform(-7, 7), rng.uniform(-3.9, 3.9), 0],
                radius=rng.uniform(0.012, 0.03), color=color)
        d.set_opacity(rng.uniform(0.2, 0.8))
        dots.add(d)
    return dots


def sun_disc(r=1.5):
    return VGroup(
        Circle(radius=r * 1.7, stroke_width=0, fill_color=PURPLE, fill_opacity=0.18),
        Circle(radius=r * 1.3, stroke_width=0, fill_color=ORANGE, fill_opacity=0.35),
        Circle(radius=r, stroke_width=0, fill_color=GOLD, fill_opacity=0.95),
    )


def skyline(seed=7, n=22, width=14.0, base_y=-3.2, max_h=4.0, body=NAVY, edge=CYAN):
    """Neon skyline. Returns a VGroup with one VGroup per building."""
    rng = random.Random(seed)
    w = width / n
    out = VGroup()
    for i in range(n):
        h = rng.uniform(0.9, max_h)
        b = Rectangle(width=w * 0.92, height=h, stroke_color=edge, stroke_width=1.5,
                      fill_color=body, fill_opacity=1)
        b.move_to([-width / 2 + w * (i + 0.5), base_y + h / 2, 0])
        parts = [b]
        for r in range(int((h - 0.4) / 0.35)):
            for c in range(2):
                if rng.random() < 0.45:
                    d = Square(side_length=0.07, stroke_width=0,
                               fill_color=rng.choice([GOLD, ORANGE, CYAN]), fill_opacity=0.85)
                    d.move_to(b.get_center() + np.array(
                        [(c - 0.5) * w * 0.35, -h / 2 + 0.25 + r * 0.35, 0]))
                    parts.append(d)
        out.add(VGroup(*parts))
    return out


def neon_floor(y_horizon=-1.5, y_bottom=-3.95, color=PURPLE):
    g = VGroup()
    for i in range(8):
        y = y_horizon + (y_bottom - y_horizon) * (i / 7.0) ** 2
        g.add(Line([-7, y, 0], [7, y, 0], stroke_color=color, stroke_width=1.5, stroke_opacity=0.7))
    for x in np.linspace(-7, 7, 15):
        g.add(Line([x * 0.1, y_horizon, 0], [x, y_bottom, 0],
                   stroke_color=color, stroke_width=1.5, stroke_opacity=0.7))
    return g


def iso_cube(scale=1.0, fills=(None, None, None), wire=True, opacity=0.9):
    """Isometric cube: faces are top, left, right."""
    top = Polygon([0, 1, 0], [0.87, 0.5, 0], [0, 0, 0], [-0.87, 0.5, 0])
    left = Polygon([-0.87, 0.5, 0], [0, 0, 0], [0, -1, 0], [-0.87, -0.5, 0])
    right = Polygon([0.87, 0.5, 0], [0, 0, 0], [0, -1, 0], [0.87, -0.5, 0])
    faces = VGroup(top, left, right)
    for f, col in zip(faces, fills):
        f.set_stroke(CYAN if wire else WHITE, width=2.5)
        if col is None:
            f.set_fill(opacity=0)
        else:
            f.set_fill(col, opacity=opacity)
    return faces.scale(scale)


def stick(a):
    """Simple stick figure; a is the walk-swing angle in radians."""
    col = CYAN
    hip = np.array([0.0, 0.0, 0.0])
    neck = np.array([0.0, 1.1, 0.0])
    foot1 = hip + np.array([np.sin(a) * 0.8, -np.cos(a) * 0.8, 0])
    foot2 = hip + np.array([-np.sin(a) * 0.8, -np.cos(a) * 0.8, 0])
    hand1 = neck + np.array([-np.sin(a) * 0.7, -np.cos(a) * 0.6, 0])
    hand2 = neck + np.array([np.sin(a) * 0.7, -np.cos(a) * 0.6, 0])
    parts = [
        Line(hip, neck, color=col, stroke_width=6),
        Line(hip, foot1, color=col, stroke_width=6),
        Line(hip, foot2, color=col, stroke_width=6),
        Line(neck, hand1, color=col, stroke_width=6),
        Line(neck, hand2, color=col, stroke_width=6),
        Circle(radius=0.22, color=col, stroke_width=6).move_to(neck + UP * 0.3),
    ]
    return VGroup(*parts)


def count_up(scene, target, run_time, prefix="", suffix="", decimals=2,
             font_size=120, color=GOLD, pos=ORIGIN):
    """Animated counter built from Text (no LaTeX)."""
    tracker = ValueTracker(0)
    num = always_redraw(lambda: Text(
        "%s%.*f%s" % (prefix, decimals, tracker.get_value(), suffix),
        font_size=font_size, color=color, weight=BOLD).move_to(pos))
    scene.add(num)
    scene.play(tracker.animate.set_value(target), run_time=run_time, rate_func=ease_out_cubic)
    num.clear_updaters()  # freeze final value so FadeOut works cleanly later
    return num


def make_network(n=28, seed=5, k=2):
    """Random social graph. Returns (nodes VGroup, edges dict, adjacency dict)."""
    rng = random.Random(seed)
    pts = []
    tries = 0
    while len(pts) < n and tries < 4000:
        tries += 1
        x, y = rng.uniform(-6, 6), rng.uniform(-3, 3)
        if all((x - px) ** 2 + (y - py) ** 2 > 0.9 for px, py in pts):
            pts.append((x, y))
    n = len(pts)
    adj = {i: set() for i in range(n)}
    for i, (x, y) in enumerate(pts):
        order = sorted(range(n), key=lambda j: (pts[j][0] - x) ** 2 + (pts[j][1] - y) ** 2)
        for j in order[1:k + 1]:
            adj[i].add(j)
            adj[j].add(i)
    edges = {}
    for i in adj:
        for j in adj[i]:
            if i < j:
                edges[(i, j)] = Line([pts[i][0], pts[i][1], 0], [pts[j][0], pts[j][1], 0],
                                     stroke_color=DIM, stroke_width=1.5, stroke_opacity=0.6)
    nodes = VGroup(*[Dot([x, y, 0], radius=0.11, color=DIM) for x, y in pts])
    return nodes, edges, adj


def spread(scene, nodes, edges, adj, start, color, per_layer=0.5):
    """Animate information spreading outward from one node (BFS layers)."""
    seen = {start}
    layer = [start]
    scene.play(nodes[start].animate.set_color(color).scale(1.8), run_time=per_layer)
    while layer:
        nxt, anims = [], []
        for i in layer:
            for j in adj[i]:
                if j not in seen:
                    seen.add(j)
                    nxt.append(j)
                    e = edges[(min(i, j), max(i, j))]
                    anims.append(e.animate.set_color(color).set_stroke(width=3, opacity=1))
                    anims.append(nodes[j].animate.set_color(color).scale(1.4))
        if anims:
            scene.play(*anims, run_time=per_layer)
        layer = nxt


def timeline_axis(events, width=11.5):
    """events: list of (year_text, name_text). Returns (line, nodes list)."""
    line = Line([-width / 2, 0, 0], [width / 2, 0, 0], stroke_color=DIM, stroke_width=3)
    xs = np.linspace(-width / 2 + 0.6, width / 2 - 0.6, len(events))
    nodes = []
    for x, (year, name) in zip(xs, events):
        dot = Dot([x, 0, 0], radius=0.13, color=GOLD)
        y = txt(year, 28, GOLD, True).next_to(dot, UP, buff=0.3)
        nm = txt(name, 22, WHITE, max_w=2.2).next_to(dot, DOWN, buff=0.3)
        nodes.append(VGroup(dot, y, nm))
    return line, nodes


def curve(fn, w=5.0, h=2.6, color=CYAN, samples=80):
    """Polyline of fn(u) for u in [0,1] (value 0..1) inside a w x h box centered on origin."""
    pts = []
    for u in np.linspace(0, 1, samples):
        pts.append([-w / 2 + w * u, -h / 2 + h * float(fn(u)), 0])
    m = VMobject(stroke_color=color, stroke_width=5)
    m.set_points_as_corners(pts)
    return m


def chapter_card(num, title, sub=None):
    items = [txt(num, 30, GOLD, True), txt(title, 72, WHITE, True, max_w=12.5)]
    if sub:
        items.append(txt(sub, 40, CYAN, True, max_w=12.0))
    return VGroup(*items).arrange(DOWN, buff=0.35)


def chip_row(names, w=1.9, h=0.8, color=CYAN, size=22, buff=0.2):
    row = VGroup(*[card(n, None, w, h, color, size) for n in names]).arrange(RIGHT, buff=buff)
    return fit(row, config.frame_width - 1.0)