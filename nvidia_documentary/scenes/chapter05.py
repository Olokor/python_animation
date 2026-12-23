"""Chapter 5: CUDA, the bet that changed everything."""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *

MONO = "DejaVu Sans Mono"


class CH05_TITLE(DocScene):
    SHOW_CHROME = False

    def build(self):
        chapter_card(self, 5, "CUDA: The Bet That Changed Everything")


def magnifier(s=1.0):
    return VGroup(Circle(radius=0.3, stroke_color=WHITE_, stroke_width=5, fill_color=BLUE_, fill_opacity=0.15),
                  Line([0.21, -0.21, 0], [0.5, -0.5, 0]).set_stroke(WHITE_, 7)).scale(s)


class CH05_SC01(DocScene):
    def build(self):
        # the gaming PC
        case = RoundedRectangle(width=3.0, height=4.6, corner_radius=0.12, fill_color="#14181C", fill_opacity=1,
                                stroke_color="#4A535D", stroke_width=2.5).move_to([-4.2, -0.2, 0])
        glass = RoundedRectangle(width=2.5, height=3.9, corner_radius=0.08, fill_color="#0C1014", fill_opacity=1,
                                 stroke_color="#2F363D", stroke_width=1.5).move_to(case)
        mb = traces(12, 2.2, 3.4, 3, GREY_, 0.25).move_to(case)
        card = gpu_card(2.3, "GeForce").move_to(case.get_center() + DOWN * 0.5)
        cpu = chip(0.7, "CPU", BLUE_, 6, 2, text_size=11).move_to(case.get_center() + UP * 1.1)
        gl = glow(card[3], GREEN, 5, 30, 0.07)
        price = VGroup(panel(2.3, 0.9, 0.12, GOLD_, "#8C7430"), T("a few hundred", 17, "#3A2F12", BOLD).shift(UP * 0.16),
                       T("dollars", 17, "#3A2F12", BOLD).shift(DOWN * 0.16)).move_to([-1.2, 1.9, 0]).rotate(-0.1)
        yr = tag("EARLY 2000s").move_to([-4.2, 2.9, 0])
        self.play(FadeIn(yr), FadeIn(VGroup(case, glass, mb, cpu), shift=UP * 0.3), run_time=0.9)
        self.play(FadeIn(gl), FadeIn(card, shift=RIGHT * 0.3), run_time=0.7)
        spin(card.fans[0]); spin(card.fans[1], 5)
        self.play(FadeIn(price, scale=0.7), run_time=0.5)
        par = VGroup(*[Line(LEFT * 0.5, RIGHT * 0.5).set_stroke(GREEN_L, 3) for _ in range(7)]).arrange(DOWN, buff=0.1
                                                                                                      ).next_to(card, RIGHT, buff=0.5)
        pl = label("massively parallel arithmetic", 15, GREEN_L).next_to(par, DOWN, buff=0.15)
        self.play(LaggedStart(*[Create(l) for l in par], lag_ratio=0.08), FadeIn(pl), run_time=0.9)
        self.at(0.24)
        # scientists notice, and hack it
        rs = researcher(0, 0.8).stand([2.2, -3.2, 0]).look(-1)
        rs.pose_arm(L_, 80)
        mg = magnifier(0.9).move_to(rs.arm_l[1].get_center() + UP * 0.25 + LEFT * 0.2)
        self.play(FadeOut(price), FadeOut(pl), FadeOut(par), FadeIn(rs, shift=LEFT * 0.4), FadeIn(mg), run_time=0.8)
        self.play(mg.animate.shift(LEFT * 0.4), rate_func=there_and_back, run_time=0.9)
        eq = VGroup(panel(1.9, 0.8, 0.12, "#12202E", BLUE_), T("F = m·a", 20, WHITE_, BOLD, font=MONO)).move_to([0.6, 2.5, 0])
        pic = VGroup(panel(1.9, 0.8, 0.12, "#2A1B3A", PURPLE_),
                     pixel_grid(3, 8, 0.2, lambda r, c: [PURPLE_, BLUE_, AMBER, TEAL_][(r * 3 + c) % 4], gap=0.9)
                     ).move_to([3.6, 2.5, 0])
        a1 = arrow(eq.get_right() + RIGHT * 0.05, pic.get_left() + LEFT * 0.05, GREY_)
        d1 = label("disguise the math as a picture", 15).next_to(VGroup(eq, pic), UP, buff=0.15)
        self.play(FadeIn(eq, shift=DOWN * 0.2), run_time=0.5)
        self.play(GrowArrow(a1), FadeIn(pic, shift=LEFT * 0.3), FadeIn(d1), run_time=0.8)
        loop = CurvedArrow(pic.get_bottom() + DOWN * 0.05, card.get_right() + RIGHT * 0.5 + UP * 0.4, angle=-0.6, color=PURPLE_,
                           stroke_width=3)
        self.play(Create(loop), run_time=0.9)
        pain = tag("it worked. it was painful.", AMBER).move_to([4.6, 0.9, 0])
        self.play(FadeIn(pain, scale=0.8), rs.raise_arm(R_, 40), run_time=0.6)
        rs.mood("worried")
        self.at(0.6)
        self.wipe()
        # Ian Buck
        fl = floor_line(FW, -2.9)
        uni = VGroup(Rectangle(width=3.2, height=1.6, fill_color="#3A2A24", fill_opacity=1, stroke_color="#6B5A4B", stroke_width=2),
                     Polygon([-1.8, 0.8, 0], [1.8, 0.8, 0], [0, 1.6, 0], fill_color="#8C2F2B", fill_opacity=1, stroke_width=0),
                     *[Rectangle(width=0.16, height=1.3, fill_color="#D8CFC0", fill_opacity=1, stroke_width=0).move_to([x, -0.1, 0])
                       for x in (-1.1, -0.4, 0.4, 1.1)]).move_to([-4.4, -2.1, 0])
        ul = T("Stanford", 18, WHITE_, BOLD).next_to(uni, UP, buff=0.15)
        hq = VGroup(Rectangle(width=3.4, height=2.2, fill_color="#1B2026", fill_opacity=1, stroke_color="#4A535D", stroke_width=2),
                    *[Rectangle(width=0.5, height=0.4, fill_color=GREEN, fill_opacity=0.5, stroke_width=0).move_to([x, y, 0])
                      for x in (-1.1, -0.35, 0.4, 1.15) for y in (0.55, -0.1)],
                    Rectangle(width=0.5, height=0.7, fill_color="#0C0E10", fill_opacity=1, stroke_width=0).move_to([0, -0.75, 0])
                    ).move_to([4.4, -1.8, 0])
        hl = T("NVIDIA", 18, GREEN, BOLD).next_to(hq, UP, buff=0.15)
        ib = scientist(0, 0.8).stand([-2.2, -2.9, 0])
        nm = VGroup(T("Ian Buck", 17, WHITE_, BOLD), T("graduate student", 13, GREY_)).arrange(DOWN, buff=0.04).next_to(ib, UP, buff=0.12)
        book = VGroup(panel(1.6, 0.9, 0.1, "#12202E", BLUE_), T("a better way", 13, GREY_L).shift(DOWN * 0.2),
                      code_bits().shift(UP * 0.12)).move_to([0, 1.6, 0])
        self.play(Create(fl), FadeIn(uni, shift=UP * 0.3), FadeIn(ul), FadeIn(ib), FadeIn(nm), run_time=0.9)
        self.play(FadeIn(book, shift=DOWN * 0.3), ib.raise_arm(R_, 120), run_time=0.7)
        self.play(FadeIn(hq, shift=UP * 0.3), FadeIn(hl), ib.raise_arm(R_, -120), run_time=0.8)
        grp = VGroup(ib, nm)
        rt = max(1.5, self.left() - 1.6)
        self.play(ib.walking([4.4, 0, 0], rt), nm.animate.shift(RIGHT * 4.4), book.animate.shift(RIGHT * 2.6),
                  run_time=rt, rate_func=linear)
        hired = tag("hired").next_to(nm, UP, buff=0.12)
        self.play(FadeIn(hired, scale=0.7), ib.hop(0.1), run_time=max(0.4, self.left() - 0.5))


