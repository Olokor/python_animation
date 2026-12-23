"""
transformer_scenes.py
Reusable building blocks and the shared scene base class.

Part 1: mobject builders (tokens, vectors, neural nets, heatmaps, bars, formula).
Part 2: TransformerBase, a VoiceoverScene + MovingCameraScene that handles
        narration timing, section deadlines, transitions, the HUD, safe-area
        checks and the timing report.

The section modules (landscape_sections.py, vertical_sections.py) contain the
actual storyboard and import everything from here.
"""
import json
import os
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from manim import *  # noqa: F401,F403
from manim.animation.animation import prepare_animation
from manim_voiceover import VoiceoverScene

import sfx
from video_config import FONT, MONO, P, LANDSCAPE, PORTRAIT, make_speech_service


# =============================================================================
# Part 1: helpers
# =============================================================================
def txt(s, size=28, color=None, weight=NORMAL, **kw):
    """Sans text in the project font. Multi-line strings are built as centered
    stacked lines (Pango left-aligns multi-line text)."""
    color = color if color is not None else P.WHITE
    if "\n" in s:
        spacing = kw.pop("line_spacing", 1.0)
        lines = [Text(part, font=FONT, font_size=size, color=color, weight=weight, **kw) for part in s.split("\n")]
        return VGroup(*lines).arrange(DOWN, buff=0.12 * spacing * size / 28.0, center=True)
    kw.pop("line_spacing", None)
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def mono(s, size=20, color=None, **kw):
    """Monospace text (numbers, IDs)."""
    return Text(s, font=MONO, font_size=size, color=color if color is not None else P.WHITE, **kw)


def fit(mob, max_w=None, max_h=None):
    """Scale a mobject down (never up) to fit inside the given size."""
    if max_w is not None and mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    if max_h is not None and mob.height > max_h:
        mob.scale_to_fit_height(max_h)
    return mob


def halo(mob, color=None, buff=0.06, layers=3, opacity=0.24, corner=0.16):
    """Cheap glow: a few translucent rounded outlines around a mobject."""
    color = color if color is not None else P.AMBER
    out = VGroup()
    for i in range(layers):
        out.add(
            SurroundingRectangle(
                mob,
                buff=buff + i * 0.07,
                corner_radius=corner + i * 0.05,
                color=color,
                stroke_width=4 + i * 3,
                stroke_opacity=opacity * (1 - i / (layers + 0.5)),
            )
        )
    return out


def value_color(v, vmax=1.0):
    """Embedding-style color: violet for positive, blue for negative."""
    a = float(min(abs(v) / vmax, 1.0))
    base = P.PANEL2
    return interpolate_color(base, P.VIOLET if v >= 0 else P.BLUE, 0.2 + 0.8 * a)


def heat_color(v):
    """Attention heat: dark navy -> electric blue -> amber."""
    v = float(np.clip(v, 0.0, 1.0)) ** 0.75
    if v < 0.5:
        return interpolate_color(P.CELL0, P.BLUE, v / 0.5)
    return interpolate_color(P.BLUE, P.AMBER, (v - 0.5) / 0.5)


def softmax(x):
    x = np.asarray(x, dtype=float)
    e = np.exp(x - x.max())
    return e / e.sum()


def lagged(builders, total, lag=0.2):
    """Build a staggered group that lasts exactly `total` seconds.
    `builders` is a list of functions f(run_time) -> Animation."""
    n = len(builders)
    rt = total / (1.0 + (n - 1) * lag) if n else total
    return AnimationGroup(*[b(rt) for b in builders], lag_ratio=lag)


def lag_in(mobs, total, lag=0.2, shift=0.25 * UP, scale=1.0):
    return lagged([lambda rt, m=m: FadeIn(m, shift=shift, scale=scale, run_time=rt) for m in mobs], total, lag)


def lag_create(mobs, total, lag=0.2):
    return lagged([lambda rt, m=m: Create(m, run_time=rt) for m in mobs], total, lag)


def lag_out(mobs, total, lag=0.1, shift=0.2 * DOWN):
    return lagged([lambda rt, m=m: FadeOut(m, shift=shift, run_time=rt) for m in mobs], total, lag)


# ---- data packets -----------------------------------------------------------
def packet(color=None, r=0.07):
    color = color if color is not None else P.CYAN
    return VGroup(
        Circle(radius=r * 2.3, stroke_width=0, fill_color=color, fill_opacity=0.25),
        Dot(radius=r, color=color),
    )


