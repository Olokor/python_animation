"""Chapter 1: The Company Nobody Expected to Dominate (cold open)."""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *


def football_field(w=1.3):
    f = RoundedRectangle(width=w, height=w * 0.5, corner_radius=0.03, fill_color="#1F5A32",
                         fill_opacity=0.9, stroke_color=WHITE_, stroke_width=1.5)
    mid = Line(f.get_top(), f.get_bottom()).set_stroke(WHITE_, 1.2)
    c = Circle(radius=w * 0.08, stroke_color=WHITE_, stroke_width=1.2)
    return VGroup(f, mid, c)


def robot_head(s=1.0):
    h = RoundedRectangle(width=1.3, height=1.05, corner_radius=0.2, fill_color="#3A424B",
                         fill_opacity=1, stroke_color="#8C96A0", stroke_width=2)
    e1 = Circle(radius=0.14, fill_color=BLUE_, fill_opacity=1, stroke_width=0).move_to([-0.3, 0.1, 0])
    e2 = e1.copy().move_to([0.3, 0.1, 0])
    m = Line([-0.25, -0.28, 0], [0.25, -0.28, 0]).set_stroke("#8C96A0", 4)
    ant = VGroup(Line([0, 0.52, 0], [0, 0.8, 0]).set_stroke("#8C96A0", 3), Dot([0, 0.85, 0], radius=0.07,
                                                                               color=RED_))
    return VGroup(ant, h, e1, e2, m).scale(s)


