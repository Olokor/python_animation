"""Chapter 5: The birth of paper money (Song dynasty China)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

GROUND = -1.7


class Chapter05(DocScene):
    chapter_number = 5
    chapter_title = "THE BIRTH OF PAPER MONEY"

    def construct(self):
        self.chapter_intro()
        self.heavy_iron()
        self.receipts()
        self.too_many_notes()
        self.to_london()

    # ------------------------------------------------------------------ 5.1
    def heavy_iron(self):
        sky = Rectangle(width=24, height=9, fill_color=ManimColor("#2A1F3D"), fill_opacity=1, stroke_width=0)
        far = VGroup(*[P.song_building(2.4).set_opacity(0.35) for _ in range(5)]).arrange(RIGHT, buff=0.6).move_to([0, 1.2, 0])
        near = VGroup(*[P.song_building(3.0) for _ in range(3)]).arrange(RIGHT, buff=2.2).move_to([0, GROUND + 1.25, 0])
        ground = Rectangle(width=24, height=3, fill_color=ManimColor("#3A2E2A"), fill_opacity=1, stroke_width=0).move_to([0, GROUND - 1.5, 0])
        street = VGroup(sky, far, near, ground)
        era = bold("c. 1000s CE · Sichuan, Song China", size=BODY, color=GOLD).to_edge(UP, buff=0.4)

        with self.voiceover(text="China, the early eleventh century, during the Song dynasty.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeIn(sky), FadeIn(far, shift=RIGHT * 0.5), FadeIn(near, shift=RIGHT * 1.0), FadeIn(ground), run_time=b(0.4))
            self.play(FadeIn(era, shift=DOWN * 0.2), far.animate.shift(LEFT * 0.4), near.animate.shift(LEFT * 0.9), run_time=b(0.5))

        merchant = C.song_merchant(0.9).move_to([-8, GROUND, 0])
        pole = Line(LEFT * 1.3, RIGHT * 1.3, color=WOOD, stroke_width=7)
        strings = VGroup(P.coin_string(8), P.coin_string(8)).arrange(RIGHT, buff=2.2)
        load = VGroup(pole, strings)
        strings[0].next_to(pole.get_start(), DOWN, buff=0)
        strings[1].next_to(pole.get_end(), DOWN, buff=0)
        load.move_to(merchant.head.get_center() + DOWN * 0.45)
        sweat = VGroup(*[Ellipse(width=0.07, height=0.12, fill_color=ManimColor("#9ED8F5"), fill_opacity=1, stroke_width=0) for _ in range(2)])

        with self.voiceover(text="In Sichuan, the local coins were made of iron. Iron is cheap, so you needed a lot of it.") as tr:
            b = Beats(tr)
            self.add(merchant, load)
            load.add_updater(lambda m: m.move_to(merchant.head.get_center() + DOWN * 0.45 + DOWN * 0.08))
            self.play(merchant.walk_to([-2.5, GROUND, 0], steps=10), run_time=b(0.6))
            load.clear_updaters()
            self.play(merchant.mood("worried"), load.animate.shift(DOWN * 0.08), run_time=b(0.1))
            sweat.arrange(RIGHT, buff=0.3).next_to(merchant.head, UR, buff=0.0)
            self.play(FadeIn(sweat, shift=DOWN * 0.2), run_time=b(0.15))

        scale = P.balance_scale(3.0).move_to([3.4, 0.0, 0])
        silk = P.silk_bolt(0.7)
        pile = VGroup()
        count = ValueTracker(0)
        ctext = self.counter(count, lambda v: f"≈ {int(v):,} coins", [3.4, 2.4, 0], size=BODY, color=WHITE)
        with self.voiceover(text="Buying a bolt of silk could mean hauling kilograms of coins across town.") as tr:
            b = Beats(tr)
            self.play_sfx("swish", FadeIn(scale, shift=UP * 0.3), run_time=b(0.15))
            left_pan = scale.pans[0][1]
            right_pan = scale.pans[1][1]
            silk.next_to(left_pan, UP, buff=-0.15)
            self.play(FadeIn(silk, shift=DOWN * 0.3), run_time=b(0.1))
            self.add(ctext)
            tilt = scale.beam.copy()
            for i in range(6):
                c = P.iron_coin(0.13).move_to(right_pan.get_top() + UP * (0.05 + i * 0.1))
                pile.add(c)
                self.sfx("coin", gain=-22)
                self.play(FadeIn(c, shift=DOWN * 0.3), count.animate.set_value((i + 1) * 300), run_time=b(0.08))
            self.play(Indicate(ctext, color=GOLD), run_time=b(0.1))
        ctext.clear_updaters()
        self.street = street
        self.era = era
        self.merchant, self.load, self.sweat = merchant, load, sweat
        self.scale_group = VGroup(scale, silk, pile, ctext)

    # ------------------------------------------------------------------ 5.2
    def receipts(self):
        merchant = self.merchant
        shop = P.song_building(3.4).move_to([2.6, GROUND + 1.3, 0])
        sign = VGroup(RoundedRectangle(width=1.0, height=0.6, corner_radius=0.08, fill_color=PAPER, fill_opacity=1, stroke_width=0),
                      P.receipt("", width=0.6)).move_to(shop.get_top() + DOWN * 0.9)
        chest = RoundedRectangle(width=1.4, height=0.9, corner_radius=0.08, fill_color=WOOD, fill_opacity=1, stroke_color=GOLD_DK,
                                 stroke_width=3).move_to([2.6, GROUND - 0.3, 0])
        rec = P.receipt("10,000 COINS", width=1.4)
        rec.move_to(chest.get_top() + UP * 0.6).set_opacity(0)

        with self.voiceover(text="So merchants found a shortcut. Leave your coins with a trusted deposit house, take a paper receipt instead.") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.scale_group), FadeOut(self.sweat), FadeIn(shop), FadeIn(sign), run_time=b(0.2))
            self.play(FadeIn(chest, shift=UP * 0.2), run_time=b(0.1))
            self.sfx("coin")
            self.play(self.load.animate.scale(0.2).move_to(chest).set_opacity(0), merchant.mood("smile"), run_time=b(0.25))
            self.play_sfx("paper", rec.animate.set_opacity(1).next_to(merchant.hand_r, UP, buff=0.05), run_time=b(0.2))

        traders = VGroup(*[C.villager(col, i + 1, 0.8) for i, col in enumerate((TEAL, ORANGE, ManimColor("#7B5EA7"), LEAF))])
        traders.arrange(RIGHT, buff=1.0).move_to([0, GROUND, 0])
        goods = [P.silk_bolt(0.5), P.rice_basket(0.5), P.fish(0.5), P.bread(0.45)]
        with self.voiceover(text="Then something clever happened. People began paying each other with the receipts themselves. "
                                 "Why fetch the iron when everyone accepts the paper?") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(shop, sign)), chest.animate.scale(0.6).to_corner(DR, buff=0.6),
                      merchant.animate.move_to(traders[0].get_center() + LEFT * 2.2), FadeOut(self.era), run_time=b(0.15))
            self.play(rec.animate.next_to(merchant.hand_r, UP, buff=0.05), LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in traders],
                                                                                          lag_ratio=0.15), run_time=b(0.15))
            holders = [merchant, *traders]
            for i in range(4):
                g = goods[i].next_to(holders[i + 1].hand_l, LEFT, buff=0.05)
                self.play(FadeIn(g), run_time=b(0.03))
                self.sfx("paper")
                self.play(rec.animate.next_to(holders[i + 1].hand_r, UP, buff=0.05),
                          g.animate.next_to(holders[i].hand_r, DOWN, buff=0.05), run_time=b(0.1))
            self.play(Indicate(chest, color=GOLD), run_time=b(0.08))
        self.goods_held = VGroup(*goods)
        self.people = VGroup(merchant, traders)

        note = VGroup(RoundedRectangle(width=2.2, height=3.4, corner_radius=0.08, fill_color=PAPER, fill_opacity=1,
                                       stroke_color=ManimColor("#3B2F2F"), stroke_width=3),
                      bold("JIAOZI", size=BODY, color=ManimColor("#3B2F2F")),
                      bold("1024", size=SMALL, color=ManimColor("#3B2F2F")),
                      *[Line(LEFT * 0.7, RIGHT * 0.7, color=GREY, stroke_width=2) for _ in range(3)])
        note[1].move_to(note[0].get_top() + DOWN * 0.5)
        note[2].next_to(note[1], DOWN, buff=0.15)
        for i, ln in enumerate(note[3:]):
            ln.move_to(note[0].get_center() + DOWN * (0.1 + i * 0.3))
        note.move_to(LEFT * 2.5 + UP * 0.2)
        seal = Square(side_length=0.8, fill_color=RED, fill_opacity=0.9, stroke_width=0).move_to(note[0].get_bottom() + UP * 0.6)
        seal_start = seal.copy().scale(3).shift(UP * 3).set_opacity(0)
        perks = VGroup(*[VGroup(icon, bold(word, size=BODY, color=GOLD)).arrange(RIGHT, buff=0.3)
                         for icon, word in ((P.receipt("", width=0.7), "LIGHT"), (P.sun_icon(0.18), "FAST"),
                                            (P.basket(0.7), "PORTABLE"))]).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        perks.move_to(RIGHT * 3.0 + UP * 0.2)
        with self.voiceover(text="By 1024, the Song government had taken over issuing these notes, called jiaozi. "
                                 "It was one of the first government-issued paper currencies in the world.") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.people), FadeOut(self.goods_held), ReplacementTransform(rec, note), FadeOut(chest), run_time=b(0.25))
            self.add(seal_start)
            self.play(Transform(seal_start, seal), run_time=b(0.1), rate_func=rush_into)
            self.sfx("stamp")
            self.play(note.animate(rate_func=there_and_back).scale(0.95), run_time=b(0.08))
            for p in perks:
                self.play_sfx("pop", FadeIn(p, shift=LEFT * 0.3), run_time=b(0.1))
            self.drift(tr)
        self.jiaozi = VGroup(note, seal_start)
        self.perks = perks

    # ------------------------------------------------------------------ 5.3
    def too_many_notes(self):
        shelf = Line(LEFT * 5.2, RIGHT * 5.2, color=WOOD, stroke_width=8).move_to(DOWN * 1.6)
        baskets = VGroup(*[P.rice_basket(0.75) for _ in range(10)]).arrange(RIGHT, buff=0.22).next_to(shelf, UP, buff=0.02)

        def note_stack(n):
            notes = VGroup(*[RoundedRectangle(width=0.55, height=0.3, corner_radius=0.03, fill_color=PAPER, fill_opacity=1,
                                              stroke_color=ManimColor("#3B2F2F"), stroke_width=1.5) for _ in range(n)])
            notes.arrange_in_grid(rows=max(1, n // 10), cols=10, buff=0.06)
            return notes.next_to(baskets, UP, buff=0.5)

        stack = note_stack(10)
        price = P.price_tag("1 note / basket", color=GOLD, size=BODY).to_corner(UR, buff=0.5)
        n_val = ValueTracker(10)
        ncount = self.counter(n_val, lambda v: f"NOTES: {int(v)}", [-4.7, 3.3, 0], size=BODY, color=WHITE)
        goods_lab = bold("GOODS: 10", size=BODY, color=WHITE).move_to([-4.7, 2.75, 0])
        with self.voiceover(text="But paper has a temptation that iron doesn't. It's easy to make more.") as tr:
            b = Beats(tr)
            self.dim = Rectangle(width=30, height=20, fill_color=BG, fill_opacity=0, stroke_width=0)
            self.add(self.dim)
            self.bring_to_front(self.jiaozi)
            self.play(FadeOut(self.perks), self.dim.animate.set_fill(opacity=0.88),
                      self.jiaozi.animate.scale(0.5).move_to([-4.7, 1.0, 0]), run_time=b(0.3))
            self.play_sfx("swish", FadeOut(self.jiaozi), run_time=b(0.15))
            self.drift(tr)

        with self.voiceover(text="Picture a market with a fixed amount of goods. Ten baskets of rice. If the amount of money "
                                 "chasing those baskets doubles, and nothing else changes, sellers can raise prices.") as tr:
            b = Beats(tr)
            self.play(Create(shelf), LaggedStart(*[FadeIn(bk, shift=DOWN * 0.3) for bk in baskets], lag_ratio=0.08), run_time=b(0.2))
            self.add(ncount)
            self.play_sfx("paper", FadeIn(stack, lag_ratio=0.05), FadeIn(goods_lab), FadeIn(price), run_time=b(0.15))
            for n, tag_txt in ((20, "2 notes / basket"), (40, "4 notes / basket")):
                new = note_stack(n)
                new_price = P.price_tag(tag_txt, color=RED, size=BODY, text_color=WHITE).move_to(price, aligned_edge=RIGHT)
                self.sfx("tick")
                self.play(ReplacementTransform(stack, new), n_val.animate.set_value(n), run_time=b(0.12))
                self.play(Indicate(baskets, color=WHITE, scale_factor=1.04), Transform(price, new_price), run_time=b(0.12))
                stack = new
        ncount.clear_updaters()

        inset = VGroup(
            VGroup(bold("1100s–1200s", size=SMALL, color=GOLD), txt("Southern Song wartime issuance", size=SMALL - 2)).arrange(RIGHT, buff=0.3),
            VGroup(bold("1300s", size=SMALL, color=GOLD), txt("Yuan and early Ming paper inflation", size=SMALL - 2)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        frame_box = SurroundingRectangle(inset, buff=0.3, corner_radius=0.15, color=GREY, fill_color=BG, fill_opacity=0.95, stroke_width=2)
        inset_g = VGroup(frame_box, inset).move_to(DOWN * 2.9)
        with self.voiceover(text="Over the following centuries, Chinese governments did exactly that during wars and crises. "
                                 "Notes were printed faster than the economy grew, and their value collapsed.") as tr:
            b = Beats(tr)
            self.play_sfx("swish", FadeIn(inset_g, shift=UP * 0.3), run_time=b(0.2))
            self.play(stack.animate.set_opacity(0.3), price.animate.scale(1.15), run_time=b(0.3))
            self.drift(tr)

        chain = VGroup()
        for t, c in (("MONEY GROWS", GOLD), ("GOODS DON'T", WHITE), ("PRICES RISE", RED)):
            label = bold(t, size=BODY, color=c)
            box = RoundedRectangle(width=label.width + 0.7, height=0.9, corner_radius=0.15, fill_color=BG2, fill_opacity=1,
                                   stroke_color=c, stroke_width=3)
            chain.add(VGroup(box, label.move_to(box)))
        chain.arrange(RIGHT, buff=0.7)
        links = VGroup(*[Arrow(chain[i].get_right(), chain[i + 1].get_left(), buff=0.08, color=GREY, stroke_width=4,
                               max_tip_length_to_length_ratio=0.35) for i in range(2)])
        qual = txt("when output can't keep up", size=SMALL, color=GREY)
        diagram = VGroup(chain, links, qual)
        qual.next_to(chain, DOWN, buff=0.3)
        diagram.move_to(ORIGIN)
        with self.voiceover(text="The lesson isn't that paper money is doomed. It's that money only works while people trust "
                                 "that it won't be issued without limit.") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(shelf, baskets, stack, price, goods_lab, ncount, inset_g)), run_time=b(0.15))
            for i, box in enumerate(chain):
                self.play_sfx("pop", FadeIn(box, shift=UP * 0.2), run_time=b(0.08))
                if i < 2:
                    self.play(GrowArrow(links[i]), run_time=b(0.05))
            self.play(FadeIn(qual), run_time=b(0.1))
            self.drift(tr)
        self.diagram = diagram

    # ------------------------------------------------------------------ transition
    def to_london(self):
        note = RoundedRectangle(width=0.7, height=0.4, corner_radius=0.04, fill_color=PAPER, fill_opacity=1,
                                stroke_color=ManimColor("#3B2F2F"), stroke_width=2)
        wmap = P.world_map(1.0).move_to(UP * 0.2)
        china = P.map_point(wmap, (3.6, 1.4))
        london = P.map_point(wmap, (-0.6, 2.2))
        note.move_to(china)
        path = ArcBetweenPoints(china, london, angle=-0.6)
        self.play(FadeOut(self.diagram), FadeOut(self.street), FadeOut(self.dim), FadeIn(wmap), run_time=0.8)
        self.add(note)
        self.sfx("whoosh")
        base = note.copy()
        self.play(UpdateFromAlphaFunc(note, lambda m, a: m.become(base.copy().rotate(2 * TAU * a)
                                                                  .move_to(path.point_from_proportion(a)))),
                  run_time=1.6, rate_func=smooth)
        self.play(self.camera.frame.animate.scale(0.4).move_to(london), run_time=0.9)
        self.chapter_outro()