def code_bits(n=3, w=1.1):
    return VGroup(*[Line(ORIGIN, RIGHT * w * k).set_stroke(c, 3) for k, c in zip((1.0, 0.7, 0.85), (GREEN_L, BLUE_, AMBER))][:n]
                  ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)


def knot(seed=0, s=1.0):
    rng = np.random.default_rng(seed)
    pts = [np.array([rng.uniform(-0.6, 0.6), rng.uniform(-0.45, 0.45), 0]) for _ in range(9)]
    return VMobject().set_points_smoothly(pts).set_stroke(AMBER, 4).scale(s)


class CH05_SC02(DocScene):
    def build(self):
        head = at_left(title_block("C P U", "A small team of specialists", size=38), 2.6)
        fl = floor_line(FW, -1.2)
        team = VGroup()
        xs = [-4.8, -1.6, 1.6, 4.8]
        mk = [lambda s: researcher(1, s), lambda s: scientist(1, s), lambda s: engineer(2, s), lambda s: investor(2, s)]
        desks = VGroup()
        for i, x in enumerate(xs):
            p = mk[i](0.8).stand([x, -1.2, 0])
            d = desk(2.0).move_to([x, -1.55, 0])
            team.add(p); desks.add(d)
        self.play(FadeIn(head, shift=RIGHT * 0.3), LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in team], lag_ratio=0.15),
                  FadeIn(desks), run_time=1.3)
        core = VGroup(*[tag(f"core {i + 1}", BLUE_, 13) for i in range(4)])
        for c, d in zip(core, desks):
            c.next_to(d, DOWN, buff=0.12)
        self.play(FadeIn(core), run_time=0.4)
        # a hard tangled problem
        k = knot(3, 1.0).move_to([-4.8, 2.0 - 0.9, 0])
        k.move_to([-4.8, 1.55, 0])
        kl = label("one hard, tangled problem", 15).next_to(k, UP, buff=0.1)
        self.play(Create(k), FadeIn(kl), run_time=0.9)
        straight = Line([-5.4, 1.55, 0], [-4.2, 1.55, 0]).set_stroke(GREEN, 5)
        self.play(team[0].talking(1.0, 30, both=True), Transform(k, straight), run_time=1.2)
        ck = tag("solved", GREEN, 13).next_to(k, RIGHT, buff=0.15)
        self.play(FadeIn(ck, scale=0.7), FadeOut(kl), run_time=0.4)
        self.at(0.45)
        # a million simple tasks
        self.play(FadeOut(k), FadeOut(ck), run_time=0.3)
        self.play(FadeOut(head), run_time=0.3)
        pile = VGroup(*[task_box(0.13) for _ in range(160)]).arrange_in_grid(8, 20, buff=0.05).move_to([0.6, 2.4, 0])
        pl = VGroup(T("a million small,", 20, WHITE_, BOLD), T("simple tasks", 20, WHITE_, BOLD)).arrange(
            DOWN, buff=0.08, aligned_edge=LEFT).move_to([-4.6, 2.4, 0])
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in pile], lag_ratio=0.004), FadeIn(pl), run_time=1.2)
        done = VGroup(T("0", 30, WHITE_, BOLD))
        anchor = np.array([5.4, 2.6, 0])
        done.move_to(anchor)
        dl = label("done", 14).move_to([5.4, 2.15, 0])
        self.add(done, dl)
        n = 0
        rounds = 5
        per = max(0.5, (self.left() - 1.6) / rounds)
        for r in range(rounds):
            batch = [pile[r * 4 + i] for i in range(4)]
            self.play(*[b.animate.move_to(team[i].get_top() + UP * 0.25) for i, b in enumerate(batch)], run_time=per * 0.5)
            n += 4
            new = VGroup(T(str(n), 30, WHITE_, BOLD)).move_to(anchor)
            self.play(*[b.animate.scale(0.1).set_opacity(0) for b in batch], Transform(done, new),
                      *[p.nod(per * 0.5) for p in team], run_time=per * 0.5)
        slow = tag("still, more or less, one at a time", AMBER, 15).move_to([0, -3.4, 0])
        self.play(FadeIn(slow, scale=0.8), run_time=max(0.3, self.left() - 0.5))


