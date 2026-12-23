from common import *

PRINCIPLES = ["Incentives", "Opportunity cost", "Prices", "Price controls", "Profit & loss", "Wages", "Trade"]


class S09(DocScene):
    KEY = "s09"

    def construct(self):
        frame = self.camera.frame
        # c1 back to the city
        with self.say() as d:
            kinds = ["supermarket", "restaurant", "farm", "factory", "government", "bank", "house", "port"]
            city = VGroup()
            for i, k in enumerate(kinds):
                a = PI / 2 + i * TAU / 8
                city.add(building(k, 0.92).move_to([5.1 * np.cos(a), 2.5 * np.sin(a) - 0.15, 0]))
            city.set_opacity(0.35)
            al = alex(1.4).move_to(DOWN * 0.4)
            self.play(FadeIn(city), FadeIn(al, shift=UP * 0.3), run_time=1.4)
            k_ = kicker("bringing it together").to_edge(UP, buff=0.4)
            self.play(FadeIn(k_), run_time=0.6)

        # c2 the question
        with self.say() as d:
            q = VGroup(T("How does an economy coordinate", 34, WHITE_), TB("millions of decisions", 34, GOLD), T("by people who don't know one another?", 34, WHITE_)).arrange(DOWN, buff=0.15)
            bg = panel(q.width + 0.8, q.height + 0.6, BG, GOLD_DIM).move_to(q)
            VGroup(bg, q).move_to(UP * 0.3)
            self.play(FadeOut(al), FadeIn(bg), FadeIn(q, shift=UP * 0.2), run_time=1.0)

        # c3..c9 seven nodes
        self.play(FadeOut(VGroup(bg, q, k_)), city.animate.set_opacity(0.12), run_time=0.6)
        nodes = VGroup()
        for i, name in enumerate(PRINCIPLES):
            ang = PI / 2 - i * TAU / 7
            pos = np.array([3.6 * np.cos(ang), 2.6 * np.sin(ang) - 0.2, 0])
            c_ = Circle(radius=0.42).set_fill(PANEL, 1).set_stroke(GOLD, 2.5).move_to(pos)
            n = TB(str(i + 1), 28, GOLD).move_to(c_)
            lab = T(name, 22, WHITE_)
            off = pos / np.linalg.norm(pos)
            lab.next_to(c_, off if abs(off[1]) > 0.5 else (RIGHT if off[0] > 0 else LEFT), buff=0.15)
            nodes.add(VGroup(c_, n, lab))
        chain = VGroup(*[Line(nodes[i][0].get_center(), nodes[i + 1][0].get_center(), color=GOLD, stroke_width=2.5, stroke_opacity=0.7) for i in range(6)])
        for l_ in chain:
            l_.set_z_index(-1)
        for i in range(7):
            with self.say() as d:
                an = [GrowFromCenter(nodes[i][0]), FadeIn(nodes[i][1]), FadeIn(nodes[i][2], shift=nodes[i][0].get_center() * 0.05)]
                if i:
                    an.append(Create(chain[i - 1]))
                self.play(*an, run_time=0.8)
                self.play(Indicate(nodes[i][0], color=WHITE_, scale_factor=1.15), run_time=0.6)

        # c10 all connected: one system
        with self.say() as d:
            cross = VGroup()
            for i in range(7):
                for j in range(i + 2, 7):
                    if (i, j) in ((0, 6),):
                        continue
                    cross.add(Line(nodes[i][0].get_center(), nodes[j][0].get_center(), color=BLUE_LT, stroke_width=1.2, stroke_opacity=0.35))
            close = Line(nodes[6][0].get_center(), nodes[0][0].get_center(), color=GOLD, stroke_width=2.5, stroke_opacity=0.7)
            for l_ in (*cross, close):
                l_.set_z_index(-1)
            self.play(Create(close), Create(cross, lag_ratio=0.05), run_time=1.6)
            one = TB("one system", 30, GOLD).move_to(DOWN * 0.2)
            self.play(FadeIn(one, scale=0.8), *[pulse_along(l_, GOLD, 4, run_time=1.4) for l_ in chain], run_time=1.4)
            self.play(frame.animate.scale(1.12), city.animate.set_opacity(0.3), run_time=1.2)

        # c11 the fuel cascade (part 1)
        with self.say() as d:
            self.play(FadeOut(VGroup(nodes, chain, cross, close, one, city)), frame.animate.scale(1 / 1.12), run_time=0.8)
            steps = [
                ("Fuel price", RED_, True), ("Transport costs", GOLD, True), ("Delivery costs", GOLD, True),
                ("Business costs", GOLD, True), ("Consumer spending", BLUE_LT, None), ("Wage demands", BLUE_LT, True), ("Government policy", WHITE_, None),
            ]
            boxes = VGroup()
            for name, col, up in steps:
                t = T(name, 22, col)
                if up is True:
                    t = VGroup(t, Arrow(DOWN * 0.18, UP * 0.18, color=col, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.4)).arrange(RIGHT, buff=0.1)
                elif up is None:
                    t = VGroup(t, T("adjusts", 20, MUTED)).arrange(RIGHT, buff=0.12)
                b = RoundedRectangle(corner_radius=0.15, width=t.width + 0.45, height=0.75).set_fill(PANEL, 1).set_stroke(col, 2)
                t.move_to(b)
                boxes.add(VGroup(b, t))
            row1 = VGroup(*boxes[:4]).arrange(RIGHT, buff=0.55).move_to(UP * 1.4)
            row2 = VGroup(*boxes[4:]).arrange(RIGHT, buff=0.55).move_to(DOWN * 1.2)
            ars = VGroup()
            for i in range(6):
                a_, b_ = boxes[i], boxes[i + 1]
                if i == 3:
                    ars.add(CurvedArrow(a_.get_bottom(), b_.get_top() + RIGHT * 0.2, angle=-PI / 3, color=GOLD_DIM))
                else:
                    ars.add(Arrow(a_.get_right(), b_.get_left(), buff=0.08, color=GOLD_DIM, stroke_width=3))
            fuel = building("fuel", 0.6, label=False).next_to(boxes[0], UP, buff=0.3)
            tr = truck(1.0).next_to(boxes[1], UP, buff=0.3)
            self.play(FadeIn(fuel), FadeIn(boxes[0], shift=UP * 0.2), run_time=0.7)
            self.play(GrowArrow(ars[0]), FadeIn(boxes[1], shift=RIGHT * 0.2), FadeIn(tr), run_time=0.7)
            self.wait(max(0, d * 0.35))
            self.play(GrowArrow(ars[1]), FadeIn(boxes[2], shift=RIGHT * 0.2), run_time=0.7)

        # c12 businesses face higher costs
        with self.say() as d:
            self.play(GrowArrow(ars[2]), FadeIn(boxes[3], shift=RIGHT * 0.2), run_time=0.7)
            opts = VGroup(*[T(x, 18, MUTED) for x in ("raise prices", "cut margins", "change operations")]).arrange(DOWN, buff=0.06).next_to(boxes[3], UP, buff=0.2)
            self.play(FadeIn(opts), run_time=0.7)

        # c13 consumers, workers, government
        with self.say() as d:
            per = max(0.8, (d - 0.3) / 3)
            self.play(Create(ars[3]), FadeIn(boxes[4], shift=DOWN * 0.2), run_time=0.8)
            self.wait(max(0, per - 0.8))
            self.play(GrowArrow(ars[4]), FadeIn(boxes[5], shift=RIGHT * 0.2), run_time=0.7)
            self.wait(max(0, per - 0.7))
            self.play(GrowArrow(ars[5]), FadeIn(boxes[6], shift=RIGHT * 0.2), run_time=0.7)

        # c14 one event, economy-wide
        with self.say() as d:
            ring = Circle(radius=0.3).move_to(boxes[0]).set_stroke(RED_, 4)
            self.play(ring.animate.scale(30).set_stroke(opacity=0), *[Indicate(b, color=GOLD, scale_factor=1.06) for b in boxes], run_time=1.6)
            self.remove(ring)
            msg = TB("One event. Consequences everywhere.", 30, WHITE_).to_edge(DOWN, buff=0.5)
            self.play(FadeIn(msg, shift=UP * 0.2), run_time=0.7)

        # c15 look beyond the announcement
        with self.say() as d:
            self.play(FadeOut(VGroup(boxes, ars, fuel, tr, opts, msg)), run_time=0.6)
            ann = VGroup(panel(3.6, 1.4, PANEL_2, MUTED), T("Announcement", 28, MUTED))
            ann[1].move_to(ann[0])
            ann.move_to(LEFT * 3.6)
            cons = VGroup(panel(3.6, 1.4, PANEL_2, GOLD, sw=3), TB("Consequences", 30, GOLD))
            cons[1].move_to(cons[0])
            cons.move_to(RIGHT * 3.6)
            ar = Arrow(ann.get_right(), cons.get_left(), buff=0.2, color=GOLD, stroke_width=4)
            self.play(FadeIn(ann), run_time=0.6)
            self.wait(max(0, d * 0.3))
            self.play(GrowArrow(ar), FadeIn(cons, shift=LEFT * 0.2), run_time=0.9)

        # c16..c19 four questions grid
        self.play(FadeOut(VGroup(ann, cons, ar)), run_time=0.5)
        pairs = [
            ("Promise: cheaper housing", "Ask: what happens to construction and supply?"),
            ("Promise: higher wages", "Ask: how will businesses, workers and prices respond?"),
            ("An attractive deal", "Ask: what incentives are built in?"),
            ("A purchase", "Ask: what else could that money have done?"),
        ]
        cards = VGroup()
        for head, body in pairs:
            p = panel(6.3, 2.2, PANEL, GOLD_DIM)
            h = TB(head, 26, WHITE_)
            words = body.split(" ")
            mid = len(words) // 2 + 1
            b1 = T(" ".join(words[:mid]), 22, GOLD)
            b2 = T(" ".join(words[mid:]), 22, GOLD)
            txt = VGroup(h, b1, b2).arrange(DOWN, buff=0.18).move_to(p)
            cards.add(VGroup(p, txt))
        cards.arrange_in_grid(2, 2, buff=(0.35, 0.35)).shift(DOWN * 0.1)
        for c_ in cards:
            with self.say() as d:
                self.play(FadeIn(c_[0]), FadeIn(c_[1][0], shift=DOWN * 0.15), run_time=0.6)
                self.wait(max(0, d * 0.3 - 0.6))
                self.play(FadeIn(c_[1][1:], shift=UP * 0.15), c_[0].animate.set_stroke(GOLD, 2.5), run_time=0.7)

        # c20 an economic claim
        with self.say() as d:
            self.play(FadeOut(cards), run_time=0.6)
            bub = VGroup(RoundedRectangle(corner_radius=0.4, width=6.4, height=1.6).set_fill(PANEL_2, 1).set_stroke(MUTED, 2),
                         Polygon([-0.3, 0, 0], [0.3, 0, 0], [-0.5, -0.6, 0]).set_fill(PANEL_2, 1).set_stroke(width=0))
            bub[1].next_to(bub[0], DOWN, buff=-0.05).shift(LEFT * 1.8)
            claim = T("“This will fix everything.”", 32, WHITE_).move_to(bub[0])
            G = VGroup(bub, claim).move_to(UP * 0.8)
            self.play(FadeIn(G, scale=0.9), run_time=0.8)
            sc = T("sounds convincing…", 24, MUTED).next_to(G, DOWN, buff=0.6)
            self.play(FadeIn(sc), run_time=0.6)
            lens = VGroup(Circle(radius=0.55).set_stroke(GOLD, 5), Line(ORIGIN, DR * 0.6, color=GOLD, stroke_width=8))
            lens[1].shift(lens[0].point_at_angle(-PI / 4))
            lens.move_to(G.get_right() + RIGHT * 0.6 + DOWN * 0.4)
            self.play(FadeIn(lens), lens.animate.move_to(claim.get_center() + DOWN * 0.1), run_time=1.2)

        # c21 the four checks
        with self.say() as d:
            self.play(FadeOut(VGroup(G, sc, lens)), run_time=0.5)
            checks = VGroup(*[VGroup(TB("✓", 34, GOLD), T(x, 34, WHITE_)).arrange(RIGHT, buff=0.3) for x in ("Ask questions", "Look at evidence", "Examine the trade-offs", "Understand the assumptions")])
            checks.arrange(DOWN, buff=0.38, aligned_edge=LEFT)
            per = max(0.8, (d - 0.5) / 4)
            for c_ in checks:
                self.play(FadeIn(c_, shift=RIGHT * 0.3), run_time=0.6)
                self.wait(max(0, per - 0.6))

        # c22 final definition
        with self.say() as d:
            self.play(FadeOut(checks), run_time=0.5)
            l1 = T("Economics isn't about memorising complicated words.", 32, MUTED)
            l2 = VGroup(T("It's about how people decide", 38, WHITE_), TB("when resources are limited", 38, GOLD)).arrange(DOWN, buff=0.15)
            l3 = T("and the consequences of those decisions.", 38, WHITE_)
            g = VGroup(l1, l2, l3).arrange(DOWN, buff=0.4)
            self.play(FadeIn(l1), run_time=0.8)
            self.wait(max(0, d * 0.3 - 0.8))
            self.play(FadeIn(l2, shift=UP * 0.2), run_time=1.0)
            self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.8)
        self.play(FadeOut(g), run_time=1.0)
