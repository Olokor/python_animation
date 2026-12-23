from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


class Scene06_HumanPsychology(NarratedScene):
    SCENE_KEY = "s6"
    MOOD = "soft"

    def construct(self):
        self.mood("soft")
        self.chapter("PART FIVE", "Why Our Brains Are Vulnerable")

        br = S.brain(1.25, S.TRUTH).move_to(RIGHT * 0.6 + UP * 0.2)
        with self.say("s6_01") as tr:
            self.play(Create(br.outline), FadeIn(br[0]), run_time=1.6)
            self.play(Create(br[4]), FadeIn(br[1]), FadeIn(br[2]), run_time=1.2)
        with self.say("s6_02") as tr:
            self.play(br.animate.scale(1.04), rate_func=there_and_back, run_time=1.2)

        # ---------------- inputs ---------------------------------------------
        srcs = ["FRIENDS", "FAMILY", "NEWS", "EXPERTS", "SOCIAL MEDIA"]
        cols = [S.EMO, S.EMO, S.TRUTH, S.TRUTH, S.VIOLET]
        ys = [2.6, 1.3, 0.0, -1.3, -2.6]
        tags = VGroup(*[S.pill(t, c, 18) for t, c in zip(srcs, cols)])
        for t, y in zip(tags, ys):
            t.move_to([-5.4, y, 0])
        rng = np.random.default_rng(5)
        inner = [br.get_center() + np.array([rng.uniform(-1.7, 1.9), rng.uniform(-1.0, 1.2), 0]) for _ in range(14)]
        knodes = VGroup(*[Dot(p, radius=0.08, color=S.TRUTH) for p in inner])
        klinks = VGroup()
        for i, p in enumerate(inner):
            d = [np.linalg.norm(p - q) for q in inner]
            for j in np.argsort(d)[1:3]:
                if i < j:
                    klinks.add(Line(p, inner[j], stroke_color=S.TRUTH, stroke_width=1.6, stroke_opacity=0.6))

        def stream(tag, target, color):
            path = ArcBetweenPoints(tag.get_right(), target, angle=-0.3)
            d = Dot(tag.get_right(), radius=0.07, color=color)
            return d, path

        with self.say("s6_03") as tr:
            self.play(br.animate.shift(RIGHT * 0.8), LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tags[:2]], lag_ratio=0.3), run_time=1.0)
        knodes.shift(RIGHT * 0.8); klinks.shift(RIGHT * 0.8)
        inner = [p + RIGHT * 0.8 for p in inner]
        with self.say("s6_04") as tr:
            self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tags[2:]], lag_ratio=0.3), run_time=1.0)
        with self.say("s6_05") as tr:
            per = tr.duration / 7
            k = 0
            for rep in range(7):
                anims = []
                dots = []
                for ti, t in enumerate(tags):
                    if (rep + ti) % 2 == 0 and k < len(inner):
                        d, path = stream(t, inner[k], cols[ti])
                        dots.append((d, k))
                        anims.append(MoveAlongPath(d, path))
                        k += 1
                if anims:
                    self.add(*[d for d, _ in dots])
                    self.play(*anims, run_time=per * 0.8)
                    self.remove(*[d for d, _ in dots])
                    self.add(*[knodes[i] for _, i in dots])
            rest = [knodes[i] for i in range(k, len(knodes))]
            self.play(*[FadeIn(r, scale=0.4) for r in rest], Create(klinks), run_time=0.6)
        useful = S.pill("INCREDIBLY USEFUL", S.OK, 22).next_to(br, UP, buff=0.3)
        with self.say("s6_06") as tr:
            self.play(knodes.animate.set_color(S.OK), klinks.animate.set_stroke(S.OK), FadeIn(useful, shift=DOWN * 0.2), run_time=1.0)
            self.play(knodes.animate.set_color(S.TRUTH), klinks.animate.set_stroke(S.TRUTH), run_time=0.6)

        # ---------------- verify everything? exhausting ------------------------
        self.play(FadeOut(useful), VGroup(br, knodes, klinks).animate.scale(0.55).to_edge(RIGHT, buff=0.6), FadeOut(tags), run_time=0.8)
        grid = VGroup(*[Square(0.26, stroke_color=S.INK_FAINT, stroke_width=1.5) for _ in range(180)]).arrange_in_grid(9, 20, buff=0.1).move_to(LEFT * 1.6 + UP * 0.3)
        checks = VGroup(*[S.check_mark(S.OK, 0.2, 3).move_to(sq) for sq in grid])
        ctr = ValueTracker(0)
        cnt = always_redraw(lambda: S.T(f"checked: {int(ctr.get_value())} of ∞", 24, S.INK_DIM).next_to(grid, DOWN, buff=0.35))
        with self.say("s6_07") as tr:
            self.play(FadeIn(grid, lag_ratio=0.005), FadeIn(cnt), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(c) for c in checks[:14]], lag_ratio=0.5), ctr.animate.set_value(14), run_time=tr.duration - 1.0)

        bat = RoundedRectangle(corner_radius=0.08, width=1.5, height=0.7, stroke_color=S.INK, stroke_width=3)
        nub = Rectangle(width=0.1, height=0.28, stroke_width=0, fill_color=S.INK, fill_opacity=1).next_to(bat, RIGHT, buff=0.02)
        lvl = ValueTracker(1.0)
        fill = always_redraw(lambda: Rectangle(width=max(0.02, 1.32 * lvl.get_value()), height=0.52, stroke_width=0,
                                               fill_color=interpolate_color(ManimColor(S.LIE), ManimColor(S.OK), lvl.get_value()), fill_opacity=1)
                             .move_to(bat.get_left() + RIGHT * 0.09, aligned_edge=LEFT))
        battery = VGroup(bat, nub).next_to(grid, UP, buff=0.35).align_to(grid, RIGHT)
        with self.say("s6_08") as tr:
            self.add(battery, fill)
            self.play(lvl.animate.set_value(0.05), run_time=tr.duration * 0.8)
        fill.clear_updaters(); cnt.clear_updaters()
        self.play(FadeOut(VGroup(grid, checks[:14], cnt, battery, fill)), VGroup(br, knodes, klinks).animate.scale(1 / 0.55).move_to(RIGHT * 0.9 + UP * 0.2), run_time=0.9)
        inner = [n.get_center() for n in knodes]

        # ---------------- the false particle -----------------------------------
        social = S.pill("SOCIAL MEDIA", S.VIOLET, 18).move_to([-5.4, -1.8, 0])
        red_target = br.get_center() + LEFT * 0.3 + DOWN * 0.15
        red = Dot(social.get_right(), radius=0.13, color=S.LIE).set_z_index(5)
        with self.say("s6_09") as tr:
            self.play(FadeIn(social, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(tr.duration * 0.35)
            self.add(red)
            self.sfx("pulse_hit", -8)
            self.play(MoveAlongPath(red, ArcBetweenPoints(social.get_right(), red_target, angle=-0.4)), run_time=1.4)
            self.play(Flash(red, color=S.LIE, line_length=0.25), run_time=0.6)

        story = S.T("STORY-BUILDING MODE", 22, S.EMO, weight=BOLD).next_to(br, UP, buff=0.25)
        with self.say("s6_10") as tr:
            self.play(FadeOut(social), FadeIn(story, shift=DOWN * 0.2), knodes.animate.set_opacity(0.5), klinks.animate.set_stroke(opacity=0.25), run_time=1.0)

        # build a convincing web from the red node
        order = np.argsort([np.linalg.norm(p - red_target) for p in inner])[:9]
        web = VGroup(*[Line(red_target, inner[i], stroke_color=S.EMO, stroke_width=3) for i in order])
        web2 = VGroup(*[Line(inner[order[i]], inner[order[(i + 2) % len(order)]], stroke_color=S.EMO, stroke_width=2, stroke_opacity=0.7) for i in range(len(order))])
        because = ["because…", "which means…", "so obviously…", "that explains…"]
        bl = VGroup(*[S.T(b, 18, S.EMO, slant=ITALIC) for b in because])
        bpos = [UL * 1.9 + LEFT * 1.2, UR * 1.9 + RIGHT * 1.6, DL * 1.8 + LEFT * 1.4, DR * 1.8 + RIGHT * 1.6]
        for b, p in zip(bl, bpos):
            b.move_to(br.get_center() + p)
        with self.say("s6_11") as tr:
            self.play(LaggedStart(*[Create(l) for l in web], lag_ratio=0.15), *[knodes[i].animate.set_color(S.EMO).set_opacity(1) for i in order], run_time=tr.duration * 0.5)
            self.play(LaggedStart(*[FadeIn(b, scale=0.8) for b in bl], lag_ratio=0.3), Create(web2), run_time=tr.duration * 0.4)

        # reveal: no foundation
        fnd = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=2.8, height=0.75, stroke_color=S.LIE, stroke_width=3), num_dashes=30)
        fnd.next_to(br, DOWN, buff=0.35).match_x(red)
        fl = S.T("EVIDENCE:  none", 22, S.LIE, weight=BOLD).move_to(fnd)
        prop = DashedLine(red.get_center(), fnd.get_top(), stroke_color=S.LIE, stroke_width=2)
        with self.say("s6_12") as tr:
            self.play(Create(prop), Create(fnd), FadeIn(fl), run_time=1.2)
            self.play(VGroup(web, web2).animate.set_stroke(opacity=0.25), Wiggle(red, scale_value=1.4), run_time=1.2)

        self.play(FadeOut(VGroup(br, knodes, klinks, web, web2, bl, fnd, fl, prop, red, story)), run_time=0.7)

        # ---------------- convincing vs supported --------------------------------
        sounds = S.label_box("SOUNDS CONVINCING", S.EMO, 26, w=4.6)
        supported = S.label_box("SUPPORTED BY FACTS", S.TRUTH, 26, w=4.6)
        pair = VGroup(sounds, supported).arrange(RIGHT, buff=1.8).shift(UP * 1.5)
        neq = S.H("≠", 64, S.LIE).move_to(pair)
        with self.say("s6_13") as tr:
            self.play(FadeIn(sounds, shift=RIGHT * 0.2), run_time=0.6)
            self.play(FadeIn(neq, scale=1.5), FadeIn(supported, shift=LEFT * 0.2), run_time=0.8)

        # puzzle: a false piece fits perfectly
        def piece(color, w=1.4):
            sq = Square(w)
            tab = Circle(radius=w * 0.18).move_to(sq.get_right())
            p = Union(sq, tab)
            p.set_stroke(color, 3).set_fill(color, 0.2)
            return p
        holes = VGroup()
        beliefs = VGroup()
        for i in range(3):
            pc = piece(S.TRUTH)
            beliefs.add(pc)
        beliefs.arrange(RIGHT, buff=-0.25).move_to(DOWN * 1.4 + LEFT * 1.0)
        hole = DashedVMobject(piece(S.INK_DIM).set_fill(opacity=0), num_dashes=28).next_to(beliefs, RIGHT, buff=-0.25)
        fake = piece(S.LIE).move_to(hole).shift(UP * 2.2 + RIGHT * 2.4)
        fl2 = S.T("FALSE", 22, S.LIE, weight=BOLD).move_to(fake).shift(LEFT * 0.1)
        bl2 = S.T("existing beliefs", 20, S.INK_DIM).next_to(beliefs, DOWN, buff=0.3)
        with self.say("s6_14") as tr:
            self.play(FadeIn(beliefs), Create(hole), FadeIn(bl2), run_time=1.0)
            self.play(FadeIn(fake), FadeIn(fl2), run_time=0.5)
            self.sfx("click", -6)
            self.play(VGroup(fake, fl2).animate.move_to(hole.get_center() + LEFT * 0.0), run_time=1.4, rate_func=smooth)
            perfect = S.T("fits perfectly. still wrong.", 24, S.LIE, weight=BOLD).next_to(VGroup(beliefs, hole), DOWN, buff=0.85)
            self.play(FadeIn(perfect), run_time=0.6)
        self.play(FadeOut(VGroup(pair, neq, beliefs, hole, fake, fl2, bl2, perfect)), run_time=0.7)

        self.show_statement(["A PLAUSIBLE STORY IS NOT", "NECESSARILY A TRUE STORY."], [S.INK, S.INK], size=58, glow_idx=1, hold=2.6)

        # ---------------- creative + critical thinking --------------------------
        cre = S.label_box("CREATIVE THINKING", S.EMO, 26, w=4.4).move_to(LEFT * 4.2 + UP * 2.4)
        cri = S.label_box("CRITICAL THINKING", S.TRUTH, 26, w=4.4).move_to(RIGHT * 4.2 + UP * 2.4)
        crel = S.T("explores possibilities", 20, S.EMO).next_to(cre, DOWN, buff=0.2)
        cril = S.T("evaluates the evidence", 20, S.TRUTH).next_to(cri, DOWN, buff=0.2)
        self.play(FadeIn(cre, shift=DOWN * 0.2), FadeIn(cri, shift=DOWN * 0.2), FadeIn(crel), FadeIn(cril), run_time=0.9)
        root = Dot(LEFT * 5.6 + DOWN * 0.8, radius=0.12, color=S.EMO)
        ideas = [LEFT * 3.2 + UP * 0.4, LEFT * 3.0 + DOWN * 0.4, LEFT * 3.2 + DOWN * 1.2, LEFT * 3.0 + DOWN * 2.0, LEFT * 3.3 + DOWN * 2.8]
        idots = VGroup(*[Dot(p, radius=0.1, color=S.EMO) for p in ideas])
        branches = VGroup(*[Line(root.get_center(), p, stroke_color=S.EMO, stroke_width=2.5) for p in ideas])
        filt = VGroup(Line(UP * 1.0, DOWN * 3.2, stroke_color=S.TRUTH, stroke_width=6)).move_to(RIGHT * 0.4 + DOWN * 1.1)
        flab = S.T("evidence check", 18, S.TRUTH).next_to(filt, UP, buff=0.15)
        self.play(FadeIn(root), run_time=0.3)
        self.play(LaggedStart(*[Create(b) for b in branches], lag_ratio=0.15), LaggedStart(*[GrowFromCenter(d) for d in idots], lag_ratio=0.15), run_time=1.3)
        self.play(Create(filt), FadeIn(flab), run_time=0.6)
        passes = [True, False, True, False, False]
        movers = []
        for d, ok in zip(idots, passes):
            movers.append(d.animate.move_to([0.4, d.get_center()[1], 0]))
        self.play(*movers, run_time=1.0)
        res = []
        for d, ok in zip(idots, passes):
            if ok:
                res.append(d.animate.set_color(S.TRUTH).move_to([3.6, d.get_center()[1], 0]))
            else:
                res.append(d.animate.set_color(S.INK_FAINT).set_opacity(0.4).shift(DOWN * 0.15))
        self.sfx("tick", -10)
        self.play(*res, run_time=1.1)
        marks = VGroup(*[(S.check_mark(S.OK, 0.3) if ok else S.cross_mark(S.LIE, 0.24)).next_to(d, RIGHT, buff=0.2) for d, ok in zip(idots, passes)])
        self.play(FadeIn(marks, lag_ratio=0.2), run_time=0.8)
        together = S.T("different jobs, one thinker", 28, S.INK, weight=BOLD).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(together, shift=UP * 0.2), run_time=0.6)
        self.wait(2.0)
        self.end_scene()
