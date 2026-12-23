"""Chapter 8: NVIDIA Becomes an AI Powerhouse."""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *


class CH08_TITLE(DocScene):
    SHOW_CHROME = False

    def build(self):
        chapter_card(self, 8, "NVIDIA Becomes an AI Powerhouse")


def lab(name, x, y=1.3):
    b = VGroup(Rectangle(width=2.6, height=1.5, fill_color="#1B2026", fill_opacity=1, stroke_color="#4A535D", stroke_width=2),
               *[Rectangle(width=0.4, height=0.35, fill_color=BLUE_, fill_opacity=0.5, stroke_width=0).move_to([dx, 0.2, 0])
                 for dx in (-0.8, -0.27, 0.27, 0.8)],
               Rectangle(width=0.4, height=0.5, fill_color="#0C0E10", fill_opacity=1, stroke_width=0).move_to([0, -0.5, 0]))
    t = T(name, 14, GREY_L, BOLD).next_to(b, UP, buff=0.1)
    return VGroup(b, t).move_to([x, y, 0])


def ai_box(w=1.5, text="AI system"):
    b = RoundedRectangle(width=w, height=w * 0.62, corner_radius=0.08, fill_color="#C9A24B", fill_opacity=1,
                         stroke_color="#8C7430", stroke_width=2)
    grill = VGroup(*[Line(UP * w * 0.2, DOWN * w * 0.2).set_stroke("#6B5A22", 2) for _ in range(9)]).arrange(RIGHT, buff=w * 0.06
                                                                                                             ).move_to(b).shift(LEFT * w * 0.08)
    led = Dot(b.get_right() + LEFT * w * 0.12, radius=w * 0.035, color=GREEN)
    return VGroup(b, grill, led)


class CH08_SC01(DocScene):
    def build(self):
        labs = VGroup(lab("university lab", -4.6), lab("startup", 0), lab("big tech lab", 4.6))
        src = chip(1.3, "NVIDIA", GREEN, 8, 3, die=False, text_size=14).move_to([0, -2.2, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.3) for l in labs], lag_ratio=0.2), FadeIn(src, scale=0.7), run_time=1.3)
        ws = [wire([src.get_top(), [0, -0.9, 0], [l[0].get_center()[0], -0.9, 0], l[0].get_bottom()], GREEN, 2.5, 0.7) for l in labs]
        self.play(*[Create(w) for w in ws], run_time=0.8)
        self.add(*[Flow(w, 5, GREEN_L, 0.5, 0.06) for w in ws])
        tags = VGroup(*[tag("code: CUDA", GREEN, 12).next_to(l[0], DOWN, buff=-0.05).shift(RIGHT * 0.75 + DOWN * 0.3) for l in labs])
        yr = tag("AFTER 2012").move_to([-5.4, 3.0, 0])
        self.play(FadeIn(yr), LaggedStart(*[FadeIn(t, scale=0.6) for t in tags], lag_ratio=0.2), run_time=1.0)
        self.at(0.3)
        self.wipe()
        # moves fast: software, chips, systems
        steps = VGroup()
        items = [("Software for neural networks", "tuned libraries for deep learning", VGroup(panel(1.2, 0.9, 0.1, "#0E1114"),
                  *[Line([-0.4, 0.2 - 0.2 * i, 0], [0.1 + 0.15 * i, 0.2 - 0.2 * i, 0]).set_stroke(c, 4) for i, c in enumerate((GREEN_L, BLUE_, PURPLE_))])),
                 ("Chips designed for AI", "not only for games", chip(1.0, "AI", GREEN, 6, 5, text_size=14)),
                 ("Whole AI computers", "ready to plug in", ai_box(1.5))]
        for i, (a, b, ic) in enumerate(items):
            ic.move_to([-5.4, 1.9 - i * 1.45, 0])
            t = VGroup(T(a, 22, WHITE_, BOLD), T(b, 15, GREY_)).arrange(DOWN, buff=0.07, aligned_edge=LEFT).move_to([-4.3, 1.9 - i * 1.45, 0],
                                                                                                             aligned_edge=LEFT)
            steps.add(VGroup(ic, t))
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.3) for s in steps], lag_ratio=0.45), run_time=2.6)
        self.at(0.62)
        # 2016 delivery
        fl = floor_line(5.8, -3.0).shift(RIGHT * 4.0)
        ol = lab("OpenAI, San Francisco", 5.2, -1.95)
        j = jensen(0.85).stand([1.7, -3.0, 0])
        j.pose_arm(R_, 60).pose_arm(L_, 60)
        bx = ai_box(1.1).move_to(j.get_center() + UP * 0.15)
        dt = tag("2016").move_to([3.6, 2.7, 0])
        dl = label("an early AI supercomputer, delivered by hand", 16).next_to(dt, DOWN, buff=0.2)
        self.play(Create(fl), FadeIn(ol, shift=UP * 0.3), FadeIn(j), FadeIn(bx), FadeIn(dt), FadeIn(dl), run_time=0.9)
        rt = max(1.5, self.left() - 1.4)
        self.play(j.walking([2.0, 0, 0], rt), bx.animate.shift(RIGHT * 2.0), run_time=rt, rate_func=linear)
        self.play(bx.animate.move_to(ol[0].get_center()).scale(0.5), run_time=max(0.3, self.left() - 0.5))


