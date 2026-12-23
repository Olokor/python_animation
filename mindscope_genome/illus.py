"""illus.py - hand-built vector illustrations (no image files). ASCII only.

cell, neuron, brain, skin tissue and a rotating double helix, all drawn from
curves so they scale to any size and animate. LiveBlob breathes on its own
(do not scale it with .animate.scale; use scale_to_fit at creation time).
"""
import random

import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from dna_parts import BASE_COL


def _smooth(points, closed=False, color=WHITE, width=3, fill=0.0, fill_color=None):
    m = VMobject()
    pts = [np.array(p, dtype=float) for p in points]
    if closed:
        pts = pts + [pts[0]]
    m.set_points_smoothly([np.array([p[0], p[1], 0.0]) for p in pts])
    m.set_stroke(color, width)
    m.set_fill(fill_color or color, fill)
    return m


# ----------------------------------------------------------------- live blob
class LiveBlob(VMobject):
    """A closed organic outline that gently wobbles."""

    def __init__(self, radius=1.0, color=WHITE, seed=1, wob=0.08, n=48, fill=0.15,
                 stroke=4, speed=0.8, aspect=1.0):
        super().__init__()
        rng = random.Random(seed)
        self.r, self.n, self.wob, self.speed, self.aspect = radius, n, wob, speed, aspect
        self.harm = [(k, rng.uniform(0.4, 1.0), rng.uniform(0, TAU)) for k in (2, 3, 4, 5)]
        self.t = 0.0
        self.set_fill(color, fill)
        self.set_stroke(color, stroke)
        self._shape(ORIGIN)
        self.add_updater(lambda m, dt: m._tick(dt))

    def _tick(self, dt):
        self.t += dt * self.speed
        self._shape(self.get_center())

    def _shape(self, c):
        pts = []
        for i in range(self.n):
            a = TAU * i / self.n
            rr = 1.0
            for k, amp, ph in self.harm:
                rr += self.wob * amp / k * np.sin(k * a + ph + self.t * (1 + 0.3 * k))
            pts.append(np.array([rr * np.cos(a) * self.r * self.aspect, rr * np.sin(a) * self.r, 0.0]))
        pts.append(pts[0])
        self.set_points_smoothly(pts)
        self.move_to(c)


def nucleus(r=0.3, color=WHITE):
    env = Circle(radius=r, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.25)
    rng = random.Random(4)
    chrom = VGroup()
    for _ in range(7):
        a, d = rng.uniform(0, TAU), rng.uniform(0.0, r * 0.65)
        s = _smooth([[d * np.cos(a) - 0.06, d * np.sin(a) - 0.03], [d * np.cos(a), d * np.sin(a) + 0.05],
                     [d * np.cos(a) + 0.06, d * np.sin(a) - 0.02]], color=color, width=3)
        chrom.add(s)
    nucleolus = Dot(radius=r * 0.2, color=WHITE).set_opacity(0.8).move_to(RIGHT * r * 0.25 + DOWN * r * 0.15)
    return VGroup(env, chrom, nucleolus)


def mito(w=0.34, color=C_AMBER):
    body = Ellipse(width=w, height=w * 0.5, stroke_color=color, stroke_width=2.5,
                   fill_color=color, fill_opacity=0.25)
    cr = _smooth([[-w * 0.3, 0], [-w * 0.15, w * 0.12], [0, -w * 0.12], [w * 0.15, w * 0.12], [w * 0.3, 0]],
                 color=color, width=2)
    return VGroup(body, cr)


def make_cell(color, r=1.2, seed=2):
    """A round cell: wobbling membrane, nucleus, mitochondria, small vesicles."""
    blob = LiveBlob(r, color, seed=seed, wob=0.09, fill=0.14)
    nuc = nucleus(r * 0.36, color).shift(LEFT * r * 0.12 + UP * r * 0.08)
    rng = random.Random(seed + 10)
    parts = VGroup()
    for i in range(3):
        a = 2.2 + i * 1.7
        parts.add(mito(r * 0.3).rotate(rng.uniform(0, PI)).move_to(
            [r * 0.62 * np.cos(a), r * 0.55 * np.sin(a), 0]))
    for _ in range(5):
        a, d = rng.uniform(0, TAU), rng.uniform(0.55, 0.8) * r
        parts.add(Circle(radius=r * 0.045, stroke_color=color, stroke_width=2,
                         fill_color=color, fill_opacity=0.4).move_to([d * np.cos(a), d * np.sin(a), 0]))
    return VGroup(blob, nuc, parts)


