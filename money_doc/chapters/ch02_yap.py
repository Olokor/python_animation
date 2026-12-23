"""Chapter 2: The island where stones are money (Yap)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

SEA_Y = -2.3   # the old timeline becomes the waterline


class Chapter02(DocScene):
    chapter_number = 2
    chapter_title = "THE ISLAND WHERE STONES ARE MONEY"

    def construct(self):
        line = self.chapter_intro(keep_line=True)
        self.arrival(line)
        self.rai_stones()
        self.transaction()
        self.sunken_stone()
        self.morph_out()

    # ------------------------------------------------------------------ waves
    def start_waves(self):
        self.phase = ValueTracker(0)
        self.waves = VGroup()
        for i, (amp, col, dy) in enumerate(((0.09, SEA, 0.0), (0.07, TEAL, -0.35), (0.06, SEA, -0.7))):
            w = P.wave_line(16, amp, 2.2 + i * 0.4, 0, col, 4 - i)
            w.shift(UP * (SEA_Y + dy))

            def upd(m, i=i, amp=amp, col=col, dy=dy):
                m.become(P.wave_line(16, amp, 2.2 + i * 0.4, self.phase.get_value() * (1 + i * 0.3), col, 4 - i)
                         .shift(UP * (SEA_Y + dy)))
            w.add_updater(upd)
            self.waves.add(w)
        self.waves.add_updater(lambda m, dt: self.phase.increment_value(dt * 1.6))
        return self.waves

    # ------------------------------------------------------------------ 2.1
    def arrival(self, line):
        frame = self.camera.frame
        wmap = P.world_map(1.0).move_to(UP * 0.3)
        yap = P.map_point(wmap, (5.8, 0.3))
        yap_dot = Dot(yap, radius=0.07, color=GOLD)
        yap_lab = bold("YAP", size=20, color=GOLD).next_to(yap_dot, RIGHT, buff=0.08)

        with self.voiceover(text="In the western Pacific, in what is today the Federated States of Micronesia, "
                                 "there's a small group of islands called Yap.") as tr:
            b = Beats(tr)
            self.play(line.animate.set_opacity(0.3), FadeIn(wmap, lag_ratio=0.1), run_time=b(0.3))
            self.sfx("whoosh")
            self.play(frame.animate.scale(0.45).move_to(yap), run_time=b(0.4))
            self.play_sfx("pop", FadeIn(yap_dot, scale=3), FadeIn(yap_lab), run_time=b(0.15))

        # Build the island while the camera pulls back
        sky = Rectangle(width=16, height=6, fill_color=ManimColor("#13284A"), fill_opacity=1, stroke_width=0).move_to(UP * 1.0)
        sea = Rectangle(width=16, height=3, fill_color=SEA_DK, fill_opacity=1, stroke_width=0).move_to(DOWN * 3.8)
        far_hill = P.hill(12, 2.4, BG3).move_to([1.5, SEA_Y + 1.15, 0])
        near_hill = P.hill(9, 1.4, ManimColor("#1E5A3C")).move_to([-1.5, SEA_Y + 0.65, 0])
        sand = P.hill(14, 0.4, SAND).move_to([0, SEA_Y + 0.15, 0])
        palms = VGroup(P.palm_tree(2.6).move_to([-5.2, SEA_Y + 1.6, 0]), P.palm_tree(2.2).move_to([5.6, SEA_Y + 1.4, 0]))
        house = P.hut(1.8).move_to([-2.4, SEA_Y + 0.9, 0])
        self.island = VGroup(sky, far_hill, near_hill, sea, sand, palms, house)

        with self.voiceover(text="For centuries, the people of Yap used one of the strangest forms of money ever recorded.") as tr:
            b = Beats(tr)
            self.sfx("whoosh_rev")
            self.play(FadeOut(VGroup(wmap, yap_dot, yap_lab)), FadeOut(line), Restore(frame),
                      FadeIn(sky), FadeIn(sea), run_time=b(0.35))
            self.play(LaggedStart(FadeIn(far_hill, shift=UP * 0.5), FadeIn(near_hill, shift=UP * 0.4),
                                  FadeIn(sand), FadeIn(palms, shift=UP * 0.3), FadeIn(house, shift=UP * 0.3),
                                  lag_ratio=0.25), run_time=b(0.4))
            self.add(self.start_waves())
            self.drift(tr, 0.99)

        self.stone = P.rai_stone(1.15).move_to([0.9, SEA_Y + 1.3, 0])
        self.stone.save_state()
        start = self.stone.copy().shift(DOWN * 2.5).set_opacity(0)
        dust = VGroup(*[Dot(self.stone.get_bottom() + RIGHT * x, radius=0.06, color=SAND) for x in np.linspace(-1, 1, 9)])
        with self.voiceover(text="Stone.") as tr:
            self.add(self.stone)
            self.stone.become(start)
            self.play(Restore(self.stone), run_time=1.0, rate_func=rush_from)
            self.sfx("impact")
            self.play(LaggedStart(*[d.animate.shift(UP * 0.3 + RIGHT * (d.get_x() - self.stone.get_x()) * 0.6).set_opacity(0)
                                    for d in dust], lag_ratio=0.03), run_time=0.7)
        self.remove(dust)
        self.wait(0.6)

    # ------------------------------------------------------------------ 2.2
    def rai_stones(self):
        frame = self.camera.frame
        label = bold("RAI", size=H2, color=STONE).next_to(self.stone, UP, buff=0.3)
        with self.voiceover(text="These are called rai. Large discs of limestone with a hole in the middle.") as tr:
            b = Beats(tr)
            self.play(frame.animate.scale(0.75).move_to(self.stone.get_center() + UP * 0.4), run_time=b(0.4))
            self.play_sfx("swish", Write(label), Circumscribe(self.stone, Circle, color=GOLD), run_time=b(0.4))

        # Inset map: Palau to Yap
        panel = RoundedRectangle(width=5.6, height=3.2, corner_radius=0.2, fill_color=BG, fill_opacity=0.95,
                                 stroke_color=GOLD, stroke_width=2)
        palau = Dot(radius=0.09, color=WHITE).move_to(panel.get_center() + LEFT * 1.8 + DOWN * 0.8)
        yap = Dot(radius=0.09, color=GOLD).move_to(panel.get_center() + RIGHT * 1.6 + UP * 0.8)
        lp = bold("PALAU", size=SMALL - 4).next_to(palau, DOWN, buff=0.12)
        ly = bold("YAP", size=SMALL - 4, color=GOLD).next_to(yap, UP, buff=0.12)
        route = DashedLine(palau.get_center(), yap.get_center(), color=GOLD, dash_length=0.12)
        dist = bold("~400 km", size=SMALL - 2, color=WHITE).next_to(route.get_center(), DR, buff=0.1)
        boat = P.canoe(0.8).move_to(palau)
        inset = VGroup(panel, palau, yap, lp, ly)
        with self.voiceover(text="The limestone didn't even come from Yap. It was quarried on Palau, hundreds of kilometres away, "
                                 "and carried back by canoe and raft.") as tr:
            b = Beats(tr)
            self.play(Restore(frame), FadeOut(label), run_time=b(0.15))
            inset_all = VGroup(inset, route, dist, boat).scale(0.9).move_to(LEFT * 3.6 + UP * 1.8)
            self.play_sfx("swish", FadeIn(inset, shift=DOWN * 0.3), run_time=b(0.15))
            self.play(Create(route), FadeIn(boat), run_time=b(0.15))
            self.sfx("splash", gain=-18)
            self.play(MoveAlongPath(boat, Line(palau.get_center(), yap.get_center())), FadeIn(dist), run_time=b(0.4))

        # Scale comparison: a row of stones and Tama for scale
        sizes = (0.25, 0.45, 0.75)
        row = VGroup(*[P.rai_stone(r) for r in sizes]).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
        row.next_to(self.stone, LEFT, buff=0.5, aligned_edge=DOWN)
        self.tama = C.tama(0.85)
        self.tama.move_to([self.stone.get_right()[0] + 2.4, SEA_Y + 0.75, 0])
        bar = Line(self.stone.get_bottom() + RIGHT * 1.45, self.stone.get_top() + RIGHT * 1.45, color=GOLD, stroke_width=3)
        bar_lab = bold("3.6 m", size=SMALL, color=GOLD).next_to(bar, RIGHT, buff=0.1)
        tonnes = ValueTracker(0)
        tcount = self.counter(tonnes, lambda v: f"~{v:.0f} TONNES", self.stone.get_top() + UP * 0.55, size=H3, color=WHITE)
        with self.voiceover(text="Some stones were small enough to carry. The largest are more than three metres across "
                                 "and weigh several tonnes.") as tr:
            b = Beats(tr)
            self.play(FadeOut(VGroup(inset_all)), run_time=b(0.1))
            self.play(FadeOut(self.island[6]), run_time=b(0.05))  # clear the hut for the size comparison
            self.play_sfx("pop", LaggedStart(*[FadeIn(s, shift=UP * 0.3) for s in row], lag_ratio=0.3), run_time=b(0.2))
            self.add(self.tama)
            self.tama.shift(RIGHT * 3)
            self.play(self.tama.walk_to([self.stone.get_right()[0] + 2.4, SEA_Y + 0.75, 0]), run_time=b(0.25))
            self.add(tcount)
            self.sfx("tick")
            self.play(Create(bar), FadeIn(bar_lab), tonnes.animate.set_value(4), run_time=b(0.3))
        tcount.clear_updaters()
        self.play(FadeOut(VGroup(row, bar, bar_lab, tcount)), FadeIn(self.island[6]), run_time=0.6)

    # ------------------------------------------------------------------ 2.3
    def transaction(self):
        stone, tama = self.stone, self.tama
        leto = C.leto(0.85).move_to([7.8, SEA_Y + 0.75, 0])
        boat = P.canoe(1.6).move_to([5.6, SEA_Y + 0.15, 0])
        self.add(leto)
        with self.voiceover(text="Here's the strange part. When a large stone changed hands, nobody moved it.") as tr:
            b = Beats(tr)
            self.play(tama.walk_to([-1.6, SEA_Y + 0.75, 0]), run_time=b(0.35))
            self.play(leto.walk_to([4.0, SEA_Y + 0.75, 0]), FadeIn(boat, shift=LEFT), run_time=b(0.35))
            self.play(Indicate(stone, color=WHITE, scale_factor=1.03), run_time=b(0.2))

        def bubble(icon, at, flip=False):
            bub = RoundedRectangle(width=1.4, height=1.0, corner_radius=0.3, fill_color=WHITE, fill_opacity=1, stroke_width=0)
            tail = Triangle(fill_color=WHITE, fill_opacity=1, stroke_width=0).scale(0.15).rotate(PI).next_to(bub, DOWN, buff=-0.05)
            tail.shift(RIGHT * (0.3 if flip else -0.3))
            icon.scale_to_fit_width(0.9).move_to(bub)
            return VGroup(bub, tail, icon).move_to(at)

        b_leto = bubble(P.canoe(1), leto.head.get_center() + UP * 1.1 + LEFT * 0.4, flip=True)
        b_tama = bubble(P.rai_stone(0.4), tama.head.get_center() + UP * 1.1 + RIGHT * 0.4)
        witnesses = VGroup(*[C.villager(c, i, 0.5) for i, c in enumerate((ORANGE, TEAL, RED))]).arrange(RIGHT, buff=0.4)
        witnesses.move_to([-4.6, SEA_Y + 1.6, 0])
        ring = Circle(radius=0.55, color=TEAL, stroke_width=8).move_to(stone.get_top() + UP * 0.7)
        ring_glow = Circle(radius=0.55, color=TEAL, stroke_width=20, stroke_opacity=0.25).move_to(ring)
        owner = VGroup(ring_glow, ring)
        with self.voiceover(text="The two parties agreed, the community witnessed it, and everyone simply knew: "
                                 "this stone now belongs to someone else.") as tr:
            b = Beats(tr)
            self.play_sfx("pop", FadeIn(owner, scale=0.5), run_time=b(0.1))
            self.play_sfx("pop", FadeIn(b_leto, scale=0.6), run_time=b(0.1))
            self.play_sfx("pop", FadeIn(b_tama, scale=0.6), run_time=b(0.1))
            self.play(tama.nod(), leto.nod(), run_time=b(0.15))
            self.play(FadeOut(b_leto), FadeOut(b_tama), LaggedStart(*[FadeIn(w, shift=UP * 0.3) for w in witnesses], lag_ratio=0.2),
                      run_time=b(0.2))
            self.play(*[w.nod() for w in witnesses], run_time=b(0.15))

        arc = ArcBetweenPoints(ring.get_center(), leto.head.get_center() + UP * 1.0, angle=-1.2)
        with self.voiceover(text="The stone stayed exactly where it was. Only the ownership moved.") as tr:
            b = Beats(tr)
            self.sfx("shimmer")
            self.play(MoveAlongPath(owner, arc), owner.animate.set_color(ORANGE), run_time=b(0.35))
            self.play(owner.animate.move_to(stone.get_top() + UP * 0.7), run_time=b(0.15))
            self.play(stone.animate(rate_func=there_and_back).scale(1.04), run_time=b(0.15))
            self.play(boat.animate.move_to([-3.4, SEA_Y + 0.15, 0]), tama.mood("smile"), leto.mood("smile"), run_time=b(0.25))
        self.cast = VGroup(tama, leto, witnesses, boat, owner)

    # ------------------------------------------------------------------ 2.4
    def sunken_stone(self):
        frame = self.camera.frame
        night = Rectangle(width=30, height=20, fill_color=ManimColor("#050A14"), fill_opacity=0, stroke_width=0)
        raft = P.raft(2.6).move_to([0, SEA_Y + 0.1, 0])
        big = P.rai_stone(0.8).next_to(raft, UP, buff=0)
        boat = VGroup(raft, big)
        crew = VGroup(C.villager(TEAL, 3, 0.45), C.villager(ORANGE, 0, 0.45)).arrange(RIGHT, buff=2.4).next_to(raft, UP, buff=0)
        with self.voiceover(text="There's a famous story from Yap, recorded by the American anthropologist William Furness in 1910.") as tr:
            b = Beats(tr)
            land = VGroup(*self.island[1:3], *self.island[4:])
            self.play(FadeOut(VGroup(self.cast, self.stone)), FadeOut(land), run_time=b(0.3))
            self.add(night)
            self.play(night.animate.set_fill(opacity=0.55), FadeIn(boat, shift=LEFT * 2), FadeIn(crew, shift=LEFT * 2), run_time=b(0.4))
            year = bold("1910", size=H2, color=GREY).to_corner(UR, buff=0.6)
            self.play(FadeIn(year), run_time=b(0.15))

        flash = Rectangle(width=30, height=20, fill_color=WHITE, fill_opacity=0, stroke_width=0)
        with self.voiceover(text="A family's ancestors were bringing a giant stone home when a storm struck. "
                                 "The stone sank to the bottom of the sea.") as tr:
            b = Beats(tr)
            self.add(flash)
            self.sfx("thunder")
            for _ in range(2):
                self.play(flash.animate.set_fill(opacity=0.35), run_time=0.08)
                self.play(flash.animate.set_fill(opacity=0), run_time=0.12)
            self.play(Rotate(VGroup(boat, crew), angle=0.25, rate_func=wiggle), run_time=b(0.25))
            self.play(Rotate(VGroup(raft, crew), angle=-0.35), big.animate.shift(RIGHT * 1.2 + DOWN * 0.2).rotate(-0.4), run_time=b(0.1))
            self.sfx("splash")
            # Follow the stone down below the waterline
            deep = Rectangle(width=30, height=10, fill_color=SEA_DK, fill_opacity=1, stroke_width=0).move_to([0, SEA_Y - 5.2, 0])
            floor = P.hill(16, 0.6, ManimColor("#2A2A22")).move_to([0, SEA_Y - 6.5, 0])
            weeds = VGroup(*[P.seaweed(1.2).move_to([x, SEA_Y - 5.8, 0]) for x in (-1.5, -0.6, 2.2, 3.0)])
            self.add(deep, floor, weeds, big)
            self.play(big.animate.move_to([1.2, SEA_Y - 5.6, 0]).rotate(0.6), frame.animate.move_to([1.2, SEA_Y - 4.6, 0]),
                      run_time=b(0.4), rate_func=smooth)
        self.sfx("impact", gain=-16)
        self.wait(0.6)

        glow_ring = Circle(radius=0.5, color=GOLD, stroke_width=8).move_to([1.2, SEA_Y + 0.9, 0])
        family = VGroup(*[C.villager(c, i, 0.5) for i, c in enumerate((TEAL, ORANGE, RED))]).arrange(RIGHT, buff=0.3)
        family.move_to([-4.5, SEA_Y + 0.6, 0])
        marker = DashedLine(glow_ring.get_bottom(), [1.2, SEA_Y - 0.1, 0], color=GOLD, stroke_width=3)
        with self.voiceover(text="Nobody had seen it in generations. Yet the island still treated that family as its owner, "
                                 "and the stone kept its value.") as tr:
            b = Beats(tr)
            self.play(frame.animate.move_to(ORIGIN), night.animate.set_fill(opacity=0), FadeOut(VGroup(raft, crew)),
                      FadeOut(year), FadeIn(land), run_time=b(0.35))
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.3) for f in family], lag_ratio=0.2), run_time=b(0.2))
            self.play_sfx("shimmer", Create(glow_ring), Create(marker), run_time=b(0.25))
        self.wait(0.8)

        words = VGroup(*[bold(w, size=H2, color=WHITE) for w in ("TRUST", "ACCEPTANCE", "AGREEMENT")]).arrange(RIGHT, buff=0.7)
        words.move_to(UP * 2.4)
        plate = RoundedRectangle(width=words.width + 0.8, height=1.1, corner_radius=0.2, fill_color=BG, fill_opacity=0.85,
                                 stroke_width=0).move_to(words)
        with self.voiceover(text="Which tells you something important. Money isn't always about the object. "
                                 "It's about trust, acceptance and shared agreement.") as tr:
            b = Beats(tr)
            self.play(FadeIn(plate), run_time=b(0.15))
            for w in words:
                self.play_sfx("swish", FadeIn(w, shift=UP * 0.2), run_time=b(0.1))
            for w in words:
                self.play_sfx("ding", w.animate.set_color(GOLD), run_time=b(0.08))
        self.title_words = VGroup(plate, words)
        self.sunk = VGroup(glow_ring, marker, family, deep, floor, weeds, big)

    # ------------------------------------------------------------------ transition
    def morph_out(self):
        coin = P.coin(0.9).move_to(ORIGIN)
        note = P.banknote("$", width=3.0).move_to(ORIGIN)
        ph = P.phone_banking("$10,000.00", width=2.0).move_to(ORIGIN)
        hero = P.rai_stone(0.9).move_to([1.2, SEA_Y - 0.4, 0])
        self.add(hero)
        self.sfx("riser")
        self.play(FadeOut(self.title_words), FadeOut(self.sunk), hero.animate.move_to(ORIGIN).scale(1.3), run_time=1.6)
        self.waves.clear_updaters()
        for m in self.waves:
            m.clear_updaters()
        self.play(FadeOut(self.island), FadeOut(self.waves), run_time=0.6)
        for target in (coin, note, ph):
            self.sfx("shimmer")
            self.play(Transform(hero, target), run_time=0.9)
            self.wait(0.4)
        self.chapter_outro()