def packet_move(path, color=None, rt=1.0, rate_func=smooth, r=0.07):
    """A glowing dot that travels along `path` (any VMobject)."""
    pk = packet(color, r)
    pk.move_to(path.get_start())
    return Succession(
        FadeIn(pk, scale=0.4, run_time=0.12 * rt),
        MoveAlongPath(pk, path, run_time=0.76 * rt, rate_func=rate_func),
        FadeOut(pk, scale=0.4, run_time=0.12 * rt),
    )


def curve(a, b, angle=0.5):
    return ArcBetweenPoints(np.array(a, dtype=float), np.array(b, dtype=float), angle=angle)


def line(a, b, color=None, width=3, opacity=1.0):
    return Line(np.array(a, dtype=float), np.array(b, dtype=float),
                stroke_color=color if color is not None else P.CYAN, stroke_width=width, stroke_opacity=opacity)


def arrow_between(a, b, color=None, width=3.5, tip=0.2, buff=0.08):
    return Arrow(a, b, buff=buff, stroke_width=width, tip_length=tip, color=color if color is not None else P.CYAN,
                 max_tip_length_to_length_ratio=0.35)


# ---- token boxes ------------------------------------------------------------
class TokenBox(VGroup):
    """A rounded token block. Parts are reached through properties because
    attribute references would go stale after copy()."""

    def __init__(self, label, color=None, size=30, fill=None, min_w=0.7, pad_x=0.3, h=None, stroke=2.5):
        super().__init__()
        color = color if color is not None else P.CYAN
        t = txt(label, size)
        h = h if h is not None else (0.0125 * size + 0.34)
        w = max(t.width + 2 * pad_x, min_w)
        box = RoundedRectangle(
            corner_radius=min(0.14, h * 0.25), width=w, height=h, stroke_color=color, stroke_width=stroke,
            fill_color=fill if fill is not None else P.PANEL, fill_opacity=0.92,
        )
        t.move_to(box.get_center())
        self.add(box, t)

    @property
    def box(self):
        return self[0]

    @property
    def label(self):
        return self[1]


def token_row(labels, size=30, color=None, buff=0.14, max_width=None, colors=None, min_w=0.7):
    boxes = [TokenBox(l, color=(colors[i] if colors else color), size=size, min_w=min_w) for i, l in enumerate(labels)]
    row = VGroup(*boxes).arrange(RIGHT, buff=buff)
    if max_width is not None and row.width > max_width:
        row.scale_to_fit_width(max_width)
    return row


def chip(label, color=None, w=1.9, h=0.9, size=20, fill=None):
    """A labelled rounded rectangle (pipeline stage, block)."""
    color = color if color is not None else P.CYAN
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h, stroke_color=color, stroke_width=2.5,
                           fill_color=fill if fill is not None else P.PANEL, fill_opacity=0.95)
    t = txt(label, size, P.WHITE, line_spacing=0.8)
    fit(t, w * 0.9, h * 0.8)
    t.move_to(box)
    return VGroup(box, t)


# ---- vectors ------------------------------------------------------------------
def _brackets(cells, color=None, width=2.5):
    color = color if color is not None else P.GRAY
    l, r, t, b = cells.get_left()[0], cells.get_right()[0], cells.get_top()[1], cells.get_bottom()[1]
    d = 0.12
    left = VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [[l + d, t, 0], [l - 0.02, t, 0], [l - 0.02, b, 0], [l + d, b, 0]])
    right = VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [[r - d, t, 0], [r + 0.02, t, 0], [r + 0.02, b, 0], [r - d, b, 0]])
    return VGroup(left, right)


class VectorDisplay(VGroup):
    """A vector drawn as colored cells (optionally with numbers)."""

    def __init__(self, values, cell_w=0.9, cell_h=0.4, horizontal=False, numbers=True, size=15, decimals=2,
                 bracket=True, vmax=1.0, color_fn=None):
        super().__init__()
        self.values = [float(v) for v in values]
        cells = VGroup()
        for v in self.values:
            col = (color_fn or value_color)(v, vmax)
            rect = Rectangle(width=cell_w, height=cell_h, stroke_color=P.GRAY, stroke_width=1.2, stroke_opacity=0.6,
                             fill_color=col, fill_opacity=0.9)
            if numbers:
                t = mono("%.*f" % (decimals, v), size, P.WHITE)
                fit(t, cell_w * 0.88, cell_h * 0.8)
                t.move_to(rect)
                cells.add(VGroup(rect, t))
            else:
                cells.add(VGroup(rect))
        cells.arrange(RIGHT if horizontal else DOWN, buff=0)
        self.add(cells)
        if bracket:
            self.add(_brackets(cells))

    @property
    def cells(self):
        return self[0]

    def rect(self, i):
        return self[0][i][0]


