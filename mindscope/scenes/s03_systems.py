"""Lesson 3: Build systems, not just muscles."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *


def station(icon, label, color=STEEL):
    disc = Circle(radius=0.62, fill_color=PANEL_HI, fill_opacity=1, stroke_color=color, stroke_width=4)
    icon.scale_to_fit_height(0.62).move_to(disc)
    if icon.width > 0.9:
        icon.scale_to_fit_width(0.9)
    lab = body(label, 18, TEXT, weight=BOLD).next_to(disc, DOWN, buff=0.12)
    return VGroup(disc, icon, lab)


def envelope(color=CREAM):
    b = RoundedRectangle(corner_radius=0.04, width=0.9, height=0.58, fill_color=color, fill_opacity=1, stroke_width=0)
    flap = Polygon(b.get_corner(UL), b.get_corner(UR), b.get_center() + DOWN * 0.05, fill_color=color.darker(0.12), fill_opacity=1, stroke_width=0)
    d = mono("$", 22, MONEY_IN).move_to(b.get_center() + DOWN * 0.1)
    return VGroup(b, flap, d)


def bus_icon():
    b = RoundedRectangle(corner_radius=0.08, width=1.2, height=0.7, fill_color=GOLD, fill_opacity=1, stroke_width=0)
    ws = VGroup(*[Rectangle(width=0.22, height=0.2, fill_color=ManimColor("#9FC7E8"), fill_opacity=1, stroke_width=0).move_to(b.get_center() + UP * 0.12 + RIGHT * x) for x in (-0.35, 0, 0.35)])
    wh = VGroup(*[Circle(radius=0.1, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(b.get_bottom() + RIGHT * x) for x in (-0.35, 0.35)])
    return VGroup(b, ws, wh)


def hammer_icon():
    handle = Rectangle(width=0.12, height=0.8, fill_color=WOOD, fill_opacity=1, stroke_width=0).rotate(-30 * DEGREES)
    headm = Rectangle(width=0.5, height=0.2, fill_color=STEEL, fill_opacity=1, stroke_width=0).rotate(-30 * DEGREES).move_to(handle.get_top() + RIGHT * 0.05)
    return VGroup(handle, headm)


def mini_graph(points, color=MONEY_IN):
    ax = VGroup(Line([0, 0, 0], [0, 1.2, 0], stroke_color=MUTED, stroke_width=2), Line([0, 0, 0], [2.6, 0, 0], stroke_color=MUTED, stroke_width=2))
    ln = VMobject(stroke_color=color, stroke_width=5).set_points_as_corners([[x, y, 0] for x, y in points])
    return VGroup(ax, ln)


class L03Systems(DocScene):
    def construct(self):
        self.chapter_card(3, "Build Systems, Not Just Muscles", "d01")

        # ---------------------------------------------- d02: Azer's loop
        with self.beat("d02") as b:
            track = Circle(radius=2.6, stroke_color=LINE, stroke_width=26).move_to([-1.4, 0, 0])
            dash = DashedLine(track.point_at_angle(0), track.point_at_angle(0.001), stroke_color=MUTED)
            ring_marks = VGroup(*[Line(track.get_center() + 2.48 * np.array([np.cos(a), np.sin(a), 0]),
                                       track.get_center() + 2.72 * np.array([np.cos(a), np.sin(a), 0]),
                                       stroke_color=MUTED, stroke_width=2) for a in np.linspace(0, TAU, 24, endpoint=False)])
            sts = VGroup(
                station(alarm_clock("6:00"), "Wake"),
                station(bus_icon(), "Commute"),
                station(hammer_icon(), "Work"),
                station(envelope(), "Get paid", MONEY_IN),
            )
            for st, a in zip(sts, (PI / 2, 0, -PI / 2, PI)):
                st.move_to(track.get_center() + 2.6 * np.array([np.cos(a), np.sin(a), 0]))
            loop = VGroup(track, ring_marks, sts)
            az = azer(size=2.3, mood="determined").move_to_feet(track.get_center() + DOWN * 1.15)
            aw = wallet(STEEL, "Azer", w=1.2).move_to([4.6, 1.8, 0])
            day = mono("Day 1", 26, MUTED).move_to([4.6, -0.6, 0])
            self.play(Create(track), FadeIn(ring_marks), LaggedStart(*[FadeIn(s_, scale=0.7) for s_ in sts], lag_ratio=0.2), run_time=1.3)
            self.play(FadeIn(az), FadeIn(aw), FadeIn(day), run_time=0.5)
            laps = 4
            per = (b.d - 1.9) / laps
            for i in range(laps):
                steps = max(2, int(per / 0.2))
                env = envelope().scale(0.7).move_to(sts[3].get_center())
                self.play(
                    az._cycle(0, steps, (per * 0.9) / (steps + 1), "run_a", "run_b", "run_a"),
                    Rotate(ring_marks, -TAU, about_point=track.get_center(), rate_func=rate_functions.linear),
                    Succession(*[Indicate(s_, color=GOLD, scale_factor=1.1, run_time=per * 0.9 / 4) for s_ in sts]),
                    Transform(day, mono(f"Day {i * 7 + 7}", 26, MUTED).move_to(day)),
                    run_time=per * 0.9,
                )
                self.play(flow(track.get_center() + LEFT * 2.6, aw.get_center(), MONEY_IN, n=3, angle=-0.6, run_time=per * 0.1 + 0.01), run_time=per * 0.1 + 0.01)

        # ---------------------------------------------- d03: attached to the body
        with self.beat("d03") as b:
            chain = DashedLine(az.get_right() + RIGHT * 0.1, aw.get_left(), dash_length=0.15, stroke_color=GOLD, stroke_width=4)
            cl = body("every dollar needs Azer", 20, GOLD, weight=BOLD).next_to(chain, DOWN, buff=0.15).shift(RIGHT * 0.4)
            g = mini_graph([[0, 0.7], [0.65, 0.72], [1.3, 0.7], [1.95, 0.72], [2.5, 0.7]]).move_to([4.6, -2.3, 0])
            gl = body("Income", 16, MUTED, weight=BOLD).next_to(g, UP, buff=0.05).align_to(g, LEFT)
            self.play(Create(chain), FadeIn(cl), run_time=0.9)
            self.play(Create(g[0]), FadeIn(gl), run_time=0.4)
            steps = max(4, int((b.d - 1.6) / 0.22))
            self.play(Create(g[1], rate_func=rate_functions.linear),
                      az._cycle(0, steps, (b.d - 1.8) / (steps + 1), "run_a", "run_b", "run_a"),
                      Rotate(ring_marks, -TAU * 1.2, about_point=track.get_center(), rate_func=rate_functions.linear),
                      run_time=b.d - 1.6)

        # ---------------------------------------------- d04: the stop
        with self.beat("d04", min_d=6.5) as b:
            bench = VGroup(Rectangle(width=1.6, height=0.14, fill_color=WOOD, fill_opacity=1, stroke_width=0),
                           Rectangle(width=0.1, height=0.4, fill_color=WOOD_DARK, fill_opacity=1, stroke_width=0).shift(LEFT * 0.6 + DOWN * 0.25),
                           Rectangle(width=0.1, height=0.4, fill_color=WOOD_DARK, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.6 + DOWN * 0.25)).move_to([-5.6, -2.9, 0])
            self.play(FadeIn(bench), run_time=0.4)
            sat = az.posed(pose="sit", mood="calm")
            sat.move_to_feet(bench.get_center() + DOWN * 0.45)
            az.pose_name, az.mood_name = "sit", "calm"
            self.play(Transform(az, sat), FadeOut(chain), FadeOut(cl), run_time=0.9)
            off = calendar_page("OFF").scale(0.8).next_to(az, UP, buff=0.2)
            self.play(FadeIn(off, shift=DOWN * 0.2), run_time=0.4)
            drop = mini_graph([[0, 0.7], [0.65, 0.72], [1.3, 0.7], [1.5, 0.02], [2.5, 0.02]], MONEY_OUT).move_to(g)
            self.play(Transform(g[1], drop[1]), aw.animate.set_opacity(0.35), run_time=1.2)
            zero = mono("$0", 30, MONEY_OUT).next_to(g, RIGHT, buff=0.1).shift(DOWN * 0.4)
            self.play(FadeIn(zero), run_time=0.4)
            self.wait(1.4)

        # ---------------------------------------------- d05: Chuma builds
        with self.beat("d05") as b:
            self.play(*[m.animate.shift(LEFT * 15) for m in self.stage_mobs()], run_time=0.9, rate_func=rate_functions.ease_in_out_cubic)
            self.remove(*self.stage_mobs())
            night = VGroup(Rectangle(width=20, height=10, fill_color=ManimColor("#121A2C"), fill_opacity=1, stroke_width=0),
                           Circle(radius=0.45, fill_color=CREAM, fill_opacity=1, stroke_width=0).move_to([5.8, 3.0, 0]),
                           Rectangle(width=20, height=2.6, fill_color=ManimColor("#1A2133"), fill_opacity=1, stroke_width=0).move_to([0, -3.1, 0]))
            dk = desk(3.4).move_to([-3.6, -2.1, 0])
            ch = chuma(pose="type", mood="determined", size=2.8).move_to_feet([-4.1, -3.5, 0])
            lp = laptop(1.3).move_to(dk[3].get_top() + UP * 0.42 + RIGHT * 0.95)
            ch.set_z_index(1); dk.set_z_index(2); lp.set_z_index(3)
            self.play(FadeIn(night), FadeIn(ch), FadeIn(dk), FadeIn(lp), run_time=0.7)
            cal = calendar_page("JAN").scale(0.85).move_to([0.6, 2.6, 0])
            cw = wallet(GOLD, "Chuma's business", w=1.2).move_to([4.6, 1.4, 0])
            self.play(FadeIn(cal), FadeIn(cw), run_time=0.4)
            months = ["MAR", "JUN", "SEP", "DEC", "MAR", "JUN", "SEP", "DEC"]
            build = [("Website", laptop(1.0)), ("Team", VGroup(*[silhouette(size=1.1) for _ in range(3)]).arrange(RIGHT, buff=0.05)),
                     ("Processes", notebook_page(1.2, 0.9))]
            built = VGroup()
            per = (b.d - 1.4) / len(build)
            for i, (lab, ic) in enumerate(build):
                ic.scale_to_fit_height(0.9)
                card = VGroup(RoundedRectangle(corner_radius=0.15, width=2.2, height=1.7, fill_color=PANEL, fill_opacity=1, stroke_color=LINE, stroke_width=2))
                ic.move_to(card[0].get_center() + UP * 0.15)
                card.add(ic, body(lab, 19, TEXT, weight=BOLD).move_to(card[0].get_bottom() + UP * 0.3))
                card.move_to([0.0 + i * 2.5, -0.9, 0])
                built.add(card)
                self.play(FadeIn(card, shift=UP * 0.3),
                          Transform(cal, calendar_page(months[i * 2]).scale(0.85).move_to(cal)),
                          flow(cw.get_center(), card.get_top(), MONEY_OUT, n=5, angle=0.5, run_time=per * 0.7),
                          run_time=per * 0.7)
                self.play(Transform(cal, calendar_page(months[i * 2 + 1]).scale(0.85).move_to(cal)), ch.blink(), run_time=per * 0.3)
            two = hand("2 years", 44, CREAM).next_to(cal, RIGHT, buff=0.3)
            self.play(Write(two), run_time=0.6)

        # ---------------------------------------------- d06: the system runs
        with self.beat("d06") as b:
            self.play(*self.fade_all(), run_time=0.6)
            center = np.array([1.4, -0.1, 0])
            R = 2.7
            nodes = [("Website", laptop(1.0), GOLD), ("Payment", notification("Paid", "+$45", MONEY_IN, w=2.0), MONEY_IN),
                     ("Warehouse", box_crate(WOOD, 0.7), STEEL), ("Delivery", bike(WARM, 1.3), WARM), ("Customer", silhouette(size=1.2), ALEX)]
            ngroup = VGroup()
            angs = [PI / 2 - i * TAU / 5 for i in range(5)]
            for (lab, ic, c), a in zip(nodes, angs):
                nd = station(ic, lab, c).move_to(center + R * np.array([np.cos(a), np.sin(a), 0]))
                ngroup.add(nd)
            arcs = VGroup(*[ArcBetweenPoints(center + R * np.array([np.cos(angs[i] - 0.28), np.sin(angs[i] - 0.28), 0]),
                                             center + R * np.array([np.cos(angs[(i + 1) % 5] + 0.28), np.sin(angs[(i + 1) % 5] + 0.28), 0]),
                                             angle=-TAU / 5 + 0.56, stroke_color=LINE, stroke_width=5) for i in range(5)])
            bedset = VGroup(bed(3.0, ALEX.darker(0.4)))
            sl = chuma(mood="sleep", tilt=90, size=1.9)
            bedset.move_to([-5.0, -2.6, 0])
            sl.move_to_feet(bedset[0][3].get_right() + LEFT * 0.3 + UP * 0.15)
            bl = bedset[0].blanket.copy().stretch_to_fit_width(1.5).move_to(sl.get_center() + RIGHT * 0.3)
            moon = Circle(radius=0.35, fill_color=CREAM, fill_opacity=1, stroke_width=0).move_to([-5.6, 2.9, 0])
            ml = mono("00:14", 22, MUTED).next_to(moon, RIGHT, buff=0.2)
            self.play(LaggedStart(*[FadeIn(n_, scale=0.7) for n_ in ngroup], lag_ratio=0.15), run_time=1.2)
            self.play(Create(arcs), FadeIn(bedset), FadeIn(sl), FadeIn(bl), FadeIn(moon), FadeIn(ml), run_time=1.0)
            z = zzz(1.0).move_to(sl.head_point() + UP * 0.6)
            self.play(FadeIn(z), run_time=0.3)
            rounds = 2
            per = (b.d - 2.8) / rounds
            for r in range(rounds):
                for i in range(5):
                    self.play(flow(arcs[i].get_start(), arcs[i].get_end(), GOLD, n=3, kind="dot", angle=-TAU / 5 + 0.56, run_time=per / 5, spread=0.4),
                              Indicate(ngroup[(i + 1) % 5], color=nodes[(i + 1) % 5][2], scale_factor=1.08),
                              Transform(ml, mono(["00:14", "02:40", "07:30", "11:05", "15:20", "18:10", "21:45", "23:30", "01:15", "03:00"][r * 5 + i], 22, MUTED).move_to(ml)),
                              run_time=per / 5)

        # ---------------------------------------------- d07: systems still need managing
        with self.beat("d07") as b:
            tags = VGroup(*[tag(t, GOLD, 16) for t in ("DELEGATION", "PROCESSES", "AUTOMATION", "RECURRING REVENUE")])
            tags.arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([5.9, 1.9, 0])
            self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in tags], lag_ratio=0.2), run_time=1.2)
            f1 = thermometer_flag("Low stock").move_to(ngroup[2].get_top() + UP * 0.45 + RIGHT * 0.3)
            f2 = thermometer_flag("Rider sick").move_to(ngroup[3].get_top() + UP * 0.45 + RIGHT * 0.3)
            self.wait(max(0.2, b.d * 0.3 - 1.2))
            self.play(pop_in(f1), run_time=0.4)
            self.play(pop_in(f2), run_time=0.4)
            awake = chuma(pose="type", mood="determined", size=1.9).move_to_feet([-5.0, -3.3, 0])
            lp2 = laptop(1.0).move_to([-4.3, -2.3, 0]).set_z_index(3)
            self.play(FadeOut(z), FadeOut(bl), FadeOut(bedset), ReplacementTransform(sl, awake), FadeIn(lp2), run_time=0.8)
            fixes = VGroup(*[Circle(radius=0.2, fill_color=MONEY_IN, fill_opacity=1, stroke_width=0).move_to(f.get_center()) for f in (f1, f2)])
            self.wait(max(0.2, b.d * 0.3 - 0.8))
            self.play(ReplacementTransform(f1, fixes[0]), run_time=0.5)
            self.play(ReplacementTransform(f2, fixes[1]), run_time=0.5)
            opc = body("operating costs, every month", 17, MONEY_OUT, weight=BOLD).move_to([1.4, -0.1, 0])
            self.play(FadeIn(opc), flow(center, [1.4, -4.4, 0], MONEY_OUT, n=6, angle=0.0001, run_time=1.6), run_time=1.6)

        # ---------------------------------------------- d08: sells time vs owns a system
        with self.beat("d08") as b:
            self.play(*self.fade_all(), run_time=0.6)
            left = VGroup(RoundedRectangle(corner_radius=0.25, width=6.2, height=5.6, fill_color=PANEL, fill_opacity=1, stroke_color=LINE, stroke_width=2))
            right = left.copy()
            left.move_to([-3.4, -0.2, 0]); right.move_to([3.4, -0.2, 0])
            a2 = azer(pose="run_a", mood="worried", size=2.2).move_to_feet(left.get_center() + DOWN * 0.9 + LEFT * 1.6)
            c2 = chuma(pose="relaxed", mood="calm", size=2.2).move_to_feet(right.get_center() + DOWN * 0.9 + LEFT * 1.6)
            clock_ = alarm_clock("9-5").scale(0.6).move_to(left.get_center() + RIGHT * 1.4 + UP * 0.5)
            mini = VGroup(*[Dot(right.get_center() + RIGHT * 1.4 + UP * 0.5 + 0.8 * np.array([np.cos(a), np.sin(a), 0]), radius=0.12, color=GOLD)
                            for a in np.linspace(0, TAU, 5, endpoint=False)])
            ring = Circle(radius=0.8, stroke_color=LINE, stroke_width=4).move_to(right.get_center() + RIGHT * 1.4 + UP * 0.5)
            lt = head("SELLS TIME", 32, MUTED).move_to(left.get_bottom() + UP * 1.2)
            rt = head("OWNS A SYSTEM", 32, GOLD).move_to(right.get_bottom() + UP * 1.2)
            self.play(FadeIn(left), FadeIn(right), FadeIn(a2), FadeIn(c2), FadeIn(clock_), Create(ring), FadeIn(mini), run_time=0.8)
            self.play(Write(lt), run_time=0.7)
            self.play(Write(rt), Rotate(mini, -TAU, about_point=ring.get_center()), run_time=1.4)
            self.play(Rotate(mini, -TAU * 2, about_point=ring.get_center(), rate_func=rate_functions.linear),
                      a2.to(pose="run_b"), run_time=max(0.5, b.d - 3.6))
        # side-by-side verdict cards
        c1 = VGroup(head("AZER", 28, MUTED), body("Income depends heavily on personal work", 24, TEXT, weight=BOLD)).arrange(DOWN, buff=0.15)
        c2_ = VGroup(head("CHUMA", 28, GOLD), body("Income is supported by systems and assets", 24, TEXT, weight=BOLD)).arrange(DOWN, buff=0.15)
        fit_width(c1[1], 5.6); fit_width(c2_[1], 5.6)
        c1.move_to(lt.get_center() + DOWN * 0.1); c2_.move_to(rt.get_center() + DOWN * 0.1)
        self.play(ReplacementTransform(lt, c1), ReplacementTransform(rt, c2_), run_time=0.8)
        self.wait(2.6)
        self.clear_stage(0.5)
