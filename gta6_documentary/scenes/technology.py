import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scenes.common import *  # noqa: E402,F401,F403

TEX = ("#6B3BD6", "#4B1FA6", "#35157A")      # textured faces
LIT = ("#C9A8FF", "#6B3BD6", "#35157A")      # lit faces (bright top)


class Technology(DocScene):
    chapter = "technology"

    def construct(self):
        # ---- open
        self.begin("open")
        head = chapter_card("CHAPTER 2", "THE TECHNOLOGY", "That builds a virtual world")
        stars = starfield(50, 6)
        self.play(FadeIn(stars), FadeIn(head[0]), run_time=0.8)
        self.play(Write(head[1]), run_time=1.6)
        self.play(FadeIn(head[2], shift=UP * 0.2), run_time=0.8)
        self.drift("open", 0.95)
        self.end_seg("open")

        # ---- system: everything is represented digitally
        self.begin("system")
        cubes = VGroup(*[iso_cube(0.8 + 0.1 * (i % 3), (None, None, None), wire=True)
                         for i in range(5)]).arrange(RIGHT, buff=0.9).move_to([0, 1.2, 0])
        names = ["Buildings", "Vehicles", "Characters", "Light", "Shadows", "Effects"]
        chips = chip_row(names, w=1.9, h=0.8, color=CYAN, size=22).move_to([0, -1.8, 0])
        cap = txt("An enormous computational system", 40, WHITE, True).to_edge(UP, buff=0.7)
        self.swap(cap, cubes, run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.5),
                  run_time=3.5)
        self.play(*[cu.animate.set_fill(PURPLE, opacity=0.5) for cu in cubes], run_time=1.5)
        self.drift("system", 0.97)
        self.end_seg("system")

        # ---- gpu: how a 3D scene becomes a rendered frame
        self.begin("gpu")
        cards, arrows = flow_row(["3D scene\n(polygons)", "Textures", "Lighting", "Shadows",
                                  "Final frame"], w=2.3, h=1.3, color=CYAN, size=22)
        VGroup(cards, arrows).move_to([0, -1.9, 0])
        shapes = [
            iso_cube(0.7, (None, None, None), wire=True),
            iso_cube(0.7, TEX, wire=False),
            iso_cube(0.7, LIT, wire=False),
        ]
        c3 = iso_cube(0.7, LIT, wire=False)
        shadow = Ellipse(width=1.7, height=0.4, stroke_width=0, fill_color=BLACK, fill_opacity=0.7)
        c3_group = VGroup(c3, shadow)
        c4 = iso_cube(0.5, LIT, wire=False)
        screen = RoundedRectangle(corner_radius=0.1, width=2.0, height=1.3, stroke_color=WHITE,
                                  stroke_width=3, fill_color=NAVY, fill_opacity=1)
        c4_group = VGroup(screen, c4)
        stage = shapes + [c3_group, c4_group]
        for i, s in enumerate(stage):
            s.move_to([cards[i].get_center()[0], 1.0, 0])
        shadow.move_to(c3.get_bottom() + DOWN * 0.05)
        c4.move_to(screen.get_center())
        head = txt("From polygons to pixels", 44, WHITE, True).to_edge(UP, buff=0.6)
        self.swap(head, run_time=0.6)
        for i in range(5):
            anims = [FadeIn(cards[i], shift=UP * 0.2), FadeIn(stage[i], shift=UP * 0.2)]
            if i > 0:
                anims.append(GrowArrow(arrows[i - 1]))
            self.play(*anims, run_time=0.8)
            self.wait(1.2)
        self.drift("gpu", 0.97)
        self.end_seg("gpu")

        # ---- parallel: CPU versus GPU
        self.begin("parallel")
        cpu = VGroup(*[Square(side_length=1.0, stroke_color=ORANGE, stroke_width=3,
                              fill_color=PANEL, fill_opacity=1) for _ in range(4)])
        cpu.arrange_in_grid(rows=2, cols=2, buff=0.2).move_to([-3.6, 0.3, 0])
        gpu = VGroup(*[Square(side_length=0.35, stroke_color=CYAN, stroke_width=1,
                              fill_color=PANEL, fill_opacity=1) for _ in range(40)])
        gpu.arrange_in_grid(rows=5, cols=8, buff=0.08).move_to([3.3, 0.3, 0])
        t_cpu = txt("CPU", 44, ORANGE, True).next_to(cpu, UP, buff=0.5)
        t_gpu = txt("GPU", 44, CYAN, True).next_to(gpu, UP, buff=0.5)
        d_cpu = txt("A few powerful cores\nbroad range of tasks", 24, DIM).next_to(cpu, DOWN, buff=0.5)
        d_gpu = txt("Thousands of simpler cores\nmany similar calculations", 24, DIM).next_to(gpu, DOWN, buff=0.5)
        note = txt("Simplified illustration", 18, DIM).to_corner(DR, buff=0.35)
        self.swap(t_cpu, t_gpu, cpu, gpu, d_cpu, d_gpu, note, run_time=0.8)
        self.wait(1.0)
        self.play(
            LaggedStart(*[FadeToColor(c, ORANGE) for c in cpu], lag_ratio=1.0, run_time=4.0),
            AnimationGroup(*[FadeToColor(c, CYAN) for c in gpu], run_time=0.8),
        )
        one = txt("one after another", 26, ORANGE, True).next_to(d_cpu, DOWN, buff=0.25)
        many = txt("all at once", 26, CYAN, True).next_to(d_gpu, DOWN, buff=0.25)
        self.play(FadeIn(one), FadeIn(many), run_time=0.6)
        self.drift("parallel", 0.97)
        self.end_seg("parallel")

        # ---- physics: bouncing object
        self.begin("physics")
        floor = Line([-6, -1.5, 0], [6, -1.5, 0], stroke_color=PURPLE, stroke_width=4)
        pts = []
        for u in np.linspace(0, 1, 140):
            pts.append([-5 + 10 * u, -1.3 + 3.2 * np.exp(-1.5 * u) * abs(np.cos(3 * np.pi * u)), 0])
        path = VMobject(stroke_color=DIM, stroke_width=2, stroke_opacity=0.6)
        path.set_points_as_corners(pts)
        ball = Dot(pts[0], radius=0.2, color=GOLD)
        chips = chip_row(["Forces", "Collisions", "Momentum"], w=2.6, h=0.8, color=PURPLE,
                         size=24).move_to([0, -2.7, 0])
        head = txt("Physics simulation", 44, WHITE, True).to_edge(UP, buff=0.6)
        self.swap(head, floor, ball, run_time=0.6)
        self.play(Create(path), run_time=0.8)
        self.play(MoveAlongPath(ball, path), FadeIn(chips), run_time=5.0, rate_func=linear)
        self.drift("physics", 0.97)
        self.end_seg("physics")

        # ---- animation: a walking character
        self.begin("animation")
        tr = ValueTracker(0)
        walker = always_redraw(lambda: stick(0.5 * np.sin(tr.get_value()))
                               .shift(RIGHT * (tr.get_value() * 0.35 - 3.5) + DOWN * 0.1))
        ground = Line([-6, -1.0, 0], [6, -1.0, 0], stroke_color=PURPLE, stroke_width=4)
        chips = chip_row(["Motion capture", "Procedural animation"], w=3.6, h=0.8, color=CYAN,
                         size=24).move_to([0, -2.6, 0])
        head = txt("Characters that move naturally", 44, WHITE, True).to_edge(UP, buff=0.6)
        self.swap(head, ground, run_time=0.6)
        self.add(walker)
        self.play(tr.animate.set_value(20), FadeIn(chips), run_time=6.0, rate_func=linear)
        walker.clear_updaters()
        self.drift("animation", 0.97)
        self.end_seg("animation")

        # ---- lighting: moving light and shadow
        self.begin("lighting")
        cube = iso_cube(1.3, LIT, wire=False).move_to([0, 0.0, 0])
        shadow = Ellipse(width=2.8, height=0.6, stroke_width=0, fill_color=BLACK,
                         fill_opacity=0.75).move_to(cube.get_bottom() + DOWN * 0.1 + RIGHT * 1.4)
        ground = Line([-6, cube.get_bottom()[1] - 0.1, 0], [6, cube.get_bottom()[1] - 0.1, 0],
                      stroke_color=PURPLE, stroke_width=3)
        light = sun_disc(0.35).move_to([-4.5, 2.5, 0])
        beam = always_redraw(lambda: Line(light.get_center(), cube.get_top(), stroke_color=GOLD,
                                          stroke_width=2, stroke_opacity=0.45))
        chips = chip_row(["Reflections", "Shadows", "Atmosphere"], w=2.6, h=0.8, color=GOLD,
                         size=24).move_to([0, -2.8, 0])
        self.swap(ground, shadow, cube, light, beam, run_time=0.8)
        self.play(light.animate.move_to([4.5, 2.5, 0]), shadow.animate.shift(LEFT * 2.8),
                  FadeIn(chips), run_time=5.0, rate_func=ease_in_out_sine)
        beam.clear_updaters()
        self.drift("lighting", 0.97)
        self.end_seg("lighting")

        # ---- npc: a simple decision tree
        self.begin("npc")
        root = card("Hears sirens?", None, 3.2, 1.0, CYAN, 26).move_to([0, 1.9, 0])
        yes = card("Yes: take cover", None, 3.2, 1.0, ORANGE, 24).move_to([-3.3, 0.2, 0])
        no = card("No: keep walking", None, 3.2, 1.0, PURPLE, 24).move_to([3.3, 0.2, 0])
        l1 = Line(root.get_bottom(), yes.get_top(), stroke_color=DIM, stroke_width=3)
        l2 = Line(root.get_bottom(), no.get_top(), stroke_color=DIM, stroke_width=3)
        tags = chip_row(["Decision trees", "Behaviour trees", "Navigation"], w=3.0, h=0.8,
                        color=CYAN, size=22).move_to([0, -1.9, 0])
        believable = txt("Programmed behaviour that feels believable", 34, GOLD, True).move_to([0, -3.1, 0])
        self.swap(root, run_time=0.6)
        self.play(Create(l1), Create(l2), FadeIn(yes), FadeIn(no), run_time=1.0)
        self.wait(1.5)
        self.play(Indicate(yes, color=ORANGE), run_time=1.0)
        self.wait(1.0)
        self.play(Indicate(no, color=PURPLE), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tags], lag_ratio=0.6), run_time=2.5)
        self.play(FadeIn(believable), run_time=0.8)
        self.drift("npc", 0.97)
        self.end_seg("npc")

        # ---- distinction: realistic is not intelligent, NPC is not generative AI
        self.begin("distinction")
        a1 = card("Realistic-looking\ncharacter", None, 4.2, 1.2, CYAN, 24)
        m1 = txt("is not necessarily", 26, ORANGE, True)
        b1 = card("Intelligent\ncharacter", None, 4.2, 1.2, PURPLE, 24)
        a2 = card("Sophisticated\nNPC", None, 4.2, 1.2, CYAN, 24)
        m2 = txt("does not mean", 26, ORANGE, True)
        b2 = card("Generative AI", None, 4.2, 1.2, PURPLE, 24)
        r1 = VGroup(a1, m1, b1).arrange(RIGHT, buff=0.4).move_to([0, 2.2, 0])
        r2 = VGroup(a2, m2, b2).arrange(RIGHT, buff=0.4).move_to([0, 0.5, 0])
        parts = []
        for i, nme in enumerate(["Graphics", "Physics", "Animation", "Sound", "Behaviour"]):
            if i:
                parts.append(txt("+", 34, DIM, True))
            parts.append(card(nme, None, 1.9, 0.9, GOLD, 22))
        mix = VGroup(*parts).arrange(RIGHT, buff=0.2)
        fit(mix, 12.8)
        mix.move_to([0, -1.5, 0])
        res = txt("= one coherent experience", 38, GOLD, True).move_to([0, -2.9, 0])
        self.swap(r1, run_time=0.6)
        self.wait(2.0)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
        self.play(FadeIn(mix, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(res), run_time=0.8)
        self.drift("distinction", 0.97)
        self.end_seg("distinction")
