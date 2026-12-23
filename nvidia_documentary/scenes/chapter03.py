"""Chapter 3: The NV1 Disaster."""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *


class CH03_TITLE(DocScene):
    SHOW_CHROME = False

    def build(self):
        chapter_card(self, 3, "The NV1 Disaster")


def speaker_icon(s=1.0):
    b = Polygon([-0.2, -0.1, 0], [-0.05, -0.1, 0], [0.12, -0.25, 0], [0.12, 0.25, 0], [-0.05, 0.1, 0], [-0.2, 0.1, 0],
                fill_color=WHITE_, fill_opacity=1, stroke_width=0)
    w = VGroup(*[Arc(radius=r, start_angle=-0.7, angle=1.4).set_stroke(WHITE_, 3).move_arc_center_to([0.12, 0, 0])
                 for r in (0.14, 0.26)])
    return VGroup(b, w).scale(s)


def old_card(w=4.6, text="Diamond Edge 3D"):
    """Mid-90s add-in card: bare PCB, one big chip, ports on the bracket."""
    h = w * 0.42
    pcb = RoundedRectangle(width=w, height=h, corner_radius=0.05, fill_color="#14532D", fill_opacity=1,
                           stroke_color="#1F7A44", stroke_width=2)
    tr = traces(16, w * 0.9, h * 0.8, 6, "#7FD19B", 0.3).move_to(pcb)
    c = chip(h * 0.5, "NV1", GREEN, 8, 2).move_to(pcb.get_center() + LEFT * w * 0.12)
    small = VGroup(*[Rectangle(width=0.28, height=0.16, fill_color="#0E1114", fill_opacity=1, stroke_color="#59636E",
                               stroke_width=1) for _ in range(6)]).arrange_in_grid(2, 3, buff=0.12)
    small.move_to(pcb.get_center() + RIGHT * w * 0.28 + UP * h * 0.12)
    fingers = VGroup(*[Rectangle(width=w * 0.016, height=h * 0.1, fill_color=GOLDPIN, fill_opacity=1, stroke_width=0)
                       for _ in range(20)]).arrange(RIGHT, buff=w * 0.01).next_to(pcb, DOWN, buff=0).shift(RIGHT * w * 0.05)
    br = Rectangle(width=w * 0.03, height=h * 1.2, fill_color="#9AA3AD", fill_opacity=1, stroke_width=0
                   ).next_to(pcb, LEFT, buff=0)
    ports = VGroup(*[RoundedRectangle(width=0.22, height=0.3, corner_radius=0.04, fill_color="#30363D", fill_opacity=1,
                                      stroke_width=0) for _ in range(3)]).arrange(DOWN, buff=0.1).next_to(br, LEFT, buff=0)
    lab = T(text, 15, WHITE_, BOLD).move_to(pcb.get_corner(UR) + LEFT * 1.0 + DOWN * 0.25)
    g = VGroup(fingers, pcb, tr, br, ports, small, c, lab)
    g.chip = c
    return g


