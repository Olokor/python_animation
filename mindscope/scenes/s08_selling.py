"""Lesson 8: The power of selling."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *

SELLER = dict(extra_style(MONEY_IN, 1, "bob"))
BUYER = dict(extra_style(ManimColor("#7A8BB0"), 3, "short"))


class L08Selling(DocScene):
    def construct(self):
        self.chapter_card(8, "The Power of Selling", "i01")

        # ---------------------------------------------- i02: the silent product
        with self.beat("i02") as b:
            back = Rectangle(width=20, height=10, fill_color=ManimColor("#0A0F1A"), fill_opacity=1, stroke_width=0)
            floor = stage_floor(18).move_to([0, -3.2, 0])
            spot = spotlight(0.5, 3.6, 7.6, WARM, 0.14).move_to([0, 0.6, 0])
            plinth = RoundedRectangle(corner_radius=0.06, width=1.8, height=1.0, fill_color=PANEL_HI, fill_opacity=1, stroke_width=0).move_to([0, -2.1, 0])
            lamp = solar_lamp(False, 1.2).next_to(plinth, UP, buff=0.0).shift(UP * 0.22)
            ptag = VGroup(RoundedRectangle(corner_radius=0.06, width=1.3, height=0.5, fill_color=GOLD, fill_opacity=1, stroke_width=0), mono("$25", 24, INK))
            ptag[1].move_to(ptag[0])
            ptag.next_to(lamp, RIGHT, buff=0.3).shift(UP * 0.3)
            feats = VGroup(*[tag(t, MUTED, 16) for t in ("CHEAP", "BRIGHT", "LASTS YEARS")]).arrange(RIGHT, buff=0.15).move_to([0, 2.6, 0])
            self.play(FadeIn(back), FadeIn(floor), run_time=0.5)
            self.play(FadeIn(spot), FadeIn(plinth), FadeIn(lamp, shift=DOWN * 0.2), run_time=0.8)
            self.play(pop_in(ptag), LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in feats], lag_ratio=0.3), run_time=1.2)
            walkers = VGroup(*[silhouette(size=2.0) for _ in range(3)])
            for i, w in enumerate(walkers):
                w.move_to_feet([-9.5 - i * 1.6, -3.3, 0])
            self.add(walkers)
            self.wait(max(0.2, b.d * 0.5 - 2.5))
            self.play(*[w.walk(23.0, steps=14, step_time=(b.d * 0.5 - 0.6) / 14) for w in walkers], Wobble(ptag, 6 * DEGREES, 8, 2.0), run_time=b.d * 0.5 - 0.4)
            self.remove(*walkers)

        # ---------------------------------------------- i03: she asks first
        with self.beat("i03") as b:
            seller = Person(SELLER, mood="smile", size=2.5).move_to_feet([-8.0, -3.3, 0])
            buyer = Person(BUYER, mood="neutral", size=2.5).move_to_feet([3.4, -3.3, 0])
            self.add(seller)
            self.play(FadeIn(buyer), seller.walk(5.6, steps=6, step_time=0.28), run_time=2.1)
            q = speech_bubble("What does your evening look like?", tail="left", size=22, fill=ManimColor("#1F3A2E")).next_to(seller, UP, buff=0.05).shift(RIGHT * 1.6)
            self.play(seller.to(pose="present_r"), pop_in(q), run_time=0.6)
            ear = VGroup(Arc(radius=0.22, start_angle=-PI / 2, angle=PI * 1.3, stroke_color=TEXT, stroke_width=5),
                         Arc(radius=0.1, start_angle=-PI / 2, angle=PI, stroke_color=TEXT, stroke_width=4)).next_to(seller.head_point(), LEFT, buff=0.45)
            self.play(FadeIn(ear, scale=0.6), run_time=0.4)

        # ---------------------------------------------- i04: the real need
        with self.beat("i04") as b:
            self.play(FadeOut(q), run_time=0.3)
            thought = RoundedRectangle(corner_radius=0.3, width=4.6, height=2.6, fill_color=ManimColor("#0B0E14"), fill_opacity=1, stroke_color=LINE, stroke_width=2).move_to([4.2, 1.9, 0])
            dots_ = VGroup(*[Circle(radius=r, fill_color=ManimColor("#0B0E14"), fill_opacity=1, stroke_color=LINE, stroke_width=2).move_to(p)
                             for r, p in ((0.15, buyer.head_point() + UP * 0.55 + RIGHT * 0.2), (0.22, buyer.head_point() + UP * 0.9 + RIGHT * 0.5))])
            kid = Person(extra_style(ManimColor("#5DA9E9"), 2, "curly"), pose="type", mood="worried", size=1.4)
            kid.move_to_feet(thought.get_center() + DOWN * 1.15 + LEFT * 0.6)
            tbl = Rectangle(width=2.2, height=0.12, fill_color=WOOD, fill_opacity=1, stroke_width=0).move_to(thought.get_center() + DOWN * 0.4 + RIGHT * 0.3)
            candle = VGroup(Rectangle(width=0.14, height=0.36, fill_color=CREAM, fill_opacity=1, stroke_width=0),
                            Ellipse(width=0.12, height=0.22, fill_color=WARM, fill_opacity=1, stroke_width=0).shift(UP * 0.28)).next_to(tbl, UP, buff=0).shift(RIGHT * 0.6)
            cglow = glow(0.8, WARM, 0.35).move_to(candle[1])
            off = tag("POWER OFF 7PM", MONEY_OUT, 14).move_to(thought.get_top() + DOWN * 0.3)
            self.play(FadeIn(dots_), FadeIn(thought), buyer.to(mood="sad", look=0.6), run_time=0.7)
            self.play(FadeIn(kid), FadeIn(tbl), FadeIn(candle), FadeIn(cglow), FadeIn(off), run_time=0.8)
            self.play(cglow.animate.scale(1.12), run_time=0.6, rate_func=there_and_back)
            self.play(cglow.animate.scale(0.92), run_time=0.6, rate_func=there_and_back)

        # ---------------------------------------------- i05: show, don't list
        with self.beat("i05") as b:
            self.play(FadeOut(VGroup(thought, dots_, kid, tbl, candle, cglow, off, ear)), FadeOut(feats), run_time=0.5)
            dark = Rectangle(width=20, height=12, fill_color=BLACK, fill_opacity=0.0, stroke_width=0).set_z_index(5)
            self.add(dark)
            self.play(dark.animate.set_fill(opacity=0.7), spot.animate.set_fill(opacity=0), run_time=0.7)
            on = solar_lamp(True, 1.2).move_to(lamp).set_z_index(6)
            light = glow(4.5, WINDOW_LIT, 0.5).move_to(on.globe).set_z_index(4)
            for p_ in (seller, buyer):
                p_.set_z_index(6)
            self.play(FadeIn(light), Transform(lamp, on), dark.animate.set_fill(opacity=0.35), buyer.to(mood="shocked", look=-0.3), run_time=0.8)
            self.play(buyer.to(mood="grin", pose="celebrate"), run_time=0.5)
            coin_ = coin(0.18).move_to(buyer.get_center()).set_z_index(7)
            self.play(coin_.animate.move_to(seller.get_center() + UP * 0.2), run_time=0.7)
            self.remove(coin_)
            sold = stamp("SOLD", MONEY_IN, 44).move_to([0, 2.6, 0]).set_z_index(8)
            self.play(stamp_in(sold), buyer.to(pose="stand", mood="smile"), run_time=0.45)
            skills = VGroup(*[tag(t, MONEY_IN, 15) for t in ("LISTENING", "UNDERSTANDING NEEDS", "PRESENTING VALUE", "TRUST")]).arrange(RIGHT, buff=0.15).move_to([0, 3.5, 0]).set_z_index(8)
            self.play(LaggedStart(*[FadeIn(s_, shift=DOWN * 0.1) for s_ in skills], lag_ratio=0.2), run_time=1.0)

        # ---------------------------------------------- i06: the funnel
        with self.beat("i06") as b:
            self.play(*self.fade_all(), run_time=0.6)
            fn = funnel((7.2, 5.4, 3.8, 2.4, 1.3), band_h=1.15).move_to([-0.6, -0.4, 0])
            stages = [("AWARENESS", 1000), ("INTEREST", 300), ("CONSIDERATION", 90), ("PURCHASE", 27)]
            labels, nums = VGroup(), VGroup()
            for band, (n_, v) in zip(fn, stages):
                l = head(n_, 20, TEXT).move_to(band.get_center())
                if band.width < 3.0:
                    l.scale(0.8)
                num = mono(f"{v:,}", 28, GOLD).move_to([band.get_right()[0] + 1.0, band.get_y(), 0], aligned_edge=LEFT)
                num.set_x(4.6, direction=LEFT)
                labels.add(l); nums.add(num)
            self.play(LaggedStart(*[FadeIn(bd, shift=DOWN * 0.2) for bd in fn], lag_ratio=0.15), FadeIn(labels), run_time=1.2)
            rng = np.random.default_rng(8)
            per = (b.d - 1.6) / 4
            for i in range(4):
                band = fn[i]
                drops = VGroup(*[Dot(band.get_center() + np.array([rng.uniform(-band.width * 0.4, band.width * 0.4), rng.uniform(-0.3, 0.4), 0]),
                                     radius=0.06, color=TEXT) for _ in range(20 - i * 4)])
                self.play(FadeIn(drops, lag_ratio=0.05), FadeIn(nums[i], shift=LEFT * 0.2), run_time=per * 0.5)
                lost = drops[: max(0, len(drops) - (6 - i))]
                self.play(*[d.animate.shift(np.array([np.sign(d.get_x() - band.get_x() + 1e-3) * 2.0, -0.4, 0])).set_opacity(0) for d in lost],
                          run_time=per * 0.5)
                self.remove(drops)

        # ---------------------------------------------- i07: clearer message, more buyers
        with self.beat("i07") as b:
            msg = VGroup(RoundedRectangle(corner_radius=0.15, width=3.4, height=0.7, fill_color=PANEL_HI, fill_opacity=1, stroke_color=MONEY_IN, stroke_width=3),
                         body("Clearer value message", 19, MONEY_IN, weight=BOLD))
            msg[1].move_to(msg[0])
            msg.move_to([-0.6, 3.3, 0])
            self.play(FadeIn(msg, shift=DOWN * 0.3), run_time=0.6)
            self.play(msg.animate.move_to(fn[0].get_top() + UP * 0.45), run_time=0.6)
            self.play(count(nums[1], 300, 400, lambda v: f"{v:,.0f}", run_time=1.2, align=LEFT, color=MONEY_IN),
                      count(nums[2], 90, 120, lambda v: f"{v:,.0f}", run_time=1.2, align=LEFT, color=MONEY_IN),
                      count(nums[3], 27, 36, lambda v: f"{v:,.0f}", run_time=1.6, align=LEFT, color=MONEY_IN), run_time=1.6)
            plus = mono("+33%", 30, MONEY_IN).next_to(nums[3], RIGHT, buff=0.3)
            self.play(FadeIn(plus, shift=LEFT * 0.2), Circumscribe(nums[3], color=MONEY_IN), run_time=0.9)
            same = VGroup(tag("SAME PRODUCT", MUTED, 16), tag("SAME PRICE", MUTED, 16)).arrange(DOWN, buff=0.12).move_to([-5.6, 2.6, 0])
            self.play(FadeIn(same), run_time=0.5)
            tg = tag("ILLUSTRATIVE").to_corner(DR, buff=0.3)
            self.play(FadeIn(tg), run_time=0.3)
            uses = VGroup(*[tag(t, GOLD, 17) for t in ("RUN A BUSINESS", "ASK FOR A RAISE", "PITCH AN IDEA")]).arrange(RIGHT, buff=0.2).move_to([-0.2, -3.6, 0])
            self.wait(max(0.2, b.d * 0.55 - 4.5))
            self.play(LaggedStart(*[FadeIn(u_, shift=UP * 0.15) for u_ in uses], lag_ratio=0.4), run_time=1.4)

        # ---------------------------------------------- i08: selling is not tricking
        with self.beat("i08") as b:
            self.play(*self.fade_all(), run_time=0.6)
            div = Line([0, -3.8, 0], [0, 3.4, 0], stroke_color=LINE, stroke_width=2)
            push = Person(extra_style(MONEY_OUT, 4, "short"), pose="point_r", mood="grin", size=2.2).move_to_feet([-5.4, -2.9, 0])
            vict = Person(BUYER, mood="neutral", size=2.2).move_to_feet([-2.4, -2.9, 0])
            hon = Person(SELLER, pose="present_r", mood="smile", size=2.2).move_to_feet([1.8, -2.9, 0])
            cust = Person(BUYER, mood="smile", size=2.2).move_to_feet([4.4, -2.9, 0])
            lt = head("TRICK", 32, MONEY_OUT).move_to([-3.6, 3.0, 0])
            rt = head("HELP", 32, MONEY_IN).move_to([3.6, 3.0, 0])
            self.play(Create(div), FadeIn(push), FadeIn(vict), FadeIn(hon), FadeIn(cust), Write(lt), Write(rt), run_time=1.0)
            s1 = star_row(5).move_to([-3.6, 1.9, 0])
            s2 = star_row(3).move_to([3.6, 1.9, 0])
            self.play(FadeIn(s1), FadeIn(s2), run_time=0.4)
            box = box_crate(WOOD, 0.5).next_to(vict, LEFT, buff=0.05).shift(UP * 0.4)
            self.play(FadeIn(box), vict.to(mood="worried"), run_time=0.5)
            self.wait(max(0.2, b.d * 0.3 - 1.9))
            self.play(box.animate.move_to(push.get_center() + RIGHT * 0.5), vict.to(mood="sad", pose="crossed"), run_time=0.8)
            self.play(Transform(s1, star_row(1).move_to(s1)), push.to(mood="worried", pose="stand"), run_time=0.8)
            f1 = Person(extra_style(ManimColor("#C9A227"), 1, "curly"), mood="smile", size=2.0).move_to_feet([6.8, -2.9, 0])
            f2 = Person(extra_style(ManimColor("#5DA9E9"), 0, "bob"), mood="smile", size=2.0).move_to_feet([5.8, -3.1, 0])
            self.wait(max(0.2, b.d * 0.3 - 1.6))
            self.play(FadeIn(f1, shift=LEFT * 0.4), FadeIn(f2, shift=LEFT * 0.4), cust.to(pose="wave", mood="grin"), run_time=0.8)
            self.play(Transform(s2, star_row(5).move_to(s2)), run_time=0.8)
        self.show_key_line("THE ABILITY TO COMMUNICATE VALUE IS A POWERFUL FINANCIAL SKILL.", hold=2.4, size=40)
        self.clear_stage(0.5)
