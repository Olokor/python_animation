import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scenes.common import *  # noqa: E402,F401,F403


class Psychology(DocScene):
    chapter = "psychology"

    def construct(self):
        # ---- open
        self.begin("open")
        head = chapter_card("CHAPTER 3", "THE PSYCHOLOGY", "Why a game becomes a conversation")
        stars = starfield(50, 8)
        self.play(FadeIn(stars), FadeIn(head[0]), run_time=0.8)
        self.play(Write(head[1]), run_time=1.6)
        self.play(FadeIn(head[2], shift=UP * 0.2), run_time=0.8)
        self.wait(3.0)
        qs = VGroup(txt("Why wait years?", 40, WHITE, True),
                    txt("Why does one trailer matter?", 40, WHITE, True),
                    txt("Why a worldwide conversation?", 40, CYAN, True)).arrange(DOWN, buff=0.5)
        self.swap(qs[0], run_time=0.6)
        self.play(FadeIn(qs[1], shift=UP * 0.2), run_time=0.7)
        self.play(FadeIn(qs[2], shift=UP * 0.2), run_time=0.7)
        self.drift("open", 0.97)
        self.end_seg("open")

        # ---- anticipation: expectation builds over time (illustrative)
        self.begin("anticipation")
        ax_x = Line([-4.8, -1.8, 0], [4.8, -1.8, 0], stroke_color=DIM, stroke_width=3)
        ax_y = Line([-4.8, -1.8, 0], [-4.8, 1.9, 0], stroke_color=DIM, stroke_width=3)
        lx = txt("Time", 24, DIM).next_to(ax_x, DOWN, buff=1.0).align_to(ax_x, RIGHT)
        ly = txt("Expectation", 24, DIM).next_to(ax_y, UP, buff=0.15)
        cv = curve(lambda u: u ** 2.2, w=9.4, h=3.5, color=GOLD).move_to([0, 0.05, 0])
        marks, labels = VGroup(), VGroup()
        for u, name in [(0.18, "Trailer"), (0.42, "Announcement"), (0.66, "Screenshots"), (0.9, "Rumours")]:
            x = -4.7 + 9.4 * u
            d = Dot([x, -1.8 + 3.5 * (u ** 2.2) + 0.0, 0], radius=0.12, color=CYAN)
            t = txt(name, 22, WHITE).move_to([x, -2.35, 0])
            marks.add(d)
            labels.add(t)
        note = txt("Illustrative model, not measured data", 18, DIM).to_corner(DR, buff=0.35)
        self.swap(ax_x, ax_y, lx, ly, note, run_time=0.8)
        self.play(Create(cv), LaggedStart(*[FadeIn(VGroup(m, l)) for m, l in zip(marks, labels)],
                                          lag_ratio=0.9, run_time=6.0),
                  run_time=6.0, rate_func=linear)
        self.drift("anticipation", 0.97)
        self.end_seg("anticipation")

        # ---- nostalgia: memories carried forward
        self.begin("nostalgia")
        line, nodes = timeline_axis([("2002", "Vice City"), ("2004", "San Andreas"),
                                     ("2008", "GTA IV"), ("2013", "GTA V"), ("NEXT", "GTA 6")],
                                    width=11.5)
        tl = VGroup(line, *nodes).move_to([0, 0.6, 0])
        cap = txt("Each generation brought a different experience", 34, WHITE, True).to_edge(UP, buff=0.8)
        mem = txt("Memories travel with every new installment", 30, GOLD, True).move_to([0, -2.3, 0])
        self.swap(cap, line, run_time=0.6)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.2) for n in nodes], lag_ratio=1.0),
                  run_time=7.5)
        self.play(nodes[-1][0].animate.scale(1.8).set_color(CYAN), FadeIn(mem), run_time=1.0)
        self.drift("nostalgia", 0.97)
        self.end_seg("nostalgia")

        # ---- proof: social proof spreading through a network
        self.begin("proof")
        nodes, edges, adj = make_network(24, seed=5, k=2)
        net = VGroup(nodes, *edges.values()).scale(0.8).shift(UP * 0.3)
        label = txt("Social proof: more people talking, more people curious", 28, GOLD, True)
        label.move_to([0, -3.4, 0])
        self.swap(*edges.values(), nodes, run_time=0.8)
        spread(self, nodes, edges, adj, 0, ORANGE, per_layer=0.55)
        self.play(FadeIn(label), run_time=0.6)
        self.drift("proof", 0.97)
        self.end_seg("proof")

        # ---- viral: one trailer, many conversations
        self.begin("viral")
        center = VGroup(Circle(radius=0.9, stroke_color=ORANGE, stroke_width=4, fill_color=ORANGE,
                               fill_opacity=0.25), txt("TRAILER", 26, WHITE, True))
        center.move_to([0, 0.2, 0])
        names = ["Reactions", "Memes", "Theories", "Discussions", "Reaction videos"]
        chips = VGroup()
        links = VGroup()
        for i, nme in enumerate(names):
            ang = np.pi / 2 + i * 2 * np.pi / 5
            p = [4.0 * np.cos(ang), 0.2 + 2.2 * np.sin(ang), 0]
            c = card(nme, None, 2.5, 0.8, CYAN, 22).move_to(p)
            chips.add(c)
            links.add(Line(center.get_center(), c.get_center(), stroke_color=DIM, stroke_width=2))
        ring = VGroup(*[Dot([5.9 * np.cos(a), 0.2 + 3.05 * np.sin(a), 0], radius=0.06, color=CYAN)
                        for a in np.linspace(0, 2 * np.pi, 60, endpoint=False)])
        for d in ring[::6]:
            d.set_color(GOLD)
        foot = txt("Even people outside gaming may become aware", 26, GOLD, True).move_to([0, -3.65, 0])
        self.swap(links, center, run_time=0.7)
        self.play(LaggedStart(*[FadeIn(c, scale=0.9) for c in chips], lag_ratio=0.8), run_time=4.0)
        self.play(LaggedStart(*[FadeIn(d) for d in ring], lag_ratio=0.05), run_time=3.0)
        self.play(FadeIn(foot), run_time=0.8)
        self.drift("viral", 0.97)
        self.end_seg("viral")

        # ---- marketing: from gamers to cultural relevance
        self.begin("marketing")
        cx = [-3.5, -0.2, 0]
        r1 = Circle(radius=1.0, stroke_color=CYAN, stroke_width=3, fill_color=CYAN, fill_opacity=0.25).move_to(cx)
        r2 = Circle(radius=2.0, stroke_color=PURPLE, stroke_width=3, fill_color=PURPLE, fill_opacity=0.15).move_to(cx)
        r3 = Circle(radius=3.0, stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.08).move_to(cx)
        t1 = txt("Dedicated\ngamers", 20, WHITE, True).move_to(cx)
        t2 = txt("Curious audience", 22, WHITE, True).move_to([cx[0], cx[1] + 1.5, 0])
        t3 = txt("Culturally aware", 22, WHITE, True).move_to([cx[0], cx[1] + 2.5, 0])
        out = VGroup(txt("Culturally relevant", 44, GOLD, True),
                     txt("separates a launch from", 28, DIM),
                     txt("a cultural phenomenon", 28, DIM)).arrange(DOWN, buff=0.3).move_to([3.4, 0.2, 0])
        self.swap(r1, t1, run_time=0.7)
        self.wait(2.0)
        self.play(FadeIn(r2), FadeIn(t2), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(r3), FadeIn(t3), run_time=0.8)
        self.wait(1.5)
        self.play(FadeIn(out, shift=LEFT * 0.3), run_time=1.0)
        self.drift("marketing", 0.97)
        self.end_seg("marketing")