class CH03_SC01(DocScene):
    def build(self):
        yr = tag("1995").move_to([-5.6, 2.75, 0])
        # blueprint
        bp = panel(5.2, 5.0, 0.1, "#0D1B2A", "#2C4A6B").move_to([-3.2, -0.3, 0])
        grid = VGroup(*[Line([-5.8 + 0.4 * i, -2.8, 0], [-5.8 + 0.4 * i, 2.2, 0]) for i in range(1, 13)],
                      *[Line([-5.8, -2.8 + 0.4 * i, 0], [-0.6, -2.8 + 0.4 * i, 0]) for i in range(1, 13)]
                      ).set_stroke(BLUE_, 1, opacity=0.14)
        outline = Square(2.6).set_stroke(BLUE_, 3).move_to(bp)
        inner = Square(1.8).set_stroke(BLUE_, 2).move_to(bp)
        pins = VGroup(*[Line(ORIGIN, d * 0.3).set_stroke(BLUE_, 2).move_to(bp.get_center() + d * 1.45 + n * o)
                        for d, n in ((UP, RIGHT), (DOWN, RIGHT), (LEFT, UP), (RIGHT, UP))
                        for o in np.linspace(-1.1, 1.1, 8)])
        blocks = VGroup(*[Rectangle(width=w, height=h).set_stroke(BLUE_, 2).move_to(bp.get_center() + np.array([x, y, 0]))
                          for w, h, x, y in ((0.8, 0.7, -0.4, 0.45), (0.7, 0.7, 0.45, 0.45), (0.8, 0.8, -0.4, -0.4),
                                             (0.7, 0.8, 0.45, -0.4))])
        eng = engineer(0, 0.8).stand([1.6, -3.1, 0]).look(-1)
        eng.pose_arm(L_, 75)
        dim = label("NV1 design", 16, BLUE_).move_to(bp.get_corner(UL) + [0.9, -0.3, 0])
        self.play(FadeIn(bp), FadeIn(grid), FadeIn(yr), FadeIn(eng, shift=LEFT * 0.3), FadeIn(dim), run_time=0.8)
        self.play(Create(outline), run_time=0.9)
        self.play(Create(inner), LaggedStart(*[Create(p) for p in pins], lag_ratio=0.03), run_time=1.2)
        self.play(LaggedStart(*[Create(b) for b in blocks], lag_ratio=0.25), eng.talking(1.6, 20, L_), run_time=1.6)
        self.at(0.22)
        # real chip + everything it tried to do
        c = chip(2.6, "NV1", GREEN, 10, 2).move_to(bp)
        self.play(FadeOut(VGroup(outline, inner, pins, blocks, grid, dim)), FadeIn(c, scale=0.9),
                  bp.animate.set_fill("#10151A").set_stroke(LINE), FadeOut(eng, shift=RIGHT * 0.5), run_time=0.9)
        feats = [("2D graphics", VGroup(panel(0.7, 0.5, 0.06, "#E9ECEF", "#9AA3AD"),
                                        Rectangle(width=0.7, height=0.12, fill_color=BLUE_, fill_opacity=1,
                                                  stroke_width=0).shift(UP * 0.19))),
                 ("3D graphics", cube_solid(color=GREEN, size=0.22, sw=1)),
                 ("Sound", speaker_icon(1.1)),
                 ("Game controller port", gamepad(0.8))]
        rows = VGroup()
        for i, (name, ic) in enumerate(feats):
            y = 1.9 - i * 1.2
            if isinstance(ic, Solid3D):
                ic.place([2.2, y, 0])
            else:
                ic.move_to([2.2, y, 0])
            t = T(name, 22, WHITE_, BOLD).move_to([3.0, y, 0], aligned_edge=LEFT)
            ln = wire([c.get_right() + UP * (0.6 - 0.4 * i), [0.6, 0.6 - 0.4 * i + c.get_center()[1], 0], [1.2, y, 0],
                       [1.6, y, 0]], GREEN, 2, 0.7)
            rows.add(VGroup(ln, ic, t))
        for i, r in enumerate(rows):
            self.at(0.28 + 0.085 * i)
            self.play(Create(r[0]), FadeIn(r[1], scale=0.6), FadeIn(r[2], shift=RIGHT * 0.2), run_time=0.7)
        one = label("all on a single chip", 19, GREEN_L).next_to(bp, DOWN, buff=0.2)
        self.play(FadeIn(one), Indicate(c, color=GREEN_L, scale_factor=1.05), run_time=0.9)
        self.at(0.66)
        self.wipe()
        # the board it shipped on
        card = old_card(5.4).move_to([-1.0, 0.5, 0])
        pad = gamepad(1.5).move_to([-5.6, -1.9, 0])
        cord = VMobject().set_points_smoothly([pad.get_top(), [-5.4, -0.6, 0], [-4.6, 0.3, 0], card[4].get_left()]
                                              ).set_stroke(GREY_, 3)
        sold = label("sold as the Diamond Edge 3D", 19).next_to(card, DOWN, buff=0.45)
        self.play(FadeIn(card, shift=UP * 0.4), run_time=0.8)
        self.play(FadeIn(pad, shift=RIGHT * 0.3), Create(cord), FadeIn(sold), run_time=0.9)
        self.at(0.84)
        crack = wire([card.chip.get_corner(UL) + [0.1, -0.05, 0], card.chip.get_center() + [-0.15, 0.2, 0],
                      card.chip.get_center() + [0.1, 0.0, 0], card.chip.get_center() + [-0.05, -0.25, 0],
                      card.chip.get_corner(DR) + [-0.1, 0.1, 0]], RED_, 5)
        warn = headline("Built on one decision", 34, RED_).move_to([3.4, 2.6, 0])
        self.play(Create(crack), FadeIn(warn, shift=DOWN * 0.2), run_time=0.8)
        self.play(Wiggle(card.chip, scale_value=1.05), run_time=max(0.4, self.left() - 0.5))


