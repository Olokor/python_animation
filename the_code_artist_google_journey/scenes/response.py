"""Chapter 8 — The Response Returns."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.browser import BrowserWindow
from components.core import fit_width, glow_dot, label_box, mono, panel, text
from components.diagrams import CodePanel, ResponsePackage
from components.handoff import html_panel
from components.network import Router
from components.servers import ServerRack
from scenes.base import CodeArtistScene, typing

G, A, P, W, M, R = T.GREEN, T.AMBER, T.PURPLE, T.WHITE, T.MUTED, T.RED

RESPONSE_LINES = [
    [("HTTP/1.1", M), (" ", W), ("200 OK", G)],
    [("Content-Type:", P), (" text/html", W)],
    [("Cache-Control:", P), (" private, max-age=0", W)],
    [(" ", W)],
    [("<!doctype html>", A)],
    [("<html> ... the page ... </html>", A)],
]

CODES = [("200", "OK", G), ("301", "Moved permanently", A), ("302", "Moved temporarily", A),
         ("404", "Not found", R), ("500", "Server error", R)]

RESOURCES = [  # name, colour, start, length, cached
    ("index.html", A, 0.00, 0.30, False),
    ("styles.css", T.CYAN, 0.28, 0.22, False),
    ("app.js", P, 0.30, 0.36, False),
    ("logo.png", G, 0.34, 0.20, True),
    ("font.woff2", T.BLUE, 0.36, 0.26, True),
]


class HTTPResponse(CodeArtistScene):
    chapter_number = 8
    chapter_title = "The response returns"

    def construct(self):
        pkg = ResponsePackage(width=2.6).set_z_index(3)  # stays above the browser it lands in
        self.add(pkg)

        server = ServerRack(units=5, color=T.AMBER, width=1.1, label="SERVER").move_to([5.6, 0.2, 0])
        server.label.set_color(T.AMBER)
        browser = BrowserWindow(url="https://www.google.com", width=4.4, height=2.9).move_to([-4.5, 0.2, 0])
        hops = [Router(color=T.BLUE, radius=0.25).move_to(p) for p in ([2.6, 1.3, 0], [0.4, -0.9, 0], [-1.6, 0.9, 0])]
        path_pts = [server.shell.get_left(), *[h.center_point for h in hops], browser.frame.get_right()]
        path = VGroup(*[DashedLine(a, b, stroke_color=T.DIM, dash_length=0.12) for a, b in zip(path_pts, path_pts[1:])])

        code = CodePanel(RESPONSE_LINES, title="response  ·  illustrative", size=T.LABEL, min_width=7.0, line_buff=0.2)
        code.move_to([2.4, 1.15, 0])

        # ── Status code ─────────────────────────────────────────────────
        with self.vo(N.RESPONSE[0]):
            self.play(pkg.animate.scale(0.45).move_to(server.get_center()), FadeIn(server), self.show_tag(), run_time=1.0)
            self.play(FadeIn(browser), Create(path, lag_ratio=0.3), *[GrowFromCenter(h) for h in hops], run_time=1.0)
            self.play(self.travel(pkg, path_pts, run_time=2.4, smooth=False))
            self.play(FadeOut(VGroup(server, path, *hops)), pkg.animate.scale(0.8).move_to(browser.content_center()),
                      run_time=0.8)
            self.at("status")
            self.play(FadeIn(code.body), FadeIn(code.header), typing(code.lines[0], run_time=0.7))
            big = text("200 OK", 64, color=G, weight="BOLD").next_to(code.body, DOWN, buff=0.5)
            self.play(TransformFromCopy(code.segments[0][2], big), Create(code.highlight(0, 2, color=G)), run_time=0.9)
            self.play(Flash(big, color=G, flash_radius=1.4, num_lines=16), run_time=0.7)

        # ── Other status codes ──────────────────────────────────────────
        chips = VGroup()
        for num, meaning, c in CODES:
            n = mono(num, T.BODY, color=c)
            mt = text(meaning, T.TINY + 2, color=T.MUTED)
            fit_width(mt, 1.9)
            inner = VGroup(n, mt).arrange(DOWN, buff=0.1)
            box = panel(2.15, inner.height + 0.35, color=c, radius=0.12, stroke=2)
            inner.move_to(box)
            chips.add(VGroup(box, inner))
        chips.arrange(RIGHT, buff=0.2).move_to([0.6, -2.4, 0])
        fit_width(chips, 12.6)
        redirect = mono("google.com  ->  www.google.com", T.SMALL, color=A).next_to(chips, UP, buff=0.3)
        with self.vo(N.RESPONSE[1]):
            hl0 = [m for m in self.mobjects if isinstance(m, SurroundingRectangle)]
            self.play(FadeOut(big), *[FadeOut(h) for h in hl0], run_time=0.4)
            self.at("codes")
            self.play(LaggedStart(*[FadeIn(cp, shift=UP * 0.2) for cp in chips], lag_ratio=0.15), run_time=1.2)
            self.play(Indicate(chips[1], color=A, scale_factor=1.08), FadeIn(redirect, shift=UP * 0.1), run_time=1.0)
            self.wait(1.2)
            self.play(FadeOut(redirect), Indicate(chips[2], color=A), run_time=0.8)
            self.play(Indicate(chips[3], color=R), run_time=0.7)
            self.play(Indicate(chips[4], color=R), run_time=0.7)

        # ── Headers and body ────────────────────────────────────────────
        with self.vo(N.RESPONSE[2]):
            self.play(FadeOut(chips), run_time=0.4)
            self.at("headers")
            self.play(typing(code.lines[1], run_time=0.8), typing(code.lines[2], run_time=0.8))
            hb = code.highlight(1, 0, color=P)
            self.play(Create(hb), run_time=0.5)
            self.at("body")
            self.play(FadeOut(hb), typing(code.lines[4], run_time=0.5))
            self.play(typing(code.lines[5], run_time=0.8))
            self.play(Create(code.highlight(4, color=A, buff=0.06)), run_time=0.4)

        # ── The package opens; more requests follow (waterfall) ─────────
        chart_x0, chart_w = -0.3, 5.8
        rows = VGroup()
        bars = VGroup()
        for i, (name, c, start, length, cached) in enumerate(RESOURCES):
            y = 1.5 - i * 0.72
            lbl = mono(name, T.SMALL, color=c).move_to([chart_x0 - 0.2, y, 0], aligned_edge=RIGHT)
            bar = RoundedRectangle(corner_radius=0.05, width=chart_w * length, height=0.32, stroke_width=0,
                                   fill_color=c, fill_opacity=0.85)
            bar.move_to([chart_x0 + chart_w * start, y, 0], aligned_edge=LEFT)
            rows.add(lbl)
            bars.add(bar)
        axis = Line([chart_x0, -2.2, 0], [chart_x0 + chart_w, -2.2, 0], stroke_color=T.DIM, stroke_width=2)
        axis_lbl = text("time", T.TINY + 2, color=T.MUTED).next_to(axis, DOWN, buff=0.1).align_to(axis, RIGHT)
        title = text("ONE PAGE, MANY REQUESTS", T.SMALL, color=T.MUTED, weight="BOLD").next_to(rows[0], UP, buff=0.45)
        title.align_to(rows, LEFT)
        cached_tags = VGroup(*[label_box("from cache", color=T.GREEN, size=T.TINY).next_to(bars[i], RIGHT, buff=0.15)
                               for i, r in enumerate(RESOURCES) if r[4]])
        with self.vo(N.RESPONSE[3]):
            self.play(*[FadeOut(m) for m in self.others(self.tag, browser, pkg)],
                      run_time=0.6)
            self.at("open")
            layers = pkg.layers
            self.remove(pkg)
            self.add(pkg.halo, pkg.crate, *layers)
            self.play(FadeOut(pkg.crate), FadeOut(pkg.halo),
                      *[l.animate.scale(1.5).move_to(rows[i].get_left() + LEFT * 1.0) for i, l in enumerate(layers)],
                      run_time=1.0)
            self.play(*[FadeOut(l, shift=RIGHT * 0.5) for l in layers[1:]], FadeIn(rows, shift=RIGHT * 0.3),
                      FadeIn(title), Create(axis), FadeIn(axis_lbl),
                      layers[0].animate.next_to(browser, DOWN, buff=0.35), run_time=0.9)
            self.play(GrowFromEdge(bars[0], LEFT), run_time=0.7)
            self.at("waterfall")
            self.play(LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars[1:3]], lag_ratio=0.2), run_time=1.0)
            self.at("cached")
            for i in (3, 4):
                bars[i].stretch_to_fit_width(0.18, about_edge=LEFT)
            self.play(LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars[3:]], lag_ratio=0.2),
                      FadeIn(cached_tags, shift=LEFT * 0.1), run_time=0.9)

        # Hand off: the HTML layer becomes chapter 9's document
        html = html_panel()
        rest = self.others(layers[0])
        self.play(*[FadeOut(m) for m in rest], ReplacementTransform(layers[0], html), run_time=1.3)
