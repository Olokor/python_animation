import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from engine import *
from components import *


def app_icon(color, glyph):
    r = RoundedRectangle(width=0.62, height=0.62, corner_radius=0.16).set_fill(color, 1).set_stroke(width=0)
    g = T(glyph, 22, WHITE_, weight=BOLD).move_to(r)
    return VGroup(r, g)


def toggle(on=False):
    track = RoundedRectangle(width=1.4, height=0.7, corner_radius=0.35).set_fill(GOLD if on else GREY_, 1).set_stroke(width=0)
    knob = Circle(0.28).set_fill(WHITE_, 1).set_stroke(width=0).move_to(track.get_right() + LEFT * 0.36 if on else track.get_left() + RIGHT * 0.36)
    return VGroup(track, knob)


class Ch07(DocScene):
    CHAPTER = "ch07"

    def construct(self):
        self.chapter_card(7, "Your Financial Environment Shapes You")
        self.copying()
        self.network()
        self.systems()
        self.jordan()
        self.end_chapter()

    def copying(self):
        with self.say("c7_01"):
            me = Person(GOLD, "You").move_to(0.2 * DOWN)
            self.play(FadeIn(me, shift=0.3 * UP), run_time=0.7)
            opts = VGroup(tag("compare prices"), tag("weigh options"), tag("choose")).arrange(RIGHT, buff=0.4).next_to(me, UP, buff=0.5)
            for w, o in zip(["compare", "weigh", "choose"], opts):
                self.play_to(w, FadeIn(o, shift=0.15 * DOWN), offset=0.1)
            self.cue("copying")
            rng = np.random.default_rng(2)
            others = VGroup(*[Person(c, mood="smile").scale(0.55).move_to(4.6 * np.array([np.cos(a), 0.62 * np.sin(a), 0]) + 0.2 * DOWN)
                              for a, c in zip(np.linspace(0.3, TAU + 0.3, 8, endpoint=False), [BLUE, MUTED, ORANGE, JORDAN_C, BLUE, MUTED, ORANGE, JORDAN_C])])
            links = VGroup(*[DashedLine(me.get_center(), o.get_center(), dash_length=0.1).set_stroke(GREY_, 1.5, 0.6) for o in others])
            self.play(FadeOut(opts), LaggedStart(*[FadeIn(o, scale=0.6) for o in others], lag_ratio=0.08), run_time=1.0)
            self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.05), run_time=0.8)
            self.play(me.body.animate.set_fill(BLUE), me.head.animate.set_fill(BLUE), run_time=1.0)
        self.cp = VGroup(me, others, links)

        with self.say("c7_02"):
            self.play(FadeOut(self.cp), run_time=0.6)
            house = VGroup(Polygon([-3.2, 0.9, 0], [0, 2.9, 0], [3.2, 0.9, 0]).set_stroke(MUTED, 4).set_fill(opacity=0),
                           Rectangle(width=5.4, height=3.4).set_stroke(MUTED, 4).move_to([0, -0.8, 0])).shift(LEFT * 2.6)
            mom = Person("#C9A9A0", mood="flat").scale(0.7)
            dad = Person("#9FC3E8", mood="flat").scale(0.7)
            kid = Person(GOLD, mood="smile").scale(0.42)
            fam = VGroup(dad, kid, mom).arrange(RIGHT, buff=0.35, aligned_edge=DOWN).move_to(house[1]).shift(0.4 * DOWN)
            lab = kicker("Our first financial teachers", 20).to_edge(UP, buff=0.4)
            self.play(Create(house), FadeIn(fam, shift=0.2 * UP), FadeIn(lab), run_time=1.2)
            self.cue("watch")
            eye = VGroup(Ellipse(width=0.5, height=0.28).set_stroke(GOLD, 3), Dot(radius=0.07, color=GOLD)).next_to(kid, UP, buff=0.25)
            self.play(FadeIn(eye, scale=0.5), kid.look(UP), run_time=0.6)
            items = VGroup(tag("bills: open or hidden?", MUTED, 24), tag("shopping: a treat?", MUTED, 24),
                           tag("a habit?", MUTED, 24), tag("a source of stress?", ORANGE, 24))
            items.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.9 + 0.5 * UP)
            for w, it in zip(["bills", "treat", "habit", "stress"], items):
                self.play_to(w, FadeIn(it, shift=0.2 * LEFT), offset=0.0)
            self.cue("Research")
            res = VGroup(T("Financial socialisation research:", 22, GOLD), T("parents are among the strongest\nearly influences", 22, WHITE_, line_spacing=0.8)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            res.next_to(items, DOWN, buff=0.5).align_to(items, LEFT)
            self.play(FadeIn(res, shift=0.2 * UP), run_time=0.8)
            self.cue("save", nth=1)
            self.play(Indicate(kid, color=GOLD_LIGHT, scale_factor=1.15), run_time=0.8)
        self.fam = VGroup(house, fam, lab, eye, items, res)

        with self.say("c7_03"):
            self.play(FadeOut(self.fam), run_time=0.6)
            friends = VGroup(*[Person(c, mood="big").scale(0.7) for c in [ORANGE, JORDAN_C, "#C77DBA", MUTED]]).arrange(RIGHT, buff=0.7).shift(0.9 * DOWN + LEFT * 1.4)
            saver = Person(GOLD, mood="flat").scale(0.6).next_to(friends, RIGHT, buff=1.1).align_to(friends, DOWN)
            self.play(LaggedStart(*[FadeIn(f, shift=0.3 * UP) for f in friends], lag_ratio=0.1), FadeIn(saver), run_time=1.0)
            tags = VGroup(tag("normal weekend: $300", GOLD, 24), tag("reasonable car: new", GOLD, 24), tag("real holiday: abroad", GOLD, 24))
            tags.arrange(RIGHT, buff=0.35).shift(2.0 * UP)
            for w, tg in zip(["weekend", "car", "holiday"], tags):
                self.play_to(w, FadeIn(tg, shift=0.2 * DOWN), offset=0.1)
            self.cue("hard")
            self.play(saver.animate.shift(0.6 * RIGHT).scale(0.85), saver.mood("worry"), run_time=0.8)
            mo = T("saving starts to feel like missing out", 26, MUTED).next_to(saver, DOWN, buff=0.35).shift(1.6 * LEFT)
            self.play_to("missing", FadeIn(mo), offset=0.0)
        self.peers = VGroup(friends, saver, tags, mo)

    def network(self):
        with self.say("c7_04"):
            self.play(FadeOut(self.peers), run_time=0.6)
            rng = np.random.default_rng(21)
            pts = []
            while len(pts) < 34:
                p = np.array([rng.uniform(-6.2, 6.2), rng.uniform(-3.0, 2.6), 0])
                if all(np.linalg.norm(p - q) > 1.05 for q in pts):
                    pts.append(p)
            edges = []
            for i, p in enumerate(pts):
                d = sorted(range(len(pts)), key=lambda j: np.linalg.norm(p - pts[j]))[1:4]
                for j in d:
                    if (j, i) not in edges:
                        edges.append((i, j))
            lines = VGroup(*[Line(pts[i], pts[j]).set_stroke(GREY_, 1.8, 0.5) for i, j in edges])
            nodes = VGroup(*[Circle(0.17).set_fill(BLUE_DEEP, 1).set_stroke(MUTED, 2).move_to(p) for p in pts])
            self.play_to("node", LaggedStart(*[GrowFromCenter(n) for n in nodes], lag_ratio=0.03), offset=0.3)
            self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.01), run_time=1.0)
            self.cue("changes")
            start = int(np.argmin([np.linalg.norm(p) for p in pts]))
            self.sfx("chime", -10)
            self.play(nodes[start].animate.set_fill(GOLD, 1).set_stroke(GOLD_LIGHT, 3).scale(1.4), run_time=0.6)
            # BFS ripple
            adj = {i: set() for i in range(len(pts))}
            for i, j in edges:
                adj[i].add(j); adj[j].add(i)
            seen = {start}
            frontier = [start]
            waves = []
            while frontier and len(waves) < 4:
                nxt = []
                for f in frontier:
                    for nb in adj[f]:
                        if nb not in seen:
                            seen.add(nb); nxt.append(nb)
                waves.append(nxt)
                frontier = nxt
            self.cue("ripple")
            for k, w in enumerate(waves):
                col = interpolate_color(ManimColor(GOLD), ManimColor(BLUE), k / 5)
                es = [lines[idx] for idx, (i, j) in enumerate(edges) if (i in w or j in w) and (i in seen and j in seen)]
                self.play(*[nodes[n].animate.set_fill(col, 1) for n in w], *[e.animate.set_stroke(GOLD, 2.5, 0.8) for e in es], run_time=0.55)
            self.cue("Spending")
            lbls = VGroup(pill("spending habits", NAVY_2, 22, GOLD), pill("saving habits", NAVY_2, 22, GOLD), pill("attitudes to debt", NAVY_2, 22, GOLD)).arrange(RIGHT, buff=0.4).to_edge(DOWN, buff=0.35)
            for l in lbls:
                l[0].set_stroke(GOLD, 1.5)
            self.play(LaggedStart(*[FadeIn(l, shift=0.2 * UP) for l in lbls], lag_ratio=0.25), run_time=1.2)
        self.net = VGroup(lines, nodes, lbls)

    def systems(self):
        with self.say("c7_05"):
            self.play(FadeOut(self.net), run_time=0.6)

            def gear(r, n, col):
                pts = []
                for k in range(n * 2):
                    a = TAU * k / (n * 2)
                    rr = r if k % 2 == 0 else r * 0.8
                    pts += [rr * np.array([np.cos(a - 0.12), np.sin(a - 0.12), 0]), rr * np.array([np.cos(a + 0.12), np.sin(a + 0.12), 0])]
                g = Polygon(*pts).set_fill(col, 1).set_stroke(width=0)
                return VGroup(g, Circle(r * 0.3).set_fill(NAVY, 1).set_stroke(width=0))
            g1 = gear(1.2, 10, GOLD_DARK).shift(LEFT * 1.0)
            g2 = gear(0.8, 7, MUTED).shift(RIGHT * 1.0 + 0.6 * UP)
            self.play_to("systems", FadeIn(g1), FadeIn(g2), offset=0.0)
            sys_t = T("defaults · automation · design", 30, GOLD, weight=SEMIBOLD).shift(2.2 * DOWN)
            self.play(Rotate(g1, 1.2), Rotate(g2, -1.7), FadeIn(sys_t), run_time=1.6)
            self.play(Rotate(g1, 1.2), Rotate(g2, -1.7), run_time=max(1.0, self.time_left()), rate_func=linear)
        self.gears = VGroup(g1, g2, sys_t)

        with self.say("c7_06"):
            self.play(FadeOut(self.gears), run_time=0.5)
            src = T("Madrian & Shea (2001)", 22, MUTED).to_edge(UP, buff=0.4)
            self.play(FadeIn(src), run_time=0.4)
            t_off = toggle(False).move_to(LEFT * 3.5 + 1.4 * UP)
            l_off = T("Opt in", 28, MUTED, weight=SEMIBOLD).next_to(t_off, DOWN, buff=0.25)
            t_on = toggle(True).move_to(RIGHT * 3.5 + 1.4 * UP)
            l_on = T("Automatic enrolment", 28, GOLD, weight=SEMIBOLD).next_to(t_on, DOWN, buff=0.25)
            self.play_to("opt", FadeIn(t_off), FadeIn(l_off), offset=0.0)
            self.play_to("automatic", TransformFromCopy(t_off, t_on), FadeIn(l_on), offset=0.3)
            self.cue("leave")
            free = tag("free to leave at any time", MUTED, 22).move_to(0.2 * UP)
            self.play(FadeIn(free), run_time=0.5)
            self.cue("participation")
            base = Line(LEFT * 6, RIGHT * 6).set_stroke(GREY_, 2).shift(3.0 * DOWN)
            b1 = bar(1.1, 1.4, GREY_).move_to([-3.5, -3.0, 0], aligned_edge=DOWN)
            b2 = bar(2.4, 1.4, GOLD).move_to([3.5, -3.0, 0], aligned_edge=DOWN)
            pl = T("new-employee participation (schematic)", 20, GREY_).move_to([0, -3.35, 0])
            self.play(FadeOut(free), Create(base), GrowFromEdge(b1, DOWN), FadeIn(pl), run_time=0.8)
            self.play_to("dramatically", GrowFromEdge(b2, DOWN), offset=0.3)
            self.cue("default")
            self.play(Indicate(VGroup(t_on, l_on), color=GOLD_LIGHT), run_time=0.9)
        self.ms = VGroup(src, t_off, l_off, t_on, l_on, base, b1, b2, pl)

        with self.say("c7_07"):
            self.play(FadeOut(self.ms), run_time=0.5)
            ttl = VGroup(T("Save More Tomorrow", 40, GOLD, weight=BOLD), T("Thaler & Benartzi (2004)", 22, MUTED)).arrange(DOWN, buff=0.15).to_edge(UP, buff=0.4)
            self.play(FadeIn(ttl, shift=0.2 * DOWN), run_time=0.6)
            self.cue("raises")
            steps = [3.5, 6.5, 9.4, 11.6, 13.6]
            s = 0.3
            bars_ = VGroup(*[bar(v * s, 1.3, interpolate_color(ManimColor(BLUE), ManimColor(GOLD), i / 4)) for i, v in enumerate(steps)]).arrange(RIGHT, buff=0.5, aligned_edge=DOWN)
            bars_.move_to(0.6 * DOWN, aligned_edge=DOWN).shift(2.0 * DOWN)
            base = Line(bars_.get_corner(DL) + LEFT * 0.4, bars_.get_corner(DR) + RIGHT * 0.4).set_stroke(GREY_, 2)
            labs = VGroup(T("start", 20, MUTED).next_to(bars_[0], DOWN, buff=0.15),
                          *[T(f"raise {i}", 20, MUTED).next_to(bars_[i], DOWN, buff=0.15) for i in range(1, 5)])
            raises = VGroup(*[Arrow(DOWN * 0.25, UP * 0.25, buff=0, color=GOLD, stroke_width=5).next_to(bars_[i], UP, buff=0.6) for i in range(1, 5)])
            self.play(Create(base), GrowFromEdge(bars_[0], DOWN), FadeIn(labs[0]), run_time=0.7)
            v0 = T("3.5%", 30, WHITE_, weight=BOLD).next_to(bars_[0], UP, buff=0.12)
            self.play_to("three", FadeIn(v0), offset=0.0)
            self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(bars_[i], DOWN), FadeIn(labs[i])) for i in range(1, 5)], lag_ratio=0.3), run_time=2.2)
            self.cue("thirteen")
            v4 = T("13.6%", 34, GOLD, weight=BOLD).next_to(bars_[4], UP, buff=0.12)
            self.play(FadeIn(v4, scale=1.3), run_time=0.6)
            avg = T("average savings rate, participants", 20, GREY_).next_to(base, DOWN, buff=0.6)
            self.play(FadeIn(avg), run_time=0.4)
        self.smt = VGroup(ttl, bars_, base, labs, v0, v4, avg)

        with self.say("c7_08"):
            self.play(FadeOut(self.smt), run_time=0.5)
            slope = Line(LEFT * 5 + UP * 1.4, RIGHT * 5 + DOWN * 1.6).set_stroke(GREY_, 4)
            ball = Circle(0.3).set_fill(GOLD, 1).set_stroke(GOLD_DARK, 2).move_to(slope.get_start() + UP * 0.32 + RIGHT * 0.1)
            dest = VGroup(icon_lock().scale(0.6), T("better choice", 22, GOLD)).arrange(DOWN, buff=0.15).next_to(slope.get_end(), UP, buff=0.2)
            self.play(Create(slope), FadeIn(ball), FadeIn(dest), run_time=0.8)
            self.cue("disciplined")
            self.play(Rotate(ball, -TAU * 2), ball.animate.move_to(slope.point_from_proportion(0.82) + UP * 0.32), run_time=2.0, rate_func=rush_into)
            self.cue("easier")
            msg = H("Make the better choice the easier one.", 40, WHITE_).to_edge(UP, buff=0.6)
            self.play(FadeIn(msg, shift=0.2 * DOWN), run_time=0.7)

    def jordan(self):
        with self.say("c7_09"):
            self.clear_all(run_time=0.6)
            j = Person(JORDAN_C, "Jordan").move_to(0.6 * DOWN)
            self.play(FadeIn(j, shift=0.3 * UP), run_time=0.7)
            fr = VGroup(*[Person(c, mood="big").scale(0.5) for c in [ORANGE, "#C77DBA"]]).arrange(RIGHT, buff=0.4).move_to(LEFT * 4.4 + 1.3 * UP)
            up = VGroup(*[T("NEW", 16, GOLD, weight=BOLD).next_to(f, UP, buff=0.08) for f in fr])
            phone = VGroup(RoundedRectangle(width=1.8, height=3.0, corner_radius=0.2).set_fill(DEEP, 1).set_stroke(GREY_, 3))
            apps = VGroup(app_icon(ORANGE, "S"), app_icon("#C77DBA", "B"), app_icon(BLUE, "$"), app_icon(GOLD_DARK, "%"), app_icon(RED_, "D"), app_icon(JORDAN_C, "Z")).arrange_in_grid(3, 2, buff=0.2)
            apps.move_to(phone)
            phone.add(apps)
            phone.move_to(RIGHT * 4.4 + 0.5 * UP)
            party = VGroup(T("PAYDAY!", 34, GOLD, weight=BOLD)).move_to(2.6 * UP)
            self.play_to("Friends", FadeIn(fr, shift=0.2 * UP), FadeIn(up), offset=0.1)
            self.play_to("Shopping", FadeIn(phone, shift=0.2 * LEFT), offset=0.1)
            self.play_to("Payday", FadeIn(party, scale=1.4), offset=0.1)
            sp, sa = burst(party.get_center(), GOLD_LIGHT, 16, 1.4, 9)
            self.add(sp)
            self.play(sa, run_time=0.7)
            self.remove(sp)
            arrows = VGroup(*[Arrow(o.get_center(), j.get_center(), buff=0.8, color=ORANGE, stroke_width=3) for o in (fr, phone, party)])
            self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), run_time=0.8)
            meter = VGroup(T("spend", 22, ORANGE), RoundedRectangle(width=4.5, height=0.28, corner_radius=0.14).set_fill(NAVY_2, 1).set_stroke(PANEL_EDGE, 2), T("save", 22, GOLD)).arrange(RIGHT, buff=0.25)
            meter.to_edge(DOWN, buff=0.35)
            needle = Triangle(fill_opacity=1, color=WHITE_).scale(0.13).rotate(PI).next_to(meter[1].point_from_proportion(0) + RIGHT * 0.5, UP, buff=0.0)
            needle.move_to(meter[1].get_left() + RIGHT * 0.5 + UP * 0.25)
            self.play(FadeIn(meter), FadeIn(needle), run_time=0.5)
        self.env1 = VGroup(fr, up, phone, party, arrows)
        self.j, self.meter, self.needle = j, meter, needle

        with self.say("c7_10"):
            self.play(FadeOut(self.env1), self.j.animate.move_to(LEFT * 4.8 + 0.4 * DOWN), run_time=0.8)
            checks = VGroup()
            items = ["Savings move automatically on payday", "Shopping apps deleted", "Cheaper weekends: hiking, cooking, games", "Follow people who are honest about money"]
            for it in items:
                box = RoundedRectangle(width=0.42, height=0.42, corner_radius=0.08).set_stroke(GOLD, 2.5).set_fill(opacity=0)
                checks.add(VGroup(box, T(it, 28, WHITE_)).arrange(RIGHT, buff=0.3))
            checks.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 1.3 + 0.5 * UP)
            cues = ["automatically", "deleted", "Weekends", "following"]
            for k, (c, w) in enumerate(zip(checks, cues)):
                self.play_to(w, FadeIn(c, shift=0.2 * RIGHT), offset=0.0)
                tick = VMobject().set_points_as_corners([[-0.12, 0, 0], [-0.03, -0.1, 0], [0.15, 0.12, 0]]).set_stroke(GOLD, 5).move_to(c[0])
                self.play(Create(tick), self.needle.animate.shift(RIGHT * 0.8), run_time=0.5)
                c.add(tick)
        with self.say("c7_11"):
            words = VGroup(T("easy", 34, GOLD, weight=BOLD), T("visible", 34, GOLD, weight=BOLD), T("normal", 34, GOLD, weight=BOLD)).arrange(RIGHT, buff=0.8).next_to(checks, DOWN, buff=0.6)
            self.play_to("heroic", checks.animate.set_opacity(0.6), offset=0.0)
            for w, k in zip(words, ["easy", "visible", "normal"]):
                self.play_to(k, FadeIn(w, shift=0.15 * UP), offset=0.1)
            self.cue("shift")
            self.play(self.needle.animate.shift(RIGHT * 0.6), self.j.mood("big"), self.j.body.animate.set_fill(GOLD_DARK), self.j.head.animate.set_fill(GOLD), run_time=2.0)
        self.env2 = VGroup(checks, words, self.j, self.meter, self.needle)

        with self.say("c7_12"):
            self.play(FadeOut(self.env2), run_time=0.6)
            c1 = Circle(1.6).set_fill(BLUE, 0.25).set_stroke(BLUE, 3).shift(LEFT * 1.2 + 0.5 * UP)
            c2 = Circle(1.6).set_fill(GOLD, 0.25).set_stroke(GOLD, 3).shift(RIGHT * 1.2 + 0.5 * UP)
            c3 = Circle(1.6).set_fill(ORANGE, 0.2).set_stroke(ORANGE, 3).shift(1.5 * DOWN)
            l1 = T("Knowledge", 28, WHITE_, weight=SEMIBOLD).move_to(c1.get_center() + LEFT * 0.6 + UP * 0.4)
            l2 = T("Habits", 28, WHITE_, weight=SEMIBOLD).move_to(c2.get_center() + RIGHT * 0.6 + UP * 0.4)
            l3 = T("Environment", 28, WHITE_, weight=SEMIBOLD).move_to(c3.get_center() + DOWN * 0.6)
            self.play_to("literacy", DrawBorderThenFill(c1), FadeIn(l1), offset=0.0)
            src = T("Lusardi & Mitchell (2014), Journal of Economic Literature", 18, GREY_).to_corner(DR, buff=0.3)
            self.play(FadeIn(src), run_time=0.4)
            self.play_to("habits", DrawBorderThenFill(c2), FadeIn(l2), offset=0.0)
            self.play_to("environment", DrawBorderThenFill(c3), FadeIn(l3), offset=0.0)
            star = Star(5, outer_radius=0.3, inner_radius=0.13).set_fill(GOLD_LIGHT, 1).set_stroke(width=0).move_to((c1.get_center() + c2.get_center() + c3.get_center()) / 3)
            self.play(GrowFromCenter(star), run_time=0.5)
        with self.say("c7_13"):
            self.clear_all(run_time=0.7)
            q1 = T("How do we build a mindset", 46, WHITE_, weight=BOLD)
            q2 = T("that works with our psychology,", 46, WHITE_, weight=BOLD)
            q3 = T("not against it?", 46, GOLD, weight=BOLD)
            qs = VGroup(q1, q2, q3).arrange(DOWN, buff=0.25)
            self.play_to("build", FadeIn(q1, shift=0.2 * UP), offset=0.0)
            self.play_to("works", FadeIn(q2, shift=0.2 * UP), offset=0.0)
            self.play_to("against", FadeIn(q3, shift=0.2 * UP), offset=0.0)
            self.play(self.camera.frame.animate.scale(0.9), run_time=2.0)