class CH05_SC03(DocScene):
    def build(self):
        head = at_left(title_block("G P U", "A factory floor of thousands", size=38), 2.6)
        rows, cols = 9, 26
        floor = worker_grid(rows, cols, 0.62, 0.46).move_to([0, -1.1, 0])
        self.play(FadeIn(head, shift=RIGHT * 0.3), LaggedStart(*[FadeIn(w, scale=0.5) for w in floor], lag_ratio=0.004),
                  run_time=2.2)
        nl = label("each worker only does simple sums", 17).move_to([4.2, 2.6, 0])
        self.play(FadeIn(nl), run_time=0.5)
        self.at(0.26)
        # a million tasks vanish
        tasks = VGroup(*[task_box(0.16).move_to(w.get_center() + UP * 4.6) for w in floor])
        self.play(FadeOut(nl), run_time=0.3)
        self.add(tasks)
        self.play(*[t.animate.move_to(w.get_center() + UP * 0.26) for t, w in zip(tasks, floor)], run_time=1.2,
                  rate_func=rate_functions.ease_in_quad)
        self.play(*[t.animate.scale(0.1).set_opacity(0) for t in tasks], *[w[0].animate.set_fill(GREEN_L) for w in floor],
                  run_time=0.5)
        self.remove(tasks)
        cnt = VGroup(T("all at once", 40, GREEN, BOLD)).move_to([3.4, 2.6, 0])
        self.play(FadeIn(cnt, scale=1.3), *[w[0].animate.set_fill(GREEN) for w in floor], run_time=0.6)
        for _ in range(2):
            tasks = VGroup(*[task_box(0.16).move_to(w.get_center() + UP * 4.6) for w in floor])
            self.add(tasks)
            self.play(*[t.animate.move_to(w.get_center() + UP * 0.26) for t, w in zip(tasks, floor)], run_time=0.7,
                      rate_func=rate_functions.ease_in_quad)
            self.play(*[t.animate.scale(0.1).set_opacity(0) for t in tasks], run_time=0.35)
            self.remove(tasks)
        self.at(0.68)
        # the catch
        self.play(floor.animate.scale(0.55).move_to([0, -2.6, 0]).fade(0.5), FadeOut(cnt), FadeOut(head), run_time=0.8)
        catch = kicker("THE CATCH").move_to([0, 3.0, 0])
        big = RoundedRectangle(width=1.6, height=1.6, corner_radius=0.12, fill_color=AMBER, fill_opacity=1, stroke_width=0
                               ).move_to([-3.4, 1.0, 0])
        small = VGroup(*[task_box(0.34) for _ in range(16)]).arrange_in_grid(4, 4, buff=0.08).move_to([-3.4, 1.0, 0])
        okl = VGroup(T("splits into independent pieces", 17, WHITE_, BOLD), tag("works", GREEN, 13)).arrange(DOWN, buff=0.12
                                                                                                         ).move_to([-3.4, -0.5, 0])
        chain = VGroup(*[RoundedRectangle(width=0.5, height=0.3, corner_radius=0.15, stroke_color=RED_, stroke_width=5)
                         for _ in range(5)]).arrange(RIGHT, buff=-0.12).move_to([3.4, 1.0, 0])
        nol = VGroup(T("each step waits for the last", 17, WHITE_, BOLD), tag("no help", RED_, 13, WHITE_)).arrange(
            DOWN, buff=0.12).move_to([3.4, -0.5, 0])
        self.play(FadeIn(catch), FadeIn(big, scale=0.8), run_time=0.6)
        self.play(FadeOut(big), LaggedStart(*[FadeIn(s, scale=1.3) for s in small], lag_ratio=0.03), run_time=0.7)
        self.play(small.animate.arrange_in_grid(4, 4, buff=0.2).move_to([-3.4, 1.0, 0]), FadeIn(okl), run_time=0.7)
        self.play(LaggedStart(*[Create(c) for c in chain], lag_ratio=0.2), FadeIn(nol), run_time=1.0)
        self.play(Wiggle(chain, scale_value=1.05), run_time=max(0.4, self.left() - 0.5))


