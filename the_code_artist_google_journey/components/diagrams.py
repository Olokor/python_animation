"""Diagram components: CodePanel, Timeline, Certificate, ResponsePackage, ChapterTag, Logo."""

from __future__ import annotations

from manim import (
    DOWN, LEFT, RIGHT, UP, Circle, Dot, Line, Rectangle, RoundedRectangle, SurroundingRectangle,
    VGroup,
)

import theme as T
from components.core import check_mark, fit_width, glow, mono, panel, text


class CodePanel(VGroup):
    """Monospaced code in an editor style panel.

    `lines` is a list of lines; each line is either a plain string or a list of
    (segment, colour) tuples for syntax colouring. Built from Text rather than
    manim.Code so every line and token can be animated and highlighted
    individually, and so it behaves identically across Manim releases.

    Attributes: lines (VGroup of line VGroups), segments[i][j], body, header
    """

    def __init__(self, lines, title: str = "", size: float = T.LABEL, color=T.AMBER,
                 min_width: float = 0, line_buff: float = 0.2, **kw):
        super().__init__(**kw)
        self.lines = VGroup()
        self.segments = []
        char_w = mono("M", size).width
        for ln in lines:
            segs = [(ln, T.WHITE)] if isinstance(ln, str) else list(ln)
            # Text drops leading spaces, so indentation is rebuilt as an offset
            first, c0 = segs[0]
            indent = len(first) - len(first.lstrip(" "))
            segs[0] = (first.lstrip(" "), c0)
            # One Text per line keeps a true baseline and real spacing; segments
            # are then carved out by glyph index (Text has no glyphs for spaces).
            full = "".join(s for s, _ in segs)
            if not full.strip():  # blank line: keep its height, draw nothing
                spacer = mono("M", size).set_opacity(0)
                parts = VGroup(VGroup(spacer))
                parts.indent = 0
                self.lines.add(parts)
                self.segments.append(parts)
                continue
            line_mob = mono(full, size, color=T.WHITE)
            parts = VGroup()
            k = 0
            for s, c in segs:
                n = len(s.replace(" ", ""))
                glyphs = VGroup(*line_mob.submobjects[k:k + n])
                glyphs.set_color(c)
                parts.add(glyphs)
                k += n
            parts.indent = indent
            self.lines.add(parts)
            self.segments.append(parts)
        self.lines.arrange(DOWN, aligned_edge=LEFT, buff=line_buff)
        for ln in self.lines:
            ln.shift(RIGHT * ln.indent * char_w)
        w = max(self.lines.width + 0.8, min_width)
        header_h = 0.45 if title else 0.0
        self.body = panel(w, self.lines.height + 0.6 + header_h, color=color, radius=0.16, stroke=2)
        self.lines.move_to(self.body).align_to(self.body, LEFT).shift(RIGHT * 0.4)
        if title:
            self.lines.shift(DOWN * header_h / 2)
        self.add(self.body)
        self.header = VGroup()
        if title:
            dots = VGroup(*[Dot(radius=0.05, color=c) for c in (T.RED, T.AMBER, T.GREEN)]).arrange(RIGHT, buff=0.1)
            ttl = text(title, T.TINY, color=T.MUTED)
            self.header = VGroup(dots, ttl).arrange(RIGHT, buff=0.3)
            self.header.align_to(self.body, UP + LEFT).shift(DOWN * 0.18 + RIGHT * 0.3)
            self.add(self.header)
        self.add(self.lines)
        # text always draws above the panel, whatever order animations add things in
        self.lines.set_z_index(2)
        self.header.set_z_index(2)

    def highlight(self, i: int, j: int | None = None, color=T.AMBER, buff: float = 0.08):
        target = self.lines[i] if j is None else self.segments[i][j]
        return SurroundingRectangle(target, color=color, buff=buff, corner_radius=0.06, stroke_width=2.5)


class Timeline(VGroup):
    """Horizontal journey: nodes with labels joined by a track."""

    def __init__(self, labels, colors=None, width: float = 12.5, node_r: float = 0.16, size: float = T.TINY + 2, **kw):
        super().__init__(**kw)
        n = len(labels)
        colors = colors or [T.CYAN] * n
        xs = [-width / 2 + width * i / (n - 1) for i in range(n)]
        self.track = Line([xs[0], 0, 0], [xs[-1], 0, 0], stroke_color=T.DIM, stroke_width=3)
        self.nodes = VGroup(*[
            Circle(radius=node_r, stroke_color=c, stroke_width=3, fill_color=T.BG, fill_opacity=1).move_to([x, 0, 0])
            for x, c in zip(xs, colors)
        ])
        self.labels = VGroup()
        for i, (lbl, node, c) in enumerate(zip(labels, self.nodes, colors)):
            t = text(lbl, size, color=c, weight="BOLD")
            fit_width(t, width / (n - 1) * 0.92)
            t.next_to(node, UP if i % 2 == 0 else DOWN, buff=0.25)
            self.labels.add(t)
        self.add(self.track, self.nodes, self.labels)

    def points(self):
        return [n.get_center() for n in self.nodes]