def phone(s=1.0):
    return VGroup(RoundedRectangle(width=0.5, height=0.9, corner_radius=0.08, fill_color="#20262C", fill_opacity=1,
                                   stroke_color=GREY_, stroke_width=1.5),
                  RoundedRectangle(width=0.36, height=0.14, corner_radius=0.05, fill_color=BLUE_, fill_opacity=1, stroke_width=0
                                   ).shift(UP * 0.2)).scale(s)


class CH08_SC02(DocScene):
    def build(self):
        div = DashedLine([0, 3.1, 0], [0, -3.3, 0], dash_length=0.12).set_stroke(GREY_D, 2)
        lt = title_block("PART ONE", "Training", "the learning phase", align=ORIGIN, size=36).move_to([-3.6, 2.4, 0])
        rt_ = title_block("PART TWO", "Inference", "every time someone uses it", align=ORIGIN, size=36).move_to([3.6, 2.4, 0])
        # training
        data = VGroup(*[RoundedRectangle(width=0.3, height=0.2, corner_radius=0.04, fill_color=[BLUE_, TEAL_, PURPLE_, AMBER][i % 4],
                                         fill_opacity=1, stroke_width=0) for i in range(40)]).arrange_in_grid(8, 5, buff=0.05).move_to([-5.7, -0.5, 0])
        farm = VGroup(*[chip(0.5, "", GREEN, 4, i) for i in range(12)]).arrange_in_grid(3, 4, buff=0.12).move_to([-3.5, -0.5, 0])
        model = ico_solid(color=GREEN, size=0.55).place([-1.3, -0.5, 0])
        self.play(FadeIn(lt, shift=DOWN * 0.2), Create(div), run_time=0.7)
        self.play(FadeIn(data, shift=RIGHT * 0.3), LaggedStart(*[FadeIn(c, scale=0.5) for c in farm], lag_ratio=0.04), FadeIn(model),
                  run_time=1.1)
        model.spin(0.9, 0.3)
        f1 = Flow([[-5.2, -0.5, 0], [-4.4, -0.5, 0]], 3, AMBER, 0.9, 0.05)
        f2 = Flow([[-2.6, -0.5, 0], [-1.9, -0.5, 0]], 3, GREEN_L, 0.9, 0.05)
        self.add(f1, f2)
        wk = VGroup(*[VGroup(panel(0.5, 0.5, 0.06), T(f"w{i + 1}", 11, GREY_L, BOLD)) for i in range(5)]).arrange(RIGHT, buff=0.08
                                                                                                             ).move_to([-3.6, -2.3, 0])
        wl = label("thousands of chips, running for weeks", 14).next_to(wk, DOWN, buff=0.15)
        self.play(FadeIn(wk), FadeIn(wl), run_time=0.5)
        self.play(LaggedStart(*[w[0].animate.set_fill(GREEN_D).set_stroke(GREEN) for w in wk], lag_ratio=0.7),
                  LaggedStart(*[Indicate(c, color=GREEN_L, scale_factor=1.2) for c in farm], lag_ratio=0.1), run_time=3.2)
        self.at(0.5)
        # inference
        self.play(FadeIn(rt_, shift=DOWN * 0.2), run_time=0.6)
        m2 = ico_solid(color=GREEN, size=0.55).place([3.6, -0.3, 0])
        phones = VGroup(*[phone().move_to([1.1, 0.9 - i * 1.2, 0]) for i in range(3)])
        outs = VGroup(*[RoundedRectangle(width=1.0, height=0.36, corner_radius=0.15, fill_color="#16240A", fill_opacity=1,
                                         stroke_color=GREEN, stroke_width=1.5).move_to([6.0, 0.9 - i * 1.2, 0]) for i in range(3)])
        self.play(FadeIn(m2), LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in phones], lag_ratio=0.15), run_time=0.8)
        m2.spin(0.9, 0.3)
        ins = [Flow([p.get_right(), [3.0, -0.3, 0]], 3, BLUE_, 1.0, 0.05) for p in phones]
        ous = [Flow([[4.2, -0.3, 0], o.get_left()], 3, GREEN_L, 1.0, 0.05) for o in outs]
        self.add(*ins)
        self.play(LaggedStart(*[FadeIn(o, shift=RIGHT * 0.2) for o in outs], lag_ratio=0.2), run_time=0.8)
        self.add(*ous)
        cnt = VGroup(T("0", 30, WHITE_, BOLD))
        anchor = np.array([3.6, -2.25, 0])
        cnt.move_to(anchor)
        cl = label("small requests, billions of them", 14).move_to([3.6, -2.8, 0])
        self.play(FadeIn(cl), count_to(cnt, lambda v: f"{v:,.0f}", 0, 4.2e9, 30, WHITE_, max(1.5, self.left() - 0.6), anchor=anchor,
                                       rate_func=rate_functions.ease_in_quad))


