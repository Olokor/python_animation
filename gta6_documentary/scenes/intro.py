import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scenes.common import *  # noqa: E402,F401,F403


class Intro(DocScene):
    chapter = "intro"

    def construct(self):
        # ---- lead: dark screen, one cyan line (riser sfx plays here)
        self.begin("lead")
        line = Line(LEFT * 0.1, RIGHT * 0.1, stroke_color=CYAN, stroke_width=3)
        self.add(line)
        self.play(line.animate.scale(40), run_time=1.8, rate_func=ease_in_out_sine)
        self.end_seg("lead")

        # ---- hook: neon skyline reveal
        self.begin("hook")
        stars = starfield(70)
        sun = sun_disc(1.5).move_to([0, -0.4, 0])
        sky = skyline(seed=11, n=24, width=14.0, base_y=-3.2, max_h=4.2)
        self.play(FadeOut(line), FadeIn(stars), run_time=0.8)
        self.play(FadeIn(sun, scale=1.1), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.4) for b in sky], lag_ratio=0.05),
                  run_time=3.0)
        self.drift("hook", 0.95)
        self.end_seg("hook")

        # ---- arrives: city dims, tension builds
        self.begin("arrives")
        self.play(sky.animate.set_opacity(0.55), sun.animate.scale(1.15), run_time=1.5)
        self.drift("arrives", 0.97)
        self.end_seg("arrives")

        # ---- number: the $3.79 billion reveal
        self.begin("number")
        self.play(FadeOut(sun), sky.animate.set_opacity(0.25), run_time=0.8)
        num = count_up(self, 3.79, 3.2, prefix="$", decimals=2, font_size=150, pos=[0, 0.7, 0])
        word = txt("BILLION", 80, WHITE, True).next_to(num, DOWN, buff=0.2)
        sub = txt("estimated worldwide retail sales, first 24 hours", 30, DIM,
                  max_w=11).next_to(word, DOWN, buff=0.35)
        src = source_note("Source: Take-Two Interactive announcement")
        self.play(FadeIn(word, shift=UP * 0.2), FadeIn(sub), FadeIn(src), run_time=1.0)
        self.drift("number", 0.96)
        self.end_seg("number")

        # ---- not a smartphone / not a movie / a video game
        a = txt("NOT A SMARTPHONE", 64, WHITE, True)
        b = txt("NOT A HOLLYWOOD MOVIE", 64, WHITE, True)
        c = txt("A VIDEO GAME", 96, GOLD, True)
        VGroup(a, b, c).arrange(DOWN, buff=0.7)
        strike_a = Line(a.get_left() + LEFT * 0.2, a.get_right() + RIGHT * 0.2,
                        stroke_color=ORANGE, stroke_width=8)
        strike_b = Line(b.get_left() + LEFT * 0.2, b.get_right() + RIGHT * 0.2,
                        stroke_color=ORANGE, stroke_width=8)

        self.begin("notphone")
        self.swap(a, run_time=0.5)
        self.play(Create(strike_a), a.animate.set_opacity(0.45), run_time=0.5)
        self.end_seg("notphone")

        self.begin("notmovie")
        self.play(FadeIn(b, shift=UP * 0.2), run_time=0.4)
        self.play(Create(strike_b), b.animate.set_opacity(0.45), run_time=0.5)
        self.end_seg("notmovie")

        self.begin("videogame")
        self.play(FadeIn(glow_text(c), scale=1.2), run_time=0.6)
        self.end_seg("videogame")

        # ---- title: GTA 6 in MindScope typography (not a studio logo)
        self.begin("title")
        sky2 = skyline(seed=21, n=24, max_h=3.4)
        sun2 = sun_disc(1.2).move_to([0, 0.2, 0])
        title = glow_text(txt("GTA 6", 190, GOLD, True)).move_to([0, 1.6, 0])
        self.swap(sun2, sky2, title, run_time=1.0)
        self.end_seg("title")

        # ---- waited
        self.begin("waited")
        cards, arrows = flow_row(["YEARS OF\nANTICIPATION", "GLOBAL\nCULTURAL EVENT",
                                  "RECORD-BREAKING\nLAUNCH"], w=3.6, h=1.8, color=GOLD, size=28)
        cards.move_to(ORIGIN)
        arrows = VGroup(*[
            Arrow(cards[i].get_right(), cards[i + 1].get_left(), buff=0.08, color=DIM,
                  stroke_width=4, max_tip_length_to_length_ratio=0.5) for i in range(2)])
        self.swap(starfield(60, 9), run_time=0.7)
        self.play(FadeIn(cards[0], shift=UP * 0.3), run_time=0.8)
        self.wait(2.0)
        self.play(GrowArrow(arrows[0]), FadeIn(cards[1], shift=UP * 0.3), run_time=0.8)
        self.wait(2.5)
        self.play(GrowArrow(arrows[1]), FadeIn(cards[2], shift=UP * 0.3), run_time=0.8)
        self.drift("waited", 0.96)
        self.end_seg("waited")

        # ---- turn: five pillars
        self.begin("turn")
        head = txt("MUCH MORE THAN A GAME", 44, WHITE, True).to_edge(UP, buff=0.9)
        names = ["BUSINESS", "TECHNOLOGY", "PSYCHOLOGY", "ECONOMICS", "THE FUTURE"]
        colors = [CYAN, PURPLE, ORANGE, GOLD, CYAN]
        pillars = VGroup(*[card(n, None, 2.3, 1.6, col, 24) for n, col in zip(names, colors)])
        pillars.arrange(RIGHT, buff=0.25).move_to([0, -0.4, 0])
        self.swap(head, run_time=0.6)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in pillars], lag_ratio=0.6),
                  run_time=5.0)
        self.drift("turn", 0.97)
        self.end_seg("turn")

        # ---- question
        self.begin("question")
        q1 = txt("How did a video game become this powerful?", 46, WHITE, True)
        q2 = txt("What can its success teach us about the modern world?", 40, CYAN, True)
        VGroup(q1, q2).arrange(DOWN, buff=0.8)
        self.swap(q1, run_time=0.6)
        self.wait(1.5)
        self.play(FadeIn(q2, shift=UP * 0.2), run_time=0.8)
        self.drift("question", 0.97)
        self.end_seg("question")

        # ---- welcome: MindScope title
        self.begin("welcome")
        rings = VGroup(*[Circle(radius=r, stroke_color=CYAN, stroke_width=2, stroke_opacity=0.5)
                         for r in (1.0, 1.8, 2.6)])
        name = glow_text(txt("MINDSCOPE", 130, WHITE, True), CYAN)
        tag = txt("Explore Ideas. Understand the World.", 34, GOLD).next_to(name, DOWN, buff=0.4)
        self.swap(rings, run_time=0.4)
        self.play(rings.animate.scale(1.6).set_opacity(0.0), FadeIn(name, scale=0.9),
                  FadeIn(tag, shift=UP * 0.2), run_time=1.3)
        self.end_seg("welcome")
