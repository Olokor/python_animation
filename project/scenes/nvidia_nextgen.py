"""Chapter 8 - The next generation: Blackwell and Vera Rubin (120 s)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.processor import block, server_rack


def package(scale=1.0):
    die = RoundedRectangle(corner_radius=0.12, width=3.4, height=2.6,
                           stroke_color=NV_GREEN, stroke_width=3,
                           fill_color=BG_PANEL, fill_opacity=1)
    cells = VGroup(*[Square(0.2, stroke_width=1, stroke_color=NV_GREEN,
                            fill_color=NV_GREEN, fill_opacity=0.28)
                     for _ in range(48)]).arrange_in_grid(6, 8, buff=0.06)
    cells.move_to(die)
    hbm_l = VGroup(*[block("HBM", 0.95, 1.0, CYAN, SZ_SMALL)
                     for _ in range(2)]).arrange(DOWN, buff=0.2)
    hbm_l.next_to(die, LEFT, buff=0.2)
    hbm_r = VGroup(*[block("HBM", 0.95, 1.0, CYAN, SZ_SMALL)
                     for _ in range(2)]).arrange(DOWN, buff=0.2)
    hbm_r.next_to(die, RIGHT, buff=0.2)
    base = SurroundingRectangle(VGroup(hbm_l, die, hbm_r), color=GREY,
                                buff=0.25, corner_radius=0.15)
    grp = VGroup(base, die, cells, hbm_l, hbm_r)
    grp.scale(scale)
    return grp


def pill(txt, color, size=SZ_LABEL):
    t = T(txt, size, WHITE, BOLD)
    r = RoundedRectangle(corner_radius=0.2, width=t.width + 0.5,
                         height=t.height + 0.3, stroke_color=color,
                         stroke_width=2, fill_color=color, fill_opacity=0.22)
    t.move_to(r)
    return VGroup(r, t)


class Ch08NextGen(ChapterScene):
    KEY = "ch08"

    def construct(self):
        # --- Blackwell title
        self.at("Let us look at the platform")
        t1 = T("BLACKWELL", 88, NV_GREEN, BOLD)
        t2 = T("NVIDIA's platform for the current AI era", SZ_BODY, GREY)
        tg = VGroup(t1, t2).arrange(DOWN, buff=0.35)
        self.play(Write(t1), run_time=1.4)
        self.play(FadeIn(t2, shift=UP * 0.2), run_time=1.0)
        self.at("Blackwell is not just")
        bar = title_bar("BLACKWELL", NV_GREEN)
        self.play(FadeOut(t2), ReplacementTransform(t1, bar[0]), FadeIn(bar[1]),
                  run_time=1.2)
        self.at("It combines several ideas")
        ideas = T("one platform, several ideas working together", SZ_BODY, WHITE)
        ideas.to_edge(DOWN, buff=0.7)
        self.play(FadeIn(ideas, shift=UP * 0.2), run_time=1.0)

        # --- GPU architecture
        self.at("An advanced GPU architecture")
        self.play(FadeOut(ideas), run_time=0.4)
        pkg = package()
        pkg.shift(DOWN * 0.3)
        self.play(FadeIn(pkg[0]), FadeIn(pkg[1], scale=1.1), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(c) for c in pkg[2]], lag_ratio=0.015),
                  run_time=1.4)
        tc = pkg[2][10:14] + pkg[2][18:22] + pkg[2][26:30]
        tc_lab = T("Tensor Cores: matrix maths", SZ_LABEL, CYAN, BOLD)
        tc_lab.next_to(pkg, DOWN, buff=0.4)
        self.play(*[c.animate.set_fill(CYAN, 0.9).set_stroke(CYAN, 2)
                    for c in tc], Write(tc_lab), run_time=1.6)
        self.at("High-bandwidth memory")
        hbm_lab = T("High-bandwidth memory (HBM)", SZ_LABEL, CYAN, BOLD)
        self.play(FadeOut(tc_lab), FadeIn(pkg[3]), FadeIn(pkg[4]), run_time=1.0)
        hbm_lab.next_to(pkg, DOWN, buff=0.4)
        self.play(Write(hbm_lab), run_time=0.8)
        dots = VGroup(*[Dot(radius=0.07, color=CYAN) for _ in range(4)])
        paths = [Line(pkg[3][0].get_right(), pkg[1].get_left() + RIGHT * 0.2),
                 Line(pkg[3][1].get_right(), pkg[1].get_left() + RIGHT * 0.2),
                 Line(pkg[4][0].get_left(), pkg[1].get_right() + LEFT * 0.2),
                 Line(pkg[4][1].get_left(), pkg[1].get_right() + LEFT * 0.2)]
        for d, p in zip(dots, paths):
            d.move_to(p.get_start())
        self.add(dots)
        self.play(*[MoveAlongPath(d, p, rate_func=linear)
                    for d, p in zip(dots, paths)], run_time=1.2)
        self.play(*[MoveAlongPath(d, p.copy().reverse_points(),
                                  rate_func=linear)
                    for d, p in zip(dots, paths)], run_time=1.2)
        self.play(FadeOut(dots), run_time=0.2)

        # --- NVLink
        self.at("NVLink, a high-speed")
        self.play(FadeOut(hbm_lab), run_time=0.4)
        pkg2 = pkg.copy()
        self.add(pkg2)
        self.play(pkg.animate.scale(0.62).move_to(LEFT * 3.7 + DOWN * 0.5),
                  pkg2.animate.scale(0.62).move_to(RIGHT * 3.7 + DOWN * 0.5),
                  run_time=1.6)
        links = VGroup(*[Line(pkg[0].get_right() + UP * (0.35 - 0.35 * i),
                              pkg2[0].get_left() + UP * (0.35 - 0.35 * i),
                              stroke_color=CYAN, stroke_width=4)
                         for i in range(3)])
        nv = T("NVLink", SZ_BODY, CYAN, BOLD).next_to(links, UP, buff=0.3)
        self.play(Create(links, lag_ratio=0.3), Write(nv), run_time=1.6)
        ld = VGroup(*[Dot(radius=0.07, color=WHITE) for _ in range(3)])
        for i, d in enumerate(ld):
            d.move_to(links[i].get_start())
        self.add(ld)
        self.play(*[MoveAlongPath(d, links[i], rate_func=linear)
                    for i, d in enumerate(ld)], run_time=1.0)
        self.play(*[MoveAlongPath(d, links[i].copy().reverse_points(),
                                  rate_func=linear)
                    for i, d in enumerate(ld)], run_time=1.0)
        self.play(FadeOut(ld), run_time=0.2)

        # --- Networking
        self.at("And high-speed networking")
        sw = block("Network switch", 3.4, 0.8, AMBER, SZ_LABEL)
        sw.move_to(UP * 1.9)
        l1 = Line(sw.get_bottom() + LEFT * 0.8, pkg[0].get_top(),
                  stroke_color=AMBER, stroke_width=3)
        l2 = Line(sw.get_bottom() + RIGHT * 0.8, pkg2[0].get_top(),
                  stroke_color=AMBER, stroke_width=3)
        ext = VGroup(Arrow(sw.get_left(), sw.get_left() + LEFT * 1.8,
                           buff=0.05, color=AMBER, stroke_width=3),
                     Arrow(sw.get_right(), sw.get_right() + RIGHT * 1.8,
                           buff=0.05, color=AMBER, stroke_width=3))
        nl = T("many machines act together", SZ_LABEL, AMBER).to_edge(DOWN,
                                                                      buff=0.5)
        self.play(FadeIn(sw, shift=DOWN * 0.2), Create(l1), Create(l2),
                  run_time=1.4)
        self.play(Create(ext), FadeIn(nl, shift=UP * 0.1), run_time=1.2)

        # --- Why this matters: model does not fit
        self.at("Why does this matter")
        self.play(FadeOut(VGroup(pkg, pkg2, links, nv, sw, l1, l2, ext, nl)),
                  FadeOut(bar), run_time=0.7)
        q = T("WHY DOES THIS MATTER?", SZ_HEAD, WHITE, BOLD).to_edge(UP, buff=0.7)
        self.play(Write(q), run_time=1.0)
        self.at("Because the biggest AI models")
        gbox = RoundedRectangle(corner_radius=0.12, width=2.2, height=2.0,
                                stroke_color=NV_GREEN, stroke_width=3,
                                fill_color=NV_GREEN, fill_opacity=0.12)
        gbox.move_to(LEFT * 4.0 + DOWN * 0.4)
        gl = T("one GPU", SZ_LABEL, NV_GREEN).next_to(gbox, DOWN, buff=0.25)
        model = RoundedRectangle(corner_radius=0.1, width=4.4, height=1.3,
                                 stroke_color=AMBER, stroke_width=3,
                                 fill_color=AMBER, fill_opacity=0.3)
        model.move_to(gbox.get_center() + RIGHT * 1.1)
        ml = T("large model", SZ_LABEL, WHITE, BOLD).move_to(model)
        self.play(FadeIn(gbox), Write(gl), run_time=0.8)
        self.play(FadeIn(model, shift=LEFT * 0.4), Write(ml), run_time=1.2)
        nofit = T("does not fit on one chip", SZ_BODY, RED, BOLD)
        nofit.next_to(model, UP, buff=0.5).shift(RIGHT * 0.3)
        self.play(FadeIn(nofit), model.animate.set_stroke(RED, 4), run_time=1.0)
        self.at("Their work is split")
        self.play(FadeOut(nofit), FadeOut(gbox), FadeOut(gl), FadeOut(model),
                  FadeOut(ml), run_time=0.6)
        gpus = VGroup(*[RoundedRectangle(corner_radius=0.1, width=1.5,
                                         height=1.4, stroke_color=NV_GREEN,
                                         stroke_width=2, fill_color=NV_GREEN,
                                         fill_opacity=0.12)
                        for _ in range(4)]).arrange(RIGHT, buff=0.4)
        gpus.shift(DOWN * 0.4 + RIGHT * 0.5)
        pieces = VGroup(*[Rectangle(width=1.1, height=0.9, stroke_width=0,
                                    fill_color=c, fill_opacity=0.85)
                          for c in [AMBER, CYAN, BLUE, NV_GREEN]])
        for p in pieces:
            p.move_to(LEFT * 5.2 + DOWN * 0.4)
        self.add(pieces)
        self.play(FadeIn(gpus), run_time=0.8)
        self.play(*[p.animate.move_to(g.get_center())
                    for p, g in zip(pieces, gpus)], run_time=1.6)
        sp = T("split across GPUs, and across whole server racks", SZ_BODY,
               WHITE).next_to(gpus, DOWN, buff=0.7)
        self.play(FadeIn(sp, shift=UP * 0.2), run_time=1.0)

        # --- Vera Rubin
        self.at("The next step is Vera Rubin")
        self.play(FadeOut(VGroup(gpus, pieces, sp, q)), run_time=0.7)
        vr = T("VERA RUBIN", 88, CYAN, BOLD)
        self.play(Write(vr), run_time=1.4)
        self.at("On November 17, 2026")
        vr2 = T("VERA RUBIN", SZ_HEAD, CYAN, BOLD).to_edge(UP, buff=0.5)
        self.play(ReplacementTransform(vr, vr2), run_time=0.8)
        badge = pill("NVL72 systems began shipping", NV_GREEN, SZ_BODY)
        badge.move_to(UP * 0.7)
        src = T("reported by NVIDIA on November 17, 2026", SZ_LABEL, GREY)
        src.next_to(badge, DOWN, buff=0.35)
        self.play(FadeIn(badge, scale=0.8), run_time=1.0)
        self.play(FadeIn(src, shift=UP * 0.1), run_time=0.8)
        self.at("It helps to understand")
        notc = T("a platform, not one standalone graphics card", SZ_BODY, WHITE,
                 BOLD)
        notc.next_to(src, DOWN, buff=0.9)
        self.play(Write(notc), run_time=1.8)
        self.at("It brings together")
        self.play(FadeOut(badge), FadeOut(src), FadeOut(notc), run_time=0.6)
        names = ["GPU compute", "CPU coordination", "Memory", "Networking",
                 "Power efficiency", "Rack-scale architecture"]
        hub = VGroup(Circle(radius=1.05, stroke_color=CYAN, stroke_width=3,
                            fill_color=CYAN, fill_opacity=0.12),
                     T("Vera Rubin\nplatform", SZ_LABEL + 2, WHITE, BOLD))
        hub[1].move_to(hub[0])
        hub.shift(DOWN * 0.3)
        chips = VGroup()
        for i, n in enumerate(names):
            a = PI / 2 + i * TAU / 6
            c = block(n, 3.9, 0.8, NV_GREEN if i % 2 == 0 else CYAN, SZ_LABEL)
            c.move_to(hub.get_center() + np.array([4.6 * np.cos(a),
                                                   2.4 * np.sin(a), 0]))
            chips.add(c)
        spokes = VGroup(*[Line(hub.get_center(), c.get_center(),
                               stroke_color=GREY, stroke_width=2,
                               stroke_opacity=0.5) for c in chips])
        self.add(spokes)
        self.play(FadeIn(hub, scale=0.8), run_time=0.8)
        self.bring_to_front(hub)
        self.play(LaggedStart(*[FadeIn(c, scale=0.85) for c in chips],
                              lag_ratio=0.5), run_time=4.0)

        # --- Rack
        self.at("Picture a rack")
        self.play(FadeOut(VGroup(hub, spokes, chips)), FadeOut(vr2),
                  run_time=0.7)
        rk = server_rack(units=8, w=3.2, h=0.42, color=CYAN)
        rk.scale(1.15).shift(DOWN * 0.1)
        for i, row in enumerate(rk[1]):
            col = NV_GREEN if i % 2 == 0 else BLUE
            row[0].set_stroke(col, 2).set_fill(col, 0.28)
        rl = T("RACK-SCALE SYSTEM", SZ_LABEL, WHITE, BOLD).next_to(rk, UP,
                                                                   buff=0.25)
        leg = VGroup(
            VGroup(Square(0.25, stroke_width=0, fill_color=NV_GREEN,
                          fill_opacity=0.8), T("GPU trays", SZ_LABEL)).arrange(
                RIGHT, buff=0.2),
            VGroup(Square(0.25, stroke_width=0, fill_color=BLUE,
                          fill_opacity=0.8), T("CPU trays", SZ_LABEL)).arrange(
                RIGHT, buff=0.2)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        leg.move_to(RIGHT * 5.0 + UP * 2.4)
        self.play(FadeIn(rk, shift=UP * 0.3), Write(rl), run_time=1.6)
        self.play(FadeIn(leg), run_time=0.8)
        self.at("Dozens of GPUs, paired")
        gl_rows = [rk[1][i] for i in range(0, 8, 2)]
        cl_rows = [rk[1][i] for i in range(1, 8, 2)]
        fab = VGroup(*[Line(rk[0].get_left() + LEFT * 0.0 + UP * (1.6 - 0.45 * i),
                            rk[0].get_right() + UP * (1.6 - 0.45 * i),
                            stroke_color=CYAN, stroke_width=1.5,
                            stroke_opacity=0.5) for i in range(8)])
        self.play(LaggedStart(*[Indicate(r[0], color=CYAN, scale_factor=1.04)
                                for r in rk[1]], lag_ratio=0.15), run_time=2.4)
        one = T("wired together to behave like a single machine", SZ_LABEL, CYAN)
        one.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(one, shift=UP * 0.1), run_time=0.8)
        self.at("When a very large model")
        self.play(FadeOut(one), run_time=0.3)
        req = Arrow(LEFT * 6.2 + DOWN * 0.1, rk.get_left() + LEFT * 0.1,
                    buff=0.05, color=AMBER, stroke_width=4)
        rq = T("request", SZ_LABEL, AMBER).next_to(req, UP, buff=0.1)
        self.play(Create(req), Write(rq), run_time=1.0)
        fan = VGroup(*[Dot(radius=0.08, color=AMBER) for _ in gl_rows])
        for d in fan:
            d.move_to(req.get_end())
        self.add(fan)
        self.play(*[d.animate.move_to(r[0].get_center())
                    for d, r in zip(fan, gl_rows)], run_time=1.4)
        self.play(*[r[0].animate.set_fill(NV_GREEN, 0.7) for r in gl_rows],
                  run_time=0.8)
        res = Arrow(rk.get_right() + RIGHT * 0.1, RIGHT * 3.6 + UP * 0.1,
                    buff=0.05, color=NV_GREEN, stroke_width=4)
        rs = T("answer", SZ_LABEL, NV_GREEN).next_to(res, UP, buff=0.1)
        self.play(*[d.animate.move_to(rk.get_right()) for d in fan],
                  run_time=1.0)
        self.play(FadeOut(fan), Create(res), Write(rs), run_time=1.0)

        # --- Not every app needs it
        self.at("Of course, not every")
        self.play(FadeOut(VGroup(rk, rl, leg, req, rq, res, rs)), run_time=0.7)
        sizes = [("Phone", 0.9), ("Laptop", 1.3), ("Single GPU", 1.9),
                 ("Rack-scale", 3.3)]
        cols = [BLUE, BLUE, NV_GREEN, CYAN]
        blocks = VGroup()
        for (n, h), c in zip(sizes, cols):
            r = RoundedRectangle(corner_radius=0.1, width=2.3, height=h,
                                 stroke_color=c, stroke_width=2, fill_color=c,
                                 fill_opacity=0.18)
            t = T(n, SZ_LABEL, WHITE, BOLD).move_to(r)
            blocks.add(VGroup(r, t))
        blocks.arrange(RIGHT, buff=0.6, aligned_edge=DOWN).shift(DOWN * 0.5)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in blocks],
                              lag_ratio=0.3), run_time=2.0)
        self.at("Many useful models run")
        br = Brace(VGroup(blocks[0], blocks[1], blocks[2]), DOWN, color=NV_GREEN)
        brl = T("many useful models run here", SZ_LABEL, NV_GREEN).next_to(
            br, DOWN, buff=0.2)
        self.play(GrowFromCenter(br), Write(brl), run_time=1.6)
        self.at("Rack-scale systems are built")
        br2 = Brace(blocks[3], DOWN, color=CYAN)
        br2l = T("largest training jobs,\nbusiest services", SZ_LABEL, CYAN)
        br2l.next_to(br2, DOWN, buff=0.2)
        self.play(GrowFromCenter(br2), Write(br2l), run_time=1.6)
        self.at("Bigger machines bring")
        bg = T("Bigger machines bring bigger challenges", SZ_HEAD, AMBER, BOLD)
        bg.to_edge(UP, buff=0.8)
        self.play(Write(bg), run_time=1.6)
        self.finish()