class CH03_SC02(DocScene):
    def build(self):
        # a surface made of simple shapes
        obj = ico_solid(color=GREY_L, size=1.5, dark="#20262C", stroke=WHITE_).place([0, 0.2, 0])
        cap = label("every 3D surface is built from simple shapes", 20).move_to([0, -2.6, 0])
        self.play(FadeIn(obj), FadeIn(cap), run_time=0.8)
        obj.spin(1.0, 0.3)
        self.at(0.2)
        obj.clear_updaters()
        self.play(FadeOut(obj), FadeOut(cap), run_time=0.5)
        # left: triangles
        lt = title_block("EVERYONE ELSE", "Triangles", size=36, align=ORIGIN).move_to([-3.6, 2.6, 0])
        rt = title_block("NVIDIA NV1", "Curved patches", size=36, align=ORIGIN).move_to([3.6, 2.6, 0])
        div = DashedLine([0, 3.2, 0], [0, -3.3, 0], dash_length=0.12).set_stroke(GREY_D, 2)
        tri = Triangle(fill_color=GREEN_D, fill_opacity=0.8, stroke_color=GREEN, stroke_width=3).scale(0.8
                                                                                                  ).move_to([-3.6, 0.3, 0])
        ts = tri_sphere(1.5, 5, 10).move_to([-3.6, 0.2, 0])
        tc = VGroup(T("many flat pieces", 20, WHITE_, BOLD), T("simple to calculate", 16, GREY_)).arrange(DOWN, buff=0.1
                                                                                                    ).move_to([-3.6, -2.2, 0])
        self.play(FadeIn(lt, shift=DOWN * 0.2), Create(div), DrawBorderThenFill(tri), run_time=1.0)
        self.play(FadeOut(tri, scale=0.3), LaggedStart(*[FadeIn(t, scale=0.6) for t in ts], lag_ratio=0.02),
                  run_time=2.0)
        self.play(FadeIn(tc), run_time=0.5)
        self.at(0.5)
        # right: one curved patch
        P0, P1, P2, P3 = [np.array(p) for p in ([2.5, -0.6, 0], [4.7, -0.6, 0], [4.7, 1.1, 0], [2.5, 1.1, 0])]
        flat = Polygon(P0, P1, P2, P3, fill_color="#12304A", fill_opacity=0.8, stroke_color=BLUE_, stroke_width=3)
        curved = VMobject(fill_color="#12304A", fill_opacity=0.8, stroke_color=BLUE_, stroke_width=3)
        curved.append_points(ArcBetweenPoints(P0, P1, angle=0.7).points)
        curved.append_points(ArcBetweenPoints(P1, P2, angle=0.7).points)
        curved.append_points(ArcBetweenPoints(P2, P3, angle=0.7).points)
        curved.append_points(ArcBetweenPoints(P3, P0, angle=0.7).points)
        hd = VGroup(*[Dot(p, radius=0.07, color=WHITE_) for p in (P0, P1, P2, P3)])
        self.play(FadeIn(rt, shift=DOWN * 0.2), DrawBorderThenFill(flat), FadeIn(hd), run_time=0.9)
        self.play(Transform(flat, curved), run_time=1.2)
        self.play(Transform(flat, Polygon(P0, P1, P2, P3, fill_color="#12304A", fill_opacity=0.8, stroke_color=BLUE_,
                                          stroke_width=3)), run_time=0.6)
        self.play(Transform(flat, curved), run_time=0.6)
        ps = patch_sphere(1.5).move_to([3.6, 0.2, 0])
        pc = VGroup(T("a few smooth pieces", 20, WHITE_, BOLD), T("elegant, but unusual", 16, GREY_)).arrange(
            DOWN, buff=0.1).move_to([3.6, -2.2, 0])
        self.at(0.72)
        self.play(FadeOut(hd), ReplacementTransform(flat, ps[0]), FadeIn(ps[1]), Create(ps[2]), run_time=1.3)
        self.play(FadeIn(pc), run_time=0.5)
        self.at(0.88)
        n1 = tag("dozens of triangles", GREEN).next_to(ts, DOWN, buff=0.15)
        n2 = tag("a handful of patches", BLUE_).next_to(ps, DOWN, buff=0.15)
        self.play(FadeIn(n1, scale=0.8), FadeIn(n2, scale=0.8), tc.animate.shift(DOWN * 0.35), pc.animate.shift(DOWN * 0.35),
                  run_time=0.7)
        self.play(n2.animate.scale(1.08), rate_func=there_and_back, run_time=max(0.4, self.left() - 0.5))