# ---- neural network -------------------------------------------------------------
class NeuralNet(VGroup):
    """Layered nodes and edges. `width` is the length along the flow
    direction, `height` the spread of nodes inside a layer. Set vertical=True
    for top-to-bottom flow (portrait layouts)."""

    def __init__(self, layers=(4, 6, 6, 3), width=5.0, height=3.0, r=0.12, color=None, edge_opacity=0.25,
                 vertical=False):
        super().__init__()
        color = color if color is not None else P.CYAN
        self.net_color = color
        self.layer_sizes = tuple(layers)
        self.vertical = vertical
        n = len(layers)
        flow = np.linspace(-width / 2, width / 2, n) if n > 1 else [0.0]
        layer_groups = []
        for li, size in enumerate(layers):
            spread = np.linspace(height / 2, -height / 2, size) if size > 1 else [0.0]
            nodes = VGroup()
            for s in spread:
                pos = [s, -flow[li], 0] if vertical else [flow[li], s, 0]
                nodes.add(Circle(radius=r, stroke_color=color, stroke_width=2, fill_color=P.NODE_OFF,
                                 fill_opacity=1).move_to(pos))
            layer_groups.append(nodes)
        edge_layers = []
        for li in range(n - 1):
            es = VGroup()
            for a in layer_groups[li]:
                for b in layer_groups[li + 1]:
                    es.add(Line(a.get_center(), b.get_center(), stroke_color=color, stroke_width=1.0,
                                stroke_opacity=edge_opacity))
            edge_layers.append(es)
        self.add(VGroup(*edge_layers), VGroup(*layer_groups))

    @property
    def edge_layers(self):
        return self[0]

    @property
    def layers(self):
        return self[1]

    def set_layer(self, li, values, color=None):
        """Immediately set node brightness for layer li (values in 0..1)."""
        color = color if color is not None else self.net_color
        for node, v in zip(self.layers[li], values):
            node.set_fill(interpolate_color(P.NODE_OFF, color, float(v)), opacity=1)
            node.set_stroke(width=2 + 2 * float(v))
        return self

    def activate(self, li, values=None, color=None, run_time=0.6, seed=0):
        color = color if color is not None else self.net_color
        size = self.layer_sizes[li]
        if values is None:
            values = np.random.RandomState(seed + li).uniform(0.15, 1.0, size)
        anims = []
        for node, v in zip(self.layers[li], values):
            v = float(v)
            anims.append(node.animate.set_fill(interpolate_color(P.NODE_OFF, color, v), opacity=1)
                         .set_stroke(width=2 + 2 * v))
        return AnimationGroup(*anims, run_time=run_time)

    def flow(self, li, run_time=0.7, color=None, max_edges=40):
        """Light pulses travelling along the edges between layer li and li+1."""
        color = color if color is not None else self.net_color
        edges = list(self.edge_layers[li])
        if len(edges) > max_edges:
            idx = np.linspace(0, len(edges) - 1, max_edges).astype(int)
            edges = [edges[i] for i in idx]
        return AnimationGroup(
            *[ShowPassingFlash(e.copy().set_stroke(color, width=3.2, opacity=1.0), time_width=0.6) for e in edges],
            run_time=run_time,
        )

    def forward(self, total, color=None, seed=0, start_layer=0):
        """Sequential pass through all layers: edge pulses plus activations. Lasts `total` seconds."""
        n = len(self.layer_sizes)
        steps = n - 1 - start_layer
        per = total / max(steps, 1)
        seq = []
        for li in range(start_layer, n - 1):
            seq.append(AnimationGroup(self.flow(li, per, color), self.activate(li + 1, None, color, per, seed),
                                      run_time=per))
        return Succession(*seq)

    def layer_center(self, li):
        return self.layers[li].get_center()


