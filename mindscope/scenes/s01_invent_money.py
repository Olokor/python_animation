"""Lesson 1: Invent money."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *


def street_bg():
    far = skyline(30, seed=21, color=ManimColor("#131C30"), hmin=2.2, hmax=4.4, lit=0.05).align_to([0, -1.6, 0], DOWN)
    pave = Rectangle(width=30, height=2.6, fill_color=ManimColor("#20283A"), fill_opacity=1, stroke_width=0).move_to([0, -3.3, 0])
    curb = Rectangle(width=30, height=0.08, fill_color=LINE, fill_opacity=1, stroke_width=0).move_to(pave.get_top())
    sky = Rectangle(width=30, height=10, fill_color=SKY_NIGHT, fill_opacity=1, stroke_width=0).shift(UP * 2)
    return VGroup(sky, far, pave, curb)


class L01InventMoney(DocScene):
    def construct(self):
        self.chapter_card(1, "Invent Money", "a01")

        # ---------------------------------------------- a02: the shop for sale
        with self.beat("a02") as b:
            bg = street_bg()
            shop = shopfront("CITY DELIVERY CO.", WARM, w=4.2, h=3.2).move_to([0, -0.4, 0])
            sale = VGroup(
                RoundedRectangle(corner_radius=0.06, width=1.9, height=0.62, fill_color=MONEY_OUT, fill_opacity=1, stroke_width=0),
                head("FOR SALE", 24, TEXT),
            )
            sale[1].move_to(sale[0])
            sale.move_to(shop.window).rotate(-5 * DEGREES)
            price = VGroup(RoundedRectangle(corner_radius=0.08, width=1.9, height=0.62, fill_color=GOLD, fill_opacity=1, stroke_width=0),
                           mono("$15,000", 28, INK))
            price[1].move_to(price[0])
            price.next_to(shop, UP, buff=0.25)
            self.play(FadeIn(bg), FadeIn(shop, shift=UP * 0.2), run_time=0.8)
            self.play(stamp_in(sale), run_time=0.45)
            self.play(pop_in(price))
            al = alex(size=2.5).move_to_feet([-9, -3.6, 0])
            jo = jordan(size=2.5).move_to_feet([9, -3.6, 0])
            self.add(al, jo)
            self.play(al.walk(5.4, steps=6, step_time=0.3), jo.walk(-5.4, steps=6, step_time=0.3))
            self.play(al.to(pose="relaxed", look=0.5), jo.to(pose="relaxed", look=-0.5))

        # ---------------------------------------------- a03: Alex shuts the door
        with self.beat("a03", min_d=4.2) as b:
            bub = speech_bubble("I can't afford that.", tail="left", size=26).next_to(al, UP, buff=0.1).shift(RIGHT * 0.9)
            self.play(al.to(pose="shrug", mood="worried"), pop_in(bub))
            lock = padlock(MONEY_OUT, 1.1).move_to(bub.box.get_right() + RIGHT * 0.1)
            self.wait(0.6)
            self.play(stamp_in(lock), bub.animate.set_opacity(0.45), run_time=0.45)
            self.play(Shake(lock, 0.06, 6, 0.4))

        # ---------------------------------------------- a04: Jordan opens it
        with self.beat("a04") as b:
            jb = speech_bubble("How could I afford it?", tail="right", size=26, fill=ManimColor("#2A2550")).next_to(jo, UP, buff=0.1).shift(LEFT * 1.0)
            self.play(jo.to(pose="think", mood="thinking"), pop_in(jb))
            ideas = ["Find a partner", "Start smaller", "Pre-sell to customers", "Save for 6 months"]
            root = jb.box.get_top()
            branches, cards = VGroup(), VGroup()
            targets = [[0.4, 3.35, 0], [2.6, 3.55, 0], [4.9, 3.15, 0], [6.0, 2.0, 0]]
            for txt, tp in zip(ideas, targets):
                card = VGroup(RoundedRectangle(corner_radius=0.12, width=2.3, height=0.5, fill_color=PANEL_HI, fill_opacity=1,
                                               stroke_color=JORDAN, stroke_width=2), body(txt, 17, TEXT, weight=BOLD))
                fit_width(card[1], 2.1)
                card[1].move_to(card[0])
                card.move_to(tp)
                br = CubicBezier(root, root + UP * 0.8, card.get_bottom() + DOWN * 0.6, card.get_bottom(),
                                 stroke_color=JORDAN, stroke_width=3)
                branches.add(br)
                cards.add(card)
            self.wait(1.2)
            self.play(self.frame.animate.move_to([1.6, 0.6, 0]).set(width=12.6), run_time=1.0)
            self.play(LaggedStart(*[AnimationGroup(Create(br), FadeIn(c, scale=0.8)) for br, c in zip(branches, cards)], lag_ratio=0.45),
                      run_time=min(5.0, b.d - 3.4))
            self.play(jo.to(mood="smile"), Indicate(lock, color=MUTED, scale_factor=0.9))

        # ---------------------------------------------- a05: the market
        with self.beat("a05") as b:
            self.play(*self.fade_all(), run_time=0.6)
            self.reset_camera()
            sky = Rectangle(width=20, height=10, fill_color=ManimColor("#1B2843"), fill_opacity=1, stroke_width=0)
            sun = glow(2.4, WARM, 0.35).move_to([5.0, 3.0, 0])
            ground = Rectangle(width=20, height=3.2, fill_color=ManimColor("#2A2A35"), fill_opacity=1, stroke_width=0).move_to([0, -2.9, 0])
            cols = [GOLD, MONEY_OUT, ALEX, MONEY_IN, JORDAN]
            stalls = VGroup(*[market_stall(c, 2.3) for c in cols])
            for i, st in enumerate(stalls):
                st.move_to([-5.6 + i * 2.8, -0.6, 0])
            traders = VGroup()
            for i, st in enumerate(stalls):
                for dx in (-0.45, 0.45):
                    t = silhouette(size=1.7, accent=ManimColor("#4A556E"))
                    t.move_to_feet(st.get_bottom() + UP * 0.35 + RIGHT * dx)
                    traders.add(t)
            for st in stalls:
                st.set_z_index(2)
            note = notebook_page(3.3, 1.5).move_to([5.0, 2.75, 0])
            cnt = fit_width(hand("40 traders", 40, INK), 2.2).move_to(note[0]).shift(RIGHT * 0.3)
            clock = VGroup(Circle(radius=0.42, fill_color=CREAM, fill_opacity=1, stroke_color=INK, stroke_width=3),
                           Line(ORIGIN, UP * 0.3, stroke_color=INK, stroke_width=4),
                           Line(ORIGIN, RIGHT * 0.22, stroke_color=INK, stroke_width=4)).move_to([-5.6, 2.8, 0])
            clock_l = body("12:00 lunch rush", 18, TEXT, weight=BOLD).next_to(clock, RIGHT, buff=0.2)
            self.play(FadeIn(sky), FadeIn(sun), FadeIn(ground), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.3) for s in stalls], lag_ratio=0.15), FadeIn(traders), run_time=1.6)
            self.play(FadeIn(clock), FadeIn(clock_l), run_time=0.5)
            self.play(Rotate(clock[1], -2 * PI, about_point=clock[0].get_center()), run_time=1.2)
            self.play(FadeIn(note, shift=DOWN * 0.3), run_time=0.5)
            self.play(Write(cnt), run_time=0.9)
            plates = VGroup(*[icon_plate().move_to(t.top() + UP * 0.45) for t in traders])
            self.play(LaggedStart(*[pop_in(p, run_time=0.3) for p in plates], lag_ratio=0.12), run_time=2.0)

        # ---------------------------------------------- a06: a problem worth paying for
        with self.beat("a06") as b:
            ring = SurroundingRectangle(VGroup(stalls, plates), color=GOLD, buff=0.25, corner_radius=0.2, stroke_width=4)
            lab = head("A PROBLEM PEOPLE WILL PAY TO SOLVE", 30, GOLD).next_to(ring, DOWN, buff=0.25)
            self.play(LaggedStart(*[Indicate(p, color=WARM, scale_factor=1.3) for p in plates], lag_ratio=0.05), run_time=1.4)
            self.play(Create(ring), run_time=0.9)
            self.play(FadeIn(lab, shift=UP * 0.15), run_time=0.6)

        # ---------------------------------------------- a07: deliveries
        with self.beat("a07") as b:
            self.play(FadeOut(ring), FadeOut(lab), FadeOut(note), FadeOut(cnt), FadeOut(clock), FadeOut(clock_l), run_time=0.5)
            self.play(VGroup(sky, sun, ground, stalls, traders, plates).animate.shift(RIGHT * 2.2).scale(0.82, about_point=[5, -3, 0]), run_time=0.7)
            ph = phone(2.2, 4.1).move_to([-5.4, 0.3, 0])
            title = body("Lunch orders", 18, TEXT, weight=BOLD).move_to(ph.screen.get_top() + DOWN * 0.38)
            rows = VGroup(*[notification(f"#{i+101}", "+$12", MONEY_IN, w=2.1).scale(0.85) for i in range(5)])
            rows.arrange(DOWN, buff=0.06).next_to(title, DOWN, buff=0.18)
            biz = wallet(GOLD, "Business", w=1.2).move_to([-2.6, 2.9, 0])
            self.play(FadeIn(ph, shift=UP * 0.3), FadeIn(title), FadeIn(biz), run_time=0.6)
            bikes = VGroup(*[bike(c, 1.3) for c in (WARM, ALEX, JORDAN)])
            for i, bk in enumerate(bikes):
                bk.move_to([-1.0, -2.2 - (i % 2) * 0.55, 0])
            riders = VGroup()
            for bk in bikes:
                r = Person(extra_style(bk[2][0].get_color(), skin_i=3), pose="sit", size=1.25)
                r.move_to_feet(bk.get_center() + UP * 0.05)
                riders.add(r)
            fleet = VGroup(*[VGroup(r, bk) for r, bk in zip(riders, bikes)])
            for k, f in enumerate(fleet):
                f.shift(LEFT * (2 + k * 1.2))
            self.add(fleet)
            per = (b.d - 1.8) / 5
            dests = [[1.5, -1.6, 0], [3.4, -1.6, 0], [5.2, -1.6, 0], [2.4, -1.6, 0], [4.3, -1.6, 0]]
            for i in range(5):
                f = fleet[i % 3]
                anims = [FadeIn(rows[i], shift=DOWN * 0.15, run_time=0.3),
                         f.animate(run_time=per * 0.8).move_to([dests[i][0], f.get_y(), 0]),
                         flow(rows[i].get_right(), biz.get_center(), MONEY_IN, n=4, angle=-0.5, run_time=per, kind="coin")]
                self.play(*anims, run_time=per)

        # ---------------------------------------------- a08: costs and real profit
        with self.beat("a08") as b:
            costs = VGroup(*[receipt(l, a, w=1.6).scale(0.8) for l, a in (("Fuel", 600), ("Wages", 900), ("Repairs", 200))])
            costs.arrange(RIGHT, buff=0.25).move_to([1.4, 2.8, 0])
            self.play(LaggedStart(*[stamp_in(c) for c in costs], lag_ratio=0.3), run_time=1.2)
            self.play(*[flow(biz.get_center(), c.get_bottom(), MONEY_OUT, n=6, angle=0.4, run_time=1.8) for c in costs])
            panel = RoundedRectangle(corner_radius=0.2, width=4.6, height=2.3, fill_color=PANEL, fill_opacity=0.96,
                                     stroke_color=LINE, stroke_width=2).move_to([3.6, -0.2, 0]).set_z_index(20)
            rws = VGroup()
            vals = []
            for lab_, v, c in (("Revenue", 2400, MONEY_IN), ("Costs", -1700, MONEY_OUT), ("Profit", 700, GOLD)):
                l = body(lab_, 22, MUTED if lab_ != "Profit" else TEXT, weight=BOLD)
                n = mono(money(0), 28, c)
                rws.add(VGroup(l, n))
                vals.append((n, v, c))
            for i, r in enumerate(rws):
                r[0].move_to(panel.get_left() + RIGHT * 1.15 + UP * (0.6 - i * 0.6))
                r[1].move_to(panel.get_right() + LEFT * 1.25 + UP * (0.6 - i * 0.6))
            rule = Line(panel.get_left() + RIGHT * 0.3, panel.get_right() + LEFT * 0.3, stroke_color=LINE, stroke_width=2).move_to(panel.get_center() + DOWN * 0.3)
            for m in (*rws, rule):
                m.set_z_index(21)
            tg = tag("ILLUSTRATIVE · PER MONTH").next_to(panel, DOWN, buff=0.15).set_z_index(21)
            self.play(FadeIn(panel), FadeIn(VGroup(*[r[0] for r in rws])), FadeIn(rule), FadeIn(tg), run_time=0.5)
            for n, v, c in vals:
                self.add(n)
                self.play(count(n, 0, v, lambda x: money(x, signed=v < 0), run_time=0.9, color=c))
            self.play(Circumscribe(rws[2], color=GOLD), run_time=0.9)

        # ---------------------------------------------- a09: recap, then the hub
        with self.beat("a09") as b:
            self.play(*self.fade_all(), run_time=0.6)
            steps = [("SAW A PROBLEM", icon_plate()), ("ORGANISED A FIX", bike(WARM, 1.3)), ("TRACKED THE NUMBERS", icon_ledger())]
            cards = VGroup()
            for t, ic in steps:
                box = RoundedRectangle(corner_radius=0.2, width=3.3, height=2.3, fill_color=PANEL, fill_opacity=1, stroke_color=LINE, stroke_width=2)
                ic.scale_to_fit_height(0.95).move_to(box.get_center() + UP * 0.3)
                lab = head(t, 21, TEXT).move_to(box.get_center() + DOWN * 0.7)
                fit_width(lab, 3.0)
                cards.add(VGroup(box, ic, lab))
            cards.arrange(RIGHT, buff=0.9).move_to([0, 0.3, 0])
            arrows = VGroup(*[Arrow(cards[i].get_right(), cards[i + 1].get_left(), buff=0.12, color=GOLD, stroke_width=5) for i in range(2)])
            nots = VGroup(*[VGroup(body(w_, 22, MUTED, weight=BOLD), Line(LEFT * 0.55, RIGHT * 0.55, stroke_color=MONEY_OUT, stroke_width=4))
                            for w_ in ("Luck", "Big salary")])
            for n_ in nots:
                n_[1].set_width(n_[0].width + 0.2).move_to(n_[0])
            nots.arrange(RIGHT, buff=0.8).move_to([0, -2.4, 0])
            self.play(FadeIn(nots[0]), run_time=0.4)
            self.play(Create(nots[0][1]), FadeIn(nots[1][0]), run_time=0.5)
            self.play(Create(nots[1][1]), run_time=0.5)
            per = 1.3
            for i, cd in enumerate(cards):
                self.play(FadeIn(cd, shift=UP * 0.25), run_time=0.55)
                if i < 2:
                    self.play(GrowArrow(arrows[i]), run_time=0.35)
                self.wait(0.35)
            self.wait(max(0.2, b.d - 9.2))
            jo2 = jordan(pose="present_r", mood="smile", size=2.6).move_to_feet([-5.6, -3.4, 0])
            hub = VGroup(glow(1.9, GOLD, 0.35), Circle(radius=1.05, fill_color=PANEL, fill_opacity=1, stroke_color=GOLD, stroke_width=5))
            hub_t = VGroup(head("FINANCIAL", 24, GOLD), head("INTELLIGENCE", 24, GOLD)).arrange(DOWN, buff=0.1).move_to(hub)
            hubg = VGroup(hub, hub_t).move_to([0.8, 0.1, 0])
            self.play(ReplacementTransform(VGroup(cards, arrows), hub), FadeOut(nots), FadeIn(jo2, shift=RIGHT * 0.3), run_time=1.0)
            self.play(Write(hub_t), run_time=0.9)
            self.play(jo2.blink())

        # ---------------------------------------------- a10: four skills
        with self.beat("a10") as b:
            c = hubg.get_center()
            specs = [
                ("Accounting", "read a profit statement", icon_ledger(), c + UP * 2.4 + LEFT * 0.0),
                ("Investing", "compare two investments", icon_chart(), c + RIGHT * 4.0 + UP * 0.25),
                ("Markets", "spot what people want", icon_stall(), c + DOWN * 2.45),
                ("Law", "understand a contract", icon_scales(), c + LEFT * 3.7 + UP * 0.25),
            ]
            per = (b.d - 0.4) / 4
            for name, ex, ic, pos in specs:
                disc = Circle(radius=0.62, fill_color=PANEL_HI, fill_opacity=1, stroke_color=GOLD, stroke_width=3).move_to(pos)
                ic.scale_to_fit_height(0.7).move_to(disc)
                lab = head(name.upper(), 22, TEXT).next_to(disc, UP if pos[1] >= c[1] - 0.1 else DOWN, buff=0.14)
                exl = body(ex, 17, MUTED).next_to(lab, UP if pos[1] >= c[1] - 0.1 else DOWN, buff=0.06)
                if name == "Accounting":
                    lab.next_to(disc, RIGHT, buff=0.2); exl.next_to(lab, DOWN, buff=0.06, aligned_edge=LEFT)
                if name == "Markets":
                    lab.next_to(disc, RIGHT, buff=0.2); exl.next_to(lab, DOWN, buff=0.06, aligned_edge=LEFT)
                v = pos - c
                link = Line(c + v / np.linalg.norm(v) * 1.1, pos - v / np.linalg.norm(v) * 0.66, stroke_color=GOLD, stroke_width=3)
                self.play(GrowFromCenter(VGroup(disc, ic)), Create(link), run_time=0.5)
                self.play(FadeIn(lab, shift=UP * 0.1), FadeIn(exl), Indicate(hubg, color=GOLD, scale_factor=1.04), run_time=0.6)
                self.wait(max(0.1, per - 1.15))

        # ---------------------------------------------- a11: not positive thinking
        with self.beat("a11") as b:
            self.play(*self.fade_all(), run_time=0.6)
            al = alex(pose="relaxed", mood="calm", size=2.8).move_to_feet([-3.2, -3.4, 0])
            cloud = VGroup(*[Circle(radius=r, fill_color=PANEL_HI, fill_opacity=1, stroke_width=0).move_to(p)
                             for r, p in ((0.7, [-1.6, 1.6, 0]), (0.85, [-0.6, 1.9, 0]), (0.7, [0.4, 1.6, 0]), (0.6, [-0.6, 1.1, 0]))])
            dots_ = VGroup(Circle(radius=0.14, fill_color=PANEL_HI, fill_opacity=1, stroke_width=0).move_to([-2.4, 0.6, 0]),
                           Circle(radius=0.09, fill_color=PANEL_HI, fill_opacity=1, stroke_width=0).move_to([-2.75, 0.25, 0]))
            think = body("Think rich!", 26, GOLD, weight=BOLD).move_to([-0.6, 1.6, 0])
            sparkles = VGroup(*[Star(4, outer_radius=0.12, inner_radius=0.04, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(p)
                                for p in ([0.6, 2.4, 0], [-1.9, 2.3, 0], [0.9, 1.1, 0])])
            self.play(FadeIn(al), FadeIn(dots_), FadeIn(cloud), Write(think), FadeIn(sparkles), run_time=1.2)
            bill = receipt("Rent", 1100, w=2.2).move_to([3.8, 0.6, 0])
            self.wait(0.6)
            self.play(stamp_in(bill))
            st = stamp("UNPAID", MONEY_OUT, 30).move_to(bill)
            self.play(stamp_in(st), al.to(mood="worried"), run_time=0.45)
            self.play(FadeOut(sparkles), think.animate.set_opacity(0.3), run_time=0.6)
            # the answer: act on the question
            jot = notebook_page(3.4, 2.0).move_to([3.8, -2.2, 0])
            ans = hand("ask  →  plan  →  act", 40, INK).move_to(jot[0]).shift(RIGHT * 0.25)
            self.wait(max(0.2, b.d - 7.0))
            self.play(FadeIn(jot, shift=UP * 0.3), run_time=0.5)
            self.play(Write(ans), al.to(mood="determined", pose="point_r"), run_time=1.2)
        self.show_key_line("WEALTH CREATION OFTEN STARTS WITH SOLVING PROBLEMS.", hold=2.2)
        self.clear_stage(0.5)
