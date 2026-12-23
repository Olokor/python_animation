from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


class Scene09_Conclusion(NarratedScene):
    SCENE_KEY = "s9"
    MOOD = "resolve"

    def construct(self):
        self.mood("resolve")
        rng = np.random.default_rng(21)

        # ---------------- the information world returns ------------------------
        kinds = ["news", "post", "chart", "video", "article", "quote", "ad"]
        world = VGroup()
        for i in range(24):
            c = S.card(kinds[i % 7], seed=i + 40).scale(rng.uniform(0.5, 0.75))
            c.move_to([rng.uniform(-6.6, 6.6), rng.uniform(-3.4, 3.4), 0])
            world.add(c)
        parts = VGroup(*[Dot([rng.uniform(-7.5, 7.5), rng.uniform(-4.2, 4.2), 0], radius=rng.uniform(0.012, 0.03),
                              color=rng.choice([S.TRUTH, S.EMO, S.INK_DIM]), fill_opacity=rng.uniform(0.3, 0.8)) for _ in range(110)])
        vel = rng.normal(0, 1, (len(parts), 3)) * 0.25
        vel[:, 2] = 0
        parts.add_updater(lambda m, dt: [d.shift(v * dt) for d, v in zip(m, vel)])
        for i, c in enumerate(world):
            c.add_updater(S.drift_updater(0.08, seed=i + 7))
        with self.say("s9_01") as tr:
            self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in world], lag_ratio=0.04), FadeIn(parts), run_time=tr.duration)
        with self.say("s9_02") as tr:
            self.play(self.camera.frame.animate.scale(0.92), run_time=tr.duration, rate_func=smooth)

        # ---------------- the investigator walks in --------------------------
        man = S.silhouette(s=0.9).move_to(LEFT * 8.5 + DOWN * 1.0)
        with self.say("s9_03") as tr:
            self.play(man.animate.move_to(LEFT * 0.4 + DOWN * 1.0), run_time=tr.duration * 0.8, rate_func=smooth)
        for m in [parts, *world]:
            m.clear_updaters()

        # sort into four columns
        cats = [("EVIDENCE", S.TRUTH), ("UNSUPPORTED CLAIMS", S.LIE), ("QUESTIONS", S.VIOLET), ("VERIFIABLE", S.OK)]
        cx = [-5.1, -1.7, 1.7, 5.1]
        heads = VGroup(*[S.pill(t, c, 18) for t, c in cats])
        for h, x in zip(heads, cx):
            h.move_to([x, 3.0, 0])
        with self.say("s9_04") as tr:
            self.play(self.camera.frame.animate.scale(1 / 0.92), man.animate.scale(0.75).move_to(DOWN * 2.6), FadeOut(parts), run_time=1.0)
            self.play(FadeIn(heads, lag_ratio=0.2), run_time=0.8)
        verbs = VGroup(*[S.T(v, 24, c, weight=BOLD) for v, c in zip(["question", "investigate", "evaluate", "learn"], [S.VIOLET, S.TRUTH, S.EMO, S.OK])])
        verbs.arrange(RIGHT, buff=0.6).move_to([3.3, -2.9, 0])
        with self.say("s9_05") as tr:
            anims = []
            counts = [0, 0, 0, 0]
            for i, c in enumerate(world):
                k = i % 4
                col_i = counts[k]; counts[k] += 1
                tgt = [cx[k] + (col_i % 2 - 0.5) * 1.35, 2.2 - (col_i // 2) * 0.95, 0]
                anims.append(c.animate.scale_to_fit_width(1.15).move_to(tgt))
            self.play(LaggedStart(*anims, lag_ratio=0.03), run_time=tr.duration * 0.55)
            self.play(LaggedStart(*[FadeIn(v, shift=UP * 0.15) for v in verbs], lag_ratio=0.3), run_time=tr.duration * 0.35)

        # ---------------- coming episodes ------------------------------------
        self.play(FadeOut(VGroup(world, heads, verbs, man)), run_time=0.6)
        eps = [("NUMBERS", "how they mislead", S.EMO), ("ARGUMENTS", "how they manipulate", S.LIE),
               ("SCIENCE", "how reasoning works", S.TRUTH), ("BETTER THINKING", "how to get there", S.OK)]
        tiles = VGroup()
        for i, (t, sub, c) in enumerate(eps):
            box = RoundedRectangle(corner_radius=0.16, width=3.0, height=2.1, stroke_color=c, stroke_width=2.5, fill_color=c, fill_opacity=0.06)
            n = S.T(f"EP {i + 2:02d}", 16, c, weight=BOLD)
            tt = S.T(t, 26, S.INK, weight=BOLD)
            ss = S.T(sub, 17, S.INK_DIM)
            inner = VGroup(n, tt, ss).arrange(DOWN, buff=0.15)
            if inner.width > 2.7:
                inner.scale_to_fit_width(2.7)
            tiles.add(VGroup(box, inner.move_to(box)))
        tiles.arrange(RIGHT, buff=0.3)
        coming = S.spaced("COMING UP ON MINDSCOPE", 22, S.INK_DIM, weight=BOLD).next_to(tiles, UP, buff=0.6)
        with self.say("s9_06") as tr:
            self.play(FadeIn(coming), run_time=0.6)
            per = (tr.duration - 0.6) / 4
            for t in tiles:
                self.sfx("tick", -12)
                self.play(FadeIn(t, shift=UP * 0.3), run_time=min(0.6, per))
                self.wait(max(0.05, per - 0.6))
        self.play(FadeOut(VGroup(tiles, coming)), run_time=0.6)

        # ---------------- the skill ------------------------------------------
        lens = S.magnifier(1.3, S.TRUTH).shift(LEFT * 0.2)
        skill = S.T("recognizing the truth", 36, S.TRUTH, weight=BOLD).next_to(lens, DOWN, buff=0.6)
        bg_cards = VGroup(*[S.card(kinds[i % 7], seed=i + 90).scale(0.55).move_to([rng.uniform(-6, 6), rng.uniform(-3, 3), 0]).set_opacity(0.25) for i in range(12)])
        with self.say("s9_07") as tr:
            self.play(FadeIn(bg_cards), run_time=0.8)
            self.play(FadeIn(lens, scale=0.8), run_time=0.9)
            self.play(FadeIn(skill, shift=UP * 0.2), *[c.animate.set_opacity(0.1) for c in bg_cards], run_time=1.0)
        self.play(FadeOut(VGroup(lens, skill, bg_cards)), run_time=0.6)

        l1 = S.H("Don't just believe what you see.", 54, S.INK_DIM)
        l2 = S.H("Learn how to think about what you see.", 54, S.INK)
        S.fit(l2)
        VGroup(l1, l2).arrange(DOWN, buff=0.45)
        with self.say("s9_08") as tr:
            self.play(FadeIn(l1, shift=UP * 0.2), run_time=1.0)
        with self.say("s9_09") as tr:
            self.play(FadeIn(l2, shift=UP * 0.2), run_time=1.0)
            think = l2[10:15]  # "think" (Text drops spaces)
            h = S.glow(think, S.TRUTH, layers=5, spread=0.03, opacity=0.14)
            self.play(think.animate.set_color(S.TRUTH), FadeIn(h), run_time=0.8)
        self.play(FadeOut(VGroup(l1, l2, h)), run_time=0.7)

        # ---------------- logo ------------------------------------------------
        logo = S.mindscope_logo(1.25).shift(UP * 0.9)
        word = S.H("MINDSCOPE", 84, S.INK, weight=HEAVY).next_to(logo, DOWN, buff=0.5)
        tag = S.spaced("EXPLORE IDEAS. UNDERSTAND THE WORLD.", 24, S.TRUTH, weight=BOLD).next_to(word, DOWN, buff=0.35)
        with self.say("s9_10") as tr:
            self.sfx("impact", -4)
            self.play(Create(logo[0]), GrowFromCenter(logo[2]), run_time=0.9)
            self.play(Create(logo[1]), FadeIn(logo[3]), Create(logo[4]), FadeIn(word, shift=UP * 0.2), run_time=0.9)
        with self.say("s9_11") as tr:
            self.play(FadeIn(tag, shift=UP * 0.15), run_time=0.9)

        # ---------------- subscribe -------------------------------------------
        grp = VGroup(logo, word, tag)
        self.play(grp.animate.scale(0.7).shift(UP * 0.8), run_time=0.8)
        btn_box = RoundedRectangle(corner_radius=0.32, width=3.6, height=0.8, stroke_width=0, fill_color="#E62E3F", fill_opacity=1)
        btn_t = S.T("SUBSCRIBE", 28, WHITE, weight=BOLD).move_to(btn_box)
        btn = VGroup(btn_box, btn_t).next_to(grp, DOWN, buff=0.7)
        bell = VGroup(Arc(radius=0.22, start_angle=0, angle=PI, stroke_color=S.INK, stroke_width=4),
                      Line(LEFT * 0.22, LEFT * 0.3 + DOWN * 0.3, stroke_color=S.INK, stroke_width=4),
                      Line(RIGHT * 0.22, RIGHT * 0.3 + DOWN * 0.3, stroke_color=S.INK, stroke_width=4),
                      Line(LEFT * 0.36 + DOWN * 0.3, RIGHT * 0.36 + DOWN * 0.3, stroke_color=S.INK, stroke_width=4),
                      Dot(DOWN * 0.42, radius=0.06, color=S.INK)).next_to(btn, RIGHT, buff=0.45)
        cursor = Polygon([0, 0, 0], [0, -0.55, 0], [0.14, -0.42, 0], [0.26, -0.66, 0], [0.34, -0.62, 0], [0.22, -0.38, 0], [0.4, -0.38, 0],
                         stroke_color=BLACK, stroke_width=2, fill_color=WHITE, fill_opacity=1).move_to(btn.get_center() + RIGHT * 3 + DOWN * 1.5)
        self.play(FadeIn(btn, scale=0.9), FadeIn(bell), run_time=0.6)
        self.play(FadeIn(cursor), run_time=0.2)
        self.play(cursor.animate.move_to(btn.get_center() + RIGHT * 0.25 + DOWN * 0.25), run_time=0.8, rate_func=smooth)
        self.sfx("click", -4)
        self.play(btn.animate.scale(0.93), rate_func=there_and_back, run_time=0.25)
        done = VGroup(RoundedRectangle(corner_radius=0.32, width=3.6, height=0.8, stroke_width=0, fill_color="#2A3146", fill_opacity=1),
                      S.T("SUBSCRIBED", 28, S.INK_DIM, weight=BOLD)).move_to(btn)
        done[1].move_to(done[0])
        self.play(Transform(btn, done), run_time=0.4)
        self.play(cursor.animate.move_to(bell.get_center() + RIGHT * 0.1 + DOWN * 0.1), run_time=0.6)
        self.sfx("notify", -8)
        bell.set_color(S.EMO)
        self.play(Wiggle(bell, scale_value=1.15, rotation_angle=0.08 * TAU), run_time=0.8)
        self.play(FadeOut(cursor), run_time=0.3)
        self.wait(2.5)
        self.play(FadeOut(VGroup(grp, btn, bell)), run_time=1.6)
        self.wait(1.2)
