"""Chapter 2: The Man Behind the Company."""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *


class CH02_TITLE(DocScene):
    SHOW_CHROME = False

    def build(self):
        chapter_card(self, 2, "The Man Behind the Company")


def pin(text, sub, pos, color=GREEN):
    d = Dot(pos, radius=0.1, color=color)
    r = Circle(radius=0.2, stroke_color=color, stroke_width=2).move_to(pos)
    t = T(text, 18, WHITE_, BOLD)
    s = T(sub, 14, GREY_)
    blk = VGroup(t, s).arrange(DOWN, buff=0.06).next_to(d, UP, buff=0.3)
    return VGroup(d, r, blk)


def plane(s=1.0):
    body = RoundedRectangle(width=0.5, height=0.1, corner_radius=0.05, fill_color=WHITE_, fill_opacity=1,
                            stroke_width=0)
    wing = Polygon([-0.05, 0, 0], [0.1, 0, 0], [-0.08, 0.26, 0], [-0.16, 0.26, 0], fill_color=WHITE_,
                   fill_opacity=1, stroke_width=0)
    wing2 = wing.copy().flip(RIGHT, about_point=ORIGIN)
    tail = Polygon([-0.25, 0, 0], [-0.17, 0, 0], [-0.26, 0.13, 0], fill_color=WHITE_, fill_opacity=1,
                   stroke_width=0)
    return VGroup(wing, wing2, tail, body).scale(s)


