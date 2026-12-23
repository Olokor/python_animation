import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *


def phone_frame(w=3.0, h=5.6):
    body = RoundedRectangle(width=w, height=h, corner_radius=0.35).set_fill(DEEP, 1).set_stroke(GREY_, 4)
    screen = RoundedRectangle(width=w - 0.25, height=h - 0.3, corner_radius=0.25).set_fill(NAVY_2, 1).set_stroke(width=0)
    notch = RoundedRectangle(width=0.8, height=0.14, corner_radius=0.07).set_fill(DEEP, 1).set_stroke(width=0).move_to(screen.get_top() + 0.2 * DOWN)
    return VGroup(body, screen, notch)


def ui_button(text, color=GOLD, w=2.2, h=0.55, tc=DEEP, size=22):
    r = RoundedRectangle(width=w, height=h, corner_radius=h / 2).set_fill(color, 1).set_stroke(width=0)
    return VGroup(r, T(text, size, tc, weight=BOLD).move_to(r))


class Ch03(DocScene):
    CHAPTER = "ch03"

    def construct(self):
        self.chapter_card(3, "The Psychology of Spending")
        self.impulse()
        self.present_bias()
        self.status()
        self.creep()
        self.industry()
        self.end_chapter()

    # ─────────────────────────────────────────────────────────────────────
    def impulse(self):
        with self.say("c3_01"):
            tired = Person(JORDAN_C, mood="worry").move_to(LEFT * 4.6 + 0.8 * DOWN)
            night = kicker("9:47 PM · after a long day", 20, MUTED).to_edge(UP, buff=0.6)
            self.play(FadeIn(tired, shift=0.3 * UP), FadeIn(night), run_time=1.0)
            ph = phone_frame().move_to(0.25 * UP).scale(0.95)
            scr = ph[1]
            prod = VGroup(RoundedRectangle(width=2.3, height=1.9, corner_radius=0.15).set_fill(PANEL, 1).set_stroke(PANEL_EDGE, 1.5),
                          icon_watch().scale(0.75))
            prod[1].move_to(prod[0])
            prod.move_to(scr.get_top() + 1.5 * DOWN)
            name = T("Smart Watch Pro", 22, WHITE_, weight=SEMIBOLD).next_to(prod, DOWN, buff=0.2)
            price = T("$249", 30, GOLD, weight=BOLD).next_to(name, DOWN, buff=0.1)
            btn = ui_button("Buy now").next_to(price, DOWN, buff=0.3)
            self.play_to("app", FadeIn(ph, shift=0.4 * UP), offset=0.3)
            self.play(LaggedStart(FadeIn(prod), FadeIn(name), FadeIn(price), FadeIn(btn, scale=0.8), lag_ratio=0.2), run_time=1.0)
            self.cue("ninety")
            secs = ValueTracker(0)
            clock = always_redraw(lambda: T(f"0:{int(secs.get_value()):02d}" if secs.get_value() < 60 else f"1:{int(secs.get_value()) - 60:02d}",
                                            30, MUTED, weight=SEMIBOLD).next_to(ph, DOWN, buff=0.25))
            self.add(clock)
            self.play(secs.animate.set_value(88), run_time=1.6, rate_func=linear)
            ring = Circle(0.4).set_stroke(WHITE_, 4).move_to(btn)
            self.sfx("click", -6)
            self.play(btn.animate.scale(0.9), FadeIn(ring), run_time=0.15)
            self.play(btn.animate.scale(1 / 0.9), ring.animate.scale(2).set_opacity(0), run_time=0.3)
            done = VGroup(Circle(0.45).set_fill("#3E8E6A", 1).set_stroke(width=0),
                          VMobject().set_points_as_corners([[-0.2, 0, 0], [-0.05, -0.15, 0], [0.22, 0.15, 0]]).set_stroke(WHITE_, 6))
            done_t = T("Order placed", 24, WHITE_, weight=SEMIBOLD)
            dg = VGroup(done, done_t).arrange(DOWN, buff=0.2).move_to(scr)
            self.play(FadeOut(VGroup(prod, name, price, btn)), FadeIn(dg, scale=0.8), tired.mood("big"), run_time=0.6)
            clock.clear_updaters()
            # feeling meter
            meter_bg = RoundedRectangle(width=0.5, height=3.6, corner_radius=0.25).set_fill(NAVY_2, 1).set_stroke(PANEL_EDGE, 2).move_to(RIGHT * 3.8)
            lev = ValueTracker(0.05)
            meter = always_redraw(lambda: RoundedRectangle(width=0.42, height=max(0.05, 3.5 * lev.get_value()), corner_radius=0.2)
                                  .set_fill(interpolate_color(ManimColor(BLUE), ManimColor(GOLD), lev.get_value()), 1).set_stroke(width=0)
                                  .move_to(meter_bg.get_bottom() + UP * (0.05 + 1.75 * lev.get_value())))
            ml = T("Good feeling", 22, MUTED).next_to(meter_bg, DOWN, buff=0.2)
            self.add(meter_bg, meter, ml)
            self.play(lev.animate.set_value(0.92), run_time=0.8, rate_func=rush_from)
            self.cue("fade")
            truck = VGroup(RoundedRectangle(width=1.2, height=0.6, corner_radius=0.08).set_fill(MUTED, 1).set_stroke(width=0),
                           T("in transit", 16, DEEP, weight=BOLD)).arrange(ORIGIN)
            truck[1].move_to(truck[0])
            truck.next_to(meter_bg, RIGHT, buff=0.6)
            self.play(lev.animate.set_value(0.25), tired.mood("flat"), FadeIn(truck, shift=0.3 * RIGHT), run_time=2.0)
            self.cue("Why")
            q = H("Why?", 64, GOLD).move_to(LEFT * 4.6 + 2.3 * UP)
            self.play(FadeIn(q, scale=1.2), run_time=0.6)
            meter.clear_updaters()
        self.imp_g = VGroup(tired, night, ph, dg, clock, meter_bg, meter, ml, truck, q)

        with self.say("c3_02"):
            self.play(FadeOut(self.imp_g), run_time=0.7)
            # neurons
            rng = np.random.default_rng(12)
            pts = [np.array([rng.uniform(-6, 6), rng.uniform(-3, 3), 0]) for _ in range(26)]
            edges = VGroup()
            for i, p in enumerate(pts):
                for jx in range(i + 1, len(pts)):
                    if np.linalg.norm(p - pts[jx]) < 2.4:
                        edges.add(Line(p, pts[jx]).set_stroke(BLUE, 1.5, 0.35))
            nodes = VGroup(*[Dot(p, radius=0.06, color=MUTED) for p in pts])
            net = VGroup(edges, nodes).set_opacity(0.6)
            self.play(FadeIn(net, lag_ratio=0.02), run_time=1.0)
            dop = H("Dopamine", 72, WHITE_)
            self.play_to("dopamine", FadeIn(dop, scale=1.1), offset=0.2)
            self.cue("pleasure")
            pl = T("“the pleasure chemical”", 36, MUTED).next_to(dop, DOWN, buff=0.35)
            self.play(FadeIn(pl), run_time=0.6)
            self.cue("oversimplification")
            st = Line(pl.get_left(), pl.get_right()).set_stroke(ORANGE, 5)
            self.play(Create(st), run_time=0.5)
            self.cue("anticipation")
            three = VGroup(pill("Anticipation", GOLD, 28), pill("Wanting", GOLD, 28), pill("Learning", GOLD, 28)).arrange(RIGHT, buff=0.5).next_to(pl, DOWN, buff=0.7)
            pulses = []
            for i, w in enumerate(["anticipation", "wanting", "learning"]):
                self.play_to(w, FadeIn(three[i], shift=0.2 * UP), offset=0.15)
                sp, sa = burst(three[i].get_center(), GOLD_LIGHT, 12, 0.8, seed=i)
                self.add(sp)
                self.play(sa, run_time=0.4)
                self.remove(sp)
            self.cue("itself")
            self.play(net.animate.set_opacity(0.25), run_time=0.8)
        self.dop_g = VGroup(net, dop, pl, st, three)

        with self.say("c3_03"):
            self.play(FadeOut(self.dop_g), run_time=0.6)
            ch = Chart([0, 10, 1], [0, 1, 0.5], 9, 3.6, x_labels=[], y_labels=[], grid=False, y_title="Excitement (schematic)").shift(0.6 * UP)
            f = lambda x: 0.12 + 0.75 * np.exp(-((x - 5.2) ** 2) / 4.5) * (1 if x < 7 else np.exp(-(x - 7) * 0.9) * 1.0) + 0.1 * (x > 7.2)
            g = ch.line(lambda x: min(0.98, 0.1 + 0.8 * np.exp(-((x - 5.0) ** 2) / 5.0)) if x < 7 else 0.1 + 0.8 * np.exp(-4 / 5.0) * np.exp(-(x - 7) * 1.4) + 0.08,
                        [0, 10], GOLD, 6)
            evs = [("Browse", 1.2), ("Add to cart", 3.4), ("Waiting", 5.2), ("It arrives", 7.2), ("Owning it", 9.0)]
            ev = VGroup()
            for name, x in evs:
                d = Dot(ch.c2p(x, 0), radius=0.07, color=MUTED)
                l = T(name, 22, MUTED).next_to(d, DOWN, buff=0.2)
                ev.add(VGroup(d, l))
            self.play(FadeIn(ch), LaggedStart(*[FadeIn(e) for e in ev], lag_ratio=0.12), run_time=1.0)
            self.play_to("owning", Create(g), offset=0.2)
            hook = T("the hook", 26, GOLD_LIGHT, weight=SEMIBOLD).next_to(ch.c2p(5.0, 0.92), UP, buff=0.1)
            self.play_to("hook", FadeIn(hook, shift=0.15 * DOWN), offset=0.1)
            self.cue("fades")
            fd = Arrow(ch.c2p(7.4, 0.55), ch.c2p(8.6, 0.25), buff=0, color=ORANGE, stroke_width=5)
            self.play(GrowArrow(fd), run_time=0.6)
            self.cue("loop")
            loop = Circle(0.6).set_stroke(GOLD, 3).next_to(ch, RIGHT, buff=-0.2).shift(0.5 * DOWN)
            ar = Arrow(loop.point_at_angle(0.3), loop.point_at_angle(0.0), buff=0, color=GOLD, max_tip_length_to_length_ratio=0.9, stroke_width=4)
            dot = Dot(color=GOLD_LIGHT, radius=0.08).move_to(loop.point_at_angle(PI / 2))
            self.play(Create(loop), FadeIn(dot), run_time=0.6)
            self.play(MoveAlongPath(dot, loop), run_time=1.4, rate_func=linear)
        self.loop_g = VGroup(ch, g, ev, hook, fd, loop, dot)

    # ─────────────────────────────────────────────────────────────────────
    def present_bias(self):
        with self.say("c3_04"):
            self.play(FadeOut(self.loop_g), run_time=0.6)
            title = T("Present bias", 44, WHITE_, weight=BOLD).to_edge(UP, buff=0.6)
            self.play(FadeIn(title, shift=0.2 * DOWN), run_time=0.6)
            now = VGroup(cash_bundle("$100", 2.2), T("Today", 28, GOLD, weight=SEMIBOLD))
            now[1].next_to(now[0], DOWN, buff=0.3)
            now.move_to(LEFT * 3.4 + 0.3 * DOWN)
            later = VGroup(cash_bundle("$120", 2.2), T("In one year", 28, MUTED, weight=SEMIBOLD))
            later[1].next_to(later[0], DOWN, buff=0.3)
            later.move_to(RIGHT * 3.6 + 0.3 * DOWN)
            road = VGroup(Line(LEFT * 1.6 + 2.2 * DOWN, RIGHT * 1.6 + 0.5 * UP), Line(LEFT * 0.6 + 2.2 * DOWN, RIGHT * 2.2 + 0.5 * UP)).set_stroke(GREY_, 2)
            self.play_to("today", FadeIn(now, scale=1.1), offset=0.3)
            self.play_to("hundred", FadeIn(later, scale=0.9), nth=2, offset=0.3)
            self.play(later.animate.scale(0.6).set_opacity(0.55).shift(0.6 * UP), now.animate.scale(1.12), run_time=1.2)
            better = T("objectively better", 22, GOLD_LIGHT).next_to(later, UP, buff=0.25)
            self.play_to("better", FadeIn(better), offset=0.2)
            self.cue("uncertain")
            anc = VGroup(Person(MUTED, mood="flat").scale(0.6), T("an uncertain world", 22, MUTED)).arrange(DOWN, buff=0.15).move_to(DOWN * 2.6)
            self.play(FadeIn(anc, shift=0.2 * UP), run_time=0.7)
            self.cue("one")
            btn = ui_button("1-Click Buy", ORANGE, 3.0, 0.75, WHITE_, 28).move_to(DOWN * 2.6)
            self.play(FadeOut(anc), FadeIn(btn, scale=1.2), run_time=0.6)
            self.cue("drain")
            drain = VGroup(*[coin(0.14).move_to(btn.get_center() + UP * 0.1) for _ in range(6)])
            self.play(LaggedStart(*[c.animate.shift(DOWN * 1.4 + RIGHT * np.random.uniform(-1, 1)).set_opacity(0) for c in drain], lag_ratio=0.12), run_time=1.2)
            self.remove(drain)
        self.pb_g = VGroup(title, now, later, better, btn)

    def status(self):
        with self.say("c3_05"):
            self.play(FadeOut(self.pb_g), run_time=0.6)
            ph = icon_phone(GOLD).scale(1.5)
            self.play(FadeIn(ph, scale=0.8), run_time=0.7)
            self.cue("says")
            bub = VGroup(RoundedRectangle(width=3.4, height=1.0, corner_radius=0.3).set_fill(WHITE_, 1).set_stroke(width=0),
                         Triangle(fill_opacity=1, color=WHITE_).scale(0.18).rotate(PI))
            bub[1].next_to(bub[0], DOWN, buff=-0.05).shift(LEFT * 0.8)
            bt = T("I'm doing well.", 28, DEEP, weight=SEMIBOLD).move_to(bub[0])
            bg = VGroup(bub, bt).next_to(ph, UR, buff=0.1)
            self.play(FadeIn(bg, scale=0.6, shift=0.2 * DOWN), run_time=0.7)
        with self.say("c3_06"):
            self.play(VGroup(ph, bg).animate.scale(0.6).to_edge(RIGHT, buff=1.2).shift(1.5 * UP), run_time=0.8)
            book = VGroup(RoundedRectangle(width=2.2, height=2.9, corner_radius=0.08).set_fill("#2B2F45", 1).set_stroke(GOLD_DARK, 2),
                          T("The Theory of\nthe Leisure Class", 20, GOLD_LIGHT, font=SERIF, line_spacing=0.8),
                          T("Thorstein Veblen · 1899", 16, MUTED))
            book[1].move_to(book[0]).shift(0.3 * UP)
            book[2].next_to(book[1], DOWN, buff=0.4)
            book.move_to(LEFT * 4.2 + 0.4 * UP)
            self.play_to("Veblen", FadeIn(book, shift=0.3 * RIGHT), offset=0.1)
            cc = H("Conspicuous consumption", 46, GOLD).move_to(RIGHT * 1.2 + 0.2 * DOWN)
            self.play_to("conspicuous", FadeIn(cc, shift=0.2 * UP), offset=0.3)
            sub = T("spending that's meant to be seen", 28, MUTED).next_to(cc, DOWN, buff=0.25)
            self.play(FadeIn(sub), run_time=0.6)
            self.cue("car")
            lot = VGroup(*[Rectangle(width=1.6, height=0.9).set_stroke(GREY_, 2).set_fill(opacity=0) for _ in range(4)]).arrange(RIGHT, buff=0).move_to(DOWN * 2.5 + RIGHT * 1.2)
            car = icon_car(GOLD).scale(0.6).move_to(lot[1])
            eyes = VGroup(*[T("👀" if False else "◉", 20, MUTED).next_to(lot[i], DOWN, buff=0.15) for i in (0, 2, 3)])
            self.play(Create(lot), FadeIn(car, shift=0.4 * RIGHT), run_time=0.9)
            spot = glow(car, GOLD_LIGHT, 1.2, 10, 0.3)
            self.play(FadeIn(spot), run_time=0.5)
        self.st_g = VGroup(ph, bg, book, cc, sub, lot, car, spot)

        with self.say("c3_07"):
            self.play(FadeOut(self.st_g), run_time=0.6)
            houses = VGroup(*[icon_house(MUTED).scale(0.75) for _ in range(5)]).arrange(RIGHT, buff=0.9).shift(0.5 * UP)
            street = Line(LEFT * 7, RIGHT * 7).set_stroke(GREY_, 2).next_to(houses, DOWN, buff=0.15)
            lab = T("Dutch Postcode Lottery", 24, MUTED).to_edge(UP, buff=0.6)
            self.play(LaggedStart(*[FadeIn(h, shift=0.2 * UP) for h in houses], lag_ratio=0.1), Create(street), FadeIn(lab), run_time=1.0)
            self.cue("won")
            win = houses[2]
            sp, sa = burst(win.get_center(), GOLD_LIGHT, 20, 1.3, seed=3)
            self.add(sp)
            self.sfx("chime", -8)
            self.play(win.animate.set_color(GOLD), sa, run_time=0.8)
            self.remove(sp)
            wt = tag("Winner", GOLD).next_to(win, UP, buff=0.25)
            self.play(FadeIn(wt), run_time=0.4)
            self.cue("car")
            cars = VGroup(*[icon_car(c).scale(0.4).next_to(houses[i], DOWN, buff=0.45) for i, c in [(1, JORDAN_C), (3, "#C98A6B")]])
            self.play(LaggedStart(*[FadeIn(c, shift=0.5 * LEFT) for c in cars], lag_ratio=0.3), run_time=1.0)
            src1 = T("Kuhn, Kooreman, Soetevent & Kapteyn (2011)", 18, MUTED).next_to(street, DOWN, buff=1.1)
            self.play(FadeIn(src1), run_time=0.4)
            self.cue("Canada")
            self.play(FadeOut(VGroup(cars, wt, src1)), lab.animate.become(T("Lottery winners in Canada", 24, MUTED).to_edge(UP, buff=0.6)), win.animate.set_color(MUTED), run_time=0.7)
            self.cue("larger")
            self.play(win.animate.scale(1.35).set_color(GOLD), run_time=0.7)
            self.cue("bankrupt")
            warn = VGroup(*[T("!", 40, ORANGE, weight=BOLD).next_to(houses[i], UP, buff=0.2) for i in (1, 3)])
            self.play(LaggedStart(*[FadeIn(w, scale=1.5) for w in warn], lag_ratio=0.2), houses[1].animate.set_color(ORANGE), houses[3].animate.set_color(ORANGE), run_time=0.8)
            src2 = T("Agarwal, Mikhed & Scholnick (2020)", 18, MUTED).next_to(street, DOWN, buff=1.1)
            self.play(FadeIn(src2), run_time=0.4)
            self.cue("normal")
            nm = H("What changed was what felt normal.", 40, WHITE_).to_edge(DOWN, buff=0.7)
            self.play(FadeIn(nm, shift=0.2 * UP), FadeOut(src2), run_time=0.8)
        self.lot_g = VGroup(houses, street, lab, warn, nm)

    # ─────────────────────────────────────────────────────────────────────
    def creep(self):
        with self.say("c3_08"):
            self.play(FadeOut(self.lot_g), run_time=0.6)
            ch = Chart([0, 10, 2], [0, 120000, 20000], 9.5, 4.6, x_labels=[0, 2, 4, 6, 8, 10], x_title="Years",
                       y_fmt=lambda v: f"${v / 1000:.0f}k").shift(0.2 * DOWN + 0.4 * RIGHT)
            title = T("Lifestyle creep", 40, WHITE_, weight=BOLD).to_edge(UP, buff=0.4)
            self.play(FadeIn(ch), FadeIn(title, shift=0.2 * DOWN), run_time=1.0)
            steps = [(0, 50000), (2, 58000), (4, 68000), (6, 80000), (8, 95000), (10, 95000)]

            def step_path(vals, shift_y=0):
                pts = []
                for (x0, y0), (x1, _) in zip(vals[:-1], vals[1:]):
                    pts += [ch.c2p(x0, y0 + shift_y), ch.c2p(x1, y0 + shift_y)]
                return VMobject().set_points_as_corners(pts)
            sal = step_path(steps).set_stroke(GOLD, 6)
            spend = step_path([(x + 0.35, y) for x, y in steps[:-1]] + [(10, 95000)], -5500).set_stroke(ORANGE, 6)
            self.play_to("income", Create(sal), offset=0.6, rate_func=linear)
            sl = T("Salary", 24, GOLD, weight=SEMIBOLD).next_to(sal.get_end(), UR, buff=0.1)
            self.play(FadeIn(sl), run_time=0.4)
            self.cue("spending")
            self.play(Create(spend), run_time=2.0, rate_func=linear)
            spl = T("Spending", 24, ORANGE, weight=SEMIBOLD).next_to(spend.get_end(), DR, buff=0.1)
            self.play(FadeIn(spl), run_time=0.4)
        with self.say("c3_09"):
            self.play(Indicate(sal, color=GOLD_LIGHT, scale_factor=1.0), run_time=0.8)
            self.play(Indicate(spend, color=ORANGE, scale_factor=1.0), run_time=0.8)
            self.cue("gap")
            gap = VGroup()
            for (x0, y0), (x1, _) in zip(steps[:-1], steps[1:]):
                gap.add(Polygon(ch.c2p(x0 + 0.35, y0), ch.c2p(x1, y0), ch.c2p(x1, y0 - 5500), ch.c2p(x0 + 0.35, y0 - 5500)).set_fill(GOLD_LIGHT, 0.55).set_stroke(width=0))
            self.play(LaggedStart(*[FadeIn(g) for g in gap], lag_ratio=0.15), self.cam_anim(ch.c2p(5.6, 72000), 11.2), run_time=1.6)
            gl = T("savings: barely moves", 24, GOLD_LIGHT, weight=SEMIBOLD).next_to(ch.c2p(6.5, 62000), DOWN, buff=0.2)
            self.play(FadeIn(gl), run_time=0.6)
            self.cue("moves")
            self.play(Wiggle(gap), run_time=1.0)
        self.creep_g = VGroup(ch, title, sal, spend, sl, spl, gap, gl)

        with self.say("c3_10"):
            self.play(FadeOut(self.creep_g), self.cam_reset_anim(), run_time=0.8)
            tm_base = RoundedRectangle(width=6, height=0.45, corner_radius=0.2).set_fill(NAVY_2, 1).set_stroke(GREY_, 3).shift(1.6 * DOWN)
            rail = Line(tm_base.get_left() + 0.3 * UP, tm_base.get_left() + 0.3 * UP + UP * 1.8 + RIGHT * 0.6).set_stroke(GREY_, 4)
            phase = ValueTracker(0)
            stripes = always_redraw(lambda: VGroup(*[Line(UP * 0.15, DOWN * 0.15).set_stroke(GREY_, 3).move_to(
                tm_base.get_center() + RIGHT * (((k * 0.6 - phase.get_value()) % 5.4) - 2.7)) for k in range(9)]))
            runner = Person(JORDAN_C, mood="flat").scale(0.8).next_to(tm_base, UP, buff=0.0)
            self.add(tm_base, rail, stripes)
            self.play_to("treadmill", FadeIn(VGroup(tm_base, rail)), FadeIn(runner, shift=0.2 * UP), offset=0.2)
            self.add(stripes)
            bob = ValueTracker(0)
            base_y = runner.get_y()
            runner.add_updater(lambda m: m.set_y(base_y + 0.08 * abs(np.sin(bob.get_value()))))
            ups = [("apartment", icon_house(MUTED)), ("car", icon_car(GOLD)), ("phone", icon_phone(GOLD))]
            shown = VGroup()
            for word, ic in ups:
                self.cue(word)
                ic.scale_to_fit_height(0.9).move_to(RIGHT * 7.5 + 1.2 * UP)
                self.add(ic)
                hal = glow(ic, GOLD, 0.9, 8, 0.3)
                self.play(ic.animate.move_to(RIGHT * 1.0 + 1.6 * UP), phase.animate.increment_value(3), bob.animate.increment_value(8),
                          runner.mood("big"), run_time=0.9)
                self.play(ic.animate.move_to(LEFT * 5.6 + 1.2 * UP).set_opacity(0.0), phase.animate.increment_value(5), bob.animate.increment_value(14),
                          runner.mood("flat"), run_time=1.4, rate_func=linear)
                shown.add(ic)
            self.cue("normal")
            nl = T("…then it's just normal", 28, MUTED).move_to(2.9 * UP)
            self.play(FadeIn(nl), phase.animate.increment_value(4), bob.animate.increment_value(10), run_time=1.2, rate_func=linear)
            self.cue("running")
            same = T("Running, but staying in place", 34, GOLD, weight=SEMIBOLD).next_to(tm_base, DOWN, buff=0.5)
            self.play(FadeIn(same, shift=0.2 * UP), phase.animate.increment_value(6), bob.animate.increment_value(16), run_time=max(1.2, self.time_left()), rate_func=linear)
            stripes.clear_updaters()
            runner.clear_updaters()
        self.tm_g = VGroup(tm_base, rail, stripes, runner, shown, nl, same)

    def industry(self):
        with self.say("c3_11"):
            self.play(FadeOut(self.tm_g), run_time=0.6)
            t = T("Built around your instincts", 38, WHITE_, weight=BOLD).to_edge(UP, buff=0.5)
            self.play(FadeIn(t, shift=0.2 * DOWN), run_time=0.6)
            p1 = Panel(5.6, 2.2)
            ban = VGroup(RoundedRectangle(width=4.6, height=0.8, corner_radius=0.12).set_fill(ORANGE, 1).set_stroke(width=0),
                         T("LIMITED TIME · 40% OFF", 24, WHITE_, weight=BOLD))
            ban[1].move_to(ban[0])
            ban.move_to(p1)
            p1.add(ban)
            p2 = Panel(5.6, 2.2)
            secs = ValueTracker(599)
            cd = always_redraw(lambda: T(f"00:{int(secs.get_value()) // 60:02d}:{int(secs.get_value()) % 60:02d}", 54, GOLD, weight=BOLD).move_to(p2.box))
            p2l = T("Offer ends in", 20, MUTED)
            p3 = Panel(5.6, 2.2)
            bn = VGroup(ui_button("Buy now", GOLD, 2.3, 0.62), ui_button("Pay later", NAVY_2, 2.3, 0.62, GOLD)).arrange(RIGHT, buff=0.25)
            bn[1][0].set_stroke(GOLD, 2)
            bn.move_to(p3)
            p3.add(bn)
            p4 = Panel(5.6, 2.2)
            sp = VGroup(VGroup(*[Circle(0.2).set_fill(c, 1).set_stroke(NAVY, 3) for c in (BLUE, GOLD, ORANGE, MUTED)]).arrange(RIGHT, buff=-0.12),
                        T("12,483 people bought this", 24, WHITE_, weight=SEMIBOLD)).arrange(RIGHT, buff=0.3).move_to(p4)
            p4.add(sp)
            grid = VGroup(p1, p2, p3, p4).arrange_in_grid(2, 2, buff=0.45).shift(0.4 * DOWN)
            p2l.move_to(p2.box.get_top() + 0.35 * DOWN)
            cd.update()
            self.play_to("Limited", FadeIn(p1, shift=0.2 * UP), offset=0.0)
            self.play(Indicate(ban, scale_factor=1.06, color=ORANGE), run_time=0.6)
            self.add_foreground_mobject(cd)
            self.play_to("Countdown", FadeIn(p2, shift=0.2 * UP), FadeIn(p2l), offset=0.0)
            self.play(secs.animate.set_value(593), run_time=1.0, rate_func=linear)
            self.play_to("Buy", FadeIn(p3, shift=0.2 * UP), secs.animate.set_value(590), offset=0.0, rate_func=linear)
            self.play_to("social", FadeIn(p4, shift=0.2 * UP), secs.animate.set_value(586), offset=0.0, rate_func=linear)
            self.play(secs.animate.set_value(580), run_time=max(0.6, self.time_left()), rate_func=linear)
            cd.clear_updaters()
            self.remove_foreground_mobject(cd)
        self.ind_g = VGroup(t, grid, cd, p2l)

        with self.say("c3_12"):
            self.play(FadeOut(self.ind_g), run_time=0.6)
            good = VGroup(Circle(0.32).set_fill("#3E8E6A", 1).set_stroke(width=0), T("Spending on what you genuinely value", 34, WHITE_, weight=SEMIBOLD)).arrange(RIGHT, buff=0.35)
            bad = VGroup(Circle(0.32).set_fill(ORANGE, 1).set_stroke(width=0), T("Spending driven by triggers you never noticed", 34, WHITE_, weight=SEMIBOLD)).arrange(RIGHT, buff=0.35)
            ck = VMobject().set_points_as_corners([[-0.13, 0, 0], [-0.03, -0.1, 0], [0.15, 0.1, 0]]).set_stroke(WHITE_, 5).move_to(good[0])
            xx = VGroup(Line(UL * 0.12, DR * 0.12), Line(UR * 0.12, DL * 0.12)).set_stroke(WHITE_, 5).move_to(bad[0])
            VGroup(VGroup(good, ck), VGroup(bad, xx)).arrange(DOWN, buff=0.9, aligned_edge=LEFT).move_to(ORIGIN)
            ck.move_to(good[0]); xx.move_to(bad[0])
            self.cue("foolish")
            self.play_to("genuinely", FadeIn(VGroup(good, ck), shift=0.2 * RIGHT), offset=0.0)
            self.play_to("triggers", FadeIn(VGroup(bad, xx), shift=0.2 * RIGHT), offset=0.2)
            self.cue("chose")
            self.play(Indicate(bad[1], color=GOLD_LIGHT, scale_factor=1.03), run_time=0.9)
        with self.say("c3_13"):
            self.clear_all(run_time=0.7)
            c = coin(0.6).shift(1.2 * UP)
            self.play(GrowFromCenter(c), run_time=0.6)
            self.cue("stronger")
            crack = VMobject().set_points_as_corners([[0, 1.8, 0], [0.12, 1.4, 0], [-0.1, 1.15, 0], [0.08, 0.9, 0], [-0.05, 0.6, 0]]).set_stroke(DEEP, 5)
            self.play(Create(crack), run_time=0.4)
            self.cue("fear")
            self.sfx("drop", -4)
            fear = H("The fear of losing it.", 54, ORANGE).shift(1.4 * DOWN)
            self.play(VGroup(c, crack).animate.shift(4 * DOWN).set_opacity(0), FadeIn(fear, shift=0.2 * UP), run_time=1.2, rate_func=rush_into)
