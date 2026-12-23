import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *

STAGES = ["A new idea", "Early gains", "Social hype", "Crowd rushes in", "Detached from value", "Panic", "Collapse"]
# price path per stage: (x0, x1, function)
KN = [(0, 0, 1.0), (10, 10, 1.6), (20, 20, 10.0), (30, 30, 26.0), (40, 40, 55.0), (50, 50, 94.0), (58, 58, 78.0), (70, 70, 7.0)]


def nova_logo(size=1.0):
    hexa = RegularPolygon(6).scale(0.55).set_fill(BLUE_DEEP, 1).set_stroke(GOLD, 3)
    star = Star(4, outer_radius=0.3, inner_radius=0.1).set_fill(GOLD_LIGHT, 1).set_stroke(width=0)
    t = T("NOVA", 30, WHITE_, weight=BOLD)
    return VGroup(VGroup(hexa, star), t).arrange(RIGHT, buff=0.25).scale(size)


def price_fn(x):
    xs = [k[0] for k in KN]
    ys = [k[2] for k in KN]
    base = np.interp(x, xs, ys)
    if 50 <= x <= 58:
        base += 3.0 * np.sin((x - 50) * 1.6)
    elif 20 <= x < 50:
        base += 0.8 * np.sin(x * 1.3) * (base / 30)
    return max(base, 0.5)


def tulip(color="#D4574A"):
    stem = Line(DOWN * 0.7, DOWN * 0.05).set_stroke("#5E9C6A", 5)
    leaf = Ellipse(width=0.22, height=0.5).set_fill("#5E9C6A", 1).set_stroke(width=0).rotate(-0.6).move_to(DOWN * 0.45 + RIGHT * 0.15)
    cup = Polygon([-0.3, 0.0, 0], [-0.35, 0.45, 0], [-0.15, 0.3, 0], [0, 0.5, 0], [0.15, 0.3, 0], [0.35, 0.45, 0], [0.3, 0.0, 0]).set_fill(color, 1).set_stroke(width=0)
    return VGroup(stem, leaf, cup)


