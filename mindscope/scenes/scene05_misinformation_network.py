from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


class Scene05_MisinformationNetwork(NarratedScene):
    SCENE_KEY = "s5"
    MOOD = "pulse"

    def construct(self):
        self.mood("pulse")
        self.chapter("PART FOUR", "How Lies Travel")

        # ---------------- gatekeepers then and now ---------------------------
        src = S.label_box("PUBLISHER", S.INK_DIM, 22, w=2.4, h=0.75).move_to(LEFT * 5.2)
        gate = VGroup(Rectangle(width=0.35, height=3.6, stroke_width=0, fill_color=S.TRUTH, fill_opacity=0.25),
                      S.T("EDITORS\n& FACT-\nCHECKERS", 16, S.TRUTH, weight=BOLD, line_spacing=0.8)).move_to(LEFT * 1.6)
        gate[1].next_to(gate[0], UP, buff=0.15)
        crowd = VGroup(*[S.person(S.INK_FAINT, 0.28, eyes=False) for _ in range(24)]).arrange_in_grid(4, 6, buff=0.32).move_to(RIGHT * 4.0)
        q = S.T("Why do false stories spread so easily?", 40, S.INK, weight=BOLD)
        with self.say("s5_01") as tr:
            self.play(FadeIn(q, shift=UP * 0.2), run_time=0.9)
        with self.say("s5_02") as tr:
            self.play(q.animate.scale(0.6).to_edge(UP, buff=0.5).set_opacity(0.6), run_time=0.7)
            self.play(FadeIn(src), FadeIn(crowd), FadeIn(gate), run_time=0.8)
            path_old = VGroup(S.flow_arrow(src.get_right(), gate[0].get_left(), S.INK_DIM), S.flow_arrow(gate[0].get_right(), crowd.get_left(), S.TRUTH))
            self.play(GrowArrow(path_old[0]), run_time=0.5)
            self.play(Indicate(gate[0], color=S.TRUTH), GrowArrow(path_old[1]), run_time=0.8)
            self.wait(max(0.1, tr.duration * 0.25))
            self.sfx("whoosh", -8)
            self.play(FadeOut(gate, shift=DOWN * 0.6), FadeOut(path_old), run_time=0.7)
            direct = VGroup(*[Line(src.get_right(), p.get_center(), stroke_color=S.EMO, stroke_width=1.5, stroke_opacity=0.6) for p in crowd])
            self.play(LaggedStart(*[Create(l) for l in direct], lag_ratio=0.03), run_time=1.0)

        # ---------------- anyone can ---------------------------------------
        self.play(FadeOut(VGroup(src, direct, q)), crowd.animate.arrange_in_grid(2, 12, buff=0.42).move_to(DOWN * 0.6), run_time=0.8)
        pen = VGroup(Line(ORIGIN, UR * 0.4, stroke_color=S.TRUTH, stroke_width=8), Triangle(fill_color=S.TRUTH, fill_opacity=1, stroke_width=0).scale(0.08).rotate(PI + PI / 4))
        icons = [S.T("✎", 44, S.TRUTH), S.T("↻", 44, S.EMO), VGroup(RoundedRectangle(corner_radius=0.08, width=0.75, height=0.5, stroke_color=S.LIE, stroke_width=3),
                 Triangle(fill_color=S.LIE, fill_opacity=1, stroke_width=0).scale(0.11).rotate(-PI / 2))]
        words = ["ANYONE CAN PUBLISH.", "ANYONE CAN SHARE.", "ANYONE CAN MAKE A WEBSITE OR VIDEO."]
        cols = [S.TRUTH, S.EMO, S.LIE]
        heading = None
        for i, sid in enumerate(("s5_03", "s5_04", "s5_05")):
            with self.say(sid) as tr:
                h = S.H(words[i], 46, cols[i]).to_edge(UP, buff=1.3)
                idx = np.random.default_rng(i).choice(len(crowd), 8, replace=False)
                ics = VGroup(*[icons[i].copy().scale(0.45).next_to(crowd[j], UP, buff=0.08) for j in idx])
                anims = [FadeIn(ics, lag_ratio=0.1)] + [crowd[j].animate.set_color(cols[i]) for j in idx]
                if heading is None:
                    self.play(FadeIn(h, shift=DOWN * 0.2), *anims, run_time=0.8)
                else:
                    self.play(ReplacementTransform(heading, h), FadeOut(prev_ics), *anims, run_time=0.8)
                heading, prev_ics = h, ics
        self.play(FadeOut(VGroup(heading, prev_ics, crowd)), run_time=0.6)

        # ---------------- network with three paths ---------------------------
        rng = np.random.default_rng(4)
        centers = [np.array([-4.2, 0.4, 0]), np.array([0.2, -1.0, 0]), np.array([4.3, 0.6, 0])]
        names = ["Community A", "Platform B", "Community C"]
        pts, cl = [], []
        for ci, c in enumerate(centers):
            for k in range(16):
                ang = rng.uniform(0, TAU)
                r = 1.55 * np.sqrt(rng.uniform(0.05, 1))
                pts.append(c + np.array([np.cos(ang) * r * 1.15, np.sin(ang) * r * 0.85, 0]))
                cl.append(ci)
        pts = np.array(pts)
        n = len(pts)
        adj = [set() for _ in range(n)]
        for i in range(n):
            d = np.linalg.norm(pts - pts[i], axis=1)
            for j in np.argsort(d)[1:4]:
                adj[i].add(int(j)); adj[int(j)].add(i)
        bridges = [(5, 20), (12, 27), (24, 40), (30, 45), (3, 44)]
        for a, b in bridges:
            adj[a].add(b); adj[b].add(a)
        edges = VGroup(*[Line(pts[i], pts[j], stroke_color=S.LINE, stroke_width=1.6) for i in range(n) for j in adj[i] if i < j])
        nodes = VGroup(*[Dot(p, radius=0.08, color=S.INK_FAINT) for p in pts])
        halos = VGroup(*[Ellipse(width=4.2, height=3.4, stroke_color=S.INK_FAINT, stroke_width=1.5, stroke_opacity=0.5).move_to(c) for c in centers])
        hl = VGroup(*[S.T(nm, 18, S.INK_DIM).next_to(h, UP, buff=0.05) for nm, h in zip(names, halos)])

        legend = VGroup(*[VGroup(Dot(radius=0.09, color=c), S.T(t, 20, S.INK)).arrange(RIGHT, buff=0.15)
                          for c, t in [(S.TRUTH, "Genuine"), (S.LIE, "Fabricated"), (S.EMO, "Misinterpreted")]]).arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=0.4)

        def walk(start, steps, seed):
            r = np.random.default_rng(seed)
            path = [start]
            for _ in range(steps):
                nb = sorted(adj[path[-1]])
                prefer = [x for x in nb if cl[x] != cl[path[-1]]] if r.random() < 0.35 else []
                path.append(int(r.choice(prefer or nb)))
            return path

        def poly(path):
            return VMobject().set_points_as_corners([pts[i] for i in path])

        def travel(color, path):
            d = Dot(pts[path[0]], radius=0.1, color=color)
            d.set_z_index(3)
            tp = TracedPath(d.get_center, stroke_color=color, stroke_width=4, dissipating_time=0.9)
            return d, tp

        p1, p2, p3 = walk(2, 7, 1), walk(7, 7, 2), walk(10, 7, 3)
        with self.say("s5_06") as tr:
            self.play(FadeIn(edges), LaggedStart(*[GrowFromCenter(x) for x in nodes], lag_ratio=0.01), FadeIn(halos), FadeIn(hl), run_time=1.2)
            self.play(FadeIn(legend), run_time=0.4)
            d1, t1 = travel(S.TRUTH, p1)
            d2, t2 = travel(S.LIE, p2)
            d3, t3 = travel(S.EMO, p3)
            self.add(t1, t2, t3, d1, d2, d3)
            self.play(MoveAlongPath(d1, poly(p1)), MoveAlongPath(d2, poly(p2)), MoveAlongPath(d3, poly(p3)),
                      run_time=max(1.5, tr.duration - 1.6), rate_func=linear)

        with self.say("s5_07") as tr:
            q1, q2, q3 = walk(p1[-1], 6, 11), walk(p2[-1], 9, 12), walk(p3[-1], 6, 13)
            visited = sorted(set(p2 + q2))
            self.play(MoveAlongPath(d1, poly(q1)), MoveAlongPath(d2, poly(q2)), MoveAlongPath(d3, poly(q3)),
                      *[nodes[v].animate.set_color(S.LIE_DEEP) for v in visited], run_time=tr.duration * 0.9, rate_func=linear)

        # an unknowing sharer
        who = int(np.argmin(np.linalg.norm(pts - d2.get_center(), axis=1)))
        b = S.bubble("Sounds true. Sharing!", size=22, border=S.INK_DIM).next_to(pts[who], UP, buff=0.3)
        if b.get_right()[0] > 7:
            b.shift(LEFT * (b.get_right()[0] - 6.8))
        if b.get_top()[1] > 3.8:
            b.shift(DOWN * (b.get_top()[1] - 3.7))
        with self.say("s5_08") as tr:
            self.play(nodes[who].animate.scale(2.2).set_color(S.INK), FadeIn(b, shift=UP * 0.2), run_time=0.8)
            nb = sorted(adj[who])
            sparks = VGroup(*[Dot(pts[who], radius=0.07, color=S.LIE) for _ in nb])
            self.add(sparks)
            self.play(*[s.animate.move_to(pts[v]) for s, v in zip(sparks, nb)], *[nodes[v].animate.set_color(S.LIE) for v in nb], run_time=1.0)
        for m in (t1, t2, t3):
            m.clear_updaters()
        self.play(FadeOut(VGroup(edges, nodes, halos, hl, legend, d1, d2, d3, t1, t2, t3, b, sparks)), run_time=0.7)

        # ---------------- the money -----------------------------------------
        title = S.T("The economics of fabricated stories", 34, S.INK, weight=BOLD).to_edge(UP, buff=0.8)
        with self.say("s5_09") as tr:
            self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.9)

        pin = VGroup(Circle(radius=0.32, stroke_width=0, fill_color=S.EMO, fill_opacity=1),
                     Triangle(fill_color=S.EMO, fill_opacity=1, stroke_width=0).scale(0.22).rotate(PI).shift(DOWN * 0.32),
                     Dot(radius=0.11, color=S.BG).shift(UP * 0.02))
        place = VGroup(pin, S.T("Veles, Macedonia", 28, S.INK, weight=BOLD)).arrange(RIGHT, buff=0.3).move_to(UP * 1.4)
        steps = VGroup(S.label_box("ATTENTION", S.EMO, 28, w=3.2), S.label_box("CLICKS", S.EMO, 28, w=2.6), S.label_box("AD REVENUE", S.OK, 28, w=3.3)).arrange(RIGHT, buff=0.9).shift(DOWN * 0.3)
        arr = VGroup(*[S.flow_arrow(steps[i].get_right(), steps[i + 1].get_left(), S.INK_DIM) for i in range(2)])
        note = S.T("illustrative business model, not a universal formula", 20, S.INK_DIM, slant=ITALIC).next_to(steps, DOWN, buff=0.45)
        with self.say("s5_10") as tr:
            self.play(FadeIn(place, shift=DOWN * 0.2), run_time=0.8)
            self.wait(tr.duration * 0.25)
            self.play(FadeIn(steps[0]), run_time=0.5)
            self.play(GrowArrow(arr[0]), FadeIn(steps[1]), run_time=0.6)
            self.play(GrowArrow(arr[1]), FadeIn(steps[2]), run_time=0.6)
            self.play(FadeIn(note), run_time=0.5)

        money = ValueTracker(0)
        cash = always_redraw(lambda: S.T(f"${money.get_value():,.0f}", 46, S.OK, weight=BOLD).next_to(note, DOWN, buff=0.45))
        with self.say("s5_11") as tr:
            self.add(cash)
            self.sfx("coins", -10)
            self.play(money.animate.set_value(16400), run_time=tr.duration * 0.8, rate_func=rate_functions.ease_in_quad)
        cash.clear_updaters()
        self.play(FadeOut(VGroup(title, place, steps, arr, note, cash)), run_time=0.6)

        # ---------------- the creator loop -------------------------------------
        fic = S.tag("FICTIONAL CREATOR", S.INK_DIM, 18).to_corner(UR, buff=0.5)
        creator = S.person(S.VIOLET, 1.1).move_to(LEFT * 5.0 + DOWN * 0.8)
        laptop = VGroup(RoundedRectangle(corner_radius=0.05, width=1.2, height=0.75, stroke_color=S.INK_DIM, stroke_width=3, fill_color=S.BG_CARD, fill_opacity=1),
                        Line(LEFT * 0.75, RIGHT * 0.75, stroke_color=S.INK_DIM, stroke_width=5).shift(DOWN * 0.42)).next_to(creator, RIGHT, buff=0.1).shift(DOWN * 0.2)
        with self.say("s5_12") as tr:
            self.play(FadeIn(fic), FadeIn(creator, shift=UP * 0.2), FadeIn(laptop), run_time=0.9)

        heads = [("Local council meets on Tuesday", 12, S.INK_DIM, 24),
                 ("You won't believe what the council did", 2400, S.EMO, 26),
                 ("SHOCKING: Council HIDING the truth!!", 310000, S.LIE, 28)]
        cards = VGroup()
        for i, (h, c, col, sz) in enumerate(heads):
            cd = S.headline_card(h, col, w=6.6, size=sz, sub=f"{c:,} clicks", accent=col)
            cards.add(cd)
        cards.arrange(DOWN, buff=0.35).move_to(RIGHT * 1.6 + DOWN * 0.2)
        with self.say("s5_13") as tr:
            per = tr.duration / 3
            for i, cd in enumerate(cards):
                self.sfx("pop", -10)
                self.play(FadeIn(cd, shift=LEFT * 0.4), run_time=min(0.7, per * 0.6))
                self.wait(max(0.05, per - 0.7))

        loop = CurvedArrow(cards[2].get_left() + LEFT * 0.2, laptop.get_top() + UP * 0.2, angle=-1.2, color=S.LIE, stroke_width=3)
        loop2 = CurvedArrow(laptop.get_top() + UP * 0.6 + RIGHT * 0.3, cards[0].get_left() + LEFT * 0.2, angle=-0.9, color=S.EMO, stroke_width=3)
        with self.say("s5_14") as tr:
            self.play(Create(loop), run_time=0.8)
            self.play(Create(loop2), run_time=0.8)
            for _ in range(2):
                self.play(*[c.animate.shift(UP * 0.12) for c in cards], rate_func=there_and_back, run_time=0.5)
        # interrupt
        self.sfx("glitch", -4)
        flash = Rectangle(width=30, height=20, stroke_width=0, fill_color=S.LIE, fill_opacity=0.18)
        self.add(flash)
        self.wait(0.07)
        self.remove(flash)
        self.play(FadeOut(VGroup(fic, creator, laptop, cards, loop, loop2)), run_time=0.4)

        self.show_statement(["WHAT GETS ATTENTION", "IS NOT ALWAYS WHAT", "DESERVES TRUST."], [S.EMO, S.INK, S.TRUTH], size=60, hold=2.8, sound="impact")
        self.end_scene()
