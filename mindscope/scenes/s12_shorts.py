"""
YouTube Short, 9:16 (1080x1920). A separate vertical composition.
Render: manim -r 1080,1920 --fps 30 scenes/s12_shorts.py Shorts
Frame is 4.5 x 8 units. Key text stays between y = -2.4 and y = 3.2 (YouTube UI safe zone).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *

ROOT = Path(__file__).resolve().parent.parent
if config.pixel_height > config.pixel_width:
    config.frame_height = 8.0
    config.frame_width = 8.0 * config.pixel_width / config.pixel_height


class Shorts(DocScene):
    scene_key = "Shorts"

    def construct(self):
        W = config.frame_width  # 4.5

        # ---------------------------------------------- s01: where did it go?
        with self.beat("s01") as b:
            ph = phone(3.4, 6.2).move_to([0, -0.2, 0])
            scr = bank_screen(ph, "$0.00")
            wal = wallet(ALEX, w=1.0).move_to(ph.screen.get_center() + DOWN * 1.6)
            hook = head("YOU GOT PAID.", 30, TEXT).move_to([0, 3.35, 0])
            self.play(FadeIn(ph, shift=UP * 0.3), FadeIn(scr), FadeIn(wal), Write(hook), run_time=0.8)
            note = notification("Salary", "+$2,500", MONEY_IN, w=3.0).move_to(ph.screen.get_center() + UP * 0.4)
            self.play(stamp_in(note), run_time=0.35)
            self.play(flow(note.get_bottom(), wal.get_center(), MONEY_IN, n=8, angle=0.3, run_time=1.0),
                      count(scr.balance, 0, 2500, lambda v: money(v, decimals=2), run_time=1.0))
            bills = [("Rent", 1100), ("Food", 400), ("Transport", 180), ("Electricity", 120), ("Loan", 360)]
            cards = VGroup()
            bal = 2500
            self.play(FadeOut(note), run_time=0.2)
            for i, (l, a) in enumerate(bills):
                r = receipt(l, a, w=1.5).scale(0.8).move_to([(-0.95 if i % 2 == 0 else 0.95), 0.4 - i * 0.42, 0]).rotate((i % 3 - 1) * 7 * DEGREES)
                cards.add(r)
                self.play(stamp_in(r, run_time=0.22), count(scr.balance, bal, bal - a, lambda v: money(v, decimals=2), run_time=0.4), run_time=0.4)
                bal -= a
            self.play(count(scr.balance, 340, 41.20, lambda v: money(v, decimals=2), run_time=0.9, color=MONEY_OUT),
                      Transform(hook, fit_width(head("SO WHERE DID IT GO?", 30, MONEY_OUT), W - 0.4).move_to(hook)), run_time=0.9)
            self.play(Indicate(scr.balance, color=MONEY_OUT, scale_factor=1.15), run_time=0.5)
            self.wait(max(0.1, b.d - 7.6))

        # ---------------------------------------------- s02: meanwhile
        with self.beat("s02", min_d=6.4) as b:
            self.play(*self.fade_all(), run_time=0.4)
            top = Rectangle(width=W, height=4, fill_color=ManimColor("#121A2B"), fill_opacity=1, stroke_width=0).move_to([0, 2, 0])
            bot = Rectangle(width=W, height=4, fill_color=ManimColor("#1D1A2A"), fill_opacity=1, stroke_width=0).move_to([0, -2, 0])
            seam = Line([-W / 2, 0, 0], [W / 2, 0, 0], stroke_color=GOLD, stroke_width=3)
            al = alex(pose="phone", mood="worried", size=2.4).move_to_feet([-1.2, 0.3, 0])
            aw = wallet(ALEX, w=0.9).move_to([1.0, 2.2, 0])
            jbd = bed(2.8, JORDAN.darker(0.35)).flip(UP).move_to([0.3, -2.4, 0])
            jo = jordan(mood="sleep", tilt=-90, size=1.9)
            jo.move_to_feet(jbd[3].get_left() + RIGHT * 0.3 + UP * 0.2)
            jw = wallet(JORDAN, w=0.9).move_to([-1.2, -0.9, 0])
            self.play(FadeIn(top), FadeIn(bot), Create(seam), FadeIn(al), FadeIn(aw), FadeIn(jbd), FadeIn(jo), FadeIn(jw), run_time=0.6)
            notes = VGroup(*[notification(t, a, MONEY_IN, w=2.4).scale(0.75) for t, a in (("Rent received", "+$650"), ("Shop sales", "+$180"))])
            notes.arrange(DOWN, buff=0.06).move_to([0.9, -0.85, 0])
            self.play(FadeIn(notes, lag_ratio=0.3),
                      flow(aw.get_center(), [2.2, 3.7, 0], MONEY_OUT, n=6, angle=0.5, run_time=1.8, size=0.26),
                      flow(aw.get_center(), [2.3, 0.6, 0], MONEY_OUT, n=5, angle=-0.5, run_time=1.8, size=0.26),
                      flow(notes.get_left(), jw.get_center(), MONEY_IN, n=7, angle=0.4, run_time=1.8, size=0.26), run_time=1.8)
            why = stamp("WHY?", GOLD, 52).move_to([0, 0, 0]).set_z_index(30)
            self.play(stamp_in(why), run_time=0.45)

        # ---------------------------------------------- s03: the pocket test
        with self.beat("s03") as b:
            self.play(*self.fade_all(), run_time=0.4)
            at = head("ASSETS", 34, GOLD).move_to([0, 2.9, 0])
            lt = head("LIABILITIES", 34, MONEY_OUT).move_to([0, -2.0, 0])
            abar = Rectangle(width=W - 0.6, height=0.08, fill_color=GOLD, fill_opacity=1, stroke_width=0).next_to(at, DOWN, buff=0.15)
            lbar = Rectangle(width=W - 0.6, height=0.08, fill_color=MONEY_OUT, fill_opacity=1, stroke_width=0).next_to(lt, UP, buff=0.15)
            w = wallet(STEEL, "Your pocket", w=1.4).move_to([0, 0.45, 0])
            self.play(Write(at), Write(lt), FadeIn(abar), FadeIn(lbar), FadeIn(w), run_time=1.0)
            ain = Arrow([0, 2.3, 0], w.get_top() + UP * 0.05, buff=0.05, color=MONEY_IN, stroke_width=8)
            aout = Arrow(w.get_bottom() + DOWN * 0.35, [0, -1.45, 0], buff=0.05, color=MONEY_OUT, stroke_width=8)
            tin = body("money IN", 22, MONEY_IN, weight=BOLD).next_to(ain, RIGHT, buff=0.1)
            tout = body("money OUT", 22, MONEY_OUT, weight=BOLD).next_to(aout, RIGHT, buff=0.1)
            self.wait(max(0.2, b.d * 0.4 - 1.0))
            self.play(GrowArrow(ain), FadeIn(tin), flow([0, 2.3, 0], w.get_center(), MONEY_IN, n=5, angle=0.0001, run_time=1.2, size=0.28), run_time=1.2)
            self.play(GrowArrow(aout), FadeIn(tout), flow(w.get_center(), [0, -1.5, 0], MONEY_OUT, n=5, angle=0.0001, run_time=1.2, size=0.28), run_time=1.2)

        # ---------------------------------------------- s04: the car flips
        with self.beat("s04") as b:
            self.play(FadeOut(ain), FadeOut(aout), FadeOut(tin), FadeOut(tout), run_time=0.3)
            cr = car(MONEY_OUT, 2.6).move_to([0, 4.8, 0])
            self.play(cr.animate.move_to([0, 1.6, 0]), run_time=0.6, rate_func=rate_functions.ease_out_bounce)
            costs = VGroup(*[receipt(l, a, w=1.4).scale(0.72) for l, a in (("Loan", 650), ("Fuel", 180), ("Insurance", 140), ("Upkeep", 60))])
            costs.arrange_in_grid(2, 2, buff=0.08).next_to(cr, DOWN, buff=0.15)
            self.play(LaggedStart(*[stamp_in(c) for c in costs], lag_ratio=0.25), run_time=1.2)
            mo = mono("-$1,030 / month", 30, MONEY_OUT).next_to(costs, DOWN, buff=0.15)
            self.play(FadeIn(mo, scale=1.2), run_time=0.4)
            self.play(VGroup(cr, costs, mo).animate.scale(0.75).move_to([0, -1.0, 0]), FadeOut(w), run_time=0.7)
            self.wait(max(0.2, b.d * 0.4 - 3.2))
            app = ride_app(2.0).move_to([0, 0.3, 0])
            self.play(FadeOut(costs), FadeOut(mo), FadeIn(app, scale=0.8), cr.animate.move_to(app[4]).scale(0.6), run_time=0.8)
            self.play(Indicate(app[3], color=MONEY_IN), run_time=0.5)
            self.play(FadeOut(app), cr.animate.scale(1.5).move_to([0, 1.7, 0]), run_time=0.9, rate_func=rate_functions.ease_in_out_back)
            flip = stamp("FLIP", MONEY_IN, 44).next_to(cr, DOWN, buff=0.3)
            self.play(stamp_in(flip), run_time=0.4)
            ctx = head("CONTEXT DECIDES", 28, GOLD).move_to([0, -0.9, 0])
            self.play(Write(ctx), run_time=0.7)

        # ---------------------------------------------- s04b: the kiosk
        with self.beat("s04b") as b:
            self.play(*self.fade_all(), run_time=0.4)
            jo = jordan(mood="smile", size=2.0).move_to_feet([-1.3, -2.2, 0])
            k = kiosk(1.5).move_to([0.9, -1.0, 0])
            price = VGroup(RoundedRectangle(corner_radius=0.08, width=1.8, height=0.6, fill_color=GOLD, fill_opacity=1, stroke_width=0), mono("$8,000", 26, INK))
            price[1].move_to(price[0])
            price.next_to(k, UP, buff=0.25)
            jw = wallet(JORDAN, "Jordan", w=0.9).move_to([-1.3, 2.75, 0])
            self.play(FadeIn(jo), FadeIn(k), pop_in(price), FadeIn(jw), run_time=0.8)
            self.play(flow(jw.get_center(), price.get_center(), MONEY_OUT, n=6, angle=-0.4, run_time=1.2))
            self.play(FadeOut(price), run_time=0.3)
            rows = VGroup(VGroup(body("Customers pay", 20, MUTED, weight=BOLD), mono("+$520", 26, MONEY_IN)).arrange(RIGHT, buff=0.4),
                          VGroup(body("Running costs", 20, MUTED, weight=BOLD), mono("-$300", 26, MONEY_OUT)).arrange(RIGHT, buff=0.4),
                          VGroup(body("Jordan keeps", 21, TEXT, weight=BOLD), mono("+$220", 30, GOLD)).arrange(RIGHT, buff=0.4)).arrange(DOWN, buff=0.18, aligned_edge=RIGHT).move_to([0.3, 0.75, 0])
            per = max(0.8, (b.d - 3.0) / 3)
            for i, r in enumerate(rows):
                self.play(FadeIn(r, shift=LEFT * 0.2), Rotate(k.drum, PI, about_point=k.drum[0].get_center()), run_time=per * 0.6)
                self.wait(per * 0.4)
            self.play(flow(k.get_center(), jw.get_center(), GOLD, n=5, kind="coin", angle=0.5, run_time=1.2), jo.to(pose="present_r"))
            mo = tag("EVERY MONTH", GOLD, 18).move_to([0, 3.35, 0])
            self.play(FadeIn(mo), run_time=0.3)

        # ---------------------------------------------- s05: leverage
        with self.beat("s05") as b:
            self.play(*self.fade_all(), run_time=0.4)
            hs = house(w=2.0, h=1.4).move_to([0, 1.75, 0])
            val = mono("$100,000", 28, TEXT).next_to(hs, UP, buff=0.2)
            loan = Rectangle(width=1.3, height=80 * 0.022, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([-0.7, -2.2, 0], aligned_edge=DOWN)
            eq = Rectangle(width=1.3, height=20 * 0.022, fill_color=GOLD, fill_opacity=1, stroke_width=0).next_to(loan, UP, buff=0)
            ll = body("Bank $80k", 18, TEXT, weight=BOLD).move_to(loan)
            el = body("You $20k", 18, INK, weight=BOLD).move_to(eq)
            ret = mono("+0%", 40, MUTED).move_to([1.2, -1.0, 0])
            rl = body("on your cash", 18, MUTED, weight=BOLD).next_to(ret, DOWN, buff=0.1)
            base = loan.get_bottom().copy()
            self.play(FadeIn(hs), FadeIn(val), FadeIn(loan), FadeIn(eq), FadeIn(ll), FadeIn(el), FadeIn(ret), FadeIn(rl), run_time=0.8)
            self.wait(max(0.2, b.d * 0.35 - 0.8))

            def eqbar(v):
                e = v - 80000
                h = abs(e) / 1000 * 0.022
                r = Rectangle(width=1.3, height=max(h, 0.001), fill_color=GOLD if e >= 0 else MONEY_OUT, fill_opacity=0.9, stroke_width=0)
                if e >= 0:
                    r.next_to(loan, UP, buff=0)
                else:
                    r.move_to(loan.get_top(), aligned_edge=UP)
                return r
            self.play(Transform(eq, eqbar(110000)), hs.animate.scale(1.1), Transform(val, mono("$110,000", 28, TEXT).move_to(val)),
                      Transform(el, body("You $30k", 18, INK, weight=BOLD).move_to(eqbar(110000))),
                      count(ret, 0, 50, lambda x: f"{x:+.0f}%", run_time=1.2, color=MONEY_IN), run_time=1.2)
            self.wait(max(0.3, b.d * 0.25 - 1.2))
            self.play(Transform(eq, eqbar(75000)), hs.animate.scale(0.75 / 1.1), Transform(val, mono("$75,000", 28, MONEY_OUT).move_to(val)),
                      FadeOut(el), count(ret, 50, -125, lambda x: f"{x:+.0f}%", run_time=1.4, color=MONEY_OUT), run_time=1.4)
            ne = stamp("NEGATIVE EQUITY", MONEY_OUT, 26).move_to([0, 0.3, 0]).set_z_index(20)
            self.play(stamp_in(ne), run_time=0.4)
            tg = tag("ILLUSTRATIVE · NOT ADVICE", MUTED, 14).move_to([0, -2.9, 0])
            self.play(FadeIn(tg), run_time=0.3)

        # ---------------------------------------------- s05b: stress test
        with self.beat("s05b") as b:
            self.play(*self.fade_all(), run_time=0.4)
            hs2 = house(w=2.2, h=1.6).move_to([0, -1.2, 0])
            net = mono("+$150", 46, GOLD).move_to([0, 2.2, 0])
            nl = body("monthly cash flow", 18, MUTED, weight=BOLD).next_to(net, UP, buff=0.12)
            self.play(FadeIn(hs2), FadeIn(net), FadeIn(nl), run_time=0.5)
            ev = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.1, width=W - 0.6, height=0.55, fill_color=MONEY_OUT, fill_opacity=0.9, stroke_width=0),
                                 body(t, 19, TEXT, weight=BOLD)) for t in ("Rent falls to $900", "Rate rises: payment $644")])
            for e_ in ev:
                e_[1].move_to(e_[0])
            ev.arrange(DOWN, buff=0.12).move_to([0, 0.9, 0])
            vals = [150, -34, -146]
            for i, e_ in enumerate(ev):
                self.play(stamp_in(e_), run_time=0.35)
                self.play(count(net, vals[i], vals[i + 1], lambda x: money(x, signed=True), run_time=1.0, color=MONEY_OUT if vals[i + 1] < 0 else GOLD),
                          Shake(hs2, 0.05, 6, 0.6), run_time=1.0)
            due = stamp("PAYMENT DUE", MONEY_OUT, 30).move_to([0, -2.6, 0]).set_z_index(10)
            self.play(stamp_in(due), run_time=0.4)
            self.wait(max(0.2, b.d - 4.6))

        # ---------------------------------------------- s06: who's safer
        with self.beat("s06") as b:
            self.play(*self.fade_all(), run_time=0.4)
            specs = [("$10,000 / month", ManimColor("#E07A5F"), 4, 1.6), ("$4,000 / month", ManimColor("#3FA66A"), 15, -1.4)]
            groups = []
            for lab, col, months, y in specs:
                card = RoundedRectangle(corner_radius=0.15, width=W - 0.5, height=1.0, fill_color=PANEL, fill_opacity=1, stroke_color=col, stroke_width=3).move_to([0, y + 0.8, 0])
                t = mono(lab, 28, TEXT).move_to(card)
                groups.append((card, t, col, months, y))
            for card, t, *_ in groups:
                self.play(FadeIn(card, shift=DOWN * 0.2), FadeIn(t), run_time=0.5)
            q = head("WHO'S SAFER?", 32, GOLD).move_to([0, 3.4, 0])
            self.play(Write(q), run_time=0.6)
            self.wait(max(0.2, b.d * 0.35 - 1.6))
            for card, t, col, months, y in groups:
                bar = Rectangle(width=0.001, height=0.45, fill_color=col, fill_opacity=0.9, stroke_width=0).move_to([-W / 2 + 0.3, y - 0.05, 0], aligned_edge=LEFT)
                full = Rectangle(width=months * 0.2, height=0.45, fill_color=col, fill_opacity=0.9, stroke_width=0).move_to([-W / 2 + 0.3, y - 0.05, 0], aligned_edge=LEFT)
                lab = mono(f"{months} months runway", 22, col).next_to(full, DOWN, buff=0.12).align_to(full, LEFT)
                self.add(bar)
                self.play(Transform(bar, full), run_time=1.2)
                self.play(FadeIn(lab), run_time=0.3)

        # ---------------------------------------------- s06b: freedom ratio
        with self.beat("s06b") as b:
            self.play(*self.fade_all(), run_time=0.4)
            q = head("ASSETS PAY HOW MUCH?", 28, GOLD).move_to([0, 3.35, 0])
            fit_width(q, W - 0.4)
            gA = gauge(1.3).move_to([0, 1.3, 0])
            gB = gauge(1.3).move_to([0, -1.6, 0])
            la = mono("$10,000 / month earner", 18, ManimColor("#E07A5F")).next_to(gA, DOWN, buff=0.15)
            lb = mono("$4,000 / month earner", 18, ManimColor("#3FA66A")).next_to(gB, DOWN, buff=0.15)
            nA = gauge_needle(1.3, 0.0, ManimColor("#E07A5F")).shift(gA[3].get_center())
            nB = gauge_needle(1.3, 0.0, ManimColor("#3FA66A")).shift(gB[3].get_center())
            vA = mono("0%", 32, ManimColor("#E07A5F")).next_to(gA[3], UP, buff=0.3)
            vB = mono("0%", 32, ManimColor("#3FA66A")).next_to(gB[3], UP, buff=0.3)
            self.play(Write(q), FadeIn(gA), FadeIn(gB), FadeIn(la), FadeIn(lb), FadeIn(nA), FadeIn(nB), FadeIn(vA), FadeIn(vB), run_time=0.9)
            self.wait(max(0.2, b.d * 0.45 - 0.9))
            self.play(Shake(nA, 0.03, 4, 0.5), run_time=0.6)
            self.play(Rotate(nB, -PI * 0.7, about_point=gB[3].get_center()),
                      count(vB, 0, 70, lambda x: f"{x:.0f}%", run_time=1.6, color=ManimColor("#3FA66A")), run_time=1.6)

        # ---------------------------------------------- s07: five principles
        with self.beat("s07") as b:
            self.play(*self.fade_all(), run_time=0.4)
            items = ["UNDERSTAND MONEY", "BUILD ASSETS", "CONTROL EXPENSES", "LEARN SKILLS", "BUILD SYSTEMS"]
            col = VGroup()
            for i, t in enumerate(items):
                row = VGroup(head(str(i + 1), 34, GOLD), head(t, 28, TEXT)).arrange(RIGHT, buff=0.3)
                col.add(row)
            col.arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.4, 0])
            fit_width(col, W - 0.5)
            per = (b.d - 0.6) / 5
            for r in col:
                self.play(FadeIn(r, shift=RIGHT * 0.4), run_time=min(0.4, per * 0.6))
                self.wait(max(0.05, per - 0.4))

        # ---------------------------------------------- s08: close
        with self.beat("s08", min_d=7.5) as b:
            self.play(*self.fade_all(), run_time=0.4)
            l1 = head("FINANCIAL FREEDOM", 34, TEXT)
            l2 = head("STARTS WHEN YOU", 34, TEXT)
            l3 = head("THINK DIFFERENTLY", 34, GOLD)
            l4 = head("ABOUT MONEY.", 34, GOLD)
            lines_ = VGroup(l1, l2, l3, l4).arrange(DOWN, buff=0.18).move_to([0, 1.9, 0])
            fit_width(lines_, W - 0.5)
            self.play(LaggedStart(*[Write(l) for l in lines_], lag_ratio=0.35), run_time=2.4)
            logo_img = ImageMobject(str(ROOT / "assets" / "channel_logo.jpg")).scale_to_fit_width(W - 0.9).move_to([0, -0.75, 0])
            frame_ = RoundedRectangle(corner_radius=0.12, width=logo_img.width + 0.08, height=logo_img.height + 0.08, stroke_color=GOLD, stroke_width=3).move_to(logo_img)
            self.play(FadeIn(logo_img, scale=0.9), Create(frame_), run_time=0.9)
            cta = VGroup(RoundedRectangle(corner_radius=0.25, width=W - 0.8, height=0.7, fill_color=MONEY_OUT, fill_opacity=1, stroke_width=0),
                         head("FULL VIDEO ON MINDSCOPE", 22, TEXT)).move_to([0, -2.45, 0])
            cta[1].move_to(cta[0])
            fit_width(cta[1], W - 1.1)
            self.play(pop_in(cta), run_time=0.5)
            self.play(cta.animate.scale(1.06), run_time=0.4, rate_func=there_and_back)
        self.wait(0.8)