def sci_icon(kind):
    if kind == "weather":
        return VGroup(cloud(1.3, "#5B6B7A"), *[Line(UP * 0.12, DOWN * 0.12).set_stroke(BLUE_, 3).rotate(0.3).move_to(
            [x, -0.55, 0]) for x in (-0.3, 0, 0.3)])
    if kind == "drug":
        pts = [np.array([np.cos(a), np.sin(a), 0]) * 0.42 for a in np.arange(0, TAU, TAU / 6)]
        return VGroup(*[Line(pts[i], pts[(i + 1) % 6]).set_stroke(GREY_L, 3) for i in range(6)],
                      *[Dot(p, radius=0.1, color=[TEAL_, PURPLE_, AMBER][i % 3]) for i, p in enumerate(pts)],
                      Line(pts[0], pts[0] + RIGHT * 0.4).set_stroke(GREY_L, 3), Dot(pts[0] + RIGHT * 0.4, radius=0.1, color=RED_))
    if kind == "seismic":
        return VGroup(*[VMobject().set_points_smoothly([[-0.6 + 0.12 * i, 0.3 - 0.25 * k + 0.1 * np.sin(i * 1.3 + k), 0]
                                                        for i in range(11)]).set_stroke([AMBER, GOLD_, "#B5651D"][k], 3)
                        for k in range(3)])
    return VGroup(wire([(-0.6, -0.3, 0), (-0.3, 0.0, 0), (-0.05, -0.15, 0), (0.25, 0.3, 0), (0.6, 0.15, 0)], GREEN_L, 4),
                  Line([-0.6, -0.4, 0], [0.6, -0.4, 0]).set_stroke(GREY_D, 2))


