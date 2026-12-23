"""Chapter 2 — Your Browser Starts Thinking."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.browser import BrowserWindow, CacheVault
from components.core import check_mark, fit_width, label_box, mono, padlock, panel, text
from components.handoff import hostname_hero
from scenes.base import CodeArtistScene

URL_PARTS = [
    ("https", "Protocol", T.CYAN, "scheme"),
    ("://", None, T.DIM, None),
    ("www.google.com", "Hostname", T.PURPLE, "host"),
    ("/search", "Path", T.AMBER, "path"),
    ("?q=technology", "Query parameter", T.AMBER, "query"),
]


class BrowserNavigation(CodeArtistScene):
    chapter_number = 2
    chapter_title = "Your browser starts thinking"

    def construct(self):
        browser = BrowserWindow(url="www.google.com")
        self.add(browser)
        # Opens exactly where chapter 1 ended: pushed into the address bar
        self.frame.save_state()
        self.frame.scale(0.3).move_to(browser.url_text)

        # ── Search phrase or address? ───────────────────────────────────
        q = text("What did you type?", T.HEADING, color=T.WHITE).move_to(browser.content_center() + UP * 1.3)
        opt_search = label_box("A search phrase", color=T.DIM, size=T.BODY, pad=0.3)
        opt_addr = label_box("An address", color=T.CYAN, size=T.BODY, pad=0.3)
        opts = VGroup(opt_search, opt_addr).arrange(RIGHT, buff=1.2).next_to(q, DOWN, buff=0.7)
        tick = check_mark(T.GREEN, 0.9).next_to(opt_addr, DOWN, buff=0.3)
        with self.vo(N.BROWSER[0]):
            self.play(self.frame.animate.restore(), self.show_tag(), run_time=2.0)
            self.play(Write(q), run_time=1.0)
            self.play(LaggedStart(FadeIn(opt_search, shift=UP * 0.2), FadeIn(opt_addr, shift=UP * 0.2),
                                  lag_ratio=0.4), run_time=1.2)
            self.at("decide")
            self.play(opt_search.animate.set_opacity(0.25), Indicate(opt_addr, color=T.CYAN),
                      Create(tick), run_time=1.0)

        # ── Anatomy of a URL ────────────────────────────────────────────
        full = "https://www.google.com/search?q=technology"
        joined = VGroup(*[mono(p, 34, color=T.WHITE) for p, *_ in URL_PARTS]).arrange(RIGHT, buff=0.04)
        fit_width(joined, 12.4)
        joined.to_edge(UP, buff=1.3)
        with self.vo(N.BROWSER[1]):
            new_url = browser.make_url(full)
            self.play(FadeOut(VGroup(q, opts, tick)), Transform(browser.url_text, new_url), run_time=1.0)
            self.at("split")
            flying = browser.url_text.copy()
            self.add(flying)
            self.play(flying.animate.scale_to_fit_width(joined.width).move_to(joined),
                      browser.animate.set_opacity(0.0), run_time=1.3)
            self.remove(browser, flying)
            self.add(joined)  # same string, same font: an invisible swap
            rows = {"scheme": 0, "host": 1, "path": 2, "query": 3}
            comps = VGroup()
            for (part, caption, color, mark), src in zip(URL_PARTS, joined):
                if mark is None:
                    self.play(src.animate.set_color(T.DIM), run_time=0.2)
                    continue
                self.at(mark)
                piece = src.copy()
                target_y = 1.2 - rows[mark] * 1.15
                cap = text(caption, T.LABEL, color=T.MUTED)
                self.play(piece.animate.scale(1.25).set_color(color).move_to([src.get_x(), target_y, 0]),
                          src.animate.set_color(color), run_time=0.8)
                ul = Line(piece.get_corner(DL), piece.get_corner(DR), stroke_color=color, stroke_width=3)
                ul.shift(DOWN * 0.1)
                cap.next_to(ul, DOWN, buff=0.12).align_to(ul, LEFT)
                if cap.get_right()[0] > 6.8:
                    cap.align_to(ul, RIGHT)
                self.play(Create(ul), FadeIn(cap, shift=DOWN * 0.1), run_time=0.5)
                comps.add(VGroup(piece, ul, cap))
            # gentle independent float
            self.play(*[c.animate.shift(UP * (0.08 if i % 2 else -0.08)) for i, c in enumerate(comps)],
                      run_time=1.2, rate_func=there_and_back)

        # ── HSTS: google.com goes straight to https ─────────────────────
        browser2 = BrowserWindow(url="google.com", width=9, height=4.2).move_to(DOWN * 0.3)
        upgraded = browser2.make_url("https://google.com", color=T.WHITE)
        upgraded[0:5].set_color(T.GREEN)
        lock = padlock(T.GREEN, 0.3).next_to(browser2.address_bar.get_left(), RIGHT, buff=0.12)
        badge = label_box("On the HSTS preload list:  HTTPS only", color=T.GREEN, size=T.SMALL + 2, pad=0.25)
        badge.move_to(browser2.content_center() + UP * 0.2)
        with self.vo(N.BROWSER[2]):
            self.play(FadeOut(comps, shift=DOWN * 0.3), FadeOut(joined, shift=UP * 0.3), run_time=0.8)
            self.play(FadeIn(browser2, scale=0.95), run_time=1.0)
            self.wait(1.0)
            self.play(Transform(browser2.url_text, upgraded.shift(RIGHT * 0.3)), FadeIn(lock, scale=0.5), run_time=1.0)
            self.play(FadeIn(badge, shift=UP * 0.2), run_time=0.8)

        # ── The memory vault: what does the browser already know? ───────
        vault = CacheVault().scale(1.1).to_edge(RIGHT, buff=0.6)
        with self.vo(N.BROWSER[3]):
            self.play(FadeOut(badge), VGroup(browser2, lock).animate.scale(0.68).to_edge(LEFT, buff=0.5),
                      run_time=1.2)
            self.at("vault")
            self.play(FadeIn(vault, shift=LEFT * 0.4), run_time=1.0)
            for i, mark in enumerate(["conn", "dns", "files"]):
                self.at(mark)
                beam = Line(browser2.frame.get_right(), vault.drawers[i].get_left(), stroke_color=T.CYAN,
                            stroke_width=2.5)
                self.play(ShowPassingFlash(beam.copy(), time_width=0.5),
                          vault.drawers[i][0].animate.set_stroke(T.CYAN),
                          vault.led(i).animate.set_color(T.AMBER), run_time=0.8)

        hits = VGroup(*[text("HIT", T.TINY, color=T.GREEN, weight="BOLD").next_to(vault.led(i), LEFT, buff=0.15)
                        for i in range(3)])
        misses = VGroup(*[text("MISS", T.TINY, color=T.RED, weight="BOLD").next_to(vault.led(i), LEFT, buff=0.15)
                          for i in range(3)])
        for i in range(3):
            vault.drawers[i][1].set_z_index(1)
        skip = text("Hits let the browser skip whole steps", T.LABEL, color=T.GREEN).next_to(vault, DOWN, buff=0.4)
        fit_width(skip, 6.2)
        with self.vo(N.BROWSER[4]):
            self.play(*[vault.led(i).animate.set_color(T.GREEN) for i in range(3)],
                      FadeIn(hits), FadeIn(skip, shift=UP * 0.1), run_time=0.9)
            self.wait(2.2)
            self.play(*[vault.led(i).animate.set_color(T.RED) for i in range(3)],
                      ReplacementTransform(hits, misses), FadeOut(skip), run_time=0.9)
            self.at("zoom")
            hero = hostname_hero()
            host = browser2.url_text[8:].copy()  # "google.com" without the scheme
            self.play(FadeOut(VGroup(vault, misses), shift=RIGHT * 0.5),
                      FadeOut(VGroup(browser2.frame, browser2.top_bar, browser2.address_bar, browser2.dots,
                                     browser2.submobjects[2], browser2.url_text, lock)),
                      ReplacementTransform(host, hero), run_time=1.6)
