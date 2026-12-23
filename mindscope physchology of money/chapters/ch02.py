import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *


def icon_bank(color=MUTED):
    roof = Polygon([-0.8, 0.35, 0], [0, 0.8, 0], [0.8, 0.35, 0]).set_fill(color, 1).set_stroke(width=0)
    cols = VGroup(*[Rectangle(width=0.14, height=0.75).set_fill(color, 1).set_stroke(width=0).move_to([x, -0.1, 0]) for x in (-0.55, -0.18, 0.18, 0.55)])
    base = Rectangle(width=1.7, height=0.16).set_fill(color, 1).set_stroke(width=0).move_to([0, -0.55, 0])
    return VGroup(roof, cols, base)


def icon_doc_pct(color=MUTED):
    d = RoundedRectangle(width=0.9, height=1.15, corner_radius=0.08).set_fill(NAVY_2, 1).set_stroke(color, 3)
    lines = VGroup(*[Line([-0.28, y, 0], [0.28, y, 0]).set_stroke(color, 3) for y in (0.3, 0.12, -0.06)])
    pct = T("%", 36, GOLD, weight=BOLD).move_to([0, -0.32, 0])
    return VGroup(d, lines, pct)


def iceberg_shapes():
    tip = Polygon([-1.6, 0, 0], [-0.9, 0.9, 0], [-0.3, 1.5, 0], [0.4, 1.1, 0], [1.0, 1.25, 0], [1.7, 0, 0])
    tip.set_fill("#DCE8F5", 1).set_stroke(WHITE_, 2)
    base = Polygon([-1.6, 0, 0], [1.7, 0, 0], [3.4, -1.6, 0], [4.2, -3.6, 0], [2.6, -5.8, 0], [0.2, -6.6, 0],
                   [-2.6, -5.9, 0], [-4.3, -3.8, 0], [-3.2, -1.5, 0])
    base.set_fill("#5F86B0", 0.55).set_stroke("#9FC3E8", 2)
    return tip, base


