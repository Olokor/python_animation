"""Chapter 7 - NVIDIA's business explosion (150 s).

Figures (NVIDIA Q3 FY2027 results, November 17, 2026), USD billions:
  total revenue      115.8  (prior-year quarter 57.0,  +103%)
  Data Center        107.6  (prior-year quarter 51.2,  +110%)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.charts import bar_compare
from components.processor import block, chip_frame, server_rack

TOTAL_PREV, TOTAL_NOW = 57.0, 115.8
DC_PREV, DC_NOW = 51.2, 107.6
SOURCE = "Source: NVIDIA Q3 FY2027 results, November 17, 2026"


def pill(txt, color, size=SZ_BODY):
    t = T(txt, size, WHITE, BOLD)
    r = RoundedRectangle(corner_radius=0.2, width=t.width + 0.5,
                         height=t.height + 0.35, stroke_color=color,
                         stroke_width=2, fill_color=color, fill_opacity=0.25)
    t.move_to(r)
    return VGroup(r, t)


def big_stat(num, sub, detail, color):
    n = T(num, 110, color, BOLD)
    a = T(sub, SZ_HEAD, WHITE, BOLD).next_to(n, DOWN, buff=0.25)
    b = T(detail, SZ_BODY, GREY).next_to(a, DOWN, buff=0.35)
    g = VGroup(n, a, b)
    g.move_to([3.8, -0.1, 0])
    return g


def node(txt, color, w=2.7, h=1.5):
    r = RoundedRectangle(corner_radius=0.15, width=w, height=h,
                         stroke_color=color, stroke_width=2,
                         fill_color=color, fill_opacity=0.15)
    t = T(txt, SZ_LABEL - 2, WHITE, BOLD).move_to(r)
    return VGroup(r, t)


class Ch07Business(ChapterScene):
    KEY = "ch07"

    def growth_chart(self, title, labels, values, colors, pct, cue_prefixes):
        full, bars, vlabels, grp = bar_compare(title, labels, values, colors,
                                               unit="USD billions", height=3.6,
                                               width=1.5)
        full.shift(DOWN * 0.2 + LEFT * 2.6)
        src = T(SOURCE, SZ_SMALL, GREY).to_edge(DOWN, buff=0.2)
        # keep bars at zero height until growth
        targets = [b.copy() for b in bars]
        for b in bars:
            b.stretch_to_fit_height(0.001, about_edge=DOWN)
        for v in vlabels:
            v.set_opacity(0)
        return full, bars, vlabels, grp, targets, src

    def construct(self):
        # --- From chip to data centre
        self.at("Now let us follow the money")
        chip = chip_frame(3.4, 2.5, NV_GREEN, "GPU")
        self.play(FadeIn(chip, scale=0.8), run_time=1.2)
        racks = VGroup(*[server_rack(units=9, w=0.9, h=0.3,
                                     color=CYAN if i % 2 else BLUE)
                         for i in range(7)]).arrange(RIGHT, buff=0.3)
        racks.scale_to_fit_width(11.5).move_to(DOWN * 0.1)
        floor = Line(LEFT * 6.5, RIGHT * 6.5, stroke_color=GREY, stroke_width=2)
        floor.next_to(racks, DOWN, buff=0.05)
        self.play(chip.animate.scale(0.25).set_opacity(0),
                  LaggedStart(*[FadeIn(r, shift=UP * 0.3) for r in racks],
                              lag_ratio=0.12), Create(floor), run_time=2.4)
        self.play(LaggedStart(*[Indicate(row[1], color=NV_GREEN,
                                         scale_factor=2.0)
                                for r in racks for row in r[1]][::4],
                              lag_ratio=0.04), run_time=1.8)
        self.remove(chip)

        # --- The business chain
        self.at("Here is the chain")
        self.play(FadeOut(racks), FadeOut(floor), run_time=0.7)
        bar = title_bar("THE AI COMPUTE CHAIN", NV_GREEN)
        names = [("AI companies", BLUE), ("Cloud providers", CYAN),
                 ("Data centres", AMBER), ("NVIDIA", NV_GREEN)]
        nodes = VGroup(*[node(n, c) for n, c in names]).arrange(RIGHT, buff=0.55)
        nodes.shift(DOWN * 0.2)
        arrows = VGroup(*[Arrow(nodes[i].get_right(), nodes[i + 1].get_left(),
                                buff=0.06, color=WHITE, stroke_width=3,
                                max_tip_length_to_length_ratio=0.6)
                          for i in range(3)])
        self.play(FadeIn(bar), run_time=0.7)
        notes = ["need computing capacity", "build", "buy GPUs, networking,\nother infrastructure",
                 "sells products and\ncomplete platforms"]
        cap = [T(n, SZ_SMALL + 2, GREY).next_to(nodes[i], DOWN, buff=0.4)
               for i, n in enumerate(notes)]
        self.at("AI companies need computing")
        self.play(FadeIn(nodes[0], shift=UP * 0.2), FadeIn(cap[0]), run_time=1.2)
        self.at("Cloud providers build")
        self.play(Create(arrows[0]), FadeIn(nodes[1], shift=UP * 0.2),
                  FadeIn(cap[1]), run_time=1.2)
        self.at("Those data centres purchase")
        self.play(Create(arrows[1]), FadeIn(nodes[2], shift=UP * 0.2),
                  FadeIn(cap[2]), run_time=1.2)
        self.at("And NVIDIA sells")
        self.play(Create(arrows[2]), FadeIn(nodes[3], shift=UP * 0.2),
                  FadeIn(cap[3]), run_time=1.2)
        flow = VGroup(*[Dot(radius=0.09, color=NV_GREEN) for _ in range(3)])
        path = Line(nodes[0].get_left(), nodes[3].get_right())
        self.add(flow)
        for i, d in enumerate(flow):
            d.move_to(path.get_start())
        self.play(*[MoveAlongPath(d, path, rate_func=linear, run_time=2.8)
                    for d in flow], lag_ratio=0.0)
        self.play(FadeOut(flow), run_time=0.2)

        # --- Total revenue chart
        self.at("What does that look like")
        self.play(FadeOut(VGroup(nodes, arrows, *cap, bar)), run_time=0.7)
        q = T("Q3 FY2027 results", SZ_HEAD, WHITE, BOLD).move_to(UP * 0.4)
        d = T("reported November 17, 2026", SZ_LABEL, GREY).next_to(q, DOWN,
                                                                    buff=0.3)
        self.play(Write(q), run_time=1.2)
        self.play(FadeIn(d, shift=UP * 0.1), run_time=0.8)
        self.at("On November 17, 2026")
        self.play(Indicate(q, color=NV_GREEN), run_time=1.2)
        self.at("Total revenue for the quarter")
        self.play(FadeOut(q), FadeOut(d), run_time=0.5)
        full, bars, vlabels, grp, targets, src = self.growth_chart(
            "Total revenue", ["Q3 FY2026", "Q3 FY2027"],
            [TOTAL_PREV, TOTAL_NOW], [BLUE, NV_GREEN], 103, None)
        self.add(full)
        self.play(FadeIn(grp), FadeIn(src), run_time=0.8)
        # grow the current-quarter bar first
        self.play(ReplacementTransform(bars[1], targets[1]),
                  vlabels[1].animate.set_opacity(1), run_time=1.6)
        self.at("A year earlier")
        self.play(ReplacementTransform(bars[0], targets[0]),
                  vlabels[0].animate.set_opacity(1), run_time=1.6)
        self.at("That is growth of 103")
        pl = big_stat("+103%", "year over year", "$57.0 B to $115.8 B", NV_GREEN)
        self.play(FadeIn(pl, shift=LEFT * 0.3), run_time=1.0)
        self.play(Indicate(pl[0], color=NV_GREEN), run_time=1.0)

        # --- Data Center chart
        self.at("Now look at the Data Center")
        self.play(FadeOut(full), FadeOut(pl), FadeOut(src), run_time=0.7)
        full2, bars2, vlabels2, grp2, targets2, src2 = self.growth_chart(
            "Data Center revenue", ["Q3 FY2026", "Q3 FY2027"],
            [DC_PREV, DC_NOW], [BLUE, CYAN], 110, None)
        self.add(full2)
        self.play(FadeIn(grp2), FadeIn(src2), run_time=0.8)
        self.at("Data Center revenue reached")
        self.play(ReplacementTransform(bars2[1], targets2[1]),
                  vlabels2[1].animate.set_opacity(1), run_time=1.6)
        self.play(ReplacementTransform(bars2[0], targets2[0]),
                  vlabels2[0].animate.set_opacity(1), run_time=1.6)
        self.at("That is growth of 110")
        pl2 = big_stat("+110%", "year over year", "$51.2 B to $107.6 B", CYAN)
        self.play(FadeIn(pl2, shift=LEFT * 0.3), run_time=1.0)
        self.play(Indicate(pl2[0], color=CYAN), run_time=1.0)

        # --- Share of total
        self.at("Notice how much of the total")
        self.play(FadeOut(full2), FadeOut(pl2), FadeOut(src2), run_time=0.7)
        title = T("DATA CENTER SHARE OF Q3 FY2027 REVENUE", SZ_BODY, WHITE, BOLD)
        title.move_to(UP * 1.6)
        total_w = 10.0
        dc_w = total_w * DC_NOW / TOTAL_NOW
        dc_bar = Rectangle(width=dc_w, height=1.0, stroke_width=0,
                           fill_color=NV_GREEN, fill_opacity=0.9)
        rest_bar = Rectangle(width=total_w - dc_w, height=1.0, stroke_width=0,
                             fill_color=GREY, fill_opacity=0.7)
        dc_bar.move_to([-total_w / 2 + dc_w / 2, 0, 0])
        rest_bar.move_to([total_w / 2 - (total_w - dc_w) / 2, 0, 0])
        dc_lab = T("Data Center  $107.6 B", SZ_BODY, WHITE, BOLD).move_to(
            dc_bar.get_center())
        rest_lab = T("All other segments: $8.2 B", SZ_LABEL, GREY)
        rest_lab.next_to(rest_bar, DOWN, buff=0.3).align_to(rest_bar, RIGHT)
        tot_lab = T("Total  $115.8 B", SZ_LABEL, WHITE).next_to(
            VGroup(dc_bar, rest_bar), UP, buff=0.3)
        self.play(Write(title), run_time=1.2)
        self.play(GrowFromEdge(dc_bar, LEFT), run_time=1.4)
        self.play(FadeIn(rest_bar), Write(dc_lab), FadeIn(tot_lab),
                  FadeIn(rest_lab), run_time=1.2)
        self.at("It is now the main driver")
        share = T("about 93% of the quarter's revenue", SZ_HEAD, NV_GREEN, BOLD)
        share.next_to(rest_lab, DOWN, buff=0.7).set_x(0)
        self.play(FadeIn(share, shift=UP * 0.2), run_time=1.0)
        self.play(Circumscribe(dc_bar, color=NV_GREEN), run_time=1.4)

        # --- Revenue is not profit
        self.at("Quick note, so we stay precise")
        self.play(FadeOut(VGroup(title, dc_bar, rest_bar, dc_lab, rest_lab,
                                 tot_lab, share)), run_time=0.7)
        rev = T("REVENUE", 64, NV_GREEN, BOLD).move_to(UP * 1.9)
        self.play(Write(rev), run_time=1.0)
        self.at("Revenue is the money")
        df = T("money a company brings in from sales", SZ_BODY, WHITE)
        df.next_to(rev, DOWN, buff=0.35)
        self.play(FadeIn(df, shift=UP * 0.2), run_time=1.0)
        self.at("It is not profit")
        nots = VGroup(*[pill(n, RED) for n in
                        ["NOT profit", "NOT market value",
                         "NOT stock returns"]]).arrange(RIGHT, buff=0.5)
        nots.next_to(df, DOWN, buff=0.9)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.2) for n in nots],
                              lag_ratio=0.5), run_time=2.4)
        self.at("And nothing in this video")
        adv = T("Educational content. Not investment advice.", SZ_BODY, AMBER,
                BOLD).next_to(nots, DOWN, buff=0.8)
        self.play(FadeIn(adv, shift=UP * 0.2), run_time=1.0)

        # --- Demand drivers
        self.at("So why is demand growing")
        self.play(FadeOut(VGroup(rev, df, nots, adv)), run_time=0.7)
        hub = VGroup(Circle(radius=1.15, stroke_color=NV_GREEN, stroke_width=3,
                            fill_color=NV_GREEN, fill_opacity=0.12),
                     T("COMPUTE\nDEMAND", SZ_BODY, WHITE, BOLD)).shift(DOWN * 0.2)
        hub[1].move_to(hub[0])
        self.play(FadeIn(hub, scale=0.8), run_time=1.0)
        drivers = ["Large language models", "Generative AI",
                   "AI assistants and agents", "Cloud computing",
                   "Enterprise AI adoption", "Scientific research",
                   "Robotics and\nautonomous systems"]
        chips = VGroup()
        for i, n in enumerate(drivers):
            a = PI / 2 + i * TAU / 7
            c = block(n, 3.4, 0.95, CYAN, SZ_LABEL - 2)
            c.move_to(hub.get_center() + np.array([4.6 * np.cos(a),
                                                   2.7 * np.sin(a), 0]))
            chips.add(c)
        spokes = VGroup(*[Line(hub.get_center(), c.get_center(),
                               stroke_color=GREY, stroke_width=2,
                               stroke_opacity=0.5) for c in chips])
        self.add(spokes)
        self.bring_to_front(hub)

        def show(idxs):
            return [FadeIn(chips[i], shift=UP * 0.2) for i in idxs]
        self.at("Large language models and generative")
        self.play(*show([0, 1]), run_time=1.4)
        self.at("AI assistants and agents run")
        self.play(*show([2]), run_time=1.2)
        self.at("Cloud computing providers keep")
        self.play(*show([3, 4]), run_time=1.4)
        self.at("Scientists use accelerated")
        self.play(*show([5, 6]), run_time=1.4)

        # --- AI factory
        self.at("This has given rise")
        self.play(FadeOut(VGroup(hub, spokes, chips)), run_time=0.7)
        ft = T("THE AI FACTORY", SZ_HEAD, NV_GREEN, BOLD).to_edge(UP, buff=0.6)
        self.play(Write(ft), run_time=1.0)
        self.at("An AI factory is a data centre")
        ins = VGroup(*[block(n, 2.6, 0.8, c, SZ_LABEL) for n, c in
                       [("Energy", AMBER), ("Computing hardware", CYAN),
                        ("Data", BLUE)]]).arrange(DOWN, buff=0.35)
        ins.move_to(LEFT * 4.8 + DOWN * 0.2)
        fac = VGroup(RoundedRectangle(corner_radius=0.2, width=3.6, height=3.0,
                                      stroke_color=NV_GREEN, stroke_width=3,
                                      fill_color=NV_GREEN, fill_opacity=0.12),
                     T("AI FACTORY", SZ_BODY, WHITE, BOLD))
        fac[1].move_to(fac[0])
        fac.move_to(DOWN * 0.2)
        outs = VGroup(*[block(n, 2.6, 0.8, c, SZ_LABEL) for n, c in
                        [("Answers", NV_GREEN), ("Images", NV_GREEN),
                         ("Decisions", NV_GREEN)]]).arrange(DOWN, buff=0.35)
        outs.move_to(RIGHT * 4.8 + DOWN * 0.2)
        a_in = VGroup(*[Arrow(b.get_right(), fac.get_left() + UP * (0.8 - 0.8 * i),
                              buff=0.08, color=WHITE, stroke_width=3,
                              max_tip_length_to_length_ratio=0.3)
                        for i, b in enumerate(ins)])
        a_out = VGroup(*[Arrow(fac.get_right() + UP * (0.8 - 0.8 * i),
                               b.get_left(), buff=0.08, color=WHITE,
                               stroke_width=3,
                               max_tip_length_to_length_ratio=0.3)
                         for i, b in enumerate(outs)])
        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in ins],
                              lag_ratio=0.3), Create(a_in), run_time=2.0)
        self.play(FadeIn(fac, scale=0.9), run_time=1.0)
        self.play(Create(a_out), LaggedStart(*[FadeIn(b, shift=LEFT * 0.2)
                                               for b in outs], lag_ratio=0.3),
                  run_time=2.0)
        self.at("In that sense, GPUs")
        crit = T("GPUs: increasingly critical infrastructure", SZ_HEAD, WHITE,
                 BOLD).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(crit, shift=UP * 0.2), run_time=1.0)
        self.play(Circumscribe(fac, color=NV_GREEN), run_time=1.4)
        self.at("But a single chip")
        self.finish()