class CH05_SC04(DocScene):
    def build(self):
        kinds = [("weather", "Weather models"), ("drug", "Drug simulation"), ("seismic", "Seismic imaging"),
                 ("finance", "Financial risk")]
        cards = VGroup()
        for i, (k, n) in enumerate(kinds):
            p = panel(2.8, 2.5, 0.16).move_to([-4.8 + 3.2 * i, 1.2, 0])
            ic = sci_icon(k).scale(1.2).move_to(p.get_center() + UP * 0.25)
            t = T(n, 17, WHITE_, BOLD).move_to(p.get_bottom() + UP * 0.38)
            cards.add(VGroup(p, ic, t))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.25), run_time=2.2)
        self.at(0.22)
        mats = VGroup(*[matrix(4, 4, 0.34, 10 + i, [BLUE_, TEAL_, AMBER, GREEN][i], 10).move_to(c[0].get_center() + UP * 0.25)
                        for i, c in enumerate(cards)])
        self.play(LaggedStart(*[AnimationGroup(FadeOut(c[1], scale=0.5), FadeIn(m, scale=0.7)) for c, m in zip(cards, mats)],
                              lag_ratio=0.2), run_time=1.8)
        under = label("underneath: giant grids of numbers", 19, GREEN_L).move_to([0, -0.55, 0])
        self.play(FadeIn(under, shift=UP * 0.2), run_time=0.5)
        self.at(0.42)
        self.wipe()
        # multiply, cell by cell independent
        A = matrix(5, 5, 0.5, 21, BLUE_, 14).move_to([-4.4, 0.6, 0])
        B = matrix(5, 5, 0.5, 22, TEAL_, 14).move_to([-0.6, 0.6, 0])
        C = matrix(5, 5, 0.5, 23, GREEN, 14).move_to([3.9, 0.6, 0])
        x_ = T("×", 40, GREY_L).move_to([-2.5, 0.6, 0])
        eq = T("=", 40, GREY_L).move_to([1.6, 0.6, 0])
        C.nums.set_opacity(0)
        self.play(FadeIn(A), FadeIn(x_), FadeIn(B), FadeIn(eq), FadeIn(C), run_time=0.9)
        for (r, c) in ((0, 0), (1, 3), (3, 1)):
            row = VGroup(*A.cells[r * 5:(r + 1) * 5])
            col = VGroup(*[B.cells[i * 5 + c] for i in range(5)])
            cell = C.cells[r * 5 + c]
            self.play(row.animate.set_fill(BLUE_, 0.5), col.animate.set_fill(TEAL_, 0.5), cell.animate.set_fill(GREEN, 1),
                      C.nums[r * 5 + c].animate.set_opacity(1).set_color(BG), run_time=0.5)
            self.play(row.animate.set_fill(PANEL, 1), col.animate.set_fill(PANEL, 1), run_time=0.25)
        ind = label("every cell of the answer can be worked out on its own", 17).move_to([0, -1.6, 0])
        self.play(FadeIn(ind), run_time=0.4)
        self.play(*[c.animate.set_fill(GREEN, 1) for c in C.cells], *[n.animate.set_opacity(1).set_color(BG) for n in C.nums],
                  run_time=0.7)
        self.at(0.74)
        # same shape as pixels
        px = pixel_grid(5, 5, 0.5, lambda r, c: sunset_color(r, c, 5, 5), gap=0.92).move_to(C)
        same = VGroup(T("the same shape", 26, WHITE_, BOLD), T("as coloring pixels", 26, GREEN, BOLD)).arrange(DOWN, buff=0.1
                                                                                                         ).move_to([-2.4, -2.7, 0])
        self.play(FadeOut(ind), FadeOut(C.nums), *[Transform(c, p) for c, p in zip(C.cells, px)], FadeIn(same, shift=UP * 0.2),
                  run_time=1.2)
        inst = tag("a scientific instrument, almost by accident", GREEN, 15).move_to([3.3, -2.7, 0])
        self.play(FadeIn(inst, scale=0.85), run_time=max(0.4, self.left() - 0.5))


