"""Chapter 3: Where did money actually come from?"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

GROUND = -1.6


class Chapter03(DocScene):
    chapter_number = 3
    chapter_title = "WHERE DID MONEY ACTUALLY COME FROM?"

    def construct(self):
        self.chapter_intro()
        self.barter_story()
        self.credit_web()
        self.mesopotamia()
        self.timeline()

    # ------------------------------------------------------------------ helpers
    def thought(self, icon, anchor):
        dots = VGroup(*[Circle(radius=r, fill_color=WHITE, fill_opacity=1, stroke_width=0) for r in (0.06, 0.1)])
        dots[0].move_to(anchor + UP * 0.25 + RIGHT * 0.15)
        dots[1].move_to(anchor + UP * 0.5 + RIGHT * 0.3)
        cloud = Ellipse(width=1.3, height=0.95, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(anchor + UP * 1.1 + RIGHT * 0.5)
        icon.scale_to_fit_height(0.55).move_to(cloud)
        return VGroup(dots, cloud, icon)

    # ------------------------------------------------------------------ 3.1
    def barter_story(self):
        self.farmer = C.farmer(0.8)
        self.fisher = C.fisher(0.8)
        self.baker = C.baker(0.8)
        spots = [LEFT * 4.2 + DOWN * 1.0, RIGHT * 4.2 + DOWN * 1.0, UP * 1.2]
        goods = [P.wheat(0.7), P.fish(0.7), P.bread(0.55)]
        chars = [self.farmer, self.fisher, self.baker]
        for c, start in zip(chars, (LEFT * 9, RIGHT * 9, UP * 6)):
            c.move_to(start)

        with self.voiceover(text="Most textbooks tell the origin of money like this.") as tr:
            b = Beats(tr)
            self.add(*chars)
            self.play(self.farmer.walk_to(spots[0]), self.fisher.walk_to(spots[1]),
                      self.baker.animate.move_to(spots[2]), run_time=b(0.75))
        for c, g in zip(chars, goods):
            g.next_to(c.hand_r, RIGHT, buff=0.05)
        self.add(*goods)
        self.goods = goods

        wants = [P.fish(0.7), P.bread(0.55), P.wheat(0.7)]
        bubbles = [self.thought(w, c.head.get_center()) for w, c in zip(wants, chars)]
        with self.voiceover(text="A farmer has wheat and wants fish. The fisher has fish, but wants bread. "
                                 "The baker wants wheat, but has nothing the fisher needs.") as tr:
            b = Beats(tr)
            for bub in bubbles:
                self.play_sfx("pop", FadeIn(bub, scale=0.6), run_time=b(0.12))
            self.drift(tr)

        pairs = [(0, 1), (1, 2), (2, 0)]
        arrows = VGroup(*[Arrow(chars[i].get_center(), chars[j].get_center(), buff=1.0, color=RED, stroke_width=6)
                          for i, j in pairs])
        crosses = VGroup(*[Cross(scale_factor=0.25, stroke_color=RED, stroke_width=8).move_to(a.get_center()) for a in arrows])
        coin = P.coin(0.4).move_to(UP * 5)
        label = bold("THE BARTER STORY", size=H3, color=GOLD).to_edge(DOWN, buff=0.5)
        with self.voiceover(text="Nobody can trade. So, the story goes, people invented money to escape barter.") as tr:
            b = Beats(tr)
            for a, x in zip(arrows, crosses):
                self.play(GrowArrow(a), run_time=b(0.08))
                self.play_sfx("snap", FadeIn(x, scale=1.6), run_time=b(0.06))
            self.play(*[c.mood("worried") for c in chars], run_time=b(0.1))
            self.play_sfx("coin", coin.animate.move_to(DOWN * 0.3), FadeOut(crosses), run_time=b(0.12))
            self.play(arrows.animate.set_color(GREEN), *[c.mood("smile") for c in chars], FadeIn(label, shift=UP * 0.2),
                      run_time=b(0.15))
        stamp = bold("?", size=H1 + 20, color=RED).next_to(label, RIGHT, buff=0.3)
        self.play_sfx("stamp", FadeIn(stamp, scale=2.2), run_time=0.4)
        self.wait(0.6)
        self.play(FadeOut(VGroup(arrows, coin, label, stamp, *bubbles)), run_time=0.6)

    # ------------------------------------------------------------------ 3.2
    def credit_web(self):
        chars = [self.farmer, self.baker, self.fisher]
        houses = VGroup(*[P.house(1.8) for _ in range(4)]).arrange(RIGHT, buff=1.4).move_to([0, GROUND + 1.4, 0])
        street = Line([-7.5, GROUND - 0.85, 0], [7.5, GROUND - 0.85, 0], color=BG3, stroke_width=6)
        spots = [LEFT * 4.5, LEFT * 0.5, RIGHT * 3.5]

        with self.voiceover(text="It's a neat story. The trouble is that anthropologists have struggled to find a society "
                                 "that ran mainly on barter between neighbours.") as tr:
            b = Beats(tr)
            self.play(*[c.animate.move_to([s[0], GROUND, 0]) for c, s in zip(chars, spots)],
                      *[g.animate.next_to(c.hand_r, RIGHT, buff=0.05).shift(DOWN * 0) for g, c in
                        zip((self.goods[0], self.goods[2], self.goods[1]), chars)], run_time=b(0.25))
            self.goods = [g.next_to(c.hand_r, RIGHT, buff=0.05) for g, c in zip((self.goods[0], self.goods[2], self.goods[1]), chars)]
            self.play_sfx("whoosh", FadeIn(houses, shift=UP * 0.4, lag_ratio=0.2), Create(street), run_time=b(0.3))
            self.drift(tr)

        farmer, baker, fisher = chars
        wheat_, bread_, fish_ = self.goods

        def thread(a, b_):
            return ArcBetweenPoints(a.head.get_center() + UP * 0.5, b_.head.get_center() + UP * 0.5, angle=-0.9,
                                    color=GOLD, stroke_width=4)

        def owes(c):
            return P.price_tag("OWES", color=GOLD, size=22).next_to(c.head, UP, buff=1.25)

        t1, t2, t3 = thread(farmer, baker), thread(baker, fisher), ArcBetweenPoints(
            fisher.head.get_center() + UP * 0.5, farmer.head.get_center() + UP * 0.5, angle=0.5, color=GOLD, stroke_width=4)
        o1, o2, o3 = owes(baker), owes(fisher), owes(farmer)
        panel = VGroup(
            VGroup(bold("BARTER", size=BODY, color=WHITE), txt("strangers, borders", size=SMALL - 2, color=GREY)).arrange(DOWN, buff=0.12),
            VGroup(bold("CREDIT", size=BODY, color=GOLD), txt("neighbours, communities", size=SMALL - 2, color=GREY)).arrange(DOWN, buff=0.12),
        ).arrange(RIGHT, buff=1.4)
        boxes = VGroup(*[SurroundingRectangle(p, buff=0.25, corner_radius=0.12, color=c, stroke_width=2) for p, c in zip(panel, (GREY, GOLD))])
        side = VGroup(boxes, panel).to_edge(UP, buff=0.35)

        with self.voiceover(text="Barter certainly existed, especially between strangers and across borders. "
                                 "But inside communities, people more often relied on something else: obligations.") as tr:
            b = Beats(tr)
            self.play_sfx("swish", FadeIn(side[0][0]), FadeIn(side[1][0]), run_time=b(0.25))
            self.play_sfx("swish", FadeIn(side[0][1]), FadeIn(side[1][1]), run_time=b(0.25))
            self.drift(tr)

        with self.voiceover(text="You help me today, I help you later. Gifts, favours and debts, remembered and tracked.") as tr:
            b = Beats(tr)
            self.play(wheat_.animate.next_to(baker.hand_l, LEFT, buff=0.05), run_time=b(0.12))
            self.play_sfx("shimmer", Create(t1), FadeIn(o1, shift=DOWN * 0.2), run_time=b(0.15))
            self.play(bread_.animate.next_to(fisher.hand_l, LEFT, buff=0.05), run_time=b(0.12))
            self.play_sfx("pop", Create(t2), FadeIn(o2, shift=DOWN * 0.2), run_time=b(0.15))
            self.play(fish_.animate.next_to(farmer.hand_l, LEFT, buff=0.05), run_time=b(0.12))
            self.play_sfx("pop", Create(t3), FadeIn(o3, shift=DOWN * 0.2), run_time=b(0.15))
        self.web = VGroup(t1, t2, t3, o1, o2, o3)
        self.village = VGroup(houses, street, *chars, *self.goods, side)

    # ------------------------------------------------------------------ 3.3
    def mesopotamia(self):
        frame = self.camera.frame
        tablet = P.clay_tablet(2.2).move_to(ORIGIN)
        self.sfx("whoosh_rev")
        self.play(ReplacementTransform(self.web, tablet), FadeOut(self.village), run_time=1.2)

        zig = P.ziggurat(5.0).move_to([3.0, 0.6, 0]).set_opacity(0.9)
        stalls = VGroup(P.stall(2.2, CLAY), P.stall(2.2, ManimColor("#8E7DBE"))).arrange(RIGHT, buff=4.0).move_to([0, GROUND + 0.9, 0])
        ground = Rectangle(width=16, height=2.2, fill_color=ManimColor("#3A2F25"), fill_opacity=1, stroke_width=0).move_to([0, GROUND - 1.6, 0])
        farmer = C.farmer(0.8).move_to([-4.8, GROUND, 0])
        official = C.villager(ManimColor("#7B5EA7"), 2, 0.8).move_to([-1.6, GROUND, 0])
        scribe = C.scribe(0.8).move_to([2.6, GROUND, 0])
        frame.save_state()
        frame.scale(0.35).move_to(tablet)
        self.tablet = tablet

        with self.voiceover(text="In ancient Mesopotamia, more than five thousand years ago, temples and palaces kept careful records on clay tablets.") as tr:
            b = Beats(tr)
            self.add(ground, zig, stalls, farmer, official, scribe)
            self.bring_to_front(tablet)
            self.sfx("whoosh")
            self.play(frame.animate.scale(1 / 0.35).move_to(ORIGIN), tablet.animate.scale(0.45).move_to(scribe.get_center() + RIGHT * 1.0 + DOWN * 0.1),
                      run_time=b(0.5))
            era = bold("c. 3000 BCE", size=BODY, color=GOLD).to_corner(UL, buff=0.5)
            self.play(FadeIn(era, shift=DOWN * 0.2), run_time=b(0.15))
            self.drift(tr)

        plough = P.plough(0.9).next_to(official.hand_r, RIGHT, buff=0.0)
        new_row = VGroup(*[Triangle(fill_color=ManimColor("#6B3E1E"), fill_opacity=1, stroke_width=0).scale(0.04).move_to(
            tablet.get_center() + LEFT * 0.25 + RIGHT * i * 0.1 + DOWN * 0.42) for i in range(6)])
        with self.voiceover(text="Barley and silver served as units of account. A farmer could borrow seed or tools in spring "
                                 "and promise to repay after the harvest, and a scribe would press that promise into clay.") as tr:
            b = Beats(tr)
            self.play(FadeIn(plough), run_time=b(0.1))
            self.play(farmer.walk_to([-2.8, GROUND, 0]), run_time=b(0.2))
            self.play(plough.animate.next_to(farmer.hand_r, RIGHT, buff=0.0), run_time=b(0.15))
            self.play(scribe.raise_arm("r", 1.0), run_time=b(0.1))
            self.play(LaggedStart(*[FadeIn(w, scale=2) for w in new_row], lag_ratio=0.3), run_time=b(0.25))
            for _ in range(3):
                self.sfx("tick", gain=-16)
                self.wait(0.05)

        # Season clock: sprout to wheat
        clock = P.clock_face(0.7).move_to([0, 2.3, 0])
        sprout = P.plant(0.5).next_to(clock, LEFT, buff=0.3)
        ripe = P.wheat(0.6).next_to(clock, RIGHT, buff=0.3)
        sacks = VGroup(*[P.rice(0.55) for _ in range(3)]).arrange(RIGHT, buff=0.1).next_to(farmer, LEFT, buff=0.2).align_to(farmer, DOWN)
        strike = Line(new_row.get_left() + LEFT * 0.05, new_row.get_right() + RIGHT * 0.05, color=RED, stroke_width=5)
        shelf_items = VGroup(VGroup(P.rice(0.6), bold("BARLEY", size=20, color=SAND)).arrange(DOWN, buff=0.1),
                             VGroup(P.shekel_weight(0.6), bold("SHEKEL", size=20, color=STONE)).arrange(DOWN, buff=0.1)
                             ).arrange(RIGHT, buff=0.6).move_to([-4.2, 1.6, 0])
        with self.voiceover(text="Some of the earliest writing we have isn't poetry. It's accounting.") as tr:
            b = Beats(tr)
            self.play_sfx("whoosh", FadeIn(clock), FadeIn(sprout), run_time=b(0.12))
            self.play(Rotate(clock.minute, angle=-4 * TAU, about_point=clock.get_center()), FadeIn(ripe), run_time=b(0.25))
            self.play(FadeIn(sacks, shift=UP * 0.3), FadeOut(plough), run_time=b(0.15))
            self.play_sfx("stamp", Create(strike), run_time=b(0.12))
            self.play_sfx("pop", FadeIn(shelf_items, lag_ratio=0.3), run_time=b(0.2))
        self.wait(0.4)
        self.meso = VGroup(ground, zig, stalls, farmer, official, scribe, clock, sprout, ripe, sacks, shelf_items, era)
        self.tablet_group = VGroup(tablet, new_row, strike)

    # ------------------------------------------------------------------ 3.4
    def timeline(self):
        frame = self.camera.frame
        y = -0.6
        line = Line([-6.5, y, 0], [20.0, y, 0], color=GOLD, stroke_width=4)
        events = [
            (-5.0, "c. 3000 BCE", "Clay debt records", "Mesopotamia"),
            (2.0, "c. 1750 BCE", "Laws on loans and interest", "Hammurabi"),
            (9.0, "c. 630–600 BCE", "First stamped coins", "Lydia"),
        ]
        marks = VGroup()
        for x, date, what, where in events:
            dot = Dot([x, y, 0], radius=0.12, color=GOLD)
            d = bold(date, size=BODY, color=GOLD).next_to(dot, UP, buff=0.3)
            w = txt(what, size=SMALL, color=WHITE).next_to(dot, DOWN, buff=0.3)
            p = txt(where, size=SMALL - 4, color=GREY).next_to(w, DOWN, buff=0.1)
            marks.add(VGroup(dot, d, w, p))

        with self.voiceover(text="Coins came much later. Around the late seventh century BCE, in the kingdom of Lydia, "
                                 "in what is now Turkey, people began stamping lumps of electrum, a natural gold and silver alloy.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeOut(self.meso), self.tablet_group.animate.scale(0.5).move_to([-5.0, y + 1.6, 0]),
                      Create(line), run_time=b(0.15))
            self.play(FadeIn(marks[0], shift=DOWN * 0.3), run_time=b(0.1))
            self.play(frame.animate.move_to([3.5, 0, 0]), FadeIn(marks[1], shift=DOWN * 0.3), run_time=b(0.2))
            self.sfx("whoosh", gain=-16)
            self.play(frame.animate.move_to([9.0, 0, 0]), FadeIn(marks[2], shift=DOWN * 0.3), run_time=b(0.2))
            lcoin = P.lydian_coin(0.55).move_to([9.0, y + 1.9, 0])
            self.play_sfx("coin", FadeIn(lcoin, scale=0.4), run_time=b(0.08))
            self.play(Rotate(lcoin, angle=TAU, axis=UP), run_time=b(0.12))

        branch_pts = [(5.5, "China", "bronze tool-shaped money", 1.9), (12.5, "India", "punch-marked coins", 1.9)]
        branches = VGroup()
        for x, who, what, dy in branch_pts:
            start = np.array([x, y, 0])
            end = start + np.array([1.4, -dy, 0])
            br = Line(start, end, color=GOLD, stroke_width=2, stroke_opacity=0.7)
            lab = VGroup(bold(who, size=SMALL + 4, color=WHITE), txt(what, size=SMALL, color=GREY)).arrange(DOWN, buff=0.06)
            lab.next_to(end, DOWN, buff=0.12)
            branches.add(VGroup(br, lab))
        with self.voiceover(text="So money didn't arrive in one single invention. Different societies built it in different ways, "
                                 "over thousands of years.") as tr:
            b = Beats(tr)
            self.play(frame.animate.scale(1.35).move_to([6.5, -0.6, 0]), run_time=b(0.35))
            self.play_sfx("swish", LaggedStart(*[Create(br[0]) for br in branches], lag_ratio=0.4),
                      LaggedStart(*[FadeIn(br[1]) for br in branches], lag_ratio=0.4), run_time=b(0.35))
            self.drift(tr, 0.98)

        # The Lydian coin rolls off toward the next chapter's ruler
        self.sfx("whoosh")
        self.play(lcoin.animate.shift(RIGHT * 10).rotate(-3 * TAU), run_time=1.2)
        self.chapter_outro()
