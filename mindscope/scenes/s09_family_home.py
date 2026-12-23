"""Lesson 9: The myth of the family home."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *


def pipes_panel(title, rows, start, x, y_top, w=4.4, in_color=MONEY_IN):
    panel = RoundedRectangle(corner_radius=0.2, width=w, height=0.55 * (len(rows) + 3) + 0.3, fill_color=PANEL, fill_opacity=0.97, stroke_color=LINE, stroke_width=2)
    panel.move_to([x, y_top, 0], aligned_edge=UP)
    t = head(title, 20, MUTED).move_to(panel.get_top() + DOWN * 0.35)
    return panel, t


class L09FamilyHome(DocScene):
    def construct(self):
        self.chapter_card(9, "The Myth of the Family Home", "j01")
        tg = tag("ILLUSTRATIVE").to_corner(DR, buff=0.3).set_z_index(200)

        sky = Rectangle(width=40, height=12, fill_color=ManimColor("#1B2843"), fill_opacity=1, stroke_width=0)
        grass = Rectangle(width=40, height=2.6, fill_color=GRASS, fill_opacity=1, stroke_width=0).move_to([0, -3.0, 0])
        path_ = Rectangle(width=40, height=0.25, fill_color=LINE, fill_opacity=1, stroke_width=0).move_to([0, -1.8, 0])
        home = house(ManimColor("#30406A"), ManimColor("#9C4A54"), 3.6, 2.6).move_to([-3.4, -0.4, 0])
        rental = house(ManimColor("#2F4A3E"), ManimColor("#3E7A5B"), 3.6, 2.6).move_to([10.8, -0.4, 0])
        fence = VGroup(*[Rectangle(width=0.08, height=0.5, fill_color=CREAM, fill_opacity=0.7, stroke_width=0).move_to([x, -1.5, 0]) for x in np.arange(-8, 16, 0.35)])
        world = VGroup(sky, grass, path_, fence, home, rental)

        # ---------------------------------------------- j02: the keys
        with self.beat("j02") as b:
            al = alex(mood="smile", size=2.6).move_to_feet([0.6, -3.4, 0])
            self.play(FadeIn(world), FadeIn(tg), run_time=0.8)
            self.play(FadeIn(al, shift=LEFT * 0.4), run_time=0.5)
            key = VGroup(Circle(radius=0.16, stroke_color=GOLD, stroke_width=6), Line(RIGHT * 0.16, RIGHT * 0.6, stroke_color=GOLD, stroke_width=6),
                         Line(RIGHT * 0.45, RIGHT * 0.45 + DOWN * 0.15, stroke_color=GOLD, stroke_width=6)).move_to([2.6, 1.4, 0])
            self.play(FadeIn(key, shift=DOWN * 0.3), run_time=0.5)
            self.play(key.animate.move_to(al.get_center() + RIGHT * 0.5 + UP * 0.2), al.to(pose="celebrate", mood="grin"), run_time=0.7)
            rng = np.random.default_rng(3)
            conf = VGroup(*[Rectangle(width=0.1, height=0.18, fill_color=c, fill_opacity=1, stroke_width=0).move_to(al.top() + UP * 0.1).rotate(rng.uniform(0, PI))
                            for c in [GOLD, MONEY_IN, ALEX, JORDAN, MONEY_OUT] * 8])
            self.play(*[cf.animate.shift(np.array([rng.uniform(-3, 3), rng.uniform(-1.0, 2.6), 0])).rotate(rng.uniform(-3, 3)) for cf in conf], run_time=1.0, rate_func=rate_functions.ease_out_cubic)
            self.play(FadeOut(conf, shift=DOWN * 1.2), run_time=max(0.5, b.d - 4.0))

        # ---------------------------------------------- j03: Kiyosaki's claim
        with self.beat("j03") as b:
            self.play(FadeOut(key), al.to(pose="relaxed", mood="smile"), run_time=0.5)
            self.wait(max(0.2, b.d * 0.5 - 0.5))
            claim = head("YOUR HOUSE IS NOT AN ASSET", 40, TEXT).move_to([0, 3.0, 0]).set_z_index(20)
            qm = head("?", 52, GOLD).next_to(claim, RIGHT, buff=0.1).set_z_index(20)
            band = Rectangle(width=20, height=1.2, fill_color=BG_DEEP, fill_opacity=0.85, stroke_width=0).move_to(claim).set_z_index(19)
            self.play(FadeIn(band), Write(claim), al.to(mood="shocked"), run_time=1.4)
            self.wait(0.4)
            self.play(stamp_in(qm), run_time=0.4)

        # ---------------------------------------------- j04: monthly bills
        with self.beat("j04") as b:
            self.play(FadeOut(band), FadeOut(claim), FadeOut(qm), al.to(mood="worried"), run_time=0.5)
            panel = RoundedRectangle(corner_radius=0.2, width=4.6, height=3.5, fill_color=PANEL, fill_opacity=0.97, stroke_color=LINE, stroke_width=2).move_to([4.2, 1.2, 0])
            pt = head("EVERY MONTH", 20, MUTED).move_to(panel.get_top() + DOWN * 0.35)
            self.play(FadeIn(panel), FadeIn(pt), run_time=0.4)
            costs = [("Mortgage", 1200), ("Property tax", 200), ("Insurance", 90), ("Repairs & upkeep", 150)]
            total = mono("$0", 32, MONEY_OUT).move_to([panel.get_right()[0] - 0.3, panel.get_bottom()[1] + 0.45, 0], aligned_edge=RIGHT)
            tl = body("Out of pocket", 20, TEXT, weight=BOLD).move_to([panel.get_left()[0] + 0.3, panel.get_bottom()[1] + 0.45, 0], aligned_edge=LEFT)
            self.play(FadeIn(total), FadeIn(tl), run_time=0.3)
            run = 0
            per = (b.d - 0.8) / 4
            for i, (l, a) in enumerate(costs):
                y = panel.get_top()[1] - 0.85 - i * 0.5
                lt = body(l, 18, MUTED, weight=BOLD).move_to([panel.get_left()[0] + 0.3, y, 0], aligned_edge=LEFT)
                vt = mono(f"-${a:,}", 22, MONEY_OUT).move_to([panel.get_right()[0] - 0.3, y, 0], aligned_edge=RIGHT)
                self.play(FadeIn(lt), FadeIn(vt), flow(home.get_right(), [home.get_right()[0] + 1.0, -3.6, 0], MONEY_OUT, n=4, angle=-0.6, run_time=per * 0.8),
                          count(total, run, run + a, lambda v: "-" + money(v), run_time=per * 0.8, align=RIGHT, color=MONEY_OUT), run_time=per * 0.8)
                run += a
                self.wait(per * 0.2)
            pb = pocket_badge(False, 0.75).next_to(home, UP, buff=0.2)
            self.play(FadeIn(pb, scale=0.7), run_time=0.4)

        # ---------------------------------------------- j05: the whole picture
        with self.beat("j05") as b:
            self.wait(0.6)
            ghost = VGroup(RoundedRectangle(corner_radius=0.12, width=3.0, height=0.8, fill_color=PANEL_HI, fill_opacity=0.9, stroke_color=MUTED, stroke_width=2),
                           body("Rent you'd pay anyway", 17, TEXT, weight=BOLD)).move_to([4.2, -1.3, 0])
            ghost[1].move_to(ghost[0])
            self.play(FadeIn(ghost, shift=UP * 0.2), run_time=0.6)
            eqbar = bar_meter(3.2, 0.3, 0.0, GOLD).move_to([-3.4, -2.4, 0])
            eql = body("Equity", 17, GOLD, weight=BOLD).next_to(eqbar, LEFT, buff=0.2)
            self.wait(max(0.2, b.d * 0.25 - 0.6))
            self.add(eqbar, eql)
            full = bar_meter(3.2, 0.3, 0.45, GOLD).move_to(eqbar)
            self.play(Transform(eqbar, full), FadeIn(eql), run_time=2.0)
            anchor = VGroup(Circle(radius=0.12, stroke_color=TEXT, stroke_width=4), Line(UP * -0.12, DOWN * 0.7, stroke_color=TEXT, stroke_width=5),
                            Arc(radius=0.45, start_angle=PI + 0.3, angle=PI - 0.6, stroke_color=TEXT, stroke_width=5).shift(DOWN * 0.35),
                            Line(LEFT * 0.25, RIGHT * 0.25, stroke_color=TEXT, stroke_width=5).shift(DOWN * 0.1)).move_to([4.2, -2.9, 0]).scale(0.6)
            stab = body("Stability", 18, TEXT, weight=BOLD).next_to(anchor, RIGHT, buff=0.2)
            self.wait(max(0.2, b.d * 0.35 - 2.0))
            self.play(FadeIn(anchor), FadeIn(stab), run_time=0.6)
            dep = pocket_badge(False, 0.75, neutral=True).move_to(pb)
            dl = head("IT DEPENDS", 22, MUTED).next_to(dep, RIGHT, buff=0.15)
            self.play(Transform(pb, dep), FadeIn(dl), al.to(mood="thinking"), run_time=0.7)

        # ---------------------------------------------- j06: the rental next door
        with self.beat("j06") as b:
            self.play(*self.fade_all(keep=(world, al, tg)), run_time=0.5)
            self.remove(*self.stage_mobs(keep=(world, al, tg)))
            self.play(world.animate.shift(LEFT * 14.2), al.animate.shift(LEFT * 14.2), run_time=1.6, rate_func=rate_functions.ease_in_out_cubic)
            self.remove(al)
            ten = Person(extra_style(ManimColor("#C9A227"), 4, "curly"), mood="smile", size=2.4).move_to_feet([-3.0, -3.4, 0])
            sign = VGroup(RoundedRectangle(corner_radius=0.06, width=2.2, height=0.5, fill_color=MONEY_IN, fill_opacity=1, stroke_width=0), head("RENTAL", 20, INK))
            sign[1].move_to(sign[0])
            sign.next_to(rental, UP, buff=0.3)
            self.play(FadeIn(ten, shift=RIGHT * 0.4), FadeIn(sign), run_time=0.6)
            panel2 = RoundedRectangle(corner_radius=0.2, width=4.8, height=4.1, fill_color=PANEL, fill_opacity=0.97, stroke_color=LINE, stroke_width=2)
            panel2.move_to([4.6, 1.2, 0])
            rental_r = rental
            pt2 = head("EVERY MONTH", 20, MUTED).move_to(panel2.get_top() + DOWN * 0.35)
            rl = body("Rent", 19, TEXT, weight=BOLD).move_to([panel2.get_left()[0] + 0.3, panel2.get_top()[1] - 0.85, 0], aligned_edge=LEFT)
            rv = mono("+$1,650", 24, MONEY_IN).move_to([panel2.get_right()[0] - 0.3, panel2.get_top()[1] - 0.85, 0], aligned_edge=RIGHT)
            self.play(FadeIn(panel2), FadeIn(pt2), run_time=0.4)
            self.play(flow(ten.top(), rental_r.get_center(), MONEY_IN, n=7, angle=-0.6, run_time=1.4), FadeIn(rl), FadeIn(rv), run_time=1.4)

        # ---------------------------------------------- j07: what's left
        with self.beat("j07") as b:
            costs = [("Mortgage", 1050), ("Property tax", 180), ("Insurance", 80), ("Maintenance", 120), ("Vacancy allowance", 100)]
            left = mono("$1,650", 30, MONEY_IN).move_to([panel2.get_right()[0] - 0.3, panel2.get_bottom()[1] + 0.42, 0], aligned_edge=RIGHT)
            ll = body("What's left", 19, TEXT, weight=BOLD).move_to([panel2.get_left()[0] + 0.3, panel2.get_bottom()[1] + 0.42, 0], aligned_edge=LEFT)
            self.play(FadeIn(left), FadeIn(ll), run_time=0.3)
            rem = 1650
            per = (b.d * 0.6) / 5
            for i, (l, a) in enumerate(costs):
                y = panel2.get_top()[1] - 1.3 - i * 0.42
                lt = body(l, 17, MUTED, weight=BOLD).move_to([panel2.get_left()[0] + 0.3, y, 0], aligned_edge=LEFT)
                vt = mono(f"-${a:,}", 20, MONEY_OUT).move_to([panel2.get_right()[0] - 0.3, y, 0], aligned_edge=RIGHT)
                self.play(FadeIn(lt), FadeIn(vt), count(left, rem, rem - a, lambda v: money(v), run_time=per, align=RIGHT, color=MONEY_IN), run_time=per)
                rem -= a
            self.play(left.animate.set_color(GOLD), Circumscribe(VGroup(ll, left), color=GOLD), run_time=0.9)
            jw = wallet(GOLD, "Owner", w=1.0).move_to([-5.6, 2.6, 0])
            self.play(FadeIn(jw), flow(rental.get_center(), jw.get_center(), GOLD, n=5, kind="coin", angle=0.5, run_time=1.4))
            pb2 = pocket_badge(True, 0.75).next_to(rental, LEFT, buff=0.25).shift(UP * 0.8)
            self.play(FadeIn(pb2, scale=0.7), run_time=0.4)

        # ---------------------------------------------- j08: comparison board
        with self.beat("j08") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            hdr = VGroup(body("", 18), head("HOME", 24, ManimColor("#9C4A54").lighter(0.3)), head("RENTAL", 24, MONEY_IN))
            rows_spec = [("Purpose", "Shelter", "Income"), ("Monthly cash flow", "-$1,640", "+$120"),
                         ("Builds equity", "Yes", "Yes"), ("Appreciation", "Possible, not guaranteed", "Possible, not guaranteed"),
                         ("Judge it by", "Stability, cost vs renting", "Cash flow, risk, returns")]
            xs = [-4.4, 0.2, 4.4]
            board = VGroup()
            y = 2.6
            for j, h_ in enumerate(hdr):
                h_.move_to([xs[j], y, 0])
            board.add(hdr)
            mini_h = house(ManimColor("#30406A"), ManimColor("#9C4A54"), 1.0, 0.7).next_to(hdr[1], LEFT, buff=0.2)
            mini_r = house(ManimColor("#2F4A3E"), ManimColor("#3E7A5B"), 1.0, 0.7).next_to(hdr[2], LEFT, buff=0.2)
            self.play(FadeIn(hdr), FadeIn(mini_h), FadeIn(mini_r), run_time=0.6)
            per = (b.d - 1.4) / len(rows_spec)
            for i, (l, a, r) in enumerate(rows_spec):
                yy = y - 0.95 - i * 0.9
                bg = Rectangle(width=13.0, height=0.8, fill_color=PANEL if i % 2 == 0 else BG, fill_opacity=1, stroke_width=0).move_to([0, yy, 0]).set_z_index(-1)
                cl = body(l, 19, MUTED, weight=BOLD).move_to([xs[0], yy, 0])
                ca = body(a, 19, TEXT, weight=BOLD).move_to([xs[1], yy, 0])
                cr = body(r, 19, TEXT, weight=BOLD).move_to([xs[2], yy, 0])
                if l == "Monthly cash flow":
                    ca = mono(a, 22, MONEY_OUT).move_to([xs[1], yy, 0]); cr = mono(r, 22, MONEY_IN).move_to([xs[2], yy, 0])
                fit_width(ca, 3.9); fit_width(cr, 3.9)
                self.play(FadeIn(bg), FadeIn(cl), FadeIn(ca, shift=LEFT * 0.1), FadeIn(cr, shift=LEFT * 0.1), run_time=0.5)
                self.wait(max(0.1, per - 0.5))
        self.show_key_line("A HOME IS SHELTER FIRST. AN INVESTMENT PROPERTY IS JUDGED BY ITS NUMBERS.", hold=2.6, size=36)
        self.clear_stage(0.5)