# ---- attention heatmap ------------------------------------------------------------
class AttentionMatrix(VGroup):
    """Square heatmap with token labels. Cells start empty; reveal them with
    reveal_cells(). If causal, build_mask() makes the upper triangle visibly
    unavailable."""

    def __init__(self, tokens, weights, cell=0.85, label_size=20, number_size=14, causal=True, show_numbers=True):
        super().__init__()
        self.tokens = list(tokens)
        self.weights = np.array(weights, dtype=float)
        self.n = len(tokens)
        self.cellsize = cell
        self.causal = causal
        grid = VGroup()
        for i in range(self.n):
            row = VGroup()
            for j in range(self.n):
                sq = Square(cell, stroke_color=P.DIM, stroke_width=1, stroke_opacity=0.8, fill_color=P.CELL0,
                            fill_opacity=1)
                num = mono("%.2f" % self.weights[i, j], number_size, P.WHITE)
                fit(num, cell * 0.85)
                num.move_to(sq)
                num.set_opacity(0)
                row.add(VGroup(sq, num))
            row.arrange(RIGHT, buff=0)
            grid.add(row)
        grid.arrange(DOWN, buff=0)
        top = VGroup()
        left = VGroup()
        for k, tok in enumerate(self.tokens):
            tt = txt(tok, label_size, P.GRAY)
            fit(tt, cell * 0.95)
            tt.move_to([grid[0][k].get_center()[0], grid.get_top()[1] + 0.28, 0])
            top.add(tt)
            lt = txt(tok, label_size, P.GRAY)
            fit(lt, cell * 1.5)
            lt.move_to([grid.get_left()[0] - 0.2 - lt.width / 2, grid[k][0].get_center()[1], 0])
            left.add(lt)
        self.add(grid, top, left)
        self.show_numbers = show_numbers

    @property
    def grid(self):
        return self[0]

    @property
    def top_labels(self):
        return self[1]

    @property
    def left_labels(self):
        return self[2]

    def sq(self, i, j):
        return self.grid[i][j][0]

    def num(self, i, j):
        return self.grid[i][j][1]

    def valid(self, i, j):
        return (j <= i) if self.causal else True

    def reveal_cells(self, cells, run_time=0.6, lag=0.12):
        """Animate the listed (i, j) cells to their heat color."""
        builders = []
        for (i, j) in cells:
            w = float(self.weights[i, j])

            def b(rt, i=i, j=j, w=w):
                a = [self.sq(i, j).animate.set_fill(heat_color(w), opacity=1)]
                if self.show_numbers:
                    a.append(self.num(i, j).animate.set_opacity(1))
                return AnimationGroup(*a, run_time=rt)

            builders.append(b)
        return lagged(builders, run_time, lag)

    def row_cells(self, i):
        return [(i, j) for j in range(self.n) if self.valid(i, j)]

    def row_rect(self, i, color=None):
        return SurroundingRectangle(self.grid[i], color=color if color is not None else P.AMBER, buff=0.03,
                                    stroke_width=3.5, corner_radius=0.06)

    def build_mask(self):
        """Hatched, darkened upper triangle. Returned (not added); play FadeIn on it."""
        mask = VGroup()
        for i in range(self.n):
            for j in range(self.n):
                if j > i:
                    c = self.sq(i, j)
                    cx, cy = c.get_center()[0], c.get_center()[1]
                    h = self.cellsize / 2 - 0.08
                    over = Square(self.cellsize, stroke_width=0, fill_color=ManimColor("#050A18"), fill_opacity=0.92)
                    over.move_to(c)
                    d1 = Line([cx - h, cy - h, 0], [cx + h, cy + h, 0], stroke_color=P.DIM, stroke_width=2,
                              stroke_opacity=0.8)
                    d2 = Line([cx - h, cy + h, 0], [cx + h, cy - h, 0], stroke_color=P.DIM, stroke_width=2,
                              stroke_opacity=0.8)
                    mask.add(VGroup(over, d1, d2))
        return mask