class CH02_SC01(DocScene):
    def build(self):
        # journey map
        mp = panel(12.6, 4.6, 0.25, "#10151A").move_to([0, 0.3, 0])
        lat = VGroup(*[DashedLine([-6.1, y, 0], [6.1, y, 0], dash_length=0.08).set_stroke(WHITE_, 1, opacity=0.08)
                       for y in (-1.2, -0.2, 0.8, 1.8)])
        land1 = VGroup(*[Circle(radius=r, fill_color="#1B2A22", fill_opacity=1, stroke_width=0).move_to(p)
                         for r, p in ((1.3, [4.2, 0.5, 0]), (0.9, [3.2, -0.6, 0]), (0.7, [5.2, -0.5, 0]))])
        land2 = VGroup(*[Circle(radius=r, fill_color="#1B2A22", fill_opacity=1, stroke_width=0).move_to(p)
                         for r, p in ((1.5, [-3.9, 0.7, 0]), (1.1, [-2.6, 0.1, 0]), (0.9, [-4.9, -0.3, 0]))])
        pins = [pin("TAIWAN", "born 1963", [4.6, 0.2, 0]), pin("THAILAND", "childhood", [3.2, -0.9, 0], BLUE_),
                pin("KENTUCKY", "arrives at age 9", [-2.6, -0.3, 0], AMBER), pin("OREGON", "family settles", [-4.8, 0.9, 0])]
        hops = [ArcBetweenPoints(pins[i][0].get_center(), pins[i + 1][0].get_center(), angle=a)
                .set_stroke(GREY_L, 2.5) for i, a in ((0, -0.5), (1, 0.9), (2, 0.6))]
        hops = [DashedVMobject(h, num_dashes=int(h.get_arc_length() * 6)) for h in hops]
        pl = plane(0.8).move_to(pins[1][0])
        self.play(FadeIn(mp), FadeIn(lat), FadeIn(land1), FadeIn(land2), run_time=0.8)
        self.play(GrowFromCenter(pins[0][0]), Create(pins[0][1]), FadeIn(pins[0][2], shift=UP * 0.2), run_time=0.9)
        self.play(Create(hops[0]), run_time=0.9)
        self.play(GrowFromCenter(pins[1][0]), Create(pins[1][1]), FadeIn(pins[1][2], shift=UP * 0.2), run_time=0.7)
        self.at(0.16)
        path = ArcBetweenPoints(pins[1][0].get_center(), pins[2][0].get_center(), angle=0.9)
        self.play(Create(hops[1]), MoveAlongPath(pl, path), FadeIn(pl, run_time=0.3), run_time=2.6)
        self.play(FadeOut(pl), GrowFromCenter(pins[2][0]), Create(pins[2][1]), FadeIn(pins[2][2], shift=UP * 0.2),
                  run_time=0.7)
        self.at(0.34)
        # boarding school vignette (zoom to Kentucky)
        self.wipe()
        school = VGroup(
            Rectangle(width=3.4, height=1.7, fill_color="#3A2F27", fill_opacity=1, stroke_color="#6B5A4B", stroke_width=2),
            Polygon([-1.9, 0.85, 0], [1.9, 0.85, 0], [0, 1.8, 0], fill_color="#4A3A2E", fill_opacity=1,
                    stroke_color="#6B5A4B", stroke_width=2),
            Rectangle(width=0.5, height=0.85, fill_color="#1B1511", fill_opacity=1, stroke_width=0).move_to([0, -0.42, 0]),
            *[Rectangle(width=0.45, height=0.5, fill_color=AMBER, fill_opacity=0.6, stroke_color="#6B5A4B",
                        stroke_width=2).move_to([x, 0.15, 0]) for x in (-1.2, -0.6, 0.6, 1.2)],
        ).move_to([-3.3, -0.75, 0])
        hills = VGroup(*[Ellipse(width=w, height=h, fill_color="#16241B", fill_opacity=1, stroke_width=0).move_to([x, -1.7, 0])
                         for w, h, x in ((7, 2.2, -4), (8, 1.7, 2.5), (6, 2.6, 6))])
        fl = floor_line(FW, -1.62, "#2F4A38")
        grass = Rectangle(width=FW + 1, height=3, fill_color="#0F1A13", fill_opacity=1, stroke_width=0).move_to([0, -3.12, 0])
        cap = title_block("RURAL KENTUCKY", "A long way from home", size=34).move_to([2.9, 2.2, 0])
        kid = young_jensen(0.8).stand([1.0, -2.95, 0])
        bro = Person(skin="#E6B98F", hair="#1B1B1D", top="#7A4B3A", scale=0.92).stand([-0.4, -2.95, 0])
        mop = VGroup(Line([0, 0, 0], [0.25, 1.5, 0]).set_stroke("#B58A5A", 4),
                     RoundedRectangle(width=0.5, height=0.16, corner_radius=0.05, fill_color=GREY_L, fill_opacity=1,
                                      stroke_width=0)).move_to([4.6, -2.0, 0])
        bucket = Polygon([-0.22, 0.3, 0], [0.22, 0.3, 0], [0.16, 0, 0], [-0.16, 0, 0], fill_color=BLUE_, fill_opacity=1,
                         stroke_width=0).move_to([5.3, -2.6, 0])
        self.play(FadeIn(hills), FadeIn(grass), Create(fl), FadeIn(school, shift=UP * 0.3), run_time=0.9)
        self.play(FadeIn(cap, shift=LEFT * 0.3), FadeIn(bro), FadeIn(kid), run_time=0.7)
        self.play(FadeIn(mop), FadeIn(bucket), run_time=0.4)
        self.play(kid.walking([3.0, 0, 0], 2.6))
        kid.mood("neutral")
        self.play(Rotate(mop, 0.25, about_point=mop.get_bottom()), rate_func=there_and_back, run_time=0.9)
        self.play(Rotate(mop, -0.25, about_point=mop.get_bottom()), rate_func=there_and_back, run_time=0.9)
        self.at(0.7)
        self.wipe()
        # Oregon: the diner job
        fl2 = floor_line(FW, -2.5)
        counter = RoundedRectangle(width=6.0, height=1.1, corner_radius=0.08, fill_color="#3A2F27", fill_opacity=1,
                                   stroke_color="#6B5A4B", stroke_width=2).move_to([-3.2, -1.95, 0])
        ctop = RoundedRectangle(width=6.3, height=0.16, corner_radius=0.06, fill_color="#B9B2A2", fill_opacity=1,
                                stroke_width=0).next_to(counter, UP, buff=0)
        plates = VGroup(*[Ellipse(width=0.7, height=0.12, fill_color=WHITE_, fill_opacity=1, stroke_color=GREY_,
                                  stroke_width=1).move_to([-4.8, -1.25 + 0.08 * i, 0]) for i in range(7)])
        sign = VGroup(panel(3.0, 0.9, 0.2, "#8C2F2B", "#B5443F"), T("DINER", 34, GOLD_, BOLD)).move_to([-3.2, 1.6, 0])
        age = tag("AGE 15").move_to([-3.2, 0.7, 0])
        teen = young_jensen(0.85).stand([-2.2, -2.5, 0])
        tray = VGroup(RoundedRectangle(width=0.8, height=0.07, corner_radius=0.03, fill_color=GREY_L, fill_opacity=1,
                                       stroke_width=0),
                      Ellipse(width=0.4, height=0.1, fill_color=WHITE_, fill_opacity=1, stroke_width=0).shift(UP * 0.08))
        tables = VGroup(*[VGroup(RoundedRectangle(width=1.5, height=0.12, corner_radius=0.05, fill_color="#B9B2A2",
                                                 fill_opacity=1, stroke_width=0),
                                 Rectangle(width=0.12, height=0.9, fill_color="#6E737A", fill_opacity=1, stroke_width=0
                                           ).shift(DOWN * 0.5)).move_to([x, -1.75, 0]) for x in (2.6, 5.2)])
        jobs = VGroup(T("Washing dishes.", 26, WHITE_, BOLD), T("Then clearing tables.", 26, GREY_L, BOLD)
                      ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([3.6, 1.7, 0])
        self.play(Create(fl2), FadeIn(VGroup(counter, ctop), shift=UP * 0.3), FadeIn(sign, shift=DOWN * 0.3),
                  FadeIn(tables), run_time=0.8)
        self.play(FadeIn(teen), FadeIn(age), LaggedStart(*[FadeIn(p, shift=DOWN * 0.3) for p in plates], lag_ratio=0.1),
                  FadeIn(jobs[0], shift=LEFT * 0.2), run_time=1.0)
        teen.pose_arm(R_, 55)
        tray.move_to(teen.arm_r[1].get_center() + UP * 0.1)
        self.play(FadeIn(tray), FadeIn(jobs[1], shift=LEFT * 0.2), run_time=0.5)
        g = VGroup(teen, tray)
        rt = max(1.0, self.left() - 0.6)
        self.play(g.animate.shift(RIGHT * 4.0), rate_func=smooth, run_time=rt)


class CH02_SC02(DocScene):
    def build(self):
        tl = Timeline(1983, 1994, 11.5, -2.7, 1, 2)
        j = jensen(0.8).stand(tl.p(1983.2) + UP * 0.05)
        evs = [tl.event(1984, "Oregon State", GREEN, 2.5, 17, "B.S. electrical engineering"),
               tl.event(1985.6, "AMD", BLUE_, 3.7, 17, "designs microprocessors", "1984 to 85"),
               tl.event(1988.6, "LSI Logic", AMBER, 2.5, 17, "custom chips for customers", "1985 to 93"),
               tl.event(1992, "Stanford", PURPLE_, 3.7, 17, "M.S. electrical engineering")]
        head = title_block("1984 TO 1992", "An education in silicon", size=34).move_to([3.6, 2.9, 0])
        self.play(Create(tl.axis), LaggedStart(*[FadeIn(t) for t in tl.ticks], lag_ratio=0.03), FadeIn(tl.years),
                  FadeIn(j, shift=RIGHT * 0.3), FadeIn(head, shift=RIGHT * 0.3), run_time=1.2)
        for i, (ev, yy) in enumerate(zip(evs, (1984, 1985.6, 1988.6, 1992))):
            self.at(0.07 + 0.17 * i)
            dx = tl.x(yy) + 0.75 - j.feet()[0]
            self.play(j.walking([dx, 0, 0], 1.5))
            self.play(tl.show_event(ev), run_time=0.9)
            self.play(j.raise_arm(L_, 60), rate_func=there_and_back, run_time=0.7)
        self.at(0.76)
        self.play(FadeOut(head), run_time=0.3)
        k1 = VGroup(chip(0.9, "", GREEN, 7, 9), T("how chips are built", 20, WHITE_, BOLD)).arrange(RIGHT, buff=0.25)
        coins = coin_stack(4, 0.55)
        k2 = VGroup(coins, T("how chips are sold", 20, WHITE_, BOLD)).arrange(RIGHT, buff=0.25)
        both = VGroup(k1, T("+", 30, GREEN, BOLD), k2).arrange(RIGHT, buff=0.5).move_to([0, 3.0, 0])
        self.play(FadeIn(k1, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(both[1]), FadeIn(k2, shift=UP * 0.2), run_time=0.6)
        rt = max(0.8, self.left() - 0.6)
        # slow push toward Jensen while he talks, so the closing hold never reads as a freeze
        self.cam(1.1, [0.9, -0.25, 0], rt, rate_func=rate_functions.ease_in_out_sine,
                 extra=[j.talking(rt, 30, both=True)])


class CH02_SC03(DocScene):
    def build(self):
        booth = diner_booth().shift([-2.6, -0.8, 0])
        ppl = VGroup(cofounder(0, 0.85).stand([-4.15, -2.85, 0]), jensen(0.85).stand([-2.6, -2.85, 0]),
                     cofounder(1, 0.85).stand([-1.05, -2.85, 0]))
        booth[1][0].set_stroke(opacity=0.3)
        back = VGroup(booth[0], booth[1], booth[2], booth[3])
        front = VGroup(booth[4], booth[5], booth[6], booth[7])
        VGroup(back, ppl, front).scale(1.3, about_point=[-2.6, -2.85, 0]).shift(LEFT * 0.6 + DOWN * 0.25)
        wn = window(2.0, 1.3, night=True).move_to([-5.9, 2.6, 0])
        names = VGroup(T("Chris Malachowsky", 15, GREY_L), T("Jensen Huang", 16, WHITE_, BOLD),
                       T("Curtis Priem", 15, GREY_L))
        names[0].next_to(ppl[0], UP, buff=0.12).shift(LEFT * 0.5)
        names[1].next_to(ppl[1], UP, buff=0.45)
        names[2].next_to(ppl[2], UP, buff=0.12).shift(RIGHT * 0.4)
        self.play(FadeIn(back, shift=UP * 0.2), FadeIn(wn), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in ppl], lag_ratio=0.2), FadeIn(front), run_time=1.0)
        st = VGroup(*[steam(c.get_top() + UP * 0.05) for c in booth.cups])
        self.play(LaggedStart(*[FadeIn(n, shift=DOWN * 0.1) for n in names], lag_ratio=0.2),
                  LaggedStart(*[Create(s) for s in st], lag_ratio=0.1), run_time=1.0)
        st.add_updater(lambda m, dt: m.set_opacity(0.25 + 0.2 * np.sin(self.now * 3)))
        # workstation backstory on the right
        ws = workstation(True, 2.4).scale(1.1).move_to([4.0, 1.4, 0])
        sun = T("Sun Microsystems: graphics for workstations", 16, GREY_L).next_to(ws, DOWN, buff=0.2)
        cube = cube_solid(color=BLUE_, size=0.24, dark="#0E2236", sw=1).place(ws.monitor.screen.get_center())
        self.play(FadeIn(ws, shift=LEFT * 0.3), FadeIn(sun), run_time=0.7)
        self.add(cube); cube.spin(1.2, 0.5)
        self.play(ppl[0].talking(1.6, 28, R_))
        self.play(ppl[2].talking(1.6, 28, L_), ppl[1].nod())
        self.at(0.45)
        self.play(ppl[1].talking(2.2, 34, both=True))
        self.play(ppl[0].nod(), ppl[2].nod(), run_time=0.5)
        self.at(0.66)
        cube.clear_updaters()
        self.play(FadeOut(VGroup(ws, sun, cube)), FadeOut(names), run_time=0.5)
        cal = VGroup(panel(2.6, 2.7, 0.15, "#E9ECEF", "#9AA3AD"),
                     RoundedRectangle(width=2.6, height=0.6, corner_radius=0.12, fill_color=RED_, fill_opacity=1,
                                      stroke_width=0).shift(UP * 1.05),
                     T("APRIL", 22, WHITE_, BOLD).shift(UP * 1.05),
                     T("5", 110, "#20262C", BOLD).shift(DOWN * 0.1),
                     T("1993", 22, "#56606A", BOLD).shift(DOWN * 1.05)).move_to([3.0, 1.2, 0])
        founded = headline("NVIDIA is founded", 40).move_to([3.0, -1.0, 0])
        ul = underline(founded)
        self.play(FadeIn(cal, shift=DOWN * 0.5), run_time=0.7)
        self.play(FadeIn(founded, shift=UP * 0.2), Create(ul), run_time=0.7)
        self.play(*[p.raise_arm(R_, 120) for p in ppl], run_time=0.5)
        self.play(*[p.hop(0.1) for p in ppl], run_time=0.5)
        self.play(cal.animate.scale(1.04), run_time=max(0.4, self.left() - 0.5), rate_func=there_and_back)


