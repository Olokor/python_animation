"""Chapter 10 — The Big Reveal."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.browser import BrowserWindow, GoogleLikePage
from components.core import fit_width, glow_dot, label_box, mono, panel, text
from components.diagrams import Logo
from scenes.base import CodeArtistScene

RECAP = [
    ("URL", T.CYAN), ("DNS", T.PURPLE), ("IP ADDRESS", T.PURPLE), ("ROUTERS", T.BLUE),
    ("SECURE CONNECTION", T.GREEN), ("HTTP REQUEST", T.AMBER), ("SERVER PROCESSING", T.AMBER),
    ("HTTP RESPONSE", T.GREEN), ("BROWSER RENDERING", T.CYAN), ("WEBPAGE", T.WHITE),
]

LAYERS = ["Rendering engines", "Software protocols", "Servers", "Cryptography", "Naming systems",
          "Distributed networks"]
LAYER_COLORS = [T.CYAN, T.AMBER, T.AMBER, T.GREEN, T.PURPLE, T.BLUE]


class FinalRecap(CodeArtistScene):
    chapter_number = 10
    chapter_title = "The big reveal"

    def construct(self):
        browser = BrowserWindow(url="https://www.google.com")
        page = GoogleLikePage(width=10).move_to(browser.content_center())
        self.add(browser, page)

        # ── Type it again, then replay the journey at full speed ────────
        chips = VGroup()
        for i, (lbl, c) in enumerate(RECAP):
            t = text(lbl, T.TINY + 2, color=T.WHITE, weight="BOLD")
            box = panel(2.3, 0.62, color=c, radius=0.12, stroke=2)
            fit_width(t, 2.05)
            t.move_to(box)
            chips.add(VGroup(box, t))
        row1 = VGroup(*chips[:5]).arrange(RIGHT, buff=0.32)
        row2 = VGroup(*chips[5:]).arrange(RIGHT, buff=0.32)
        rows = VGroup(row1, row2).arrange(DOWN, buff=0.9).move_to(DOWN * 0.9)
        links = VGroup()
        for i in range(len(chips) - 1):
            a, b = chips[i], chips[i + 1]
            if i == 4:
                path = VMobject().set_points_as_corners([a.get_bottom(), a.get_bottom() + DOWN * 0.45,
                                                         b.get_top() + UP * 0.45, b.get_top()])
                links.add(path.set_stroke(T.DIM, 2))
            else:
                links.add(Line(a.get_right(), b.get_left(), stroke_color=T.DIM, stroke_width=2))
        with self.vo(N.RECAP[0]):
            self.play(self.show_tag(), run_time=0.4)
            self.at("type")
            short = browser.make_url("google.com")
            self.play(FadeOut(page, shift=DOWN * 0.2), browser.url_text.animate.set_opacity(0), run_time=0.6)
            self.play(AddTextLetterByLetter(short, time_per_char=0.06), run_time=0.7)
            self.play(Indicate(short, color=T.CYAN, scale_factor=1.1), run_time=0.5)
            self.at("run")
            self.play(VGroup(browser, short).animate.scale(0.36).to_edge(UP, buff=0.75), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(c, scale=0.9) for c in chips], lag_ratio=0.06), Create(links), run_time=1.0)
            racer = glow_dot(T.CYAN, 0.1).move_to(chips[0])
            self.add(racer)
            for i, c in enumerate(chips):
                self.play(racer.animate.move_to(c.get_center()), c[0].animate.set_fill(RECAP[i][1], opacity=0.25),
                          run_time=0.42, rate_func=rate_functions.ease_in_out_sine)
            self.play(Flash(chips[-1], color=T.WHITE, flash_radius=1.3), FadeOut(racer), run_time=0.5)

        # ── Everything hiding under a simple surface ────────────────────
        surface = VGroup(browser, short)
        stack = VGroup()
        for i, (name, c) in enumerate(zip(LAYERS, LAYER_COLORS)):
            w = 4.0 + i * 1.3
            bar = panel(w, 0.5, color=c, radius=0.1, stroke=1.6, fill_opacity=0.5)
            lbl = text(name, T.SMALL, color=c, weight="BOLD").move_to(bar)
            fit_width(lbl, w - 0.4)
            stack.add(VGroup(bar, lbl))
        stack.arrange(DOWN, buff=0.12)
        waterline = DashedLine(LEFT * 6.8, RIGHT * 6.8, stroke_color=T.CYAN, stroke_width=1.5, dash_length=0.18)
        with self.vo(N.RECAP[1]):
            self.play(FadeOut(VGroup(chips, links)), surface.animate.move_to(UP * 2.45), run_time=1.0)
            waterline.next_to(surface, DOWN, buff=0.25)
            stack.next_to(waterline, DOWN, buff=0.3)
            self.play(Create(waterline), run_time=0.6)
            for layer in stack:
                self.play(FadeIn(layer, shift=UP * 0.3), run_time=0.45)

        # ── Milliseconds ────────────────────────────────────────────────
        ms = text("all in milliseconds", T.HEADING, color=T.WHITE, weight="BOLD")
        with self.vo(N.RECAP[2]):
            self.play(LaggedStart(*[Indicate(l, color=LAYER_COLORS[i], scale_factor=1.04) for i, l in enumerate(stack)],
                                  lag_ratio=0.12), run_time=1.6)
            self.play(stack.animate.set_opacity(0.35), run_time=0.6)
            ms.move_to(stack)
            self.play(FadeIn(ms, scale=1.15), run_time=0.8)
            self.wait(2.0)
            self.play(FadeOut(ms), stack.animate.set_opacity(1), run_time=0.7)

        # ── Logo ────────────────────────────────────────────────────────
        logo = Logo(scale=0.95).move_to(UP * 0.4)
        sub = label_box("SUBSCRIBE", color=T.CYAN, size=T.LABEL, pad=0.28).next_to(logo, DOWN, buff=0.6)
        with self.vo(N.RECAP[3]):
            self.play(FadeOut(VGroup(surface, waterline, stack), shift=UP * 0.3), FadeOut(self.tag), run_time=0.9)
            self.at("logo")
            self.sfx("pulse")
            self.play(FadeIn(logo.lbrack, shift=RIGHT * 0.6), FadeIn(logo.rbrack, shift=LEFT * 0.6), run_time=0.7)
            self.play(Write(logo.top), Write(logo.main), run_time=1.2)
            self.play(GrowFromCenter(logo.underline), FadeIn(logo.tagline, shift=UP * 0.1), run_time=0.8)
            self.play(FadeIn(sub, scale=0.8), run_time=0.6)
            self.play(Indicate(sub, color=T.CYAN, scale_factor=1.08), run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(VGroup(logo, sub)), run_time=1.2)