class CH01_SC01(DocScene):
    def build(self):
        # a) exterior, for scale
        ground = Line([-7.3, -0.9, 0], [7.3, -0.9, 0]).set_stroke(LINE, 2)
        b = building(9.0, 1.5, stripes=12).move_to([0, -0.15, 0])
        glowb = halo(3.5, GREEN, 8, 0.02).move_to(b.get_center()).stretch(1.8, 0)
        fields = VGroup(*[football_field(1.25) for _ in range(4)]).arrange(RIGHT, buff=0.18)
        fields.move_to([0, -2.0, 0])
        brace = Line(fields.get_corner(DL) + DOWN * 0.2, fields.get_corner(DR) + DOWN * 0.2
                     ).set_stroke(GREY_, 2)
        lab = label("the footprint of several football fields", 17).next_to(brace, DOWN, buff=0.15)
        stars = VGroup(*[Dot([x, y, 0], radius=0.015, color=WHITE_).set_opacity(0.5)
                         for x, y in np.random.default_rng(5).uniform([-7, 1.2], [7, 3.8], (40, 2))])
        self.play(FadeIn(stars), Create(ground), FadeIn(glowb), GrowFromEdge(b, DOWN), run_time=1.6)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.2) for f in fields], lag_ratio=0.2),
                  Create(brace), FadeIn(lab), run_time=1.6)
        self.cam(1.35, [0, -0.2, 0], 2.4)
        self.wipe()
        self.cam_snap()

        # b) inside: the racks
        dc = datacenter(4, 8).scale(0.95).move_to([0.8, -0.2, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.3) for r in dc], lag_ratio=0.03), run_time=2.2)
        for i, r in enumerate(dc):
            blink(r.leds, 4.0, i)
        cable = wire([(-6.6, -2.6, 0), (-4.2, -2.6, 0), (-3.4, -1.8, 0), (-2.6, -1.8, 0)], AMBER, 3, 0.7)
        bl = bolt(0.8).move_to([-6.2, -1.7, 0])
        pw = label("power for a small city", 17, AMBER).next_to(bl, RIGHT, buff=0.2)
        fl = Flow(cable, 7, AMBER, 0.45, 0.06)
        k1 = kicker("HUNDREDS OF THOUSANDS OF CHIPS").move_to([-3.6, 3.0, 0])
        self.play(Create(cable), FadeIn(bl, scale=1.5), FadeIn(pw), FadeIn(k1, shift=RIGHT * 0.3),
                  run_time=1.0)
        self.add(fl)
        self.cam(1.22, [0.2, -0.3, 0], self.total * 0.44 - self.now)
        self.wipe()
        self.cam_snap()

        # c) what one chip is doing: grids of numbers
        c = chip(2.3, "GPU").move_to([-5.0, 0.2, 0])
        A = matrix(4, 4, 0.46, 1).move_to([-1.9, 0.2, 0])
        B = matrix(4, 4, 0.46, 2).move_to([1.0, 0.2, 0])
        C = matrix(4, 4, 0.46, 3).move_to([4.3, 0.2, 0])
        x_ = T("×", 40, GREY_L).move_to([-0.45, 0.2, 0])
        eq = T("=", 40, GREY_L).move_to([2.65, 0.2, 0])
        self.play(FadeIn(c, scale=0.8), run_time=0.7)
        self.play(FadeIn(A, shift=RIGHT * 0.3), FadeIn(x_), FadeIn(B, shift=RIGHT * 0.3), FadeIn(eq),
                  FadeIn(C.cells), FadeIn(C[2]), FadeIn(C[3]), run_time=1.0)
        for k in range(6):
            r, cc = k % 4, (k * 3) % 4
            row = VGroup(*A.cells[r * 4:(r + 1) * 4])
            col = VGroup(*[B.cells[i * 4 + cc] for i in range(4)])
            cell = C.cells[r * 4 + cc]
            self.play(row.animate.set_fill(GREEN_D, 1), col.animate.set_fill(GREEN_D, 1),
                      cell.animate.set_fill(GREEN, 1), FadeIn(C.nums[r * 4 + cc]), run_time=0.3)
            self.play(row.animate.set_fill(PANEL, 1), col.animate.set_fill(PANEL, 1), run_time=0.15)
        rng = np.random.default_rng(9)
        C.tt = 0

        def flick(m, dt):
            for sq in m:
                sq.set_fill(GREEN if rng.random() < 0.5 else GREEN_D, 1)
        C.cells.add_updater(flick)
        A.cells.add_updater(flick)
        B.cells.add_updater(flick)
        self.add(C.nums)
        cnt = VGroup(T("0", 54, WHITE_, BOLD))
        cnt.move_to([0.6, -2.3, 0])
        unit = label("multiplications per second", 20).move_to([0.6, -3.05, 0])
        self.play(FadeIn(unit), count_to(cnt, lambda v: f"{v:,.0f}", 0, 3.2e12, 54, WHITE_,
                                         self.total * 0.78 - self.now, anchor=np.array([0.6, -2.3, 0]),
                                         rate_func=rate_functions.ease_in_quad))
        self.wipe()

        # d) not a robot
        rb = robot_head(1.3).move_to([-4.3, 0.3, 0])
        cross = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 9).scale(0.9).move_to(rb)
        t1 = headline("Not a robot.", 46, GREY_L).next_to(rb, DOWN, buff=0.5)
        racks = VGroup(*[server_rack(1.0, 6, seed=i) for i in range(4)]).arrange(RIGHT, buff=0.12)
        racks.move_to([2.3, 0.45, 0])
        t2 = headline("A warehouse full of arithmetic.", 36).next_to(racks, DOWN, buff=0.5)
        self.play(FadeIn(rb, shift=UP * 0.3), FadeIn(t1), run_time=0.6)
        self.play(Create(cross), rb.animate.set_opacity(0.45), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.3) for r in racks], lag_ratio=0.15), run_time=0.9)
        for i, r in enumerate(racks):
            blink(r.leds, 5.0, i)
        self.play(FadeIn(t2, shift=UP * 0.2), run_time=0.6)
        self.play(racks.animate.scale(1.05), run_time=max(0.4, self.left() - 0.5), rate_func=linear)


