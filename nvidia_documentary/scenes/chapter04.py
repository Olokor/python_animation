"""Chapter 4: The Gaming Revolution."""
from components.base import *
from components.characters import *
from components.props import *
from components.diagrams import *


class CH04_TITLE(DocScene):
    SHOW_CHROME = False

    def build(self):
        chapter_card(self, 4, "The Gaming Revolution")


def in_tri(p, a, b, c):
    def s(p1, p2, p3):
        return (p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1])
    d1, d2, d3 = s(p, a, b), s(p, b, c), s(p, c, a)
    return not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0))


class CH04_SC01(DocScene):
    def build(self):
        yr = tag("1997").move_to([-5.6, 2.75, 0])
        c = chip(2.4, "RIVA 128", GREEN, 10, 8).move_to([-3.6, 0.4, 0])
        gl = glow(c[1], GREEN, 6, 40, 0.06)
        checks = VGroup()
        for i, s in enumerate(("draws triangles", "works with Direct3D", "fast")):
            ck = VGroup(Circle(radius=0.17, fill_color=GREEN, fill_opacity=1, stroke_width=0),
                        wire([(-0.08, 0.0, 0), (-0.02, -0.07, 0), (0.09, 0.07, 0)], BG, 4))
            row = VGroup(ck, T(s, 22, WHITE_, BOLD)).arrange(RIGHT, buff=0.22)
            row.move_to([-0.2, 1.3 - i * 0.7, 0], aligned_edge=LEFT)
            checks.add(row)
        self.play(FadeIn(yr), FadeIn(gl), FadeIn(c, scale=0.7), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in checks], lag_ratio=0.35), run_time=1.8)
        self.at(0.24)
        # a million in four months
        num = VGroup(T("0", 80, WHITE_, BOLD))
        anchor = np.array([2.2, -1.2, 0])
        num.move_to(anchor)
        ul = label("units sold", 20).move_to([2.2, -2.1, 0])
        months = VGroup(*[VGroup(panel(0.9, 0.9, 0.1), T(f"M{i + 1}", 16, GREY_L, BOLD)) for i in range(4)]
                        ).arrange(RIGHT, buff=0.15).move_to([2.2, -3.0, 0])
        self.play(checks.animate.scale(0.75).move_to([2.2, 2.2, 0]), FadeIn(ul), FadeIn(months), run_time=0.7)
        self.play(count_to(num, lambda v: f"{v:,.0f}", 0, 1_000_000, 80, WHITE_, 3.6, anchor=anchor, rate_func=linear),
                  LaggedStart(*[m[0].animate.set_fill(GREEN_D).set_stroke(GREEN) for m in months], lag_ratio=1.0),
                  run_time=3.6)
        self.play(Flash(num, color=GREEN_L, flash_radius=1.6, line_length=0.3), run_time=0.6)
        self.at(0.58)
        self.wipe()
        # IPO
        board = panel(7.0, 3.0, 0.2, "#0E1114", GREEN, 2).move_to([0, 0.5, 0])
        tk = T("NVDA", 70, GREEN, BOLD, font=FONT_DISPLAY).move_to(board.get_left() + RIGHT * 1.9 + UP * 0.35)
        sub = T("INITIAL PUBLIC OFFERING", 15, GREY_L, BOLD).next_to(tk, DOWN, buff=0.2)
        dt = tag("JANUARY 1999").next_to(board, UP, buff=0.25)
        line = wire([(1.0, -0.2, 0), (1.6, 0.1, 0), (2.0, -0.05, 0), (2.5, 0.5, 0), (2.9, 0.4, 0), (3.2, 1.1, 0)], GREEN_L, 4
                    ).shift(UP * 0.3)
        self.play(FadeIn(board, scale=0.9), FadeIn(dt, shift=DOWN * 0.2), run_time=0.7)
        self.play(FadeIn(tk, shift=RIGHT * 0.3), FadeIn(sub), Create(line), run_time=1.0)
        con = label("from nearly dead to a public company", 19).next_to(board, DOWN, buff=0.35)
        self.play(FadeIn(con), run_time=0.5)
        self.at(0.8)
        g = gpu_card(3.0, "RIVA").move_to([0, -2.2, 0])
        q = label("so what does a graphics card actually do?", 20, GREEN_L)
        self.play(FadeOut(VGroup(board, tk, sub, dt, line, con)), run_time=0.5)
        g.move_to([0, 0.6, 0]).scale(1.5)
        q.next_to(g, DOWN, buff=0.6)
        self.play(FadeIn(g, shift=UP * 0.4), FadeIn(q), run_time=0.8)
        self.play(g.animate.scale(1.08), run_time=max(0.4, self.left() - 0.5))


