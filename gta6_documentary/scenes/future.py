import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scenes.common import *  # noqa: E402,F401,F403


def status_badge(kind):
    """EXISTING / EMERGING / POSSIBLE label so we never blur fact and speculation."""
    cols = {"EXISTING": CYAN, "EMERGING": GOLD, "POSSIBLE": ORANGE}
    return card(kind, None, 2.2, 0.55, cols[kind], 18)


class Future(DocScene):
    chapter = "future"

    def construct(self):
        # ---- open
        self.begin("open")
        head = chapter_card("CHAPTER 5", "THE FUTURE OF ENTERTAINMENT")
        stars = starfield(60, 15)
        self.play(FadeIn(stars), FadeIn(head[0]), run_time=0.8)
        self.play(Write(head[1]), run_time=1.6)
        self.wait(2.0)
        years = VGroup(txt("TODAY", 40, CYAN, True), txt("10 - 20 YEARS?", 40, GOLD, True))
        years.arrange(RIGHT, buff=2.0).move_to([0, 0.5, 0])
        arr = Arrow(years[0].get_right(), years[1].get_left(), buff=0.2, color=DIM, stroke_width=5)
        legend = VGroup(status_badge("EXISTING"), status_badge("EMERGING"), status_badge("POSSIBLE"))
        legend.arrange(RIGHT, buff=0.4).move_to([0, -1.6, 0])
        key = txt("Every idea is labelled by maturity", 26, DIM).move_to([0, -2.5, 0])
        self.swap(years, arr, run_time=0.8)
        self.play(FadeIn(legend), FadeIn(key), run_time=0.8)
        self.drift("open", 0.97)
        self.end_seg("open")

        # ---- ai: natural conversation versus fixed dialogue options
        self.begin("ai")
        left_t = txt("TODAY: fixed options", 28, DIM, True).move_to([-3.4, 2.6, 0])
        opts = VGroup(*[card("Option %d" % (i + 1), None, 3.2, 0.6, DIM, 22) for i in range(5)])
        opts.arrange(DOWN, buff=0.15).move_to([-3.4, 0.2, 0])
        right_t = txt("POSSIBLE: open conversation", 28, GOLD, True).move_to([3.4, 2.6, 0])
        bub1 = card("Player says anything", None, 4.2, 0.8, CYAN, 22).move_to([3.4, 1.0, 0])
        bub2 = card("Character responds\nto the situation", None, 4.2, 1.1, PURPLE, 22).move_to([3.4, -0.4, 0])
        badge = status_badge("POSSIBLE").move_to([3.4, -1.7, 0])
        base = txt("Not confirmed for GTA 6", 22, ORANGE, True).move_to([0, -3.1, 0])
        self.swap(left_t, opts, run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(right_t), FadeIn(bub1, shift=LEFT * 0.2), run_time=0.8)
        self.wait(1.5)
        self.play(FadeIn(bub2, shift=LEFT * 0.2), FadeIn(badge), run_time=0.8)
        self.play(FadeIn(base), run_time=0.6)
        self.drift("ai", 0.97)
        self.end_seg("ai")

        # ---- adapt: environments and characters that adapt
        self.begin("adapt")
        ex = card("Environment adapts\nto how you play", None, 4.8, 1.4, CYAN, 26).move_to([-3.2, 0.9, 0])
        ch = card("Characters change\nwith experience", None, 4.8, 1.4, PURPLE, 26).move_to([3.2, 0.9, 0])
        b1 = status_badge("EMERGING").move_to([-3.2, -0.3, 0])
        b2 = status_badge("EMERGING").move_to([3.2, -0.3, 0])
        bar_bg = Rectangle(width=9.0, height=0.25, stroke_color=DIM, stroke_width=2).move_to([0, -1.8, 0])
        bar = Rectangle(width=0.1, height=0.25, stroke_width=0, fill_color=GOLD,
                        fill_opacity=0.9).align_to(bar_bg, LEFT).align_to(bar_bg, DOWN)
        bar.move_to(bar_bg.get_left() + RIGHT * 0.05, aligned_edge=LEFT)
        lab = txt("Explored across the industry", 26, DIM).move_to([0, -2.5, 0])
        self.swap(ex, ch, b1, b2, bar_bg, run_time=0.8)
        self.add(bar)
        self.play(bar.animate.stretch_to_fit_width(8.9, about_edge=LEFT), FadeIn(lab), run_time=4.0)
        self.drift("adapt", 0.97)
        self.end_seg("adapt")

        # ---- procedural: algorithms generate content
        self.begin("procedural")
        rng = random.Random(4)
        seed_t = txt("Rules + Seed", 30, CYAN, True).move_to([-4.6, 0.3, 0])
        gen = card("Algorithm", None, 2.6, 1.2, PURPLE, 28).move_to([-1.5, 0.3, 0])
        a1 = Arrow(seed_t.get_right(), gen.get_left(), buff=0.15, color=DIM, stroke_width=4)
        terrain = VGroup()
        for i in range(14):
            h = rng.uniform(0.3, 2.0)
            terrain.add(Rectangle(width=0.32, height=h, stroke_color=CYAN, stroke_width=1.5,
                                  fill_color=NAVY, fill_opacity=1).move_to([1.5 + i * 0.36, -0.7 + h / 2, 0]))
        a2 = Arrow(gen.get_right(), [1.35, 0.3, 0], buff=0.1, color=DIM, stroke_width=4)
        b = status_badge("EXISTING").move_to([4.0, 2.0, 0])
        cap = txt("Generates environments, structures and other content", 28, WHITE, True,
                  max_w=12).move_to([0, -2.5, 0])
        self.swap(seed_t, run_time=0.6)
        self.play(GrowArrow(a1), FadeIn(gen), run_time=1.0)
        self.play(GrowArrow(a2), LaggedStart(*[GrowFromEdge(t, DOWN) for t in terrain], lag_ratio=0.15),
                  FadeIn(b), run_time=3.0)
        self.play(FadeIn(cap), run_time=0.8)
        self.drift("procedural", 0.97)
        self.end_seg("procedural")

        # ---- vr: headset
        self.begin("vr")
        body = RoundedRectangle(corner_radius=0.35, width=4.2, height=2.0, stroke_color=CYAN,
                                stroke_width=4, fill_color=PANEL, fill_opacity=1)
        lens1 = Circle(radius=0.55, stroke_color=PURPLE, stroke_width=4, fill_color=BLACK,
                       fill_opacity=1).move_to(body.get_center() + LEFT * 0.9)
        lens2 = lens1.copy().shift(RIGHT * 1.8)
        strap = Line(body.get_left(), body.get_left() + LEFT * 1.5, stroke_color=DIM, stroke_width=8)
        strap2 = Line(body.get_right(), body.get_right() + RIGHT * 1.5, stroke_color=DIM, stroke_width=8)
        hs = VGroup(strap, strap2, body, lens1, lens2).move_to([0, 0.6, 0])
        grid = neon_floor(-1.0, -2.9, PURPLE)
        tags = VGroup(txt("Virtual reality", 30, CYAN, True), txt("Augmented reality", 30, GOLD, True))
        tags.arrange(RIGHT, buff=1.2).move_to([0, 2.7, 0])
        b = status_badge("EMERGING").move_to([0, -3.3, 0])
        self.swap(grid, hs, tags, b, run_time=0.8)
        self.play(lens1.animate.set_fill(PURPLE, opacity=0.7), lens2.animate.set_fill(PURPLE, opacity=0.7),
                  run_time=1.5)
        self.play(Wiggle(hs, scale_value=1.05, rotation_angle=0.02 * TAU), run_time=2.0)
        self.drift("vr", 0.97)
        self.end_seg("vr")

        # ---- challenges
        self.begin("challenges")
        head = txt("The challenges", 48, ORANGE, True).to_edge(UP, buff=0.7)
        l1 = chip_row(["Computing power", "Larger teams", "Better tools", "Testing"], w=2.9, h=0.9,
                      color=CYAN, size=24, buff=0.2).move_to([0, 1.0, 0])
        l2 = chip_row(["Privacy", "Intellectual property", "Employment", "AI ethics"], w=2.9, h=0.9,
                      color=ORANGE, size=22, buff=0.2).move_to([0, -0.7, 0])
        t1 = txt("Technical and production", 24, DIM).next_to(l1, UP, buff=0.3)
        t2 = txt("Social and legal", 24, DIM).next_to(l2, UP, buff=0.3)
        self.swap(head, run_time=0.6)
        self.play(FadeIn(t1), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in l1], lag_ratio=0.5),
                  run_time=3.0)
        self.wait(1.0)
        self.play(FadeIn(t2), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in l2], lag_ratio=0.5),
                  run_time=3.0)
        self.drift("challenges", 0.97)
        self.end_seg("challenges")

        # ---- close
        self.begin("close")
        a = txt("Not just more realistic", 46, DIM, True)
        b2 = txt("More interactive.", 50, CYAN, True)
        c2 = txt("More responsive.", 50, PURPLE, True)
        d = txt("More connected to the player.", 50, GOLD, True)
        grp = VGroup(a, b2, c2, d).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        self.swap(a, run_time=0.8)
        self.wait(2.0)
        for m in (b2, c2, d):
            self.play(FadeIn(m, shift=UP * 0.2), run_time=0.8)
            self.wait(1.0)
        self.drift("close", 0.97)
        self.end_seg("close")