def game_box(i):
    cols = [PURPLE_, AMBER, TEAL_, RED_, BLUE_]
    b = RoundedRectangle(width=0.8, height=1.0, corner_radius=0.06, fill_color=cols[i % 5], fill_opacity=1,
                         stroke_color=WHITE_, stroke_width=1.5)
    t = Triangle(fill_color=WHITE_, fill_opacity=0.9, stroke_width=0).scale(0.2).move_to(b.get_center() + UP * 0.1)
    l = T("GAME", 11, WHITE_, BOLD).move_to(b.get_bottom() + UP * 0.18)
    return VGroup(b, t, l)


class CH03_SC03(DocScene):
    def build(self):
        # the standard
        std = VGroup(panel(3.6, 3.4, 0.2, "#12202E", BLUE_, 2.5), T("Direct3D", 30, WHITE_, BOLD).shift(UP * 1.15),
                     T("Microsoft's standard for Windows games", 13, GREY_L).shift(UP * 0.7),
                     Triangle(stroke_color=GREEN, stroke_width=5, fill_color=BG, fill_opacity=1).scale(0.7).shift(DOWN * 0.45)
                     ).move_to([0, 0.6, 0])
        self.play(FadeIn(std, scale=0.85), run_time=0.9)
        self.play(Indicate(std[3], color=GREEN_L, scale_factor=1.15), run_time=0.9)
        games = VGroup(*[game_box(i).move_to([-5.9, 2.2 - i * 1.15, 0]) for i in range(5)])
        chips_ = VGroup(*[chip(0.85, n, c, 6, i, die=False, text_size=12).move_to([5.6, 2.0 - i * 1.3, 0])
                          for i, (n, c) in enumerate((("3dfx", RED_), ("ATI", AMBER), ("S3", BLUE_), ("Rendition", TEAL_)))])
        self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.4) for g in games], lag_ratio=0.12),
                  LaggedStart(*[FadeIn(c, shift=LEFT * 0.4) for c in chips_], lag_ratio=0.12), run_time=1.5)
        l1 = VGroup(*[wire([g.get_right(), std.get_left() + UP * (0.8 - 0.4 * i)], GREEN, 2, 0.6) for i, g in enumerate(games)])
        l2 = VGroup(*[wire([std.get_right() + UP * (0.6 - 0.4 * i), c.get_left()], GREEN, 2, 0.6) for i, c in enumerate(chips_)])
        self.play(LaggedStart(*[Create(l) for l in l1], lag_ratio=0.1), LaggedStart(*[Create(l) for l in l2], lag_ratio=0.1),
                  run_time=1.4)
        fl = [Flow(l, 2, GREEN_L, 0.6, 0.045) for l in list(l1) + list(l2)]
        self.add(*fl)
        gl = label("game studios", 15).next_to(games, DOWN, buff=0.15)
        cl = label("rival chips", 15).next_to(chips_, DOWN, buff=0.15)
        self.play(FadeIn(gl), FadeIn(cl), run_time=0.4)
        self.at(0.38)
        # NV1 does not fit
        nv = chip(1.3, "NV1", GREEN, 8, 2).move_to([0, -3.0, 0])
        plug = Circle(radius=0.3, fill_color=BLUE_, fill_opacity=0.9, stroke_color=WHITE_, stroke_width=2
                      ).next_to(nv, UP, buff=0.05)
        g = VGroup(nv, plug)
        g.shift(DOWN * 1.6)
        self.play(g.animate.shift(UP * 1.6), run_time=0.8)
        for _ in range(2):
            self.play(g.animate.shift(UP * 0.5), run_time=0.25, rate_func=rate_functions.ease_in_quad)
            self.play(g.animate.shift(DOWN * 0.5), Flash(std[3].get_bottom() + DOWN * 0.1, color=RED_, flash_radius=0.3,
                                                          line_length=0.15), run_time=0.4)
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 8).scale(0.35).move_to(plug)
        nt = label("speaks a different language", 17, RED_).next_to(nv, RIGHT, buff=0.3)
        self.play(Create(x), FadeIn(nt), run_time=0.6)
        self.at(0.64)
        for f in fl:
            f.clear_updaters()
        self.wipe()
        # roadmap collapses
        road = Line([-6, -1.2, 0], [6, -1.2, 0]).set_stroke(GREY_D, 4)
        cards = VGroup(*[VGroup(panel(2.6, 1.6, 0.14), T(n, 30, WHITE_, BOLD).shift(UP * 0.2),
                                T(s, 13, GREY_).shift(DOWN * 0.4)).move_to([x, 0.0, 0])
                         for n, s, x in (("NV1", "curved surfaces", -4.0), ("NV2", "curved surfaces, console", 0.0),
                                         ("NV3", "to be decided", 4.0))])
        posts = VGroup(*[Line(c.get_bottom(), c.get_bottom() + DOWN * 0.4).set_stroke(GREY_D, 4) for c in cards])
        head = headline("The roadmap", 34).move_to([0, 2.7, 0])
        sales = wire([(-5.8, 2.2, 0), (-5.0, 2.3, 0), (-4.4, 2.0, 0), (-3.8, 1.5, 0), (-3.2, 1.3, 0)], RED_, 4)
        sl = label("NV1 sales", 15, RED_).next_to(sales, RIGHT, buff=0.15)
        self.play(Create(road), FadeIn(head), LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.2),
                  FadeIn(posts), run_time=1.3)
        eng = VGroup(engineer(1, 0.75).stand([-1.6, -3.4, 0]), engineer(2, 0.75).stand([0.2, -3.4, 0]))
        self.play(Create(sales), FadeIn(sl), FadeIn(eng, shift=UP * 0.3), run_time=0.9)
        eng[0].mood("shock"); eng[1].mood("worried")
        self.play(Rotate(cards[0], -0.5, about_point=cards[0].get_corner(DR)), cards[0][0].animate.set_stroke(RED_),
                  FadeOut(posts[0]), run_time=0.6, rate_func=rate_functions.ease_in_quad)
        self.play(cards[0].animate.shift(DOWN * 3.5).rotate(-0.6).set_opacity(0),
                  Rotate(cards[1], 0.45, about_point=cards[1].get_corner(DL)), cards[1][0].animate.set_stroke(RED_),
                  FadeOut(posts[1]), run_time=0.8, rate_func=rate_functions.ease_in_quad)
        self.play(cards[1].animate.shift(DOWN * 3.5).rotate(0.6).set_opacity(0), Wiggle(cards[2]), eng[0].hop(0.1),
                  eng[1].raise_arm(R_, 130), run_time=0.9)
        q = T("?", 60, AMBER, BOLD).next_to(cards[2], UP, buff=0.15)
        self.play(FadeIn(q, scale=1.5), run_time=max(0.4, self.left() - 0.5))


