from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


class Scene03_WeaponizedLies(NarratedScene):
    SCENE_KEY = "s3"
    MOOD = "pulse"

    def construct(self):
        self.mood("pulse")
        self.chapter("PART TWO", "When a Lie Becomes a Weapon")

        # ---------------- harmless beliefs ------------------------------------
        child = S.person(S.VIOLET, 0.9).move_to([-3.4, -0.6, 0])
        sparkle = VGroup(*[Star(5, outer_radius=r, stroke_width=0, fill_color=S.VIOLET, fill_opacity=0.9).move_to(child.get_center() + v)
                           for r, v in [(0.22, UP * 1.6 + RIGHT * 0.7), (0.13, UP * 1.95 + LEFT * 0.3), (0.1, UP * 1.2 + RIGHT * 1.25)]])
        shirt = S.tshirt(S.EMO, 1.5).move_to([3.4, -0.4, 0])
        clover = S.T("☘", 40, S.OK).next_to(shirt, UR, buff=-0.1)
        l1 = S.T("an imaginary friend", 24, S.INK_DIM).next_to(child, DOWN, buff=0.45)
        l2 = S.T("a lucky shirt", 24, S.INK_DIM).next_to(shirt, DOWN, buff=0.45).match_y(l1)
        harmless = S.pill("LOW STAKES", S.OK, 20).to_edge(UP, buff=1.0)
        with self.say("s3_01") as tr:
            self.play(FadeIn(harmless, shift=DOWN * 0.2), run_time=0.8)
        with self.say("s3_02") as tr:
            self.play(FadeIn(child, shift=UP * 0.2), FadeIn(l1), run_time=0.7)
            self.play(LaggedStart(*[GrowFromCenter(s) for s in sparkle], lag_ratio=0.25), run_time=0.9)
            self.wait(max(0.1, tr.duration * 0.45 - 1.6))
            self.play(FadeIn(shirt, shift=UP * 0.2), FadeIn(l2), run_time=0.7)
            self.play(FadeIn(clover, scale=0.4), run_time=0.5)
        self.play(FadeOut(VGroup(child, sparkle, shirt, clover, l1, l2, harmless)), run_time=0.6)

        # ---------------- confidence + decisions meters -----------------------
        conf = ValueTracker(0.0)
        dec = ValueTracker(0.0)

        def meter(label, tracker, y):
            lab = S.T(label, 24, S.INK, weight=BOLD).move_to([-4.6, y, 0], aligned_edge=LEFT).shift(LEFT * 0.4)
            track = RoundedRectangle(corner_radius=0.15, width=6.0, height=0.3, stroke_color=S.LINE, stroke_width=2, fill_color=S.BG_PANEL, fill_opacity=1)
            track.move_to([2.2, y, 0])

            def fill_f():
                v = tracker.get_value()
                col = interpolate_color(ManimColor(S.EMO), ManimColor(S.LIE), v)
                w = max(0.02, 6.0 * v)
                return RoundedRectangle(corner_radius=0.15, width=w, height=0.3, stroke_width=0, fill_color=col, fill_opacity=1).move_to(track.get_left(), aligned_edge=LEFT)
            fill = always_redraw(fill_f)
            pct = always_redraw(lambda: S.T(f"{int(tracker.get_value() * 100)}%", 22, S.INK_DIM).next_to(track, RIGHT, buff=0.25))
            return VGroup(lab, track, fill, pct)

        m1 = meter("CERTAINTY", conf, 0.7)
        m2 = meter("REAL DECISIONS", dec, -0.5)
        danger = S.T("DANGER", 44, S.LIE, weight=BOLD).move_to([0, -2.2, 0])
        with self.say("s3_03") as tr:
            self.play(FadeIn(m1), FadeIn(m2), run_time=0.8)
            self.play(dec.animate.set_value(0.85), run_time=tr.duration * 0.35)
            self.play(conf.animate.set_value(1.0), run_time=tr.duration * 0.3)
            self.sfx("thud", -6)
            self.play(FadeIn(danger, scale=1.3), run_time=0.5)
        for m in (m1, m2):
            for sm in m.get_family():
                sm.clear_updaters()
        self.play(FadeOut(VGroup(m1, m2, danger)), run_time=0.6)

        # ---------------- citation -------------------------------------------
        book = S.closed_book(1.2, 1.65, S.TRUTH)
        cite = VGroup(S.T("Daniel J. Levitin", 30, S.INK, weight=BOLD), S.T("Weaponized Lies · Introduction", 24, S.INK_DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        cit = VGroup(book, cite).arrange(RIGHT, buff=0.45)
        with self.say("s3_04") as tr:
            self.play(FadeIn(book, shift=RIGHT * 0.2), FadeIn(cite, shift=LEFT * 0.2), run_time=1.0)
        self.play(cit.animate.scale(0.55).to_corner(UL, buff=0.5).set_opacity(0.6), run_time=0.7)

        # ---------------- fictional post -------------------------------------
        fic = S.tag("FICTIONAL VISUALIZATION", S.INK_DIM, 18).to_corner(UR, buff=0.5)
        post_box = RoundedRectangle(corner_radius=0.2, width=6.2, height=3.0, stroke_color=S.LINE, stroke_width=2, fill_color=S.BG_CARD, fill_opacity=1)
        av = Circle(radius=0.3, stroke_width=0, fill_color=S.INK_FAINT, fill_opacity=1).move_to(post_box.get_corner(UL) + np.array([0.6, -0.6, 0]))
        handle = VGroup(S.T("anonymous_account", 22, S.INK, weight=BOLD), S.T("posted 2 min ago", 16, S.INK_DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(av, RIGHT, buff=0.25)
        body = S.T("Shocking claim about a local\nrestaurant. Share before it's deleted!", 26, S.INK, line_spacing=0.9).next_to(av, DOWN, buff=0.35, aligned_edge=LEFT)
        meta = S.T("↻ 0 shares", 18, S.INK_DIM).move_to(post_box.get_corner(DR) + np.array([-0.95, 0.35, 0]))
        post = VGroup(post_box, av, handle, body, meta).move_to(LEFT * 0.0 + UP * 0.1)
        with self.say("s3_05") as tr:
            self.play(FadeIn(fic), run_time=0.5)
            self.play(FadeIn(post, shift=UP * 0.3), run_time=1.0)
        nostamp = S.stamp("NO EVIDENCE", S.LIE, 52, angle=-10).move_to(post)
        with self.say("s3_06") as tr:
            self.sfx("stamp", -3)
            self.play(FadeIn(nostamp, scale=1.8), run_time=0.45)

        # ---------------- the chain ------------------------------------------
        steps = ["ONE FALSE CLAIM", "SHARED BY MULTIPLE ACCOUNTS", "REPEATED ACROSS PLATFORMS", "BELIEVED BY MORE PEOPLE", "REAL-WORLD CONSEQUENCES"]
        boxes = VGroup(*[S.label_box(t, interpolate_color(ManimColor(S.EMO), ManimColor(S.LIE), i / 4), 22, w=5.6, h=0.62) for i, t in enumerate(steps)])
        boxes.arrange(DOWN, buff=0.38).move_to(RIGHT * 3.3 + DOWN * 0.25)
        arrows = VGroup(*[Arrow(boxes[i].get_bottom(), boxes[i + 1].get_top(), buff=0.04, stroke_width=3, color=S.INK_DIM, tip_length=0.14) for i in range(4)])
        with self.say("s3_07") as tr:
            self.play(VGroup(post, nostamp).animate.scale(0.62).move_to(LEFT * 3.6 + DOWN * 0.2), run_time=0.8)
            self.play(FadeIn(boxes[0], shift=DOWN * 0.15), run_time=0.4)
            counter = ValueTracker(0)
            meta2 = always_redraw(lambda: S.T(f"↻ {int(counter.get_value()):,} shares", 14, S.LIE).move_to(meta))
            self.remove(meta)
            self.add(meta2)
            for i in range(4):
                self.sfx("tick", -12)
                self.play(GrowArrow(arrows[i]), FadeIn(boxes[i + 1], shift=DOWN * 0.15), counter.animate.set_value([40, 1200, 26000, 140000][i]), run_time=0.55)
        self.wait(0.6)
        meta2.clear_updaters()
        self.play(FadeOut(VGroup(post, nostamp, boxes, arrows, meta2, cit, fic)), run_time=0.6)

        # ---------------- contagion network + zoom out ------------------------
        nodes, edges, adj, pts, eidx = S.network(150, 26, 14, k=3, seed=5, node_r=0.07)
        start = int(np.argmin(np.linalg.norm(pts, axis=1)))
        layers = S.bfs_layers(adj, start)
        frame = self.camera.frame
        frame.save_state()
        frame.scale(0.4).move_to(pts[start])
        self.play(FadeIn(edges), FadeIn(nodes), run_time=0.8)
        red = Dot(pts[start] + LEFT * 2.5 + UP * 0.8, radius=0.09, color=S.LIE)
        trace = TracedPath(red.get_center, stroke_color=S.LIE, stroke_width=3, dissipating_time=0.6)
        self.add(trace, red)
        self.sfx("pulse_hit", -6)
        self.play(red.animate.move_to(pts[start]), run_time=1.0, rate_func=rate_functions.ease_in_out_sine)
        self.play(nodes[start].animate.set_color(S.LIE).scale(1.6), FadeOut(red), run_time=0.3)
        self.remove(trace)
        lit = {start}
        for li, layer in enumerate(layers[1:], 1):
            anims = []
            for v in layer:
                nodes[v].set_z_index(2)
                anims.append(nodes[v].animate.set_color(S.LIE))
                for u in adj[v]:
                    if u in lit:
                        key = (min(u, v), max(u, v))
                        anims.append(edges[eidx[key]].animate.set_stroke(S.LIE, 2.2, 0.8))
                        break
            lit.update(layer)
            rt = max(0.25, 0.6 - li * 0.04)
            if li == 2:
                self.play(*anims, frame.animate.scale(1.6), run_time=rt)
            elif li == 4:
                self.play(*anims, frame.animate.scale(1.5), run_time=rt)
            elif li == 6:
                self.play(*anims, Restore(frame), run_time=rt + 0.6)
            else:
                self.play(*anims, run_time=rt)
        if frame.width < config.frame_width * 0.99:
            self.play(Restore(frame), run_time=0.8)
        self.play(frame.animate.scale(1.25), run_time=1.6)
        reach = S.T("one claim  →  an entire network", 30, S.INK, weight=BOLD).move_to(frame.get_bottom() + UP * 0.9)
        self.play(FadeIn(reach), run_time=0.6)
        self.wait(1.4)
        self.play(FadeOut(VGroup(nodes, edges, reach)), Restore(frame), run_time=0.9)

        # ---------------- the historical incident (restrained) ----------------
        hist = S.tag("HISTORICAL EVENT · ILLUSTRATION", S.INK_DIM, 18).to_corner(UR, buff=0.5)
        self.play(FadeIn(hist), run_time=0.5)
        A = np.array([-4.8, -1.6, 0])
        B = np.array([4.2, 1.3, 0])
        pa = VGroup(Dot(A, radius=0.12, color=S.INK_DIM), S.T("North Carolina", 22, S.INK_DIM).next_to(A, DOWN, buff=0.25))
        pb = VGroup(Dot(B, radius=0.12, color=S.INK), S.T("Washington, DC", 22, S.INK).next_to(B, UP, buff=0.25))
        route = ArcBetweenPoints(A, B, angle=-0.6)
        dashed = DashedVMobject(route.copy().set_stroke(S.INK_FAINT, 3), num_dashes=40)
        traveller = S.person(S.INK_DIM, 0.35, eyes=False).move_to(A + UP * 0.35)
        with self.say("s3_08") as tr:
            self.play(FadeIn(pa), FadeIn(pb), run_time=0.6)
            self.play(Create(dashed), run_time=tr.duration * 0.3)
            self.play(FadeIn(traveller), run_time=0.3)
            self.play(MoveAlongPath(traveller, route.copy().shift(UP * 0.35)), run_time=tr.duration * 0.45, rate_func=smooth)

        bld = S.building(3.0, 2.1, S.INK_DIM).move_to(RIGHT * 2.2 + DOWN * 0.4)
        date = VGroup(S.T("December 4, 2016", 34, S.INK, weight=BOLD), S.T("Washington, DC", 22, S.INK_DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        date.move_to(LEFT * 3.4 + UP * 0.2)
        with self.say("s3_09") as tr:
            self.play(FadeOut(VGroup(pa, pb, dashed, traveller)), run_time=0.5)
            self.play(Create(bld), FadeIn(date, shift=RIGHT * 0.2), run_time=1.2)
            self.wait(tr.duration * 0.45)
            dim = Rectangle(width=30, height=20, stroke_width=0, fill_color=BLACK, fill_opacity=0)
            self.add(dim)
            self.sfx("low_hit", -6)
            self.play(bld.animate.set_stroke(S.LIE), dim.animate.set_fill(opacity=0.35), run_time=0.6)
        safe = S.T("Nobody was injured.", 36, S.INK, weight=MEDIUM).next_to(date, DOWN, buff=0.6, aligned_edge=LEFT)
        with self.say("s3_10") as tr:
            self.play(dim.animate.set_fill(opacity=0), bld.animate.set_stroke(S.INK_DIM), FadeIn(safe), run_time=1.2)
        self.play(FadeOut(VGroup(bld, date, safe, hist)), run_time=0.7)
        self.remove(dim)

        # ---------------- recap chain ----------------------------------------
        c1 = S.label_box("ONLINE CLAIM", S.EMO, 26, w=3.4)
        c2 = S.label_box("PERSONAL BELIEF", S.LIE, 26, w=3.6)
        c3 = S.label_box("REAL-WORLD ACT", S.LIE, 26, w=3.4)
        chain = VGroup(c1, c2, c3).arrange(RIGHT, buff=1.0).shift(UP * 0.6)
        a1 = S.flow_arrow(c1.get_right(), c2.get_left(), S.INK_DIM)
        a2 = S.flow_arrow(c2.get_right(), c3.get_left(), S.INK_DIM)
        with self.say("s3_11") as tr:
            self.play(FadeIn(c1, shift=RIGHT * 0.2), run_time=0.7)
        with self.say("s3_12") as tr:
            self.play(GrowArrow(a1), FadeIn(c2, shift=RIGHT * 0.2), run_time=tr.duration * 0.4)
            self.play(GrowArrow(a2), FadeIn(c3, shift=RIGHT * 0.2), run_time=tr.duration * 0.35)
            c3[0].set_fill(S.LIE, 0.25)

        eye = VGroup(Ellipse(width=1.3, height=0.62, stroke_color=S.INK_DIM, stroke_width=4), Dot(radius=0.16, color=S.INK_DIM))
        reading = VGroup(eye, S.T("reading something false", 24, S.INK_DIM)).arrange(DOWN, buff=0.25)
        lock_body = RoundedRectangle(corner_radius=0.1, width=1.0, height=0.8, stroke_color=S.LIE, stroke_width=4, fill_color=S.LIE, fill_opacity=0.15)
        shackle = Arc(radius=0.33, start_angle=0, angle=PI, stroke_color=S.LIE, stroke_width=5).next_to(lock_body, UP, buff=-0.02)
        lock = VGroup(shackle, lock_body)
        certain = VGroup(lock, S.T("absolute certainty", 24, S.LIE, weight=BOLD)).arrange(DOWN, buff=0.25)
        pair = VGroup(reading, certain).arrange(RIGHT, buff=3.0).scale(1.35).shift(DOWN * 1.6)
        with self.say("s3_13") as tr:
            self.play(chain.animate.shift(UP * 1.2), a1.animate.shift(UP * 1.2), a2.animate.shift(UP * 1.2), run_time=0.8)
        with self.say("s3_14") as tr:
            self.play(FadeIn(reading, shift=UP * 0.2), run_time=0.8)
        with self.say("s3_15") as tr:
            self.play(reading.animate.set_opacity(0.3), FadeIn(certain, shift=UP * 0.2), run_time=0.9)
            self.sfx("lock", -6)
            self.play(shackle.animate.shift(DOWN * 0.15), run_time=0.35)
            self.play(Indicate(certain[1], color=S.LIE, scale_factor=1.08), run_time=0.8)
        self.play(FadeOut(VGroup(chain, a1, a2, pair)), run_time=0.7)

        self.show_statement(["A FALSE STORY CAN HAVE", "REAL CONSEQUENCES."], [S.INK, S.INK], size=64, glow_idx=1, glow_color=S.LIE, hold=3.0)
        self.end_scene()
