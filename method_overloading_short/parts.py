"""parts.py - reusable visual components. ASCII only.

CodeBlock / code_card   syntax coloured code, baseline-aligned, line by line
HeatPlot                decision map for the four XOR points (driven by a tracker)
LossChart               loss curve that draws itself as a tracker moves
Readout                 live number text (no LaTeX needed)
chip, ladder, chrome, wordmark, NetDiagram
"""
import re

import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403

try:  # smooth the 56x56 decision map when it is scaled up
    from manim import RESAMPLING_ALGORITHMS
except Exception:  # pragma: no cover
    RESAMPLING_ALGORITHMS = None


def panel(width, height, fill=None, stroke=None, radius=0.2, sw=2):
    return RoundedRectangle(
        corner_radius=radius, width=width, height=height,
        fill_color=fill or PANEL, fill_opacity=1,
        stroke_color=stroke or LINE_C, stroke_width=sw)


# =============================================================== code blocks
_KEYWORDS = {"def", "return", "for", "in", "if", "import", "from", "as",
             "while", "print", "range", "lambda", "class", "int", "double", "void",
             "public", "static", "new", "String", "float", "self"}
_TOKEN = re.compile(
    r"""(?P<comment>\#.*|//.*)|(?P<string>"[^"]*"|'[^']*')|(?P<number>\b\d+\.?\d*\b)"""
    r"""|(?P<name>[A-Za-z_][A-Za-z_0-9]*)""")
_MARK = "Ag()|"       # invisible marker: gives every line the same box


def _nonspace(s):
    return sum(1 for ch in s if not ch.isspace())


class CodeBlock(VGroup):
    """Monospace code, one mobject per line, syntax coloured.

    Every line carries an invisible marker so all lines share one baseline and
    one left edge, whatever letters they contain.
    """

    def __init__(self, code, font_size=22, pitch_scale=1.45, **kw):
        super().__init__(**kw)
        self.src = code.strip("\n").split("\n")
        ref = Text(_MARK, font=MONO, font_size=font_size)
        mm = Text("MM", font=MONO, font_size=font_size)
        self.adv = mm[1].get_left()[0] - mm[0].get_left()[0]   # one character cell
        self.char_h = ref.height
        self.pitch = self.char_h * pitch_scale
        self.lines = []
        self.anchors = []
        for i, line in enumerate(self.src):
            y = -i * self.pitch
            mob = self._make_line(line, font_size, y)
            self.lines.append(mob)
            a = Dot(radius=0.001, fill_opacity=0, stroke_opacity=0)
            a.move_to([0, y, 0])
            self.anchors.append(a)
        self.add(*self.lines)
        self.add(*self.anchors)

    def _make_line(self, line, font_size, y):
        if not line.strip():
            return VGroup()
        s = _MARK + " " + line.rstrip()
        mob = Text(s, font=MONO, font_size=font_size, color=INK)
        n_mark = len(_MARK)
        n_glyphs = len(mob.submobjects)
        by_nonspace = n_glyphs == _nonspace(s)   # whitespace has no glyph
        by_char = n_glyphs == len(s)             # whitespace kept as placeholders
        ok = by_nonspace or by_char
        if ok:
            off = len(_MARK) + 1
            for m in _TOKEN.finditer(line):
                kind = m.lastgroup
                text = m.group(0)
                color = None
                if kind == "comment":
                    color = MUTED
                elif kind == "string":
                    color = C_GREEN
                elif kind == "number":
                    color = C_AMBER
                elif kind == "name":
                    rest = line[m.end():].lstrip(" ")
                    if text in _KEYWORDS:
                        color = C_VIOLET
                    elif rest.startswith("("):
                        color = C_CYAN
                if color is None:
                    continue
                for k in range(m.start(), m.end()):
                    if line[k].isspace():
                        continue
                    gi = _nonspace(s[:off + k]) if by_nonspace else off + k
                    mob[gi].set_color(color)
            markers = VGroup(*mob.submobjects[:n_mark])
            dx = -markers.get_left()[0]
            dy = y - markers.get_bottom()[1]
            mob.shift(RIGHT * dx + UP * dy)
            mob.remove(*mob.submobjects[:n_mark])
            mob.shift(LEFT * (n_mark + 1) * self.adv)   # code starts at column 0
        else:  # fallback: no colouring, plain left alignment
            mob = Text(line.rstrip(), font=MONO, font_size=font_size, color=INK)
            mob.move_to([0, y, 0], aligned_edge=LEFT)
        return mob

    # ---------------------------------------------------------------- tools
    def line_group(self, a, b=None):
        b = a if b is None else b
        return VGroup(*self.lines[a:b + 1])

    def _pitch_now(self):
        if len(self.anchors) > 1:
            return abs(self.anchors[0].get_center()[1]
                       - self.anchors[-1].get_center()[1]) / (len(self.anchors) - 1)
        return self.pitch

    def highlight(self, a, b=None, color=None, opacity=0.18):
        b = a if b is None else b
        p = self._pitch_now()
        top = self.anchors[a].get_center()[1] + p * 0.80
        bot = self.anchors[b].get_center()[1] - p * 0.20
        left = self.get_left()[0] - 0.12
        right = self.get_right()[0] + 0.12
        rect = Rectangle(width=right - left, height=top - bot,
                         fill_color=color or C_AMBER, fill_opacity=opacity,
                         stroke_width=0)
        rect.move_to([(left + right) / 2.0, (top + bot) / 2.0, 0])
        return rect