class CH02_SC04(DocScene):
    def build(self):
        # a PC that cannot keep up
        mon = monitor(4.4, 3.2, crt=True).move_to([-3.6, 0.3, 0])
        cube = cube_solid(color=GREY_L, size=0.75, dark="#20262C", stroke=WHITE_).place(mon.screen.get_center())
        cpu = chip(1.3, "CPU", BLUE_, 8, 3).move_to([1.6, 1.3, 0])
        cable = wire([cpu.get_left(), [0.2, 1.3, 0], [0.2, 0.5, 0], mon.get_right()], GREY_D, 3)
        load = VGroup(RoundedRectangle(width=2.6, height=0.26, corner_radius=0.13, fill_color=PANEL_L, fill_opacity=1,
                                       stroke_width=0),
                      RoundedRectangle(width=2.6, height=0.26, corner_radius=0.13, fill_color=RED_, fill_opacity=1,
                                       stroke_width=0)).move_to([4.6, 1.3, 0])
        ll = label("3D math load", 15).next_to(load, UP, buff=0.12)
        fps = VGroup(T("4 frames / sec", 26, RED_, BOLD)).move_to([-3.6, -2.25, 0])
        self.play(FadeIn(mon, shift=UP * 0.3), FadeIn(cube), run_time=0.8)
        self.play(FadeIn(cpu, scale=0.7), Create(cable), FadeIn(load[0]), FadeIn(ll), run_time=0.7)
        self.play(GrowFromEdge(load[1], LEFT), FadeIn(fps), run_time=0.8)
        # choppy rotation
        for _ in range(7):
            cube.ay += 0.32; cube.ax += 0.1; cube.redraw()
            self.wait(0.28)
        self.play(Wiggle(cpu, scale_value=1.08), run_time=0.8)
        self.at(0.3)
        # add a dedicated chip
        gp = chip(1.3, "3D", GREEN, 8, 4).move_to([1.6, -0.9, 0])
        cable2 = wire([gp.get_left(), [0.2, -0.9, 0], [0.2, 0.3, 0], mon.get_right() + DOWN * 0.2], GREEN, 3)
        gl = glow(gp[1], GREEN, 5, 30, 0.07)
        gt = label("a dedicated graphics chip", 17, GREEN_L).next_to(gp, RIGHT, buff=0.3)
        self.play(FadeIn(gl), FadeIn(gp, scale=0.6), Create(cable2), FadeIn(gt, shift=LEFT * 0.2), run_time=0.9)
        self.add(Flow(cable2, 5, GREEN_L, 0.7, 0.05))
        self.play(load[1].animate.stretch_to_fit_width(0.6, about_edge=LEFT).set_fill(GREEN),
                  Transform(fps, VGroup(T("30 frames / sec", 24, GREEN_L, BOLD)).move_to(fps)), run_time=0.9)
        cube.spin(1.6, 0.45)
        cube.color_hi, cube.stroke_c = ManimColor(GREEN), GREEN_L
        self.at(0.52)
        # killer app
        cube.clear_updaters()
        self.wipe()
        sheet = VGroup(panel(3.0, 2.2, 0.1, "#E9ECEF", "#9AA3AD"),
                       *[Line([-1.5, y, 0], [1.5, y, 0]).set_stroke("#9AA3AD", 1.5) for y in (-0.6, -0.1, 0.4)],
                       *[Line([x, -1.1, 0], [x, 1.1, 0]).set_stroke("#9AA3AD", 1.5) for x in (-0.6, 0.3)],
                       Rectangle(width=3.0, height=0.4, fill_color="#3A7D44", fill_opacity=1, stroke_width=0).shift(UP * 0.9)
                       ).move_to([-4.3, 1.2, 0])
        sl = label("spreadsheets", 17).next_to(sheet, DOWN, buff=0.2)
        cr = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 8).scale(0.8).move_to(sheet)
        gm = monitor(3.2, 2.2).move_to([-0.2, 1.3, 0])
        px = pixel_grid(11, 18, 0.16, lambda r, c: sunset_color(r, c, 11, 18), gap=1.0).move_to(gm.screen)
        pad = gamepad(1.3).move_to([-0.2, -0.75, 0])
        gml = label("video games", 17, GREEN_L).next_to(pad, DOWN, buff=0.2)
        self.play(FadeIn(sheet, shift=UP * 0.2), FadeIn(sl), run_time=0.6)
        self.play(Create(cr), sheet.animate.set_opacity(0.4), run_time=0.5)
        self.play(FadeIn(gm, shift=UP * 0.3), FadeIn(px), FadeIn(pad, shift=UP * 0.3), FadeIn(gml), run_time=0.9)
        self.play(Wiggle(pad), run_time=0.8)
        self.at(0.76)
        # the backers
        self.play(*[FadeOut(m, shift=LEFT * 0.6) for m in self.content()], run_time=0.5)
        jn = jensen(1.0).stand([-3.0, -3.1, 0])
        inv = VGroup(investor(0, 1.0).stand([1.2, -3.1, 0]), investor(1, 1.0).stand([4.0, -3.1, 0]))
        l1 = T("Sequoia Capital", 19, WHITE_, BOLD).next_to(inv[0], UP, buff=0.2)
        l2 = T("Sutter Hill Ventures", 19, WHITE_, BOLD).next_to(inv[1], UP, buff=0.2)
        coins = coin_stack(6, 0.7).move_to([-0.9, -1.5, 0])
        vc = label("venture backing", 18, GOLD_).next_to(coins, UP, buff=0.2)
        fl = floor_line(FW, -3.1)
        self.play(Create(fl), FadeIn(jn, shift=RIGHT * 0.3),
                  LaggedStart(*[FadeIn(p, shift=LEFT * 0.3) for p in inv], lag_ratio=0.3), run_time=0.9)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.5)
        self.play(inv[0].raise_arm(L_, 65), jn.raise_arm(R_, 65), FadeIn(coins, shift=LEFT * 0.8), FadeIn(vc),
                  run_time=0.7)
        self.play(jn.hop(0.08), inv[1].nod(), run_time=max(0.3, self.left() - 0.5))