def terrain(cols=11, rows=5, w=11.0, seed=4):
    """Low-poly landscape: returns (triangles VGroup, heights)."""
    rng = np.random.default_rng(seed)
    P = {}
    for r in range(rows):
        for c in range(cols):
            depth = r / (rows - 1)
            ww = w * (1.0 - 0.38 * depth)
            x = -ww / 2 + ww * c / (cols - 1) + rng.uniform(-0.12, 0.12)
            hgt = max(0.0, np.sin(c * 0.9 + 0.6) * 0.8 + rng.uniform(-0.2, 0.35)) * (0.35 + 1.4 * depth)
            y = -2.9 + depth * 1.9 + hgt
            P[(r, c)] = (np.array([x, y, 0]), hgt * (0.3 + depth))
    tris = VGroup()
    for r in range(rows - 1):
        for c in range(cols - 1):
            for a, b, d in (((r, c), (r, c + 1), (r + 1, c)), ((r, c + 1), (r + 1, c + 1), (r + 1, c))):
                h = (P[a][1] + P[b][1] + P[d][1]) / 3
                col = interpolate_color(ManimColor("#1F5A32"), ManimColor("#C9D6DF"), min(1, h * 1.1))
                col = interpolate_color(col, ManimColor("#0E1A12"), rng.uniform(0, 0.25))
                t = Polygon(P[a][0], P[b][0], P[d][0], stroke_color=GREEN, stroke_width=1.5, fill_color=col,
                            fill_opacity=0.0)
                t.target_col = col
                tris.add(t)
    return tris


