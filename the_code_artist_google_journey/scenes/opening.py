"""Chapter 1 — The Journey Begins."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.browser import BrowserWindow
from components.core import fit_width, glow_dot, label_box, mono, panel, text
from components.diagrams import Timeline
from scenes.base import CodeArtistScene

STEPS = [
    ("discover", "Discover an address", T.PURPLE),
    ("communicate", "Cross the networks", T.BLUE),
    ("secure", "Secure the connection", T.GREEN),
    ("request", "Request the page", T.AMBER),
    ("receive", "Receive a response", T.GREEN),
    ("transform", "Build the webpage", T.CYAN),
]

JOURNEY = ["USER", "BROWSER", "DNS", "INTERNET", "SERVER", "RESPONSE", "WEBPAGE"]
JOURNEY_COLORS = [T.WHITE, T.CYAN, T.PURPLE, T.BLUE, T.AMBER, T.GREEN, T.CYAN]


class OpeningHook(CodeArtistScene):
    chapter_number = 1
    chapter_title = "The journey begins"

    def construct(self):
        browser = BrowserWindow(url="")
        url = browser.make_url("www.google.com")
        browser.url_text.set_opacity(0)
        cursor = browser.cursor.next_to(browser.address_bar.get_left(), RIGHT, buff=0.3)

        # Cinematic close-up on the screen
        self.frame.save_state()
        self.frame.scale(0.55).move_to(browser.top_bar.get_center() + DOWN * 1.2)

        with self.vo(N.OPENING[0]):
            self.play(Create(browser.frame), run_time=1.2)
            self.play(FadeIn(VGroup(*browser.submobjects[1:]), lag_ratio=0.15), FadeIn(cursor), run_time=1.0)
            self.play(Blink(cursor, blinks=2), run_time=1.0)
            self.play(AddTextLetterByLetter(url, time_per_char=0.09),
                      cursor.animate(run_time=1.26).next_to(url, RIGHT, buff=0.06))
            self.at("enter")
            self.sfx("keypress")
            ripple = Circle(radius=0.2, stroke_color=T.CYAN, stroke_width=4).move_to(cursor)
            self.play(Indicate(url, color=T.CYAN, scale_factor=1.08),
                      ripple.animate.scale(8).set_stroke(opacity=0), run_time=0.8)
            self.remove(ripple)

        # Freeze-frame: time stops right after the keypress
        stopwatch = VGroup(
            text("TIME SINCE ENTER", T.TINY, color=T.MUTED),
            mono("0.000 s", T.HEADING, color=T.AMBER),
        ).arrange(DOWN, buff=0.12).move_to(browser.content_center() + UP * 0.6)
        pause = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.18, height=0.7, stroke_width=0,
                                          fill_color=T.WHITE, fill_opacity=0.9) for _ in range(2)])
        pause.arrange(RIGHT, buff=0.18).next_to(stopwatch, DOWN, buff=0.5)
        with self.vo(N.OPENING[1]):
            self.play(self.frame.animate.restore(), run_time=2.2)
            self.at("freeze")
            self.play(FadeIn(stopwatch, scale=1.1), FadeIn(pause, scale=0.6), cursor.animate.set_opacity(0),
                      browser.frame.animate.set_stroke(color=T.AMBER), run_time=0.8)
            self.play(Circumscribe(stopwatch, color=T.AMBER, time_width=0.6), run_time=1.4)

        # The browser slides left; the URL breaks into the six things that must happen
        with self.vo(N.OPENING[2]):
            small = VGroup(browser, url)
            self.play(FadeOut(stopwatch), FadeOut(pause), browser.frame.animate.set_stroke(color=T.CYAN),
                      run_time=0.5)
            self.play(small.animate.scale(0.42).to_edge(LEFT, buff=0.6), run_time=1.2)
            chips = VGroup()
            for i, (_, label, c) in enumerate(STEPS):
                chip = label_box(f"{i + 1}  {label}", color=c, size=T.SMALL + 2, pad=0.22)
                chips.add(chip)
            chips.arrange_in_grid(3, 2, buff=(0.5, 0.45), col_alignments="ll").to_edge(RIGHT, buff=0.7)
            for i, (mark, _, c) in enumerate(STEPS):
                self.at(mark)
                anims = [TransformFromCopy(url, chips[i])] if i == 0 else [FadeIn(chips[i], shift=RIGHT * 0.3)]
                link = None
                if i > 0:
                    link = Line(chips[i - 1].get_center(), chips[i].get_center(), stroke_color=c,
                                stroke_width=2, stroke_opacity=0.5)
                    self.bring_to_back(link)
                    self.bring_to_back(self.grid)
                    anims.append(Create(link))
                self.play(*anims, run_time=0.7)
                chips[i].link = link
        links = VGroup(*[c.link for c in chips if c.link is not None])

        # Collapse everything into the journey timeline and send a packet along it
        tl = Timeline(JOURNEY, JOURNEY_COLORS, width=12.2).move_to(DOWN * 0.3)
        title = text("THE JOURNEY", T.LABEL, color=T.MUTED, weight="BOLD").to_edge(UP, buff=1.2)
        with self.vo(N.OPENING[3]):
            self.play(FadeOut(links), FadeOut(small, shift=LEFT), ReplacementTransform(chips, tl.labels),
                      run_time=1.2)
            self.play(Create(tl.track), LaggedStart(*[GrowFromCenter(n) for n in tl.nodes], lag_ratio=0.12),
                      FadeIn(title), self.show_tag(), run_time=1.6)
            self.at("timeline")
            packet = glow_dot(T.CYAN, 0.1).move_to(tl.nodes[0])
            self.add(packet)
            for i in range(1, len(tl.nodes)):
                self.play(packet.animate.move_to(tl.nodes[i]), run_time=0.55, rate_func=smooth)
                self.play(tl.nodes[i].animate.set_fill(JOURNEY_COLORS[i], opacity=0.85),
                          Flash(tl.nodes[i], color=JOURNEY_COLORS[i], line_length=0.15, flash_radius=0.28),
                          run_time=0.35)

        # Dive: the timeline folds back into the browser and the camera pushes into the address bar
        handoff = BrowserWindow(url="www.google.com")
        with self.vo(N.OPENING[4]):
            self.play(FadeOut(packet), FadeOut(title), FadeOut(tl, scale=0.8), FadeIn(handoff, scale=1.15),
                      run_time=1.4)
            self.at("dive")
            self.sfx("whoosh")
            self.play(self.frame.animate.scale(0.3).move_to(handoff.url_text), run_time=2.2,
                      rate_func=rate_functions.ease_in_expo)