# -------------------------------------------------------------------- neuron
def _branch(start, ang, length, depth, rng, width, color, out):
    end = start + length * np.array([np.cos(ang), np.sin(ang), 0])
    mid = start + 0.5 * length * np.array([np.cos(ang + rng.uniform(-0.35, 0.35)),
                                           np.sin(ang + rng.uniform(-0.35, 0.35)), 0])
    out.append(_smooth([start, mid, end], color=color, width=width))
    if depth > 0:
        for da in (-0.55, 0.5):
            _branch(end, ang + da + rng.uniform(-0.2, 0.2), length * 0.62, depth - 1, rng,
                    max(width * 0.7, 1.2), color, out)


def make_neuron(color=C_VIOLET, size=1.0, seed=5):
    """Soma with a nucleus, branching dendrites on the left, a long axon on the right."""
    rng = random.Random(seed)
    soma = LiveBlob(0.42 * size, color, seed=seed, wob=0.07, fill=0.3, stroke=4, aspect=1.1)
    nuc = nucleus(0.16 * size, color)
    strands = []
    for ang in (2.5, 3.0, 3.5, 2.0, 4.0, 1.6):
        s = soma.get_center() + 0.4 * size * np.array([np.cos(ang), np.sin(ang), 0])
        _branch(s, ang, 0.8 * size, 2, rng, 4.0, color, strands)
    ax = [soma.get_center() + RIGHT * 0.4 * size, RIGHT * 1.4 * size + DOWN * 0.15 * size,
          RIGHT * 2.4 * size + UP * 0.1 * size, RIGHT * 3.0 * size + DOWN * 0.05 * size]
    axon = _smooth(ax, color=color, width=5)
    sheath = VGroup(*[Ellipse(width=0.3 * size, height=0.2 * size, stroke_color=color, stroke_width=2,
                              fill_color=color, fill_opacity=0.35).move_to(
        axon.point_from_proportion(p)) for p in (0.25, 0.4, 0.55, 0.7)])
    ends = []
    tip = ax[-1]
    for da in (-0.7, 0.0, 0.7):
        _branch(tip, da, 0.45 * size, 1, rng, 3.0, color, ends)
    g = VGroup(*strands, axon, sheath, *ends, soma, nuc)
    g.axon = None
    return g


# --------------------------------------------------------------------- brain
def make_brain(color=C_VIOLET, width=3.4):
    outline_pts = [(-1.5, -0.1), (-1.55, 0.35), (-1.35, 0.8), (-0.9, 1.1), (-0.35, 1.25), (0.3, 1.25),
                   (0.85, 1.1), (1.3, 0.75), (1.55, 0.3), (1.5, -0.15), (1.25, -0.45), (0.95, -0.55),
                   (0.5, -0.62), (0.0, -0.65), (-0.5, -0.7), (-0.9, -0.65), (-1.25, -0.45)]
    body = _smooth(outline_pts, closed=True, color=color, width=5, fill=0.22)
    folds = VGroup()
    rng = random.Random(8)

    def wavy(p0, p1, amp, waves):
        p0, p1 = np.array(p0, float), np.array(p1, float)
        d = p1 - p0
        nrm = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9)
        pts = [p0 + d * t + nrm * amp * np.sin(t * waves * PI) for t in np.linspace(0, 1, 9)]
        return _smooth(pts, color=color, width=3)

    for (a, b, am, w) in [((0.1, 1.2), (-0.15, 0.1), 0.08, 2), ((-1.35, -0.3), (0.3, 0.2), 0.07, 3),
                          ((-1.1, 0.8), (-0.5, 0.45), 0.07, 3), ((-0.9, 1.1), (-0.55, 0.95), 0.05, 2),
                          ((0.4, 1.15), (0.9, 0.7), 0.07, 3), ((1.4, 0.4), (0.8, 0.25), 0.07, 3),
                          ((0.9, -0.2), (0.3, -0.35), 0.06, 3), ((-0.2, 0.7), (0.5, 0.65), 0.06, 3),
                          ((-0.7, 0.1), (-0.2, -0.2), 0.05, 2), ((0.2, -0.5), (-0.6, -0.5), 0.04, 3)]:
        folds.add(wavy(a, b, am, w))
    cere = VGroup(
        _smooth([(0.6, -0.65), (1.0, -0.85), (1.45, -0.7), (1.35, -0.45), (0.95, -0.55)], closed=True,
                color=color, width=4, fill=0.3),
        *[_smooth([(0.75 + 0.0 * i, -0.62 - 0.05 * i), (1.0, -0.72 - 0.04 * i), (1.3, -0.6 - 0.03 * i)],
                  color=color, width=2) for i in range(3)])
    stem = _smooth([(0.25, -0.65), (0.2, -1.1), (0.3, -1.45), (0.55, -1.45), (0.55, -1.1), (0.55, -0.62)],
                   closed=True, color=color, width=4, fill=0.28)
    g = VGroup(stem, cere, body, folds)
    g.scale_to_fit_width(width)
    g.folds = None
    return g