class CH01_SC02(DocScene):
    def build(self):
        P = [np.array(p) for p in ([-4.55, 1.6, 0], [4.55, 1.6, 0], [-4.55, -1.85, 0], [4.55, -1.85, 0])]
        frames = [panel(3.9, 2.5).move_to(p) for p in P]
        names = ["CHATBOTS", "SELF-DRIVING", "SCIENCE", "GAMES"]
        heads = [T(n, 13, GREY_, BOLD).move_to(f.get_corner(UL) + RIGHT * 0.25 + DOWN * 0.22, aligned_edge=LEFT)
                 for n, f in zip(names, frames)]
        # 1 chat
        q = RoundedRectangle(width=2.0, height=0.42, corner_radius=0.18, fill_color=PANEL_L,
                             fill_opacity=1, stroke_width=0).move_to(P[0] + [0.7, 0.45, 0])
        ql = Line(q.get_left() + RIGHT * 0.2, q.get_right() + LEFT * 0.3).set_stroke(GREY_L, 3)
        a = RoundedRectangle(width=2.7, height=1.0, corner_radius=0.18, fill_color="#16240A",
                             fill_opacity=1, stroke_color=GREEN, stroke_width=1.5).move_to(P[0] + [-0.35, -0.45, 0])
        al = VGroup(*[Line(a.get_left() + RIGHT * 0.2 + UP * (0.27 - 0.27 * i),
                           a.get_left() + RIGHT * (2.4 - 0.5 * (i == 2)) + UP * (0.27 - 0.27 * i)
                           ).set_stroke(GREEN_L, 3) for i in range(3)])
        # 2 car
        road = Line(P[1] + [-1.7, -0.75, 0], P[1] + [1.7, -0.75, 0]).set_stroke(GREY_D, 3)
        dashes = DashedLine(P[1] + [-1.7, -0.95, 0], P[1] + [1.7, -0.95, 0], dash_length=0.2
                            ).set_stroke(GREY_, 2)
        cr = car(1.5).move_to(P[1] + [-0.7, -0.42, 0])
        arcs = VGroup(*[Arc(radius=0.5 + 0.35 * i, start_angle=-0.5, angle=1.0).set_stroke(GREEN, 2.5,
                        opacity=0.9 - 0.25 * i).move_arc_center_to(cr.get_right() + UP * 0.1) for i in range(3)])
        box = Rectangle(width=0.45, height=0.75, stroke_color=AMBER, stroke_width=2).move_to(P[1] + [1.35, -0.33, 0])
        ped = VGroup(Circle(radius=0.09, fill_color=GREY_L, fill_opacity=1, stroke_width=0).shift(UP * 0.22),
                     RoundedRectangle(width=0.16, height=0.36, corner_radius=0.07, fill_color=GREY_L,
                                      fill_opacity=1, stroke_width=0)).move_to(box)
        # 3 protein
        rng = np.random.default_rng(3)
        pts = [P[2] + np.array([-1.4 + 2.8 * i / 11 + rng.uniform(-0.1, 0.1),
                                -0.25 + 0.55 * np.sin(i * 1.25) + rng.uniform(-0.15, 0.15), 0]) for i in range(12)]
        chain = VMobject().set_points_smoothly(pts).set_stroke(TEAL_, 5)
        beads = VGroup(*[Dot(p, radius=0.085, color=[TEAL_, PURPLE_, BLUE_, AMBER][i % 4])
                         for i, p in enumerate(pts)])
        # 4 game
        mon = monitor(2.6, 1.7).move_to(P[3] + [0, -0.12, 0])
        px = pixel_grid(10, 17, 0.135, lambda r, c: sunset_color(r, c, 10, 17), gap=1.0).move_to(mon.screen)

        ch = chip(1.9, "", seed=4).move_to([0, -0.1, 0])
        gl = glow(ch[1], GREEN, 6, 40, 0.06)

        self.play(FadeIn(frames[0], shift=UP * 0.2), FadeIn(heads[0]), run_time=0.6)
        self.play(FadeIn(q, shift=LEFT * 0.2), Create(ql), run_time=0.6)
        self.play(FadeIn(a, shift=RIGHT * 0.2), run_time=0.4)
        self.play(LaggedStart(*[Create(l) for l in al], lag_ratio=0.6), run_time=1.6)
        self.at(0.2)
        self.play(FadeIn(frames[1], shift=UP * 0.2), FadeIn(heads[1]), Create(road), Create(dashes),
                  FadeIn(cr, shift=RIGHT * 0.6), run_time=0.8)
        self.play(LaggedStart(*[Create(x) for x in arcs], lag_ratio=0.3), FadeIn(ped), Create(box),
                  run_time=1.0)
        dashes.add_updater(lambda m, dt: m.shift(LEFT * 0.5 * dt) if m.get_center()[0] > P[1][0] - 0.2
                           else m.shift(RIGHT * 0.2))
        self.at(0.33)
        self.play(FadeIn(frames[2], shift=UP * 0.2), FadeIn(heads[2]), run_time=0.5)
        self.play(Create(chain), LaggedStart(*[GrowFromCenter(b) for b in beads], lag_ratio=0.1), run_time=1.6)
        self.at(0.47)
        self.play(FadeIn(frames[3], shift=UP * 0.2), FadeIn(heads[3]), FadeIn(mon), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(s) for s in px], lag_ratio=0.004), run_time=1.6)
        self.at(0.62)
        # one chip family underneath
        links = [wire([f.get_critical_point(d), [np.sign(-f.get_center()[0]) * -1.6 * 0 + f.get_critical_point(d)[0]
                                                 - np.sign(f.get_center()[0]) * 0.9, f.get_critical_point(d)[1], 0],
                       ch.get_center() + [np.sign(f.get_center()[0]) * 0.95, np.sign(f.get_center()[1]) * 0.45, 0]],
                      GREEN, 2.5, 0.8) for f, d in zip(frames, (RIGHT, LEFT, RIGHT, LEFT))]
        self.play(FadeIn(gl), FadeIn(ch, scale=0.6), run_time=0.8)
        self.play(*[Create(l) for l in links], run_time=1.0)
        flows = [Flow(l, 4, GREEN_L, 0.5, 0.05) for l in links]
        self.add(*flows)
        self.play(Indicate(ch, color=GREEN_L, scale_factor=1.08), run_time=0.9)
        self.at(0.84)
        name = T("NVIDIA", 58, WHITE_, BOLD, font=FONT_DISPLAY).move_to([0, 2.75, 0])
        ul = underline(name, GREEN, 0.16, 5)
        self.play(FadeIn(name, shift=DOWN * 0.3), Create(ul), run_time=0.8)
        self.play(gl.animate.scale(1.12), run_time=max(0.4, self.left() - 0.5), rate_func=there_and_back)


