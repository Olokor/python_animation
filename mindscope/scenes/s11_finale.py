"""Finale (the transformation) and Outro (MindScope branding)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *

ROOT = Path(__file__).resolve().parent.parent


def flat(warm=True):
    r = room(warm=warm)
    win = window_city(2.8, 2.0, lit=0.35, seed=7).move_to([3.4, 1.6, 0])
    return VGroup(r, win)


class Finale(DocScene):
    def construct(self):
        # ---------------------------------------------- z01: same alarm, different Alex
        with self.beat("z01") as b:
            set_ = flat(True)
            bd = bed(color=ALEX.darker(0.4)).move_to([-2.4, -1.5, 0])
            stand = Rectangle(width=1.6, height=1.2, fill_color=WOOD_DARK, fill_opacity=1, stroke_width=0).move_to([1.4, -2.0, 0])
            clock = alarm_clock("6:00").scale(0.55).next_to(stand, UP, buff=0).shift(LEFT * 0.3)
            nb = notebook_page(0.6, 0.42).next_to(stand, UP, buff=0).shift(RIGHT * 0.55)
            pl = plant(0.8).move_to([2.9, 0.75, 0])
            a = alex(mood="sleep", tilt=90, size=2.4)
            a.move_to_feet(bd[3].get_right() + LEFT * 0.35 + UP * 0.25)
            blanket = bd.blanket.copy().stretch_to_fit_width(2.0).move_to(a.get_center() + RIGHT * 0.35 + DOWN * 0.02)
            self.add(set_, bd, a, blanket, stand, clock, nb, pl)
            self.frame.set(width=3.0).move_to(clock)
            black = Rectangle(width=40, height=30, fill_color=BLACK, fill_opacity=1, stroke_width=0).set_z_index(400)
            self.add(black)
            self.play(FadeOut(black), run_time=0.7)
            self.play(Wobble(clock, 10 * DEGREES, 8, 0.55), run_time=0.55)
            off = alarm_clock("OFF").scale(0.55).move_to(clock)
            off.digits.set_color(MONEY_IN)
            self.play(Transform(clock, off), run_time=0.3)
            self.play(self.frame.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=2.0, rate_func=rate_functions.ease_in_out_sine)
            awake = a.posed(pose="relaxed", mood="calm", tilt=0)
            awake.move_to_feet([0.0, -3.05, 0])
            a.pose_name, a.mood_name, a.tilt = "relaxed", "calm", 0
            self.play(Transform(a, awake), FadeOut(blanket), run_time=0.9)
            self.play(a.to(pose="wave", mood="smile"), run_time=0.5)
            self.play(a.blink(), run_time=0.3)

        # ---------------------------------------------- z02: payday flows into a system
        with self.beat("z02") as b:
            self.play(*self.fade_all(), run_time=0.5)
            note = notification("Salary", "+$2,500", MONEY_IN, w=3.4).move_to([-3.6, 3.0, 0])
            self.play(stamp_in(note), run_time=0.45)
            hub = VGroup(glow(1.4, GOLD, 0.3), Circle(radius=0.75, fill_color=PANEL, fill_opacity=1, stroke_color=GOLD, stroke_width=4))
            ht = head("SYSTEM", 20, GOLD)
            hubg = VGroup(hub, ht).move_to([0.2, 0.3, 0])
            ht.move_to(hub)
            self.wait(max(0.2, b.d * 0.45 - 1.0))
            self.play(GrowFromCenter(hubg), run_time=0.6)
            self.play(flow(note.get_bottom(), hubg.get_center(), MONEY_IN, n=12, angle=0.4, run_time=1.8))

        # ---------------------------------------------- z03: channels and side streams
        with self.beat("z03") as b:
            ws = wallet(ALEX, "Survival", w=1.2).move_to([3.6, 2.5, 0])
            wf = wallet(GOLD, "Freedom", w=1.2).move_to([5.8, 2.5, 0])
            ef = VGroup(body("Emergency fund", 17, TEXT, weight=BOLD), bar_meter(2.6, 0.3, 1.0, MONEY_IN), mono("6 months runway", 18, MONEY_IN)).arrange(DOWN, buff=0.1).move_to([4.7, 0.2, 0])
            per = (b.d - 0.6) / 5
            self.play(FadeIn(ws), flow(hubg.get_center(), ws.get_center(), MONEY_IN, n=8, angle=-0.4, run_time=per), run_time=per)
            self.play(FadeIn(wf), flow(hubg.get_center(), wf.get_center(), GOLD, n=5, angle=-0.5, run_time=per), run_time=per)
            self.play(FadeIn(ef, shift=UP * 0.2), flow(hubg.get_center(), ef.get_left(), MONEY_IN, n=4, angle=0.3, run_time=per), run_time=per)
            k = VGroup(kiosk(0.7), mono("+$220", 22, MONEY_IN)).arrange(RIGHT, buff=0.15).move_to([-2.6, -2.6, 0])
            dv = VGroup(icon_chart(s=0.8), mono("+$35", 22, MONEY_IN)).arrange(RIGHT, buff=0.15).move_to([2.4, -2.8, 0])
            self.play(FadeIn(k, shift=UP * 0.2), flow(k.get_top(), hubg.get_center(), MONEY_IN, n=5, kind="coin", angle=0.4, run_time=per), run_time=per)
            self.play(FadeIn(dv, shift=UP * 0.2), flow(dv.get_top(), hubg.get_center(), MONEY_IN, n=4, kind="coin", angle=-0.4, run_time=per), run_time=per)

        # ---------------------------------------------- z04: still there, not alone
        with self.beat("z04") as b:
            self.play(self.frame.animate.scale(1.18).shift(DOWN * 0.2), run_time=1.6)
            sal_lab = body("salary: one stream of several", 20, MUTED, weight=BOLD).next_to(note, DOWN, buff=0.15)
            self.play(FadeIn(sal_lab), Indicate(note, color=MONEY_IN, scale_factor=1.05), run_time=1.0)
            cal = calendar_page("YR 1").scale(0.9).move_to(self.frame.get_corner(UL) + RIGHT * 1.0 + DOWN * 0.9)
            self.wait(max(0.2, b.d * 0.35 - 2.6))
            self.play(FadeIn(cal), run_time=0.3)
            for y in range(2, 6):
                self.play(Transform(cal, calendar_page(f"YR {y}").scale(0.9).move_to(cal)),
                          flow(note.get_bottom(), hubg.get_center(), MONEY_IN, n=5, angle=0.4, run_time=0.7), run_time=0.7)
            boring = tag("SMALL · BORING · REPEATED", GOLD, 18).next_to(cal, RIGHT, buff=0.3)
            self.play(FadeIn(boring), run_time=0.5)

        # ---------------------------------------------- z05: five principles
        with self.beat("z05") as b:
            self.play(*self.fade_all(), run_time=0.6)
            self.reset_camera()
            al = alex(mood="calm", size=2.2).move_to_feet([-6.4, -3.5, 0])
            principles = [("Understand money", icon_ledger()), ("Buy and build productive assets", coin(0.35)),
                          ("Control liabilities and expenses", car(STEEL, 1.4)), ("Develop valuable skills", icon_chart()),
                          ("Build sustainable systems", VGroup(Circle(radius=0.4, stroke_color=GOLD, stroke_width=4),
                                                               *[Dot(0.4 * np.array([np.cos(a_), np.sin(a_), 0]), radius=0.08, color=GOLD) for a_ in np.linspace(0, TAU, 5, endpoint=False)]))]
            pillars = VGroup()
            xs = [-4.4, -1.9, 0.6, 3.1, 5.6]
            hs = [2.4, 3.0, 3.4, 3.0, 2.4]
            for i, ((t, ic), x, h) in enumerate(zip(principles, xs, hs)):
                shaft = Rectangle(width=1.2, height=h, fill_color=PANEL, fill_opacity=1, stroke_color=LINE, stroke_width=2).move_to([x, -3.5 + h / 2, 0])
                cap = RoundedRectangle(corner_radius=0.05, width=1.5, height=0.18, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(shaft.get_top())
                ic.scale_to_fit_height(0.6).next_to(cap, UP, buff=0.18)
                if ic.width > 1.2:
                    ic.scale_to_fit_width(1.2)
                num = head(str(i + 1), 34, GOLD).move_to(shaft.get_center() + UP * (h / 2 - 0.55))
                lab = body(t, 16, TEXT, weight=BOLD)
                fit_width(lab, 2.4)
                lab.next_to(ic, UP, buff=0.18)
                pillars.add(VGroup(shaft, cap, ic, num, lab))
            pillars.set_opacity(0.25)
            al.set_z_index(5)
            self.play(FadeIn(pillars), FadeIn(al), run_time=0.8)
            per = (b.d - 1.4) / 5
            for i, p in enumerate(pillars):
                self.play(p.animate.set_opacity(1), Flash(p[1], color=GOLD, line_length=0.25, flash_radius=0.8), run_time=min(0.8, per * 0.6))
                self.wait(max(0.1, per - min(0.8, per * 0.6)))
            self.play(al.to(pose="celebrate", mood="grin"), run_time=0.6)

        # ---------------------------------------------- z06: the mirror and the closing line
        with self.beat("z06", min_d=7.0) as b:
            self.play(*self.fade_all(), run_time=0.6)
            left_bg = Rectangle(width=7.11, height=8, fill_color=ManimColor("#121A2B"), fill_opacity=1, stroke_width=0).move_to([-3.555, 0, 0])
            right_bg = Rectangle(width=7.11, height=8, fill_color=ManimColor("#1D1A2A"), fill_opacity=1, stroke_width=0).move_to([3.555, 0, 0])
            seam = Line([0, -4, 0], [0, 4, 0], stroke_color=GOLD, stroke_width=3)
            al = alex(pose="relaxed", mood="calm", size=3.0).move_to_feet([-4.6, -3.4, 0])
            jo = jordan(pose="relaxed", mood="calm", size=3.0).move_to_feet([4.6, -3.4, 0])
            aw = wallet(ALEX, w=1.1).move_to([-2.2, -0.6, 0])
            jw = wallet(JORDAN, w=1.1).move_to([2.2, -0.6, 0])
            self.play(FadeIn(left_bg), FadeIn(right_bg), Create(seam), FadeIn(al), FadeIn(jo), FadeIn(aw), FadeIn(jw), run_time=0.8)
            self.play(flow([-6.6, 3.0, 0], aw.get_center(), MONEY_IN, n=5, angle=-0.5, run_time=2.2, size=0.28),
                      flow([-6.8, -0.6, 0], aw.get_center(), MONEY_IN, n=4, angle=0.4, run_time=2.2, size=0.28),
                      flow(aw.get_center(), [-6.6, -2.4, 0], MONEY_OUT, n=3, angle=0.4, run_time=2.2, size=0.24),
                      *[flow(s, jw.get_center(), MONEY_IN, n=7, angle=0.5, run_time=2.2) for s in ([6.6, 3.2, 0], [6.6, 1.0, 0], [6.4, -1.6, 0])])
            self.play(jo.to(look=-0.6, mood="smile"), run_time=0.4)
            self.play(jo.to(pose="wave"), run_time=0.4)
            band = Rectangle(width=16, height=2.0, fill_color=BG_DEEP, fill_opacity=0.9, stroke_width=0).move_to([0, 2.6, 0]).set_z_index(15)
            l1 = head("FINANCIAL FREEDOM DOESN'T BEGIN WHEN YOU BECOME RICH.", 30, TEXT).set_z_index(16)
            l2 = head("IT BEGINS WHEN YOU START THINKING DIFFERENTLY ABOUT MONEY.", 30, GOLD).set_z_index(16)
            lines_ = VGroup(l1, l2).arrange(DOWN, buff=0.25).move_to(band)
            fit_width(lines_, 12.8)
            self.play(FadeIn(band), Write(l1), run_time=1.8)
            self.play(Write(l2), run_time=1.8)
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in self.stage_mobs(keep=(band, l1, l2))], run_time=1.2)
        self.wait(1.0)
        self.play(FadeOut(band), FadeOut(l1), FadeOut(l2), run_time=0.8)


class Outro(DocScene):
    def construct(self):
        with self.beat("o01", min_d=16.0) as b:
            page = notebook_page(7.2, 4.4)
            closing = fit_width(hand("Thanks for watching", 60, ManimColor("#2B3A67")), 5.4).move_to(page[0]).shift(RIGHT * 0.45)
            self.play(FadeIn(page, shift=UP * 0.3), Write(closing), run_time=1.4)
            self.wait(0.6)
            logo_img = ImageMobject(str(ROOT / "assets" / "channel_logo.jpg")).scale_to_fit_height(4.4).move_to([-2.6, 0.4, 0])
            logo_frame = RoundedRectangle(corner_radius=0.18, width=logo_img.width + 0.12, height=logo_img.height + 0.12,
                                          stroke_color=GOLD, stroke_width=3, fill_opacity=0).move_to(logo_img)
            logo = Group(logo_img, logo_frame)
            self.play(page.animate.stretch(0.02, 0).set_opacity(0), FadeOut(closing), run_time=0.6, rate_func=rate_functions.ease_in_quad)
            self.remove(page)
            self.play(FadeIn(logo, scale=0.92), run_time=1.2)
            c = coin(0.45).move_to([9.0, -2.6, 0])
            self.add(c)
            self.play(c.animate.move_to([-2.6, -2.9, 0]).rotate(-TAU * 2), run_time=1.4, rate_func=rate_functions.ease_out_cubic)
            btn = VGroup(RoundedRectangle(corner_radius=0.3, width=3.4, height=0.8, fill_color=MONEY_OUT, fill_opacity=1, stroke_width=0),
                         head("SUBSCRIBE", 28, TEXT)).move_to([-2.6, -2.9, 0])
            btn[1].move_to(btn[0])
            self.play(ReplacementTransform(c, btn), run_time=0.6)
            self.play(btn.animate.scale(0.9), run_time=0.15)
            self.play(btn.animate.scale(1 / 0.9), run_time=0.2)
            done = VGroup(RoundedRectangle(corner_radius=0.3, width=3.4, height=0.8, fill_color=PANEL_HI, fill_opacity=1, stroke_width=0),
                          head("SUBSCRIBED", 28, MUTED)).move_to(btn)
            done[1].move_to(done[0])
            self.play(Transform(btn, done), run_time=0.4)
            # right two-thirds stay calm for YouTube end-screen elements
            self.wait(max(0.5, b.d - 6.4))
        self.play(FadeOut(logo), FadeOut(btn), run_time=1.0)
        self.wait(0.5)