# ---- bars ---------------------------------------------------------------------------
class BarSet(VGroup):
    """Vertical bars on a baseline at local y=0. Use retarget() with Transform
    to animate from one set of values to another (e.g. logits -> probabilities)."""

    def __init__(self, labels, values, vmin, vmax, height=3.0, bar_w=1.0, gap=0.5, colors=None, fmt=None,
                 label_size=22, value_size=20):
        super().__init__()
        self.labels_ = list(labels)
        self.spec = dict(vmin=vmin, vmax=vmax, height=height, bar_w=bar_w, gap=gap, colors=colors, fmt=fmt,
                         label_size=label_size, value_size=value_size)
        fmt = fmt or (lambda v: "%.1f" % v)
        scale = height / float(vmax - vmin)
        n = len(values)
        total_w = n * bar_w + (n - 1) * gap
        x0 = -total_w / 2 + bar_w / 2
        bars, vals, cats = VGroup(), VGroup(), VGroup()
        low = min(0.0, vmin) * scale
        for i, v in enumerate(values):
            h = max(abs(v) * scale, 0.004)
            x = x0 + i * (bar_w + gap)
            col = colors[i] if colors else P.CYAN
            bar = Rectangle(width=bar_w, height=h, stroke_width=0, fill_color=col, fill_opacity=0.92)
            bar.move_to([x, h / 2 if v >= 0 else -h / 2, 0])
            vt = mono(fmt(v), value_size, P.WHITE)
            vt.move_to([x, (h + 0.28) if v >= 0 else -(h + 0.28), 0])
            ct = txt(self.labels_[i], label_size, P.WHITE)
            fit(ct, bar_w + gap * 0.9)
            ct.move_to([x, low - 0.75, 0])
            bars.add(bar)
            vals.add(vt)
            cats.add(ct)
        axis = Line([-total_w / 2 - 0.2, 0, 0], [total_w / 2 + 0.2, 0, 0], stroke_color=P.GRAY, stroke_width=2)
        self.add(axis, bars, vals, cats)

    @property
    def axis(self):
        return self[0]

    @property
    def bars(self):
        return self[1]

    @property
    def vals(self):
        return self[2]

    @property
    def cats(self):
        return self[3]

    def retarget(self, values, vmin=None, vmax=None, fmt=None):
        """A new BarSet with the same labels in the new configuration, positioned
        so the baseline coincides with this one. Use with Transform."""
        s = dict(self.spec)
        if vmin is not None:
            s["vmin"] = vmin
        if vmax is not None:
            s["vmax"] = vmax
        if fmt is not None:
            s["fmt"] = fmt
        new = BarSet(self.labels_, values, **s)
        new.shift(self.axis.get_start() - new.axis.get_start())
        return new


# ---- formula ------------------------------------------------------------------------
def attention_formula(size=46):
    """Attention(Q,K,V) = softmax(QK^T / sqrt(d_k)) V with named parts."""
    f = MathTex(r"\mathrm{Attention}(", "Q", ",", "K", ",", "V", r")=\mathrm{softmax}\Big(",
                r"\frac{QK^{\top}}{\sqrt{d_k}}", r"\Big)", "V", font_size=size)
    f[1].set_color(P.CYAN)
    f[3].set_color(P.AMBER)
    f[5].set_color(P.VIOLET)
    f[9].set_color(P.VIOLET)
    glyphs = list(f[7])
    bar = max(glyphs, key=lambda g: g.width)
    yb = bar.get_center()[1]
    num = VGroup(*sorted([g for g in glyphs if g.get_center()[1] > yb + 0.02], key=lambda g: g.get_center()[0]))
    den = VGroup(*[g for g in glyphs if g.get_center()[1] < yb - 0.02])
    if len(num) >= 2:
        num[0].set_color(P.CYAN)
        num[1].set_color(P.AMBER)
    parts = dict(q=f[1], k=f[3], v=f[5], softmax=f[6], frac=f[7], num=num, den=den, bar=bar, v_out=f[9])
    return f, parts


def box_around(mob, color=None, buff=0.1, width=3.0):
    return SurroundingRectangle(mob, color=color if color is not None else P.AMBER, buff=buff, stroke_width=width,
                                corner_radius=0.08)


def bell_icon(color=None, scale=1.0):
    color = color if color is not None else P.WHITE
    dome = Sector(radius=0.28, angle=PI, start_angle=0, fill_color=color, fill_opacity=1, stroke_width=0)
    base = Rectangle(width=0.62, height=0.09, fill_color=color, fill_opacity=1, stroke_width=0)
    base.next_to(dome, DOWN, buff=0)
    clap = Dot(radius=0.06, color=color).next_to(base, DOWN, buff=0.01)
    return VGroup(dome, base, clap).scale(scale)


def play_icon(color=None, scale=1.0):
    color = color if color is not None else P.WHITE
    return Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.22 * scale).rotate(-PI / 2)