class Ch05(DocScene):
    CHAPTER = "ch05"

    def construct(self):
        self.chapter_card(5, "The Greed Trap")
        self.fomo()
        self.bubble()
        self.history()
        self.distortion()
        self.end_chapter()

    def fomo(self):
        with self.say("c5_01"):
            friend = Person(GOLD, "Your friend", mood="big").move_to(LEFT * 3.6 + 0.9 * DOWN)
            ph = VGroup(RoundedRectangle(width=1.6, height=2.6, corner_radius=0.2).set_fill(DEEP, 1).set_stroke(GREY_, 3))
            ln = VMobject().set_points_smoothly([[-0.55, -0.8, 0], [-0.2, -0.6, 0], [0.1, -0.1, 0], [0.3, 0.3, 0], [0.55, 0.9, 0]]).set_stroke(GOLD, 4)
            pct = T("+840%", 26, GOLD, weight=BOLD).move_to(UP * 0.95)
            ph.add(ln, pct)
            ph.next_to(friend, RIGHT, buff=0.4).shift(0.6 * UP)
            self.play(FadeIn(friend, shift=0.3 * UP), run_time=0.8)
            self.cue("soar")
            self.play(FadeIn(ph[0]), run_time=0.4)
            self.play(Create(ln), FadeIn(pct, scale=1.3), run_time=1.0)
            self.cue("talking")
            bub = VGroup(RoundedRectangle(width=3.4, height=0.9, corner_radius=0.3).set_fill(WHITE_, 1).set_stroke(width=0),
                         T("I got in early!", 26, DEEP, weight=SEMIBOLD))
            bub[1].move_to(bub[0])
            bub.next_to(friend, UP, buff=0.4).shift(LEFT * 0.3)
            self.play(FadeIn(bub, scale=0.6), run_time=0.5)
            self.cue("question")
            you = Person(JORDAN_C, "You", mood="worry").move_to(RIGHT * 3.8 + 0.9 * DOWN)
            dots = VGroup(*[Circle(r).set_fill(WHITE_, 0.9).set_stroke(width=0) for r in (0.08, 0.12, 0.16)])
            for i, d in enumerate(dots):
                d.move_to(you.head.get_center() + UP * (0.7 + 0.35 * i) + LEFT * 0.2 * i)
            th = VGroup(Ellipse(width=4.2, height=1.3).set_fill(WHITE_, 0.95).set_stroke(width=0),
                        T("What if I'm missing out?", 26, DEEP, weight=SEMIBOLD))
            th[1].move_to(th[0])
            th.next_to(dots[-1], UL, buff=0.05).shift(0.3 * RIGHT)
            self.play(FadeIn(you, shift=0.3 * LEFT), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.3), run_time=0.6)
            self.play_to("missing", FadeIn(th, scale=0.8), offset=0.0)
        self.f1 = VGroup(friend, ph, bub, you, dots, th)
        with self.say("c5_02"):
            self.play(FadeOut(self.f1), run_time=0.6)
            fomo = H("FOMO", 140, GOLD)
            sub = T("fear of missing out", 30, MUTED).next_to(fomo, DOWN, buff=0.2)
            self.play_to("name", FadeIn(fomo, scale=1.2), offset=0.2)
            self.play(FadeIn(sub), run_time=0.5)
            self.cue("crowd")
            rng = np.random.default_rng(3)
            crowd = VGroup(*[Dot(radius=0.07, color=rng.choice([GOLD, BLUE, MUTED, ORANGE])).move_to(
                [rng.choice([-1, 1]) * rng.uniform(6, 8), rng.uniform(-4, 4), 0]) for _ in range(90)])
            self.add(crowd)
            targets = [np.array([np.cos(a), np.sin(a), 0]) * rng.uniform(2.3, 2.7) + 0.4 * DOWN for a in rng.uniform(0, TAU, 90)]
            self.play(VGroup(fomo, sub).animate.scale(0.5).to_edge(UP, buff=0.4),
                      *[d.animate.move_to(t) for d, t in zip(crowd, targets)], run_time=2.0)
            self.cue("dramatic")
            bub = Circle(2.1).set_fill(BLUE, 0.08).set_stroke("#9FC3E8", 3).shift(0.4 * DOWN)
            shine = Arc(radius=1.8, start_angle=PI * 0.6, angle=0.7, arc_center=0.4 * DOWN).set_stroke(WHITE_, 6, 0.6)
            sb = T("A speculative bubble", 36, WHITE_, weight=BOLD).shift(0.4 * DOWN)
            self.play(GrowFromCenter(bub), Create(shine), FadeIn(sb), run_time=1.0)
        self.f2 = VGroup(fomo, sub, crowd, bub, shine, sb)

    def bubble(self):
        with self.say("c5_03"):
            self.play(FadeOut(self.f2), run_time=0.6)
            _dt = T("Fictional, illustrative scenario · Not a prediction about any real asset", 24, WHITE_)
            disc = VGroup(RoundedRectangle(width=_dt.width + 0.9, height=1.2, corner_radius=0.2).set_fill(NAVY_2, 1).set_stroke(ORANGE, 2), _dt)
            disc[1].move_to(disc[0])
            disc.shift(1.2 * UP)
            self.play_to("fictional", FadeIn(disc, shift=0.2 * DOWN), offset=0.0)
            self.cue("Nova")
            logo = nova_logo(1.6).shift(1.0 * DOWN)
            self.play(FadeIn(logo[0], scale=0.5), FadeIn(logo[1], shift=0.2 * LEFT), run_time=0.9)
        # chart scene
        ch = Chart([0, 70, 10], [0, 100, 20], 10.6, 5.0, x_labels=[], y_fmt=lambda v: f"${v:.0f}").shift(0.55 * DOWN + 0.35 * RIGHT)
        ch_t = T("NOVA price (fictional)", 22, MUTED).next_to(ch.ax, UP, buff=0.15).align_to(ch.ax, LEFT)
        frame = self.camera.frame
        FW = config.frame_width
        self.cur_stage = -1

        def raw_hud(cur):
            g = VGroup()
            for i in range(len(STAGES)):
                fill = GOLD if i == cur else (GOLD_DARK if i < cur else NAVY_2)
                d = Circle(0.2).set_fill(fill, 1).set_stroke(GOLD if i <= cur else GREY_, 2)
                n = T(str(i + 1), 18, DEEP if i <= cur else MUTED, weight=BOLD).move_to(d)
                g.add(VGroup(d, n))
            g.arrange(RIGHT, buff=0.55).to_edge(UP, buff=0.35).shift(1.4 * LEFT)
            if cur >= 0:
                g.add(T(STAGES[cur], 28, GOLD, weight=SEMIBOLD).next_to(g, RIGHT, buff=0.5))
            return g
        rel0 = raw_hud(-1)[0].get_center().copy()

        def build_hud():
            g = raw_hud(self.cur_stage)
            k = frame.width / FW
            a = g[0].get_center()
            g.scale(k, about_point=a)
            g.shift(frame.get_center() + rel0 * k - a)
            return g
        hud = always_redraw(build_hud)
        price_dot = Dot(ch.c2p(0, 1), radius=0.1, color=GOLD_LIGHT)
        price_lab = always_redraw(lambda: T(f"${price_fn(ch.ax.p2c(price_dot.get_center())[0]):.0f}", 26, GOLD_LIGHT, weight=BOLD)
                                  .next_to(price_dot, UR, buff=0.08))
        crowd = VGroup()

        def set_stage(i):
            self.cur_stage = i
            self.sfx("tick", -10)
            self.wait(0.5)

        def grow(x0, x1, run_time, color=GOLD):
            seg = ch.ax.plot(price_fn, x_range=[x0, x1, 0.25], color=color, stroke_width=5)
            self.play(Create(seg), MoveAlongPath(price_dot, seg), run_time=run_time, rate_func=linear)
            self.add(price_dot)
            return seg

        def add_people(n, color=MUTED, seed=0):
            rng = np.random.default_rng(seed)
            new = VGroup()
            for _ in range(n):
                p = VGroup(Circle(0.07).set_fill(color, 1).set_stroke(width=0), RoundedRectangle(width=0.16, height=0.18, corner_radius=0.07).set_fill(color, 1).set_stroke(width=0))
                p[0].next_to(p[1], UP, buff=0.02)
                new.add(p)
            for k, p in enumerate(new):
                idx = len(crowd) + k
                p.scale(0.8).move_to(ch.ax.c2p(1, 0) + RIGHT * (idx % 40) * 0.24 + DOWN * (0.32 + (idx // 40) * 0.28))
            crowd.add(*new)
            return new

        segs = VGroup()
        with self.say("c5_04"):
            self.play(FadeOut(VGroup(disc, logo)), run_time=0.5)
            self.play(FadeIn(ch), FadeIn(ch_t), FadeIn(hud), run_time=0.9)
            self.camera.frame.save_state()
            set_stage(0)
            self.play(self.cam_anim(ch.c2p(10, 12), 7.5), FadeIn(price_dot), run_time=1.0)
            self.add(price_lab)
            self.cue("believers")
            ppl = add_people(4, BLUE, 1)
            self.play(LaggedStart(*[FadeIn(p, shift=0.2 * UP) for p in ppl], lag_ratio=0.2), run_time=0.8)
            segs.add(grow(0, 10, max(1.5, self.time_left())))
        with self.say("c5_05"):
            set_stage(1)
            segs.add(grow(10, 20, 2.6))
            self.cue("profits")
            gains = VGroup(*[T("+", 30, GOLD, weight=BOLD).next_to(p, RIGHT, buff=0.02) for p in crowd])
            self.play(LaggedStart(*[FadeIn(g, shift=0.2 * UP) for g in gains], lag_ratio=0.15), run_time=0.8)
            self.play(FadeOut(gains, shift=0.3 * UP), run_time=0.6)
        with self.say("c5_06"):
            set_stage(2)
            self.play(self.cam_anim(ch.c2p(30, 30), 10.5), run_time=1.0)
            posts = VGroup()
            texts = ["+900% 🚀".replace(" 🚀", ""), "Nova to the moon", "I quit my job", "Don't miss this", "BREAKING: Nova soars"]
            pos = [ch.c2p(9, 70), ch.c2p(28, 78), ch.c2p(46, 64), ch.c2p(13, 50), ch.c2p(40, 44)]
            for t, p in zip(texts, pos):
                card = VGroup(RoundedRectangle(width=len(t) * 0.17 + 0.6, height=0.62, corner_radius=0.12).set_fill(WHITE_, 0.95).set_stroke(width=0),
                              T(t, 22, DEEP, weight=SEMIBOLD))
                card[1].move_to(card[0])
                posts.add(card.move_to(p))
            self.play(LaggedStart(*[FadeIn(pp, scale=0.6, shift=0.2 * UP) for pp in posts], lag_ratio=0.25), run_time=1.6)
            segs.add(grow(20, 30, max(1.5, self.time_left() - 0.3)))
        with self.say("c5_07"):
            set_stage(3)
            self.play(FadeOut(posts), self.cam_anim(ch.c2p(35, 50), 13.5), run_time=1.0)
            ppl = add_people(40, MUTED, 2)
            self.play(LaggedStart(*[FadeIn(p, shift=0.2 * UP) for p in ppl], lag_ratio=0.03), run_time=1.6)
            segs.add(grow(30, 40, 2.2))
            self.cue("reason")
            loop = VGroup(T("price rises", 24, GOLD), Arrow(LEFT * 0.5, RIGHT * 0.5, color=GOLD, buff=0), T("people buy", 24, GOLD)).arrange(RIGHT, buff=0.15)
            loop.move_to(ch.c2p(18, 82))
            back = CurvedArrow(loop[2].get_bottom() + DOWN * 0.1, loop[0].get_bottom() + DOWN * 0.1, angle=-1.6, color=GOLD).set_stroke(width=3)
            self.play(FadeIn(loop), Create(back), run_time=0.9)
        with self.say("c5_08"):
            set_stage(4)
            self.play(Restore(self.camera.frame), FadeOut(VGroup(loop, back)), run_time=1.0)
            ppl = add_people(30, MUTED, 3)
            self.play(LaggedStart(*[FadeIn(p, shift=0.2 * UP) for p in ppl], lag_ratio=0.03), run_time=1.0)
            segs.add(grow(40, 50, 2.4))
            self.cue("worth")
            fv = DashedLine(ch.c2p(0, 8), ch.c2p(70, 8), dash_length=0.12).set_stroke(MUTED, 3)
            fvl = T("what Nova might really be worth", 20, MUTED).next_to(ch.c2p(52, 8), UP, buff=0.1)
            self.play(Create(fv), FadeIn(fvl), run_time=0.9)
            gap = DoubleArrow(ch.c2p(50, 10), ch.c2p(50, 91), buff=0, color=ORANGE, stroke_width=4, tip_length=0.2)
            self.play(GrowFromCenter(gap), run_time=0.6)
            self.cue("greater")
            gf = tag("“someone will pay more tomorrow”", ORANGE, 22).next_to(gap, LEFT, buff=0.2).shift(0.8 * UP)
            self.play(FadeIn(gf, shift=0.2 * RIGHT), run_time=0.6)
        with self.say("c5_09"):
            set_stage(5)
            self.play(FadeOut(VGroup(gap, gf)), run_time=0.4)
            segs.add(grow(50, 55, 1.5))
            self.cue("sell")
            sells = VGroup(*[T("SELL", 18, ORANGE, weight=BOLD).next_to(ch.c2p(52 + 2.5 * i, 92 - 6 * i), UR, buff=0.05) for i in (0, 1, 2)])
            self.play(LaggedStart(*[FadeIn(s, shift=0.15 * UP) for s in sells], lag_ratio=0.2), run_time=0.6)
            self.cue("headline")
            news = VGroup(RoundedRectangle(width=6.4, height=0.75, corner_radius=0.1).set_fill(RED_, 1).set_stroke(width=0),
                          T("BREAKING · Nova growth stalls", 26, WHITE_, weight=BOLD))
            news[1].move_to(news[0])
            news.move_to(ch.c2p(24, 70))
            self.sfx("hit", -6)
            self.play(FadeIn(news, shift=0.3 * DOWN), run_time=0.5)
            segs.add(grow(55, 58, 1.0, ORANGE))
            self.cue("fear")
            self.play(*[p.animate.set_color(ORANGE) for p in crowd[-30:]], run_time=0.8)
        with self.say("c5_10"):
            set_stage(6)
            self.play(FadeOut(VGroup(news, sells)), run_time=0.4)
            self.sfx("drop", -2)
            seg = ch.ax.plot(price_fn, x_range=[58, 70, 0.25], color=RED_, stroke_width=6)
            self.play(Create(seg), MoveAlongPath(price_dot, seg), self.camera.frame.animate.shift(0.15 * DOWN), run_time=1.2, rate_func=rush_into)
            self.add(price_dot)
            segs.add(seg)
            self.play(Wiggle(self.camera.frame, scale_value=1.0, rotation_angle=0.01), run_time=0.5)
            self.play(self.camera.frame.animate.shift(0.15 * UP), run_time=0.3)
            self.cue("last")
            last = crowd[-30:]
            self.play(last.animate.set_color(RED_).shift(0.15 * DOWN), run_time=0.8)
            lab = T("arrived last", 22, RED_).next_to(last, RIGHT, buff=0.2)
            self.play(FadeIn(lab), run_time=0.5)
        price_lab.clear_updaters()
        hud.clear_updaters()
        self.cur_stage = -1
        self.bub = VGroup(ch, ch_t, hud, price_dot, price_lab, crowd, segs, fv, fvl, lab)

    def history(self):
        with self.say("c5_11"):
            self.play(FadeOut(self.bub), run_time=0.7)
            pat = H("Nova isn't real. The pattern is.", 46, WHITE_).to_edge(UP, buff=0.5)
            self.play(FadeIn(pat, shift=0.2 * DOWN), run_time=0.7)
            cards = VGroup()
            # tulip
            c1 = Panel(3.9, 4.6, "1630s · Netherlands", GOLD)
            tl = VGroup(*[tulip(c) for c in ("#D4574A", GOLD, "#C77DBA")]).arrange(RIGHT, buff=0.15).scale(1.1).move_to(c1.box.get_center() + 0.5 * UP)
            t1 = T("Tulip mania", 30, WHITE_, weight=BOLD).next_to(tl, DOWN, buff=0.35)
            n1 = T("how extreme it was\nis still debated", 20, MUTED, line_spacing=0.8).next_to(t1, DOWN, buff=0.2)
            c1.add(tl, t1, n1)
            # south sea
            c2 = Panel(3.9, 4.6, "1720 · Britain", GOLD)
            ship = VGroup(Polygon([-0.8, 0, 0], [0.8, 0, 0], [0.55, -0.4, 0], [-0.55, -0.4, 0]).set_fill("#7A5A3A", 1).set_stroke(width=0),
                          Line([0, 0, 0], [0, 1.1, 0]).set_stroke(WHITE_, 3),
                          Polygon([0.05, 1.0, 0], [0.05, 0.15, 0], [0.7, 0.2, 0]).set_fill(WHITE_, 0.9).set_stroke(width=0),
                          Polygon([-0.05, 0.9, 0], [-0.05, 0.2, 0], [-0.55, 0.25, 0]).set_fill(WHITE_, 0.7).set_stroke(width=0))
            waves = VGroup(*[Arc(radius=0.18, start_angle=PI, angle=-PI).set_stroke("#6E9BD1", 3).shift(RIGHT * (i - 2) * 0.36 + DOWN * 0.5) for i in range(5)])
            ship.add(waves)
            ship.move_to(c2.box.get_center() + 0.55 * UP)
            t2 = T("South Sea Bubble", 30, WHITE_, weight=BOLD).next_to(ship, DOWN, buff=0.3)
            n2 = T("ruined many investors;\nNewton reportedly lost\na large sum", 20, MUTED, line_spacing=0.8).next_to(t2, DOWN, buff=0.2)
            c2.add(ship, t2, n2)
            # nasdaq
            c3 = Panel(3.9, 4.6, "2000 · United States", GOLD)
            yrs = [1995, 1996, 1997, 1998, 1999, 2000.2, 2000.9, 2001.7, 2002.8]
            vals = [1000, 1250, 1550, 2000, 4000, 5048, 2500, 1700, 1114]
            mini = Axes(x_range=[1995, 2003, 1], y_range=[0, 5500, 1000], x_length=3.2, y_length=1.7, tips=False,
                        axis_config=dict(color=GREY_, stroke_width=1.5, include_ticks=False))
            pts = [mini.c2p(x, y) for x, y in zip(yrs, vals)]
            nl = VMobject().set_points_as_corners(pts).set_stroke(GOLD, 3)
            mini_g = VGroup(mini, nl).move_to(c3.box.get_center() + 0.55 * UP)
            mini_off = mini.get_center().copy()
            t3 = T("Dot-com bubble", 30, WHITE_, weight=BOLD).next_to(mini_g, DOWN, buff=0.3)
            n3 = T("Nasdaq peaked March 2000,\nthen fell nearly 80%\nby October 2002", 20, MUTED, line_spacing=0.8).next_to(t3, DOWN, buff=0.2)
            c3.add(mini, t3, n3)
            cards = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.4).shift(0.55 * DOWN)
            nl.shift(mini.get_center() - mini_off)
            approx = T("approximate index levels", 14, GREY_).next_to(mini, DOWN, buff=0.02).align_to(mini, RIGHT)
            self.play_to("tulip", FadeIn(c1, shift=0.3 * UP), offset=0.0)
            self.play_to("South", FadeIn(c2, shift=0.3 * UP), offset=0.0)
            self.play_to("Nasdaq", FadeIn(c3, shift=0.3 * UP), FadeIn(approx), offset=0.0)
            self.play(Create(nl), run_time=1.8)
            self.cue("eighty")
            drop = Arrow(mini.c2p(2000.2, 5048), mini.c2p(2002.8, 1114), buff=0.05, color=RED_, stroke_width=4, max_tip_length_to_length_ratio=0.15)
            self.play(GrowArrow(drop), run_time=0.6)
        self.hist = VGroup(pat, cards, approx, nl, drop)

        with self.say("c5_12"):
            self.play(FadeOut(self.hist), run_time=0.6)
            q = T("Why do intelligent people keep getting caught?", 36, WHITE_, weight=BOLD).to_edge(UP, buff=0.7)
            self.play(FadeIn(q), run_time=0.6)
            self.cue("evidence")
            ev = H("It feels like evidence.", 56, GOLD).shift(0.6 * UP)
            self.play(FadeIn(ev, scale=1.05), run_time=0.7)
            self.cue("rising")
            days = VGroup()
            for i in range(7):
                d = VGroup(Arrow(DOWN * 0.3, UP * 0.3, buff=0, color=GOLD, stroke_width=5), T("✓", 26, GOLD_LIGHT, weight=BOLD)).arrange(DOWN, buff=0.1)
                days.add(d)
            days.arrange(RIGHT, buff=0.55).shift(1.6 * DOWN)
            self.play(LaggedStart(*[FadeIn(d, shift=0.2 * UP) for d in days], lag_ratio=0.15), run_time=1.6)
            lab = VGroup(T("believers: right", 26, GOLD), T("sceptics: wrong", 26, MUTED)).arrange(RIGHT, buff=1.2).next_to(days, DOWN, buff=0.4)
            self.play_to("believers", FadeIn(lab[0]), offset=0.2)
            self.play_to("sceptics", FadeIn(lab[1]), offset=0.2)
        self.ev = VGroup(q, ev, days, lab)

    def distortion(self):
        with self.say("c5_13"):
            self.play(FadeOut(self.ev), run_time=0.6)
            tk = VGroup(RoundedRectangle(width=3.2, height=1.6, corner_radius=0.12).set_fill(GOLD, 1).set_stroke(GOLD_DARK, 3),
                        T("LOTTERY", 30, DEEP, weight=BOLD), T("1 in 10,000,000", 20, DEEP))
            tk[1].move_to(tk[0]).shift(0.25 * UP)
            tk[2].next_to(tk[1], DOWN, buff=0.15)
            tk.move_to(LEFT * 4.0 + 0.8 * UP)
            self.play_to("chance", FadeIn(tk, shift=0.3 * UP), offset=0.0)
            real = Dot(RIGHT * 0.6 + 0.8 * UP, radius=0.04, color=WHITE_)
            rl = T("real odds", 22, MUTED).next_to(real, DOWN, buff=0.3)
            felt = Circle(1.5).set_fill(GOLD, 0.25).set_stroke(GOLD, 3).move_to(RIGHT * 4.0 + 0.8 * UP)
            fl = T("how it feels", 22, GOLD).next_to(felt, DOWN, buff=0.2)
            self.play(FadeIn(real), FadeIn(rl), run_time=0.5)
            self.play_to("bigger", GrowFromCenter(felt), FadeIn(fl), offset=0.2)
            self.cue("gambling")
            chips = VGroup(tag("Frequent trading", ORANGE), tag("Chasing tips", ORANGE), tag("Betting on yesterday's move", ORANGE)).arrange(RIGHT, buff=0.35).shift(2.4 * DOWN)
            for w, c in zip(["Frequent", "tips", "Betting"], chips):
                self.play_to(w, FadeIn(c, shift=0.2 * UP), offset=0.0)
        self.d1 = VGroup(tk, real, rl, felt, fl, chips)
        with self.say("c5_14"):
            self.play(FadeOut(self.d1), run_time=0.6)
            ttl = T("“Trading Is Hazardous to Your Wealth”", 34, WHITE_, font=SERIF, slant=ITALIC).to_edge(UP, buff=0.6)
            src = T("Barber & Odean (2000) · 66,465 U.S. households, 1991–1996", 20, MUTED).next_to(ttl, DOWN, buff=0.2)
            self.play(FadeIn(ttl), FadeIn(src), run_time=0.8)
            base = Line(LEFT * 3.5, RIGHT * 3.5).set_stroke(GREY_, 2).shift(2.4 * DOWN)
            s = 0.2
            b1 = bar(17.9 * s, 1.6, BLUE).move_to(base.get_center() + LEFT * 1.4, aligned_edge=DOWN).align_to(base, DOWN)
            b2 = bar(11.4 * s, 1.6, ORANGE).move_to(base.get_center() + RIGHT * 1.4, aligned_edge=DOWN).align_to(base, DOWN)
            v1 = T("17.9%", 32, WHITE_, weight=BOLD).next_to(b1, UP, buff=0.12)
            v2 = T("11.4%", 32, WHITE_, weight=BOLD).next_to(b2, UP, buff=0.12)
            l1 = T("Market", 24, MUTED).next_to(b1, DOWN, buff=0.15)
            l2 = T("Most active traders", 24, MUTED).next_to(b2, DOWN, buff=0.15)
            yl = T("annual net return", 20, GREY_).next_to(base, LEFT, buff=0.3).shift(UP * 1.5)
            self.play(Create(base), FadeIn(yl), run_time=0.5)
            self.play_to("most", GrowFromEdge(b1, DOWN), FadeIn(v1), FadeIn(l1), offset=0.0)
            self.play_to("lower", GrowFromEdge(b2, DOWN), FadeIn(v2), FadeIn(l2), offset=0.2)
            self.cue("emotion")
            em = T("more activity ≠ more skill", 28, GOLD, weight=SEMIBOLD).next_to(src, DOWN, buff=0.45)
            self.play(FadeIn(em, shift=0.2 * LEFT), run_time=0.6)
        self.d2 = VGroup(ttl, src, base, b1, b2, v1, v2, l1, l2, yl, em)
        with self.say("c5_15"):
            self.play(FadeOut(self.d2), run_time=0.6)
            path = Line(LEFT * 6 + 1.0 * DOWN, RIGHT * 6 + 0.4 * UP).set_stroke(GOLD, 6)
            pl = T("Steady plan", 26, GOLD, weight=SEMIBOLD).next_to(path.get_start(), UP, buff=0.25).shift(1.2 * RIGHT)
            self.play_to("steady", Create(path), FadeIn(pl), offset=0.3)
            _at = T("DOUBLE YOUR MONEY IN A MONTH!", 26, WHITE_, weight=BOLD)
            ad = VGroup(RoundedRectangle(width=_at.width + 0.8, height=1.3, corner_radius=0.2).set_fill(ORANGE, 1).set_stroke(GOLD_LIGHT, 3), _at)
            ad[1].move_to(ad[0])
            ad.move_to(RIGHT * 2.3 + 2.4 * UP)
            self.play_to("doubling", FadeIn(ad, scale=1.2), offset=-0.2)
            self.play(ad.animate.scale(1.05), rate_func=there_and_back, run_time=0.6)
            walker = Person(JORDAN_C, mood="big").scale(0.55).move_to(path.point_from_proportion(0.3) + UP * 0.6)
            self.play(FadeIn(walker), run_time=0.4)
            self.cue("abandon")
            self.play(walker.animate.move_to(ad.get_bottom() + DOWN * 0.7 + LEFT * 0.6), path.animate.set_opacity(0.35), run_time=1.6)
            self.cue("exciting")
            not_t = T("the plan still worked — it just stopped feeling exciting", 24, MUTED).to_edge(DOWN, buff=0.5)
            self.play(FadeIn(not_t), run_time=0.7)
        with self.say("c5_16"):
            self.clear_all(run_time=0.7)
            q = T("What actually builds wealth?", 44, WHITE_, weight=BOLD).shift(1.4 * UP)
            self.play(FadeIn(q, shift=0.2 * UP), run_time=0.8)
            self.cue("boring")
            hg = icon_hourglass().scale(1.2).shift(1.0 * DOWN)
            self.play(FadeIn(hg, scale=0.7), run_time=0.8)
            self.cue("powerful")
            hal = glow(hg, GOLD, 2.2, 14, 0.3)
            self.play(FadeIn(hal), Rotate(hg, PI), run_time=1.4)
