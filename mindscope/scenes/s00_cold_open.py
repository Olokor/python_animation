"""Chapter 0: cold open and title."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *


def flat_night(warm=False):
    r = room(warm=warm)
    win = window_city(2.8, 2.0, lit=0.4 if not warm else 0.25, seed=7 if not warm else 11).move_to([3.4, 1.6, 0])
    return VGroup(r, win)


class ColdOpen(DocScene):
    def construct(self):
        # ------------------------------------------------ c01: the alarm
        with self.beat("c01", min_d=7.5):
            set_ = flat_night()
            bd = bed().move_to([-2.4, -1.5, 0])
            stand = VGroup(Rectangle(width=1.6, height=1.2, fill_color=WOOD_DARK, fill_opacity=1, stroke_width=0)).move_to([1.4, -2.0, 0])
            clock = alarm_clock("6:00").scale(0.55).next_to(stand, UP, buff=0)
            a = alex(mood="sleep", tilt=90, size=2.4)
            a.move_to_feet(bd[3].get_right() + LEFT * 0.35 + UP * 0.2)
            a.shift(UP * 0.05)
            blanket = bd.blanket.copy().stretch_to_fit_width(2.0).move_to(a.get_center() + RIGHT * 0.35 + DOWN * 0.02)
            self.add(set_, bd, a, blanket, stand, clock)
            # start black, tight on the clock
            self.frame.set(width=3.0).move_to(clock)
            black = Rectangle(width=40, height=30, fill_color=BLACK, fill_opacity=1, stroke_width=0).set_z_index(400)
            self.add(black)
            self.play(FadeOut(black), run_time=0.8)
            for _ in range(3):
                self.play(wiggle_rotate(clock, 10 * DEGREES, 8, 0.55), clock.digits.animate.set_color(MONEY_OUT), run_time=0.55)
                self.wait(0.25)
            self.play(self.frame.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=2.0,
                      rate_func=rate_functions.ease_in_out_sine)
            self.play(a.to(mood="worried", run_time=0.3))
            self.play(a.blink())
            awake = a.posed(pose="relaxed", mood="worried", tilt=0)
            awake.move_to_feet([0.0, -3.05, 0])
            a.pose_name, a.mood_name, a.tilt = "relaxed", "worried", 0
            self.play(Transform(a, awake), FadeOut(blanket), run_time=0.9)

        # ------------------------------------------------ c02: commute
        with self.beat("c02") as b:
            far, mid, road, lamps = street_layers(60)
            far.move_to([12, -1.0 + far.height / 2, 0]).align_to([0, -1.2, 0], DOWN)
            mid.move_to([12, 0, 0]).align_to([0, -2.0, 0], DOWN)
            road.move_to([12, -3.3, 0])
            lamps.move_to([12, 0, 0]).align_to(road, DOWN).shift(UP * 1.1)
            sky = Rectangle(width=60, height=12, fill_color=SKY_NIGHT, fill_opacity=1, stroke_width=0).shift(UP * 2)
            dawn = Rectangle(width=60, height=3, fill_color=WARM, fill_opacity=0.10, stroke_width=0).move_to([0, -0.6, 0])
            street = VGroup(sky, dawn, far, mid, road, lamps)
            street.shift(LEFT * 12)
            walker = alex(size=2.3, mood="neutral")
            walker.move_to_feet([-1.5, -2.85, 0])
            cal = calendar_page("MON").scale(0.9).move_to([5.6, 2.8, 0])
            self.play(*self.fade_all(), FadeIn(street), FadeIn(walker), FadeIn(cal), run_time=0.8)
            self.remove(set_, bd, a, stand, clock)
            dur = b.d - 0.8
            steps = int(dur / 0.34)
            days = ["TUE", "WED", "THU", "FRI", "MON", "TUE", "WED"]
            cal_anims = []
            for d in days:
                nxt = calendar_page(d).scale(0.9).move_to(cal)
                cal_anims.append(Transform(cal, nxt, run_time=dur / len(days)))
            self.play(
                walker._cycle(0, steps, dur / (steps + 1), "walk_a", "walk_b", "stand"),
                far.animate(rate_func=rate_functions.linear).shift(LEFT * 2.5),
                mid.animate(rate_func=rate_functions.linear).shift(LEFT * 6),
                road.animate(rate_func=rate_functions.linear).shift(LEFT * 14),
                lamps.animate(rate_func=rate_functions.linear).shift(LEFT * 14),
                Succession(*cal_anims),
                run_time=dur,
            )

        # ------------------------------------------------ c03: payday
        with self.beat("c03") as b:
            ph = phone(3.0, 6.4).move_to([-2.6, 0, 0])
            scr = bank_screen(ph, "$0.00")
            wal = wallet(ALEX, w=1.3).move_to(ph.screen.get_center() + DOWN * 1.0)
            wal_lab = body("Alex · Checking", 15, MUTED).next_to(wal, DOWN, buff=0.12)
            self.play(FadeOut(VGroup(street, walker, cal)), run_time=0.5)
            self.play(FadeIn(ph, shift=UP * 0.4), FadeIn(scr), FadeIn(wal), FadeIn(wal_lab), run_time=0.7)
            note = notification("Salary", "+$2,500", MONEY_IN, w=3.6).move_to([3.0, 2.6, 0])
            self.play(stamp_in(note), run_time=0.45)
            self.play(flow(note.get_left(), wal.get_center(), MONEY_IN, n=14, angle=0.5, run_time=1.6, spread=0.5),
                      count(scr.balance, 0, 2500, lambda v: money(v, decimals=2), run_time=1.6))
            self.play(Indicate(scr.balance, color=MONEY_IN, scale_factor=1.12), run_time=0.6)

        # ------------------------------------------------ c04: bills
        with self.beat("c04") as b:
            bills = [("Rent", 1100), ("Food", 400), ("Transport", 180), ("Electricity", 120), ("Loan", 360)]
            bal = 2500
            cards = VGroup()
            per = (b.d - 0.6) / len(bills)
            spots = [[1.3, 1.9, 0], [3.4, 1.4, 0], [5.4, 1.9, 0], [2.2, -0.6, 0], [4.6, -0.8, 0]]
            self.play(FadeOut(note), run_time=0.3)
            for (lab, amt), pos in zip(bills, spots):
                r = receipt(lab, amt, w=1.9).move_to(pos).rotate(np.random.default_rng(len(lab)).uniform(-8, 8) * DEGREES)
                cards.add(r)
                self.play(stamp_in(r, run_time=0.3))
                self.play(flow(wal.get_center(), r.get_center(), MONEY_OUT, n=6, angle=-0.4, run_time=per - 0.35),
                          count(scr.balance, bal, bal - amt, lambda v: money(v, decimals=2), run_time=per - 0.35))
                bal -= amt

        # ------------------------------------------------ c05: the balance
        with self.beat("c05") as b:
            taps = VGroup(*[notification(t, a, MONEY_OUT, w=2.6).scale(0.85) for t, a in
                            (("Lunch", "-$38.50"), ("Data", "-$25.00"), ("Gift", "-$60.00"), ("Snacks", "-$41.30"),
                             ("Taxi", "-$58.00"), ("Airtime", "-$25.00"), ("Lunch", "-$31.00"), ("Misc", "-$19.00"))])
            taps.arrange(DOWN, buff=0.08).move_to([4.6, 0.6, 0])
            self.play(FadeOut(cards), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.3) for t in taps], lag_ratio=0.25),
                      count(scr.balance, 340, 41.20, lambda v: money(v, decimals=2), run_time=2.2), run_time=2.2)
            self.play(scr.balance.animate.set_color(MONEY_OUT).scale(1.25), run_time=0.4)
            self.play(Indicate(scr.balance, color=MONEY_OUT, scale_factor=1.1), run_time=0.6)
            self.play(FadeOut(taps), ph.animate.shift(LEFT * 1.2), scr.animate.shift(LEFT * 1.2), wal.animate.shift(LEFT * 1.2),
                      wal_lab.animate.shift(LEFT * 1.2), run_time=0.6)
            # Alex's face in the phone glow
            face_set = flat_night()
            face_set.set_opacity(0.0)
            al = alex(pose="phone", mood="worried", size=3.4, look=0.3).move_to_feet([3.0, -4.2, 0])
            pglow = glow(2.2, ALEX, 0.3).move_to(al.head_point() + DOWN * 0.6).set_z_index(-1)
            al.set_z_index(1)
            self.play(FadeIn(al), FadeIn(pglow), run_time=0.6)
            self.play(al.to(mood="sad", droop=0.07, run_time=0.9))
            self.play(al.blink())
            self.wait(0.6)

        # ------------------------------------------------ c06: Jordan sleeps
        with self.beat("c06") as b:
            wipe = VGroup(*[banknote(0.6, MONEY_IN).move_to([x, y, 0]) for x in np.linspace(-9, 9, 14) for y in np.linspace(-4.2, 4.2, 7)])
            wipe.shift(LEFT * 20)
            self.add(wipe)
            self.play(wipe.animate.shift(RIGHT * 20), run_time=0.7, rate_func=rate_functions.ease_in_quad)
            self.remove(*[m for m in self.mobjects if m is not wipe and m is not self.frame])
            jset = flat_night(warm=True)
            lamp = floor_lamp(True).move_to([-5.8, -1.2, 0])
            jbed = bed(color=JORDAN.darker(0.35)).flip(UP).move_to([1.6, -1.5, 0])
            jo = jordan(mood="sleep", tilt=-90, size=2.4)
            jo.move_to_feet(jbed[3].get_left() + RIGHT * 0.35 + UP * 0.25)
            jbl = jbed.blanket.copy().stretch_to_fit_width(2.0).move_to(jo.get_center() + LEFT * 0.35 + DOWN * 0.02)
            nstand = Rectangle(width=1.4, height=1.1, fill_color=WOOD_DARK, fill_opacity=1, stroke_width=0).move_to([-1.6, -2.05, 0])
            mini = phone(0.5, 0.9).move_to(nstand.get_top() + UP * 0.2).rotate(-80 * DEGREES)
            mini.screen.set_fill(JORDAN, opacity=0.9)
            jw = wallet(JORDAN, w=1.0).move_to([-4.0, 2.6, 0])
            jw_l = body("Jordan", 16, MUTED).next_to(jw, DOWN, buff=0.08)
            self.add(jset, lamp, jbed, jo, jbl, nstand, mini, jw, jw_l)
            self.play(FadeOut(wipe), run_time=0.5)
            notes = [("Shop sales", "+$180"), ("Rent received", "+$650"), ("Dividend", "+$42")]
            stack = VGroup()
            per = (b.d - 1.6) / 3
            for i, (t, amt) in enumerate(notes):
                n = notification(t, amt, MONEY_IN, w=3.4).scale(0.9).move_to([-1.2, 2.9 - i * 0.72, 0])
                stack.add(n)
                z = Text("z", font=HAND, font_size=40, color=MUTED).move_to(jo.head_point() + UP * 0.4)
                self.play(FadeIn(n, shift=DOWN * 0.2), run_time=0.35)
                self.play(flow(n.get_left(), jw.get_center(), MONEY_IN, n=7, angle=0.4, run_time=per - 0.4),
                          z.animate(run_time=per - 0.4).shift(UP * 1.0 + RIGHT * 0.3).set_opacity(0))
                self.remove(z)

        # ------------------------------------------------ c07: the question
        with self.beat("c07") as b:
            self.clear_stage(0.5)
            left_bg = Rectangle(width=7.11, height=8, fill_color=ManimColor("#121A2B"), fill_opacity=1, stroke_width=0).move_to([-3.555, 0, 0])
            right_bg = Rectangle(width=7.11, height=8, fill_color=ManimColor("#1D1A2A"), fill_opacity=1, stroke_width=0).move_to([3.555, 0, 0])
            seam = Line([0, -4, 0], [0, 4, 0], stroke_color=GOLD, stroke_width=3)
            al = alex(pose="phone", mood="worried", size=3.0).move_to_feet([-4.6, -3.4, 0])
            jo = jordan(pose="relaxed", mood="calm", size=3.0).move_to_feet([4.6, -3.4, 0])
            aw = wallet(ALEX, w=1.1).move_to([-2.2, -0.6, 0])
            jw = wallet(JORDAN, w=1.1).move_to([2.2, -0.6, 0])
            self.play(FadeIn(left_bg), FadeIn(right_bg), Create(seam), FadeIn(al), FadeIn(jo), FadeIn(aw), FadeIn(jw), run_time=0.8)
            sources = [[6.6, 3.2, 0], [6.6, 1.0, 0], [6.4, -1.6, 0]]
            sinks = [[-6.6, 3.0, 0], [-6.8, 0.6, 0], [-6.6, -2.2, 0]]
            self.play(*[flow(aw.get_center(), s, MONEY_OUT, n=7, angle=0.5, run_time=2.4) for s in sinks],
                      *[flow(s, jw.get_center(), MONEY_IN, n=7, angle=0.5, run_time=2.4) for s in sources])
            # freeze: shutter flash and desaturate
            flash = Rectangle(width=20, height=12, fill_color=WHITE, fill_opacity=0.7, stroke_width=0).set_z_index(300)
            self.add(flash)
            dim = Rectangle(width=20, height=12, fill_color=BG_DEEP, fill_opacity=0.62, stroke_width=0).set_z_index(10)
            self.play(FadeOut(flash), FadeIn(dim), run_time=0.35)
            q1 = head("WHY DOES ONE PERSON WORK FOR MONEY,", 38).set_z_index(20)
            q2 = head("WHILE ANOTHER MAKES MONEY WORK FOR THEM?", 38, GOLD).set_z_index(20)
            q = VGroup(q1, q2).arrange(DOWN, buff=0.3)
            fit_width(q, 12.6)
            q.move_to([0, 2.55, 0])
            band = Rectangle(width=16, height=q.height + 0.9, fill_color=BG_DEEP, fill_opacity=0.9, stroke_width=0).move_to(q).set_z_index(15)
            self.play(FadeIn(band), run_time=0.3)
            self.play(Write(q1), run_time=1.6)
            self.play(Write(q2), run_time=1.6)

        # ------------------------------------------------ c08: title
        with self.beat("c08") as b:
            rng = np.random.default_rng(4)
            dust = VGroup(*[Dot([rng.uniform(-6.5, 6.5), rng.uniform(-3.6, 3.6), 0], radius=rng.uniform(0.015, 0.045),
                                color=GOLD).set_z_index(30) for _ in range(160)])
            self.play(FadeOut(q, scale=1.05), FadeOut(band), FadeIn(dust), run_time=0.8)
            self.remove(left_bg, right_bg, seam, al, jo, aw, jw, dim)
            grid = VGroup(*[Line([x, -5, 0], [x, 5, 0], stroke_color=LINE, stroke_width=1) for x in np.arange(-8, 8.1, 0.8)],
                          *[Line([-9, y, 0], [9, y, 0], stroke_color=LINE, stroke_width=1) for y in np.arange(-5, 5.1, 0.8)])
            grid.set_stroke(opacity=0.22)
            title = head("RICH DAD, POOR DAD", 74, GOLD).shift(UP * 0.5)
            sub = body("10 Financial Lessons That Could Change How You Think About Money", 26, TEXT).next_to(title, DOWN, buff=0.45)
            fit_width(sub, 11.5)
            line = Line(LEFT * 2.2, RIGHT * 2.2, stroke_color=GOLD, stroke_width=2).next_to(sub, DOWN, buff=0.35)
            self.add(grid)
            self.play(FadeIn(grid), Transform(dust, title), run_time=2.2, rate_func=rate_functions.ease_in_out_cubic)
            self.remove(dust)
            self.add(title)
            self.play(FadeIn(sub, shift=UP * 0.15), Create(line), run_time=1.0)
            self.play(self.frame.animate.scale(0.94), run_time=max(1.0, b.d - 4.2), rate_func=rate_functions.linear)

        # ------------------------------------------------ c09: into lesson 1
        with self.beat("c09") as b:
            self.play(self.frame.animate.scale(0.97), run_time=b.d - 1.0, rate_func=rate_functions.linear)
            self.play(FadeOut(VGroup(title, sub, line, grid)), run_time=0.8)
        self.reset_camera()