def console(w=2.4):
    b = RoundedRectangle(width=w, height=w * 0.3, corner_radius=0.1, fill_color="#E9ECEF", fill_opacity=1,
                         stroke_color="#9AA3AD", stroke_width=2)
    lid = Circle(radius=w * 0.11, stroke_color="#9AA3AD", stroke_width=2, fill_color="#D5D9DD", fill_opacity=1
                 ).move_to(b.get_center() + UP * 0.02)
    led = Dot(b.get_left() + RIGHT * 0.25, radius=0.05, color=AMBER)
    ports = VGroup(*[RoundedRectangle(width=0.25, height=0.1, corner_radius=0.03, fill_color="#56606A", fill_opacity=1,
                                      stroke_width=0) for _ in range(4)]).arrange(RIGHT, buff=0.1).move_to(
        b.get_bottom() + UP * 0.12)
    return VGroup(b, lid, led, ports)


class CH03_SC04(DocScene):
    def build(self):
        con = console(3.0).move_to([-4.0, 1.4, 0])
        ct = label("Sega's next console", 17).next_to(con, DOWN, buff=0.2)
        doc = document(1.5, 1.9, 6, "CONTRACT").move_to([-0.3, 1.5, 0])
        nv2 = chip(1.6, "NV2", BLUE_, 8, 5).move_to([3.6, 1.5, 0])
        a1 = arrow(con.get_right() + RIGHT * 0.1, doc.get_left() + LEFT * 0.1, GREY_)
        a2 = arrow(doc.get_right() + RIGHT * 0.1, nv2.get_left() + LEFT * 0.2, GREY_)
        pbg = RoundedRectangle(width=2.4, height=0.2, corner_radius=0.01, fill_color=PANEL_L, fill_opacity=1, stroke_width=0
                               ).next_to(nv2, DOWN, buff=0.35)
        pb = Rectangle(width=0.1, height=0.2, fill_color=BLUE_, fill_opacity=1, stroke_width=0
                       ).align_to(pbg, LEFT).align_to(pbg, DOWN)
        pl = label("in development: curved surfaces again", 14).next_to(pbg, DOWN, buff=0.12)
        self.play(FadeIn(con, shift=UP * 0.3), FadeIn(ct), run_time=0.8)
        self.play(GrowArrow(a1), FadeIn(doc, shift=LEFT * 0.3), run_time=0.7)
        self.play(GrowArrow(a2), FadeIn(nv2, scale=0.7), FadeIn(pbg), FadeIn(pb), FadeIn(pl), run_time=0.8)
        self.play(pb.animate.stretch_to_fit_width(1.3, about_edge=LEFT), run_time=2.0)
        self.at(0.36)
        halt = VGroup(RegularPolygon(8, fill_color=RED_, fill_opacity=1, stroke_color=WHITE_, stroke_width=3).scale(0.42),
                      T("!", 34, WHITE_, BOLD)).move_to(nv2.get_corner(UR))
        self.play(FadeIn(halt, scale=1.6), pb.animate.set_fill(RED_), Wiggle(nv2, scale_value=1.06), run_time=0.8)
        dead = label("a dead end", 18, RED_, BOLD).next_to(halt, RIGHT, buff=0.15)
        self.play(FadeIn(dead), run_time=0.4)
        # the dilemma
        j = jensen(0.85).stand([0, -3.3, 0])
        j.mood("worried")
        self.at(0.5)
        self.play(FadeIn(j, shift=UP * 0.3), run_time=0.6)
        pL = VGroup(panel(4.4, 1.7, 0.16, "#241416", RED_), T("Finish the chip", 22, WHITE_, BOLD).shift(UP * 0.38),
                    T("and ship the wrong technology", 15, GREY_L).shift(DOWN * 0.05),
                    T("the company fails slowly", 15, RED_, BOLD).shift(DOWN * 0.45)).move_to([-4.3, -1.9, 0])
        pR = VGroup(panel(4.4, 1.7, 0.16, "#241416", RED_), T("Stop the project", 22, WHITE_, BOLD).shift(UP * 0.38),
                    T("and Sega does not pay", 15, GREY_L).shift(DOWN * 0.05),
                    T("the company fails now", 15, RED_, BOLD).shift(DOWN * 0.45)).move_to([4.3, -1.9, 0])
        aL = arrow(j.get_left() + UP * 0.3, pL.get_right() + RIGHT * 0.1, RED_)
        aR = arrow(j.get_right() + UP * 0.3, pR.get_left() + LEFT * 0.1, RED_)
        self.play(GrowArrow(aL), FadeIn(pL, shift=LEFT * 0.3), j.raise_arm(L_, 60), run_time=0.9)
        self.at(0.74)
        self.play(GrowArrow(aR), FadeIn(pR, shift=RIGHT * 0.3), j.raise_arm(R_, 60), run_time=0.9)
        self.play(j.raise_arm(L_, -60), j.raise_arm(R_, -60), run_time=0.5)
        self.play(j.nod(0.8), run_time=max(0.4, self.left() - 0.5))


