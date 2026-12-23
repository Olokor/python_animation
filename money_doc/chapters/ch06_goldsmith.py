"""Chapter 6: The goldsmith and the banking revolution (17th-century London)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

GROUND = -1.9


class Chapter06(DocScene):
    chapter_number = 6
    chapter_title = "THE GOLDSMITH AND THE BANKING REVOLUTION"

    def construct(self):
        self.chapter_intro()
        self.london_street()
        self.shop_interior()
        self.the_vault()
        self.bank_of_england()

    # ------------------------------------------------------------------ 6.1
    def london_street(self):
        frame = self.camera.frame
        sky = Rectangle(width=40, height=10, fill_color=ManimColor("#1B2238"), fill_opacity=1, stroke_width=0).move_to(RIGHT * 6)
        back = VGroup(*[P.timber_house(1.8, 2.8).set_opacity(0.35) for _ in range(9)]).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        back.move_to([6, GROUND + 2.0, 0])
        front = VGroup(*[P.timber_house(2.4, 3.6) for _ in range(6)]).arrange(RIGHT, buff=1.0, aligned_edge=DOWN)
        front.move_to([6, GROUND + 1.85, 0])
        cobbles = VGroup(*[Ellipse(width=0.5, height=0.18, fill_color=ManimColor("#4A4E69"), fill_opacity=1, stroke_width=0)
                           .move_to([x, GROUND - 0.4 - (i % 3) * 0.35, 0]) for i, x in enumerate(np.arange(-8, 20, 0.55))])
        road = Rectangle(width=40, height=3, fill_color=ManimColor("#2B2D42"), fill_opacity=1, stroke_width=0).move_to([6, GROUND - 1.5, 0])
        shop = front[3]
        sign_t = bold("GOLDSMITH", size=SMALL, color=GOLD)
        sign = VGroup(RoundedRectangle(width=sign_t.width + 0.4, height=0.6, corner_radius=0.08, fill_color=BG, fill_opacity=1,
                                       stroke_color=GOLD, stroke_width=2), sign_t)
        sign.next_to(shop, UP, buff=-1.9).shift(RIGHT * 0.2)
        self.door = shop[0].get_bottom() + UP * 0.6
        street = VGroup(sky, back, road, cobbles, front, sign)

        with self.voiceover(text="London, the middle of the 1600s. The city is wealthy, crowded and nervous.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeIn(street), run_time=b(0.25))
            era = bold("LONDON · 1600s", size=BODY, color=GOLD).to_corner(UL, buff=0.5)
            self.play(FadeIn(era), run_time=b(0.1))
            # Two-speed parallax pan
            self.play(front.animate.shift(LEFT * 6), cobbles.animate.shift(LEFT * 6), sign.animate.shift(LEFT * 6),
                      back.animate.shift(LEFT * 3), run_time=b(0.6), rate_func=smooth)
        self.door = shop[0].get_bottom() + UP * 0.6

        inset_box = RoundedRectangle(width=6.4, height=3.4, corner_radius=0.2, fill_color=BG, fill_opacity=1,
                                     stroke_color=RED, stroke_width=2).move_to(UP * 0.9)
        crown = P.crown(0.9).move_to(inset_box.get_center() + LEFT * 2.2 + UP * 0.4)
        mint = VGroup(P.vault_door(0.7), bold("MINT", size=SMALL, color=WHITE)).arrange(DOWN, buff=0.15).move_to(inset_box.get_center() + UP * 0.1)
        bags = VGroup(*[P.gold_bag(0.5) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to(mint[0])
        year = bold("1640", size=H3, color=RED).move_to(inset_box.get_corner(UR) + LEFT * 0.7 + DOWN * 0.45)
        arrows = VGroup(*[Arrow(mint.get_right(), mint.get_right() + RIGHT * 1.6 + UP * y, color=RED, buff=0.1, stroke_width=4)
                          for y in (0.4, -0.2)])
        VGroup(inset_box, crown, mint, bags, year, arrows).set_z_index(5)
        with self.voiceover(text="In 1640, King Charles the First seized gold that merchants had stored for safekeeping in the Royal Mint. "
                                 "After that, merchants wanted somewhere else to keep their gold.") as tr:
            b = Beats(tr)
            self.play_sfx("swish", FadeIn(inset_box, scale=0.9), FadeIn(year), run_time=b(0.12))
            self.play(FadeIn(mint), FadeIn(bags), run_time=b(0.12))
            self.play_sfx("impact", FadeIn(crown, shift=DOWN * 0.5), run_time=b(0.12))
            self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3),
                      bags.animate.move_to(inset_box.get_center() + RIGHT * 2.2 + UP * 0.1).set_opacity(0.6), run_time=b(0.3))
            self.drift(tr)
        self.play(FadeOut(VGroup(inset_box, crown, mint, bags, year, arrows), scale=0.9), run_time=0.5)

        merchant = C.london_merchant(0.9).move_to([-8, GROUND, 0])
        bag = P.gold_bag(0.5)
        bag.add_updater(lambda m: m.next_to(merchant.hand_r, DOWN, buff=-0.05))
        with self.voiceover(text="They turned to goldsmiths, who already had strong vaults.") as tr:
            b = Beats(tr)
            self.add(merchant, bag)
            self.play(merchant.walk_to([sign.get_x() - 1.2, GROUND, 0]), run_time=b(0.6))
            self.play(Indicate(sign, color=WHITE), run_time=b(0.2))
        bag.clear_updaters()
        self.sfx("whoosh")
        self.play(frame.animate.scale(0.25).move_to(sign.get_center() + DOWN * 2.0), run_time=1.0)
        self.remove(*[m for m in self.mobjects if m is not frame])
        self.camera.frame.scale(4).move_to(ORIGIN)

    # ------------------------------------------------------------------ 6.2
    def shop_interior(self):
        wall = Rectangle(width=16, height=9, fill_color=ManimColor("#2A2230"), fill_opacity=1, stroke_width=0)
        floor = Rectangle(width=16, height=2.2, fill_color=ManimColor("#3E2B22"), fill_opacity=1, stroke_width=0).move_to(DOWN * 3.4)
        counter = RoundedRectangle(width=3.6, height=1.4, corner_radius=0.05, fill_color=WOOD, fill_opacity=1, stroke_width=0).move_to([-3.4, -1.6, 0])
        window = VGroup(Rectangle(width=2.4, height=1.6, fill_color=ManimColor("#1B2238"), fill_opacity=1, stroke_color=WOOD, stroke_width=6),
                        Line(UP * 0.8, DOWN * 0.8, color=WOOD, stroke_width=4), Line(LEFT * 1.2, RIGHT * 1.2, color=WOOD, stroke_width=4)
                        ).move_to([-3.4, 1.9, 0])
        self.vault = P.vault_grid(100, 10, 0.12, 0.07).move_to([3.4, 0.3, 0])
        smith = C.goldsmith(0.9).move_to([-4.6, -1.3, 0])
        merchant = C.london_merchant(0.9).move_to([-1.0, -1.9, 0])
        room = VGroup(wall, floor, window, counter)
        gold_count = ValueTracker(0)
        gcount = self.counter(gold_count, lambda v: f"GOLD IN VAULT: {int(v)}", self.vault.get_top() + UP * 0.45, size=BODY, color=GOLD)
        bag = P.gold_bag(0.6).next_to(merchant.hand_l, DOWN, buff=-0.05)

        with self.voiceover(text="The merchant hands over his gold. The goldsmith locks it in the vault and writes a receipt.") as tr:
            b = Beats(tr)
            self.play(FadeIn(room), FadeIn(self.vault[0]), FadeIn(smith), FadeIn(merchant), FadeIn(bag), run_time=b(0.15))
            self.add(gcount)
            self.play(bag.animate.move_to(counter.get_top() + UP * 0.3), run_time=b(0.1))
            self.sfx("coin")
            self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in self.vault.coins], lag_ratio=0.02),
                      gold_count.animate.set_value(100), FadeOut(bag), run_time=b(0.4))
            rec = P.receipt("CLAIM: 100 GOLD", width=1.8).move_to(counter.get_top() + UP * 0.5)
            self.play_sfx("paper", FadeIn(rec, shift=UP * 0.3), run_time=b(0.12))
        gcount.clear_updaters()

        buyer = C.villager(ManimColor("#6D597A"), 4, 0.9).move_to([1.2, -1.9, 0])
        with self.voiceover(text="Just like in China, the receipts start circulating. Paying with paper is easier than paying with gold.") as tr:
            b = Beats(tr)
            self.play(rec.animate.next_to(merchant.hand_r, UP, buff=0.05), run_time=b(0.15))
            self.play(FadeIn(buyer, shift=LEFT * 0.4), run_time=b(0.15))
            self.sfx("paper")
            self.play(rec.animate.next_to(buyer.hand_l, UP, buff=0.05), run_time=b(0.2))
            self.play(Indicate(self.vault, color=GOLD, scale_factor=1.02), run_time=b(0.2))

        sun = P.sun_icon(0.25).move_to([-3.4, 1.9, 0])
        bar_bg = Rectangle(width=3.0, height=0.25, fill_color=WHITE, fill_opacity=0.15, stroke_width=0).next_to(self.vault, DOWN, buff=0.45)
        bar = Rectangle(width=0.3, height=0.25, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(bar_bg, aligned_edge=LEFT)
        bar_lab = txt("typical daily withdrawals ≈ 10%", size=SMALL - 4, color=GREY).next_to(bar_bg, DOWN, buff=0.12)
        with self.voiceover(text="Now the goldsmith notices something. On a normal day, only a small share of depositors come back "
                                 "for their gold. Most of it just sits there.") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(merchant, buyer, rec)), FadeIn(sun), run_time=b(0.1))
            for day in range(3):
                picks = self.vault.coins[day * 7: day * 7 + 7]
                self.play(Rotate(sun, angle=PI, about_point=sun.get_center()), picks.animate.shift(LEFT * 0.6).set_opacity(0.2), run_time=b(0.1))
                self.play(picks.animate.shift(RIGHT * 0.6).set_opacity(1), run_time=b(0.07))
            self.play_sfx("swish", FadeIn(bar_bg), FadeIn(bar), FadeIn(bar_lab), run_time=b(0.12))
            self.play(smith.raise_arm("r", 1.4), run_time=b(0.1))

        borrower = C.villager(ManimColor("#386641"), 0, 0.9).move_to([-0.6, -1.9, 0])
        extra = VGroup(*[P.receipt("CLAIM: 100", width=1.2) for _ in range(2)])
        tags = VGroup(*[P.price_tag("+5%", color=RED, size=20, text_color=WHITE) for _ in range(2)])
        with self.voiceover(text="So he starts lending. Sometimes the gold itself, and increasingly, extra receipts. And he charges interest.") as tr:
            b = Beats(tr)
            self.play(FadeIn(borrower, shift=LEFT * 0.4), FadeOut(sun), run_time=b(0.15))
            for i, (r, t) in enumerate(zip(extra, tags)):
                r.move_to(counter.get_top() + UP * 0.4)
                self.play_sfx("paper", FadeIn(r, shift=UP * 0.2), run_time=b(0.1))
                self.play(r.animate.next_to(borrower.hand_l, UP, buff=0.05 + i * 0.75), run_time=b(0.1))
                t.next_to(r, RIGHT, buff=0.08)
                self.play_sfx("pop", FadeIn(t, scale=1.4), run_time=b(0.08))
            self.drift(tr)
        self.room, self.smith, self.borrower = room, smith, borrower
        self.extras = VGroup(extra, tags, bar_bg, bar, bar_lab, gcount)

    # ------------------------------------------------------------------ 6.3
    def the_vault(self):
        gold_col = VGroup(txt("GOLD", size=BODY, color=GREY), bold("100", size=H1, color=GOLD)).arrange(DOWN, buff=0.15)
        claims_v = ValueTracker(100)
        gold_col.move_to([-3.2, 1.6, 0])
        claim_lab = txt("CLAIMS", size=BODY, color=GREY).move_to([0.2, 2.3, 0])
        ccount = self.counter(claims_v, lambda v: f"{int(v)}", [0.2, 1.4, 0], size=H1, color=WHITE)
        dial = VGroup(Arc(radius=0.9, start_angle=PI, angle=-PI, color=GREY, stroke_width=10),
                      Arc(radius=0.9, start_angle=PI, angle=-PI / 3, color=GREEN, stroke_width=10),
                      Arc(radius=0.9, start_angle=2 * PI / 3, angle=-PI / 3, color=ORANGE, stroke_width=10),
                      Arc(radius=0.9, start_angle=PI / 3, angle=-PI / 3, color=RED, stroke_width=10))
        needle = Line(ORIGIN, LEFT * 0.75, color=WHITE, stroke_width=5)
        dial_g = VGroup(dial, needle).move_to([-1.5, -0.6, 0])
        pivot = dial.get_center() + DOWN * 0.45
        needle.put_start_and_end_on(pivot, pivot + LEFT * 0.75)
        receipts = VGroup()

        with self.voiceover(text="Let's count. One hundred gold coins in the vault. But now there are claims out there "
                                 "for two hundred, three hundred coins.") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.extras), FadeOut(self.borrower), FadeOut(self.room[2]),
                      self.smith.animate.shift(LEFT * 0.3), run_time=b(0.12))
            self.play_sfx("swish", FadeIn(gold_col), FadeIn(claim_lab), run_time=b(0.12))
            self.add(ccount)
            self.play(FadeIn(dial_g), run_time=b(0.1))
            for target, ang in ((200, -PI / 2), (300, -5 * PI / 6)):
                new = VGroup(*[P.receipt("CLAIM", width=0.8).rotate(np.random.uniform(-0.3, 0.3)) for _ in range(5)])
                new.arrange_in_grid(1, 5, buff=0.05).move_to([-1.0, -2.3 + len(receipts) * 0.08, 0])
                receipts.add(*new)
                self.sfx("tick")
                self.play(claims_v.animate.set_value(target), FadeIn(new, lag_ratio=0.2, shift=DOWN * 0.2),
                          Rotate(needle, angle=ang * (0.55 if target == 200 else 0.45), about_point=pivot), run_time=b(0.2))
        ccount.clear_updaters()

        crowd = VGroup(*[C.silhouette(0.6, GREY).move_to([-8.5 - i * 0.7, -2.2, 0]) for i in range(8)])
        run_txt = bold("RUN", size=H1, color=RED).move_to([-1.5, 3.1, 0])
        with self.voiceover(text="As long as everyone doesn't show up at once, it works. If they do, it's a run, and the goldsmith can't pay.") as tr:
            b = Beats(tr)
            self.play(Indicate(gold_col[1], color=GOLD), run_time=b(0.2))
            self.add(crowd)
            self.sfx("riser")
            self.play(crowd.animate.shift(RIGHT * 6.5), self.smith.mood("shock"), run_time=b(0.25))
            self.play_sfx("boom", FadeIn(run_txt, scale=1.5), run_time=b(0.1))
            self.play(LaggedStart(*[c.animate.move_to([-6 + (i % 10) * 0.25, -2.3, 0]).set_opacity(0) for i, c in
                                    enumerate(self.vault.coins)], lag_ratio=0.01), run_time=b(0.3))
        cap = txt("simplified illustration", size=SMALL, color=GREY).to_edge(DOWN, buff=0.3)
        with self.voiceover(text="To be clear, this is a simplified historical picture of what over-issuing claims looks like. "
                                 "Modern banks work differently, and we'll get to exactly how.") as tr:
            b = Beats(tr)
            self.play(FadeIn(cap), FadeOut(crowd), run_time=b(0.2))
            self.drift(tr)
        self.scene_bits = VGroup(gold_col, claim_lab, ccount, dial_g, receipts, run_txt, cap, self.smith, self.room[0], self.room[1], self.room[3])

    # ------------------------------------------------------------------ 6.4
    def bank_of_england(self):
        door = P.vault_door(1.2).move_to(self.vault.get_center())
        facade = P.bank_building(6.0, ManimColor("#C9C2B2")).move_to(UP * 0.2)
        year = bold("1694", size=H3, color=ManimColor("#4A4E69")).move_to(facade.roof.get_center() + DOWN * 0.15)
        tl = Line(LEFT * 6.5, RIGHT * 6.5, color=GOLD, stroke_width=3).move_to([0, TIMELINE_Y - 0.4, 0])
        marker = VGroup(Dot(radius=0.1, color=GOLD), bold("1694 · Bank of England", size=SMALL, color=GOLD)).arrange(DOWN, buff=0.12)
        marker[0].move_to(tl.get_center() + RIGHT * 1.5)
        marker[1].next_to(marker[0], DOWN, buff=0.12)
        self.play(FadeOut(self.scene_bits), FadeOut(self.vault.coins), Transform(self.vault[0], door), run_time=0.8)
        with self.voiceover(text="In 1694, the Bank of England was founded to lend money to a government at war. Its notes, "
                                 "and the system of central banking that grew around it, would shape money for the next three centuries.") as tr:
            b = Beats(tr)
            self.sfx("impact")
            self.play(ReplacementTransform(self.vault[0], facade.columns[2]), run_time=b(0.12))
            self.play(LaggedStart(*[Create(part) for part in (facade[0], *facade.columns, facade[2], facade.roof)], lag_ratio=0.12),
                      run_time=b(0.3))
            self.play(Write(year), run_time=b(0.1))
            self.play(Create(tl), FadeIn(marker[0], scale=2), FadeIn(marker[1]), run_time=b(0.15))
            note = P.banknote("£", width=0.9).move_to(facade.get_bottom() + UP * 0.6)
            self.add(note)
            self.drift(tr)
        self.sfx("whoosh")
        self.play(note.animate.scale(12).move_to(ORIGIN).set_opacity(0.0), run_time=1.0)
        self.remove(note)
        self.chapter_outro()