class CH05_SC05(DocScene):
    def build(self):
        dt = tag("NOVEMBER 2006").move_to([-5.0, 2.8, 0])
        card = gpu_card(5.0, "GeForce 8800").move_to([-3.2, 0.9, 0])
        self.play(FadeIn(dt), FadeIn(card, shift=UP * 0.4), run_time=0.9)
        spin(card.fans[0], 5); spin(card.fans[1], 5)
        cuda = T("CUDA", 120, GREEN, BOLD, font=FONT_DISPLAY).move_to([3.3, 1.2, 0])
        gl = glow(cuda, GREEN, 5, 30, 0.05)
        self.play(FadeIn(gl), LaggedStart(*[FadeIn(ch, shift=UP * 0.4) for ch in cuda], lag_ratio=0.12), run_time=1.1)
        sub = label("software tools for programming the graphics card", 17).next_to(cuda, DOWN, buff=0.3)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.5)
        self.at(0.26)
        # ordinary code in, GPU does the work
        self.play(FadeOut(sub), FadeOut(gl), cuda.animate.scale(0.32).move_to([0, 2.9, 0]), FadeOut(dt),
                  card.animate.scale(0.62).move_to([4.2, 0.4, 0]), run_time=0.9)
        ed = VGroup(panel(5.6, 3.3, 0.16, "#0E1114"), *[Dot(radius=0.06, color=col).move_to([-2.5 + 0.22 * i, 1.38, 0])
                                                         for i, col in enumerate((RED_, AMBER, GREEN))]).move_to([-3.4, 0.3, 0])
        src = ["// ordinary code, close to C", "for (i = 0; i < n; i++)", "    c[i] = a[i] + b[i];", "//", "// now: run it on the GPU"]
        cols = [GREY_, WHITE_, GREEN_L, WHITE_, GREY_]
        lines = VGroup(*[T(s if s else " ", 17, c, MEDIUM, font=MONO) for s, c in zip(src, cols)])
        for i, ln in enumerate(lines):
            ln.move_to(ed[0].get_corner(UL) + [0.35, -0.75 - 0.42 * i, 0], aligned_edge=LEFT)
        self.play(FadeIn(ed, shift=RIGHT * 0.3), run_time=0.6)
        for ln in (lines[0], lines[1], lines[2]):
            self.play(AddTextLetterByLetter(ln, time_per_char=0.03))
        w = wire([ed.get_right(), card.get_left()], GREEN, 3, 0.8)
        self.play(AddTextLetterByLetter(lines[4], time_per_char=0.03))
        self.play(Create(w), run_time=0.5)
        self.add(Flow(w, 4, GREEN_L, 0.7, 0.06))
        res = pixel_grid(4, 12, 0.22, lambda r, c: GREEN_D, gap=0.9).next_to(card, DOWN, buff=0.4)
        self.play(FadeIn(res), run_time=0.3)
        self.play(LaggedStart(*[s.animate.set_fill(GREEN_L) for s in res], lag_ratio=0.02), run_time=0.6)
        nd = label("no more disguising math as pictures", 15).next_to(res, DOWN, buff=0.15)
        self.play(FadeIn(nd), run_time=0.4)
        self.at(0.66)
        self.wipe()
        # free, and on every GPU
        free = VGroup(Circle(radius=0.95, fill_color=GREEN, fill_opacity=1, stroke_color=GREEN_L, stroke_width=4),
                      T("FREE", 36, BG, BOLD, font=FONT_DISPLAY)).move_to([-4.9, 1.5, 0]).rotate(0.15)
        ft = VGroup(T("Given away to developers", 22, WHITE_, BOLD), T("no license fee for the tools", 15, GREY_)).arrange(
            DOWN, buff=0.08, aligned_edge=LEFT).next_to(free, RIGHT, buff=0.4)
        self.play(FadeIn(free, scale=0.5), FadeIn(ft, shift=RIGHT * 0.3), run_time=0.8)
        sizes = [2.0, 2.6, 3.2, 3.8]
        row = VGroup(*[gpu_card(s, "GeForce", GREEN, 1 if s < 3 else 2) for s in sizes]).arrange(RIGHT, buff=0.35, aligned_edge=DOWN
                                                                                             ).move_to([0, -1.3, 0])
        price = VGroup(*[label(s, 14, GREY_).next_to(c, DOWN, buff=0.25) for s, c in zip(("budget", "mid-range", "high-end", "flagship"), row)])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in row], lag_ratio=0.15), FadeIn(price), run_time=1.2)
        badges = VGroup(*[tag("CUDA", GREEN, 13).move_to(c.get_top() + UP * 0.28) for c in row])
        self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in badges], lag_ratio=0.2), run_time=1.2)
        ev = headline("Every GPU, not just a special model", 30).move_to([1.2, 2.9, 0])
        self.play(FadeIn(ev, shift=DOWN * 0.2), run_time=0.5)
        self.play(badges.animate.scale(1.15), rate_func=there_and_back, run_time=max(0.4, self.left() - 0.5))


