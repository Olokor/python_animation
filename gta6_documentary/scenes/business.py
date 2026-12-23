import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scenes.common import *  # noqa: E402,F401,F403


class Business(DocScene):
    chapter = "business"

    def construct(self):
        # ---- open
        self.begin("open")
        stars = starfield(50, 4)
        t1 = txt("CHAPTER 1", 30, GOLD, True)
        t2 = txt("THE BUSINESS EMPIRE", 72, WHITE, True)
        t3 = txt("Rockstar Games", 44, CYAN, True)
        VGroup(t1, t2, t3).arrange(DOWN, buff=0.35)
        self.play(FadeIn(stars), FadeIn(t1), run_time=0.8)
        self.play(Write(t2), run_time=1.6)
        self.play(FadeIn(t3, shift=UP * 0.2), run_time=0.8)
        self.drift("open", 0.95)
        self.end_seg("open")

        # ---- rockstar: ownership diagram
        self.begin("rockstar")
        c1 = card("Take-Two\nInteractive", "Parent company", 3.6, 2.2, PURPLE, 28)
        c2 = card("Rockstar Games", "Founded 1998", 3.6, 2.2, CYAN, 28)
        c3 = card("Grand Theft Auto", "Franchise", 3.6, 2.2, GOLD, 28)
        row = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.9).move_to([0, 0.5, 0])
        arr = VGroup(*[Arrow(row[i].get_right(), row[i + 1].get_left(), buff=0.08, color=DIM,
                             stroke_width=4, max_tip_length_to_length_ratio=0.5) for i in range(2)])
        note = txt("Enormous interactive worlds: cities, vehicles, businesses and stories",
                   28, DIM, max_w=12).move_to([0, -2.0, 0])
        self.swap(run_time=0.5)
        self.play(FadeIn(c1, shift=UP * 0.3), run_time=0.8)
        self.wait(1.5)
        self.play(GrowArrow(arr[0]), FadeIn(c2, shift=UP * 0.3), run_time=0.8)
        self.wait(3.0)
        self.play(GrowArrow(arr[1]), FadeIn(c3, shift=UP * 0.3), run_time=0.8)
        self.wait(1.0)
        self.play(FadeIn(note), run_time=0.8)
        self.drift("rockstar", 0.97)
        self.end_seg("rockstar")

        # ---- gtav: franchise timeline and units counter
        self.begin("gtav")
        line, nodes = timeline_axis([("2002", "Vice City"), ("2004", "San Andreas"),
                                     ("2008", "GTA IV"), ("2013", "GTA V")], width=10.5)
        tl = VGroup(line, *nodes).move_to([0, 1.8, 0])
        sel = txt("Selected releases", 20, DIM).next_to(tl, UP, buff=0.2)
        self.swap(tl, sel, run_time=0.6)
        self.play(nodes[3][0].animate.scale(1.8).set_color(CYAN), run_time=0.8)
        num = count_up(self, 235, 3.0, prefix="~", suffix="M", decimals=0, font_size=110,
                       color=CYAN, pos=[0, -0.8, 0])
        lab = txt("GTA V units sold, as reported by Take-Two", 28, DIM).move_to([0, -1.9, 0])
        self.play(FadeIn(lab), run_time=0.6)
        self.drift("gtav", 0.96)
        self.end_seg("gtav")

        # ---- model: from one-time sale to a platform
        self.begin("model")
        hub = card("LONG-TERM\nPLATFORM", None, 3.4, 1.8, GOLD, 30).move_to(ORIGIN)
        sat_titles = ["Game purchase", "New content", "Live events", "Players return"]
        pos = [[-4.2, 1.8, 0], [4.2, 1.8, 0], [-4.2, -1.8, 0], [4.2, -1.8, 0]]
        sats = VGroup(*[card(t, None, 3.0, 1.1, CYAN, 24).move_to(p) for t, p in zip(sat_titles, pos)])
        links = VGroup(*[Line(hub.get_center(), s.get_center(), stroke_color=DIM, stroke_width=3)
                         for s in sats])
        self.swap(links, hub, run_time=0.6)
        self.play(LaggedStart(*[FadeIn(s, scale=0.9) for s in sats], lag_ratio=0.8), run_time=4.0)
        self.drift("model", 0.97)
        self.end_seg("model")

        # ---- online: one-time vs recurring
        self.begin("online")
        r1, a1 = flow_row(["Buy", "Play", "Finish"], w=2.2, h=1.2, color=DIM, size=26)
        r2, a2 = flow_row(["Buy", "Events", "New content", "Return"], w=2.2, h=1.2, color=GOLD, size=26)
        l1 = txt("Traditional game", 26, DIM, True)
        l2 = txt("GTA Online", 26, GOLD, True)
        top = VGroup(l1, VGroup(r1, a1)).arrange(DOWN, buff=0.25).move_to([0, 1.7, 0])
        bot = VGroup(l2, VGroup(r2, a2)).arrange(DOWN, buff=0.25).move_to([0, -1.2, 0])
        end = txt("An entertainment ecosystem", 40, CYAN, True).move_to([0, -3.1, 0])
        self.swap(top, run_time=0.6)
        self.wait(3.0)
        self.play(FadeIn(bot, shift=UP * 0.2), run_time=0.8)
        self.wait(4.0)
        self.play(FadeIn(end, shift=UP * 0.2), run_time=0.8)
        self.drift("online", 0.97)
        self.end_seg("online")

        # ---- gta6: separate measures, never mixed into one chart
        self.begin("gta6")
        left = card("GTA V", "nearly 235 million units\nsold over its lifetime", 5.4, 2.4, CYAN, 40)
        right = card("GTA VI", "32.5 million units\nsold before release", 5.4, 2.4, PURPLE, 40)
        VGroup(left, right).arrange(RIGHT, buff=0.6).move_to([0, 1.5, 0])
        big = card("~$3.79 BILLION", "approximate worldwide retail sales, first 24 hours",
                   11.4, 1.8, GOLD, 48).move_to([0, -1.0, 0])
        warn = txt("Three different measures. They are not directly comparable.", 26, ORANGE,
                   max_w=12).move_to([0, -2.7, 0])
        self.swap(left, run_time=0.6)
        self.wait(1.5)
        self.play(FadeIn(right, shift=LEFT * 0.3), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(big, shift=UP * 0.3), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(warn), run_time=0.8)
        self.drift("gta6", 0.97)
        self.end_seg("gta6")

        # ---- caveat: retail sales are not profit
        self.begin("caveat")
        head = txt("RETAIL SALES ARE NOT PROFIT", 56, ORANGE, True).to_edge(UP, buff=0.8)
        cards, arrows = flow_row(["Retail sales\n(what players pay)", "Platform and\nretailer fees",
                                  "Publisher\nrevenue", "Development,\nmarketing, taxes", "Profit"],
                                 w=2.3, h=1.7, color=CYAN, size=22)
        cards.move_to([0, -0.3, 0])
        arrows = VGroup(*[Arrow(cards[i].get_right(), cards[i + 1].get_left(), buff=0.05, color=DIM,
                                stroke_width=4, max_tip_length_to_length_ratio=0.5)
                          for i in range(4)])
        cards[1][0].set_stroke(ORANGE)
        cards[3][0].set_stroke(ORANGE)
        cards[4][0].set_stroke(GOLD)
        self.swap(head, run_time=0.6)
        self.play(FadeIn(cards[0], shift=UP * 0.2), run_time=0.6)
        self.wait(2.0)
        self.play(GrowArrow(arrows[0]), FadeIn(cards[1], shift=UP * 0.2), run_time=0.6)
        self.play(GrowArrow(arrows[1]), FadeIn(cards[2], shift=UP * 0.2), run_time=0.6)
        self.wait(2.0)
        self.play(GrowArrow(arrows[2]), FadeIn(cards[3], shift=UP * 0.2), run_time=0.6)
        self.play(GrowArrow(arrows[3]), FadeIn(cards[4], shift=UP * 0.2), run_time=0.6)
        self.drift("caveat", 0.97)
        self.end_seg("caveat")

        # ---- close
        self.begin("close")
        sky = skyline(seed=5, n=24, max_h=3.0).set_opacity(0.4)
        big = glow_text(txt("AN ECONOMIC POWERHOUSE", 66, GOLD, True)).move_to([0, 1.2, 0])
        sub = txt("A successful entertainment franchise at global scale", 30, DIM).next_to(big, DOWN, buff=0.4)
        self.swap(sky, big, sub, run_time=0.8)
        self.drift("close", 0.96)
        self.end_seg("close")