CAP = [(2015, 18), (2016, 58), (2017, 117), (2018, 81), (2019, 144), (2020, 323), (2021, 735), (2022, 364),
       (2023, 1223), (2024, 3288), (2025.83, 5000)]


class CH01_SC03(DocScene):
    def build(self):
        tg = tag("OCTOBER 29, 2025").move_to([-3.9, 2.3, 0])
        num = VGroup(T("$1.0", 120, WHITE_, BOLD))
        anchor = np.array([-3.9, 0.9, 0])
        num.move_to(anchor)
        tr = T("TRILLION", 44, GREEN, BOLD, font=FONT_DISPLAY).move_to([-3.9, -0.35, 0])
        sub = label("first company ever valued this high", 19).move_to([-3.9, -1.05, 0])
        ch = LineChart([x for x, _ in CAP], [y for _, y in CAP], 5.6, 3.6, GREEN, 5400,
                       xlabels=[(2015, "2015"), (2020, "2020"), (2025, "2025")],
                       ylabels=[(1000, "$1T"), (3000, "$3T"), (5000, "$5T")])
        ch.move_to([3.3, 0.3, 0])
        cap = label("NVIDIA market value", 15, GREY_).next_to(ch, UP, buff=0.2)
        self.play(FadeIn(tg, shift=DOWN * 0.2), FadeIn(ch.axes), FadeIn(ch.labels), FadeIn(cap), run_time=0.7)
        self.play(Create(ch.path, rate_func=rate_functions.ease_in_quad), FadeIn(ch.area),
                  count_to(num, lambda v: f"${v:.1f}", 1.0, 5.0, 120, WHITE_, 3.2, anchor=anchor,
                           rate_func=rate_functions.ease_in_quad), FadeIn(tr), run_time=3.2)
        peak = Dot(ch.wpt(2025.83, 5000), radius=0.1, color=GREEN_L)
        self.play(FadeIn(sub), GrowFromCenter(peak), Flash(peak, color=GREEN_L, flash_radius=0.3), run_time=0.8)
        self.at(0.36)
        # rewind
        yr = VGroup(T("2025", 150, WHITE_, BOLD))
        self.play(FadeOut(tg), FadeOut(tr), FadeOut(sub), FadeOut(num), FadeOut(cap), FadeOut(peak),
                  FadeOut(ch.labels), FadeOut(ch.axes), FadeOut(ch.area),
                  ch.path.animate.set_stroke(opacity=0.35), FadeIn(yr), run_time=0.7)
        arrows = VGroup(*[Triangle(fill_color=GREEN, fill_opacity=0.8, stroke_width=0).scale(0.18).rotate(PI / 2)
                          for _ in range(3)]).arrange(RIGHT, buff=0.08).move_to([0, -1.5, 0])
        rw = label("REWIND", 18, GREEN, BOLD).next_to(arrows, DOWN, buff=0.18)
        self.play(FadeIn(arrows), FadeIn(rw), run_time=0.3)
        self.play(count_to(yr, lambda v: f"{v:.0f}", 2025, 1995, 150, WHITE_, 3.4, anchor=ORIGIN,
                           rate_func=rate_functions.ease_in_out_cubic),
                  Uncreate(ch.path, rate_func=rate_functions.ease_in_out_cubic),
                  arrows.animate(rate_func=there_and_back_with_pause).shift(LEFT * 0.5), run_time=3.4)
        self.at(0.62)
        self.play(yr.animate.scale(0.3).move_to([-5.4, 2.8, 0]), FadeOut(arrows), FadeOut(rw), run_time=0.7)
        # the startup
        fl = floor_line(FW, -2.3)
        off = Rectangle(width=4.2, height=1.9, fill_color="#1B2026", fill_opacity=1, stroke_color="#4A535D",
                        stroke_width=2).move_to([-2.9, -1.35, 0])
        roof = Rectangle(width=4.5, height=0.16, fill_color="#2B333B", fill_opacity=1, stroke_width=0
                         ).next_to(off, UP, buff=0)
        win = Rectangle(width=1.0, height=0.7, fill_color=AMBER, fill_opacity=0.85, stroke_color="#4A535D",
                        stroke_width=2).move_to(off.get_center() + [0.9, 0.2, 0])
        wins = VGroup(*[Rectangle(width=1.0, height=0.7, fill_color="#10151A", fill_opacity=1,
                                  stroke_color="#4A535D", stroke_width=2).move_to(off.get_center() + [x, 0.2, 0])
                        for x in (-1.3, -0.2)])
        door = Rectangle(width=0.5, height=0.9, fill_color="#10151A", fill_opacity=1, stroke_color="#4A535D",
                         stroke_width=2).move_to(off.get_bottom() + [1.75, 0.45, 0])
        sign = T("a small startup, one product", 17, GREY_L).next_to(roof, UP, buff=0.2)
        c = chip(1.5, "NV1", seed=2).move_to([2.2, 0.9, 0])
        sales = wire([(3.7, 1.5, 0), (4.3, 1.3, 0), (4.9, 0.9, 0), (5.6, 0.2, 0)], RED_, 4)
        sl = label("sales", 15, RED_).next_to(sales, UP, buff=0.1).shift(RIGHT * 0.3)
        barbg = RoundedRectangle(width=4.2, height=0.34, corner_radius=0.17, fill_color=PANEL_L,
                                 fill_opacity=1, stroke_width=0).move_to([3.4, -1.3, 0])
        bar = RoundedRectangle(width=4.2, height=0.34, corner_radius=0.17, fill_color=AMBER, fill_opacity=1,
                               stroke_width=0).move_to(barbg)
        bl_ = label("cash remaining", 16).next_to(barbg, UP, buff=0.15, aligned_edge=LEFT)
        self.play(Create(fl), FadeIn(VGroup(off, roof, wins, door), shift=UP * 0.3), FadeIn(sign), run_time=0.9)
        self.play(FadeIn(win), FadeIn(c, scale=0.7), run_time=0.6)
        self.play(Create(sales), FadeIn(sl), FadeIn(barbg), FadeIn(bar), FadeIn(bl_), run_time=0.8)
        self.play(bar.animate.stretch_to_fit_width(0.5, about_edge=LEFT).set_fill(RED_),
                  win.animate.set_fill(opacity=0.35), run_time=max(1.0, self.left() - 1.3))
        self.play(Wiggle(c, scale_value=1.06), run_time=max(0.3, self.left() - 0.5))


