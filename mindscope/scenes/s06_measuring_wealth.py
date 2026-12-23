"""Lesson 6: Measuring wealth. Runway and freedom ratio."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *

A_COL = ManimColor("#E07A5F")
B_COL = ManimColor("#3FA66A")


def screen(title, color, w=5.6, h=5.2):
    bez = RoundedRectangle(corner_radius=0.2, width=w, height=h, fill_color=ManimColor("#0B0F17"), fill_opacity=1, stroke_color=LINE, stroke_width=3)
    scr = RoundedRectangle(corner_radius=0.12, width=w - 0.3, height=h - 0.3, fill_color=PANEL, fill_opacity=1, stroke_width=0)
    hdr = Rectangle(width=w - 0.3, height=0.7, fill_color=color, fill_opacity=0.9, stroke_width=0).move_to(scr.get_top() + DOWN * 0.35)
    t = head(title, 26, INK).move_to(hdr)
    stand = Rectangle(width=0.3, height=0.6, fill_color=STEEL, fill_opacity=1, stroke_width=0).next_to(bez, DOWN, buff=0)
    return VGroup(stand, bez, scr, hdr, t)


def row(label, value, y, scr, color=TEXT):
    l = body(label, 21, MUTED, weight=BOLD).move_to([scr.get_left()[0] + 0.3, y, 0], aligned_edge=LEFT)
    v = mono(value, 28, color).move_to([scr.get_right()[0] - 0.3, y, 0], aligned_edge=RIGHT)
    return VGroup(l, v)


class L06MeasuringWealth(DocScene):
    def construct(self):
        self.chapter_card(6, "Measuring Wealth", "g01")
        tg = tag("ILLUSTRATIVE").to_corner(DR, buff=0.3).set_z_index(200)

        # ---------------------------------------------- g02: who is wealthier?
        with self.beat("g02") as b:
            wall = Rectangle(width=20, height=10, fill_color=ManimColor("#0D1424"), fill_opacity=1, stroke_width=0)
            sA = screen("PERSON A", A_COL).move_to([-3.4, 0.5, 0])
            sB = screen("PERSON B", B_COL).move_to([3.4, 0.5, 0])
            top_y = sA[2].get_top()[1] - 1.2
            rA = [row("Monthly salary", "$10,000", top_y, sA[2], TEXT)]
            rB = [row("Monthly salary", "$4,000", top_y, sB[2], TEXT)]
            self.play(FadeIn(wall), FadeIn(sA, shift=UP * 0.3), FadeIn(sB, shift=UP * 0.3), FadeIn(tg), run_time=0.9)
            self.play(FadeIn(rA[0]), run_time=0.5)
            self.play(count(rA[0][1], 0, 10000, lambda v: money(v), run_time=1.0, align=RIGHT))
            self.play(FadeIn(rB[0]), run_time=0.5)
            self.play(count(rB[0][1], 0, 4000, lambda v: money(v), run_time=1.0, align=RIGHT))
            q = stamp("WHO IS WEALTHIER?", GOLD, 40).move_to([0, 0.2, 0]).set_z_index(30)
            self.play(stamp_in(q), run_time=0.5)
            clk = VGroup(Circle(radius=0.45, fill_color=CREAM, fill_opacity=1, stroke_color=INK, stroke_width=3), Line(ORIGIN, UP * 0.34, stroke_color=INK, stroke_width=4)).move_to([0, -2.6, 0]).set_z_index(30)
            self.play(FadeIn(clk), run_time=0.3)
            self.play(Rotate(clk[1], -TAU, about_point=clk[0].get_center(), rate_func=rate_functions.linear), run_time=max(1.5, b.d - 6.0))

        # ---------------------------------------------- g03: the rest of the dashboard
        with self.beat("g03", min_d=6.5) as b:
            self.play(FadeOut(q), FadeOut(clk), run_time=0.4)
            specs = [("Monthly spending", "$9,600", "$2,000", MONEY_OUT, MONEY_OUT),
                     ("Liquid savings", "$12,000", "$30,000", TEXT, TEXT),
                     ("Passive income", "$0", "$1,400", MUTED, MONEY_IN)]
            for i, (l, a, b_, ca, cb) in enumerate(specs):
                y = top_y - 0.85 * (i + 1)
                ra, rb = row(l, a, y, sA[2], ca), row(l, b_, y, sB[2], cb)
                rA.append(ra); rB.append(rb)
                self.play(FadeIn(ra, shift=DOWN * 0.2), FadeIn(rb, shift=DOWN * 0.2), run_time=0.7)
                self.wait(0.6)
            self.play(Indicate(rB[3], color=MONEY_IN), Indicate(rA[1], color=MONEY_OUT), run_time=1.0)

        # ---------------------------------------------- g04: measure one, runway
        with self.beat("g04") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            ttl = head("MEASURE 1: RUNWAY", 30, BLUE).move_to([0, 3.2, 0])
            f = fraction("Liquid resources", "Monthly essential expenses", size=28).move_to([1.0, 1.6, 0])
            fl = head("Runway  =", 30, TEXT).next_to(f, LEFT, buff=0.3)
            self.play(Write(ttl), run_time=0.7)
            self.play(FadeIn(fl), FadeIn(f[0]), Create(f[1]), FadeIn(f[2]), run_time=1.2)
            sub = body("If income stopped today, how many months could you cover the essentials?", 20, MUTED, weight=BOLD).next_to(f, DOWN, buff=0.4)
            fit_width(sub, 12)
            self.play(FadeIn(sub), run_time=0.6)

        # ---------------------------------------------- g05: two runways
        with self.beat("g05") as b:
            self.play(FadeOut(sub), VGroup(ttl, fl, f).animate.scale(0.7).move_to([0, 3.1, 0]), run_time=0.6)
            nl = NumberLine(x_range=[0, 18, 1], length=11.0, include_numbers=False, color=MUTED, stroke_width=2,
                            tick_size=0.06).move_to([0.4, -2.9, 0])
            nums = VGroup(*[body(str(m), 15, MUTED).next_to(nl.n2p(m), DOWN, buff=0.12) for m in range(0, 19, 3)])
            ml = body("months", 16, MUTED, weight=BOLD).next_to(nl, RIGHT, buff=0.2)
            self.play(Create(nl), FadeIn(nums), FadeIn(ml), run_time=0.8)
            lanes = []
            for i, (who, col, sav, ess, months) in enumerate((("A", A_COL, 12000, 3000, 4), ("B", B_COL, 30000, 2000, 15))):
                y = 0.9 - i * 1.8
                lab = head(f"PERSON {who}", 22, col).move_to([-5.6, y + 0.85, 0], aligned_edge=LEFT)
                calc = mono(f"{money(sav)} / {money(ess)}", 22, TEXT).next_to(lab, RIGHT, buff=0.4)
                bar0 = Rectangle(width=0.001, height=0.5, fill_color=col, fill_opacity=0.9, stroke_width=0).move_to([nl.n2p(0)[0], y - 0.15, 0], aligned_edge=LEFT)
                bar1 = Rectangle(width=nl.n2p(months)[0] - nl.n2p(0)[0], height=0.5, fill_color=col, fill_opacity=0.9, stroke_width=0).move_to([nl.n2p(0)[0], y - 0.15, 0], aligned_edge=LEFT)
                plane = VGroup(Polygon([0.3, 0, 0], [-0.25, 0.14, 0], [-0.25, -0.14, 0], fill_color=TEXT, fill_opacity=1, stroke_width=0),
                               Polygon([0.02, 0, 0], [-0.12, 0.32, 0], [-0.2, 0.32, 0], [-0.1, 0, 0], fill_color=TEXT, fill_opacity=1, stroke_width=0),
                               Polygon([0.02, 0, 0], [-0.12, -0.32, 0], [-0.2, -0.32, 0], [-0.1, 0, 0], fill_color=TEXT, fill_opacity=1, stroke_width=0)).move_to(bar0.get_left() + UP * 0.45)
                res = mono(f"{months} months", 26, col).move_to([nl.n2p(months)[0] + 1.0, y - 0.15, 0], aligned_edge=LEFT)
                lanes.append((lab, calc, bar0, bar1, plane, res, months, y, col))
            per = (b.d - 1.2) / 2
            for lab, calc, bar0, bar1, plane, res, months, y, col in lanes:
                self.play(FadeIn(lab), FadeIn(calc), FadeIn(plane), run_time=0.5)
                self.add(bar0)
                self.play(Transform(bar0, bar1), plane.animate.move_to(bar1.get_right() + UP * 0.45), run_time=min(3.0, per - 1.2), rate_func=rate_functions.ease_in_out_sine)
                self.play(FadeIn(res, shift=LEFT * 0.2), run_time=0.4)
                if months == 4:
                    cliff = VGroup(Line(bar1.get_right() + UP * 0.35, bar1.get_right() + DOWN * 0.7, stroke_color=MONEY_OUT, stroke_width=5),
                                   body("cliff", 16, MONEY_OUT, weight=BOLD).next_to(bar1.get_right(), DOWN, buff=0.45))
                    self.play(Create(cliff), Shake(plane, 0.04, 6, 0.5), run_time=0.5)
                self.wait(max(0.1, per - 3.0 - 1.4))
            punch = head("BIGGER SALARY, SHORTER RUNWAY", 26, GOLD).move_to([0.4, -1.9, 0]).shift(DOWN * 0.2)
            self.play(Write(punch), run_time=0.8)

        # ---------------------------------------------- g06: measure two, freedom ratio
        with self.beat("g06") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            ttl2 = head("MEASURE 2: FREEDOM RATIO", 30, GOLD).move_to([0, 3.2, 0])
            f2 = fraction("Sustainable passive income", "Monthly expenses", size=28).move_to([1.2, 1.6, 0])
            fl2 = head("Freedom ratio  =", 30, TEXT).next_to(f2, LEFT, buff=0.3)
            self.play(Write(ttl2), run_time=0.7)
            self.play(FadeIn(fl2), FadeIn(f2[0]), Create(f2[1]), FadeIn(f2[2]), run_time=1.2)
            sub2 = body("How much of your monthly cost do your assets already pay?", 20, MUTED, weight=BOLD).next_to(f2, DOWN, buff=0.4)
            self.play(FadeIn(sub2), run_time=0.6)

        # ---------------------------------------------- g07: two gauges
        with self.beat("g07") as b:
            self.play(FadeOut(sub2), VGroup(ttl2, fl2, f2).animate.scale(0.7).move_to([0, 3.1, 0]), run_time=0.6)
            gA = gauge(1.7, "PERSON A").move_to([-3.4, -0.9, 0])
            gB = gauge(1.7, "PERSON B").move_to([3.4, -0.9, 0])
            gA[-1].set_color(A_COL); gB[-1].set_color(B_COL)
            ind = body("100% = financial independence", 16, GOLD, weight=BOLD).move_to([0, -0.4, 0])
            self.play(FadeIn(gA), FadeIn(gB), FadeIn(ind), run_time=0.8)
            nA = gauge_needle(1.7, 0.0, A_COL).shift(gA[3].get_center())
            nB = gauge_needle(1.7, 0.0, B_COL).shift(gB[3].get_center())
            vA = mono("0%", 40, A_COL).next_to(gA[3], UP, buff=0.55)
            vB = mono("0%", 40, B_COL).next_to(gB[3], UP, buff=0.55)
            calcA = mono("$0 / $9,600", 20, MUTED).next_to(gA, DOWN, buff=0.25)
            calcB = mono("$1,400 / $2,000", 20, MUTED).next_to(gB, DOWN, buff=0.25)
            self.play(Create(nA), Create(nB), FadeIn(vA), FadeIn(vB), run_time=0.5)
            self.play(FadeIn(calcA), Shake(nA, 0.03, 4, 0.5), run_time=0.8)
            self.play(FadeIn(calcB), run_time=0.4)
            self.play(Rotate(nB, -PI * 0.7, about_point=gB[3].get_center()),
                      count(vB, 0, 70, lambda x: f"{x:.0f}%", run_time=1.8, color=B_COL), run_time=1.8)
            self.wait(max(0.3, b.d - 5.4 - 2.8))
            last = VGroup(body("Runway: how long you'd last", 20, BLUE, weight=BOLD),
                          body("Freedom ratio: how close you are to not needing the paycheck", 20, GOLD, weight=BOLD)).arrange(DOWN, buff=0.15).move_to([0, -3.4, 0])
            fit_width(last, 12.5)
            self.play(FadeOut(calcA), FadeOut(calcB), FadeIn(last, shift=UP * 0.2), run_time=0.7)

        # ---------------------------------------------- g08: two levers
        with self.beat("g08") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            ttl3 = head("TWO LEVERS", 30, TEXT).move_to([0, 3.2, 0])
            # lever 1: spending -> runway
            s1 = Line([-6.0, 1.6, 0], [-1.4, 1.6, 0], stroke_color=LINE, stroke_width=8)
            k1 = Circle(radius=0.17, fill_color=MONEY_OUT, fill_opacity=1, stroke_width=0).move_to(s1.get_end())
            l1 = body("Monthly essentials", 18, MUTED, weight=BOLD).next_to(s1, UP, buff=0.2)
            v1 = mono("$3,000", 26, MONEY_OUT).next_to(s1, DOWN, buff=0.25)
            rw = Rectangle(width=4 * 0.32, height=0.5, fill_color=A_COL, fill_opacity=0.9, stroke_width=0).move_to([-6.0, -0.6, 0], aligned_edge=LEFT)
            rwl = mono("4 months", 24, A_COL).next_to(rw, RIGHT, buff=0.2)
            rwt = body("Runway", 18, MUTED, weight=BOLD).next_to(rw, UP, buff=0.15).align_to(rw, LEFT)
            # lever 2: passive income -> gauge
            s2 = Line([1.4, 1.6, 0], [6.0, 1.6, 0], stroke_color=LINE, stroke_width=8)
            k2 = Circle(radius=0.17, fill_color=MONEY_IN, fill_opacity=1, stroke_width=0).move_to(s2.get_start())
            l2 = body("Passive income", 18, MUTED, weight=BOLD).next_to(s2, UP, buff=0.2)
            v2 = mono("$0", 26, MONEY_IN).next_to(s2, DOWN, buff=0.25)
            g3 = gauge(1.3).move_to([3.7, -1.4, 0])
            n3 = gauge_needle(1.3, 0.0, GOLD).shift(g3[3].get_center())
            gv = mono("0%", 30, GOLD).next_to(g3[3], UP, buff=0.4)
            self.play(Write(ttl3), FadeIn(VGroup(s1, k1, l1, v1, rw, rwl, rwt, s2, k2, l2, v2, g3, n3, gv)), run_time=1.0)
            rt = max(2.0, (b.d - 1.6) / 2)
            rw2 = Rectangle(width=6 * 0.32 * 2.0 / 2.0 * 1.0 + 0.0, height=0.5, fill_color=A_COL, fill_opacity=0.9, stroke_width=0).move_to(rw, aligned_edge=LEFT)
            rw2.stretch_to_fit_width(6 * 0.32).align_to(rw, LEFT)
            self.play(k1.animate.move_to(s1.point_from_proportion(0.66)), count(v1, 3000, 2000, lambda x: money(x), run_time=rt, color=MONEY_OUT),
                      Transform(rw, rw2), rwl.animate.next_to(rw2, RIGHT, buff=0.2), run_time=rt)
            self.play(Transform(rwl, mono("6 months", 24, A_COL).next_to(rw2, RIGHT, buff=0.2)), run_time=0.3)
            self.play(k2.animate.move_to(s2.point_from_proportion(0.6)), count(v2, 0, 1200, lambda x: money(x), run_time=rt, color=MONEY_IN),
                      Rotate(n3, -PI * 0.6, about_point=g3[3].get_center()), count(gv, 0, 60, lambda x: f"{x:.0f}%", run_time=rt, color=GOLD), run_time=rt)

        # ---------------------------------------------- g09: income vs wealth
        with self.beat("g09") as b:
            self.play(*self.fade_all(keep=(tg,)), run_time=0.6)
            inc = VGroup(head("INCOME", 40, MONEY_IN), body("how much flows in", 22, MUTED, weight=BOLD)).arrange(DOWN, buff=0.2).move_to([-3.4, 1.0, 0])
            wl = VGroup(head("WEALTH", 40, GOLD), body("how long you can stand still", 22, MUTED, weight=BOLD)).arrange(DOWN, buff=0.2).move_to([3.4, 1.0, 0])
            tap = flow([-5.4, 3.4, 0], [-3.4, -1.4, 0], MONEY_IN, n=10, angle=0.0001, run_time=2.4)
            hg = VGroup(Polygon([-0.5, 0.7, 0], [0.5, 0.7, 0], [0.05, 0, 0], [0.5, -0.7, 0], [-0.5, -0.7, 0], [-0.05, 0, 0],
                                stroke_color=GOLD, stroke_width=4, fill_opacity=0),
                        Polygon([-0.38, -0.6, 0], [0.38, -0.6, 0], [0, -0.15, 0], fill_color=GOLD, fill_opacity=0.8, stroke_width=0)).move_to([3.4, -1.6, 0])
            self.play(FadeIn(inc, shift=UP * 0.2), tap, run_time=2.4)
            self.play(FadeIn(wl, shift=UP * 0.2), FadeIn(hg), run_time=0.8)
            self.play(Rotate(hg, PI), run_time=1.0)
            dash = screen("DASHBOARD", GOLD, 4.2, 3.0).scale(0.8).move_to([0, -2.4, 0])
            rowsx = VGroup(*[Rectangle(width=2.6, height=0.16, fill_color=LINE, fill_opacity=1, stroke_width=0) for _ in range(4)]).arrange(DOWN, buff=0.18).move_to(dash[2].get_center() + DOWN * 0.25)
            rowsx[0].set_fill(MONEY_IN)
            self.wait(max(0.2, b.d * 0.5 - 4.8))
            self.play(FadeOut(hg), FadeIn(dash), FadeIn(rowsx), run_time=0.6)
            self.play(Indicate(rowsx[0], color=MONEY_IN, scale_factor=1.1), run_time=0.8)
        self.show_key_line("SALARY ALONE DOESN'T MEASURE WEALTH.", hold=2.2)
        self.clear_stage(0.5)
