"""Chapter 7: The gold standard and 1971."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manim import *  # noqa: E402,F403
from common.base import DocScene, Beats, TIMELINE_Y  # noqa: E402
from common import characters as C, props as P  # noqa: E402
from common.style import *  # noqa: E402,F403

# Rough positions on the unscaled map canvas
CURRENCIES = [("£", (-0.7, 2.2)), ("FRF", (-0.4, 1.8)), ("DM", (0.2, 2.1)), ("ITL", (0.4, 1.6)),
              ("¥", (5.0, 1.5)), ("CAD", (-4.6, 2.4)), ("INR", (3.2, 0.7))]
USA = (-4.4, 1.3)


class Chapter07(DocScene):
    chapter_number = 7
    chapter_title = "THE GOLD STANDARD AND 1971"

    def construct(self):
        self.chapter_intro()
        self.bretton_woods()
        self.pressure()
        self.nixon_shock()
        self.to_fiat()

    # ------------------------------------------------------------------ 7.1
    def bretton_woods(self):
        wmap = P.world_map(1.0).move_to(DOWN * 0.1)
        wmap.set_fill(ManimColor("#1A2742"))
        self.wmap = wmap
        usd_pos = P.map_point(wmap, USA)
        date = bold("JULY 1944 · Bretton Woods", size=BODY, color=GOLD).to_corner(UL, buff=0.45)

        def node(label, pos, color=BLUE, r=0.32):
            c = Circle(radius=r, fill_color=BG, fill_opacity=1, stroke_color=color, stroke_width=4).move_to(pos)
            t = bold(label, size=20 if len(label) > 1 else 26, color=WHITE).move_to(c)
            return VGroup(c, t)

        self.usd = node("$", usd_pos, GOLD, 0.45)
        self.usd[1].scale(1.4)
        self.nodes = VGroup(*[node(lab, P.map_point(wmap, xy)) for lab, xy in CURRENCIES])

        with self.voiceover(text="Fast forward to July 1944. The Second World War isn't over yet, but forty-four nations send delegates "
                                 "to Bretton Woods, New Hampshire, to design the money system that would follow it.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeIn(wmap, lag_ratio=0.1), run_time=b(0.25))
            self.play(FadeIn(date, shift=DOWN * 0.2), run_time=b(0.1))
            dot = Dot(P.map_point(wmap, (-3.6, 1.7)), radius=0.1, color=GOLD)
            self.play_sfx("pop", FadeIn(dot, scale=3), Flash(dot, color=GOLD), run_time=b(0.15))
            delegates = VGroup(*[Dot(radius=0.05, color=WHITE).move_to(P.map_point(wmap, xy)) for _, xy in CURRENCIES])
            self.play(LaggedStart(*[d.animate.move_to(dot) for d in delegates], lag_ratio=0.1), run_time=b(0.3))
            self.remove(*delegates)
        self.remove(dot)

        self.spokes = VGroup(*[Line(n.get_center(), self.usd.get_center(), color=BLUE, stroke_width=3, buff=0.35) for n in self.nodes])
        gold = P.gold_stack(3, 0.8).move_to(P.map_point(wmap, (-4.4, -1.2)))
        self.gold = gold
        self.chain = P.chain(self.usd.get_bottom() + DOWN * 0.05, gold.get_top() + UP * 0.05, link_w=0.36)
        tag = VGroup(bold("$35 = 1 TROY OUNCE OF GOLD", size=H3, color=GOLD))
        tag_box = SurroundingRectangle(tag, buff=0.25, corner_radius=0.15, color=GOLD, fill_color=BG, fill_opacity=0.95)
        self.tag = VGroup(tag_box, tag).move_to([2.2, -2.6, 0])
        with self.voiceover(text="The deal looked like this. Other currencies were pegged to the US dollar at fixed but adjustable rates. "
                                 "And the dollar was tied to gold, at thirty-five dollars per ounce.") as tr:
            b = Beats(tr)
            self.play(LaggedStart(*[FadeIn(n, scale=0.4) for n in self.nodes], lag_ratio=0.1), run_time=b(0.15))
            self.play_sfx("pop", FadeIn(self.usd, scale=0.5), run_time=b(0.08))
            self.play(LaggedStart(*[Create(s) for s in self.spokes], lag_ratio=0.1), run_time=b(0.25))
            self.play_sfx("impact", FadeIn(gold, shift=UP * 0.3), run_time=b(0.1))
            self.play_sfx("coin", Create(self.chain, lag_ratio=0.2), run_time=b(0.15))
            self.play_sfx("swish", FadeIn(self.tag, shift=UP * 0.3), run_time=b(0.12))

        gate = VGroup(Rectangle(width=0.5, height=0.5, fill_color=BG, fill_opacity=1, stroke_color=WHITE, stroke_width=3),
                      P.lock_icon(0.22, WHITE)).move_to(self.chain.get_center())
        gate[1].move_to(gate[0])
        gate_lab = txt("central banks only", size=SMALL - 2, color=WHITE).next_to(gate, RIGHT, buff=0.2)
        cb = node("CB", P.map_point(wmap, (-0.2, 2.1)) + DOWN * 0.9, GREEN, 0.3)
        person = C.silhouette(0.35, GREY).move_to(gate.get_center() + RIGHT * 2.8 + DOWN * 0.3)
        with self.voiceover(text="Foreign central banks could hand the United States thirty-five dollars and get an ounce of gold back. "
                                 "Ordinary people couldn't.") as tr:
            b = Beats(tr)
            self.play_sfx("blip", FadeIn(gate, scale=0.5), FadeIn(gate_lab, shift=RIGHT * 0.2), run_time=b(0.15))
            note = P.banknote("$35", width=0.7).move_to(cb)
            self.play(FadeIn(cb), FadeIn(note), run_time=b(0.1))
            self.play(note.animate.move_to(self.usd), run_time=b(0.15))
            bar = P.gold_bar(0.5).move_to(gold)
            self.play_sfx("coin", bar.animate.move_to(cb), FadeOut(note), run_time=b(0.15))
            self.play(FadeIn(person), run_time=b(0.08))
            self.play(person.animate.move_to(gate.get_center() + RIGHT * 0.6 + DOWN * 0.3), run_time=b(0.12))
            cross = Cross(scale_factor=0.2, stroke_color=RED, stroke_width=8).move_to(person)
            self.play_sfx("snap", FadeIn(cross, scale=1.5), run_time=b(0.08))
        self.extras = VGroup(gate, gate_lab, cb, person, cross, bar, date)

    # ------------------------------------------------------------------ 7.2
    def pressure(self):
        frame = self.camera.frame
        years = ValueTracker(1950)
        ycount = self.counter(years, lambda v: f"{int(v)}", [0, 3.2, 0], size=H2, color=WHITE)
        pivot = np.array([0, -1.6, 0])
        base = Triangle(fill_color=GREY, fill_opacity=1, stroke_width=0).scale(0.4).move_to(pivot + DOWN * 0.3)
        plank = Line(LEFT * 4.5, RIGHT * 4.5, color=WOOD, stroke_width=10).move_to(pivot)
        lab_l = txt("DOLLARS HELD ABROAD", size=SMALL - 2, color=GREEN)
        lab_r = txt("US GOLD", size=SMALL - 2, color=GOLD)
        stack_gold = VGroup(*[P.gold_bar(0.7) for _ in range(8)]).arrange_in_grid(4, 2, buff=0.05).next_to(plank.get_right() + LEFT * 1.2, UP, buff=0.05)
        notes = VGroup()
        seesaw = VGroup(plank, stack_gold, notes)
        lab_l.move_to([-3.3, -3.3, 0])
        lab_r.move_to([3.3, -3.3, 0])

        with self.voiceover(text="For a while, it worked. But through the 1960s, the United States spent heavily, on the Vietnam War "
                                 "and on programs at home, and more and more dollars piled up overseas.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(FadeOut(VGroup(self.wmap, self.nodes, self.spokes, self.extras, self.tag)),
                      VGroup(self.usd, self.chain, self.gold).animate.scale(0.55).to_corner(UR, buff=0.5), run_time=b(0.15))
            self.add(ycount)
            self.play(FadeIn(base), Create(plank), FadeIn(stack_gold), FadeIn(lab_l), FadeIn(lab_r), run_time=b(0.12))
            angle = 0
            for i in range(6):
                n = P.banknote("$", width=0.8).move_to(plank.get_left() + RIGHT * (0.6 + (i % 3) * 0.85) + UP * (0.35 + (i // 3) * 0.4))
                n.shift(UP * 4)
                notes.add(n)
                self.sfx("paper", gain=-20)
                step = 0.03
                self.play(n.animate.shift(DOWN * 4).rotate(-step), Rotate(VGroup(plank, stack_gold, *notes[:-1]), angle=step, about_point=pivot),
                          years.animate.increment_value(2.5), run_time=b(0.1))
                angle += step

        ships = VGroup(*[P.ship(0.9, GREY) for _ in range(2)])
        with self.voiceover(text="Eventually there were far more dollars held abroad than gold in American vaults to back them. "
                                 "Other countries noticed. Some started asking for their gold.") as tr:
            b = Beats(tr)
            self.play(years.animate.set_value(1971), run_time=b(0.15))
            for i, sh in enumerate(ships):
                bar = stack_gold[-1 - i]
                sh.move_to([5.2, -2.3, 0])
                self.add(sh)
                self.play(bar.animate.move_to(sh.get_top() + UP * 0.15), run_time=b(0.1))
                self.play(VGroup(sh, bar).animate.shift(RIGHT * 6), run_time=b(0.15))
            self.chain.set_color(RED)
            self.play(Wiggle(self.chain, scale_value=1.1, rotation_angle=0.05), run_time=b(0.2))
            self.sfx("snap", gain=-22)
        ycount.clear_updaters()
        self.seesaw_bits = VGroup(base, plank, stack_gold, notes, lab_l, lab_r, ycount, ships)

    # ------------------------------------------------------------------ 7.3
    def nixon_shock(self):
        frame = self.camera.frame
        set_ = P.tv(5.0).move_to(ORIGIN)
        scr = set_.screen
        desk = Rectangle(width=2.2, height=0.6, fill_color=ManimColor("#2B2B2B"), fill_opacity=1, stroke_width=0)
        figure = C.silhouette(0.7, ManimColor("#3A3A3A"))
        flag = Rectangle(width=0.6, height=1.0, fill_color=ManimColor("#2E2E2E"), fill_opacity=1, stroke_width=0)
        broadcast = VGroup(figure, desk, flag)
        desk.move_to(scr.get_center() + DOWN * 0.7)
        figure.move_to(desk.get_top() + UP * 0.5)
        flag.move_to(scr.get_center() + RIGHT * 1.0 + UP * 0.1)
        date = bold("AUG 15, 1971", size=BODY, color=WHITE).move_to(scr.get_top() + DOWN * 0.4)
        scan = VGroup(*[Line(scr.get_left(), scr.get_right(), color=WHITE, stroke_width=1, stroke_opacity=0.08).shift(UP * y)
                        for y in np.arange(-1.3, 1.3, 0.12)]).move_to(scr)

        with self.voiceover(text="On Sunday evening, August 15, 1971, President Richard Nixon went on television.") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.seesaw_bits), VGroup(self.usd, self.chain, self.gold).animate.set_opacity(0.0), run_time=b(0.12))
            self.play(FadeIn(set_, shift=UP * 0.6), run_time=b(0.2))
            self.sfx("tv_on")
            white = scr.copy().set_fill(WHITE, opacity=1).stretch(0.02, 1)
            self.play(FadeIn(white), run_time=0.15)
            self.play(white.animate.stretch(50, 1).set_opacity(0), FadeIn(broadcast), FadeIn(scan), run_time=b(0.15))
            self.remove(white)
            self.play(Write(date), run_time=b(0.25))

        # Into the screen: the dollar and gold, chained
        usd = self.usd.copy().set_opacity(1).scale(1 / 0.55).move_to(UP * 1.4)
        usd[0].set_fill(BG, opacity=1)
        gold = P.gold_stack(3, 1.0).move_to(DOWN * 2.0)
        chain = P.chain(usd.get_bottom() + DOWN * 0.05, gold.get_top() + UP * 0.05, link_w=0.42)
        with self.voiceover(text="He announced that the United States would stop converting dollars into gold for foreign governments. "
                                 "People called it closing the gold window.") as tr:
            b = Beats(tr)
            self.sfx("whoosh")
            self.play(frame.animate.scale(0.45).move_to(scr), run_time=b(0.2))
            self.remove(set_, broadcast, scan, date)
            frame.scale(1 / 0.45).move_to(ORIGIN)
            self.add(usd, gold, chain)
            self.play(FadeIn(VGroup(usd, gold, chain)), run_time=b(0.1))
            self.wait(b(0.12))
            # The snap
            mid = len(chain) // 2
            self.sfx("snap")
            self.sfx("boom", offset=0.05)
            self.play(*[l.animate.shift((l.get_center() - chain[mid].get_center()) * 0.6 + RIGHT * np.random.uniform(-1.2, 1.2))
                        .rotate(np.random.uniform(-2, 2)).set_opacity(0) for l in chain],
                      run_time=b(0.25), rate_func=rush_from)
            self.play(gold.animate.shift(DOWN * 3).set_opacity(0.0), usd.animate.shift(UP * 0.4), run_time=b(0.2))

        with self.voiceover(text="It was presented as temporary.") as tr:
            b = Beats(tr)
            temp = bold("TEMPORARY", size=H2, color=GREY).next_to(usd, DOWN, buff=1.0)
            self.play(FadeIn(temp), run_time=b(0.5))
        self.wait(0.8)
        with self.voiceover(text="It never came back.") as tr:
            b = Beats(tr)
            strike = Line(temp.get_left() + LEFT * 0.15, temp.get_right() + RIGHT * 0.15, color=RED, stroke_width=6)
            self.play_sfx("stamp", Create(strike), temp.animate.set_opacity(0.35), run_time=b(0.5))
            self.strike = strike
        self.wait(2.0)  # the silent hold
        self.usd_free = usd
        self.temp = temp

    # ------------------------------------------------------------------ 7.4
    def to_fiat(self):
        y = 0.6
        tl = Line(LEFT * 6.2, RIGHT * 6.2, color=GOLD, stroke_width=4).move_to([0, y, 0])
        events = [("AUG 1971", "Gold window closed"), ("DEC 1971", "Smithsonian Agreement"),
                  ("1973", "Major currencies float"), ("1976", "Jamaica Accords")]
        marks = VGroup()
        for i, (d, what) in enumerate(events):
            x = -4.8 + i * 3.2
            dot = Dot([x, y, 0], radius=0.11, color=GOLD)
            dl = bold(d, size=BODY, color=GOLD).next_to(dot, UP, buff=0.25)
            wl = txt(what, size=SMALL - 4, color=WHITE).next_to(dot, DOWN, buff=0.25)
            if wl.width > 2.9:
                wl.scale_to_fit_width(2.9)
            marks.add(VGroup(dot, dl, wl))

        with self.voiceover(text="It wasn't one clean break. A new set of fixed rates was agreed that December. By 1973, the major currencies "
                                 "were floating against each other. By 1976, the rules were formally rewritten.") as tr:
            b = Beats(tr)
            self.play(FadeOut(self.temp), FadeOut(self.strike), self.usd_free.animate.scale(0.5).move_to([0, 2.9, 0]), Create(tl), run_time=b(0.15))
            for m in marks:
                self.play_sfx("tick", FadeIn(m, shift=DOWN * 0.2), run_time=b(0.15))
            self.drift(tr)

        nodes = VGroup(*[VGroup(Circle(radius=0.3, fill_color=BG, fill_opacity=1, stroke_color=BLUE, stroke_width=3),
                                bold(lab, size=18, color=WHITE)) for lab, _ in CURRENCIES[:6]])
        for n in nodes:
            n[1].move_to(n[0])
        nodes.arrange(RIGHT, buff=0.9).move_to([0, -2.4, 0])
        links = VGroup(*[Line(nodes[i].get_right(), nodes[i + 1].get_left(), color=BLUE, stroke_width=2, stroke_opacity=0.6)
                         for i in range(len(nodes) - 1)])
        fiat = bold("FIAT", size=H1 + 10, color=WHITE).move_to(ORIGIN)
        pillars = VGroup(*[bold(w, size=BODY, color=GOLD) for w in ("LAW", "TRUST", "MANAGEMENT")]).arrange(RIGHT, buff=1.0)
        pillars.next_to(fiat, DOWN, buff=0.4)
        plate = Rectangle(width=16, height=9, fill_color=BG, fill_opacity=0.85, stroke_width=0)
        with self.voiceover(text="What's left is the system we have today: fiat money. Its value rests on law, on trust in institutions, "
                                 "and on how carefully it's managed.") as tr:
            b = Beats(tr)
            self.play(FadeIn(nodes, lag_ratio=0.1), Create(links), run_time=b(0.15))
            bob = [n.animate(rate_func=there_and_back).shift(UP * (0.25 if i % 2 else -0.25)) for i, n in enumerate(nodes)]
            self.play(*bob, run_time=b(0.15))
            self.play(FadeIn(plate), FadeIn(fiat, scale=1.3), run_time=b(0.12))
            self.sfx("impact", gain=-14)
            for p in pillars:
                self.play_sfx("swish", FadeIn(p, shift=UP * 0.2), run_time=b(0.08))
            self.drift(tr)

        ph = P.phone_banking("$4,200.00", width=1.8).move_to(ORIGIN)
        self.play(FadeOut(VGroup(pillars, tl, marks, nodes, links, self.usd_free)), run_time=0.5)
        self.sfx("whoosh_rev")
        self.play(ReplacementTransform(fiat, ph.balance), FadeIn(VGroup(ph[:3], ph.header, ph.rows)), run_time=1.0)
        self.wait(0.5)
        self.chapter_outro()
