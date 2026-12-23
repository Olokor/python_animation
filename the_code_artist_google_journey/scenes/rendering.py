"""Chapter 9 — How the Browser Turns Code into a Webpage."""

from manim import *  # noqa: F401,F403

import narration as N
import theme as T
from components.browser import BrowserWindow, GoogleLikePage
from components.core import fit_width, label_box, mono, panel, text
from components.diagrams import CodePanel
from components.handoff import html_panel
from scenes.base import CodeArtistScene

STAGES = ["DOM", "CSSOM", "Render tree", "Layout", "Paint", "Composite"]


def tree_node(label: str, color, w: float = 1.9, dashed: bool = False):
    if dashed:
        b = DashedVMobject(panel(w, 0.6, color=color, radius=0.12, stroke=2, fill_opacity=0), num_dashes=24)
    else:
        b = panel(w, 0.6, color=color, radius=0.12, stroke=2)
    t = mono(label, T.SMALL, color=T.WHITE if not dashed else T.MUTED).move_to(b)
    return VGroup(b, t)


def edge(a, b, color=T.DIM):
    return Line(a.get_bottom(), b.get_top(), stroke_color=color, stroke_width=2)


class BrowserRendering(CodeArtistScene):
    chapter_number = 9
    chapter_title = "From code to pixels"

    def construct(self):
        html = html_panel()
        self.add(html)

        strip = VGroup(*[label_box(s, color=T.DIM, size=T.TINY + 2, pad=0.14) for s in STAGES]).arrange(RIGHT, buff=0.18)
        strip.to_edge(UP, buff=0.9)
        arrows_strip = VGroup(*[Arrow(strip[i].get_right(), strip[i + 1].get_left(), buff=0.03, stroke_width=2,
                                      max_tip_length_to_length_ratio=0.4, color=T.DIM) for i in range(len(strip) - 1)])

        def stage(i, color=T.CYAN):
            anims = []
            for j, s in enumerate(strip):
                if j == i:
                    anims.append(s[0].animate.set_stroke(color, 2.5))
                elif j < i:
                    anims.append(s[0].animate.set_stroke(T.GREEN, 1.5))
            return anims

        # ── Zoom into the HTML ──────────────────────────────────────────
        with self.vo(N.RENDERING[0]):
            self.play(self.show_tag(), run_time=0.5)
            self.frame.save_state()
            self.at("code")
            self.play(self.frame.animate.scale(0.7).move_to(html), run_time=1.4)
            self.play(Circumscribe(html.body, color=T.AMBER, time_width=0.6), run_time=1.2)

        # ── HTML -> DOM tree ────────────────────────────────────────────
        n_doc = tree_node("DOCUMENT", T.CYAN, w=2.4)
        n_head = tree_node("HEAD", T.DIM, w=1.6, dashed=True)
        n_div = tree_node("DIV", T.AMBER)
        n_h1 = tree_node("H1", T.AMBER)
        n_p = tree_node("P", T.AMBER)
        n_doc.move_to([2.6, 1.7, 0])
        n_head.move_to([0.9, 0.5, 0])
        n_div.move_to([3.6, 0.5, 0])
        n_h1.move_to([2.4, -0.8, 0])
        n_p.move_to([4.8, -0.8, 0])
        edges = VGroup(edge(n_doc, n_head, T.DIM), edge(n_doc, n_div), edge(n_div, n_h1), edge(n_div, n_p))
        dom = VGroup(edges, n_doc, n_head, n_div, n_h1, n_p)
        dom_lbl = text("DOM", T.LABEL, color=T.CYAN, weight="BOLD").next_to(n_doc, LEFT, buff=0.5)
        with self.vo(N.RENDERING[1]):
            self.play(Restore(self.frame), html.animate.scale(0.85).move_to([-3.9, 0.4, 0]), run_time=1.2)
            self.play(FadeIn(strip), FadeIn(arrows_strip), *stage(0), run_time=0.7)
            self.at("parse")
            for ln in html.lines:
                self.play(Indicate(ln, color=T.CYAN, scale_factor=1.05), run_time=0.35)
            self.at("tree")
            self.play(FadeIn(n_doc, shift=DOWN * 0.2), FadeIn(dom_lbl), run_time=0.5)
            self.play(Create(edges[1]), TransformFromCopy(html.lines[0], n_div), run_time=0.8)
            self.play(Create(edges[2]), Create(edges[3]), TransformFromCopy(html.lines[1], n_h1),
                      TransformFromCopy(html.lines[2], n_p), run_time=0.9)
            self.play(Create(edges[0]), FadeIn(n_head), run_time=0.5)

        # ── CSS -> CSSOM, rules attach ──────────────────────────────────
        css = CodePanel([
            [("h1", T.CYAN), (" { ", T.WHITE), ("color: white; font-size: 32px", T.MUTED), (" }", T.WHITE)],
            [("p", T.CYAN), ("  { ", T.WHITE), ("color: gray", T.MUTED), (" }", T.WHITE)],
            [("div", T.CYAN), (" { ", T.WHITE), ("padding: 24px", T.MUTED), (" }", T.WHITE)],
        ], title="styles.css", size=T.SMALL, color=T.CYAN, line_buff=0.22)
        fit_width(css, 5.6)
        css.next_to(html, DOWN, buff=0.35).align_to(html, LEFT)
        chips = VGroup(
            label_box("32px · white", color=T.CYAN, size=T.TINY).next_to(n_h1, DOWN, buff=0.15),
            label_box("gray", color=T.CYAN, size=T.TINY).next_to(n_p, DOWN, buff=0.15),
            label_box("padding 24px", color=T.CYAN, size=T.TINY).next_to(n_div, RIGHT, buff=0.15),
        )
        cssom_lbl = text("+ CSSOM", T.LABEL, color=T.CYAN, weight="BOLD").next_to(dom_lbl, DOWN, buff=0.15)
        with self.vo(N.RENDERING[2]):
            self.at("css")
            self.play(FadeIn(css, shift=UP * 0.2), *stage(1), run_time=0.9)
            self.play(FadeIn(cssom_lbl), run_time=0.4)
            self.at("attach")
            for i, (src_line, chip) in enumerate(zip(css.lines, chips)):
                self.play(TransformFromCopy(src_line, chip), run_time=0.6)

        # ── Render tree: visible nodes + computed styles ────────────────
        rt_lbl = text("RENDER TREE", T.LABEL, color=T.GREEN, weight="BOLD").move_to(dom_lbl).align_to(dom_lbl, RIGHT)
        with self.vo(N.RENDERING[3]):
            self.at("render")
            self.play(*stage(2, T.GREEN), FadeOut(n_head), FadeOut(edges[0]),
                      ReplacementTransform(VGroup(dom_lbl, cssom_lbl), rt_lbl),
                      *[n[0].animate.set_stroke(T.GREEN) for n in (n_div, n_h1, n_p)], run_time=1.2)
            hidden = text("HEAD isn't visible, so it's left out", T.TINY + 2, color=T.MUTED).next_to(n_h1, DOWN, buff=0.95)
            hidden.align_to(n_h1, LEFT)
            self.play(FadeIn(hidden), run_time=0.6)

        # ── Layout: boxes get exact positions ───────────────────────────
        canvas = panel(6.4, 4.4, color=T.DIM, fill=T.BG, radius=0.12, stroke=1.5).move_to([2.9, -0.55, 0])
        div_box = DashedVMobject(Rectangle(width=5.6, height=3.2, stroke_color=T.AMBER, stroke_width=2), num_dashes=60)
        h1_box = DashedVMobject(Rectangle(width=4.6, height=0.9, stroke_color=T.AMBER, stroke_width=2), num_dashes=40)
        p_box = DashedVMobject(Rectangle(width=4.6, height=0.6, stroke_color=T.AMBER, stroke_width=2), num_dashes=36)
        div_box.move_to(canvas)
        h1_box.move_to(div_box.get_top() + DOWN * 0.95)
        p_box.next_to(h1_box, DOWN, buff=0.3)
        h1_tag = mono("h1  x:40 y:48  w:460 h:90", T.TINY, color=T.AMBER).next_to(h1_box, UP, buff=0.06).align_to(h1_box, LEFT)
        p_tag = mono("p  x:40 y:168  w:460 h:60", T.TINY, color=T.AMBER).next_to(p_box, DOWN, buff=0.06).align_to(p_box, LEFT)
        with self.vo(N.RENDERING[4]):
            tree_stuff = VGroup(dom, chips, rt_lbl, hidden, html, css)
            self.play(FadeOut(tree_stuff, shift=LEFT * 0.4), *stage(3), run_time=0.8)
            self.at("layout")
            self.play(FadeIn(canvas), Create(div_box), run_time=0.8)
            h1_box.save_state()
            p_box.save_state()
            h1_box.shift(LEFT * 1.0 + DOWN * 0.8).scale(0.7)
            p_box.shift(RIGHT * 1.0 + UP * 0.5).scale(1.3)
            self.play(Create(h1_box), Create(p_box), run_time=0.6)
            self.at("positions")
            self.play(Restore(h1_box), Restore(p_box), run_time=1.0)
            self.play(FadeIn(h1_tag, shift=DOWN * 0.1), FadeIn(p_tag, shift=UP * 0.1), run_time=0.7)

        # ── Paint: pixels ───────────────────────────────────────────────
        bg_fill = Rectangle(width=5.6, height=3.2, stroke_width=0, fill_color=T.BG_PANEL_2, fill_opacity=1).move_to(div_box)
        h1_txt = text("Hello World", 46, color=T.WHITE, weight="BOLD").move_to(h1_box).align_to(h1_box, LEFT).shift(RIGHT * 0.15)
        p_txt = text("Welcome to Google.", T.BODY, color=T.MUTED).move_to(p_box).align_to(p_box, LEFT).shift(RIGHT * 0.15)
        with self.vo(N.RENDERING[5]):
            self.at("paint")
            self.play(*stage(4), FadeOut(h1_tag), FadeOut(p_tag), run_time=0.5)
            self.play(FadeIn(bg_fill), run_time=0.6)
            self.play(Write(h1_txt), run_time=0.9)
            self.play(Write(p_txt), FadeOut(VGroup(div_box, h1_box, p_box)), run_time=0.9)

        # ── Compositing: layers stack into one frame ────────────────────
        names = [("BACKGROUND", T.BLUE), ("TEXT", T.WHITE), ("IMAGES", T.GREEN), ("INTERFACE ELEMENTS", T.CYAN)]
        layers = VGroup()
        for i, (nm, c) in enumerate(names):
            sheet = panel(4.2, 2.4, color=c, fill=T.BG_PANEL, radius=0.1, stroke=2, fill_opacity=0.55)
            lbl = text(nm, T.SMALL, color=c, weight="BOLD").move_to(sheet).align_to(sheet, UL).shift(RIGHT * 0.2 + DOWN * 0.18)
            layer = VGroup(sheet, lbl)
            layer.apply_matrix([[1, 0.55, 0], [0, 0.55, 0], [0, 0, 1]])  # tilt for depth
            layers.add(layer)
        layers.arrange(UP, buff=-0.62).move_to([2.9, -0.5, 0])
        final_browser = BrowserWindow(url="https://www.google.com", width=6.4, height=4.4).move_to([2.9, -0.55, 0])
        gpu = text("graphics hardware", T.TINY + 2, color=T.MUTED).next_to(layers, LEFT, buff=0.4)
        with self.vo(N.RENDERING[6]):
            self.at("composite")
            self.play(*stage(5, T.PURPLE), FadeOut(VGroup(canvas, bg_fill, h1_txt, p_txt), scale=0.9),
                      LaggedStart(*[FadeIn(l, shift=UP * 0.4) for l in layers], lag_ratio=0.25), FadeIn(gpu), run_time=1.6)
            self.at("merge")
            self.play(*[l.animate.move_to(layers[0]) for l in layers[1:]], run_time=0.9)
            self.play(ReplacementTransform(layers, VGroup(final_browser)), FadeOut(gpu), run_time=0.9)

        # ── JavaScript can send work back through the pipeline ──────────
        js = label_box("JavaScript", color=T.AMBER, size=T.SMALL).move_to([-3.6, -0.5, 0])
        loop = CurvedArrow(strip[-1].get_bottom() + DOWN * 0.05, strip[0].get_bottom() + DOWN * 0.05, angle=-TAU / 6,
                           color=T.AMBER, stroke_width=2.5)
        overlap = text("Real engines overlap and optimise these steps", T.SMALL, color=T.MUTED).move_to([-3.6, 1.3, 0])
        fit_width(overlap, 6.0)
        with self.vo(N.RENDERING[7]):
            self.play(FadeIn(overlap), *[s[0].animate.set_stroke(T.CYAN, 2) for s in strip], run_time=0.8)
            self.at("js")
            self.play(FadeIn(js, shift=RIGHT * 0.2), run_time=0.5)
            self.play(Create(loop), js.animate.move_to(final_browser.content_center()).scale(0.8), run_time=1.2)
            self.play(Flash(final_browser.content_center(), color=T.AMBER, flash_radius=0.8), FadeOut(js), run_time=0.6)

        # ── The reveal ──────────────────────────────────────────────────
        big = BrowserWindow(url="https://www.google.com")  # chapter 10 starts from this exact frame
        page = GoogleLikePage(width=10).move_to(big.content_center())
        with self.vo(N.RENDERING[8]):
            self.at("reveal")
            self.play(FadeOut(VGroup(strip, arrows_strip, loop, overlap)), FadeOut(self.tag),
                      ReplacementTransform(final_browser, big), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in page.wordmark], lag_ratio=0.12), run_time=1.0)
            self.play(GrowFromCenter(page.search_box), FadeIn(page.search_glass), run_time=0.8)
            self.play(FadeIn(page.buttons, shift=UP * 0.1), FadeIn(page.caret), run_time=0.6)
            self.play(Blink(page.caret, blinks=3), run_time=1.8)