def file_icon(name, color=PANEL_L):
    b = Polygon([-0.45, -0.55, 0], [0.45, -0.55, 0], [0.45, 0.35, 0], [0.2, 0.6, 0], [-0.45, 0.6, 0],
                fill_color=color, fill_opacity=1, stroke_color=GREY_, stroke_width=1.5)
    fold = Polygon([0.2, 0.6, 0], [0.2, 0.35, 0], [0.45, 0.35, 0], fill_color=GREY_D, fill_opacity=1, stroke_width=0)
    t = T(name, 15, WHITE_, BOLD).move_to([0, -0.1, 0])
    return VGroup(b, fold, t)


class CH02_SC04B(DocScene):
    def build(self):
        files = VGroup(*[file_icon(f"NV_{i:02d}") for i in range(1, 7)]).arrange(RIGHT, buff=0.35).move_to([0, 1.6, 0])
        cap = label("early files: N V, for 'next version'", 18).next_to(files, DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.3) for f in files], lag_ratio=0.12), run_time=1.4)
        self.play(FadeIn(cap), run_time=0.5)
        self.play(LaggedStart(*[Indicate(f[2], color=GREEN_L, scale_factor=1.25) for f in files], lag_ratio=0.1),
                  run_time=1.6)
        self.at(0.3)
        # the Latin word
        letters = VGroup(*[T(ch, 110, WHITE_, BOLD, font=FONT_DISPLAY) for ch in "invidia"]).arrange(RIGHT, buff=0.06,
                                                                                               aligned_edge=DOWN)
        letters.move_to([0, -0.9, 0])
        lat = VGroup(T("Latin", 18, GREY_), T("invidia: envy", 26, GREY_L, MEDIUM)).arrange(DOWN, buff=0.1
                                                                                         ).next_to(letters, DOWN, buff=0.45)
        self.play(files.animate.scale(0.7).shift(UP * 0.9), cap.animate.shift(UP * 1.2).set_opacity(0.5),
                  LaggedStart(*[FadeIn(l, shift=UP * 0.4) for l in letters], lag_ratio=0.08), run_time=1.3)
        self.play(FadeIn(lat, shift=UP * 0.2), letters[1].animate.set_color(GREEN), letters[2].animate.set_color(GREEN),
                  run_time=0.8)
        self.at(0.6)
        name = T("NVIDIA", 120, WHITE_, BOLD, font=FONT_DISPLAY).move_to([0.2, -0.8, 0])
        self.play(FadeOut(letters[0], shift=LEFT * 0.5), ReplacementTransform(VGroup(*letters[1:]), name),
                  FadeOut(lat), run_time=1.1)
        eye = VGroup(Ellipse(width=2.2, height=1.0, stroke_color=GREEN, stroke_width=6),
                     Circle(radius=0.36, fill_color=GREEN, fill_opacity=1, stroke_width=0),
                     Circle(radius=0.14, fill_color=BG, fill_opacity=1, stroke_width=0)).move_to([-4.9, -0.8, 0])
        gl = glow(name, GREEN, 5, 30, 0.05)
        env = T("green with envy", 24, GREEN_L, MEDIUM).next_to(name, DOWN, buff=0.4)
        self.play(name.animate.set_color(GREEN), FadeIn(gl), FadeIn(eye, scale=0.5), FadeIn(env, shift=UP * 0.2),
                  run_time=1.0)
        self.play(eye[1].animate.shift(RIGHT * 0.25), eye[2].animate.shift(RIGHT * 0.25), run_time=0.8)
        self.play(eye[1].animate.shift(LEFT * 0.25), eye[2].animate.shift(LEFT * 0.25),
                  run_time=max(0.4, self.left() - 0.5))