def bubble(w, h, tail=-1, color=PANEL_L):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.22, fill_color=color, fill_opacity=1, stroke_color=LINE,
                         stroke_width=1.5)
    t = Polygon([tail * w * 0.25, -h / 2 + 0.02, 0], [tail * w * 0.12, -h / 2 + 0.02, 0], [tail * w * 0.3, -h / 2 - 0.3, 0],
                fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(t, b)


class CH03_SC05(DocScene):
    def build(self):
        fl = floor_line(FW, -3.0)
        j = jensen(1.05).stand([-3.4, -3.0, 0]).look(1)
        ir = Person(skin="#EBC9A5", hair="#9AA0A6", top="#1F2A36", legs="#1A2330", tie=RED_, glasses=True, scale=1.05
                    ).stand([3.4, -3.0, 0]).look(-1)
        n1 = T("Jensen Huang", 15, GREY_L).next_to(j, DOWN, buff=0.12)
        n2 = VGroup(T("Shoichiro Irimajiri", 15, GREY_L), T("Sega", 13, GREY_)).arrange(DOWN, buff=0.04).next_to(ir, DOWN, buff=0.1)
        VGroup(n1, n2).shift(UP * 0.0)
        tbl = VGroup(RoundedRectangle(width=3.0, height=0.14, corner_radius=0.05, fill_color="#5A4A3E", fill_opacity=1,
                                      stroke_width=0).move_to([0, -1.9, 0]),
                     Rectangle(width=0.16, height=1.05, fill_color="#3A2F27", fill_opacity=1, stroke_width=0).move_to([0, -2.47, 0]))
        self.play(Create(fl), FadeIn(j, shift=RIGHT * 0.4), FadeIn(ir, shift=LEFT * 0.4), FadeIn(tbl), run_time=0.9)
        self.play(FadeIn(n1), FadeIn(n2), run_time=0.4)
        # three things he says
        b1 = bubble(3.6, 1.3, -1).move_to([-2.4, 1.1, 0])
        i1 = VGroup(patch_sphere(0.36), VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 6).scale(0.3)).move_to(
            b1[1].get_left() + RIGHT * 0.7)
        t1 = VGroup(T("Our approach", 17, WHITE_, BOLD), T("is wrong.", 17, WHITE_, BOLD)).arrange(DOWN, buff=0.06,
                                                                                               aligned_edge=LEFT)
        t1.next_to(i1, RIGHT, buff=0.3)
        self.play(FadeIn(b1, scale=0.8), FadeIn(i1), FadeIn(t1), j.talking(1.8, 28, R_), run_time=1.8)
        self.at(0.24)
        t2 = VGroup(T("Find another", 17, WHITE_, BOLD), T("partner.", 17, WHITE_, BOLD)).arrange(DOWN, buff=0.06,
                                                                                              aligned_edge=LEFT)
        i2 = console(0.9).move_to(i1)
        t2.next_to(i2, RIGHT, buff=0.25)
        self.play(FadeOut(i1), FadeOut(t1), FadeIn(i2), FadeIn(t2), j.talking(1.6, 28, R_), run_time=1.6)
        self.play(ir.nod(), run_time=0.5)
        self.at(0.42)
        t3 = VGroup(T("But we need", 17, GOLD_, BOLD), T("you to pay.", 17, GOLD_, BOLD)).arrange(DOWN, buff=0.06,
                                                                                              aligned_edge=LEFT)
        i3 = coin_stack(3, 0.5).move_to(i1)
        t3.next_to(i3, RIGHT, buff=0.3)
        self.play(FadeOut(i2), FadeOut(t2), FadeIn(i3), FadeIn(t3), j.talking(1.8, 34, both=True), run_time=1.8)
        ir.mood("shock")
        self.play(ir.hop(0.06), run_time=0.4)
        self.at(0.58)
        ir.mood("neutral")
        # contract becomes an investment
        doc = document(1.3, 1.6, 5, "CONTRACT").move_to([0, -1.0, 0])
        self.play(FadeOut(VGroup(b1, i3, t3)), FadeIn(doc, shift=UP * 0.3), run_time=0.6)
        cert = VGroup(panel(3.6, 2.0, 0.1, "#F3E9C6", GOLD_, 3), T("$5,000,000", 34, "#3A2F12", BOLD).shift(UP * 0.25),
                      T("INVESTMENT IN NVIDIA", 13, "#6B5A22", BOLD).shift(DOWN * 0.3),
                      T("Sega", 13, "#6B5A22").shift(DOWN * 0.62)).move_to([0, 1.3, 0])
        self.play(ReplacementTransform(doc, cert[0]), FadeIn(cert[1:], shift=UP * 0.2), ir.raise_arm(L_, 70), run_time=1.1)
        self.play(ir.talking(1.4, 20, L_), run_time=1.4)
        self.at(0.8)
        warn = label("Huang warned the money might be lost", 16, GREY_L).next_to(cert, UP, buff=0.2)
        barbg = RoundedRectangle(width=5.0, height=0.3, corner_radius=0.15, fill_color=PANEL_L, fill_opacity=1, stroke_width=0
                                 ).move_to([0, -0.4, 0])
        bar = RoundedRectangle(width=5.0, height=0.3, corner_radius=0.15, fill_color=GREEN, fill_opacity=1, stroke_width=0
                               ).move_to(barbg)
        months = VGroup(*[Line(UP * 0.2, DOWN * 0.2).set_stroke(BG, 3).move_to(barbg.get_left() + RIGHT * 5.0 * k / 6)
                          for k in range(1, 6)])
        bl_ = label("about six months of runway", 17, GREEN_L).next_to(barbg, DOWN, buff=0.15)
        self.play(FadeIn(warn), j.raise_arm(R_, 70), FadeIn(barbg), GrowFromEdge(bar, LEFT), FadeIn(months), FadeIn(bl_),
                  run_time=1.0)
        self.play(bar.animate.stretch_to_fit_width(4.2, about_edge=LEFT), run_time=max(0.4, self.left() - 0.5),
                  rate_func=linear)