class CH04_SC02(DocScene):
    def build(self):
        mon = monitor(6.4, 4.2).move_to([0, 0.5, 0])
        px = pixel_grid(20, 32, 0.19, lambda r, c: sunset_color(r, c, 20, 32), gap=1.02).move_to(mon.screen)
        self.play(FadeIn(mon, shift=UP * 0.3), FadeIn(px), run_time=0.9)
        cell = px[9 * 32 + 20]
        self.cam(5.0, cell.get_center(), 2.4)
        for s in px:
            s.scale(0.86)
        box = SurroundingRectangle(cell, color=WHITE_, buff=0.01, stroke_width=1.5)
        lb = T("one pixel", 5, WHITE_, BOLD).next_to(box, UP, buff=0.04)
        self.play(Create(box), FadeIn(lb), run_time=0.6)
        self.at(0.2)
        self.play(FadeOut(box), FadeOut(lb), run_time=0.3)
        self.cam(1.0, ORIGIN, 1.6)
        cnt = VGroup(T("0", 44, WHITE_, BOLD))
        anchor = np.array([-4.9, -2.7, 0])
        cnt.move_to(anchor)
        cl = label("pixels on a modest screen", 16).next_to(cnt, DOWN, buff=0.12).move_to([-4.9, -3.25, 0])
        self.play(count_to(cnt, lambda v: f"{v:,.0f}", 0, 2_073_600, 44, WHITE_, 1.6, anchor=anchor), FadeIn(cl), run_time=1.6)
        hz = VGroup(T("× 60", 44, GREEN, BOLD), label("times every second", 16)).arrange(DOWN, buff=0.12).move_to([4.9, -2.95, 0])
        scan = Rectangle(width=px.width, height=0.1, fill_color=WHITE_, fill_opacity=0.35, stroke_width=0
                         ).move_to(px.get_top())
        self.play(FadeIn(hz, shift=UP * 0.2), run_time=0.5)
        self.add(scan)
        while self.now < self.total * 0.5 - 0.5:
            scan.move_to(px.get_top())
            self.play(scan.animate.move_to(px.get_bottom()), run_time=0.45, rate_func=linear)
        self.remove(scan)
        self.at(0.52)
        self.wipe()
        # the world is triangles
        tr = terrain()
        sun = Circle(radius=0.55, fill_color="#FFE9A8", fill_opacity=0.0, stroke_color=GOLD_, stroke_width=2).move_to([3.4, 1.9, 0])
        head = at_left(title_block("INSIDE THE GAME", "A world built from triangles", size=36), 2.5)
        self.play(FadeIn(head, shift=RIGHT * 0.3), LaggedStart(*[Create(t) for t in tr], lag_ratio=0.02), Create(sun),
                  run_time=3.0)
        cnt2 = label("thousands of triangles per scene", 18, GREEN_L).move_to([3.6, 3.0, 0])
        self.play(FadeIn(cnt2), run_time=0.5)
        self.at(0.8)
        tx = tag("+ textures", AMBER).move_to([3.6, 3.0, 0])
        self.play(LaggedStart(*[t.animate.set_fill(t.target_col, 1).set_stroke(BG, 0.8) for t in tr], lag_ratio=0.01),
                  sun.animate.set_fill(opacity=1), FadeOut(cnt2), FadeIn(tx), run_time=2.4)
        self.play(sun.animate.shift(DOWN * 0.25), run_time=max(0.4, self.left() - 0.5), rate_func=linear)


