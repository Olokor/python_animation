"""Lesson 4: Mind your own business."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *


def glass_bar(label, color, h=2.2, w=0.85):
    tube = RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color=PANEL_HI, fill_opacity=0.5,
                            stroke_color=TEXT, stroke_width=2)
    tube.set_stroke(opacity=0.5)
    lab = body(label, 15, TEXT, weight=BOLD).next_to(tube, DOWN, buff=0.12)
    fit_width(lab, 1.4)
    return VGroup(tube, lab)


def fill_rect(tube, frac, color):
    h = max(tube.height * frac, 0.001)
    r = Rectangle(width=tube.width - 0.12, height=h, fill_color=color, fill_opacity=0.9, stroke_width=0)
    r.align_to(tube, DOWN).shift(UP * 0.06)
    r.set_x(tube.get_x())
    return r


class L04MindYourBusiness(DocScene):
    def construct(self):
        self.chapter_card(4, "Mind Your Own Business", "e01")

        # ---------------------------------------------- e02: building the employer's tower
        with self.beat("e02") as b:
            wall = Rectangle(width=20, height=10, fill_color=ManimColor("#1C2539"), fill_opacity=1, stroke_width=0)
            floor_ = Rectangle(width=20, height=2.4, fill_color=ManimColor("#171E2E"), fill_opacity=1, stroke_width=0).move_to([0, -3.2, 0])
            win = Rectangle(width=6.6, height=5.4, fill_color=ManimColor("#14203A"), fill_opacity=1, stroke_color=STEEL, stroke_width=6).move_to([2.8, 0.9, 0])
            ground = Rectangle(width=6.5, height=0.5, fill_color=GRASS, fill_opacity=1, stroke_width=0).move_to(win.get_bottom() + UP * 0.32)
            tower = VGroup(*[floor_block(1.8) for _ in range(2)]).arrange(UP, buff=0).next_to(ground, UP, buff=0).shift(LEFT * 1.2)
            corp = VGroup(RoundedRectangle(corner_radius=0.06, width=1.9, height=0.42, fill_color=MONEY_OUT, fill_opacity=1, stroke_width=0),
                          head("MEGACORP", 18, TEXT))
            corp[1].move_to(corp[0])
            corp.next_to(tower, UP, buff=0.08)
            plot = Rectangle(width=1.8, height=0.12, fill_color=WOOD, fill_opacity=1, stroke_width=0).next_to(ground, UP, buff=0).shift(RIGHT * 1.7)
            plot_sign = VGroup(Line(ORIGIN, UP * 0.6, stroke_color=WOOD, stroke_width=4),
                               RoundedRectangle(corner_radius=0.04, width=0.9, height=0.36, fill_color=CREAM, fill_opacity=1, stroke_width=0).shift(UP * 0.65),
                               hand("Alex", 26, INK).shift(UP * 0.65)).next_to(plot, UP, buff=0)
            dk = desk(3.6).move_to([-3.6, -2.2, 0])
            al = alex(pose="type", mood="neutral", size=2.9).move_to_feet([-4.2, -3.6, 0])
            lp = laptop(1.3).move_to(dk[3].get_top() + UP * 0.42 + RIGHT * 1.0)
            al.set_z_index(1); dk.set_z_index(2); lp.set_z_index(3)
            self.play(FadeIn(wall), FadeIn(floor_), FadeIn(win), FadeIn(ground), FadeIn(tower), FadeIn(corp), run_time=0.7)
            self.play(FadeIn(al), FadeIn(dk), FadeIn(lp), run_time=0.5)
            n_blocks = 5
            per = (b.d - 1.4) / n_blocks
            for i in range(n_blocks):
                blk = RoundedRectangle(corner_radius=0.05, width=0.36, height=0.28, fill_color=ALEX, fill_opacity=1, stroke_width=0).move_to(lp.get_top()).set_z_index(4)
                new_floor = floor_block(1.8).next_to(tower, UP, buff=0)
                path = ArcBetweenPoints(lp.get_top(), new_floor.get_center(), angle=-0.8)
                self.play(MoveAlongPath(blk, path), run_time=per * 0.6)
                self.play(ReplacementTransform(blk, new_floor), corp.animate.next_to(new_floor, UP, buff=0.08), run_time=per * 0.4)
                tower.add(new_floor)

        # ---------------------------------------------- e03: what has Alex built for Alex?
        with self.beat("e03") as b:
            pay = notification("Salary", "+$2,500", MONEY_IN, w=3.2).move_to([-3.8, 2.6, 0])
            aw = wallet(ALEX, w=0.9).move_to([-6.0, 0.6, 0])
            self.play(stamp_in(pay), FadeIn(aw), run_time=0.5)
            self.play(flow(pay.get_left(), aw.get_center(), MONEY_IN, n=7, angle=0.4, run_time=1.2))
            self.wait(max(0.2, b.d * 0.35 - 1.7))
            self.play(FadeIn(plot), FadeIn(plot_sign), run_time=0.6)
            self.play(self.frame.animate.move_to(plot_sign.get_center() + UP * 0.6).set(width=6.0), run_time=1.4)
            qm = head("?", 60, GOLD).next_to(plot_sign, RIGHT, buff=0.3)
            self.play(Write(qm), al.to(mood="thinking"), run_time=0.6)
            self.wait(max(0.2, b.d - 5.0 - b.d * 0.35 + 1.7 - 0.6))
            self.play(self.frame.animate.move_to(ORIGIN).set(width=config.frame_width), run_time=1.0)

        # ---------------------------------------------- e04: two wallets
        with self.beat("e04") as b:
            self.play(FadeOut(pay), FadeOut(aw), FadeOut(qm), al.to(pose="relaxed", mood="calm"), run_time=0.5)
            panel = RoundedRectangle(corner_radius=0.3, width=8.6, height=5.6, fill_color=PANEL, fill_opacity=0.97, stroke_color=LINE, stroke_width=2).move_to([2.3, 0.0, 0]).set_z_index(10)
            ws = wallet(ALEX, w=1.8).move_to([0.0, 0.9, 0]).set_z_index(11)
            wf = wallet(GOLD, w=1.8).move_to([4.6, 0.9, 0]).set_z_index(11)
            ls = head("SURVIVAL", 26, ALEX).next_to(ws, UP, buff=0.25).set_z_index(11)
            lf = head("FREEDOM", 26, GOLD).next_to(wf, UP, buff=0.25).set_z_index(11)
            self.play(FadeIn(panel), run_time=0.4)
            self.play(FadeIn(ws, scale=0.8), Write(ls), run_time=0.8)
            bills = VGroup(*[tag(t, MUTED, 16) for t in ("RENT", "FOOD", "TRANSPORT")]).arrange(RIGHT, buff=0.15).next_to(ws, DOWN, buff=0.35).set_z_index(11)
            self.play(LaggedStart(*[FadeIn(t_, shift=UP * 0.15) for t_ in bills], lag_ratio=0.3), run_time=1.0)
            self.wait(max(0.2, b.d - 4.0))
            self.play(FadeIn(wf, scale=0.8), Write(lf), run_time=0.8)

        # ---------------------------------------------- e05: pay yourself first, watch 3 years
        with self.beat("e05") as b:
            sal = notification("Salary", "+$2,500", MONEY_IN, w=3.0).move_to([2.3, 2.3, 0]).set_z_index(11)
            self.play(stamp_in(sal), run_time=0.4)
            slice_ = VGroup(RoundedRectangle(corner_radius=0.1, width=1.6, height=0.55, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                            mono("$250", 24, INK)).set_z_index(12)
            slice_[1].move_to(slice_[0])
            slice_.move_to(sal.get_center() + DOWN * 0.6)
            first = body("comes out FIRST", 20, GOLD, weight=BOLD).next_to(slice_, RIGHT, buff=0.2).set_z_index(12)
            self.play(FadeIn(slice_, shift=DOWN * 0.2), FadeIn(first), run_time=0.6)
            self.play(slice_.animate.move_to(wf.get_center()).scale(0.6), FadeOut(first),
                      flow(sal.get_center(), ws.get_center(), MONEY_IN, n=8, angle=0.4, run_time=1.4), run_time=1.4)
            self.remove(slice_)
            self.play(FadeOut(sal), FadeOut(bills), ws.animate.shift(UP * 0.0), run_time=0.4)
            bars = VGroup(glass_bar("Emergency", MONEY_IN), glass_bar("Investments", BLUE), glass_bar("Business & skills", JORDAN))
            bars.arrange(RIGHT, buff=0.5).next_to(wf, DOWN, buff=0.4).set_z_index(11)
            for bb in bars:
                bb.set_z_index(11)
            self.play(LaggedStart(*[FadeIn(bb, shift=UP * 0.2) for bb in bars], lag_ratio=0.2), run_time=0.8)
            mlab = mono("Month 0", 26, MUTED).move_to([0.0, -1.6, 0]).set_z_index(11)
            self.add(mlab)
            fills = [fill_rect(bb[0], 0.0, c).set_z_index(12) for bb, c in zip(bars, (MONEY_IN, BLUE, JORDAN))]
            for f in fills:
                self.add(f)
            # emergency fills first, then investments, then business
            steps = 12
            per = max(0.25, (b.d - 4.4 - 3.4) / steps)
            self.wait(max(0.1, b.d * 0.45 - 4.4))
            for i in range(1, steps + 1):
                m = i * 3
                e = min(1.0, m / 15)
                inv = min(1.0, max(0.0, (m - 15) / 30)) * 0.85
                biz = min(1.0, max(0.0, (m - 24) / 20)) * 0.7
                anims = [Transform(mlab, mono(f"Month {m}", 26, MUTED).move_to(mlab).set_z_index(11))]
                for f, fr, bb, c in zip(fills, (e, inv, biz), bars, (MONEY_IN, BLUE, JORDAN)):
                    anims.append(Transform(f, fill_rect(bb[0], fr, c).set_z_index(12)))
                self.play(*anims, run_time=per)
            tg = tag("ILLUSTRATIVE").next_to(bars, UP, buff=0.12).align_to(bars, RIGHT).set_z_index(12)
            self.play(FadeIn(tg), run_time=0.3)

        # ---------------------------------------------- e06: people who do both
        with self.beat("e06") as b:
            self.play(*self.fade_all(), run_time=0.6)
            people = [
                ("Nurse", "buys shares monthly", Person(extra_style(ManimColor("#3FA7D6"), 1, "bob"), mood="smile", size=1.9), icon_chart()),
                ("Teacher", "weekend bakery", Person(extra_style(ManimColor("#E07A5F"), 0, "curly"), mood="smile", size=1.9), cake()),
                ("Engineer", "one rental flat", Person(extra_style(ManimColor("#81B29A"), 2, "short"), mood="smile", size=1.9), house(w=1.0, h=0.7)),
                ("Alex", "first laundry kiosk", alex(mood="smile", size=1.9), kiosk(0.7)),
            ]
            cards = VGroup()
            for job, side, p, ic in people:
                card = RoundedRectangle(corner_radius=0.2, width=3.0, height=4.6, fill_color=PANEL, fill_opacity=1, stroke_color=LINE, stroke_width=2)
                p.move_to_feet(card.get_bottom() + UP * 1.55 + LEFT * 0.55)
                ic.scale_to_fit_height(0.75).move_to(card.get_center() + RIGHT * 0.75 + DOWN * 0.1)
                badge = tag(job.upper(), TEXT, 16).move_to(card.get_top() + DOWN * 0.4)
                bar = RoundedRectangle(corner_radius=0.08, width=2.5, height=0.62, fill_color=GOLD, fill_opacity=0.18, stroke_color=GOLD, stroke_width=2).move_to(card.get_bottom() + UP * 0.75)
                bl = body(side, 16, GOLD, weight=BOLD).move_to(bar)
                fit_width(bl, 2.3)
                cards.add(VGroup(card, p, ic, badge, bar, bl))
            cards.arrange(RIGHT, buff=0.3).move_to([0, -0.1, 0])
            cards[3][0].set_stroke(ALEX, 3)
            per = (b.d - 2.8) / 4
            for c in cards:
                self.play(FadeIn(c, shift=UP * 0.4), run_time=0.6)
                self.wait(max(0.1, per - 0.6))
            jobs = head("KEPT THE JOB", 28, TEXT).move_to([-3.2, 3.2, 0])
            built = head("BUILT SOMETHING NEXT TO IT", 28, GOLD).move_to([2.6, 3.2, 0])
            self.play(Write(jobs), run_time=0.8)
            self.play(Write(built), LaggedStart(*[Indicate(c[4], color=GOLD, scale_factor=1.05) for c in cards], lag_ratio=0.15), run_time=1.4)

        # ---------------------------------------------- e07: don't quit tomorrow
        with self.beat("e07") as b:
            self.play(*self.fade_all(), run_time=0.6)
            al2 = alex(pose="relaxed", mood="determined", size=2.7).move_to_feet([-1.6, -3.3, 0])
            office = VGroup(office_tower(5, 2.0), head("JOB", 22, MUTED)).arrange(UP, buff=0.15).move_to([-5.0, -0.8, 0])
            side = VGroup(kiosk(1.1), coin_stack(6, 0.28)).arrange(RIGHT, buff=0.3).move_to([3.4, -2.0, 0])
            sl_ = head("+ SOMETHING YOU OWN", 24, GOLD).next_to(side, UP, buff=0.3)
            no_quit = stamp("DON'T QUIT TOMORROW", MONEY_OUT, 28).move_to([1.4, 2.4, 0])
            self.play(FadeIn(office), FadeIn(al2), run_time=0.7)
            self.play(stamp_in(no_quit), run_time=0.45)
            self.wait(max(0.2, b.d * 0.4 - 1.2))
            self.play(FadeOut(no_quit), FadeIn(side, shift=UP * 0.3), Write(sl_), al2.to(pose="present_r", mood="smile"), run_time=1.0)
        self.show_key_line("YOUR JOB PROVIDES INCOME. YOUR ASSET-BUILDING ACTIVITIES HELP BUILD LONG-TERM WEALTH.", hold=2.6, size=36)
        self.clear_stage(0.5)