class CH03_SC06(DocScene):
    def build(self):
        fl = floor_line(FW, -3.0)
        rng = np.random.default_rng(2)
        staff = VGroup()
        for i in range(14):
            p = engineer(i, 0.55).stand([-6.0 + i * 0.92, -3.0 + (0.0 if i % 2 else 0.25), 0])
            staff.add(p)
        head = at_left(title_block("SIX MONTHS", "Start again", size=38), 2.6)
        self.play(Create(fl), LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in staff], lag_ratio=0.04), FadeIn(head),
                  run_time=1.4)
        gone = [0, 2, 3, 5, 6, 8, 10, 11]
        for i in range(14):
            staff[i].mood("worried")
        self.play(LaggedStart(*[staff[i].animate.shift(DOWN * 0.3).set_opacity(0.0) for i in gone], lag_ratio=0.18),
                  run_time=3.0)
        cut = label("more than half the staff laid off", 19, RED_).move_to([2.6, 2.9, 0])
        self.play(FadeIn(cut, shift=DOWN * 0.2), run_time=0.5)
        self.at(0.3)
        stay = VGroup(*[staff[i] for i in range(14) if i not in gone])
        self.remove(*[staff[i] for i in gone])
        # whiteboard: curves out, triangles in
        wb = whiteboard(5.2, 2.9).move_to([1.2, 0.6, 0])
        ps = patch_sphere(0.8).move_to(wb.board.get_center() + LEFT * 1.3)
        for m in ps:
            m.set_stroke("#3B6FA5")
        ps[0].set_fill("#C9DCEF", 1)
        self.play(FadeOut(cut), FadeIn(wb, shift=DOWN * 0.3), FadeIn(ps),
                  stay.animate.arrange(RIGHT, buff=0.25).move_to([-4.0, -2.3, 0]), run_time=1.0)
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 8).scale(0.7).move_to(ps)
        self.play(Create(x), run_time=0.5)
        ts = tri_sphere(0.85, 4, 8, "#2E7D32", 0.3).move_to(wb.board.get_center() + RIGHT * 1.2)
        self.play(ps.animate.fade(0.75), x.animate.set_opacity(0.35),
                  LaggedStart(*[Create(t) for t in ts], lag_ratio=0.03), run_time=2.0)
        tl_ = T("triangles + Direct3D", 18, "#1B4D1F", BOLD).next_to(ts, DOWN, buff=0.15)
        self.play(FadeIn(tl_), run_time=0.4)
        for p in stay:
            p.mood("neutral")
        self.play(stay[0].talking(1.2, 30, R_), stay[3].nod(), run_time=1.2)
        self.at(0.68)
        # the motto
        self.play(*[FadeOut(m) for m in (wb, ps, x, ts, tl_, head)], stay.animate.fade(0.7), run_time=0.6)
        days = T("30", 190, RED_, BOLD, font=FONT_DISPLAY).move_to([-3.4, 0.9, 0])
        dl = T("DAYS", 40, RED_, BOLD, font=FONT_DISPLAY).next_to(days, DOWN, buff=0.1)
        q1 = T("\"Our company is thirty days", 30, WHITE_, BOLD)
        q2 = T("from going out of business.\"", 30, WHITE_, BOLD)
        q = VGroup(q1, q2).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([2.6, 1.0, 0])
        att = label("a line Huang repeated for years", 15, GREY_).next_to(q, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(FadeIn(days, scale=1.3), FadeIn(dl), run_time=0.7)
        self.play(AddTextLetterByLetter(q1, time_per_char=0.04))
        self.play(AddTextLetterByLetter(q2, time_per_char=0.04))
        self.play(FadeIn(att), run_time=0.4)
        self.play(days.animate.scale(1.06), rate_func=there_and_back, run_time=max(0.4, self.left() - 0.5))