class CH04_SC03(DocScene):
    def build(self):
        rows, cols, cs = 16, 24, 0.27
        grid = pixel_grid(rows, cols, cs, None, gap=0.9).move_to([2.2, 0.0, 0])
        frame_ = SurroundingRectangle(grid, color=LINE, buff=0.1, stroke_width=2)
        steps = VGroup()
        for i, (a, b) in enumerate((("Place the corners", "where each one lands on screen"),
                                    ("Find the pixels", "which ones the triangle covers"),
                                    ("Color them", "using textures and light"))):
            n = VGroup(Circle(radius=0.24, stroke_color=GREY_D, stroke_width=2, fill_color=PANEL, fill_opacity=1), T(str(i + 1), 18, GREY_L, BOLD))
            t = VGroup(T(a, 21, WHITE_, BOLD), T(b, 14, GREY_)).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
            row = VGroup(n, t).arrange(RIGHT, buff=0.25)
            row.move_to([-6.3, 1.6 - i * 1.3, 0], aligned_edge=LEFT)
            steps.add(row)
        self.play(FadeIn(grid), Create(frame_), LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in steps], lag_ratio=0.2),
                  run_time=1.2)
        for st_ in steps:
            st_.fade(0.65)

        def activate(i):
            return AnimationGroup(*[steps[j].animate.set_opacity(1.0 if j == i else 0.35) for j in range(3)])

        def gp(c, r):
            return grid.get_corner(UL) + np.array([(c + 0.5) * cs + 0.0, -(r + 0.5) * cs, 0]) + np.array([-0.0, 0, 0])

        tris = [((3, 12), (11, 2), (20, 13)), ((13, 4), (22, 3), (21, 11)), ((2, 3), (8, 1), (5, 8))]
        palette = [("#2E7D32", "#C5E86C"), ("#1F5FA8", "#9AD0FF"), ("#B5651D", "#FFD08A")]
        src = pyramid_solid(color=GREY_L, size=0.5, dark="#20262C", stroke=WHITE_).place([-4.9, -2.6, 0])
        sl = label("3D model", 14).move_to([-3.7, -2.6, 0])
        self.play(FadeIn(src), FadeIn(sl), run_time=0.5)
        src.spin(1.2, 0.2)
        first = True
        for (A, B, C), (lo, hi) in zip(tris, palette):
            a, b, c = gp(*A), gp(*B), gp(*C)
            rt = 1.0 if first else 0.45
            dots = VGroup(*[Dot(src.origin, radius=0.09, color=WHITE_) for _ in range(3)])
            self.play(activate(0), *[d.animate.move_to(p) for d, p in zip(dots, (a, b, c))], run_time=rt * 1.3)
            outline = Polygon(a, b, c, stroke_color=WHITE_, stroke_width=3)
            self.play(Create(outline), run_time=rt)
            if first:
                self.at(0.3)
            cells = []
            for r in range(rows):
                for cc in range(cols):
                    if in_tri(gp(cc, r), a, b, c):
                        cells.append((r, cc))
            cm = [grid[r * cols + cc] for r, cc in cells]
            self.play(activate(1), LaggedStart(*[s.animate.set_fill(GREY_) for s in cm], lag_ratio=0.02 if first else 0.005),
                      run_time=rt * 2.2)
            if first:
                self.at(0.46)
            anims = []
            ys = [gp(0, r)[1] for r, _ in cells]
            for (r, cc), s in zip(cells, cm):
                k = (r - min(x[0] for x in cells)) / max(1, (max(x[0] for x in cells) - min(x[0] for x in cells)))
                k = float(np.clip(0.75 * (1 - k) + 0.25 * ((cc * 7 + r * 3) % 5) / 4, 0, 1))
                anims.append(s.animate.set_fill(interpolate_color(ManimColor(lo), ManimColor(hi), k)))
            self.play(activate(2), LaggedStart(*anims, lag_ratio=0.02 if first else 0.005), FadeOut(outline), FadeOut(dots),
                      run_time=rt * 2.2)
            if first:
                self.at(0.62)
            first = False
        self.at(0.8)
        # independence
        self.play(FadeOut(steps), run_time=0.3)
        msg = VGroup(T("No pixel waits", 30, WHITE_, BOLD), T("for any other pixel.", 30, GREEN, BOLD)).arrange(
            DOWN, buff=0.12, aligned_edge=LEFT).move_to([-4.3, 0.6, 0])
        self.play(FadeIn(msg, shift=UP * 0.2), run_time=0.5)
        lit = [s for s in grid if s.get_fill_color() != ManimColor(PANEL_L)]
        self.play(*[s.animate(rate_func=there_and_back).scale(0.5) for s in lit], run_time=1.0)
        self.play(*[s.animate(rate_func=there_and_back).scale(1.25) for s in lit], run_time=max(0.4, self.left() - 0.5))
        src.clear_updaters()


