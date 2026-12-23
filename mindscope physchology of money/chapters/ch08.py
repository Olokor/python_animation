import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *

TITLES = ["Separate needs from wants", "Develop a saving habit", "Understand risk before investing",
          "Avoid emotional decisions", "Build an emergency fund", "Think in decades, not days",
          "Don't compare your journey", "Know the four building blocks", "Develop financial discipline",
          "Focus on sustainable wealth"]

STAGE = RIGHT * 2.6 + 0.3 * DOWN  # centre of illustration area


def icon_plate():
    return VGroup(Circle(0.38).set_stroke(MUTED, 4), Circle(0.22).set_stroke(MUTED, 2))


def icon_cross():
    return VGroup(Square(0.8).set_fill(NAVY_2, 1).set_stroke(MUTED, 3),
                  Rectangle(width=0.16, height=0.5).set_fill(ORANGE, 1).set_stroke(width=0),
                  Rectangle(width=0.5, height=0.16).set_fill(ORANGE, 1).set_stroke(width=0))


class Ch08(DocScene):
    CHAPTER = "ch08"

    def construct(self):
        self.chapter_card(8, "Building a Better Financial Mindset")
        self.intro()
        for i in range(10):
            getattr(self, f"p{i + 1}")()
        self.outro()
        self.end_chapter()

    # ── shared header ────────────────────────────────────────────────────
    def header(self, n):
        num = H(f"{n:02d}", 150, GOLD).set_fill(opacity=0.12).set_stroke(GOLD, 1.5, 0.6)
        ttl = T(TITLES[n - 1], 40, WHITE_, weight=BOLD)
        if ttl.width > 5.6:
            words = TITLES[n - 1].split()
            mid = len(words) // 2 + (1 if len(words) % 2 else 0)
            ttl = T(" ".join(words[:mid]) + "\n" + " ".join(words[mid:]), 40, WHITE_, weight=BOLD, line_spacing=0.85)
        grp = VGroup(num, ttl).arrange(DOWN, buff=0.15, aligned_edge=LEFT).to_edge(LEFT, buff=0.7).shift(0.6 * UP)
        return grp

    def progress(self, n):
        dots = VGroup(*[Circle(0.09).set_fill(GOLD if i < n else NAVY_2, 1).set_stroke(GOLD if i < n else GREY_, 1.5) for i in range(10)])
        dots.arrange(RIGHT, buff=0.22).to_edge(DOWN, buff=0.35).to_edge(LEFT, buff=0.75)
        return dots

    def open_principle(self, n):
        h = self.header(n)
        prog = self.progress(n)
        if hasattr(self, "prog"):
            self.play(FadeIn(h[0], shift=0.3 * RIGHT), FadeIn(h[1], shift=0.2 * RIGHT),
                      Transform(self.prog, prog), run_time=0.8)
        else:
            self.prog = prog
            self.play(FadeIn(h[0], shift=0.3 * RIGHT), FadeIn(h[1], shift=0.2 * RIGHT), FadeIn(prog), run_time=0.8)
        self.sfx("tick", -10)
        self.h = h
        return h

    def close_principle(self, *mobs):
        self.play(FadeOut(VGroup(self.h, *mobs), shift=0.2 * LEFT), run_time=0.6)

    # ─────────────────────────────────────────────────────────────────────
    def intro(self):
        with self.say("c8_01"):
            rng = np.random.default_rng(8)
            paths = VGroup(*[VMobject().set_points_smoothly([[-6, rng.uniform(-3, 3), 0], [-2, rng.uniform(-3, 3), 0], [2, rng.uniform(-3, 3), 0], [6, rng.uniform(-3, 3), 0]])
                             .set_stroke(c, 3, 0.5) for c in [BLUE, MUTED, ORANGE, JORDAN_C, GOLD_DARK]])
            self.play(LaggedStart(*[Create(p) for p in paths], lag_ratio=0.15), run_time=1.6)
            nl = T("No single strategy is right for everyone", 34, WHITE_, weight=SEMIBOLD).to_edge(UP, buff=0.7)
            self.play(FadeIn(nl), run_time=0.6)
            self.cue("principles")
            self.play(paths.animate.set_opacity(0.15), run_time=0.6)
            self.cue("ten")
            ten = H("10", 200, GOLD)
            sub = T("principles that work with your psychology", 30, MUTED).next_to(ten, DOWN, buff=0.1)
            self.play(FadeIn(ten, scale=1.3), FadeIn(sub), run_time=0.8)
        self.play(FadeOut(VGroup(paths, nl, ten, sub)), run_time=0.5)

    def p1(self):
        with self.say("c8_02"):
            self.open_principle(1)
            needs = Panel(3.3, 3.6, "Needs", BLUE).move_to(STAGE + LEFT * 1.9)
            wants = Panel(3.3, 3.6, "Wants", GOLD).move_to(STAGE + RIGHT * 1.9)
            ni = VGroup(icon_house().scale(0.5), icon_plate().scale(0.75), icon_car(MUTED).scale(0.38), icon_cross().scale(0.6)).arrange_in_grid(2, 2, buff=0.4).move_to(needs.inner_center())
            wi = VGroup(icon_watch().scale(0.5), icon_phone(GOLD).scale(0.55)).arrange(RIGHT, buff=0.5).move_to(wants.inner_center()).shift(0.6 * UP)
            self.play(FadeIn(needs), FadeIn(wants), run_time=0.6)
            self.play_to("Housing", LaggedStart(*[FadeIn(x, scale=0.6) for x in ni], lag_ratio=0.15), offset=0.0)
            self.cue("Wants")
            self.play(LaggedStart(*[FadeIn(x, scale=0.6) for x in wi], lag_ratio=0.2), run_time=0.7)
            self.cue("relabelled")
            item = tag("phone upgrade", GOLD, 22).move_to(STAGE + UP * 2.5)
            self.play(FadeIn(item, shift=0.2 * DOWN), run_time=0.4)
            self.play(item.animate.move_to(needs.inner_center() + DOWN * 1.4), run_time=0.9)
            self.cue("pause")
            pause = VGroup(Circle(0.35).set_fill(WHITE_, 1).set_stroke(width=0), Rectangle(width=0.1, height=0.3).set_fill(DEEP, 1).set_stroke(width=0).shift(LEFT * 0.08),
                           Rectangle(width=0.1, height=0.3).set_fill(DEEP, 1).set_stroke(width=0).shift(RIGHT * 0.08)).next_to(item, UP, buff=0.15)
            self.play(FadeIn(pause, scale=0.5), run_time=0.4)
            self.play(item.animate.move_to(wants.inner_center() + DOWN * 1.0), FadeOut(pause), run_time=0.9)
        self.close_principle(needs, wants, ni, wi, item)

    def p2(self):
        with self.say("c8_03"):
            self.open_principle(2)
            cal = VGroup(*[RoundedRectangle(width=0.62, height=0.55, corner_radius=0.06).set_fill(PANEL, 1).set_stroke(PANEL_EDGE, 1.2) for _ in range(28)]).arrange_in_grid(4, 7, buff=0.08)
            cal.move_to(STAGE + LEFT * 0.9 + 0.2 * UP)
            jar = VGroup(RoundedRectangle(width=1.6, height=2.0, corner_radius=0.25).set_stroke(MUTED, 4), Rectangle(width=1.0, height=0.2).set_fill(MUTED, 1).set_stroke(width=0))
            jar[1].next_to(jar[0], UP, buff=0)
            jar.move_to(STAGE + RIGHT * 2.75 + 0.1 * DOWN)
            lvl = ValueTracker(0.02)
            fill = always_redraw(lambda: RoundedRectangle(width=1.45, height=max(0.05, 1.85 * lvl.get_value()), corner_radius=0.2).set_fill(GOLD, 0.85).set_stroke(width=0)
                                 .move_to(jar[0].get_bottom() + UP * (0.075 + 0.925 * lvl.get_value())))
            self.play(FadeIn(cal, lag_ratio=0.01), FadeIn(jar), run_time=0.8)
            self.add(fill)
            self.play_to("pay", Indicate(cal[13], color=GOLD), offset=0.0)
            pyf = tag("Pay yourself first", GOLD, 26).next_to(cal, DOWN, buff=0.4)
            self.play(FadeIn(pyf), run_time=0.5)
            for k, d in enumerate([13, 27]):
                cal[d].set_fill(GOLD_DARK, 1)
                c = coin(0.15).move_to(cal[d])
                self.add(c)
                self.play(c.animate.move_to(jar.get_center()), lvl.animate.increment_value(0.18), run_time=0.8)
                self.remove(c)
            self.cue("once")
            auto = T("decided once,\nautomatically", 20, MUTED, line_spacing=0.8).next_to(jar, DOWN, buff=0.3)
            self.play(FadeIn(auto), lvl.animate.set_value(0.6), run_time=1.0)
            self.cue("grows")
            self.play(lvl.animate.set_value(0.92), run_time=1.0)
            fill.clear_updaters()
        self.close_principle(cal, jar, fill, pyf, auto)

    def p3(self):
        with self.say("c8_04"):
            self.open_principle(3)
            ax = Axes(x_range=[0, 10, 1], y_range=[0, 10, 1], x_length=4.6, y_length=3.6, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False)).move_to(STAGE + RIGHT * 0.6 + 0.5 * UP)
            xl = T("risk", 22, MUTED).next_to(ax.x_axis, DOWN, buff=0.15)
            yl = T("potential return", 22, MUTED).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.15)
            rng = np.random.default_rng(5)
            dots = VGroup()
            for x in np.linspace(1, 9, 9):
                lo, hi = x * 0.8 - x * 0.45, x * 0.8 + x * 0.25
                dots.add(Line(ax.c2p(x, max(0.2, lo)), ax.c2p(x, min(9.8, hi + 1))).set_stroke(interpolate_color(ManimColor(BLUE), ManimColor(ORANGE), x / 9), 10, 0.8))
            self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.7)
            self.play_to("potential", LaggedStart(*[Create(d) for d in dots], lag_ratio=0.1), offset=0.3)
            note = T("wider range of outcomes", 20, ORANGE).next_to(dots[-1], UP, buff=0.1)
            self.play(FadeIn(note), run_time=0.4)
            qs = VGroup(T("How could this go wrong?", 26, WHITE_), T("How much could I lose?", 26, WHITE_), T("Could I live with that?", 26, GOLD))
            qs.arrange(DOWN, buff=0.25, aligned_edge=LEFT).to_edge(LEFT, buff=0.75).set_y(-2.15)
            for q, w in zip(qs, ["wrong", "lose", "live"]):
                self.play_to(w, FadeIn(q, shift=0.2 * LEFT), offset=0.0)
            self.cue("explain")
            slow = tag("Can't explain it simply? Slow down.", ORANGE, 24).move_to(STAGE + RIGHT * 0.6 + 2.6 * DOWN)
            self.play(FadeIn(slow, shift=0.2 * UP), run_time=0.6)
        self.close_principle(ax, xl, yl, dots, note, qs, slow)

    def p4(self):
        with self.say("c8_05"):
            self.open_principle(4)
            ax = Axes(x_range=[0, 48, 12], y_range=[0, 1, 0.5], x_length=5.8, y_length=2.8, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False)).move_to(STAGE + 0.3 * UP)
            em = ax.plot(lambda t: 0.08 + 0.9 * np.exp(-t / 9) * (0.75 + 0.25 * np.cos(t * 0.9)), x_range=[0, 48], color=ORANGE, stroke_width=5)
            el = T("emotional intensity", 20, ORANGE).next_to(ax.c2p(0, 1), RIGHT, buff=0.2)
            xl = VGroup(T("now", 20, MUTED).next_to(ax.c2p(0, 0), DOWN, buff=0.15), T("48 hours", 20, MUTED).next_to(ax.c2p(48, 0), DOWN, buff=0.15))
            fe = VGroup(tag("Fear", BLUE, 24), tag("Excitement", ORANGE, 24)).arrange(RIGHT, buff=0.4).move_to(STAGE + 2.4 * UP)
            self.play_to("Fear", FadeIn(fe, shift=0.2 * DOWN), offset=0.0)
            self.cue("waiting")
            self.play(Create(ax), FadeIn(xl), FadeIn(el), run_time=0.6)
            self.cue("forty")
            ring = VGroup(Circle(0.55).set_stroke(GRID, 8), Arc(radius=0.55, start_angle=PI / 2, angle=-TAU).set_stroke(GOLD, 8), T("48h", 24, GOLD, weight=BOLD))
            ring.move_to(STAGE + RIGHT * 2.8 + 2.4 * UP)
            self.play(Create(em), Create(ring[0]), Create(ring[1]), FadeIn(ring[2]), run_time=2.2, rate_func=linear)
            self.cue("survive")
            ok = tag("good decisions survive the wait", GOLD, 24).move_to(STAGE + 2.2 * DOWN)
            self.play(FadeIn(ok, shift=0.2 * UP), run_time=0.6)
        self.close_principle(ax, em, el, xl, fe, ring, ok)

    def p5(self):
        with self.say("c8_06"):
            self.open_principle(5)
            sh = icon_shield(BLUE).scale(2.0).move_to(STAGE + LEFT * 1.0)
            self.play(DrawBorderThenFill(sh), run_time=1.0)
            g = T("3–6 months of essential expenses", 26, WHITE_, weight=SEMIBOLD).next_to(sh, DOWN, buff=0.35)
            gl = T("a common guideline · depends on your situation", 18, MUTED).next_to(g, DOWN, buff=0.12)
            self.play_to("three", FadeIn(g), offset=0.0)
            self.play(FadeIn(gl), run_time=0.4)
            self.cue("psychological")
            calm = Person(BLUE, mood="smile").scale(0.6).next_to(sh, RIGHT, buff=0.3)
            self.play(FadeIn(calm), run_time=0.5)
            self.cue("surprise")
            bill = VGroup(RoundedRectangle(width=1.2, height=0.75, corner_radius=0.08).set_fill(ORANGE, 1).set_stroke(width=0), T("BILL", 20, WHITE_, weight=BOLD))
            bill[1].move_to(bill[0])
            bill.move_to(STAGE + LEFT * 6.0 + UP * 1.5)
            self.play(bill.animate.move_to(sh.get_left() + LEFT * 0.4), run_time=0.7, rate_func=rush_into)
            self.sfx("hit", -10)
            self.play(bill.animate.shift(LEFT * 1.5 + UP * 1.2).rotate(1.2).set_opacity(0), Indicate(sh, scale_factor=1.06, color=BLUE), run_time=0.8)
            nope = VGroup(T("no forced debt", 22, MUTED), T("no panic selling", 22, MUTED)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(calm, RIGHT, buff=0.3)
            self.play(FadeIn(nope), run_time=0.6)
        self.close_principle(sh, g, gl, calm, bill, nope)

    def p6(self):
        with self.say("c8_07"):
            self.open_principle(6)
            rng = np.random.default_rng(31)
            n = 400
            steps = rng.normal(0.004, 0.07, n)
            ys = np.cumsum(steps)
            ax = Axes(x_range=[0, n, 50], y_range=[ys.min() - 0.2, ys.max() + 0.2, 1], x_length=5.6, y_length=3.4, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False)).move_to(STAGE + 0.2 * UP)
            line = VMobject().set_points_as_corners([ax.c2p(i, y) for i, y in enumerate(ys)]).set_stroke(GOLD, 2.5)
            self.add(ax)
            self.camera.frame.save_state()
            self.play(self.cam_anim(ax.c2p(40, ys[40]), 2.2), FadeIn(ax), run_time=0.8)
            self.play(Create(line), run_time=2.0, rate_func=linear)
            nz = T("noise", 10, ORANGE, weight=BOLD).move_to(ax.c2p(40, ys[40] + 0.5))
            self.play_to("noise", FadeIn(nz), offset=0.1)
            self.cue("signal")
            self.play(Restore(self.camera.frame), FadeOut(nz), run_time=1.6)
            trend = DashedLine(ax.c2p(0, ys[0]), ax.c2p(n, ys[-1])).set_stroke(GOLD_LIGHT, 3)
            sl = T("signal", 24, GOLD_LIGHT, weight=BOLD).next_to(trend.get_end(), UP, buff=0.15).shift(0.4 * LEFT)
            self.play(Create(trend), FadeIn(sl), run_time=0.8)
            self.cue("shrink")
            dip = int(np.argmin(ys[100:300])) + 100
            c = Circle(0.25).set_stroke(ORANGE, 3).move_to(ax.c2p(dip, ys[dip]))
            cl = T("felt catastrophic", 18, ORANGE).next_to(c, DOWN, buff=0.1)
            self.play(Create(c), FadeIn(cl), run_time=0.6)
        self.close_principle(ax, line, trend, sl, c, cl)

    def p7(self):
        with self.say("c8_08"):
            self.open_principle(7)
            car = icon_car(GOLD).scale(1.0).move_to(STAGE + UP * 1.0)
            spot = glow(car, GOLD_LIGHT, 1.6, 10, 0.3)
            seen = T("what you see", 22, GOLD).next_to(car, UP, buff=0.3)
            water = Line(STAGE + LEFT * 3.2 + 0.1 * DOWN, STAGE + RIGHT * 3.2 + 0.1 * DOWN).set_stroke(MUTED, 2)
            self.play_to("spending", FadeIn(spot), FadeIn(car, shift=0.3 * RIGHT), FadeIn(seen), offset=0.0)
            self.play(Create(water), run_time=0.5)
            hidden = VGroup(tag("loan", ORANGE, 24), tag("savings?", MUTED, 24), tag("stress", ORANGE, 24)).arrange(RIGHT, buff=0.35).move_to(STAGE + DOWN * 1.0)
            self.play_to("debts", FadeIn(hidden[0], shift=0.2 * UP), offset=0.0)
            self.play_to("savings", FadeIn(hidden[1], shift=0.2 * UP), offset=0.0)
            self.play_to("stress", FadeIn(hidden[2], shift=0.2 * UP), offset=0.0)
            self.cue("highlight")
            hr = VGroup(*[VGroup(RoundedRectangle(width=1.1, height=1.25, corner_radius=0.05).set_fill(WHITE_, 1).set_stroke(width=0),
                                 Rectangle(width=0.95, height=0.85).set_fill(c, 1).set_stroke(width=0).shift(0.1 * UP)).rotate(a)
                         for c, a in [(BLUE, 0.15), (GOLD, -0.1), (ORANGE, 0.05)]]).arrange(RIGHT, buff=-0.15).move_to(STAGE + DOWN * 2.4)
            hl = T("highlight reel", 20, MUTED).next_to(hr, RIGHT, buff=0.3)
            self.play(LaggedStart(*[FadeIn(x, shift=0.2 * UP) for x in hr], lag_ratio=0.15), FadeIn(hl), run_time=0.8)
        self.close_principle(car, spot, seen, water, hidden, hr, hl)

    def p8(self):
        with self.say("c8_09"):
            self.open_principle(8)
            blocks = VGroup()
            defs = [("Income", "money flowing in", BLUE), ("Assets", "what you own of value", GOLD),
                    ("Liabilities", "what you owe", ORANGE), ("Net worth", "assets − liabilities", GOLD_LIGHT)]
            for name, d, c in defs:
                b = RoundedRectangle(width=5.6, height=0.95, corner_radius=0.14).set_fill(PANEL, 1).set_stroke(c, 2)
                nm = T(name, 28, c, weight=BOLD).move_to(b.get_left() + RIGHT * 1.15)
                dd = T(d, 22, MUTED).next_to(nm, RIGHT, buff=0.35).align_to(b, RIGHT).shift(0.3 * LEFT)
                blocks.add(VGroup(b, nm, dd))
            blocks.arrange(DOWN, buff=0.25).move_to(STAGE + 0.1 * UP)
            for blk, w in zip(blocks, ["Income", "Assets", "Liabilities", "net"]):
                self.play_to(w, FadeIn(blk, shift=0.2 * LEFT), nth=2, offset=0.0)
        self.close_principle(blocks)
        with self.say("c8_10"):
            ttl = T("Example balance sheet", 30, WHITE_, weight=BOLD).move_to([3.4, 3.1, 0])
            self.play(FadeIn(ttl), run_time=0.5)
            s = 4.3 / 540000
            base_y = -2.9
            ax_l = Line([-6.2, base_y, 0], [5.4, base_y, 0]).set_stroke(GREY_, 2)
            house = bar(500000 * s, 1.6, GOLD).move_to([-4.6, base_y, 0], aligned_edge=DOWN)
            carb = bar(40000 * s, 1.6, GOLD_LIGHT).next_to(house, UP, buff=0)
            mort = bar(460000 * s, 1.6, ORANGE).move_to([-1.2, base_y, 0], aligned_edge=DOWN)
            debt = bar(45000 * s, 1.6, RED_).next_to(mort, UP, buff=0)
            hl = T("House\n$500k", 22, DEEP, weight=BOLD, line_spacing=0.8).move_to(house)
            cl = T("Car $40k", 18, WHITE_).next_to(carb, RIGHT, buff=0.15)
            ml = T("Mortgage\n$460k", 22, DEEP, weight=BOLD, line_spacing=0.8).move_to(mort)
            dl = T("Car + cards\n$45k", 18, WHITE_, line_spacing=0.8).next_to(debt, RIGHT, buff=0.15)
            at = T("Assets", 26, GOLD, weight=SEMIBOLD).next_to(house, DOWN, buff=0.15)
            lt = T("Liabilities", 26, ORANGE, weight=SEMIBOLD).next_to(mort, DOWN, buff=0.15)
            self.play(Create(ax_l), FadeIn(at), FadeIn(lt), run_time=0.5)
            self.play_to("house", GrowFromEdge(house, DOWN), FadeIn(hl), offset=0.8)
            self.play_to("car", GrowFromEdge(carb, DOWN), FadeIn(cl), offset=0.4)
            self.play_to("Impressive", Indicate(VGroup(house, carb), color=GOLD_LIGHT, scale_factor=1.02), offset=0.0)
            self.play_to("mortgage", GrowFromEdge(mort, DOWN), FadeIn(ml), offset=0.0)
            self.play_to("cards", GrowFromEdge(debt, DOWN), FadeIn(dl), offset=0.0)
            self.cue("net")
            nw = bar(35000 * s, 1.6, GOLD_LIGHT).move_to([3.4, base_y, 0], aligned_edge=DOWN)
            eq = VGroup(T("Net worth", 26, GOLD_LIGHT, weight=SEMIBOLD), Money(0, 54, GOLD_LIGHT)).arrange(DOWN, buff=0.15).next_to(nw, UP, buff=0.4)
            nwl = T("$540k − $505k", 22, MUTED).next_to(nw, DOWN, buff=0.15)
            self.add(eq)
            self.play(GrowFromEdge(nw, DOWN), eq[1].to(35000), FadeIn(eq[0]), FadeIn(nwl), run_time=1.4)
            self.cue("automatically")
            msg = T("High income + expensive\nthings ≠ wealth", 30, WHITE_, weight=SEMIBOLD, line_spacing=0.85).next_to(ttl, DOWN, buff=0.35)
            self.play(FadeIn(msg), run_time=0.6)
        self.play(FadeOut(VGroup(ttl, ax_l, house, carb, mort, debt, hl, cl, ml, dl, at, lt, nw, eq, nwl, msg)), run_time=0.5)

    def p9(self):
        with self.say("c8_11"):
            self.open_principle(9)
            belt = Line(STAGE + LEFT * 3.0 + 0.6 * DOWN, STAGE + RIGHT * 3.0 + 0.6 * DOWN).set_stroke(GREY_, 6)
            rollers = VGroup(*[Circle(0.16).set_stroke(GREY_, 3).move_to(belt.point_from_proportion(k / 6) + DOWN * 0.22) for k in range(7)])
            parts = VGroup(tag("automatic transfers", GOLD, 22), tag("spending limits", GOLD, 22), tag("regular check-ins", GOLD, 22))
            parts.arrange(DOWN, buff=0.25).move_to(STAGE + 1.6 * UP)
            self.play(Create(belt), FadeIn(rollers), run_time=0.7)
            self.cue("system")
            box = coin(0.3).move_to(belt.get_start() + UP * 0.35)
            self.add(box)
            self.play(box.animate.move_to(belt.get_end() + UP * 0.35), *[Rotate(r, -TAU) for r in rollers], run_time=2.2, rate_func=linear)
            for w, p in zip(["Automatic", "limits", "check"], parts):
                self.play_to(w, FadeIn(p, shift=0.2 * DOWN), offset=0.0)
            self.cue("willpower")
            wp = T("works even when motivation doesn't", 24, MUTED).move_to(STAGE + 2.0 * DOWN)
            self.play(FadeIn(wp), *[Rotate(r, -TAU) for r in rollers], run_time=1.0)
        self.close_principle(belt, rollers, box, parts, wp)

    def p10(self):
        with self.say("c8_12"):
            self.open_principle(10)
            ax = Axes(x_range=[0, 30, 5], y_range=[0, 10, 2], x_length=6.0, y_length=3.6, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False)).move_to(STAGE + 0.4 * UP)
            xl = T("years", 20, MUTED).next_to(ax.x_axis, DOWN, buff=0.15)
            self.play(Create(ax), FadeIn(xl), run_time=0.6)
            self.cue("durable")
            steady = ax.plot(lambda t: 0.3 + 9.0 * ((1.06 ** t - 1) / (1.06 ** 30 - 1)), x_range=[0, 30], color=GOLD, stroke_width=5)
            ingredients = VGroup(tag("steady saving"), tag("reasonable risks"), tag("diversification"), tag("flexibility")).arrange_in_grid(2, 2, buff=0.2).move_to(STAGE + 2.4 * DOWN)
            self.play(LaggedStart(*[FadeIn(i, shift=0.15 * UP) for i in ingredients], lag_ratio=0.3), run_time=1.6)
            self.cue("thirty")
            perfect = ax.plot(lambda t: 0.3 + 0.9 * t, x_range=[0, 3], color=ORANGE, stroke_width=5)
            self.play(Create(steady), run_time=2.0)
            sl = T("a plan you stick to for 30 years", 20, GOLD).next_to(ax.c2p(30, 9.3), LEFT, buff=0.15).shift(0.3 * UP)
            self.play(FadeIn(sl), run_time=0.4)
            self.play_to("abandon", Create(perfect), offset=0.0)
            x_ = VGroup(Line(UL * 0.15, DR * 0.15), Line(UR * 0.15, DL * 0.15)).set_stroke(ORANGE, 5).move_to(ax.c2p(3, 3.0))
            pl = T("“perfect” plan,\nabandoned in year 3", 20, ORANGE, line_spacing=0.8).next_to(ax.c2p(2, 8.5), RIGHT, buff=0)
            self.play(Create(x_), FadeIn(pl), run_time=0.6)
        self.close_principle(ax, xl, steady, ingredients, perfect, sl, x_, pl)

    def outro(self):
        with self.say("c8_13"):
            self.play(FadeOut(self.prog), run_time=0.4)
            card = Panel(10.5, 4.2, "General principles · not personalised advice", ORANGE)
            pro = Person(BLUE, mood="smile").scale(0.9).move_to(card.box.get_left() + RIGHT * 1.6 + 0.2 * DOWN)
            items = VGroup(T("Large investments", 28, WHITE_), T("Retirement planning", 28, WHITE_), T("Managing serious debt", 28, WHITE_)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            items.move_to(card.box.get_center() + RIGHT * 0.6 + 0.1 * DOWN)
            arrow = T("→ a qualified, independent professional", 26, GOLD, weight=SEMIBOLD).next_to(card, DOWN, buff=0.35)
            self.play(FadeIn(card, shift=0.2 * UP), run_time=0.7)
            self.play_to("investments", FadeIn(items[0]), FadeIn(pro, shift=0.2 * UP), offset=0.0)
            self.play_to("retirement", FadeIn(items[1]), offset=0.0)
            self.play_to("debt", FadeIn(items[2]), offset=0.0)
            self.play_to("professional", FadeIn(arrow, shift=0.2 * UP), offset=0.0)
        with self.say("c8_14"):
            self.clear_all(run_time=0.6)
            labels = ["Income", "Spending", "Saving", "Investing", "Time", "Risk", "Behaviour"]
            rng = np.random.default_rng(4)
            pcs = VGroup(*[tag(l, GOLD if l == "Behaviour" else MUTED, 26).move_to([rng.uniform(-5.5, 5.5), rng.uniform(-3, 3), 0]) for l in labels])
            self.play(LaggedStart(*[FadeIn(p, scale=0.6) for p in pcs], lag_ratio=0.1), run_time=1.2)
            self.cue("together")
            pos = [3.0 * np.array([np.cos(a), 0.75 * np.sin(a), 0]) for a in np.linspace(PI / 2, PI / 2 + TAU, 7, endpoint=False)]
            self.play(*[p.animate.move_to(q) for p, q in zip(pcs, pos)], run_time=1.4)
            self.play(pcs[-1].animate.move_to(ORIGIN).scale(1.3), run_time=0.8)