def code_card(code, font_size=22, title="network.py", pad=0.34, min_width=0.0):
    block = CodeBlock(code, font_size)
    w = max(block.width + 2 * pad, min_width)
    h = block.height + 2 * pad + 0.5
    card = panel(w, h)
    dots = VGroup(*[Circle(radius=0.065, fill_color=c, fill_opacity=1, stroke_width=0)
                    for c in (C_RED, C_AMBER, C_GREEN)]).arrange(RIGHT, buff=0.1)
    dots.move_to(card.get_corner(UL) + RIGHT * 0.45 + DOWN * 0.32)
    name = T(title, 16, MUTED, font=MONO)
    name.next_to(dots, RIGHT, buff=0.25)
    block.move_to(card.get_center() + DOWN * 0.28)
    block.align_to(card.get_left() + RIGHT * pad, LEFT)
    out = VGroup(card, dots, name, block)
    out.card = card
    out.block = block
    return out


# ================================================================ heat plot
XOR_PTS = [(0, 0), (0, 1), (1, 0), (1, 1)]


class HeatPlot(Group):
    """Square decision map over the inputs [-0.5, 1.5] x [-0.5, 1.5]."""

    def __init__(self, frames, labels, size=5.0, axis_text=True):
        super().__init__()
        self.frames = frames
        self.size = size
        self.idx = ValueTracker(0)
        self._cur = 0
        self.img = ImageMobject(frames[0].copy())
        self.img.set_height(size)
        if RESAMPLING_ALGORITHMS is not None:
            try:
                self.img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["linear"])
            except Exception:
                pass
        self.img.add_updater(self._upd)
        self.frame = Square(side_length=size, stroke_color=LINE_C, stroke_width=3,
                            fill_opacity=0)
        self.pts = VGroup()
        for (x, y) in XOR_PTS:
            d = Dot(radius=0.17 * size / 5.0, color=C_BLUE)
            d.set_fill(C_BLUE, 1)
            d.set_stroke(WHITE, 3)
            d.move_to(self._local(x, y))
            self.pts.add(d)
        self.set_labels(labels)
        self.add(self.img, self.frame, self.pts)
        if axis_text:
            fs = max(14, int(round(18 * size / 5.0)))
            tx = T("input 1  (left to right)", fs, MUTED)
            tx.next_to(self.frame, DOWN, buff=0.16)
            ty = T("input 2  (bottom to top)", fs, MUTED).rotate(90 * DEGREES)
            ty.next_to(self.frame, LEFT, buff=0.16)
            self.add(tx, ty)

    def _local(self, x, y):
        return np.array([(x - 0.5) / 2.0 * self.size, (y - 0.5) / 2.0 * self.size, 0.0])

    def _upd(self, m):
        i = int(round(min(max(self.idx.get_value(), 0), len(self.frames) - 1)))
        if i != self._cur:
            m.pixel_array = self.frames[i]
            self._cur = i

    def set_index(self, i):
        """Jump to frame i right now (also sets the tracker)."""
        i = int(min(max(i, 0), len(self.frames) - 1))
        self.idx.set_value(i)
        self.img.pixel_array = self.frames[i]
        self._cur = i
        return self

    def set_labels(self, Y):
        Y = np.asarray(Y).ravel()
        for d, v in zip(self.pts, Y):
            col = C_RED if v > 0.5 else C_BLUE
            d.set_fill(col, 1)
            d.set_color(col)
            d.set_stroke(WHITE, 3)
        return self

    def point(self, x, y):
        c = self.frame.get_center()
        s = self.frame.width
        return c + RIGHT * ((x - 0.5) / 2.0 * s) + UP * ((y - 0.5) / 2.0 * s)

    def line_mob(self, w1, w2, b, color=None, width=5):
        lo, hi = -0.5, 1.5
        cands = []
        if abs(w2) > 1e-9:
            for x in (lo, hi):
                y = (-b - w1 * x) / w2
                if lo - 1e-9 <= y <= hi + 1e-9:
                    cands.append((x, y))
        if abs(w1) > 1e-9:
            for y in (lo, hi):
                x = (-b - w2 * y) / w1
                if lo - 1e-9 <= x <= hi + 1e-9:
                    cands.append((x, y))
        uniq = []
        for p in cands:
            if not any(abs(p[0] - q[0]) + abs(p[1] - q[1]) < 1e-6 for q in uniq):
                uniq.append(p)
        if len(uniq) < 2:
            c = self.frame.get_center()
            return Line(c, c + RIGHT * 0.001, stroke_width=0).set_opacity(0)
        return Line(self.point(*uniq[0]), self.point(*uniq[1]),
                    color=color or C_AMBER, stroke_width=width)

    def cross_on(self, i, color=None):
        d = self.pts[i]
        return Cross(d.copy().scale(1.7), stroke_color=color or C_AMBER, stroke_width=7)