class CH04_SC04(DocScene):
    def build(self):
        # one at a time vs all at once
        lt = title_block("GENERAL PURPOSE PROCESSOR", "One after another", size=30, align=ORIGIN).move_to([-3.6, 2.5, 0])
        rt_ = title_block("GRAPHICS PROCESSOR", "All at once", size=30, align=ORIGIN).move_to([3.6, 2.5, 0])
        div = DashedLine([0, 3.2, 0], [0, -1.6, 0], dash_length=0.12).set_stroke(GREY_D, 2)
        L = VGroup(*[Square(0.3, fill_color=PANEL_L, fill_opacity=1, stroke_width=0) for _ in range(48)]
                   ).arrange_in_grid(6, 8, buff=0.08).move_to([-3.6, 0.2, 0])
        R = L.copy().move_to([3.6, 0.2, 0])
        self.play(FadeIn(lt, shift=DOWN * 0.2), FadeIn(rt_, shift=DOWN * 0.2), Create(div), FadeIn(L), FadeIn(R), run_time=1.0)
        self.play(LaggedStart(*[s.animate.set_fill(BLUE_) for s in L[:3]], lag_ratio=1.0),
                  *[s.animate.set_fill(GREEN) for s in R], run_time=0.8, rate_func=linear)
        self.play(LaggedStart(*[s.animate.set_fill(BLUE_) for s in L[3:20]], lag_ratio=1.0),
                  LaggedStart(*[Indicate(s, color=GREEN_L, scale_factor=1.15) for s in R], lag_ratio=0.02),
                  run_time=4.6, rate_func=linear)
        ok = tag("done", GREEN).next_to(R, DOWN, buff=0.25)
        wt = tag("still working", GREY_D, fg=WHITE_).next_to(L, DOWN, buff=0.25)
        self.play(FadeIn(ok, scale=0.8), FadeIn(wt, scale=0.8), run_time=0.5)
        self.at(0.36)
        self.wipe()
        # GeForce 256
        card = gpu_card(6.2, "GeForce 256", GREEN, 1).move_to([0, 0.6, 0])
        yr = tag("1999").next_to(card, UP, buff=0.45)
        self.play(FadeIn(card, shift=UP * 0.5), FadeIn(yr), run_time=0.9)
        spin(card.fans[0], 6)
        letters = VGroup(T("G", 90, GREEN, BOLD, font=FONT_DISPLAY), T("P", 90, GREEN, BOLD, font=FONT_DISPLAY),
                         T("U", 90, GREEN, BOLD, font=FONT_DISPLAY)).arrange(RIGHT, buff=0.5).move_to([0, -1.9, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.4) for l in letters], lag_ratio=0.2), run_time=0.9)
        words = VGroup(T("Graphics", 26, WHITE_, BOLD), T("Processing", 26, WHITE_, BOLD), T("Unit", 26, WHITE_, BOLD))
        self.play(letters.animate.arrange(RIGHT, buff=2.6).move_to([-0.6, -1.7, 0]), run_time=0.6)
        for w, l in zip(words, letters):
            w.next_to(l, RIGHT, buff=0.12).align_to(l, DOWN).shift(UP * 0.12)
        self.play(LaggedStart(*[FadeIn(w, shift=RIGHT * 0.2) for w in words], lag_ratio=0.25), run_time=0.9)
        mk = label("marketed as \"the world's first GPU\"", 17, GREY_L).move_to([0, -2.9, 0])
        self.play(FadeIn(mk), run_time=0.5)
        self.at(0.66)
        geo = label("geometry math moves onto the chip", 17, GREEN_L).next_to(card, RIGHT, buff=0.2).shift(UP * 1.2 + LEFT * 2.6)
        self.play(FadeOut(VGroup(letters, words, mk)), card.animate.scale(0.6).move_to([-4.2, 1.9, 0]),
                  yr.animate.move_to([-4.2, 3.2, 0]), run_time=0.8)
        geo.next_to(card, DOWN, buff=0.25)
        # gamers and the yearly climb
        gm = VGroup(*[gamer(i, 0.75).stand([-5.6 + i * 1.5, -3.2, 0]) for i in range(3)])
        for g in gm:
            g.mood("happy")
        bc = BarChart([1, 2.2, 4.5, 9, 17], ["1999", "2000", "2001", "2002", "2003"], 5.4, 3.6,
                      [GREEN_D, GREEN_D, GREEN, GREEN, GREEN_L], fmt=None, size=15).move_to([3.4, -0.3, 0])
        bt = label("more parallel, more powerful, every year", 15, GREY_L).next_to(bc, UP, buff=0.3)
        self.play(FadeIn(geo), LaggedStart(*[FadeIn(g, shift=UP * 0.3) for g in gm], lag_ratio=0.2), FadeIn(bc.base), FadeIn(bt),
                  run_time=0.9)
        self.play(LaggedStart(*[bc.grow(i) for i in range(5)], lag_ratio=0.45), *[g.raise_arm(R_, 140) for g in gm],
                  run_time=3.0)
        self.play(*[g.hop(0.12) for g in gm], run_time=0.5)
        self.play(*[g.hop(0.12) for g in gm], run_time=max(0.4, self.left() - 0.5))