class CH08_SC03(DocScene):
    def build(self):
        # one chip grows into a data center
        c = gpu_card(2.4, "GPU").move_to(ORIGIN)
        self.play(FadeIn(c, scale=0.8), run_time=0.7)
        rk = server_rack(1.6, 8).move_to(ORIGIN)
        self.play(c.animate.scale(0.3).move_to(rk.get_top() + DOWN * 0.35).set_opacity(0), FadeIn(rk, scale=0.7), run_time=1.0)
        self.remove(c)
        blink(rk.leds, 4)
        dc = datacenter(5, 9).scale(0.9).move_to([0, -0.1, 0])
        self.play(rk.animate.scale(0.35).move_to(dc[22].get_center()).set_opacity(0),
                  LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in dc], lag_ratio=0.02), run_time=1.8)
        self.remove(rk)
        for i, r in enumerate(dc):
            blink(r.leds, 4, i)
        t1 = headline("The product is the whole data center", 32).move_to([0, 3.0, 0])
        self.play(FadeIn(t1, shift=DOWN * 0.2), run_time=0.6)
        self.at(0.3)
        # links matter
        tops = [r.top.get_center() for r in dc]
        rng = np.random.default_rng(3)
        links = VGroup()
        for _ in range(26):
            a, b = rng.choice(len(tops), 2, replace=False)
            links.add(ArcBetweenPoints(tops[a], tops[b], angle=-0.5).set_stroke(BLUE_, 1.8, opacity=0.7))
        self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.04), run_time=1.8)
        t2 = label("thousands of GPUs must behave like one machine", 17, BLUE_).move_to([0, -3.2, 0])
        self.play(FadeIn(t2), LaggedStart(*[ShowPassingFlash(l.copy().set_stroke(WHITE_, 3), time_width=0.5) for l in links], lag_ratio=0.03),
                  run_time=1.6)
        self.at(0.58)
        self.wipe()
        # Mellanox
        card = VGroup(panel(5.6, 3.0, 0.2, "#12202E", BLUE_, 2.5),
                      T("Mellanox", 44, WHITE_, BOLD, font=FONT_DISPLAY).shift(UP * 0.75),
                      T("high-speed networking", 18, GREY_L).shift(UP * 0.1),
                      tag("roughly $7 billion", GOLD_, 15).shift(DOWN * 0.55 + LEFT * 1.2),
                      tag("closed April 2020", BLUE_, 15, WHITE_).shift(DOWN * 0.55 + RIGHT * 1.3)).move_to([-3.3, 0.6, 0])
        self.play(FadeIn(card, scale=0.9), run_time=0.8)
        trio = VGroup()
        for i, (n, ic) in enumerate((("the processors", chip(0.8, "", GREEN, 6, 2)),
                                     ("the links between them", VGroup(Dot(LEFT * 0.4, radius=0.1, color=BLUE_), Dot(RIGHT * 0.4, radius=0.1, color=BLUE_),
                                                                       Line(LEFT * 0.4, RIGHT * 0.4).set_stroke(BLUE_, 4))),
                                     ("the systems they sit in", server_rack(0.6, 3)))):
            ic.move_to([2.2, 1.7 - i * 1.3, 0])
            trio.add(VGroup(ic, T(n, 20, WHITE_, BOLD).move_to([3.1, 1.7 - i * 1.3, 0], aligned_edge=LEFT)))
        self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.3) for t in trio], lag_ratio=0.5), run_time=2.2)
        now = label("NVIDIA now sold all three", 17, GREEN_L).move_to([3.9, -2.6, 0])
        self.play(FadeIn(now), run_time=max(0.4, self.left() - 0.5))