# =============================================================== loss chart
class LossChart(VGroup):
    def __init__(self, epochs, losses, width=5.6, height=3.2, y_max=0.35,
                 color=None, ref=0.25, label_size=18):
        super().__init__()
        self.epochs = list(epochs)
        self.losses = list(losses)
        self.y_max = y_max
        xmax = float(self.epochs[-1])
        self.axes = Axes(
            x_range=[0, xmax, xmax / 4.0], y_range=[0, y_max, y_max / 7.0],
            x_length=width, y_length=height, tips=False,
            axis_config=dict(color=MUTED, stroke_width=2, include_ticks=False))
        self.color = color or C_CYAN
        self.curve = VMobject(stroke_color=self.color, stroke_width=5)
        self.head = Dot(radius=0.09, color=self.color)
        self.idx = ValueTracker(0)
        self.curve.add_updater(self._upd)
        parts = [self.axes]
        if ref is not None:
            line = DashedLine(self.axes.c2p(0, ref), self.axes.c2p(xmax, ref),
                              color=C_AMBER, stroke_width=2, dash_length=0.12)
            tag = T("%.2f" % ref, label_size, C_AMBER, font=MONO)
            tag.next_to(self.axes.c2p(0, ref), LEFT, buff=0.12)
            parts += [line, tag]
        ex = T("epoch", label_size, MUTED)
        ex.next_to(self.axes.c2p(xmax, 0), DOWN, buff=0.12).align_to(self.axes, RIGHT)
        ey = T("loss", label_size, MUTED)
        ey.next_to(self.axes.c2p(0, y_max), UP, buff=0.1).align_to(self.axes, LEFT)
        parts += [ex, ey, self.curve, self.head]
        self.add(*parts)
        self._upd(self.curve)

    def _upd(self, m):
        k = int(round(min(max(self.idx.get_value(), 0), len(self.losses) - 1)))
        pts = np.array([self.axes.c2p(self.epochs[j], min(self.losses[j], self.y_max))
                        for j in range(k + 1)])
        if k >= 1:
            m.set_points_as_corners(pts)
        else:
            m.clear_points()
        self.head.move_to(pts[-1])


# ================================================================== readout
class Readout(VGroup):
    """A number that follows fn(). Monospace so digits never jitter."""

    def __init__(self, fn, fmt="{:.4f}", size=34, color=None, prefix=""):
        super().__init__()
        self.fn, self.fmt, self.size = fn, fmt, size
        self.color, self.prefix = color or INK, prefix
        self._s = None
        self._mob = None
        self._refresh()
        self.add_updater(lambda m: m._refresh())

    def _make(self):
        return Text(self.prefix + self.fmt.format(self.fn()), font=MONO,
                    font_size=self.size, color=self.color)

    def _refresh(self):
        s = self.prefix + self.fmt.format(self.fn())
        if s == self._s:
            return
        new = self._make()
        if self.submobjects:
            cur = self.submobjects[0]
            new.move_to(cur.get_left(), aligned_edge=LEFT)
            op = cur.get_fill_opacity()
            cur.become(new)
            cur.set_opacity(op)
            for extra in self.submobjects[1:]:
                self.remove(extra)
            new = cur
        else:
            self.add(new)
        self._mob = new
        self._s = s

    def recolor(self, color):
        self.color = color
        self._s = None
        self._refresh()


