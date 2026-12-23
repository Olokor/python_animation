"""Chapter 7: The 2012 Breakthrough."""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *

KINDS = ["cat", "dog", "car", "ship", "bird", "cup"]


class CH07_TITLE(DocScene):
    SHOW_CHROME = False

    def build(self):
        chapter_card(self, 7, "The 2012 Breakthrough")


class CH07_SC01(DocScene):
    def build(self):
        # one photo, one question
        ph = photo_card("cat", 2.4).move_to([-3.6, 0.2, 0])
        q = VGroup(T("What is in", 34, WHITE_, BOLD), T("this picture?", 34, GREEN, BOLD)).arrange(
            DOWN, buff=0.12, aligned_edge=LEFT).move_to([1.8, 0.6, 0])
        pc = monitor(1.6, 1.1).move_to([1.2, -1.3, 0])
        qm = T("?", 40, AMBER, BOLD).move_to(pc.screen)
        self.play(FadeIn(ph, scale=0.8), run_time=0.7)
        self.play(FadeIn(q, shift=LEFT * 0.3), FadeIn(pc), FadeIn(qm), run_time=0.8)
        self.play(Wiggle(qm), run_time=0.9)
        self.at(0.2)
        self.wipe()
        # ImageNet wall
        wall = VGroup(*[photo_card(KINDS[(i * 5 + i // 9) % 6], 0.78) for i in range(54)]).arrange_in_grid(6, 9, buff=0.1)
        wall.scale(0.92).move_to([-2.4, -0.55, 0])
        name = at_left(title_block("IMAGENET", "A vast library of labeled pictures", size=28), 2.85)
        self.play(FadeIn(name), LaggedStart(*[FadeIn(w, scale=0.5) for w in wall], lag_ratio=0.02), run_time=2.4)
        ff = scientist(1, 0.8).stand([4.0, -3.2, 0])
        fl = VGroup(T("Fei-Fei Li", 17, WHITE_, BOLD), T("led the team that built it", 13, GREY_)).arrange(DOWN, buff=0.04
                                                                                                    ).next_to(ff, UP, buff=0.12)
        n1 = VGroup(T("1.2 million+", 30, GREEN, BOLD), label("training images", 15)).arrange(DOWN, buff=0.06).move_to([5.6, 2.2, 0])
        n2 = VGroup(T("1,000", 30, GREEN, BOLD), label("categories", 15)).arrange(DOWN, buff=0.06).move_to([5.6, 0.9, 0])
        self.play(FadeIn(ff, shift=LEFT * 0.3), FadeIn(fl), run_time=0.7)
        self.play(FadeIn(n1, shift=UP * 0.2), ff.raise_arm(L_, 110), run_time=0.7)
        self.play(FadeIn(n2, shift=UP * 0.2), run_time=0.6)
        tags = VGroup(*[tag(KINDS[(i * 5 + i // 9) % 6], AMBER, 9).move_to(wall[i].get_bottom() + UP * 0.1) for i in (3, 14, 22, 31, 40, 47)])
        self.play(LaggedStart(*[FadeIn(t, scale=0.5) for t in tags], lag_ratio=0.15), run_time=1.2)
        self.at(0.66)
        self.wipe()
        # stuck
        bc = BarChart([28.2, 25.8], ["2010 winner", "2011 winner"], 4.6, 3.4, [GREY_, GREY_], 34, "{:.1f}%", 0.5, 17
                      ).move_to([-2.6, -0.6, 0])
        ht = at_left(title_block("THE YEARLY CONTEST", "Error rate of the best system", size=30), 2.75)
        self.play(FadeIn(ht), FadeIn(bc.base), bc.grow(0), run_time=1.0)
        self.play(bc.grow(1), run_time=0.9)
        st = VGroup(T("wrong roughly", 26, WHITE_, BOLD), T("a quarter of the time", 26, AMBER, BOLD)).arrange(
            DOWN, buff=0.1, aligned_edge=LEFT).move_to([3.4, 0.6, 0])
        snail = label("and progress had slowed to a crawl", 17).next_to(st, DOWN, buff=0.35, aligned_edge=LEFT)
        nt = label("top-5 error, ImageNet challenge", 12, GREY_D).move_to([-2.6, -3.3, 0])
        self.play(FadeIn(st, shift=LEFT * 0.3), FadeIn(nt), run_time=0.7)
        self.play(FadeIn(snail), run_time=max(0.4, self.left() - 0.5))


class CH07_SC02(DocScene):
    def build(self):
        fl = floor_line(FW, -3.0)
        trio = VGroup(scientist(0, 0.95).stand([-4.9, -3.0, 0]), scientist(1, 0.95).stand([-3.3, -3.0, 0]),
                      scientist(2, 0.95).stand([-1.7, -3.0, 0]))
        names = VGroup(*[VGroup(T(a, 14, WHITE_, BOLD), T(b, 11, GREY_)).arrange(DOWN, buff=0.03) for a, b in
                         (("Alex Krizhevsky", "student"), ("Ilya Sutskever", "student"), ("Geoffrey Hinton", "advisor"))])
        for i, (n, p) in enumerate(zip(names, trio)):
            n.next_to(p, UP, buff=0.12 + (0.42 if i == 1 else 0))
        uni = tag("UNIVERSITY OF TORONTO").move_to([-3.3, 2.9, 0])
        self.play(Create(fl), FadeIn(uni), LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in trio], lag_ratio=0.2), run_time=1.1)
        self.play(LaggedStart(*[FadeIn(n) for n in names], lag_ratio=0.3), run_time=1.0)
        self.at(0.24)
        # rules vs examples
        rules = VGroup(panel(4.4, 2.3, 0.14, "#0E1114"),
                       *[T(s, 13, GREY_L, font="DejaVu Sans Mono").move_to([0, 0.55 - 0.42 * i, 0]) for i, s in
                         enumerate(("IF pointy_ears", "AND whiskers", "AND NOT too_big ...", "THEN cat"))]).move_to([3.6, 1.7, 0])
        rl = label("writing rules by hand", 15).next_to(rules, UP, buff=0.12)
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 7).scale(0.8).move_to(rules)
        self.play(FadeIn(rules, shift=LEFT * 0.3), FadeIn(rl), run_time=0.8)
        self.play(Create(x), rules.animate.fade(0.5), run_time=0.6)
        net = NeuralNet((3, 5, 5, 2), 3.4, 1.9, 0.1).move_to([4.1, -1.5, 0])
        exs = VGroup(*[photo_card(k, 0.6) for k in ("cat", "dog", "cat")]).arrange(DOWN, buff=0.1).move_to([1.3, -1.5, 0])
        nl = label("show examples, let it adjust itself", 15, GREEN_L).next_to(net, DOWN, buff=0.2).shift(LEFT * 0.9)
        self.play(FadeIn(exs, shift=RIGHT * 0.3), FadeIn(net), FadeIn(nl), trio[0].raise_arm(R_, 70), run_time=0.9)
        self.play(net.pulse(run_time=1.6))
        self.at(0.66)
        # what it had lacked
        self.play(FadeOut(VGroup(rules, rl, x)), run_time=0.4)
        old = tag("an idea decades old", GREY_D, 14, WHITE_).move_to([3.6, 2.8, 0])
        gs = VGroup()
        for i, (n, c) in enumerate((("enough data", AMBER), ("enough computing power", GREEN))):
            bg = Rectangle(width=4.2, height=0.34, fill_color=PANEL_L, fill_opacity=1, stroke_width=0)
            fg = Rectangle(width=0.5, height=0.34, fill_color=c, fill_opacity=1, stroke_width=0).align_to(bg, LEFT)
            g = VGroup(label(n, 16), VGroup(bg, fg)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([3.6, 1.8 - i * 1.0, 0])
            gs.add(g)
        self.play(FadeIn(old), FadeIn(gs), run_time=0.6)
        self.play(gs[0][1][1].animate.stretch_to_fit_width(4.2, about_edge=LEFT), run_time=1.2)
        self.play(gs[1][1][1].animate.stretch_to_fit_width(4.2, about_edge=LEFT), net.pulse(run_time=1.4),
                  run_time=max(1.0, self.left() - 0.5))


class CH07_SC03(DocScene):
    def build(self):
        ph = photo_card("cat", 1.5).move_to([-5.6, 0.6, 0])
        nums = matrix(4, 4, 0.36, 5, GREY_, 10).move_to([-5.6, 0.6, 0])
        net = NeuralNet((4, 6, 6, 6, 3), 7.0, 3.6, 0.13).move_to([0.2, 0.6, 0])
        self.play(FadeIn(ph, scale=0.8), run_time=0.6)
        self.play(FadeOut(ph, scale=0.9), FadeIn(nums, scale=0.9), run_time=0.8)
        gl = label("a grid of numbers", 14).next_to(nums, DOWN, buff=0.15)
        self.play(FadeIn(gl), LaggedStart(*[FadeIn(c, scale=0.5) for c in net.layers], lag_ratio=0.15),
                  LaggedStart(*[FadeIn(e) for e in net.edges], lag_ratio=0.15), run_time=1.6)
        stage = [("edges and colors", 1), ("textures and shapes", 2), ("whole objects", 3)]
        labs = VGroup()
        for s, i in stage:
            self.at(0.14 + 0.07 * i)
            col = net.layers[i]
            t = T(s, 15, GREEN_L, BOLD).next_to(col, UP, buff=0.6 if i == 2 else 0.22)
            labs.add(t)
            self.play(FadeIn(t, shift=DOWN * 0.15), *[n.animate.set_fill(GREEN_D, 1) for n in col], run_time=0.7)
        outs = VGroup(*[T(s, 16, GREY_L, BOLD).next_to(n, RIGHT, buff=0.2) for s, n in zip(("cat", "dog", "ship"), net.layers[-1])])
        self.play(FadeIn(outs), run_time=0.4)
        self.at(0.44)
        # training loop
        acc_bg = RoundedRectangle(width=7.0, height=0.3, corner_radius=0.02, fill_color=PANEL_L, fill_opacity=1, stroke_width=0
                                  ).move_to([0.2, -2.3, 0])
        acc = Rectangle(width=0.3, height=0.3, fill_color=GREEN, fill_opacity=1, stroke_width=0
                        ).align_to(acc_bg, LEFT).align_to(acc_bg, DOWN)
        al = label("correct guesses", 15).next_to(acc_bg, LEFT, buff=0.2)
        rd = VGroup(T("round 1", 15, GREY_, BOLD)).next_to(acc_bg, RIGHT, buff=0.2)
        self.play(FadeIn(acc_bg), FadeIn(acc), FadeIn(al), FadeIn(rd), run_time=0.5)
        rng = np.random.default_rng(4)
        seq = [(1, False), (2, False), (0, True), (1, False), (0, True), (0, True)]
        per = max(0.9, (self.left() - 1.9) / len(seq))
        for k, (g, ok) in enumerate(seq):
            self.play(net.pulse(run_time=per * 0.45))
            mark = Circle(radius=0.22, stroke_color=GREEN if ok else RED_, stroke_width=4).move_to(net.layers[-1][g])
            new_rd = VGroup(T(f"round {[1, 10, 100, 1000, 10000, 100000][k]:,}", 15, GREY_, BOLD)).move_to(rd, aligned_edge=LEFT)
            edge_anims = []
            for eg in net.edges:
                for e in rng.choice(len(eg), 8, replace=False):
                    edge_anims.append(eg[int(e)].animate.set_stroke(GREEN if rng.random() < 0.3 + 0.1 * k else GREY_,
                                                                    width=rng.uniform(0.8, 3.2), opacity=rng.uniform(0.2, 0.8)))
            self.play(Create(mark), outs[g].animate.set_color(GREEN_L if ok else RED_), *edge_anims, Transform(rd, new_rd),
                      acc.animate.stretch_to_fit_width(0.3 + 6.7 * (k + 1) / 6.5, about_edge=LEFT), run_time=per * 0.35)
            self.play(FadeOut(mark), outs[g].animate.set_color(GREY_L), run_time=per * 0.2)
        self.play(outs[0].animate.set_color(GREEN_L).scale(1.3), run_time=max(0.3, self.left() - 0.5))


class CH07_SC04(DocScene):
    def build(self):
        A = matrix(4, 4, 0.4, 31, GREEN, 11).move_to([-5.0, 1.6, 0])
        B = matrix(4, 4, 0.4, 32, GREEN, 11).move_to([-2.6, 1.6, 0])
        x_ = T("×", 30, GREY_L).move_to([-3.8, 1.6, 0])
        ml = label("all that nudging is matrix arithmetic", 16).move_to([-3.8, 0.35, 0])
        self.play(FadeIn(A), FadeIn(x_), FadeIn(B), FadeIn(ml), run_time=0.9)
        c1 = gpu_card(3.6, "GTX 580").move_to([3.4, 2.0, 0])
        c2 = gpu_card(3.6, "GTX 580").move_to([3.4, 0.3, 0])
        self.play(FadeIn(c1, shift=LEFT * 0.4), run_time=0.6)
        self.play(FadeIn(c2, shift=LEFT * 0.4), run_time=0.6)
        for c in (c1, c2):
            spin(c.fans[0], 6); spin(c.fans[1], 6)
        w = wire([B.get_right() + RIGHT * 0.2, [0.6, 1.6, 0], [0.9, 1.15, 0], [1.4, 1.15, 0]], GREEN, 3, 0.7)
        two = tag("two gaming cards", GREEN, 15).move_to([3.4, 3.15, 0])
        self.play(Create(w), FadeIn(two), run_time=0.6)
        self.add(Flow(w, 5, GREEN_L, 0.7, 0.05))
        self.at(0.3)
        # from a shop, code in CUDA
        shelf = VGroup(Line([-6.2, -1.6, 0], [-1.6, -1.6, 0]).set_stroke("#6B5A4B", 6),
                       *[RoundedRectangle(width=1.1, height=1.3, corner_radius=0.06, fill_color=c, fill_opacity=1, stroke_color=WHITE_,
                                          stroke_width=1.5).move_to([-5.4 + 1.5 * i, -0.9, 0]) for i, c in enumerate(("#1F4A30", "#3A2A5A", "#1F4A30"))],
                       *[T("GPU", 13, WHITE_, BOLD).move_to([-5.4 + 1.5 * i, -0.9, 0]) for i in range(3)])
        sl = label("the kind you could buy in a shop", 15).next_to(shelf, DOWN, buff=0.2)
        self.play(FadeOut(VGroup(A, B, x_, ml)), w.animate.set_stroke(opacity=0.25), FadeIn(shelf, shift=UP * 0.3), FadeIn(sl), run_time=0.9)
        ak = scientist(0, 0.75).stand([-0.4, -3.3, 0])
        code = VGroup(panel(2.6, 1.3, 0.12, "#0E1114"), *[Line([-1.0, 0.3 - 0.25 * i, 0], [-1.0 + w_, 0.3 - 0.25 * i, 0]
                                                               ).set_stroke(c, 4) for i, (w_, c) in enumerate(((1.6, GREEN_L), (1.1, BLUE_), (1.8, PURPLE_)))],
                      tag("CUDA", GREEN, 11).move_to([0.85, 0.42, 0])).move_to([1.6, -2.2, 0])
        self.play(FadeIn(ak, shift=UP * 0.3), FadeIn(code, shift=LEFT * 0.3), run_time=0.8)
        self.play(ak.talking(1.2, 25, R_), run_time=1.2)
        self.at(0.68)
        # days, not ages
        days = VGroup(*[VGroup(panel(0.62, 0.62, 0.08), T(str(i + 1), 15, GREY_L, BOLD)) for i in range(6)]).arrange(RIGHT, buff=0.1
                                                                                                                 ).move_to([4.4, -1.7, 0])
        dl = VGroup(T("about 5 to 6 days", 22, GREEN, BOLD), label("of training on the two GPUs", 14)).arrange(DOWN, buff=0.06
                                                                                                           ).next_to(days, DOWN, buff=0.25)
        self.play(FadeIn(days), run_time=0.4)
        self.play(LaggedStart(*[d[0].animate.set_fill(GREEN_D).set_stroke(GREEN) for d in days], lag_ratio=0.6), FadeIn(dl),
                  run_time=max(1.2, self.left() - 1.2))
        self.play(Indicate(dl[0], color=GREEN_L, scale_factor=1.08), run_time=max(0.3, self.left() - 0.5))


class CH07_SC05(DocScene):
    def build(self):
        ht = at_left(title_block("IMAGENET 2012", "Error rate", size=30), 2.75)
        bc = BarChart([26.2, 15.3], ["runner-up", "Toronto network"], 5.0, 3.8, [GREY_, GREEN], 30, "{:.1f}%", 0.5, 18
                      ).move_to([-3.0, -0.7, 0])
        self.play(FadeIn(ht), FadeIn(bc.base), bc.grow(0), run_time=1.1)
        self.at(0.1)
        self.play(bc.grow(1), run_time=1.2)
        nm = tag("later known as AlexNet", GREEN, 14).next_to(bc.bars[1], RIGHT, buff=0.25)
        gap = DashedLine(bc.bars[0].get_top() + RIGHT * 0.6, [bc.bars[1].get_center()[0], bc.bars[0].get_top()[1], 0]).set_stroke(AMBER, 2)
        br = Line([bc.bars[1].get_center()[0], bc.bars[0].get_top()[1], 0], bc.bars[1].get_top() + UP * 0.55).set_stroke(AMBER, 3)
        land = VGroup(T("A landslide", 40, WHITE_, BOLD, font=FONT_DISPLAY),
                      label("in a field used to fighting over fractions of a point", 15)).arrange(DOWN, buff=0.15).move_to([3.4, 1.6, 0])
        self.play(FadeIn(nm), Create(gap), Create(br), run_time=0.8)
        self.play(FadeIn(land, shift=LEFT * 0.3), Flash(bc.bars[1].get_top(), color=GREEN_L, flash_radius=0.5), run_time=0.9)
        self.at(0.36)
        self.wipe()
        # credit, precisely
        head = headline("Who gets the credit?", 34).move_to([0, 2.95, 0])
        cs = VGroup()
        data = [("Researchers", "decades of ideas", scientist(2, 0.5), BLUE_), ("ImageNet", "the data", photo_card("bird", 0.9), AMBER),
                ("GPUs + CUDA", "made it practical", chip(1.0, "", GREEN, 6, 3), GREEN)]
        for i, (a, b, ic, c) in enumerate(data):
            p = panel(3.7, 3.4, 0.16, PANEL, c, 2).move_to([-4.3 + 4.3 * i, 0.3, 0])
            ic.move_to(p.get_center() + UP * 0.55)
            t = VGroup(T(a, 22, WHITE_, BOLD), T(b, 15, GREY_L)).arrange(DOWN, buff=0.08).move_to(p.get_bottom() + UP * 0.65)
            cs.add(VGroup(p, ic, t))
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=0.5)
        no = tag("NVIDIA did not invent deep learning", AMBER, 15).move_to([0, -2.0, 0])
        self.play(FadeIn(no, scale=0.85), run_time=0.6)
        for i in range(3):
            self.at(0.52 + 0.1 * i)
            self.play(FadeIn(cs[i], shift=UP * 0.3), run_time=0.8)
        plus = VGroup(T("+", 36, GREY_L, BOLD).move_to([-2.15, 0.3, 0]), T("+", 36, GREY_L, BOLD).move_to([2.15, 0.3, 0]))
        self.play(FadeIn(plus), run_time=0.4)
        fin = headline("Suddenly the experiment fit on a desk", 30, GREEN).move_to([0, -2.9, 0])
        self.play(FadeIn(fin, shift=UP * 0.2), Indicate(cs[2][0], color=GREEN_L, scale_factor=1.03), run_time=max(0.5, self.left() - 0.5))
