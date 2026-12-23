"""Browser related components: BrowserWindow, URLComponent, CacheVault, GoogleLikePage."""

from __future__ import annotations

from manim import (
    DOWN, LEFT, RIGHT, UP, Circle, Dot, Line, Rectangle, RoundedRectangle, VGroup,
)

import theme as T
from components.core import fit_width, mono, panel, text


class BrowserWindow(VGroup):
    """A clean, original browser chrome.

    Attributes: frame, top_bar, dots, address_bar, url_text, lock, content, cursor
    """

    def __init__(self, url: str = "", width: float = 11.0, height: float = 6.4, accent=T.CYAN, **kw):
        super().__init__(**kw)
        self.w, self.h = width, height
        self.frame = panel(width, height, color=accent, fill=T.BG_PANEL, radius=0.25, stroke=2.5)
        bar_h = 0.75
        self.top_bar = RoundedRectangle(
            corner_radius=0.25, width=width, height=bar_h, stroke_width=0,
            fill_color=T.BG_PANEL_2, fill_opacity=1,
        ).align_to(self.frame, UP)
        # square off the bottom corners of the bar
        bar_fix = Rectangle(width=width, height=bar_h / 2, stroke_width=0, fill_color=T.BG_PANEL_2,
                            fill_opacity=1).align_to(self.top_bar, DOWN)
        self.dots = VGroup(*[Dot(radius=0.07, color=c) for c in (T.RED, T.AMBER, T.GREEN)])
        self.dots.arrange(RIGHT, buff=0.14).move_to(self.top_bar).align_to(self.frame, LEFT).shift(RIGHT * 0.35)
        self.address_bar = RoundedRectangle(
            corner_radius=0.22, width=width * 0.72, height=0.46, stroke_color=T.DIM, stroke_width=1.5,
            fill_color=T.BG, fill_opacity=1,
        ).move_to(self.top_bar).shift(RIGHT * 0.25)
        self.lock = VGroup()  # filled once the connection is secure
        self.url_text = mono(url or ".", T.SMALL, color=T.WHITE)
        self._place_url(self.url_text)
        if not url:
            self.url_text.set_opacity(0)
        self.content = Rectangle(width=width - 0.2, height=height - bar_h - 0.2, stroke_width=0,
                                 fill_opacity=0).next_to(self.top_bar, DOWN, buff=0.1)
        self.cursor = Rectangle(width=0.03, height=0.3, stroke_width=0, fill_color=T.CYAN, fill_opacity=1)
        self.cursor.next_to(self.url_text, RIGHT, buff=0.04)
        # content is invisible but part of the group, so it moves and scales with the window
        self.add(self.frame, self.top_bar, bar_fix, self.dots, self.address_bar, self.url_text, self.content)

    def _place_url(self, mob):
        mob.move_to(self.address_bar).align_to(self.address_bar, LEFT).shift(RIGHT * 0.3)
        fit_width(mob, self.address_bar.width - 0.5)

    def make_url(self, s: str, color=T.WHITE):
        """A url Text already positioned inside the address bar (for Transform)."""
        m = mono(s, T.SMALL, color=color)
        self._place_url(m)
        return m

    def content_center(self):
        return self.content.get_center()


class URLComponent(VGroup):
    """One coloured piece of a URL with a caption underneath."""

    def __init__(self, part: str, caption: str, color, size: float = T.HEADING, **kw):
        super().__init__(**kw)
        self.part = mono(part, size, color=color)
        self.underline = Line(LEFT, RIGHT, stroke_color=color, stroke_width=3).set_width(self.part.width)
        self.underline.next_to(self.part, DOWN, buff=0.12)
        self.caption = text(caption, T.SMALL, color=T.MUTED).next_to(self.underline, DOWN, buff=0.15)
        self.add(self.part, self.underline, self.caption)


class CacheVault(VGroup):
    """A small memory vault with labelled drawers."""

    def __init__(self, drawers=("Open connections", "DNS answers", "Saved files"), color=T.CYAN,
                 width: float = 4.6, title: str = "CACHE", **kw):
        super().__init__(**kw)
        self.drawers = VGroup()
        for d in drawers:
            box = panel(width - 0.4, 0.55, color=T.DIM, fill=T.BG, radius=0.08, stroke=1.5)
            lbl = text(d, T.SMALL, color=T.MUTED)
            fit_width(lbl, width - 2.2)
            lbl.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.2)
            led = Dot(radius=0.06, color=T.DIM).move_to(box).align_to(box, RIGHT).shift(LEFT * 0.22)
            self.drawers.add(VGroup(box, lbl, led))
        self.drawers.arrange(DOWN, buff=0.15)
        self.title = text(title, T.LABEL, color=color, weight="BOLD")
        inner = VGroup(self.title, self.drawers).arrange(DOWN, buff=0.25)
        self.shell = panel(width, inner.height + 0.6, color=color, radius=0.22, stroke=2.5)
        inner.move_to(self.shell)
        self.add(self.shell, inner)

    def led(self, i):
        return self.drawers[i][2]


class GoogleLikePage(VGroup):
    """An original, simplified search homepage. No real logo or assets are used."""

    def __init__(self, width: float = 10.0, **kw):
        super().__init__(**kw)
        letters = [("S", T.BLUE), ("e", T.RED), ("a", T.AMBER), ("r", T.BLUE), ("c", T.GREEN), ("h", T.RED)]
        self.wordmark = VGroup(*[text(c, 72, color=col, weight="BOLD") for c, col in letters])
        self.wordmark.arrange(RIGHT, buff=0.04, aligned_edge=DOWN)
        self.search_box = RoundedRectangle(corner_radius=0.32, width=width * 0.62, height=0.64,
                                           stroke_color=T.MUTED, stroke_width=2, fill_color=T.BG_PANEL_2,
                                           fill_opacity=1)
        self.search_box.next_to(self.wordmark, DOWN, buff=0.5)
        glass = VGroup(Circle(radius=0.1, stroke_color=T.MUTED, stroke_width=2.5),
                       Line([0.07, -0.07, 0], [0.18, -0.18, 0], stroke_color=T.MUTED, stroke_width=2.5))
        glass.move_to(self.search_box).align_to(self.search_box, LEFT).shift(RIGHT * 0.3)
        self.caret = Rectangle(width=0.025, height=0.3, stroke_width=0, fill_color=T.CYAN, fill_opacity=1)
        self.caret.next_to(glass, RIGHT, buff=0.25)
        self.buttons = VGroup(*[
            VGroup(panel(2.1, 0.5, color=T.DIM, fill=T.BG_PANEL_2, radius=0.08, stroke=1),
                   text(s, T.TINY + 2, color=T.WHITE))
            for s in ("Search", "Feeling curious")
        ])
        for b in self.buttons:
            b[1].move_to(b[0])
        self.buttons.arrange(RIGHT, buff=0.3).next_to(self.search_box, DOWN, buff=0.4)
        self.search_glass = glass
        self.add(self.wordmark, self.search_box, glass, self.caret, self.buttons)
