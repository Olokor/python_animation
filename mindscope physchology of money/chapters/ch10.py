import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *


def mindscope_logo():
    rings = VGroup(Circle(0.9).set_stroke(GOLD, 5), Circle(0.6).set_stroke(GOLD, 2.5, 0.8), Circle(0.3).set_fill(GOLD, 1).set_stroke(width=0))
    cross = VGroup(Line(UP * 1.15, UP * 0.7), Line(DOWN * 1.15, DOWN * 0.7), Line(LEFT * 1.15, LEFT * 0.7), Line(RIGHT * 1.15, RIGHT * 0.7)).set_stroke(GOLD, 4)
    mark = VGroup(rings, cross)
    word = VGroup(T("Mind", 84, WHITE_, weight=BOLD, font=DISPLAY), T("Scope", 84, GOLD, weight=BOLD, font=DISPLAY)).arrange(RIGHT, buff=0.05)
    return VGroup(mark, word).arrange(RIGHT, buff=0.5)


class Ch10(DocScene):
    CHAPTER = "ch10"

    def construct(self):
        self.chapter_card(10, "The Final Realization")
        self.recap()
        self.closing()
        self.outro()

    def recap(self):
        with self.say("c10_01"):
            a = Person(ALEX_C, "Alex").move_to(LEFT * 3.2 + 0.4 * DOWN)
            j = Person(JORDAN_C, "Jordan").move_to(RIGHT * 3.2 + 0.4 * DOWN)
            ta = tag("$4,000 / month", GOLD, 24).next_to(a, UP, buff=0.4)
            tj = tag("$4,000 / month", GOLD, 24).next_to(j, UP, buff=0.4)
            self.play(FadeIn(a, shift=0.3 * UP), FadeIn(j, shift=0.3 * UP), run_time=0.8)
            self.play_to("salary", FadeIn(ta), FadeIn(tj), offset=0.0)
            self.cue("One")
            pedestal = VGroup(*[coin_stack(k + 2).shift(RIGHT * (k - 2) * 0.48) for k in range(5)]).next_to(a.shadow, DOWN, buff=0).shift(0.05 * UP)
            self.play(VGroup(a, ta).animate.shift(UP * 1.0), LaggedStart(*[GrowFromEdge(s, DOWN) for s in pedestal], lag_ratio=0.1), run_time=1.2)
            self.play(a.mood("big"), run_time=0.3)
            self.cue("struggling")
            self.play(j.mood("worry"), VGroup(j, tj).animate.shift(0.3 * DOWN).set_opacity(0.7), run_time=0.8)
        self.rc = VGroup(a, j, ta, tj, pedestal)

        with self.say("c10_02"):
            self.play(FadeOut(self.rc), run_time=0.6)
            mind = icon_brain_net(GOLD, 5).scale(1.4)
            hal = glow(mind, GOLD, 2.0, 12, 0.25)
            self.play_to("mind", FadeIn(hal), Create(mind[0]), FadeIn(mind[1:]), offset=0.0)
            pts = [3.6 * np.array([np.cos(a), 0.78 * np.sin(a), 0]) for a in np.linspace(PI * 0.95, -PI * 0.95 + TAU, 8)]
            chips = [("childhood", "childhood memories", MUTED), ("hidden", "hidden beliefs", MUTED), ("comparison", "comparison", GOLD),
                     ("loss", "pain of loss", ORANGE), ("greed", "thrill of greed", ORANGE), ("patience", "patience", GOLD),
                     ("people", "people", BLUE), ("systems", "systems", BLUE)]
            angs = np.linspace(PI * 0.85, PI * 0.85 - TAU, 8, endpoint=False)
            cg = VGroup()
            for (w, txt, col), a in zip(chips, angs):
                c = tag(txt, col, 24).move_to([4.3 * np.cos(a), 2.7 * np.sin(a), 0])
                ln = Line(mind.get_center(), c.get_center()).set_stroke(col, 1.5, 0.4)
                self.play_to(w, Create(ln), FadeIn(c, scale=0.7), offset=0.0)
                cg.add(VGroup(ln, c))
        self.mg = VGroup(mind, hal, cg)

        with self.say("c10_03"):
            self.play(FadeOut(self.mg), run_time=0.6)
            ax = Axes(x_range=[0, 30, 5], y_range=[0, 10, 2], x_length=10, y_length=4.6, tips=False,
                      axis_config=dict(color=GREY_, stroke_width=2, include_ticks=False)).shift(0.5 * DOWN)
            hopeful = T("behaviour can change", 40, GOLD, weight=BOLD).to_edge(UP, buff=0.7)
            self.play_to("change", FadeIn(hopeful, shift=0.2 * DOWN), offset=0.0)
            self.cue("small")
            dots = VGroup()
            for i in range(30):
                x = i + 0.5
                y = 0.3 + 9.3 * ((1.08 ** x - 1) / (1.08 ** 30 - 1))
                dots.add(Dot(ax.c2p(x, y), radius=0.06 + 0.002 * i, color=interpolate_color(ManimColor(BLUE), ManimColor(GOLD), i / 29)))
            self.play(Create(ax), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.12), run_time=3.0)
            self.cue("compounding")
            curve = ax.plot(lambda x: 0.3 + 9.3 * ((1.08 ** x - 1) / (1.08 ** 30 - 1)), x_range=[0, 30], color=GOLD, stroke_width=5)
            self.play(Create(curve), run_time=1.6)
            self.cue("habits")
            lab = T("small habits → a different life", 30, WHITE_, weight=SEMIBOLD).next_to(ax.c2p(4, 8), RIGHT, buff=0)
            self.play(FadeIn(lab, shift=0.2 * UP), run_time=0.7)
        self.cmp = VGroup(ax, hopeful, dots, curve, lab)

    def line(self, *parts, size=50, buff=0.2):
        return VGroup(*[Q(t, size, c) for t, c in parts]).arrange(RIGHT, buff=buff)

    def closing(self):
        self.embers = Embers(60, 15, 9, GOLD, seed=21, speed=0.12)
        with self.say("c10_04"):
            self.play(FadeOut(self.cmp), run_time=0.7)
            self.add(self.embers)
            self.play(FadeIn(self.embers), run_time=0.5)
            l1 = Q("Money is often treated as a mathematical problem.", 48, WHITE_).shift(1.0 * UP)
            self.play(FadeIn(l1, shift=0.2 * UP), run_time=1.4)
            pills = VGroup(pill("Earn more.", NAVY_2, 30, WHITE_), pill("Spend less.", NAVY_2, 30, WHITE_), pill("Invest the difference.", NAVY_2, 30, GOLD))
            for p in pills:
                p[0].set_stroke(PANEL_EDGE, 1.5)
            pills.arrange(RIGHT, buff=0.4).shift(0.8 * DOWN)
            for p, w in zip(pills, ["Earn", "Spend", "Invest"]):
                self.play_to(w, FadeIn(p, shift=0.2 * UP), offset=0.0)
        with self.say("c10_05"):
            self.play(FadeOut(VGroup(l1, pills), shift=0.3 * UP), run_time=0.8)
            k = Q("knowing the mathematics", 46, WHITE_)
            lv = Q("living by it", 46, GOLD)
            VGroup(k, lv).arrange(RIGHT, buff=0.8)
            self.play_to("knowing", FadeIn(k, shift=0.2 * UP), offset=0.0)
            self.play_to("living", FadeIn(lv, shift=0.2 * UP), offset=0.0)
            self.cue("different")
            gap = DoubleArrow(k.get_right(), lv.get_left(), buff=0.1, color=ORANGE, stroke_width=4)
            self.play(k.animate.shift(LEFT * 0.9), lv.animate.shift(RIGHT * 0.9), run_time=1.0)
            gap = DoubleArrow(k.get_right(), lv.get_left(), buff=0.15, color=ORANGE, stroke_width=4, tip_length=0.2)
            self.play(GrowFromCenter(gap), run_time=0.5)
        self.kl = VGroup(k, lv, gap)
        pairs = [("c10_06", "You can understand compound interest", "and still spend everything you earn.", "still"),
                 ("c10_07", "You can understand risk", "and still make decisions out of fear.", "still"),
                 ("c10_08", "You can know that patience builds wealth", "and still chase the next opportunity promising instant riches.", "still")]
        prev = self.kl
        stacked = VGroup()
        for sid, a, b, cw in pairs:
            with self.say(sid):
                la = Q(a, 42, WHITE_)
                lb = Q(b, 42, ORANGE)
                if lb.width > 13:
                    lb.scale_to_fit_width(13)
                g = VGroup(la, lb).arrange(DOWN, buff=0.18)
                self.play(FadeOut(prev, shift=0.3 * UP), FadeIn(la, shift=0.2 * UP), run_time=0.9)
                self.play_to(cw, FadeIn(lb, shift=0.2 * UP), offset=0.0)
                prev = g
        with self.say("c10_09"):
            self.play(FadeOut(prev, shift=0.3 * UP), run_time=0.7)
            l = Q("The real challenge is not simply learning how money works.", 42, WHITE_)
            if l.width > 12.8:
                l.scale_to_fit_width(12.8)
            self.play(FadeIn(l, shift=0.2 * UP), run_time=1.2)
        with self.say("c10_10"):
            self.play(l.animate.shift(1.4 * UP).set_opacity(0.35), run_time=0.8)
            p1 = Q("It is understanding how", 50, WHITE_)
            you = H("YOU", 96, GOLD)
            p2 = Q("work when money is involved.", 50, WHITE_)
            g = VGroup(p1, you, p2).arrange(RIGHT, buff=0.3)
            if g.width > 13.4:
                g.scale_to_fit_width(13.4)
            g.shift(0.3 * DOWN)
            self.play(FadeIn(p1, shift=0.2 * UP), run_time=0.8)
            self.play_to("you", FadeIn(you, scale=1.4), offset=0.0)
            self.sfx("hit", -6)
            self.play(FadeIn(p2, shift=0.2 * UP), run_time=0.8)
            hal = glow(you, GOLD, 1.6, 12, 0.3)
            self.add(hal)
            self.bring_to_back(hal)
            self.play(FadeIn(hal), self.camera.frame.animate.scale(0.97), run_time=2.0)
        self.yg = VGroup(l, g, hal)
        with self.say("c10_11"):
            self.play(FadeOut(self.yg), self.cam_reset_anim(), run_time=1.0)
            l1 = Q("Because before money becomes a number in your bank account,", 40, WHITE_).shift(1.6 * UP)
            self.play(FadeIn(l1, shift=0.2 * UP), run_time=1.2)
            self.cue("number")
            num = H("$4,000", 90, WHITE_).shift(0.4 * DOWN)
            self.play(FadeIn(num, scale=0.9), run_time=0.8)
            self.cue("decision")
            mind = icon_brain_net(GOLD, 9).scale(1.4).move_to(num)
            l2 = Q("it is a decision in your mind.", 52, GOLD).shift(2.4 * DOWN)
            self.play(ReplacementTransform(num, mind), FadeIn(l2, shift=0.2 * UP), run_time=1.6)
            hal = glow(mind, GOLD, 2.2, 14, 0.3)
            self.add(hal)
            self.bring_to_back(hal)
            self.play(FadeIn(hal), run_time=1.0)
        self.fin = VGroup(l1, mind, l2, hal)

    def outro(self):
        with self.say("c10_12"):
            self.play(FadeOut(self.fin), run_time=1.0)
            logo = mindscope_logo().shift(0.4 * UP)
            tl = T("Explore Ideas. Understand the World.", 34, MUTED, weight=MEDIUM).next_to(logo, DOWN, buff=0.6)
            self.sfx("boom", -2)
            self.play(Create(logo[0][0][0]), GrowFromCenter(logo[0][0][2]), run_time=0.8)
            self.play(Create(logo[0][0][1]), Create(logo[0][1]), LaggedStart(*[FadeIn(c, shift=0.2 * LEFT) for c in logo[1]], lag_ratio=0.2), run_time=1.2)
            self.play_to("Explore", FadeIn(tl, shift=0.2 * UP), offset=0.0)
        self.play(self.camera.frame.animate.scale(0.96), run_time=4.0, rate_func=linear)
        self.play(FadeOut(VGroup(logo, tl)), FadeOut(self.embers), run_time=1.5)
        self.embers.clear_updaters()
        self.wait(0.5)
