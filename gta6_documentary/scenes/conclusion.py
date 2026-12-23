import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scenes.common import *  # noqa: E402,F401,F403


class Conclusion(DocScene):
    chapter = "conclusion"

    def construct(self):
        # ---- represent: return to the neon city, four pillars appear
        self.begin("represent")
        stars = starfield(70, 11)
        sun = sun_disc(1.3).move_to([0, 0.3, 0])
        sky = skyline(seed=11, n=24, width=14.0, max_h=3.6)
        self.play(FadeIn(stars), FadeIn(sun), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.3) for b in sky], lag_ratio=0.05), run_time=2.5)
        pillars = VGroup(*[txt(w, 44, c, True) for w, c in [
            ("TECHNOLOGY.", CYAN), ("BUSINESS.", GOLD), ("PSYCHOLOGY.", ORANGE), ("ENTERTAINMENT.", PURPLE)]])
        pillars.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, 1.2, 0])
        backing = RoundedRectangle(corner_radius=0.2, width=pillars.width + 1.0, height=pillars.height + 0.7,
                                   stroke_width=0, fill_color=BLACK, fill_opacity=0.65).move_to(pillars)
        self.play(FadeIn(backing), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.3) for p in pillars], lag_ratio=1.0), run_time=5.0)
        self.drift("represent", 0.97)
        self.end_seg("represent")

        # ---- cultural: city becomes an abstract technological landscape
        self.begin("cultural")
        cap = txt("A global cultural event", 40, WHITE, True).to_edge(UP, buff=0.7)
        self.play(FadeOut(pillars), FadeOut(backing), FadeIn(cap), run_time=0.8)
        grid = neon_floor(-0.8, -3.9, PURPLE)
        self.play(sky.animate.set_opacity(0.0).shift(DOWN * 1.5), FadeOut(sun), FadeIn(grid), run_time=3.0)
        nodes, edges, adj = make_network(26, seed=2, k=2)
        net = VGroup(*edges.values(), nodes).scale(0.85)
        self.play(FadeIn(net), run_time=1.5)
        self.wait(1.0)
        self.drift("cultural", 0.97)
        self.end_seg("cultural")

        # ---- lesson: consume versus participate
        self.begin("lesson")
        a = card("CONSUME", "watch, read, buy", 4.6, 2.0, DIM, 40)
        b = card("PARTICIPATE", "play, decide, shape", 4.6, 2.0, GOLD, 40)
        VGroup(a, b).arrange(RIGHT, buff=1.4).move_to([0, 0.3, 0])
        arr = Arrow(a.get_right(), b.get_left(), buff=0.15, color=CYAN, stroke_width=6)
        foot = txt("The most valuable products of the future", 32, WHITE, True).move_to([0, -2.4, 0])
        self.swap(a, run_time=0.6)
        self.wait(2.0)
        self.play(GrowArrow(arr), FadeIn(b, shift=LEFT * 0.3), run_time=1.0)
        self.play(FadeIn(foot), run_time=0.8)
        self.drift("lesson", 0.97)
        self.end_seg("lesson")

        # ---- beginning
        self.begin("beginning")
        big = glow_text(txt("ONLY THE BEGINNING", 72, GOLD, True)).move_to([0, 0.5, 0])
        sub = txt("How far interactive entertainment has evolved", 30, DIM).next_to(big, DOWN, buff=0.5)
        self.swap(big, sub, run_time=0.8)
        self.drift("beginning", 0.97)
        self.end_seg("beginning")

        # ---- cta: subscribe
        self.begin("cta")
        btn = RoundedRectangle(corner_radius=0.25, width=4.4, height=1.1, stroke_width=0,
                               fill_color=ORANGE, fill_opacity=1)
        btn_t = txt("SUBSCRIBE", 40, BLACK, True).move_to(btn)
        sub_btn = VGroup(btn, btn_t).move_to([0, 0.8, 0])
        line = txt("Technology, business and the ideas shaping our world", 28, WHITE,
                   max_w=12).move_to([0, -0.6, 0])
        deep = txt("There is always something bigger beneath the surface", 28, CYAN,
                   max_w=12).move_to([0, -1.5, 0])
        self.swap(sub_btn, run_time=0.8)
        self.play(FadeIn(line, shift=UP * 0.2), run_time=0.8)
        self.wait(1.5)
        self.play(FadeIn(deep, shift=UP * 0.2), run_time=0.8)
        self.play(Indicate(sub_btn, scale_factor=1.08), run_time=1.0)
        self.drift("cta", 0.97)
        self.end_seg("cta")

        # ---- tagline: MindScope reveal
        self.begin("tagline")
        rings = VGroup(*[Circle(radius=r, stroke_color=CYAN, stroke_width=2, stroke_opacity=0.5)
                         for r in (1.0, 1.8, 2.6)])
        name = glow_text(txt("MINDSCOPE", 130, WHITE, True), CYAN)
        tag = txt("Explore Ideas. Understand the World.", 36, GOLD).next_to(name, DOWN, buff=0.45)
        self.swap(rings, run_time=0.4)
        self.play(rings.animate.scale(1.6).set_opacity(0.0), FadeIn(name, scale=0.9),
                  FadeIn(tag, shift=UP * 0.2), run_time=1.3)
        self.end_seg("tagline")

        # ---- end screen: video and subscribe placeholders (YouTube overlays go here)
        self.begin("endscreen")
        self.play(name.animate.scale(0.45).to_edge(UP, buff=0.5), FadeOut(tag), run_time=1.0)
        v1 = RoundedRectangle(corner_radius=0.2, width=5.4, height=3.0, stroke_color=CYAN, stroke_width=3,
                              fill_color=PANEL, fill_opacity=0.9)
        v2 = v1.copy()
        VGroup(v1, v2).arrange(RIGHT, buff=0.7).move_to([0, -0.4, 0])
        t1 = txt("Next video", 26, DIM).move_to(v1)
        t2 = txt("Watch more", 26, DIM).move_to(v2)
        circ = Circle(radius=0.9, stroke_color=ORANGE, stroke_width=4, fill_color=BLACK, fill_opacity=0.6)
        circ.move_to([0, 2.0, 0]).shift(LEFT * 5.0)
        circ_t = txt("SUBSCRIBE", 18, ORANGE, True).move_to(circ)
        self.play(FadeIn(v1), FadeIn(v2), FadeIn(t1), FadeIn(t2), FadeIn(circ), FadeIn(circ_t), run_time=1.0)
        self.drift("endscreen", 0.98)
        self.end_seg("endscreen")
        self.play(*[FadeOut(m) for m in self.live()], run_time=0.8)