class Ch02(DocScene):
    CHAPTER = "ch02"

    def construct(self):
        self.chapter_card(2, "Money Is Emotional, Not Just Mathematical")
        self.precise()
        self.four_meanings()
        self.childhood()
        self.iceberg()
        self.income_wealth()
        self.end_chapter()

    def precise(self):
        with self.say("c2_01"):
            m = Money(999.90, 110, WHITE_, decimals=2)
            m.move_to(UP * 0.6)
            self.play(FadeIn(m, scale=0.9), run_time=0.8)
            self.cue("Counted")
            self.play(m.to(1000.00), run_time=1.4, rate_func=linear)
            cols = VGroup()
            for ic, lab in [(coin(0.4), "Counted to the cent"), (icon_bank(), "Tracked by banks"), (icon_doc_pct(), "Taxed by governments")]:
                cols.add(VGroup(ic.scale_to_fit_height(0.9), T(lab, 24, MUTED)).arrange(DOWN, buff=0.25))
            cols.arrange(RIGHT, buff=1.4).shift(2.0 * DOWN)
            self.play_to("cent", FadeIn(cols[0], shift=0.2 * UP), offset=0.1)
            self.play_to("banks", FadeIn(cols[1], shift=0.2 * UP), offset=0.1)
            self.play_to("governments", FadeIn(cols[2], shift=0.2 * UP), offset=0.2)
            self.cue("almost")
            self.play(FadeOut(cols, shift=0.3 * DOWN), m.animate.move_to(ORIGIN), run_time=0.9)
            self.cue("experiences")
            m.clear_updaters()
            rng = np.random.default_rng(2)
            pieces = m.family_members_with_points()
            hal = glow(ORIGIN, ORANGE, 3.2, 14, 0.25)
            self.play(FadeIn(hal),
                      *[p.animate.shift([rng.uniform(-1.5, 1.5), rng.uniform(-1, 1.6), 0]).rotate(rng.uniform(-1, 1)).set_opacity(0)
                        for p in pieces], run_time=1.1)
            self.remove(m)
            feel = Q("…it's a feeling.", 56, GOLD_LIGHT)
            self.play_to("number", FadeIn(feel, scale=0.95), offset=0.2)
        self.precise_g = VGroup(hal, feel)

    def four_meanings(self):
        with self.say("c2_02"):
            self.play(FadeOut(self.precise_g), run_time=0.6)
            bundle = cash_bundle("$1,000").move_to(1.6 * UP)
            people = VGroup(*[Person(c, mood="flat").scale(0.75) for c in ["#9FC3E8", "#E8D7A4", GOLD, ORANGE]])
            people.arrange(RIGHT, buff=2.2).shift(1.9 * DOWN)
            self.play(FadeIn(bundle, shift=0.3 * DOWN), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(p, shift=0.3 * UP) for p in people], lag_ratio=0.15), run_time=1.2)
        meanings = [("security", icon_shield(BLUE), "Security", BLUE),
                    ("freedom", icon_wings(WHITE_), "Freedom", WHITE_),
                    ("status", icon_crown(GOLD), "Status", GOLD),
                    ("power", icon_bolt(ORANGE), "Power", ORANGE)]
        icons = VGroup()
        labels = VGroup()
        with self.say("c2_03"):
            for i, (word, ic, lab, col) in enumerate(meanings):
                self.cue(word)
                b = bundle.copy()
                (ic.scale_to_fit_width(1.1) if word == 'freedom' else ic.scale_to_fit_height(0.95)).next_to(people[i], UP, buff=0.55)
                l = T(lab, 30, col, weight=SEMIBOLD).next_to(people[i], DOWN, buff=0.25)
                self.sfx("pop", -9)
                self.play(b.animate.scale(0.4).move_to(ic), run_time=0.6)
                self.play(ReplacementTransform(b, ic), FadeIn(l, shift=0.15 * UP), people[i].mood("smile"), run_time=0.7)
                halo = glow(ic, col, 1.0, 10, 0.25)
                self.add_foreground_mobject(ic)
                self.play(FadeIn(halo), run_time=0.4)
                icons.add(VGroup(halo, ic))
                labels.add(l)
        with self.say("c2_04"):
            self.play(bundle.animate.scale(0.8), run_time=0.6)
            self.cue("Four")
            self.play(LaggedStart(*[Indicate(ic[1], scale_factor=1.15, color=None) for ic in icons], lag_ratio=0.15), run_time=1.2)
            self.cue("meaning")
            eq = VGroup(T("Meaning", 54, GOLD, weight=BOLD), T(">", 54, WHITE_, weight=BOLD), T("Math", 54, MUTED, weight=BOLD)).arrange(RIGHT, buff=0.4)
            eq.move_to(bundle)
            self.play(FadeOut(bundle, shift=0.3 * UP), FadeIn(eq, shift=0.3 * UP), run_time=0.9)
        for ic in icons:
            self.remove_foreground_mobject(ic[1])
        self.meaning_g = VGroup(eq, icons, labels, people)

    def childhood(self):
        with self.say("c2_05"):
            self.play(FadeOut(self.meaning_g), run_time=0.8)
            tl = timeline_axis(["Childhood", "", "", "First paycheck", "", "Today"], 11).shift(0.5 * DOWN)
            self.play(Create(tl), run_time=1.2)
            marker = Triangle(fill_opacity=1, color=GOLD).scale(0.15).rotate(PI).next_to(tl[1][-1], UP, buff=0.15)
            self.play(FadeIn(marker), run_time=0.3)
            self.cue("long")
            self.play(marker.animate.next_to(tl[1][0], UP, buff=0.15), self.cam_anim(tl[1][0].get_center() + 1.5 * RIGHT + 0.5 * UP, 10), run_time=1.6)
        with self.say("c2_06"):
            self.play(FadeOut(VGroup(tl, marker)), self.cam_reset_anim(), run_time=0.8)
            div = DashedLine(UP * 3.4, DOWN * 3.4, dash_length=0.12).set_stroke(PANEL_EDGE, 2)
            # left: scarcity
            p1, p2 = Person("#9FC3E8", mood="frown").scale(0.75), Person("#C9A9A0", mood="frown").scale(0.75)
            kid = Person(BLUE, mood="worry").scale(0.45)
            fam = VGroup(p1, kid, p2).arrange(RIGHT, buff=0.35, aligned_edge=DOWN).move_to(LEFT * 3.6 + 0.6 * UP)
            bill = VGroup(RoundedRectangle(width=0.7, height=0.9, corner_radius=0.06).set_fill(WHITE_, 1).set_stroke(width=0),
                          T("BILL", 16, DEEP, weight=BOLD)).arrange(ORIGIN).next_to(fam, UP, buff=0.3)
            bill[1].move_to(bill[0])
            zig = VGroup(*[VMobject().set_points_as_corners([[x, 0, 0], [x + 0.12, 0.2, 0], [x + 0.24, -0.1, 0], [x + 0.36, 0.15, 0]]).set_stroke(ORANGE, 3)
                           for x in (0,)]).next_to(bill, LEFT, buff=0.2)
            zig2 = zig.copy().next_to(bill, RIGHT, buff=0.2)
            self.play(Create(div), FadeIn(fam, shift=0.2 * UP), run_time=1.0)
            self.play(FadeIn(bill, shift=0.2 * DOWN), Create(zig), Create(zig2), run_time=0.8)
            self.play(Wiggle(VGroup(zig, zig2)), run_time=0.8)
            self.cue("adult")
            adult = Person(BLUE, mood="worry").scale(0.8).move_to(LEFT * 3.6 + 2.0 * DOWN)
            safe = VGroup(RoundedRectangle(width=1.1, height=1.1, corner_radius=0.1).set_fill(NAVY_2, 1).set_stroke(GOLD, 2.5), icon_lock().scale(0.45))
            safe[1].move_to(safe[0])
            safe.next_to(adult, RIGHT, buff=0.3).align_to(adult.body, DOWN)
            arr = Arrow(kid.get_bottom(), adult.get_top(), buff=0.15, color=GREY_, stroke_width=3)
            self.play(GrowArrow(arr), FadeIn(adult, shift=0.2 * UP), run_time=0.9)
            self.play_to("hoards", FadeIn(safe, scale=0.7), offset=0.2)
            # right: plenty
            self.cue("plenty")
            kid2 = Person(GOLD, mood="big").scale(0.45).move_to(RIGHT * 3.6 + 0.6 * UP)
            coins = VGroup(*[coin(0.14).move_to(kid2.get_center() + 0.9 * np.array([np.cos(a), np.sin(a) * 0.8, 0])) for a in np.linspace(0, TAU, 9, endpoint=False)])
            self.play(FadeIn(kid2, shift=0.2 * UP), LaggedStart(*[FadeIn(c, scale=0.5) for c in coins], lag_ratio=0.08), run_time=1.0)
            adult2 = Person(GOLD, mood="smile").scale(0.8).move_to(RIGHT * 3.6 + 2.0 * DOWN)
            arr2 = Arrow(kid2.get_bottom() + 0.4 * DOWN, adult2.get_top(), buff=0.15, color=GREY_, stroke_width=3)
            self.play(GrowArrow(arr2), FadeIn(adult2, shift=0.2 * UP), run_time=0.9)
            self.cue("always")
            flow = VGroup(*[coin(0.12).move_to(adult2.get_right() + 0.2 * RIGHT) for _ in range(5)])
            self.play(LaggedStart(*[c.animate.shift(RIGHT * 2.2 + UP * np.random.uniform(-0.5, 0.8)).set_opacity(0) for c in flow], lag_ratio=0.15), run_time=1.2)
            self.remove(flow)
            self.cue("Neither")
            neither = T("Neither is irrational.", 40, WHITE_, weight=SEMIBOLD)
            band = Rectangle(width=config.frame_width, height=1.1).set_fill(DEEP, 0.85).set_stroke(width=0)
            nb = VGroup(band, neither).move_to(UP * 3.3)
            self.play(FadeIn(nb), run_time=0.6)
            self.play_to("learned", Indicate(neither, color=GOLD_LIGHT, scale_factor=1.03), offset=0.3)
        self.child_g = VGroup(div, fam, bill, zig, zig2, adult, safe, arr, kid2, coins, adult2, arr2, nb)

        with self.say("c2_07"):
            self.play(FadeOut(self.child_g), run_time=0.7)
            k = kicker("Research", 20).to_corner(UL, buff=0.7)
            src = T("Malmendier & Nagel (2011), Quarterly Journal of Economics", 22, MUTED).next_to(k, DOWN, aligned_edge=LEFT, buff=0.2)
            self.play(FadeIn(k), FadeIn(src), run_time=0.7)
            # two life-experience market lines
            ch = Chart([0, 20, 5], [0, 4, 1], 5.2, 2.6, x_labels=[], y_labels=[], grid=False).move_to(LEFT * 3.4 + 0.2 * DOWN)
            bad = ch.line(lambda x: 2.2 - 0.07 * x + 0.35 * np.sin(x * 0.9), [0, 20], ORANGE, 5)
            good = ch.line(lambda x: 0.6 + 0.14 * x + 0.25 * np.sin(x * 1.1), [0, 20], GOLD, 5)
            lt = T("Markets they lived through", 24, MUTED).next_to(ch, UP, buff=0.25)
            self.play_to("lived", FadeIn(ch), FadeIn(lt), offset=0.0)
            self.play(Create(bad), Create(good), run_time=1.8)
            lb = T("Poor returns", 22, ORANGE).next_to(bad.get_end(), RIGHT, buff=0.15)
            lg = T("Strong returns", 22, GOLD).next_to(good.get_end(), RIGHT, buff=0.15)
            self.play(FadeIn(lb), FadeIn(lg), run_time=0.5)
            self.cue("less")
            base = Line(RIGHT * 2.2, RIGHT * 6.2).shift(1.7 * DOWN).set_stroke(GREY_, 2)
            b1 = bar(1.0, 1.1, ORANGE).move_to(base.get_center() + LEFT * 0.9, aligned_edge=DOWN).align_to(base, DOWN)
            b2 = bar(2.6, 1.1, GOLD).move_to(base.get_center() + RIGHT * 0.9, aligned_edge=DOWN).align_to(base, DOWN)
            bt = T("Later appetite for risk", 24, MUTED).next_to(VGroup(b1, b2), UP, buff=0.3).set_y(lt.get_y())
            note = T("schematic", 18, GREY_).next_to(base, DOWN, buff=0.15)
            self.play(Create(base), FadeIn(bt), run_time=0.6)
            self.play(GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(note), run_time=1.2)
            self.cue("personally")
            self.play(Indicate(VGroup(bad, b1), color=ORANGE, scale_factor=1.04), run_time=1.0)
        self.research_g = VGroup(k, src, ch, bad, good, lt, lb, lg, base, b1, b2, bt, note)

    def iceberg(self):
        tip, base = iceberg_shapes()
        berg = VGroup(base, tip).shift(0.6 * DOWN)
        water_y = berg[1].get_bottom()[1]
        sea = Rectangle(width=40, height=20).set_fill("#0E2F52", 0.55).set_stroke(width=0)
        sea.move_to([0, water_y - 10, 0])
        surface = Line(LEFT * 20, RIGHT * 20).set_stroke("#9FC3E8", 2.5).set_y(water_y)
        with self.say("c2_08"):
            self.play(FadeOut(self.research_g), run_time=0.6)
            self.play(FadeIn(sea), Create(surface), FadeIn(tip, shift=0.4 * UP), run_time=1.2)
            self.add(base)
            self.bring_to_back(base)
            self.bring_to_back(sea)
            self.add(tip, surface)
            labs = VGroup(*[T(w, 28, WHITE_, weight=SEMIBOLD) for w in ["Spending", "Saving", "Investing"]])
            labs.arrange(RIGHT, buff=0.6).next_to(tip, UP, buff=0.4)
            self.cue("buy")
            for i, w in enumerate(["buy", "save", "invest"]):
                self.play_to(w, FadeIn(labs[i], shift=0.2 * DOWN), offset=0.1)
            self.cue("behaviour")
            beh = kicker("Behaviour · visible", 22, GOLD).next_to(labs, UP, buff=0.35)
            self.play(FadeIn(beh), run_time=0.6)
        with self.say("c2_09"):
            bubbles = Embers(40, 12, 7, "#9FC3E8", seed=9, speed=0.3, center=[0, water_y - 4, 0])
            self.add(bubbles)
            self.bring_to_back(bubbles)
            self.bring_to_back(sea)
            self.cam_to([0, water_y - 2.6, 0], 15.5, run_time=2.2)
            hidden = ["Childhood beliefs", "Fears from hard times", "Need to feel safe", "Need for respect", "Desire for freedom", "Comparison with others"]
            hl = VGroup(*[T(h, 28, WHITE_, weight=MEDIUM) for h in hidden]).arrange_in_grid(3, 2, buff=(1.4, 0.55))
            hl.move_to([0, water_y - 3.3, 0])
            cues = ["childhood", "Fears", "safe", "respected", "free", "Comparisons"]
            for i, c in enumerate(cues):
                self.play_to(c, FadeIn(hl[i], shift=0.15 * UP), offset=0.1)
            self.cue("steered")
            rays = VGroup(*[Arrow(h.get_top(), [0, water_y + 0.2, 0], buff=0.2, stroke_width=2, color=GOLD, max_tip_length_to_length_ratio=0.06).set_opacity(0.6)
                            for h in hl])
            self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.1), run_time=1.4)
            self.cue("rarely")
            self.play(hl.animate.set_color(GOLD_LIGHT), run_time=0.8)
        with self.say("c2_10"):
            self.play(FadeOut(VGroup(rays, hl)), self.cam_reset_anim(), run_time=1.6)
            self.play(FadeOut(VGroup(sea, surface, tip, base, labs, beh, bubbles)), run_time=0.8)
            bubbles.clear_updaters()
            ln = VGroup(T("Earn more", 46, WHITE_, weight=SEMIBOLD), Arrow(LEFT, RIGHT, color=GOLD, stroke_width=6),
                        T("problems fixed?", 46, WHITE_, weight=SEMIBOLD)).arrange(RIGHT, buff=0.4).shift(0.5 * UP)
            self.play_to("earning", LaggedStart(*[FadeIn(x, shift=0.2 * RIGHT) for x in ln], lag_ratio=0.3), offset=0.4)
            self.cue("Often")
            no = H("Often, it doesn't.", 56, ORANGE).shift(1.2 * DOWN)
            self.sfx("hit", -8)
            self.play(FadeIn(no, scale=1.1), ln.animate.set_opacity(0.4), run_time=0.7)
        self.ew = VGroup(ln, no)

    def income_wealth(self):
        with self.say("c2_11"):
            self.play(FadeOut(self.ew), run_time=0.6)
            # football field strip
            field = RoundedRectangle(width=6.0, height=3.4, corner_radius=0.2).set_fill("#173A2C", 0.9).set_stroke("#2F6B50", 2).move_to(LEFT * 3.3 + 0.2 * UP)
            yard = VGroup(*[Line([x, -1.5, 0], [x, 1.5, 0]).set_stroke(WHITE_, 1.5, 0.35) for x in np.linspace(-2.6, 2.6, 7)]).move_to(field)
            ball = Ellipse(width=0.9, height=0.5).set_fill("#8A4B2A", 1).set_stroke("#5A2E18", 2).move_to(field)
            lace = VGroup(Line(LEFT * 0.18, RIGHT * 0.18), *[Line(UP * 0.06, DOWN * 0.06).shift(RIGHT * x) for x in (-0.12, 0, 0.12)]).set_stroke(WHITE_, 2).move_to(ball)
            nfl = VGroup(field, yard, ball, lace)
            cap = T("Pro football players (NFL)", 24, MUTED).next_to(field, DOWN, buff=0.25)
            self.play(FadeIn(nfl, scale=0.95), FadeIn(cap), run_time=1.0)
            self.cue("seasons")
            stack = VGroup(*[coin_stack(6 + k).shift(RIGHT * (k - 2) * 0.5) for k in range(5)]).scale(0.9).move_to(field.get_center() + 0.3 * DOWN)
            self.play(FadeOut(VGroup(ball, lace)), LaggedStart(*[GrowFromEdge(s, DOWN) for s in stack], lag_ratio=0.1), run_time=1.2)
            self.cue("2015")
            # ring
            ring_bg = Circle(1.45).set_stroke(GRID, 18).move_to(RIGHT * 3.4 + 0.5 * UP)
            ring = Arc(radius=1.45, start_angle=PI / 2, angle=-TAU * 0.157, arc_center=ring_bg.get_center()).set_stroke(ORANGE, 18)
            pct = H("≈16%", 64, WHITE_).move_to(ring_bg)
            desc = T("filed for bankruptcy within\n12 years of retiring", 24, MUTED, line_spacing=0.9).next_to(ring_bg, DOWN, buff=0.35)
            src = T("Carlson, Kim, Lusardi & Camerer (2015)", 18, GREY_).next_to(desc, DOWN, buff=0.2)
            self.play(Create(ring_bg), FadeIn(pct), run_time=0.8)
            self.play_to("bankruptcy", Create(ring), offset=0.4)
            self.play(FadeIn(desc, shift=0.15 * UP), FadeIn(src), run_time=0.7)
            self.cue("remarkably")
            chips = VGroup(tag("Total earnings", MUTED), tag("Career length", MUTED)).arrange(RIGHT, buff=0.3).next_to(cap, DOWN, buff=0.3)
            self.play(LaggedStart(*[FadeIn(c, shift=0.15 * UP) for c in chips], lag_ratio=0.3), run_time=0.8)
            self.cue("little")
            lt = T("…offered little protection", 24, ORANGE, weight=SEMIBOLD).next_to(chips, DOWN, buff=0.2)
            self.play(FadeIn(lt, shift=0.15 * LEFT), chips.animate.set_opacity(0.45), run_time=0.7)
        self.nfl_g = VGroup(nfl, cap, stack, ring_bg, ring, pct, desc, src, chips, lt)

        with self.say("c2_12"):
            self.play(FadeOut(self.nfl_g), run_time=0.7)
            tank = VGroup(Line([-1.3, 1.6, 0], [-1.3, -1.6, 0]), Line([-1.3, -1.6, 0], [1.3, -1.6, 0]), Line([1.3, -1.6, 0], [1.3, 1.6, 0])).set_stroke(MUTED, 5)
            tank.shift(0.6 * DOWN)
            level = ValueTracker(0.05)
            fill = always_redraw(lambda: Rectangle(width=2.5, height=max(0.01, 3.1 * level.get_value())).set_fill(GOLD, 0.8).set_stroke(width=0)
                                 .move_to(tank.get_bottom() + UP * (0.03 + 1.55 * level.get_value())))
            inflow = Arrow(UP * 3.2 + LEFT * 2.8, tank.get_top() + LEFT * 0.4, buff=0.1, color=GOLD, stroke_width=8)
            in_t = T("Income flows in", 30, GOLD, weight=SEMIBOLD).next_to(inflow.get_start(), LEFT, buff=0.2)
            leak = Arrow(tank.get_right() + DOWN * 1.1, tank.get_right() + DOWN * 1.1 + RIGHT * 2.6, buff=0, color=ORANGE, stroke_width=8)
            leak_t = T("Spending flows out", 26, ORANGE).next_to(leak, DOWN, buff=0.2).align_to(leak, LEFT).shift(0.4 * RIGHT)
            w_t = T("Wealth is what stays", 30, WHITE_, weight=SEMIBOLD).next_to(tank, LEFT, buff=0.6)
            self.play(Create(tank), run_time=0.8)
            self.add(fill)
            self.play(GrowArrow(inflow), FadeIn(in_t), run_time=0.8)
            self.play(GrowArrow(leak), FadeIn(leak_t), level.animate.set_value(0.25), run_time=1.4)
            self.cue("Wealth")
            self.play(FadeIn(w_t, shift=0.2 * RIGHT), level.animate.set_value(0.45), run_time=1.4)
            self.cue("behaviour")
            valve = VGroup(Circle(0.28).set_fill(NAVY_2, 1).set_stroke(GOLD, 4), Line(LEFT * 0.22, RIGHT * 0.22).set_stroke(GOLD, 4)).move_to(leak.get_start() + RIGHT * 0.7)
            vt = T("behaviour controls the valve", 22, GOLD).next_to(leak, UP, buff=0.45).align_to(leak, LEFT).shift(0.4 * RIGHT)
            self.play(FadeIn(valve, scale=0.5), FadeIn(vt), run_time=0.7)
            self.play(Rotate(valve[1], PI / 2), leak.animate.set_stroke(width=3).set_opacity(0.5), level.animate.set_value(0.8), run_time=1.6)
            fill.clear_updaters()
        self.tank_g = VGroup(tank, fill, inflow, in_t, leak, leak_t, w_t, valve, vt)

        with self.say("c2_13"):
            self.play(FadeOut(self.tank_g), run_time=0.7)
            pivot = Triangle(fill_opacity=1, color=GREY_).scale(0.35).shift(1.6 * DOWN)
            beam = Line(LEFT * 3.6, RIGHT * 3.6).set_stroke(MUTED, 6).next_to(pivot, UP, buff=0)
            post = Line(pivot.get_top(), pivot.get_top() + 0.01 * UP)

            def pan(x, label, col):
                s = VGroup(Line([x, 0, 0], [x - 0.8, -1.2, 0]), Line([x, 0, 0], [x + 0.8, -1.2, 0])).set_stroke(GREY_, 2)
                d = Arc(radius=0.9, start_angle=PI + 0.25, angle=PI - 0.5).set_stroke(col, 5).move_to([x, -1.35, 0])
                t = T(label, 30, col, weight=SEMIBOLD).move_to([x, -0.85, 0])
                return VGroup(s, d, t)
            scale = VGroup(beam, pan(-3.6, "Income", BLUE), pan(3.6, "Behaviour", GOLD))
            scale[1].shift(beam.get_y() * UP)
            scale[2].shift(beam.get_y() * UP)
            hdr = T("Two things can be true", 36, WHITE_, weight=BOLD).to_edge(UP, buff=0.7)
            VGroup(pivot, beam, scale[1], scale[2]).shift(1.4 * UP)
            self.play(FadeIn(hdr), FadeIn(pivot), Create(beam), run_time=0.7)
            self.play_to("income", FadeIn(scale[1], shift=0.2 * DOWN), offset=0.2)
            self.cue("struggle")
            basics = T("Many can't cover the basics", 24, MUTED).next_to(scale[1], DOWN, buff=0.35)
            self.play(FadeIn(basics), run_time=0.6)
            self.cue("Psychology")
            self.play(FadeIn(scale[2], shift=0.2 * DOWN), run_time=0.8)
            self.cue("control")
            ctrl = T("what we control most", 24, GOLD).next_to(scale[2], DOWN, buff=0.35)
            self.play(FadeIn(ctrl), Indicate(scale[2][2], color=GOLD_LIGHT), run_time=0.9)
        with self.say("c2_14"):
            self.clear_all(run_time=0.7)
            cart = icon_cart(GOLD).scale(1.6)
            hal = glow(cart, GOLD, 2.4, 12, 0.2)
            self.play(FadeIn(hal), DrawBorderThenFill(cart), run_time=1.4)
            self.play(self.cam_anim(cart, 6), run_time=self.time_left() + 0.3)
