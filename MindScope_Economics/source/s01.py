from common import *


class S01(DocScene):
    KEY = "s01"

    def construct(self):
        frame = self.camera.frame

        # ---------- c1: coin drop, rings, the city appears
        with self.say() as d:
            c = coin(0.32).move_to(UP * 4.6)
            self.add(c)
            self.play(c.animate.move_to(ORIGIN), run_time=1.5, rate_func=rate_functions.ease_in_quad)
            rings = VGroup(*[Circle(radius=0.3).set_stroke(GOLD, 3, 0.9) for _ in range(4)])
            kinds = ["supermarket", "restaurant", "farm", "factory", "government", "bank", "house", "port"]
            angles = [PI / 2 + i * TAU / 8 for i in range(8)]
            blds = VGroup()
            for k, a in zip(kinds, angles):
                b = building(k, 0.92).move_to([5.1 * np.cos(a), 2.5 * np.sin(a) - 0.15, 0])
                blds.add(b)
            self.play(
                c.animate(rate_func=there_and_back).scale(1.25),
                LaggedStart(*[r.animate(rate_func=rate_functions.ease_out_cubic).scale(22).set_stroke(opacity=0) for r in rings], lag_ratio=0.18),
                LaggedStart(*[FadeIn(b, scale=0.6) for b in blds], lag_ratio=0.12),
                run_time=3.0,
            )
            self.remove(*rings)

        q_specs = [
            (0, ["Price?", "Price?"]),
            (1, ["How much food?"]),
            (2, ["Which crops?"]),
            (3, ["How many workers?"]),
            (4, ["How much to collect?", "Where to spend?", "New rules?"]),
        ]
        qmarks = VGroup()
        # ---------- c2..c6: zoom into each actor, each one confused
        for idx, (bi, qs) in enumerate(q_specs):
            with self.say() as d:
                b = blds[bi]
                pills = VGroup(*[pill(q, color=GOLD, size=20) for q in qs]).arrange(DOWN, buff=0.14)
                side = RIGHT if b.get_center()[0] <= 0.1 else LEFT
                pills.next_to(b, side, buff=0.3)
                focus = VGroup(b, pills)
                prev = [FadeOut(q) for q in qmarks]
                self.play(*prev, frame.animate.move_to(focus.get_center()).set(width=max(6.4, focus.width + 2.4)),
                          *[m.animate.set_opacity(0.2) for j, m in enumerate(blds) if j != bi],
                          blds[bi].animate.set_opacity(1), run_time=1.1)
                if bi == 0:
                    # shelves full of goods, all with unknown prices
                    shelf = VGroup()
                    for row in range(2):
                        r = VGroup(*[bottle(0.32, [BLUE_LT, GOLD, RED_][(row + j) % 3]) for j in range(6)]).arrange(RIGHT, buff=0.08)
                        shelf.add(r)
                    shelf.arrange(DOWN, buff=0.18)
                    tags = VGroup(*[T("$?", 12, GOLD) for _ in range(3)]).arrange(RIGHT, buff=0.5).next_to(shelf, DOWN, buff=0.06)
                    sh = VGroup(shelf, tags).next_to(b, RIGHT, buff=0.35)
                    pills = VGroup(sh)
                    self.play(FadeIn(sh, shift=LEFT * 0.2), run_time=0.8)
                    self.play(Wiggle(tags, scale_value=1.3), run_time=1.0)
                else:
                    self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in pills], lag_ratio=0.3), run_time=0.9)
                qmarks.add(pills)

        # ---------- c7: chaos
        with self.say() as d:
            self.play(frame.animate.move_to(ORIGIN).set(width=config.frame_width), blds.animate.set_opacity(1), run_time=1.0)
            rnd = random.Random(3)
            tangles = VGroup()
            for _ in range(14):
                a, b = blds[rnd.randrange(8)], blds[rnd.randrange(8)]
                if a is b:
                    continue
                tangles.add(ArcBetweenPoints(a.get_center(), b.get_center(), angle=rnd.uniform(-1.4, 1.4)).set_stroke(RED_, 2, 0.6))
            qs_red = VGroup(*[T("?", rnd.choice([30, 40, 52]), RED_, weight=BOLD).move_to([rnd.uniform(-5.5, 5.5), rnd.uniform(-3, 3), 0]) for _ in range(12)])
            self.remove(qmarks)
            qmarks = qs_red
            self.play(Create(tangles, lag_ratio=0.1), LaggedStart(*[FadeIn(q, scale=2) for q in qs_red], lag_ratio=0.1), *[Wiggle(b, scale_value=1.05, rotation_angle=0.05 * TAU) for b in blds], run_time=1.6)

        # ---------- c8: calm
        with self.say() as d:
            self.play(FadeOut(tangles), FadeOut(qmarks), run_time=1.0)

        # ---------- c9: the invisible network
        with self.say() as d:
            links = VGroup()
            for i in range(8):
                for j in (i + 1, i + 3):
                    links.add(glow_line(blds[i][0].get_center(), blds[j % 8][0].get_center(), GOLD, 1.6, 0.4))
            people = VGroup()
            rnd = random.Random(7)
            for _ in range(26):
                p = Dot(radius=0.045, color=rnd.choice([GOLD, BLUE_LT, WHITE_])).move_to([rnd.uniform(-3.4, 3.4), rnd.uniform(-1.6, 1.6), 0])
                people.add(p)
            self.play(FadeOut(c), Create(links, lag_ratio=0.05), run_time=2.2)
            self.play(LaggedStart(*[FadeIn(p, scale=0.3) for p in people], lag_ratio=0.05), run_time=1.6)
            n_pulse = max(1, int((d - 4.5) / 1.4))
            for k in range(n_pulse):
                sel = links[k * 3 % len(links): k * 3 % len(links) + 6]
                self.play(*[pulse_along(l, GOLD, 5, run_time=1.3) for l in sel],
                          *[p.animate.shift(np.array([rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), 0])) for p in people], run_time=1.3)

        # ---------- c10: one supply chain
        with self.say() as d:
            self.play(FadeOut(VGroup(blds, links, people)), run_time=0.8)
            chain = VGroup(building("farm", 1.0, label=False), building("factory", 1.0, label=False), truck(1.8), building("supermarket", 1.0, label=False))
            chain.arrange(RIGHT, buff=1.0).move_to(LEFT * 0.9 + UP * 0.4)
            labels = ["grows food", "makes packaging", "transports it", "sells it"]
            caps = VGroup(*[T(l, 22, MUTED).next_to(m, DOWN, buff=0.35) for l, m in zip(labels, chain)])
            for cp in caps:
                cp.set_y(caps[0].get_y())
            arrows = VGroup(*[Arrow(chain[i].get_right(), chain[i + 1].get_left(), buff=0.15, color=GOLD, stroke_width=3, max_tip_length_to_length_ratio=0.2) for i in range(3)])
            per = max(1.2, (d - 1.2) / 4)
            for i in range(4):
                anims = [FadeIn(chain[i], shift=UP * 0.2), FadeIn(caps[i])]
                if i > 0:
                    anims.append(GrowArrow(arrows[i - 1]))
                self.play(*anims, run_time=0.9)
                self.wait(max(0, per - 0.9))

        # ---------- c11: Alex buys it
        with self.say() as d:
            a = alex(0.95).next_to(chain[3], RIGHT, buff=0.9).align_to(chain[3], DOWN)
            a.shift(RIGHT * 2.5)
            al = T("Alex", 22, GOLD)
            self.play(a.animate.shift(LEFT * 2.5), run_time=1.6, rate_func=rate_functions.ease_out_sine)
            al.next_to(a, DOWN, buff=0.12)
            self.play(FadeIn(al), run_time=0.5)
            cc = coin(0.16).move_to(a.get_left())
            self.play(cc.animate.move_to(chain[3].get_right() + RIGHT * 0.1).set_opacity(0.0), run_time=1.0)
            self.remove(cc)

        # ---------- c12: no central coordinator
        with self.say() as d:
            boss = VGroup(Circle(radius=0.55).set_stroke(MUTED, 2).set_fill(PANEL, 1), T("?", 40, MUTED)).move_to(UP * 2.7)
            boss_l = T("central coordinator", 20, MUTED).next_to(boss, RIGHT, buff=0.25)
            dashes = VGroup(*[DashedLine(boss.get_bottom(), m.get_top(), dash_length=0.08, color=MUTED, stroke_width=1.5) for m in chain])
            self.play(FadeIn(boss), FadeIn(boss_l), Create(dashes), run_time=1.0)
            cross = Cross(boss, stroke_color=RED_, stroke_width=5, scale_factor=0.9)
            self.play(Create(cross), FadeOut(dashes), run_time=0.8)
            self.wait(max(0.2, d * 0.35 - 1.8))
            self.play(*[pulse_along(ar, GOLD, 8, run_time=1.2) for ar in arrows], *[Indicate(m, color=GOLD, scale_factor=1.06) for m in chain], run_time=1.2)

        # ---------- c13: not perfectly, but through a network
        with self.say() as d:
            self.play(FadeOut(VGroup(boss, boss_l, cross)), run_time=0.5)
            n1 = T("Not perfectly.", 26, MUTED)
            n2 = T("Not fairly in every situation.", 26, MUTED)
            nn = VGroup(n1, n2).arrange(RIGHT, buff=0.6).to_edge(UP, buff=0.6)
            self.play(FadeIn(n1, shift=DOWN * 0.15), run_time=0.6)
            self.play(FadeIn(n2, shift=DOWN * 0.15), run_time=0.6)
            words = VGroup(*[pill(w, size=22) for w in ("decisions", "incentives", "information", "trade")]).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.55)
            self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.2) for w in words], lag_ratio=0.35), run_time=2.2)

        # ---------- c14: This is economics.
        with self.say() as d:
            self.play(FadeOut(VGroup(chain, caps, arrows, a, al, nn, words)), run_time=0.7)
            t = TB("This is economics.", 64)
            ul = Line(LEFT, RIGHT, color=GOLD, stroke_width=3).set_width(t.width * 0.6).next_to(t, DOWN, buff=0.25)
            self.play(Write(t), run_time=1.1)
            self.play(GrowFromCenter(ul), run_time=0.5)

        # ---------- c15
        with self.say() as d:
            self.play(VGroup(t, ul).animate.scale(0.5).to_edge(UP, buff=0.5).set_opacity(0.6), run_time=1.0)
            row = VGroup(*[building(k, 0.8, label=False) for k in ("house", "shop", "factory", "bank", "apartment", "farm")]).arrange(RIGHT, buff=0.6, aligned_edge=DOWN).shift(DOWN * 0.3)
            row.set_color(MUTED).set_opacity(0.5)
            self.play(FadeIn(row), run_time=0.6)
            lens = VGroup(Circle(radius=1.15).set_stroke(GOLD, 4), Circle(radius=1.25).set_stroke(GOLD, 1, 0.4))
            lens.move_to(row[0])
            self.play(FadeIn(lens, scale=0.6), run_time=0.5)
            for m in row:
                self.play(lens.animate.move_to(m), m.animate.set_color(GOLD).set_opacity(1), run_time=max(0.35, (d - 2.6) / 6))
            self.play(FadeOut(lens), FadeOut(row), run_time=0.5)

        # ---------- c16: Alex at the centre of forces
        with self.say() as d:
            a = alex(1.15).move_to(DOWN * 0.3)
            self.play(FadeIn(a, scale=0.8), run_time=0.6)
            items = ["the price you pay", "the salary you earn", "the business you start", "the rent you pay", "your opportunities"]
            pos = [LEFT * 4.3 + UP * 1.4, RIGHT * 4.3 + UP * 1.4, LEFT * 4.6 + DOWN * 1.0, RIGHT * 4.6 + DOWN * 1.0, DOWN * 2.9]
            boxes = VGroup(*[pill(s, size=22, color=GOLD) .move_to(p) for s, p in zip(items, pos)])
            lines = VGroup(*[glow_line(a.get_center(), b.get_center(), GOLD, 2, 0.5) for b in boxes])
            for ln, bx in zip(lines, boxes):
                ln.put_start_and_end_on(a.get_center(), bx.get_center())
            per = max(0.7, (d - 1.5) / 5)
            for ln, bx in zip(lines, boxes):
                self.add(ln, a)
                self.play(Create(ln), FadeIn(bx, scale=0.8), run_time=min(0.8, per))
                self.wait(max(0, per - 0.8))
            self.play(*[pulse_along(l, GOLD, 6) for l in lines], run_time=1.2)

        # ---------- c17: seven principles
        with self.say() as d:
            self.play(FadeOut(VGroup(a, boxes, lines, t, ul)), run_time=0.7)
            nodes = VGroup()
            for i in range(7):
                circ = Circle(radius=0.48).set_stroke(GOLD, 2.5).set_fill(PANEL, 1)
                num = TB(str(i + 1), 34, GOLD).move_to(circ)
                nodes.add(VGroup(circ, num))
            nodes.arrange(RIGHT, buff=0.55)
            conn = VGroup(*[Line(nodes[i].get_right(), nodes[i + 1].get_left(), color=GOLD_DIM, stroke_width=2) for i in range(6)])
            self.play(LaggedStart(*[GrowFromCenter(n) for n in nodes], lag_ratio=0.2), run_time=2.2)
            self.play(Create(conn), run_time=0.8)

        # ---------- c18: title card
        with self.say() as d:
            self.play(nodes.animate.scale(0.45).to_edge(DOWN, buff=0.7).set_opacity(0.7), FadeOut(conn), run_time=0.9)
            k = kicker("a mindscope documentary")
            t1 = TB("ECONOMICS", 84, WHITE_)
            t2 = T("The Hidden Rules That Control Your World", 32, GOLD)
            tt = VGroup(k, t1, t2).arrange(DOWN, buff=0.35).shift(UP * 0.4)
            self.play(FadeIn(k), Write(t1), run_time=1.4)
            self.play(FadeIn(t2, shift=UP * 0.2), run_time=0.8)

        self.play(FadeOut(VGroup(tt, nodes)), run_time=1.0)