class CH08_SC04(DocScene):
    def build(self):
        names = [("Chips", "GPUs and other processors", GREEN_D), ("Systems", "complete AI computers", GREEN),
                 ("Networking", "the links between machines", TEAL_), ("Software", "CUDA and hundreds of libraries", BLUE_),
                 ("Developers", "millions who already know it", PURPLE_)]
        layers = VGroup()
        for i, (a, b, col) in enumerate(names):
            r = RoundedRectangle(width=6.6 - i * 0.5, height=0.82, corner_radius=0.12, fill_color=col, fill_opacity=0.92, stroke_width=0
                                 ).move_to([-3.0, -2.3 + i * 0.98, 0])
            layers.add(VGroup(r, T(a, 22, WHITE_, BOLD).move_to(r.get_center() + UP * 0.13), T(b, 12, WHITE_).move_to(r.get_center() + DOWN * 0.2)))
        head = headline("A full stack", 34).move_to([-3.0, 3.0, 0])
        self.play(FadeIn(head), run_time=0.4)
        for i, l in enumerate(layers):
            self.at(0.05 + 0.085 * i)
            self.play(FadeIn(l, shift=DOWN * 0.5), run_time=0.7)
        self.at(0.5)
        # accelerated computing
        k = kicker("ACCELERATED COMPUTING").move_to([3.6, 2.9, 0])
        cpu = chip(1.3, "CPU", BLUE_, 8, 2).move_to([2.0, 1.2, 0])
        gpu = chip(1.7, "GPU", GREEN, 9, 3).move_to([5.0, -1.2, 0])
        work = VGroup(*[task_box(0.2) for _ in range(30)]).arrange_in_grid(5, 6, buff=0.05).move_to([2.0, -0.4, 0])
        wl = label("the heavy work", 14).next_to(work, DOWN, buff=0.12)
        self.play(FadeIn(k), FadeIn(cpu, scale=0.8), FadeIn(work), FadeIn(wl), run_time=0.8)
        self.play(Wiggle(cpu, scale_value=1.08), run_time=0.8)
        self.play(FadeIn(gpu, scale=0.7), run_time=0.5)
        self.play(LaggedStart(*[w.animate.move_to(gpu.get_center() + [((i % 6) - 2.5) * 0.14, ((i // 6) - 2) * 0.14, 0]).set_opacity(0.0)
                                for i, w in enumerate(work)], lag_ratio=0.04), FadeOut(wl), run_time=2.2)
        gl = glow(gpu[1], GREEN, 5, 30, 0.07)
        msg = VGroup(T("hand the heavy work", 18, WHITE_, BOLD), T("to specialized hardware", 18, GREEN, BOLD)).arrange(DOWN, buff=0.08
                                                                                                                 ).move_to([2.6, -2.7, 0])
        self.play(FadeIn(gl), FadeIn(msg, shift=UP * 0.2), run_time=0.7)
        self.play(gl.animate.scale(1.1), rate_func=there_and_back, run_time=max(0.4, self.left() - 0.5))


class CH08_SC04B(DocScene):
    def build(self):
        head = at_left(title_block("MODEL SIZE", "Adjustable settings, called parameters", size=30), 2.7)
        base = Line([-5.8, -2.3, 0], [5.8, -2.3, 0]).set_stroke(GREY_D, 2)
        a = Circle(radius=0.12, fill_color=GREEN, fill_opacity=1, stroke_width=0).move_to([-4.6, -2.1, 0])
        al = VGroup(T("AlexNet, 2012", 17, WHITE_, BOLD), T("about 60 million", 15, GREEN_L)).arrange(DOWN, buff=0.06).next_to(a, UP, buff=0.3)
        self.play(FadeIn(head), Create(base), GrowFromCenter(a), FadeIn(al), run_time=1.0)
        self.at(0.22)
        mids = VGroup(Circle(radius=0.45, fill_color=TEAL_, fill_opacity=0.9, stroke_width=0).move_to([-2.2, -1.8, 0]),
                      Circle(radius=0.95, fill_color=BLUE_, fill_opacity=0.9, stroke_width=0).move_to([0.2, -1.3, 0]))
        big = Circle(radius=2.2, fill_color=PURPLE_, fill_opacity=0.85, stroke_color=WHITE_, stroke_width=1.5).move_to([4.0, -0.1, 0])
        bl = VGroup(T("largest language models", 17, WHITE_, BOLD), T("hundreds of billions", 20, WHITE_, BOLD),
                    T("within a decade", 13, GREY_L)).arrange(DOWN, buff=0.08).move_to(big)
        self.play(LaggedStart(GrowFromCenter(mids[0]), GrowFromCenter(mids[1]), GrowFromCenter(big), lag_ratio=0.6), run_time=2.6)
        self.play(FadeIn(bl), run_time=0.5)
        nt = label("circles are illustrative, not to scale: the real gap is thousands of times", 13, GREY_D).move_to([0, -3.1, 0])
        self.play(FadeIn(nt), run_time=0.4)
        self.at(0.56)
        self.wipe()
        # models and machines grow together
        needs = VGroup()
        for i, (n, c) in enumerate((("more memory", AMBER), ("more chips", GREEN), ("faster links", BLUE_))):
            bg = Rectangle(width=4.6, height=0.36, fill_color=PANEL_L, fill_opacity=1, stroke_width=0)
            fg = Rectangle(width=0.6, height=0.36, fill_color=c, fill_opacity=1, stroke_width=0).align_to(bg, LEFT)
            needs.add(VGroup(T(n, 18, WHITE_, BOLD), VGroup(bg, fg)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([-3.4, 1.5 - i * 1.3, 0]))
        m = ico_solid(color=PURPLE_, size=0.5, dark="#1B1430").place([3.6, 0.7, 0])
        gens = VGroup(*[chip(0.6 + 0.22 * i, "", GREEN, 5 + i, i) for i in range(4)]).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to([3.6, -1.9, 0])
        gl_ = label("each hardware generation, built for the next models", 14).next_to(gens, DOWN, buff=0.2)
        self.play(FadeIn(needs), FadeIn(m), run_time=0.7)
        m.spin(0.8, 0.3)
        self.play(*[n[1][1].animate.stretch_to_fit_width(4.6, about_edge=LEFT) for n in needs],
                  LaggedStart(*[FadeIn(g, shift=UP * 0.3) for g in gens], lag_ratio=0.4), FadeIn(gl_), run_time=max(2.0, self.left() - 1.2))
        tg = tag("growing up together", GREEN, 15).move_to([3.6, 2.6, 0])
        self.play(FadeIn(tg, scale=0.8), run_time=max(0.3, self.left() - 0.5))


class CH08_SC05(DocScene):
    def build(self):
        chat = VGroup(panel(4.6, 3.0, 0.2, "#10151A"),
                      RoundedRectangle(width=2.6, height=0.5, corner_radius=0.2, fill_color=PANEL_L, fill_opacity=1, stroke_width=0).shift(UP * 0.8 + RIGHT * 0.7),
                      RoundedRectangle(width=3.4, height=1.2, corner_radius=0.2, fill_color="#16240A", fill_opacity=1, stroke_color=GREEN,
                                       stroke_width=1.5).shift(DOWN * 0.4 + LEFT * 0.35)).move_to([-3.6, 0.6, 0])
        lines = VGroup(*[Line(chat[2].get_left() + RIGHT * 0.25 + UP * (0.3 - 0.3 * i), chat[2].get_left() + RIGHT * (3.0 - 0.6 * (i == 2)) + UP * (0.3 - 0.3 * i)
                              ).set_stroke(GREEN_L, 3) for i in range(3)])
        dt = tag("LATE 2022").next_to(chat, UP, buff=0.25)
        cl = label("ChatGPT puts generative AI in front of the public", 15).next_to(chat, DOWN, buff=0.2)
        self.play(FadeIn(chat, scale=0.9), FadeIn(dt), run_time=0.7)
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.5), FadeIn(cl), run_time=1.4)
        cos = VGroup(*[VGroup(panel(1.7, 0.7, 0.12), T(f"tech giant {i + 1}", 12, GREY_L, BOLD)) for i in range(5)]).arrange(DOWN, buff=0.14
                                                                                                                        ).move_to([2.2, 0.5, 0])
        src = chip(1.5, "NVIDIA", GREEN, 8, 3, die=False, text_size=15).move_to([5.4, 0.5, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in cos], lag_ratio=0.1), FadeIn(src, scale=0.7), run_time=1.0)
        fl = [Flow([c.get_right(), src.get_left()], 4, AMBER, 0.9, 0.05) for c in cos]
        self.add(*fl)
        need = label("orders for computing power", 14, AMBER).next_to(src, DOWN, buff=0.25)
        self.play(FadeIn(need), run_time=0.4)
        self.at(0.34)
        self.wipe()
        # revenue
        ht = at_left(title_block("NVIDIA ANNUAL REVENUE", "Fiscal years ending in January", size=28), 2.8)
        bc = BarChart([27.0, 60.9, 130.5, 215.9], ["FY2023", "FY2024", "FY2025", "FY2026"], 7.4, 4.0, [GREY_, GREEN_D, GREEN, GREEN_L],
                      245, "${:.1f}B", 0.5, 18).move_to([-1.6, -0.8, 0])
        self.play(FadeIn(ht), FadeIn(bc.base), bc.grow(0), run_time=1.0)
        for i in (1, 2):
            self.play(bc.grow(i), run_time=0.7)
        self.at(0.64)
        self.play(bc.grow(3), run_time=1.0)
        self.at(0.76)
        b = bc.bars[3]
        frac = 193.7 / 215.9
        dcb = RoundedRectangle(width=b.width, height=b.height * frac, corner_radius=0.06, fill_color=BLUE_, fill_opacity=1, stroke_width=0
                               ).align_to(b, DOWN).align_to(b, LEFT)
        dl = VGroup(T("$193.7B", 26, BLUE_, BOLD), T("from data centers", 16, WHITE_, BOLD)).arrange(DOWN, buff=0.06).move_to([5.0, 0.0, 0])
        ln = Line(dcb.get_right() + RIGHT * 0.05, dl.get_left() + LEFT * 0.15).set_stroke(BLUE_, 2)
        self.play(GrowFromEdge(dcb, DOWN), FadeIn(dl), Create(ln), run_time=1.0)
        fin = tag("an infrastructure company", GREEN, 15).move_to([5.0, -1.3, 0])
        self.play(FadeIn(fin, scale=0.8), run_time=max(0.4, self.left() - 0.5))


class CH08_SC06(DocScene):
    def build(self):
        ms = [("$1T", "May 2023"), ("$2T", "March 2024"), ("$3T", "June 2024"), ("$4T", "July 2025"), ("$5T", "Oct 29, 2025")]
        steps = VGroup()
        for i, (v, d) in enumerate(ms):
            h = 0.8 * (i + 1)
            r = RoundedRectangle(width=1.7, height=h, corner_radius=0.08, fill_color=interpolate_color(ManimColor(GREEN_D), ManimColor(GREEN_L), i / 4),
                                 fill_opacity=1, stroke_width=0).move_to([-5.0 + i * 1.95, -2.6 + h / 2, 0])
            t = T(v, 34, WHITE_, BOLD, font=FONT_DISPLAY).next_to(r, UP, buff=0.12)
            dd = T(d, 13, GREY_L).move_to([r.get_center()[0], -2.9, 0])
            steps.add(VGroup(r, t, dd))
        head = at_left(title_block("MARKET VALUE", "The trillion dollar staircase", size=30), 2.8)
        self.play(FadeIn(head), run_time=0.5)
        for i, s in enumerate(steps):
            self.at(0.06 + 0.115 * i)
            self.play(GrowFromEdge(s[0], DOWN), FadeIn(s[1], shift=UP * 0.2), FadeIn(s[2]), run_time=0.8)
        self.at(0.68)
        cert = VGroup(panel(2.6, 1.3, 0.1, "#F3E9C6", GOLD_, 3), T("$5,000,000", 22, "#3A2F12", BOLD).shift(UP * 0.15),
                      T("the 1996 rescue", 12, "#6B5A22", BOLD).shift(DOWN * 0.3)).move_to([5.0, 2.0, 0]).rotate(0.08)
        self.play(FadeIn(cert, shift=DOWN * 0.4), run_time=0.7)
        ar = CurvedArrow(cert.get_bottom() + DOWN * 0.1, steps[4][1].get_right() + RIGHT * 0.15, angle=-0.7, color=GOLD_, stroke_width=3)
        self.play(Create(ar), Flash(steps[4][1], color=GREEN_L, flash_radius=0.9), run_time=max(0.5, self.left() - 0.5))