# ============================================================ small helpers
def chip(text, color=None, size=22, fill=True, pad_x=0.32, pad_y=0.16):
    color = color or ACCENT
    t = T(text, size, BG if fill else color, weight=BOLD)
    h = t.height + 2 * pad_y
    r = RoundedRectangle(corner_radius=h / 2.0, width=t.width + 2 * pad_x, height=h,
                         fill_color=color, fill_opacity=1 if fill else 0,
                         stroke_color=color, stroke_width=2)
    t.move_to(r)
    return VGroup(r, t)


def ladder(active, total=5, width=1.15, broken=None):
    """Progress track along the bottom. active = 1..total, or total + 1 for all done.
    broken = rung number to show in red."""
    segs = VGroup()
    for i in range(1, total + 1):
        col = C_GREEN if i < active else (ACCENT if i == active else LINE_C)
        if broken is not None and i == broken:
            col = C_RED
        segs.add(RoundedRectangle(corner_radius=0.07, width=width, height=0.14,
                                  fill_color=col, fill_opacity=1, stroke_width=0))
    segs.arrange(RIGHT, buff=0.14)
    segs.move_to(DOWN * (FH / 2 - 0.42))
    return segs


def chrome(title, rung=None, total=5, tag=None):
    """Top-left header: small rung tag and a bold title."""
    tag_txt = tag or ("RUNG %d OF %d" % (rung, total) if rung else CHANNEL_NAME)
    tag = T(tag_txt, 18, ACCENT, font=MONO, weight=BOLD)
    ttl = T(title, 40, INK, weight=BOLD)
    g = VGroup(tag, ttl).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    g.to_corner(UL, buff=0.5)
    return g


def wordmark(size=22):
    dot = Dot(radius=0.07, color=ACCENT)
    txt = T(CHANNEL_NAME, size, INK, weight=BOLD)
    return VGroup(dot, txt).arrange(RIGHT, buff=0.16)


# ================================================================ net diagram
class NetDiagram(VGroup):
    """Layered network: layers = [2, 4, 1]. Edge colour = weight sign."""

    def __init__(self, layers=(2, 4, 1), width=5.4, height=3.6, node_r=0.27,
                 weights=None):
        super().__init__()
        self.layers = list(layers)
        xs = np.linspace(-width / 2.0, width / 2.0, len(layers))
        self.nodes = []
        for li, n in enumerate(layers):
            ys = np.linspace(height / 2.0, -height / 2.0, n) if n > 1 else [0.0]
            col = [C_VIOLET, ACCENT, C_AMBER][min(li, 2)] if li < len(layers) - 1 else C_AMBER
            if li == 0:
                col = INK
            layer = VGroup(*[
                Circle(radius=node_r, stroke_color=col, stroke_width=4,
                       fill_color=PANEL, fill_opacity=1).move_to([xs[li], y, 0])
                for y in ys])
            self.nodes.append(layer)
        self.edges = []
        edge_group = VGroup()
        for li in range(len(layers) - 1):
            W = None if weights is None else weights[li]
            wmax = 1.0 if W is None else float(np.max(np.abs(W))) + 1e-9
            layer_edges = []
            for a in range(layers[li]):
                for b in range(layers[li + 1]):
                    w = 0.0 if W is None else float(W[a, b])
                    col = C_CYAN if w >= 0 else C_RED
                    sw = 1.2 + 3.2 * abs(w) / wmax
                    e = Line(self.nodes[li][a].get_center(), self.nodes[li + 1][b].get_center(),
                             stroke_color=col, stroke_width=sw, stroke_opacity=0.55)
                    e.set_z_index(-1)
                    layer_edges.append(e)
                    edge_group.add(e)
            self.edges.append(layer_edges)
        self.edge_group = edge_group
        self.add(edge_group, *self.nodes)

    def flash(self, color, forward=True, time_width=0.7):
        """Pulse of light travelling along every edge, layer by layer."""
        order = range(len(self.edges)) if forward else range(len(self.edges) - 1, -1, -1)
        anims = []
        for li in order:
            group = []
            for e in self.edges[li]:
                ln = Line(e.get_start(), e.get_end()) if forward else Line(e.get_end(), e.get_start())
                ln.set_stroke(color, 6)
                group.append(ShowPassingFlash(ln, time_width=time_width))
            anims.append(AnimationGroup(*group))
        return Succession(*anims)