class CH01_SC04(DocScene):
    def build(self):
        q1 = headline("How did a graphics chip company", 40)
        q2 = headline("become the engine of the AI revolution?", 40, GREEN)
        q = VGroup(q1, q2).arrange(DOWN, buff=0.18).move_to([0, 2.5, 0])
        g = gpu_card(3.6, "GAMES").move_to([-4.2, 0.0, 0])
        spin(g.fans[0]); spin(g.fans[1], 5)
        dc = datacenter(3, 4).scale(0.85).move_to([4.2, 0.0, 0])
        ar = arrow([-1.9, 0, 0], [1.9, 0, 0], GREY_, 4)
        qm = T("?", 80, GREEN, BOLD).move_to([0, 0.75, 0])
        self.play(FadeIn(q1, shift=UP * 0.25), FadeIn(g, shift=RIGHT * 0.4), run_time=1.0)
        self.play(GrowArrow(ar), FadeIn(qm, scale=1.6), run_time=0.8)
        self.play(FadeIn(q2, shift=UP * 0.25), LaggedStart(*[FadeIn(r, shift=DOWN * 0.25) for r in dc],
                                                           lag_ratio=0.06), run_time=1.3)
        for i, r in enumerate(dc):
            blink(r.leds, 4, i)
        self.play(qm.animate.scale(1.15), rate_func=there_and_back, run_time=1.2)
        self.at(0.34)
        self.play(FadeOut(VGroup(ar, qm)), g.animate.scale(0.55).move_to([-5.6, 2.45, 0]).set_opacity(0.0),
                  dc.animate.scale(0.5).move_to([5.7, 2.4, 0]).set_opacity(0.0),
                  q.animate.scale(0.72).move_to([0, 2.9, 0]), run_time=0.9)
        self.remove(g, dc)
        # three story cards
        xs = [-4.5, 0, 4.5]
        cards = [panel(3.9, 3.7).move_to([x, -0.55, 0]) for x in xs]
        nums = [T(f"0{i + 1}", 18, GREEN, BOLD).move_to(c.get_corner(UL) + [0.4, -0.35, 0]) for i, c in enumerate(cards)]
        ttl = [T(s, 22, WHITE_, BOLD).move_to(c.get_bottom() + UP * 0.78) for s, c in
               zip(["A near-death experience", "A bet that looked foolish", "A stubborn idea"], cards)]
        subs = [T(s, 15, GREY_).move_to(c.get_bottom() + UP * 0.4) for s, c in
                zip(["months from bankruptcy", "for almost ten years", "about what a computer is"], cards)]
        # card 1: heartbeat
        base = [(-1.5, 0), (-0.8, 0), (-0.6, 0.15), (-0.45, -0.2), (-0.3, 0.9), (-0.12, -0.6), (0.05, 0.1),
                (0.3, 0), (1.5, 0)]
        ecg = wire([(xs[0] + x, 0.2 + y * 0.9, 0) for x, y in base], GREEN, 3.5)
        flat = Line([xs[0] - 1.5, 0.2, 0], [xs[0] + 1.5, 0.2, 0]).set_stroke(RED_, 3.5)
        # card 2: bet
        bc = chip(1.1, "?", seed=7, text_size=28).move_to([xs[1], 0.3, 0])
        years = VGroup(*[Square(0.2, fill_color=PANEL_L, fill_opacity=1, stroke_width=0) for _ in range(10)]
                       ).arrange(RIGHT, buff=0.07).move_to([xs[1], -0.72, 0])
        # card 3: parallel idea
        grid = VGroup(*[Dot(radius=0.07, color=GREY_D) for _ in range(48)]).arrange_in_grid(6, 8, buff=0.17
                                                                                         ).move_to([xs[2], 0.25, 0])
        self.play(FadeIn(cards[0], shift=UP * 0.3), FadeIn(nums[0]), Create(flat), run_time=0.8)
        self.play(FadeIn(ttl[0]), FadeIn(subs[0]), run_time=0.5)
        self.play(ReplacementTransform(flat, ecg), run_time=0.9)
        self.play(ShowPassingFlash(ecg.copy().set_stroke(GREEN_L, 6), time_width=0.4), run_time=1.2)
        self.at(0.6)
        self.play(FadeIn(cards[1], shift=UP * 0.3), FadeIn(nums[1]), FadeIn(bc, scale=0.7), run_time=0.8)
        self.play(FadeIn(ttl[1]), FadeIn(subs[1]), FadeIn(years), run_time=0.5)
        self.play(LaggedStart(*[y.animate.set_fill(AMBER) for y in years], lag_ratio=0.5), run_time=2.2)
        self.at(0.8)
        self.play(FadeIn(cards[2], shift=UP * 0.3), FadeIn(nums[2]), FadeIn(grid), run_time=0.8)
        self.play(FadeIn(ttl[2]), FadeIn(subs[2]), run_time=0.5)
        self.play(grid.animate.set_color(GREEN), run_time=0.5)
        self.play(grid.animate.set_color(GREEN_L), rate_func=there_and_back,
                  run_time=max(0.4, self.left() - 0.5))
