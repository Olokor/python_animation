"""Lesson 7: Go wide, not just deep."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from manim import *
from kit import *

SKILLS = [("Accounting", MONEY_IN), ("Marketing", WARM), ("Sales", GOLD), ("Finance", BLUE),
          ("Law", STEEL), ("Leadership", JORDAN), ("Operations", ALEX), ("Negotiation", MONEY_OUT)]


def board(n=8, sq=0.9):
    g = VGroup()
    for i in range(n):
        for j in range(n):
            c = ManimColor("#2A3550") if (i + j) % 2 == 0 else ManimColor("#1A2236")
            g.add(Square(sq, fill_color=c, fill_opacity=1, stroke_width=0).move_to([(i - n / 2 + 0.5) * sq, (j - n / 2 + 0.5) * sq, 0]))
    frame = Square(sq * n + 0.2, stroke_color=WOOD, stroke_width=10).move_to(g)
    return VGroup(frame, g)


class L07GoWide(DocScene):
    def construct(self):
        self.chapter_card(7, "Go Wide, Not Just Deep", "h01")

        # ---------------------------------------------- h02: one piece, close up
        brd = board(8, 0.86).move_to([0, -0.1, 0])
        squares = brd[1]
        pieces = VGroup()
        piece_pos = [(1, 6), (3, 6), (5, 6), (6, 4), (6, 1), (4, 1), (2, 1), (1, 3)]
        for (name, col), (i, j) in zip(SKILLS, piece_pos):
            p = chess_piece(col, 0.75).move_to(squares[i * 8 + j].get_center())
            lab = body(name, 15, TEXT, weight=BOLD).next_to(p, DOWN, buff=0.04)
            pieces.add(VGroup(p, lab))
        my = VGroup(chess_piece(ALEX, 0.75).move_to(squares[3 * 8 + 3].get_center()))
        my.add(body("My job skill", 15, ALEX, weight=BOLD).next_to(my[0], DOWN, buff=0.04))
        al = alex(pose="carry", mood="smile", size=1.6).move_to_feet(squares[4 * 8 + 3].get_center() + DOWN * 0.4)
        with self.beat("h02") as b:
            self.add(brd, my, al)
            self.frame.set(width=3.2).move_to(VGroup(my, al).get_center())
            glowp = glow(0.9, ALEX, 0.4).move_to(my[0])
            self.play(FadeIn(glowp), Indicate(my, color=ALEX, scale_factor=1.15), run_time=1.0)
            self.play(al.blink(), run_time=0.3)
            self.wait(max(0.2, b.d - 1.8))

        # ---------------------------------------------- h03: pull back to the whole board
        with self.beat("h03") as b:
            self.add(pieces)
            pieces.set_opacity(0)
            self.play(self.frame.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=min(4.5, b.d * 0.6), rate_func=rate_functions.ease_in_out_sine)
            self.play(LaggedStart(*[p.animate.set_opacity(1) for p in pieces], lag_ratio=0.15), al.to(mood="shocked"), run_time=2.0)
            self.play(al.to(mood="worried"), run_time=0.4)

        # ---------------------------------------------- h04: Tola's cakes, no marketing
        with self.beat("h04") as b:
            self.play(*self.fade_all(), run_time=0.6)
            street = VGroup(Rectangle(width=20, height=10, fill_color=SKY_NIGHT, fill_opacity=1, stroke_width=0),
                            Rectangle(width=20, height=2.4, fill_color=ManimColor("#20283A"), fill_opacity=1, stroke_width=0).move_to([0, -3.2, 0]))
            tola_shop = shopfront("TOLA'S CAKES", ManimColor("#F4A6C0"), 5.6, 4.2).move_to([-3.6, -0.1, 0])
            femi_shop = shopfront("FEMI'S BURGERS", WARM, 5.6, 4.2).move_to([3.6, -0.1, 0])
            cakes = VGroup(*[cake(s=0.55) for _ in range(4)]).arrange(RIGHT, buff=0.06).move_to(tola_shop.window).shift(DOWN * 0.2)
            tola = Person(extra_style(ManimColor("#F4A6C0"), 0, "bob"), mood="smile", size=2.0).move_to_feet([-1.6, -3.4, 0])
            self.play(FadeIn(street), FadeIn(tola_shop), FadeIn(femi_shop), FadeIn(cakes), FadeIn(tola), run_time=0.8)
            stars = star_row(5, size=0.18).next_to(tola_shop.sign, UP, buff=0.15)
            self.play(FadeIn(stars, shift=UP * 0.1), run_time=0.5)
            weed = VGroup(*[Circle(radius=r, stroke_color=WOOD, stroke_width=2) for r in (0.28, 0.2, 0.12)]).move_to([-7.5, -2.9, 0])
            self.wait(max(0.2, b.d * 0.35 - 1.3))
            self.play(weed.animate.move_to([0.0, -2.9, 0]).rotate(-TAU * 2), run_time=2.2, rate_func=rate_functions.linear)
            self.remove(weed)
            self.play(cakes.animate.set_color(MUTED).set_opacity(0.6), tola.to(mood="sad"), run_time=1.2)
            nob = tag("NOBODY KNOWS", MONEY_OUT, 18).next_to(tola_shop, DOWN, buff=0.15)
            self.play(FadeIn(nob), run_time=0.4)

        # ---------------------------------------------- h05: Femi's queue, no numbers
        with self.beat("h05") as b:
            femi = Person(extra_style(WARM, 3, "short"), pose="present_r", mood="grin", size=2.0).move_to_feet([1.3, -3.4, 0])
            q = VGroup(*[silhouette(size=1.7) for _ in range(6)])
            for i, s_ in enumerate(q):
                s_.move_to_feet([4.0 + i * 0.6, -3.5, 0])
            self.play(FadeIn(femi), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(s_, shift=LEFT * 0.4) for s_ in q], lag_ratio=0.15), run_time=1.4)
            till = VGroup(RoundedRectangle(corner_radius=0.12, width=3.0, height=1.0, fill_color=PANEL, fill_opacity=0.96, stroke_color=LINE, stroke_width=2),
                          ).move_to([4.9, 3.2, 0])
            sale = mono("Sale +$6", 22, MONEY_IN).move_to(till[0].get_center() + UP * 0.2)
            cost = mono("Cost -$8", 22, MONEY_OUT).move_to(till[0].get_center() + DOWN * 0.2)
            self.wait(max(0.2, b.d * 0.4 - 1.8))
            self.play(FadeIn(till), FadeIn(sale), FadeIn(cost), run_time=0.5)
            loss = mono("-$2 per sale", 26, MONEY_OUT).next_to(till, LEFT, buff=0.3)
            self.play(flow(q[0].top(), femi_shop.door.get_center(), MONEY_IN, n=3, kind="coin", angle=-0.5, run_time=1.2),
                      flow(femi_shop.door.get_center(), [7.6, 3.6, 0], MONEY_OUT, n=6, angle=0.5, run_time=1.6), FadeIn(loss), run_time=1.6)

        # ---------------------------------------------- h06: two closed shops
        with self.beat("h06", min_d=4.0) as b:
            closed = VGroup(*[stamp("CLOSED", MONEY_OUT, 34).move_to(s_.get_center() + UP * 0.2).set_z_index(10) for s_ in (tola_shop, femi_shop)])
            self.play(FadeOut(q), femi.to(mood="sad", pose="stand"), run_time=0.6)
            self.play(stamp_in(closed[0]), stamp_in(closed[1]), run_time=0.5)
            self.play(VGroup(tola_shop, femi_shop).animate.set_opacity(0.45), run_time=0.8)

        # ---------------------------------------------- h07: the skills wheel
        with self.beat("h07") as b:
            self.play(*self.fade_all(), run_time=0.6)
            R = 2.5
            c = np.array([1.6, -0.3, 0])
            segs = VGroup()
            labs = VGroup()
            for i, (name, col) in enumerate(SKILLS):
                a0 = PI / 2 - i * TAU / 8
                seg = AnnularSector(inner_radius=1.1, outer_radius=R, angle=TAU / 8 - 0.04, start_angle=a0 - TAU / 8 + 0.02,
                                    fill_color=col, fill_opacity=0.25, stroke_color=col, stroke_width=2).move_arc_center_to(c)
                segs.add(seg)
                mid = a0 - TAU / 16
                lab = body(name, 18, TEXT, weight=BOLD).move_to(c + (R + 0.6) * np.array([np.cos(mid), np.sin(mid), 0]))
                labs.add(lab)
            hubc = Circle(radius=1.0, fill_color=PANEL, fill_opacity=1, stroke_color=GOLD, stroke_width=3).move_to(c)
            hubt = head("BUSINESS", 22, GOLD).move_to(c)
            al2 = alex(pose="think", mood="thinking", size=2.4).move_to_feet([-5.4, -3.3, 0])
            self.play(FadeIn(al2), LaggedStart(*[FadeIn(s_) for s_ in segs], lag_ratio=0.08), FadeIn(labs), FadeIn(hubc), FadeIn(hubt), run_time=1.4)
            per = (b.d - 2.0) / 8
            icons = [icon_ledger(), icon_chart(), book_icon(), notebook_page(1.0, 0.7)]
            for i, s_ in enumerate(segs):
                self.play(s_.animate.set_fill(opacity=0.85), Indicate(labs[i], color=SKILLS[i][1], scale_factor=1.15), run_time=per * 0.8)
                if i == 3:
                    self.play(al2.to(pose="present_r", mood="smile"), run_time=per * 0.2)
                else:
                    self.wait(per * 0.2)

        # ---------------------------------------------- h08: each skill feeds the next
        with self.beat("h08") as b:
            order = [1, 2, 3, 0]  # marketing -> sales -> finance -> accounting
            pts = [c + 1.8 * np.array([np.cos(PI / 2 - k * TAU / 8 - TAU / 16), np.sin(PI / 2 - k * TAU / 8 - TAU / 16), 0]) for k in order]
            arcs = VGroup(*[CurvedArrow(pts[i], pts[(i + 1) % 4], angle=-0.9, color=TEXT, stroke_width=4) for i in range(4)])
            capt = [("Marketing brings customers", WARM), ("Sales converts them", GOLD), ("Finance funds growth", BLUE), ("Accounting checks it works", MONEY_IN)]
            per = (b.d - 0.4) / 4
            for i in range(4):
                cap = body(capt[i][0], 22, capt[i][1], weight=BOLD).move_to([-3.9, 2.6 - i * 0.5, 0], aligned_edge=LEFT).shift(LEFT * 1.6)
                self.play(Create(arcs[i]), FadeIn(cap, shift=RIGHT * 0.2),
                          flow(pts[i], pts[(i + 1) % 4], capt[i][1], n=4, kind="dot", angle=-0.9, run_time=per * 0.8), run_time=per * 0.8)
                self.wait(per * 0.2)

        # ---------------------------------------------- h09: the owner connects
        with self.beat("h09") as b:
            self.play(*self.fade_all(), run_time=0.6)
            desk_c = VGroup(RoundedRectangle(corner_radius=0.2, width=2.2, height=1.4, fill_color=PANEL_HI, fill_opacity=1, stroke_color=GOLD, stroke_width=3),
                            head("OWNER", 22, GOLD)).move_to([0, -0.2, 0])
            desk_c[1].move_to(desk_c[0])
            rooms = VGroup()
            for i, (name, col) in enumerate(SKILLS):
                a = PI / 2 - i * TAU / 8
                rm = VGroup(RoundedRectangle(corner_radius=0.12, width=2.2, height=0.85, fill_color=PANEL, fill_opacity=1, stroke_color=col, stroke_width=3),
                            body(name, 18, TEXT, weight=BOLD))
                rm[1].move_to(rm[0])
                rm.move_to(np.array([0, -0.2, 0]) + np.array([np.cos(a) * 4.6, np.sin(a) * 2.9, 0]))
                rooms.add(rm)
            lines_ = VGroup(*[Line(desk_c.get_center(), r.get_center(), stroke_color=GOLD, stroke_width=2).set_z_index(-1) for r in rooms])
            self.play(FadeIn(desk_c), LaggedStart(*[FadeIn(r, scale=0.8) for r in rooms], lag_ratio=0.08), run_time=1.4)
            self.play(Create(lines_), run_time=1.2)
            self.play(LaggedStart(*[ShowPassingFlash(l.copy().set_stroke(TEXT, 6), time_width=0.5) for l in lines_], lag_ratio=0.1), run_time=max(1.0, b.d * 0.5 - 2.6))
            self.wait(max(0.2, b.d * 0.5 - 0.6))
        self.show_key_line("GO WIDE ENOUGH TO SEE THE WHOLE BOARD.", hold=2.2)
        self.clear_stage(0.5)