def code_lines(n=5, w=2.6, seed=0, color=GREEN_L):
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(n):
        ind = 0.25 * int(rng.integers(0, 3))
        ln = Line([ind, -i * 0.24, 0], [ind + rng.uniform(0.8, w - ind), -i * 0.24, 0])
        g.add(ln.set_stroke([color, BLUE_, PURPLE_, AMBER][int(rng.integers(0, 4))], 4))
    return g


class CH04_SC05(DocScene):
    def build(self):
        # the field thins
        names = [("3dfx", RED_), ("ATI", AMBER), ("S3", BLUE_), ("Matrox", PURPLE_), ("Rendition", TEAL_)]
        rng = np.random.default_rng(11)
        chips_ = VGroup()
        slots = [(x, y) for y in (1.6, 0.2, -1.2) for x in np.linspace(-5.4, 5.4, 8)]
        for k, (x, y) in enumerate(slots):
            if k in (2, 9, 13, 18, 22):
                n, c = names[[2, 9, 13, 18, 22].index(k)]
                ch = chip(1.0, n, c, 6, k, die=False, text_size=13)
            elif k == 11:
                ch = chip(1.0, "NVIDIA", GREEN, 6, k, die=False, text_size=13)
            else:
                ch = chip(1.0, "", GREY_D, 6, k).set_opacity(0.6)
            chips_.add(ch.move_to([x, y, 0]))
        head = at_left(title_block("1997 TO 2000", "The crowd thins out", size=34), 2.75)
        self.play(FadeIn(head), LaggedStart(*[FadeIn(c, scale=0.6) for c in chips_], lag_ratio=0.03), run_time=1.5)
        drop = [k for k in rng.permutation(24) if k not in (11, 9, 2)]
        self.play(LaggedStart(*[chips_[int(k)].animate.shift(DOWN * 0.5).set_opacity(0) for k in drop], lag_ratio=0.12),
                  run_time=4.0)
        self.at(0.18)
        nv, ati, fx = chips_[11], chips_[9], chips_[2]
        self.remove(*[chips_[int(k)] for k in drop])
        self.play(FadeOut(head), nv.animate.scale(1.6).move_to([-4.6, 1.2, 0]), ati.animate.scale(1.0).move_to([-4.6, -2.4, 0]
                  ).set_opacity(0.5), fx.animate.scale(1.3).move_to([4.8, -1.9, 0]), run_time=1.0)
        # Xbox
        box = VGroup(RoundedRectangle(width=3.4, height=1.1, corner_radius=0.1, fill_color="#14181C", fill_opacity=1,
                                      stroke_color="#4A535D", stroke_width=2),
                     RoundedRectangle(width=1.5, height=0.12, corner_radius=0.05, fill_color="#2B333B", fill_opacity=1,
                                      stroke_width=0).shift(UP * 0.1),
                     Dot([1.3, -0.3, 0], radius=0.07, color=GREEN),
                     chip(0.5, "", GREEN, 5, 3).shift(LEFT * 1.1 + DOWN * 0.1)).move_to([1.2, 1.5, 0])
        bl_ = VGroup(T("2000", 22, GREEN, BOLD), T("chosen for Microsoft's first Xbox", 17, WHITE_, BOLD)).arrange(
            DOWN, buff=0.08).next_to(box, DOWN, buff=0.25)
        ln = arrow(nv.get_right() + RIGHT * 0.1, box.get_left() + LEFT * 0.1, GREEN)
        self.play(GrowArrow(ln), FadeIn(box, shift=LEFT * 0.4), FadeIn(bl_), run_time=1.0)
        self.add(Flow(wire([nv.get_right(), box.get_left()], GREEN, 1), 4, GREEN_L, 0.6, 0.05))
        self.at(0.36)
        # 3dfx
        fl_ = VGroup(T("December 2000", 20, RED_, BOLD), T("NVIDIA buys the assets of 3dfx", 17, WHITE_, BOLD)).arrange(
            DOWN, buff=0.08).move_to([1.6, -1.9, 0])
        self.play(FadeIn(fl_, shift=UP * 0.2), Indicate(fx, color=RED_, scale_factor=1.1), run_time=1.0)
        self.play(fx.animate(path_arc=-0.9).move_to(nv.get_center()).scale(0.3).set_opacity(0.0), run_time=1.6)
        self.play(Flash(nv, color=GREEN_L, flash_radius=1.1), run_time=0.6)
        self.at(0.56)
        self.wipe()
        # programmable shaders
        yr = tag("2001").move_to([-5.6, 2.9, 0])
        head2 = headline("Shaders: small programs that run on the chip", 30).move_to([0.4, 2.9, 0])
        c = chip(2.2, "GeForce", GREEN, 10, 12).move_to([0, 0.2, 0])
        edit = VGroup(panel(3.4, 2.4, 0.14, "#0E1114"), *[Dot(radius=0.05, color=col).move_to([-1.45 + 0.18 * i, 1.0, 0])
                                                           for i, col in enumerate((RED_, AMBER, GREEN))]).move_to([-4.6, 0.2, 0])
        code = code_lines(6, 2.6, 1).move_to(edit[0].get_center() + DOWN * 0.15)
        el = label("the developer's code", 15).next_to(edit, DOWN, buff=0.15)
        w1 = wire([edit.get_right(), c.get_left()], GREEN, 3, 0.7)
        out = monitor(3.2, 2.4).move_to([4.6, 0.3, 0])
        w2 = wire([c.get_right(), out.get_left()], GREEN, 3, 0.7)
        ball = Circle(radius=0.62, fill_color=GREY_, fill_opacity=1, stroke_width=0).move_to(out.screen)
        self.play(FadeIn(yr), FadeIn(head2, shift=DOWN * 0.2), FadeIn(c, scale=0.8), FadeIn(out), FadeIn(ball), run_time=0.9)
        self.play(FadeIn(edit, shift=RIGHT * 0.3), FadeIn(el), Create(w1), Create(w2), run_time=0.8)
        self.play(LaggedStart(*[Create(l) for l in code], lag_ratio=0.3), run_time=1.6)
        self.add(Flow(w1, 4, GREEN_L, 0.6, 0.05), Flow(w2, 4, GREEN_L, 0.6, 0.05))
        looks = [("#C9A24B", "#FFF2C2", "metal"), ("#2C7BE5", "#BFE0FF", "water"), ("#D9472B", "#FFD1A6", "cartoon")]
        for i, (lo, hi, nm) in enumerate(looks):
            hl = Circle(radius=0.2, fill_color=hi, fill_opacity=0.9, stroke_width=0).move_to(ball.get_center() + [-0.2, 0.22, 0])
            nl = label(nm, 15, WHITE_).next_to(out, DOWN, buff=0.15)
            newcode = code_lines(6, 2.6, 5 + i).move_to(code)
            self.play(Transform(code, newcode), ball.animate.set_fill(lo), FadeIn(hl), FadeIn(nl), run_time=0.8)
            self.wait(0.9)
            if i < 2:
                self.play(FadeOut(hl), FadeOut(nl), run_time=0.3)
        self.at(0.9)
        fin = headline("A computer you could program", 34, GREEN).move_to([0, -2.9, 0])
        self.play(FadeIn(fin, shift=UP * 0.3), Indicate(c, color=GREEN_L, scale_factor=1.06), run_time=0.9)
        self.play(c.animate.scale(1.05), run_time=max(0.4, self.left() - 0.5))
