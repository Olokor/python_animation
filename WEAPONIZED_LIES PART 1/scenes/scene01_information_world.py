from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


class Scene01_InformationWorld(NarratedScene):
    SCENE_KEY = "s1"
    MOOD = "dark"

    def construct(self):
        self.mood("dark")
        self.wait(1.0)

        # --- phone in the darkness --------------------------------------
        ph = S.phone(5.3)
        self.camera.frame.scale(0.78)
        self.sfx("notify", -6)
        self.play(FadeIn(ph, scale=0.96), run_time=2.0)

        notes = [
            ("BREAKING NEWS", "Developing story. Tap for details", S.LIE),
            ("NEW SCIENTIFIC DISCOVERY", "Researchers say everything changes", S.TRUTH),
            ("MILLIONS OF PEOPLE BELIEVE THIS", "Are you one of them?", S.EMO),
            ("EXPERTS WARN OF DANGER", "What they are not telling you", S.VIOLET),
            ("SHOCKING NEW STATISTICS", "The numbers will surprise you", S.LIE),
        ]
        cards = VGroup()
        top = ph.screen.get_top() + DOWN * 1.75

        def vibrate():
            return Wiggle(ph, scale_value=1.0, rotation_angle=0.012 * TAU, n_wiggles=5)

        with self.say("s1_01") as tr:
            per = tr.duration / len(notes)
            for i, (a, b, c) in enumerate(notes):
                n = S.notification(a, b, c, width=2.3).move_to(top + DOWN * 0.68 * i)
                cards.add(n)
                self.sfx("buzz", -10)
                self.sfx("notify", -12)
                self.play(FadeIn(n, shift=DOWN * 0.25), vibrate(), run_time=min(0.6, per * 0.6))
                self.wait(max(0.05, per - 0.6))

        def mark(card, text):
            st = S.stamp(text, S.LIE, size=17, angle=-6)
            st.next_to(card, RIGHT, buff=0.35)
            return st

        stamps = VGroup()
        for sid, idx, text in (("s1_02", 0, "MISLEADING"), ("s1_03", 4, "MANIPULATED"), ("s1_04", 3, "NOT AN EXPERT")):
            with self.say(sid) as tr:
                st = mark(cards[idx], text)
                stamps.add(st)
                self.sfx("stamp", -6)
                self.play(cards[idx][0].animate.set_stroke(S.LIE, 2), FadeIn(st, scale=1.6), run_time=0.45)

        # --- camera moves in ---------------------------------------------
        with self.say("s1_05") as tr:
            self.play(self.camera.frame.animate.scale(0.66).move_to(ph.get_center() + DOWN * 0.3), run_time=tr.duration, rate_func=smooth)

        # --- you helped spread it ---------------------------------------
        with self.say("s1_06") as tr:
            share = S.pill("YOU SHARED THIS ↗", S.EMO, size=16).next_to(ph, UP, buff=0.12)
            self.play(self.camera.frame.animate.scale(1 / (0.66 * 0.78)).move_to(ORIGIN), FadeIn(share, scale=1.3), run_time=1.1)
            people = VGroup()
            angles = np.linspace(0, TAU, 11)[:-1]
            for k, a in enumerate(angles):
                p = S.person(S.INK_FAINT, 0.32, eyes=False).move_to(np.array([np.cos(a) * 5.2, np.sin(a) * 3.0, 0]))
                people.add(p)
            arrows = VGroup(*[Line(ph.get_center(), p.get_center(), stroke_color=S.EMO, stroke_width=2, stroke_opacity=0.6) for p in people])
            dots = VGroup(*[Dot(ph.get_center(), radius=0.06, color=S.EMO) for _ in people])
            self.sfx("whoosh", -10)
            self.play(LaggedStart(*[FadeIn(p, scale=0.6) for p in people], lag_ratio=0.06), run_time=0.8)
            self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.05),
                      LaggedStart(*[d.animate.move_to(p.get_center()) for d, p in zip(dots, people)], lag_ratio=0.05),
                      run_time=1.1)
            self.play(*[p.animate.set_color(S.EMO) for p in people], FadeOut(dots), run_time=0.5)

        # --- the phone becomes the world --------------------------------
        self.sfx("swell", -4)
        self.play(FadeOut(VGroup(people, arrows, share, stamps, cards)), run_time=0.6)
        screen = ph.screen.copy()
        self.add(screen)
        self.play(FadeOut(VGroup(*[m for m in ph if m is not ph.screen])), FadeOut(ph.screen), run_time=0.3)
        self.play(screen.animate.stretch_to_fit_width(config.frame_width * 2.2).stretch_to_fit_height(config.frame_height * 2.2).set_fill(S.BG, 0),
                  run_time=1.3, rate_func=rush_into)
        self.remove(screen)

        kinds = ["news", "post", "chart", "video", "article", "quote", "ad"]
        rng = np.random.default_rng(11)
        world = VGroup()
        for i in range(30):
            c = S.card(kinds[i % len(kinds)], seed=i).scale(rng.uniform(0.45, 0.85))
            c.move_to([rng.uniform(-11, 11), rng.uniform(-6, 6), 0])
            c.set_opacity(rng.uniform(0.45, 0.95))
            world.add(c)
        parts = VGroup(*[Dot([rng.uniform(-11, 11), rng.uniform(-6.5, 6.5), 0], radius=rng.uniform(0.012, 0.035),
                              color=rng.choice([S.TRUTH, S.EMO, S.INK_DIM, S.LIE]), fill_opacity=rng.uniform(0.35, 0.9)) for _ in range(170)])
        vel = rng.normal(0, 1, (len(parts), 3)) * 0.35
        vel[:, 2] = 0

        def flow(m, dt):
            for d, v in zip(m, vel):
                d.shift(v * dt)

        parts.add_updater(flow)
        for i, c in enumerate(world):
            c.add_updater(S.drift_updater(0.12, seed=i))

        with self.say("s1_07") as tr:
            self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in world], lag_ratio=0.03), FadeIn(parts), run_time=2.0)
            self.play(self.camera.frame.animate.scale(0.75).shift(RIGHT * 1.6 + UP * 0.6), run_time=tr.duration - 2.0, rate_func=smooth)

        # --- contradictions ---------------------------------------------
        safe = S.headline_card("IT'S COMPLETELY SAFE", S.TRUTH, w=4.3, accent=S.TRUTH)
        danger = S.headline_card("IT'S EXTREMELY DANGEROUS", S.LIE, w=4.3, accent=S.LIE)
        f = self.camera.frame
        safe.move_to(f.get_center() + LEFT * 2.6 + UP * 1.2).scale(0.75)
        danger.move_to(f.get_center() + RIGHT * 2.6 + UP * 1.2).scale(0.75)

        def chart(up=True, color=S.TRUTH):
            ax = Axes(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=2.6, y_length=1.6, tips=False,
                      axis_config={"stroke_color": S.INK_DIM, "stroke_width": 2, "include_ticks": False})
            fn = (lambda x: 0.8 + 0.75 * x) if up else (lambda x: 5.3 - 0.75 * x)
            g = ax.plot(fn, x_range=[0, 6], color=color, stroke_width=5)
            box = RoundedRectangle(corner_radius=0.1, width=3.2, height=2.2, stroke_color=S.LINE, fill_color=S.BG_CARD, fill_opacity=0.97)
            return VGroup(box, ax.move_to(box), g.shift(box.get_center() - ax.get_center())), g
        ch_up, g_up = chart(True, S.TRUTH)
        ch_dn, g_dn = chart(False, S.LIE)
        ch_up.scale(0.75).move_to(f.get_center() + LEFT * 2.6 + DOWN * 1.1)
        ch_dn.scale(0.75).move_to(f.get_center() + RIGHT * 2.6 + DOWN * 1.1)
        self.sfx("pop", -8)
        self.play(FadeIn(safe, shift=RIGHT * 0.3), run_time=0.6)
        self.sfx("pop", -8)
        self.play(FadeIn(danger, shift=LEFT * 0.3), run_time=0.6)
        self.play(FadeIn(ch_up[0]), FadeIn(ch_up[1]), Create(ch_up[2]), FadeIn(ch_dn[0]), FadeIn(ch_dn[1]), Create(ch_dn[2]), run_time=1.6)
        vs = S.T("vs", 30, S.INK_DIM, weight=BOLD).move_to(f.get_center() + UP * 1.2)
        vs2 = vs.copy().move_to(f.get_center() + DOWN * 1.1)
        self.play(FadeIn(vs), FadeIn(vs2), run_time=0.4)
        self.wait(1.2)

        # --- freeze ------------------------------------------------------
        for m in [parts, *world]:
            m.clear_updaters()
        self.sfx("freeze", -4)
        self.play(*[m.animate.set_opacity(0.12) for m in [*world, parts, safe, danger, ch_up, ch_dn, vs, vs2]],
                  self.camera.frame.animate.scale(1 / 0.75).move_to(ORIGIN), run_time=1.0)
        self.play(*[FadeOut(m) for m in [*world, parts, safe, danger, ch_up, ch_dn, vs, vs2]], run_time=0.6)

        info = S.H("INFORMATION", 92, S.INK)
        neq = S.H("≠", 92, S.INK_DIM)
        truth = S.H("TRUTH", 92, S.INK)
        row = VGroup(info, neq, truth).arrange(RIGHT, buff=0.5)
        S.fit(row)
        self.sfx("impact", -2)
        self.play(FadeIn(info, shift=RIGHT * 0.3), FadeIn(neq), FadeIn(truth, shift=LEFT * 0.3), run_time=1.0)
        self.wait(0.8)
        halo = S.glow(truth, S.TRUTH, layers=8, spread=0.06, opacity=0.2)
        self.play(info.animate.set_opacity(0.18), truth.animate.set_color(S.TRUTH), FadeIn(halo), run_time=2.2)
        self.wait(1.5)
        self.play(FadeOut(VGroup(info, neq, halo)), truth.animate.scale(0.4).set_opacity(0), run_time=1.0)

        # --- title ---------------------------------------------------------
        motes = VGroup(*[Dot([rng.uniform(-7.5, 7.5), rng.uniform(-4.2, 4.2), 0], radius=rng.uniform(0.01, 0.03), color=S.TRUTH,
                             fill_opacity=rng.uniform(0.2, 0.7)) for _ in range(70)])
        up_v = rng.uniform(0.05, 0.22, len(motes))
        motes.add_updater(lambda m, dt: [d.shift(UP * v * dt) for d, v in zip(m, up_v)])
        presents = S.spaced("MINDSCOPE  PRESENTS", 26, S.INK_DIM, weight=MEDIUM)
        title1 = S.H("THE AGE OF", 54, S.INK_DIM, weight=MEDIUM)
        title2 = S.H("WEAPONIZED LIES", 108, S.INK, weight=HEAVY)
        S.fit(title2, S.SAFE_W - 0.6)
        lies_color = title2[10:]
        sub = S.T("How to Tell What's True in a World Full of Information", 28, S.INK_DIM, weight=LIGHT)
        block = VGroup(presents, title1, title2, sub).arrange(DOWN, buff=0.32)
        block[1].shift(UP * 0.05)
        self.add(motes)
        self.play(FadeIn(motes), FadeIn(presents, shift=UP * 0.2), run_time=1.4)
        self.sfx("impact", 0)
        self.play(FadeIn(title1, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(title2, scale=1.08), run_time=0.9)
        halo2 = S.glow(lies_color, S.LIE, layers=6, spread=0.05, opacity=0.2)
        self.play(lies_color.animate.set_color(S.LIE), FadeIn(halo2), FadeIn(sub, shift=UP * 0.15), run_time=1.2)
        self.wait(3.2)
        motes.clear_updaters()
        self.play(FadeOut(VGroup(presents, title1, title2, sub, halo2, motes)), run_time=1.2)
        self.wait(0.5)
