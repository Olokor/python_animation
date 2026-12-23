"""Chapter 10 - The big picture and brand outro (60 s)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.neural_network import starfield, proximity_edges
from components.processor import server_rack


def subscribe_button():
    r = RoundedRectangle(corner_radius=0.25, width=3.6, height=0.8,
                         stroke_width=0, fill_color=RED, fill_opacity=1)
    t = T("SUBSCRIBE", SZ_LABEL + 2, WHITE, BOLD).move_to(r)
    return VGroup(r, t)


def bell_icon():
    body = Polygon([-0.2, -0.12, 0], [-0.13, 0.2, 0], [0.13, 0.2, 0],
                   [0.2, -0.12, 0], stroke_width=0, fill_color=WHITE,
                   fill_opacity=1)
    rim = Line([-0.27, -0.12, 0], [0.27, -0.12, 0], stroke_color=WHITE,
               stroke_width=4)
    clap = Dot([0, -0.22, 0], radius=0.05, color=WHITE)
    top = Dot([0, 0.26, 0], radius=0.04, color=WHITE)
    return VGroup(body, rim, clap, top)


def cursor():
    return Polygon([0, 0, 0], [0, -0.55, 0], [0.15, -0.42, 0], [0.28, -0.7, 0],
                   [0.38, -0.65, 0], [0.25, -0.38, 0], [0.42, -0.38, 0],
                   stroke_color=BLACK, stroke_width=2, fill_color=WHITE,
                   fill_opacity=1)


class Ch10Finale(ChapterScene):
    KEY = "ch10"

    def construct(self):
        frame = self.camera.frame

        # --- Return to the opening network
        self.at("Let us return")
        net = starfield(n=230)
        targets = [d.get_center() for d in net]
        for d in net:
            d.move_to(ORIGIN)
        self.add(net)
        self.play(*[d.animate.move_to(p) for d, p in zip(net, targets)],
                  run_time=2.2, rate_func=rush_from)
        edges = proximity_edges(net)
        self.play(Create(edges, lag_ratio=0.02), run_time=1.2)
        group = VGroup(net, edges)
        self.play(group.animate.shift(UP * 0.7).scale(0.85), run_time=1.0)

        # --- Headline
        self.at("Artificial intelligence may look")
        h1 = T("THE AI REVOLUTION IS ALSO", 52, WHITE, BOLD)
        h2 = T("A COMPUTING REVOLUTION.", 60, NV_GREEN, BOLD)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.6)
        back = BackgroundRectangle(head, color=BG, fill_opacity=0.8, buff=0.3)
        hg = glow(h2, NV_GREEN, 2, 3)
        self.play(FadeIn(back), Write(h1), run_time=1.6)
        self.play(Write(h2), FadeIn(hg), run_time=1.6)

        # --- Waves of computation across the network
        self.at("CPUs remain essential")

        def wave(color, rt):
            ordered = sorted(list(net), key=lambda d: d.get_center()[0])
            return LaggedStart(*[d.animate.set_color(color)
                                 for d in ordered[::2]],
                               lag_ratio=0.02, run_time=rt)
        self.play(wave(CYAN, 3.0))
        self.at("NVIDIA understood this")
        self.play(wave(NV_GREEN, 3.0),
                  frame.animate.scale(0.92), run_time=3.0)

        # --- Machines that run the models
        self.at("And as AI continues")
        self.play(frame.animate.scale(1 / 0.92), run_time=1.2)
        self.at("It will also be about")
        racks = VGroup(*[server_rack(units=7, w=0.9, h=0.28,
                                     color=NV_GREEN if i % 2 else CYAN)
                         for i in range(9)]).arrange(RIGHT, buff=0.28)
        racks.scale_to_fit_width(11.0).move_to(UP * 0.9)
        self.play(group.animate.set_opacity(0.0),
                  LaggedStart(*[FadeIn(r, shift=UP * 0.3) for r in racks],
                              lag_ratio=0.1), run_time=2.4)
        leds = VGroup(*[row[1] for r in racks for row in r[1]])
        self.play(LaggedStart(*[Indicate(l, color=NV_GREEN, scale_factor=2.0)
                                for l in leds[::3]], lag_ratio=0.03),
                  run_time=2.4)

        # --- Brand
        self.at("Understand the technology", -3.4)
        self.play(FadeOut(VGroup(racks, head, back, hg, group)), run_time=0.9)
        mark = T("</>", 56, NV_GREEN, BOLD, mono=True)
        w1 = T("THE CODE", 76, WHITE, BOLD)
        w2 = T("AIRTIST", 76, NV_GREEN, BOLD)
        word = VGroup(w1, w2).arrange(RIGHT, buff=0.35)
        logo = VGroup(mark, word).arrange(DOWN, buff=0.35).shift(UP * 0.7)
        lg = glow(w2, NV_GREEN, 2, 3)
        self.play(FadeIn(mark, scale=0.7), run_time=0.8)
        self.play(Write(w1), Write(w2), FadeIn(lg), run_time=1.4)
        self.at("Understand the technology")
        tag = T("Understand the technology. Understand the future.", SZ_BODY,
                WHITE)
        tag.next_to(logo, DOWN, buff=0.55)
        self.play(Write(tag), run_time=2.4)

        # --- Subtle subscribe animation
        btn = subscribe_button()
        btn.to_edge(DOWN, buff=0.9)
        bell = bell_icon().next_to(btn, RIGHT, buff=0.4)
        self.play(FadeIn(btn, shift=UP * 0.3), FadeIn(bell, shift=UP * 0.3),
                  run_time=0.8)
        cur = cursor().move_to(btn.get_center() + RIGHT * 3.2 + DOWN * 1.2)
        self.add(cur)
        self.play(cur.animate.move_to(btn.get_center() + RIGHT * 0.1 + DOWN * 0.05),
                  run_time=1.0)
        self.play(btn.animate.scale(0.94), run_time=0.15)
        new_r = RoundedRectangle(corner_radius=0.25, width=3.6, height=0.8,
                                 stroke_width=0, fill_color=GREY,
                                 fill_opacity=1).move_to(btn)
        new_t = T("SUBSCRIBED", SZ_LABEL + 2, WHITE, BOLD).move_to(new_r)
        self.play(Transform(btn, VGroup(new_r, new_t)), run_time=0.5)
        self.play(Wiggle(bell, scale_value=1.2, rotation_angle=0.08 * TAU),
                  FadeOut(cur), run_time=1.2)
        self.finish()