# ---------------------------------------------------------------------- skin
def hex_cell(color, r=0.3, with_nucleus=True):
    h = RegularPolygon(6, radius=r, stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=0.28)
    h.rotate(PI / 6)
    g = VGroup(h)
    if with_nucleus:
        g.add(Ellipse(width=r * 0.7, height=r * 0.5, stroke_color=color, stroke_width=2,
                      fill_color=color, fill_opacity=0.55))
    return g


def make_skin(color=WARM, width=3.6, rows=3):
    """Cross-section of skin: flat outer plates, packed epidermis cells, dermis below, a hair."""
    r = 0.26
    dx, dy = r * 1.73, r * 1.5
    cols = int(width / dx)
    cells = VGroup()
    for j in range(rows):
        for i in range(cols):
            c = hex_cell(color, r * 0.97)
            c.move_to([-width / 2 + dx * (i + 0.5 * (j % 2)) + r, -j * dy, 0])
            cells.add(c)
    top = VGroup(*[RoundedRectangle(corner_radius=0.04, width=dx * 0.95, height=0.1, stroke_width=0,
                                    fill_color=color, fill_opacity=0.7).move_to(
        [-width / 2 + dx * (i + 0.5) + r, r * 1.05 + 0.06, 0]) for i in range(cols)])
    dermis = Rectangle(width=width, height=0.9, stroke_width=0, fill_color=color, fill_opacity=0.12)
    dermis.next_to(cells, DOWN, buff=-0.05).align_to(cells, LEFT)
    fibres = VGroup(*[_smooth([(-width / 2 + 0.2 + k * 0.5, dermis.get_center()[1] + 0.2 * ((-1) ** k)),
                               (-width / 2 + 0.45 + k * 0.5, dermis.get_center()[1] - 0.05),
                               (-width / 2 + 0.7 + k * 0.5, dermis.get_center()[1] + 0.15 * ((-1) ** k))],
                              color=color, width=2) for k in range(int(width / 0.5) - 1)])
    hair = _smooth([(-0.2, r * 1.2 + 0.3), (-0.1, r * 1.2), (0.0, -dy * 1.2), (0.0, -dy * 2.5)], color=color, width=5)
    g = VGroup(dermis, fibres, cells, top)
    return g


def skin_cell(color=WARM, r=0.9):
    """A single flat keratinocyte with keratin filaments."""
    blob = LiveBlob(r, color, seed=7, wob=0.04, fill=0.16, aspect=1.35, speed=0.5)
    nuc = Ellipse(width=r * 0.8, height=r * 0.5, stroke_color=color, stroke_width=3,
                  fill_color=color, fill_opacity=0.4).shift(LEFT * r * 0.1)
    fil = VGroup(*[_smooth([(-r * 1.0 + k * 0.05, -r * 0.15 + 0.17 * k - 0.2), (0, -r * 0.1 + 0.17 * k - 0.2),
                            (r * 1.0 - k * 0.05, -r * 0.15 + 0.17 * k - 0.2)], color=color, width=1.8)
                   for k in range(-1, 3) if k != 0])
    return VGroup(blob, nuc, fil)


# --------------------------------------------------------------------- helix
def helix(phase, length=6.0, amp=0.55, turns=2.5, rungs=22, seq=None, width=5):
    """Double helix drawn at a rotation phase. Rungs are coloured base pairs."""
    xs = np.linspace(-length / 2, length / 2, 120)
    k = turns * TAU / length
    s1 = [[x, amp * np.sin(k * x + phase)] for x in xs]
    s2 = [[x, -amp * np.sin(k * x + phase)] for x in xs]
    back, front = VGroup(), VGroup()
    pairs = {"A": "T", "T": "A", "C": "G", "G": "C"}
    seq = seq or "ACGTTGCAAGCTCGATTAGCCA"
    for i in range(rungs):
        x = -length / 2 + length * (i + 0.5) / rungs
        y = amp * np.sin(k * x + phase)
        b1 = seq[i % len(seq)]
        b2 = pairs[b1]
        mid = np.array([x, 0, 0])
        p1, p2 = np.array([x, y, 0]), np.array([x, -y, 0])
        depth = np.cos(k * x + phase)
        op = 0.35 + 0.65 * (depth + 1) / 2
        (front if depth > 0 else back).add(
            Line(p1, mid, stroke_color=BASE_COL[b1], stroke_width=4, stroke_opacity=op),
            Line(mid, p2, stroke_color=BASE_COL[b2], stroke_width=4, stroke_opacity=op))
    a = _smooth(s1, color=ACCENT, width=width)
    b = _smooth(s2, color=WARM, width=width)
    return VGroup(back, a, b, front)