class CH02_SC05(DocScene):
    def build(self):
        # chicken and egg
        a = VGroup(panel(3.6, 1.2, 0.2), T("No games need the chip", 19, WHITE_, BOLD)).move_to([-3.0, 1.8, 0])
        b = VGroup(panel(3.6, 1.2, 0.2), T("No chip for games to use", 19, WHITE_, BOLD)).move_to([3.0, 1.8, 0])
        arc1 = CurvedArrow(a.get_top() + RIGHT * 0.8, b.get_top() + LEFT * 0.8, angle=-0.9, color=AMBER, stroke_width=4)
        arc2 = CurvedArrow(b.get_bottom() + LEFT * 0.8, a.get_bottom() + RIGHT * 0.8, angle=-0.9, color=AMBER, stroke_width=4)
        yr = tag("1993", GREY_D, fg=WHITE_).move_to([0, 1.8, 0])
        self.play(FadeIn(a, shift=RIGHT * 0.3), FadeIn(yr), run_time=0.7)
        self.play(Create(arc1), FadeIn(b, shift=LEFT * 0.3), run_time=0.9)
        self.play(Create(arc2), run_time=0.8)
        loop = VGroup(arc1, arc2)
        self.play(ShowPassingFlash(arc1.copy().set_stroke(GOLD_, 7), time_width=0.4),
                  ShowPassingFlash(arc2.copy().set_stroke(GOLD_, 7), time_width=0.4), run_time=1.6)
        self.at(0.27)
        self.play(VGroup(a, b, loop, yr).animate.scale(0.6).move_to([0, 2.65, 0]).fade(0.45), run_time=0.8)
        # the crowd of rivals
        names = ["3dfx", "ATI", "S3", "Matrox", "Rendition"]
        cols = [RED_, AMBER, BLUE_, PURPLE_, TEAL_]
        rng = np.random.default_rng(11)
        rivals = VGroup()
        slots = [(x, y) for y in (0.55, -0.75, -2.05) for x in np.linspace(-5.6, 5.6, 9)]
        order = rng.permutation(len(slots))
        named_at = {int(order[i]): i for i in range(5)}
        nv_slot = int(order[5])
        for k, (x, y) in enumerate(slots):
            if k in named_at:
                i = named_at[k]
                c = chip(0.95, names[i], cols[i], 6, k, die=False, text_size=13)
            elif k == nv_slot:
                c = chip(0.95, "NVIDIA", GREEN, 6, k, die=False, text_size=13)
            else:
                c = chip(0.95, "", GREY_D, 6, k).set_opacity(0.55)
            c.move_to([x + rng.uniform(-0.08, 0.08), y + rng.uniform(-0.08, 0.08), 0])
            rivals.add(c)
        nvc = rivals[nv_slot]
        self.play(LaggedStart(*[FadeIn(rivals[int(k)], scale=0.5) for k in order[::-1]], lag_ratio=0.06), run_time=3.2)
        cnt = label("dozens of companies, one new market", 19).move_to([0, -3.2, 0])
        ring = glow(nvc[1], GREEN, 5, 28, 0.08)
        self.play(FadeIn(cnt), FadeIn(ring), run_time=0.6)
        self.play(LaggedStart(*[Wiggle(rivals[k], scale_value=1.12) for k in named_at], lag_ratio=0.25), run_time=2.4)
        self.at(0.66)
        self.wipe()
        # the danger of being early
        ax = VGroup(Line([-5.2, -2.4, 0], [5.4, -2.4, 0]), Line([-5.2, -2.4, 0], [-5.2, 2.0, 0])).set_stroke(GREY_D, 2.5)
        xl = label("time", 15, GREY_).next_to(ax[0], DOWN, buff=0.12).align_to(ax[0], RIGHT)
        market = VMobject().set_points_smoothly([[-5.2, -2.3, 0], [-2.5, -2.2, 0], [0, -1.9, 0], [2.2, -0.7, 0],
                                                 [3.8, 0.9, 0], [5.2, 1.9, 0]]).set_stroke(GREEN, 4.5)
        cash = VMobject().set_points_smoothly([[-5.2, 1.4, 0], [-3.4, 0.6, 0], [-1.6, -0.5, 0], [0.2, -1.6, 0],
                                               [1.6, -2.35, 0]]).set_stroke(AMBER, 4.5)
        ml = label("market demand", 17, GREEN_L).move_to([4.2, 2.3, 0])
        cl = label("your cash", 17, AMBER).move_to([-3.8, 1.9, 0])
        head = headline("The danger of being early", 36).move_to([0, 3.0, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(ax), FadeIn(xl), run_time=0.8)
        self.play(Create(cash), FadeIn(cl), run_time=1.6)
        self.play(Create(market), FadeIn(ml), run_time=1.8)
        gap = DashedLine([1.6, -2.35, 0], [1.6, -1.1, 0]).set_stroke(RED_, 3)
        gt = VGroup(T("survive", 18, RED_, BOLD), T("this gap", 18, RED_, BOLD)).arrange(DOWN, buff=0.05
                                                                                     ).move_to([3.0, -1.75, 0])
        d = Dot([1.6, -2.35, 0], radius=0.1, color=RED_)
        self.play(Create(gap), FadeIn(gt), GrowFromCenter(d), run_time=0.7)
        self.play(Flash(d, color=RED_, flash_radius=0.35), run_time=max(0.4, self.left() - 0.5))
