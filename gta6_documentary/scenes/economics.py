import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scenes.common import *  # noqa: E402,F401,F403


class Economics(DocScene):
    chapter = "economics"

    def construct(self):
        # ---- open: traditional vs interactive entertainment
        self.begin("open")
        head = chapter_card("CHAPTER 4", "THE ECONOMICS OF GAMING")
        stars = starfield(50, 12)
        self.play(FadeIn(stars), FadeIn(head[0]), run_time=0.8)
        self.play(Write(head[1]), run_time=1.6)
        self.wait(2.0)
        left = card("MOVIES", "Watch the story", 4.6, 2.2, DIM, 40)
        right = card("VIDEO GAMES", "Take part in the story", 4.6, 2.2, GOLD, 40)
        VGroup(left, right).arrange(RIGHT, buff=1.2).move_to([0, 0.2, 0])
        vs = txt("vs", 36, WHITE, True).move_to([0, 0.2, 0])
        foot = txt("A major global entertainment business", 34, CYAN, True).move_to([0, -2.4, 0])
        self.swap(left, right, vs, run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(foot, shift=UP * 0.2), run_time=0.8)
        self.drift("open", 0.97)
        self.end_seg("open")

        # ---- reasons: four reasons, the first is accessibility
        self.begin("reasons")
        reasons = ["1  Accessibility", "2  Interactivity", "3  Longevity", "4  Global distribution"]
        rcards = VGroup(*[card(r, None, 5.6, 1.0, CYAN, 28) for r in reasons])
        rcards.arrange_in_grid(rows=2, cols=2, buff=0.4).move_to([0, 1.3, 0])
        for c in rcards[1:]:
            c.set_opacity(0.25)
        devices = chip_row(["Consoles", "Computers", "Mobile"], w=2.6, h=0.9, color=GOLD,
                           size=26).move_to([0, -1.9, 0])
        self.swap(rcards, run_time=0.8)
        self.play(Indicate(rcards[0], color=GOLD), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.2) for d in devices], lag_ratio=0.7),
                  run_time=3.0)
        self.drift("reasons", 0.97)
        self.end_seg("reasons")

        # ---- interactivity: control a vehicle
        self.begin("interactivity")
        road = Line([-6, -1.4, 0], [6, -1.4, 0], stroke_color=PURPLE, stroke_width=4)
        car = VGroup(
            RoundedRectangle(corner_radius=0.15, width=1.8, height=0.5, stroke_color=CYAN,
                             fill_color=NAVY, fill_opacity=1, stroke_width=3),
            RoundedRectangle(corner_radius=0.12, width=0.9, height=0.4, stroke_color=CYAN,
                             fill_color=NAVY, fill_opacity=1, stroke_width=3).shift(UP * 0.4),
            Circle(radius=0.2, stroke_color=WHITE, fill_color=BLACK, fill_opacity=1).shift(LEFT * 0.55 + DOWN * 0.3),
            Circle(radius=0.2, stroke_color=WHITE, fill_color=BLACK, fill_opacity=1).shift(RIGHT * 0.55 + DOWN * 0.3),
        ).move_to([-5, -1.0, 0])
        watch = txt("WATCH", 40, DIM, True).move_to([-3.2, 2.3, 0])
        play_ = txt("CONTROL", 40, GOLD, True).move_to([3.2, 2.3, 0])
        verbs = chip_row(["Drive", "Decide", "Explore", "Influence"], w=2.4, h=0.9, color=GOLD,
                         size=26).move_to([0, -2.7, 0])
        self.swap(road, car, watch, run_time=0.6)
        self.play(car.animate.move_to([-2.0, -1.0, 0]), run_time=2.0)
        self.play(FadeIn(play_), car.animate.move_to([3.5, -1.0, 0]), run_time=2.5)
        self.play(LaggedStart(*[FadeIn(v) for v in verbs], lag_ratio=0.8), run_time=3.0)
        self.drift("interactivity", 0.97)
        self.end_seg("interactivity")

        # ---- longevity: bars over time
        self.begin("longevity")
        years = 8
        film = [1.0, 0.45, 0.2, 0.1, 0.06, 0.04, 0.03, 0.02]
        online = [0.5, 0.7, 0.75, 0.7, 0.72, 0.7, 0.68, 0.7]
        base_y = -1.9
        group_f, group_o = VGroup(), VGroup()
        for i in range(years):
            x = -5.2 + i * 1.4
            f = Rectangle(width=0.45, height=film[i] * 3.0, stroke_width=0, fill_color=DIM,
                          fill_opacity=0.9).move_to([x - 0.25, base_y + film[i] * 1.5, 0])
            o = Rectangle(width=0.45, height=online[i] * 3.0, stroke_width=0, fill_color=GOLD,
                          fill_opacity=0.9).move_to([x + 0.25, base_y + online[i] * 1.5, 0])
            group_f.add(f)
            group_o.add(o)
        axis = Line([-5.8, base_y, 0], [5.6, base_y, 0], stroke_color=DIM, stroke_width=3)
        lg1 = txt("Typical movie: tickets, then streaming and rights", 22, DIM).move_to([-2.2, 2.3, 0])
        lg2 = txt("Online game: recurring revenue for years", 22, GOLD, True).move_to([-2.2, 1.8, 0])
        xl = txt("Time", 22, DIM).move_to([0, -2.4, 0])
        note = txt("Conceptual illustration, not real revenue data", 18, DIM).to_corner(DR, buff=0.35)
        self.swap(axis, lg1, xl, note, run_time=0.8)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in group_f], lag_ratio=0.3), run_time=3.0)
        self.play(FadeIn(lg2), LaggedStart(*[GrowFromEdge(b, DOWN) for b in group_o], lag_ratio=0.3),
                  run_time=3.5)
        self.drift("longevity", 0.97)
        self.end_seg("longevity")

        # ---- distribution: digital platforms reach the world
        self.begin("distribution")
        pub = card("Publisher", None, 2.6, 1.2, PURPLE, 30).move_to([-5.0, 0.2, 0])
        plat = card("Digital\nplatforms", None, 2.6, 1.6, CYAN, 28).move_to([-0.8, 0.2, 0])
        world = VGroup(*[Dot([4.6 + 1.2 * np.cos(a), 0.2 + 1.2 * np.sin(a), 0], radius=0.1, color=GOLD)
                         for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)])
        wl = txt("Players worldwide", 26, GOLD, True).move_to([4.6, -1.8, 0])
        a1 = Arrow(pub.get_right(), plat.get_left(), buff=0.1, color=DIM, stroke_width=4)
        a2 = Arrow(plat.get_right(), [3.2, 0.2, 0], buff=0.1, color=DIM, stroke_width=4)
        shop = txt("Not limited to physical retail stores", 30, WHITE, True).move_to([0, -2.6, 0])
        self.swap(pub, run_time=0.7)
        self.play(GrowArrow(a1), FadeIn(plat), run_time=1.0)
        self.play(GrowArrow(a2), LaggedStart(*[FadeIn(d) for d in world], lag_ratio=0.1), FadeIn(wl),
                  run_time=2.5)
        self.play(FadeIn(shop), run_time=0.8)
        self.drift("distribution", 0.97)
        self.end_seg("distribution")

        # ---- hardware: Sony, Microsoft and chip makers appear as generic roles
        self.begin("hardware")
        title = txt("Who builds the hardware?", 44, WHITE, True).to_edge(UP, buff=0.7)
        s = card("Sony", "Console maker", 3.6, 1.6, CYAN, 36)
        m = card("Microsoft", "Console maker", 3.6, 1.6, GOLD, 36)
        c = card("Semiconductor\ncompanies", "Chips and graphics tech", 3.6, 1.9, PURPLE, 28)
        row = VGroup(s, m, c).arrange(RIGHT, buff=0.5).move_to([0, 0.0, 0])
        warn = txt("Text labels only. No logos used.", 18, DIM).to_corner(DR, buff=0.35)
        self.swap(title, warn, run_time=0.6)
        self.play(FadeIn(s, shift=UP * 0.3), run_time=0.8)
        self.wait(1.2)
        self.play(FadeIn(m, shift=UP * 0.3), run_time=0.8)
        self.wait(1.2)
        self.play(FadeIn(c, shift=UP * 0.3), run_time=0.8)
        self.drift("hardware", 0.97)
        self.end_seg("hardware")

        # ---- ecosystem: connected, with an explicit caveat
        self.begin("ecosystem")
        hub = card("GAME\nRELEASE", None, 2.8, 1.6, GOLD, 30).move_to([0, 0.3, 0])
        names = ["Consoles", "Graphics\ntechnology", "Digital\nplatforms", "Related\nservices"]
        pos = [[-4.6, 1.8, 0], [4.6, 1.8, 0], [-4.6, -1.5, 0], [4.6, -1.5, 0]]
        sats = VGroup(*[card(n, None, 2.8, 1.3, CYAN, 24).move_to(p) for n, p in zip(names, pos)])
        links = VGroup(*[DashedLine(hub.get_center(), s_.get_center(), color=DIM, stroke_width=3)
                         for s_ in sats])
        caveat = txt("Demand can be strengthened. Game revenue does not equal console-maker revenue.",
                     22, ORANGE, max_w=12.2).move_to([0, -3.3, 0])
        infra = txt("Infrastructure for interactive entertainment", 36, WHITE, True).to_edge(UP, buff=0.6)
        self.swap(links, hub, infra, run_time=0.8)
        self.play(LaggedStart(*[FadeIn(s_, scale=0.9) for s_ in sats], lag_ratio=0.8), run_time=4.0)
        self.play(FadeIn(caveat), run_time=0.8)
        self.drift("ecosystem", 0.97)
        self.end_seg("ecosystem")
