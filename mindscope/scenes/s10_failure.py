"""Lesson 10: Embrace failure."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *


def tick_mark(color=MONEY_IN, r=0.28):
    c = Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0)
    t = VMobject(stroke_color=TEXT, stroke_width=5).set_points_as_corners([[-0.12, 0.0, 0], [-0.03, -0.1, 0], [0.13, 0.1, 0]]).move_to(c)
    return VGroup(c, t)


def cross_mark(color=MONEY_OUT, r=0.28):
    c = Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0)
    x = VGroup(Line([-0.1, -0.1, 0], [0.1, 0.1, 0], stroke_color=TEXT, stroke_width=5), Line([-0.1, 0.1, 0], [0.1, -0.1, 0], stroke_color=TEXT, stroke_width=5)).move_to(c)
    return VGroup(c, x)


class L10Failure(DocScene):
    def construct(self):
        self.chapter_card(10, "Embrace Failure", "k01")

        # ---------------------------------------------- k02: the first stall
        with self.beat("k02") as b:
            bg = VGroup(Rectangle(width=20, height=10, fill_color=ManimColor("#1B2438"), fill_opacity=1, stroke_width=0),
                        skyline(30, seed=40, color=ManimColor("#151E33"), hmin=1.6, hmax=3.6).align_to([0, -1.3, 0], DOWN),
                        Rectangle(width=20, height=2.8, fill_color=ManimColor("#222A3B"), fill_opacity=1, stroke_width=0).move_to([0, -2.8, 0]))
            stall = market_stall(ALEX, 3.0).scale(1.2).move_to([1.2, -1.3, 0])
            sgn = VGroup(RoundedRectangle(corner_radius=0.06, width=3.0, height=0.5, fill_color=PANEL, fill_opacity=1, stroke_width=0), head("ALEX ACCESSORIES", 18, ALEX))
            sgn[1].move_to(sgn[0])
            sgn.next_to(stall, UP, buff=0.1)
            boxes = VGroup(*[box_crate(WOOD, 0.5) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.04).next_to(stall, RIGHT, buff=0.2).align_to(stall, DOWN)
            al = alex(mood="smile", size=2.5).move_to_feet([-2.6, -3.4, 0])
            cal = calendar_page("DAY 1").scale(0.85).move_to([-5.4, 2.6, 0])
            self.play(FadeIn(bg), FadeIn(al), run_time=0.6)
            self.play(FadeIn(stall, shift=UP * 0.3), FadeIn(sgn), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(bx, shift=DOWN * 0.3) for bx in boxes], lag_ratio=0.08), al.to(pose="present_r", mood="grin"), run_time=1.2)
            self.play(FadeIn(cal), run_time=0.3)
            per = max(0.3, (b.d * 0.5 - 2.8) / 5)
            for d in range(2, 7):
                self.play(Transform(cal, calendar_page(f"DAY {d * 3}").scale(0.85).move_to(cal)), run_time=per)
            self.play(al.to(pose="stand", mood="worried"), run_time=0.5)
            rain = VGroup(*[Line(ORIGIN, DOWN * 0.3 + LEFT * 0.06, stroke_color=ManimColor("#7FA6E8"), stroke_width=2).move_to([x, y, 0])
                            for x, y in zip(np.random.default_rng(2).uniform(-7.5, 7.5, 70), np.random.default_rng(5).uniform(0, 4.5, 70))])
            rain.set_stroke(opacity=0.5)
            dim = Rectangle(width=20, height=12, fill_color=BG_DEEP, fill_opacity=0, stroke_width=0).set_z_index(5)
            self.add(dim, rain)
            rain.set_z_index(6)
            self.play(al.to(pose="head_hands", mood="sad", droop=0.08), rain.animate.shift(DOWN * 4.0), dim.animate.set_fill(opacity=0.45),
                      run_time=max(1.0, b.d - (time_spent := 3.6 + per * 5 + 0.5)), rate_func=rate_functions.linear)

        # ---------------------------------------------- k03: the GPS
        with self.beat("k03") as b:
            self.play(Iris(al.head_point(), closing=True, run_time=0.9))
            self.remove(*self.stage_mobs())
            self.reset_camera()
            dash = Rectangle(width=20, height=4, fill_color=ManimColor("#10141D"), fill_opacity=1, stroke_width=0).move_to([0, -2.8, 0])
            road_view = VGroup(Rectangle(width=20, height=6, fill_color=ManimColor("#1A2236"), fill_opacity=1, stroke_width=0).move_to([0, 2.0, 0]),
                               Polygon([-1.0, 1.0, 0], [1.0, 1.0, 0], [5.0, -1.0, 0], [-5.0, -1.0, 0], fill_color=ManimColor("#2A3142"), fill_opacity=1, stroke_width=0))
            g = gps("ROUTE NOT FOUND", MONEY_OUT).scale(1.45).move_to([0, -0.2, 0])
            self.add(road_view, dash, g)
            self.play(Iris(g.get_center(), closing=False, run_time=0.9))
            self.play(Indicate(g.label, color=MONEY_OUT, scale_factor=1.08), run_time=0.8)
            self.wait(max(1.6, b.d - 4.4))
            rec = fit_width(mono("RECALCULATING...", 36, GOLD), g.banner.width * 0.9).move_to(g.banner)
            spin = Arc(radius=0.42, angle=PI * 1.5, stroke_color=GOLD, stroke_width=6).move_to(g.arrow)
            self.play(Transform(g.label, rec), FadeOut(g.arrow), Create(spin), run_time=0.6)
            self.play(Rotate(spin, -TAU * 1.5, about_point=spin.get_arc_center()), run_time=1.6, rate_func=rate_functions.linear)

        # ---------------------------------------------- k04: write down what went wrong
        with self.beat("k04") as b:
            self.play(*self.fade_all(), run_time=0.5)
            page = notebook_page(6.4, 4.2).move_to([1.6, 0, 0])
            ttl = hand("What went wrong?", 46, INK).move_to(page[0].get_top() + DOWN * 0.6).shift(RIGHT * 0.3)
            items = VGroup(*[hand(t, 42, ManimColor("#B23A48")) for t in ("1. wrong location", "2. wrong price", "3. no marketing")]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            items.next_to(ttl, DOWN, buff=0.35).align_to(ttl, LEFT)
            al2 = alex(pose="think", mood="thinking", size=2.6).move_to_feet([-4.8, -3.3, 0])
            self.play(FadeIn(page, shift=UP * 0.3), FadeIn(al2), run_time=0.6)
            self.play(Write(ttl), run_time=0.9)
            for it in items:
                self.play(Write(it), run_time=0.9)
            worth = tag("WORTH MORE THAN THE LOST STOCK", GOLD, 18).next_to(page, DOWN, buff=0.2)
            self.play(FadeIn(worth, shift=UP * 0.15), al2.to(mood="determined"), run_time=0.6)

        # ---------------------------------------------- k05: the route of attempts
        with self.beat("k05") as b:
            self.play(*self.fade_all(), run_time=0.5)
            mapbg = Rectangle(width=20, height=10, fill_color=ManimColor("#13203A"), fill_opacity=1, stroke_width=0)
            grid = VGroup(*[Line([x, -5, 0], [x, 5, 0], stroke_color=ManimColor("#1C2C4C"), stroke_width=2) for x in np.arange(-8, 8, 1.0)],
                          *[Line([-9, y, 0], [9, y, 0], stroke_color=ManimColor("#1C2C4C"), stroke_width=2) for y in np.arange(-5, 5, 1.0)])
            pts = [[-6.2, -2.6, 0], [-4.2, -0.6, 0], [-1.8, -2.0, 0], [0.4, 0.2, 0], [2.6, -1.0, 0], [4.8, 1.2, 0], [6.2, 2.8, 0]]
            road = VMobject(stroke_color=MUTED, stroke_width=14).set_points_smoothly(pts)
            road.set_stroke(opacity=0.6)
            wp_names = ["Product nobody wanted", "Marketing flop", "Pricing mistake", "Improvement", "Repeat customer"]
            wp = VGroup()
            for i, nm in enumerate(wp_names):
                p = road.point_from_proportion((i + 1) / 6)
                mark = cross_mark() if i < 3 else tick_mark()
                mark.move_to(p)
                lab = body(nm, 18, TEXT, weight=BOLD).next_to(mark, UP if i % 2 == 0 else DOWN, buff=0.15)
                wp.add(VGroup(mark, lab))
            risk_bg = RoundedRectangle(corner_radius=0.12, width=4.0, height=0.36, fill_color=PANEL_HI, fill_opacity=1, stroke_width=0)
            risk = RoundedRectangle(corner_radius=0.12, width=4.0, height=0.36, fill_color=GOLD, fill_opacity=1, stroke_width=0)
            rl = body("Risk budget", 17, MUTED, weight=BOLD).next_to(risk_bg, UP, buff=0.1).align_to(risk_bg, LEFT)
            rg = VGroup(risk_bg, risk, rl).move_to([-4.4, 3.0, 0])
            walker = Dot(radius=0.18, color=ALEX).move_to(road.get_start())
            self.play(FadeIn(mapbg), FadeIn(grid), Create(road), FadeIn(rg), FadeIn(walker), run_time=1.0)
            per = (b.d - 1.4) / 3
            seg_prev = 0
            widths = [3.5, 3.0, 2.6]
            for i in range(3):
                target = (i + 1) / 6
                sub = road.get_subcurve(seg_prev, target)
                newr = RoundedRectangle(corner_radius=0.12, width=widths[i], height=0.36, fill_color=GOLD, fill_opacity=1, stroke_width=0).align_to(risk_bg, LEFT).set_y(risk_bg.get_y())
                anims = [MoveAlongPath(walker, sub), Transform(risk, newr)]
                self.play(*anims, run_time=per * 0.6)
                self.play(pop_in(wp[i][0], 0.3), FadeIn(wp[i][1]), run_time=per * 0.4)
                if i == 2:
                    lost = mono("-$300", 22, MONEY_OUT).next_to(wp[i][0], DOWN, buff=0.1)
                    self.play(FadeIn(lost), run_time=0.3)
                seg_prev = target

        # ---------------------------------------------- k06: improvement and a returning customer
        with self.beat("k06") as b:
            per = (b.d - 0.6) / 3
            hurt = body("each one hurt · none sank him", 20, GOLD, weight=BOLD).next_to(rg, DOWN, buff=0.25).align_to(rg, LEFT)
            self.play(FadeIn(hurt), Indicate(risk, color=GOLD), run_time=per * 0.7)
            self.wait(per * 0.3)
            green = VMobject(stroke_color=MONEY_IN, stroke_width=14).set_points_smoothly(pts)
            for i in range(3, 5):
                target = (i + 1) / 6
                sub = road.get_subcurve(seg_prev, target)
                gsub = green.get_subcurve(seg_prev, target)
                self.play(MoveAlongPath(walker, sub), Create(gsub), run_time=per * 0.6)
                self.play(pop_in(wp[i][0], 0.3), FadeIn(wp[i][1]), run_time=per * 0.25)
                if i == 4:
                    self.play(flow(wp[i][0].get_center() + RIGHT * 1.2 + UP * 0.6, wp[i][0].get_center(), GOLD, n=4, kind="coin", angle=0.5, run_time=per * 0.15 + 0.4))
                seg_prev = target
            self.play(MoveAlongPath(walker, road.get_subcurve(seg_prev, 1.0)), Create(green.get_subcurve(seg_prev, 1.0)), run_time=0.6)

        # ---------------------------------------------- k07: study it, survive it
        with self.beat("k07") as b:
            self.play(*self.fade_all(), run_time=0.5)
            left = VGroup(head("STUDY IT", 40, GOLD), body("so it teaches you", 22, MUTED, weight=BOLD)).arrange(DOWN, buff=0.15).move_to([-3.4, 1.6, 0])
            right = VGroup(head("SURVIVE IT", 40, MONEY_IN), body("so it doesn't finish you", 22, MUTED, weight=BOLD)).arrange(DOWN, buff=0.15).move_to([3.4, 1.6, 0])
            self.play(FadeIn(left, shift=UP * 0.2), run_time=0.7)
            self.play(FadeIn(right, shift=UP * 0.2), run_time=0.7)
            bets = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.5, height=0.5, fill_color=GOLD, fill_opacity=0.9, stroke_width=0) for _ in range(10)]).arrange(RIGHT, buff=0.1).move_to([0, -1.2, 0])
            bl = body("small bets", 20, MUTED, weight=BOLD).next_to(bets, DOWN, buff=0.2)
            big = RoundedRectangle(corner_radius=0.06, width=5.9, height=0.5, fill_color=MONEY_OUT, fill_opacity=0.9, stroke_width=0).move_to([0, -2.6, 0])
            bgl = body("one bet you can't afford to lose", 20, MONEY_OUT, weight=BOLD).next_to(big, DOWN, buff=0.2)
            self.wait(max(0.2, b.d * 0.35 - 1.4))
            self.play(LaggedStart(*[FadeIn(x, scale=0.6) for x in bets], lag_ratio=0.08), FadeIn(bl), run_time=1.2)
            self.play(FadeIn(big), FadeIn(bgl), run_time=0.6)
            xx = cross_mark(MONEY_OUT, 0.35).next_to(big, RIGHT, buff=0.3)
            tt = tick_mark(MONEY_IN, 0.35).next_to(bets, RIGHT, buff=0.3)
            self.play(pop_in(tt), pop_in(xx), run_time=0.6)
        self.show_key_line("FAILURE IS NOT THE OPPOSITE OF SUCCESS. IT CAN BE PART OF THE PROCESS OF LEARNING HOW TO SUCCEED.", hold=2.8, size=34)
        self.clear_stage(0.5)