class Certificate(VGroup):
    """A stylised TLS certificate with three highlightable fields."""

    def __init__(self, domain: str = "*.google.com", issuer: str = "A trusted certificate authority",
                 validity: str = "Valid: 2026-10-01 to 2026-12-24", color=T.GREEN, **kw):
        super().__init__(**kw)
        self.title = text("DIGITAL CERTIFICATE", T.LABEL, color=color, weight="BOLD")
        self.f_domain = VGroup(text("Issued to", T.TINY, color=T.MUTED), mono(domain, T.SMALL, color=T.WHITE))
        self.f_issuer = VGroup(text("Issued by", T.TINY, color=T.MUTED), text(issuer, T.SMALL, color=T.WHITE))
        self.f_valid = VGroup(text("Validity", T.TINY, color=T.MUTED), mono(validity, T.TINY + 2, color=T.WHITE))
        for f in (self.f_domain, self.f_issuer, self.f_valid):
            f.arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        self.fields = VGroup(self.f_domain, self.f_issuer, self.f_valid).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        seal = VGroup(Circle(radius=0.38, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.12),
                      check_mark(color, 0.8))
        self.seal = seal
        inner = VGroup(self.title, self.fields).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        self.card = panel(inner.width + 1.9, inner.height + 0.7, color=color, radius=0.18, stroke=2.5)
        inner.move_to(self.card).align_to(self.card, LEFT).shift(RIGHT * 0.4)
        seal.move_to(self.card).align_to(self.card, RIGHT).shift(LEFT * 0.4 + DOWN * 0.4)
        self.add(self.card, inner, seal)


class ResponsePackage(VGroup):
    """The response bundle: a glowing crate holding HTML / CSS / JS / IMG layers."""

    LAYERS = (("HTML", T.AMBER), ("CSS", T.CYAN), ("JS", T.PURPLE), ("IMG", T.GREEN))

    def __init__(self, width: float = 2.6, **kw):
        super().__init__(**kw)
        self.crate = panel(width, width * 0.8, color=T.GREEN, radius=0.2, stroke=3)
        self.layers = VGroup()
        for name, c in self.LAYERS:
            tile = panel(width * 0.36, width * 0.22, color=c, fill=T.BG_PANEL_2, radius=0.06, stroke=2)
            lbl = text(name, T.TINY, color=c, weight="BOLD").move_to(tile)
            fit_width(lbl, tile.width - 0.1)
            self.layers.add(VGroup(tile, lbl))
        self.layers.arrange_in_grid(2, 2, buff=0.15).move_to(self.crate)
        self.halo = glow(self.crate, T.GREEN, layers=4, max_width=22, opacity=0.2)
        self.add(self.halo, self.crate, self.layers)


class ChapterTag(VGroup):
    """Small persistent chapter marker for the top-left corner."""

    def __init__(self, number: int, title: str, **kw):
        super().__init__(**kw)
        c = T.CHAPTER_COLORS.get(number, T.CYAN)
        num = text(f"{number:02d}", T.SMALL, color=c, weight="BOLD")
        bar = Line(UP * 0.16, DOWN * 0.16, stroke_color=c, stroke_width=3)
        ttl = text(title.upper(), T.TINY, color=T.MUTED)
        self.add(VGroup(num, bar, ttl).arrange(RIGHT, buff=0.18))


class Logo(VGroup):
    """THE CODE ARTIST wordmark with bracket motif. Original design."""

    def __init__(self, scale: float = 1.0, **kw):
        super().__init__(**kw)
        self.lbrack = text("<", 110, color=T.CYAN, weight="BOLD")
        self.rbrack = text("/>", 110, color=T.PURPLE, weight="BOLD")
        self.top = text("THE", T.LABEL, color=T.MUTED, weight="BOLD")
        self.main = text("CODE ARTIST", 76, color=T.WHITE, weight="BOLD")
        words = VGroup(self.top, self.main).arrange(DOWN, buff=0.12)
        self.mark = VGroup(self.lbrack, words, self.rbrack).arrange(RIGHT, buff=0.35)
        self.underline = Line(LEFT, RIGHT, stroke_color=T.CYAN, stroke_width=4).set_width(self.main.width)
        self.underline.next_to(self.main, DOWN, buff=0.18)
        self.tagline = text("The technology behind the world around us", T.SMALL + 2, color=T.MUTED)
        self.tagline.next_to(self.underline, DOWN, buff=0.4)
        self.add(self.mark, self.underline, self.tagline)
        self.scale(scale)


def vertical_flow(labels, colors, box_w: float = 5.0, box_h: float = 0.75, buff: float = 0.42, size: float = T.SMALL + 2):
    """Stacked boxes joined by arrows. Returns (boxes, arrows)."""
    from manim import Arrow
    boxes = VGroup()
    for lbl, c in zip(labels, colors):
        b = panel(box_w, box_h, color=c, radius=0.12, stroke=2)
        t = text(lbl, size, color=T.WHITE, weight="BOLD")
        fit_width(t, box_w - 0.4)
        t.move_to(b)
        boxes.add(VGroup(b, t))
    boxes.arrange(DOWN, buff=buff)
    arrows = VGroup(*[
        Arrow(boxes[i].get_bottom(), boxes[i + 1].get_top(), buff=0.05, stroke_width=3,
              color=T.MUTED, max_tip_length_to_length_ratio=0.3)
        for i in range(len(boxes) - 1)
    ])
    return boxes, arrows