class CH05_SC06(DocScene):
    def build(self):
        # cost: extra silicon on every chip
        die = RoundedRectangle(width=3.2, height=3.2, corner_radius=0.06, fill_color="#0E1114", fill_opacity=1,
                               stroke_color=GREEN, stroke_width=2).move_to([-4.2, 0.4, 0])
        art = die_pattern(2.9, 4, 9).move_to(die)
        ext = Rectangle(width=1.0, height=3.2, fill_color=AMBER, fill_opacity=0.35, stroke_color=AMBER, stroke_width=3
                        ).next_to(die, RIGHT, buff=0)
        el = VGroup(T("extra circuitry", 16, AMBER, BOLD), T("for programmability", 13, GREY_L)).arrange(DOWN, buff=0.05
                                                                                                    ).next_to(ext, UP, buff=0.15)
        dl = label("every chip", 15).next_to(die, DOWN, buff=0.2)
        self.play(FadeIn(die), FadeIn(art), FadeIn(dl), run_time=0.8)
        self.play(GrowFromEdge(ext, LEFT), FadeIn(el), run_time=0.9)
        gm = gamer(0, 0.8).stand([0.4, -3.2, 0])
        gm.pose_arm(L_, 45).pose_arm(R_, 45)
        gt = label("including gamers who never write code", 15).next_to(gm, RIGHT, buff=0.2).shift(UP * 0.6)
        self.play(FadeIn(gm, shift=UP * 0.3), FadeIn(gt), run_time=0.7)
        bars = VGroup()
        for i, (n, v, c) in enumerate((("cost per chip", 0.55, AMBER), ("profit margin", 0.8, GREEN))):
            bg = RoundedRectangle(width=3.6, height=0.3, corner_radius=0.15, fill_color=PANEL_L, fill_opacity=1, stroke_width=0)
            fg = RoundedRectangle(width=3.6 * v, height=0.3, corner_radius=0.15, fill_color=c, fill_opacity=1, stroke_width=0)
            fg.align_to(bg, LEFT)
            t = label(n, 15)
            g = VGroup(t, VGroup(bg, fg)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([3.8, 2.2 - i * 1.1, 0])
            bars.add(g)
        self.play(FadeIn(bars), run_time=0.5)
        self.play(bars[0][1][1].animate.stretch_to_fit_width(3.6 * 0.8, about_edge=LEFT),
                  bars[1][1][1].animate.stretch_to_fit_width(3.6 * 0.55, about_edge=LEFT).set_fill(RED_), run_time=1.6)
        self.at(0.34)
        self.wipe()
        # Wall Street and 2008
        inv = VGroup(*[investor(i, 0.8).stand([-5.4 + i * 1.4, -3.1, 0]) for i in range(3)])
        for p in inv:
            p.mood("worried")
        ws = label("Wall Street: what is the point?", 17).next_to(inv, UP, buff=0.25)
        ch = LineChart([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [50, 62, 80, 100, 92, 70, 48, 30, 22, 20], 6.0, 3.6, RED_, 110,
                       xlabels=[(0, "2006"), (3, "2007"), (9, "end of 2008")])
        ch.move_to([3.2, 0.2, 0])
        ct = label("NVIDIA share price (shape only, not to scale)", 13, GREY_).next_to(ch, UP, buff=0.2)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in inv], lag_ratio=0.15), FadeIn(ws), FadeIn(ch.axes),
                  FadeIn(ch.labels), FadeIn(ct), run_time=1.0)
        self.play(Create(ch.path, rate_func=linear), FadeIn(ch.area), inv[1].talking(2.4, 25, R_), run_time=2.4)
        crisis = tag("2008 financial crisis", RED_, 14, WHITE_).move_to(ch.wpt(6.5, 80))
        self.play(FadeIn(crisis, scale=0.8), *[p.raise_arm(R_, 30) for p in inv], run_time=0.6)
        self.at(0.66)
        self.wipe()
        # hardware is copyable, an ecosystem is not
        c1 = chip(1.5, "", GREEN, 8, 3).move_to([-4.8, 1.4, 0])
        c2 = chip(1.5, "", GREY_, 8, 3).move_to([-2.6, 1.4, 0])
        cp = label("hardware can be copied", 17).move_to([-3.7, 0.15, 0])
        self.play(FadeIn(c1, scale=0.8), run_time=0.5)
        self.play(TransformFromCopy(c1, c2), FadeIn(cp), run_time=0.9)
        layers = VGroup()
        names = ["GPU hardware", "CUDA tools", "Libraries", "Applications", "Developers who know it"]
        colsL = [GREEN_D, GREEN, TEAL_, BLUE_, PURPLE_]
        for i, (n, col) in enumerate(zip(names, colsL)):
            r = RoundedRectangle(width=5.2 - i * 0.35, height=0.62, corner_radius=0.1, fill_color=col, fill_opacity=0.9,
                                 stroke_width=0).move_to([3.0, -2.3 + i * 0.72, 0])
            layers.add(VGroup(r, T(n, 16, WHITE_ if i else WHITE_, BOLD).move_to(r)))
        self.play(LaggedStart(*[FadeIn(l, shift=DOWN * 0.4) for l in layers], lag_ratio=0.3), run_time=2.0)
        hard = headline("A world of software is much harder to copy", 28, GREEN).move_to([0, 2.95, 0])
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(RED_, 7).scale(0.5).next_to(layers, RIGHT, buff=0.25)
        self.play(FadeIn(hard, shift=DOWN * 0.2), run_time=0.6)
        ghost = layers.copy().set_opacity(0.25).shift(LEFT * 0.0)
        self.play(ghost.animate.shift(RIGHT * 0.5 + UP * 0.2).set_opacity(0.0), Create(x), run_time=max(0.5, self.left() - 0.5))