# =============================================================================
# Part 2: scene base
# =============================================================================
class TransformerBase(VoiceoverScene, MovingCameraScene):
    """Narration-driven scene. Subclasses set LAYOUT, SPECS (from narration.py),
    FUNCS (section key -> function(scene, beats)), VIDEO_NAME."""

    LAYOUT = LANDSCAPE
    SPECS = ()
    FUNCS = {}
    VIDEO_NAME = "video"
    NO_TAG_KEYS = ()

    # ------------------------------------------------------------------ setup
    def setup(self):
        super().setup()
        self.fps = float(config.frame_rate)
        self.L = self.LAYOUT
        self._cap = None
        self._tag = None
        self._sec_narr = 0.0
        self._sec_words = 0
        self.report = {"video": self.VIDEO_NAME, "fps": self.fps, "sections": [], "safe_area_warnings": []}

    # -------------------------------------------------------------- construct
    def construct(self):
        self.set_speech_service(make_speech_service(), create_subcaption=True)
        self.build_background()
        self.build_hud()
        self.camera.frame.save_state()
        only = [k.strip() for k in os.environ.get("TV_SECTIONS", "").split(",") if k.strip()]
        self.partial = bool(only)
        for idx, (key, title, deadline, beats) in enumerate(self.SPECS):
            if self.partial and key not in only:
                continue
            self.run_section(idx, key, title, deadline, beats)
        self.finish()

    # ------------------------------------------------------------ time helpers
    def now(self):
        return float(self.renderer.time)

    def q(self, seconds):
        n = max(1, int(round(seconds * self.fps)))
        return n / self.fps

    def play(self, *args, run_time=None, **kwargs):
        prepared = [prepare_animation(a) for a in args]
        if run_time is None:
            run_time = max([a.run_time for a in prepared], default=1.0)
        super().play(*prepared, run_time=self.q(run_time), **kwargs)

    def wait(self, duration=1.0, stop_condition=None, frozen_frame=None):
        if duration < 0.5 / self.fps:
            return
        super().wait(self.q(duration), stop_condition=stop_condition, frozen_frame=frozen_frame)

    def safe_wait(self, duration):
        if duration * self.fps >= 0.5:
            self.wait(duration)

    def hold(self, seconds):
        self.wait(seconds)

    @contextmanager
    def say(self, text):
        """Speak one beat. Everything played inside is timed against the clip."""
        text = " ".join(text.split())
        with self.voiceover(text=text) as tracker:
            self._sec_narr += tracker.duration
            self._sec_words += len(text.split())
            yield tracker

    def split(self, tracker, *weights):
        """Divide the remaining narration time into len(weights) frame-aligned
        slices (seconds). Play your animations with run_time=slice."""
        avail = max(tracker.get_remaining_duration(), 0.0)
        frames = max(int(avail * self.fps), len(weights))
        wsum = float(sum(weights))
        out, used = [], 0
        for i, w in enumerate(weights):
            if i == len(weights) - 1:
                f = max(frames - used, 1)
            else:
                f = max(int(round(frames * w / wsum)), 1)
            out.append(f / self.fps)
            used += f
        return out

    def pad_to(self, deadline):
        remaining = deadline - self.now()
        if remaining * self.fps >= 0.5:
            self.wait(remaining)
        return remaining

    # ------------------------------------------------------------ sound effects
    def sfx(self, name, offset=0.0, gain=-19):
        if sfx.enabled():
            self.add_sound(sfx.path_for(name), time_offset=offset, gain=gain)

    # --------------------------------------------------------------- background
    def build_background(self):
        L = self.L
        w, h = L.frame_w * 3, L.frame_h * 3
        bg = Rectangle(width=w, height=h, stroke_width=0)
        bg.set_fill(color=[P.BG_TOP, P.BG_BOT], opacity=1)
        bg.set_sheen_direction(DOWN)
        rng = np.random.RandomState(7)
        dots = VGroup()
        for _ in range(70):
            x = rng.uniform(-L.frame_w / 2, L.frame_w / 2)
            y = rng.uniform(-L.frame_h / 2, L.frame_h / 2)
            dots.add(Dot([x, y, 0], radius=rng.uniform(0.012, 0.03), color=P.CYAN).set_opacity(rng.uniform(0.05, 0.2)))
        self.bg = VGroup(bg, dots)
        self.add(self.bg)

    # --------------------------------------------------------------------- HUD
    def build_hud(self):
        L = self.L
        n = len(self.SPECS)
        gap = 0.1
        seg_w = (L.w - gap * (n - 1)) / n
        y = (L.safe_top - 0.12) if L.portrait else (L.safe_bottom - 0.14)
        segs = VGroup(*[
            RoundedRectangle(corner_radius=0.025, width=seg_w, height=0.055, stroke_width=0, fill_color=P.DIM,
                             fill_opacity=0.45) for _ in range(n)
        ]).arrange(RIGHT, buff=gap).move_to([L.cx, y, 0])
        self.hud_segs = segs
        self.add(self.hud_segs)

    def progress_anims(self, idx):
        anims = []
        for i, seg in enumerate(self.hud_segs):
            if i < idx:
                anims.append(seg.animate.set_fill(P.CYAN, opacity=0.9))
            elif i == idx:
                anims.append(seg.animate.set_fill(P.AMBER, opacity=1.0))
            else:
                anims.append(seg.animate.set_fill(P.DIM, opacity=0.45))
        return anims

    def make_tag(self, idx, title):
        num = mono("%02d" % (idx + 1), 20, P.CYAN)
        name = txt(title.upper(), 17, P.GRAY)
        tag = VGroup(num, name).arrange(RIGHT, buff=0.18)
        tag.move_to([self.L.safe_left + tag.width / 2, self.L.safe_top - 0.05, 0])
        return tag

    # --------------------------------------------------------------- the stage
    def persistent(self):
        keep = [self.bg, self.hud_segs, self.camera.frame] + list(self.hud_segs.submobjects)
        if self._tag is not None:
            keep.append(self._tag)
        return keep

    def stage_mobjects(self):
        keep_ids = set()
        for k in self.persistent():
            for x in k.get_family():
                keep_ids.add(id(x))
        out = []
        for m in self.mobjects:
            if all(id(x) in keep_ids for x in m.get_family()):
                continue
            out.append(m)
        return out

    # -------------------------------------------------------------- transitions
    def transition(self, idx, key, title, first=False):
        """Fade out the previous section, sweep a light bar across, update the HUD."""
        L = self.L
        anims = []
        stage = self.stage_mobjects()
        self._cap = None
        if stage and not first:
            anims.append(FadeOut(*stage, scale=0.96))
        anims += self.progress_anims(idx)
        # chapter tag
        if not L.portrait:
            old = self._tag
            new = None if key in self.NO_TAG_KEYS else self.make_tag(idx, title)
            if old is not None:
                anims.append(FadeOut(old, shift=0.15 * UP))
            if new is not None:
                anims.append(FadeIn(new, shift=0.15 * UP))
            self._tag = new
        sweep = None
        if not first:
            if L.portrait:
                sweep = Rectangle(width=L.frame_w * 1.1, height=0.1, stroke_width=0, fill_color=P.CYAN,
                                  fill_opacity=0.5).move_to([0, L.frame_h / 2 + 0.3, 0])
                anims.append(sweep.animate(rate_func=linear).shift(DOWN * (L.frame_h + 0.6)))
            else:
                sweep = Rectangle(width=0.1, height=L.frame_h * 1.1, stroke_width=0, fill_color=P.CYAN,
                                  fill_opacity=0.5).move_to([-L.frame_w / 2 - 0.3, 0, 0])
                anims.append(sweep.animate(rate_func=linear).shift(RIGHT * (L.frame_w + 0.6)))
            self.add(sweep)
            self.sfx("swoosh")
        if anims:
            self.play(AnimationGroup(*anims), run_time=0.8 if not first else 0.5)
        if sweep is not None:
            self.remove(sweep)
        if first and not L.portrait and self._tag is not None:
            self.add(self._tag)

    # -------------------------------------------------------------- captions
    def cap(self, text, color=None, size=None):
        """Short caption pill near the bottom of the safe area. Returns an
        animation that swaps the previous caption for the new one."""
        L = self.L
        size = size if size is not None else (34 if L.portrait else 24)
        t = txt(text, size, color if color is not None else P.WHITE, weight=BOLD)
        fit(t, L.w - 0.8)
        pill = RoundedRectangle(corner_radius=0.2, width=t.width + 0.6, height=t.height + 0.36, stroke_width=0,
                                fill_color=P.PANEL, fill_opacity=0.85)
        grp = VGroup(pill, t)
        y = (L.safe_bottom + 0.55) if L.portrait else (L.safe_bottom + 0.35)
        grp.move_to([L.cx, y, 0])
        anims = [FadeIn(grp, shift=0.15 * UP)]
        if self._cap is not None:
            anims.append(FadeOut(self._cap, shift=0.15 * UP))
        self._cap = grp
        return AnimationGroup(*anims)

    def cap_clear(self):
        if self._cap is None:
            return AnimationGroup()
        old, self._cap = self._cap, None
        return FadeOut(old, shift=0.15 * DOWN)

    def clear(self, run_time=0.5, keep=()):
        """Fade out everything on the stage (not the HUD or chapter tag)."""
        self._cap = None
        stage = [m for m in self.stage_mobjects() if not any(m is k for k in keep)]
        if stage:
            self.play(FadeOut(*stage), run_time=run_time)

    # --------------------------------------------------------------- camera
    def cam_focus(self, center, zoom=1.5, run_time=1.0):
        """Zoom/pan the camera frame. Fade the HUD yourself if it matters."""
        w = self.L.frame_w / zoom
        self.play(self.camera.frame.animate.set(width=w).move_to(center), run_time=run_time)

    def cam_reset(self, run_time=1.0):
        self.play(Restore(self.camera.frame), run_time=run_time)

    # -------------------------------------------------------------- safe area
    def check_safe(self, label, mobs=None):
        L = self.L
        mobs = mobs if mobs is not None else self.stage_mobjects()
        eps = 0.03
        for m in mobs:
            try:
                l, r = m.get_left()[0], m.get_right()[0]
                t, b = m.get_top()[1], m.get_bottom()[1]
            except Exception:
                continue
            if l < L.safe_left - eps or r > L.safe_right + eps or t > L.safe_top + eps or b < L.safe_bottom - eps:
                msg = "%s: %s bounds x[%.2f, %.2f] y[%.2f, %.2f] outside safe area x[%.2f, %.2f] y[%.2f, %.2f]" % (
                    label, type(m).__name__, l, r, b, t, L.safe_left, L.safe_right, L.safe_bottom, L.safe_top)
                print("[safe-area] " + msg)
                self.report["safe_area_warnings"].append(msg)
                if os.environ.get("TV_STRICT_SAFE") == "1":
                    raise RuntimeError(msg)

    # --------------------------------------------------------------- sections
    def run_section(self, idx, key, title, deadline, beats):
        start = self.now()
        self._sec_narr = 0.0
        self._sec_words = 0
        self.transition(idx, key, title, first=(idx == 0))
        self.FUNCS[key](self, beats)
        self.check_safe(key)
        last = idx == len(self.SPECS) - 1
        target = deadline - (0.25 if last else 0.0)
        slack = 0.0 if self.partial else self.pad_to(target)
        if self.partial:
            self.wait(0.5)
        self.report["sections"].append({
            "key": key, "title": title, "start": round(start, 3), "end": round(self.now(), 3),
            "deadline": deadline, "narration_seconds": round(self._sec_narr, 3), "words": self._sec_words,
            "overrun_seconds": round(max(-slack, 0.0), 3),
        })
        if slack < -0.05:
            print("[timing] WARNING: section %s overran its deadline by %.2fs" % (key, -slack))

    def finish(self):
        # keep the audio track exactly as long as the video
        self.add_sound(sfx.path_for("silence"))
        self.wait(0.25)
        total = self.now()
        target = self.SPECS[-1][2]
        self.report["total_seconds"] = round(total, 3)
        self.report["target_seconds"] = target
        out = Path(config.media_dir) / "timing"
        out.mkdir(parents=True, exist_ok=True)
        (out / ("%s.json" % self.VIDEO_NAME)).write_text(json.dumps(self.report, indent=2))
        print("")
        print("TIMING REPORT (%s)" % self.VIDEO_NAME)
        print("%-5s %8s %8s %9s %7s" % ("sec", "end", "deadline", "narration", "words"))
        for s in self.report["sections"]:
            print("%-5s %8.2f %8.1f %9.2f %7d" % (s["key"], s["end"], s["deadline"], s["narration_seconds"], s["words"]))
        print("total %.3fs (target %.1fs), safe-area warnings: %d" % (
            total, target, len(self.report["safe_area_warnings"])))
        if total > target + 0.1 and not self.partial:
            raise RuntimeError(
                "Total runtime %.2fs exceeds the %.1fs target. Narration is too long for the sections that "
                "overran (see the timing report above). Shorten that narration in narration.py." % (total, target))
