from manim import *
import numpy as np

from mindscope import style as S
from mindscope.voice import NarratedScene


class Scene08_CriticalThinking(NarratedScene):
    SCENE_KEY = "s8"
    MOOD = "hopeful"

    def construct(self):
        self.mood("hopeful")
        self.chapter("PART SEVEN", "The First Line of Defence")

        sh = S.shield(S.TRUTH, 1.3)
        with self.say("s8_01") as tr:
            self.play(DrawBorderThenFill(sh[0]), run_time=1.2)
            self.play(Create(sh[1]), run_time=0.5)
        self.play(sh.animate.scale(0.45).to_corner(UL, buff=0.5).fade(0.3), run_time=0.6)

        # believe everything <-> disbelieve everything
        track = Line(LEFT * 5.5, RIGHT * 5.5, stroke_color=S.INK_FAINT, stroke_width=6)
        lt = S.T("BELIEVE\nEVERYTHING", 24, S.EMO, weight=BOLD, line_spacing=0.8).next_to(track.get_left(), DOWN, buff=0.4)
        rt = S.T("DISBELIEVE\nEVERYTHING", 24, S.LIE, weight=BOLD, line_spacing=0.8).next_to(track.get_right(), DOWN, buff=0.4)
        mid = S.T("EVALUATE THE EVIDENCE", 26, S.TRUTH, weight=BOLD).next_to(track, UP, buff=0.55)
        x1 = S.cross_mark(S.LIE, 0.6, 8).move_to(track.get_left() + UP * 0.0)
        x2 = S.cross_mark(S.LIE, 0.6, 8).move_to(track.get_right())
        with self.say("s8_02") as tr:
            self.play(Create(track), FadeIn(lt), run_time=0.8)
            self.play(Create(x1), run_time=0.5)
        with self.say("s8_03") as tr:
            self.play(FadeIn(rt), run_time=0.6)
            self.play(Create(x2), run_time=0.5)
            dot = Dot(ORIGIN, radius=0.16, color=S.TRUTH)
            self.play(GrowFromCenter(dot), FadeIn(mid, shift=DOWN * 0.15), run_time=0.8)

        with self.say("s8_04") as tr:
            not_ = VGroup(S.T("not suspicion of everything", 24, S.INK_DIM), S.T("not rejecting every expert", 24, S.INK_DIM)).arrange(DOWN, buff=0.18).shift(DOWN * 2.3)
            self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.15) for n in not_], lag_ratio=0.4), run_time=1.2)
            strikes = VGroup(*[Line(n.get_left(), n.get_right(), stroke_color=S.LIE, stroke_width=3) for n in not_])
            self.play(Create(strikes), run_time=0.8)
        self.play(FadeOut(VGroup(track, lt, rt, x1, x2, dot, mid, not_, strikes)), run_time=0.6)

        # sort claims
        cl = S.label_box("HAS EVIDENCE", S.TRUTH, 24, w=4.0, h=0.75).move_to(LEFT * 3.3 + UP * 1.6)
        cr = S.label_box("NO EVIDENCE", S.LIE, 24, w=4.0, h=0.75).move_to(RIGHT * 3.3 + UP * 1.6)
        claims = VGroup(*[S.card(k, 1.4, 0.95, seed=i) for i, k in enumerate(["article", "post", "chart", "quote", "news", "ad"])]).arrange(RIGHT, buff=0.25).shift(DOWN * 0.3)
        good = [0, 2, 4]
        with self.say("s8_05") as tr:
            self.play(FadeIn(cl), FadeIn(cr), FadeIn(claims, lag_ratio=0.1), run_time=1.0)
            li = ri = 0
            anims = []
            for i, c in enumerate(claims):
                if i in good:
                    anims.append(c.animate.scale(0.8).move_to(cl.get_bottom() + DOWN * 0.8 + RIGHT * (li - 1) * 1.3)); li += 1
                else:
                    anims.append(c.animate.scale(0.8).set_opacity(0.45).move_to(cr.get_bottom() + DOWN * 0.8 + RIGHT * (ri - 1) * 1.3)); ri += 1
            self.play(LaggedStart(*anims, lag_ratio=0.2), run_time=max(1.2, tr.duration - 1.3))
        self.play(FadeOut(VGroup(cl, cr, claims)), run_time=0.5)

        # ---------------- the investigation ----------------------------------
        claim = S.headline_card("“This new supplement cures stress.”", S.INK, w=5.4, size=26, accent=S.EMO)
        claim.move_to(RIGHT * 2.3 + UP * 2.4)
        pause = VGroup(Rectangle(width=0.14, height=0.5, stroke_width=0, fill_color=S.TRUTH, fill_opacity=1),
                       Rectangle(width=0.14, height=0.5, stroke_width=0, fill_color=S.TRUTH, fill_opacity=1)).arrange(RIGHT, buff=0.14)
        pc = Circle(radius=0.5, stroke_color=S.TRUTH, stroke_width=4)
        pz = VGroup(pc, pause.move_to(pc)).next_to(claim, LEFT, buff=0.45)
        with self.say("s8_06") as tr:
            self.play(FadeIn(claim, shift=DOWN * 0.2), run_time=0.8)
            self.wait(tr.duration * 0.4)
            self.sfx("pop", -8)
            self.play(FadeIn(pz, scale=1.4), run_time=0.5)

        mag = S.magnifier(0.45).move_to(claim.get_left() + RIGHT * 0.4)
        with self.say("s8_07") as tr:
            self.play(FadeOut(pz), FadeIn(mag), run_time=0.5)
            self.play(mag.animate.move_to(claim.get_right() + LEFT * 0.4), run_time=1.0)

        qs = ["WHO IS MAKING THE CLAIM?", "WHAT IS THE EVIDENCE?", "WHERE DID IT COME FROM?", "WHAT ELSE COULD EXPLAIN IT?", "WHAT IF I AM WRONG?"]
        qcol = [S.TRUTH, S.TRUTH, S.TRUTH, S.VIOLET, S.EMO]
        qlist = VGroup()
        for i, (q, c) in enumerate(zip(qs, qcol)):
            num = S.T(f"{i + 1}", 22, c, weight=BOLD)
            circ = Circle(radius=0.24, stroke_color=c, stroke_width=2.5).move_to(num)
            qlist.add(VGroup(VGroup(circ, num), S.T(q, 22, S.INK, weight=BOLD)).arrange(RIGHT, buff=0.22))
        qlist.arrange(DOWN, aligned_edge=LEFT, buff=0.42).to_edge(LEFT, buff=0.55).shift(DOWN * 0.55)
        ws = RIGHT * 2.3 + DOWN * 0.9   # workspace centre
        qlist_orig = qlist.copy()

        def activate(i):
            others = [qlist[i - 1].animate.fade(0.65)] if i > 0 else []
            return [FadeIn(qlist[i], shift=RIGHT * 0.2)] + others

        # Q1: source identification
        with self.say("s8_08") as tr:
            self.play(FadeOut(mag), *activate(0), run_time=0.6)
            who = S.person(S.INK_DIM, 0.8).move_to(ws + LEFT * 1.6)
            idc = VGroup(RoundedRectangle(corner_radius=0.1, width=2.6, height=1.3, stroke_color=S.TRUTH, stroke_width=2, fill_color=S.BG_CARD, fill_opacity=1))
            idc.add(VGroup(S.T("Source: SupplementCo", 18, S.INK, weight=BOLD), S.T("sells the product", 16, S.EMO), S.T("conflict of interest", 16, S.LIE)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(idc[0]))
            idc.next_to(who, RIGHT, buff=0.4)
            link = DashedLine(claim.get_bottom(), who.get_top() + UP * 0.1, stroke_color=S.TRUTH, stroke_width=2)
            self.play(Create(link), FadeIn(who), run_time=0.7)
            self.play(FadeIn(idc, shift=LEFT * 0.2), run_time=0.6)
        q1 = VGroup(who, idc, link)

        # Q2: evidence collection
        with self.say("s8_09") as tr:
            self.play(FadeOut(q1), *activate(1), run_time=0.5)
            folder = VGroup(RoundedRectangle(corner_radius=0.1, width=2.4, height=1.6, stroke_color=S.TRUTH, stroke_width=3, fill_color=S.TRUTH, fill_opacity=0.08),
                            S.T("EVIDENCE", 16, S.TRUTH, weight=BOLD)).move_to(ws)
            folder[1].next_to(folder[0], UP, buff=0.08).align_to(folder[0], LEFT)
            docs = VGroup(S.doc_icon(0.5, S.INK_DIM), S.doc_icon(0.5, S.INK_DIM), S.doc_icon(0.5, S.INK_DIM)).arrange(RIGHT, buff=0.6).move_to(ws + UP * 1.7 + RIGHT * 3.0)
            self.play(FadeIn(folder), FadeIn(docs, lag_ratio=0.2), run_time=0.6)
            self.play(LaggedStart(*[d.animate.scale(0.8).move_to(folder[0].get_center() + RIGHT * (k - 1) * 0.6) for k, d in enumerate(docs)], lag_ratio=0.25), run_time=1.0)
            cnt = S.T("1 testimonial · 0 trials", 20, S.EMO).next_to(folder, DOWN, buff=0.2)
            self.play(FadeIn(cnt), run_time=0.4)
        q2 = VGroup(folder, docs, cnt)

        # Q3: document verification
        with self.say("s8_10") as tr:
            self.play(FadeOut(q2), *activate(2), run_time=0.5)
            chain = VGroup(S.pill("post", S.INK_DIM, 18), S.pill("blog", S.INK_DIM, 18), S.pill("press release", S.INK_DIM, 18)).arrange(RIGHT, buff=0.8).move_to(ws + UP * 0.3)
            arrs = VGroup(*[Arrow(chain[i + 1].get_left(), chain[i].get_right(), buff=0.08, stroke_width=3, color=S.INK_DIM, tip_length=0.14) for i in range(2)])
            self.play(FadeIn(chain[0]), run_time=0.3)
            self.play(GrowArrow(arrs[0]), FadeIn(chain[1]), run_time=0.5)
            self.play(GrowArrow(arrs[1]), FadeIn(chain[2]), run_time=0.5)
            orig = S.T("original source: the seller", 20, S.EMO).next_to(chain[2], DOWN, buff=0.25)
            self.play(FadeIn(orig), run_time=0.4)
        with self.say("s8_11") as tr:
            ind = VGroup(S.pill("independent lab", S.TRUTH, 18), S.pill("peer-reviewed study", S.TRUTH, 18)).arrange(RIGHT, buff=0.5).move_to(ws + DOWN * 1.5)
            q = S.T("?", 34, S.LIE, weight=BOLD)
            self.play(FadeIn(ind, shift=UP * 0.2), run_time=0.6)
            mk = VGroup(*[S.T("not found", 16, S.LIE).next_to(p, DOWN, buff=0.1) for p in ind])
            self.play(*[p.animate.set_opacity(0.4) for p in ind], FadeIn(mk), run_time=0.6)
        q3 = VGroup(chain, arrs, orig, ind, mk)

        # Q4: alternative hypotheses
        with self.say("s8_12") as tr:
            self.play(FadeOut(q3), *activate(3), run_time=0.5)
            obs = S.pill("people felt calmer", S.INK, 20).move_to(ws + UP * 0.6 + RIGHT * 0.9)
            hyps = VGroup(S.label_box("placebo", S.VIOLET, 20, w=2.0, h=0.6), S.label_box("holiday season", S.VIOLET, 20, w=2.4, h=0.6),
                          S.label_box("the supplement", S.VIOLET, 20, w=2.4, h=0.6)).arrange(RIGHT, buff=0.22).scale(0.9).move_to(ws + DOWN * 0.9 + RIGHT * 0.9)
            lines = VGroup(*[Line(obs.get_bottom(), h.get_top(), stroke_color=S.VIOLET, stroke_width=2) for h in hyps])
            self.play(FadeIn(obs), run_time=0.4)
            self.play(LaggedStart(*[AnimationGroup(Create(l), FadeIn(h)) for l, h in zip(lines, hyps)], lag_ratio=0.3), run_time=1.4)
        with self.say("s8_13") as tr:
            miss = DashedVMobject(RoundedRectangle(corner_radius=0.1, width=2.6, height=0.6, stroke_color=S.EMO, stroke_width=2.5), num_dashes=26).move_to(ws + DOWN * 2.0 + RIGHT * 0.9)
            mt = S.T("missing: a control group", 18, S.EMO).move_to(miss)
            self.play(Create(miss), FadeIn(mt), run_time=0.9)
        q4 = VGroup(obs, hyps, lines, miss, mt)

        with self.say("s8_14") as tr:
            self.play(FadeOut(q4), run_time=0.6)

        # Q5: reassessment
        conf = ValueTracker(100)
        with self.say("s8_15") as tr:
            self.play(*activate(4), run_time=0.6)
            ctr = ws + DOWN * 0.6
            arc_bg = Arc(radius=1.1, start_angle=PI, angle=-PI, arc_center=ctr, stroke_color=S.LINE, stroke_width=14)
            dial = always_redraw(lambda: Arc(radius=1.1, start_angle=PI, angle=-PI * max(conf.get_value(), 1) / 100, arc_center=ctr,
                                             stroke_color=interpolate_color(ManimColor(S.EMO), ManimColor(S.TRUTH), 1 - conf.get_value() / 100), stroke_width=14))
            num = always_redraw(lambda: S.T(f"{int(conf.get_value())}%", 34, S.INK, weight=BOLD).move_to(ctr + UP * 0.35))
            lab = S.T("how sure am I?", 20, S.INK_DIM).next_to(arc_bg, DOWN, buff=0.55)
            self.play(Create(arc_bg), FadeIn(dial), FadeIn(num), FadeIn(lab), run_time=0.8)
            self.play(conf.animate.set_value(15), run_time=max(1.0, tr.duration - 1.4), rate_func=smooth)
        dial.clear_updaters(); num.clear_updaters()

        verdict = S.headline_card("Unsupported. Needs independent trials.", S.TRUTH, w=5.4, size=24, accent=S.TRUTH).move_to(claim)
        self.play(FadeOut(VGroup(arc_bg, dial, num, lab)), ReplacementTransform(claim, verdict), Transform(qlist, qlist_orig), run_time=1.0)
        ev = S.T("vague claim  →  evaluated conclusion", 22, S.INK_DIM).next_to(verdict, DOWN, buff=0.3)
        self.play(FadeIn(ev), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(VGroup(verdict, ev, qlist, sh)), run_time=0.7)

        # ---------------- intellectual humility --------------------------------
        title = S.H("INTELLECTUAL HUMILITY", 64, S.TRUTH)
        with self.say("s8_16") as tr:
            self.wait(tr.duration * 0.55)
            self.sfx("swell", -6)
            self.play(FadeIn(title, scale=1.06), run_time=1.0)
        sub = S.T("the willingness to admit you do not know everything", 28, S.INK_DIM).next_to(title, DOWN, buff=0.4)
        with self.say("s8_17") as tr:
            self.play(FadeIn(sub, shift=UP * 0.15), run_time=0.9)
        self.play(VGroup(title, sub).animate.scale(0.6).to_edge(UP, buff=0.5), run_time=0.7)

        cb = S.closed_book(1.6, 2.2, S.INK_DIM).shift(DOWN * 0.6)
        full = S.T("“I already know.”", 26, S.INK_DIM, slant=ITALIC).next_to(cb, DOWN, buff=0.35)
        with self.say("s8_18") as tr:
            self.play(FadeIn(cb, shift=UP * 0.2), FadeIn(full), run_time=1.0)
            lockx = S.cross_mark(S.LIE, 0.4).next_to(cb, RIGHT, buff=0.3)
            self.play(FadeIn(lockx), run_time=0.4)

        book = S.open_book(4.6, S.TRUTH).shift(DOWN * 0.8)
        rays = VGroup(*[Line(ORIGIN, UP * 1.8, stroke_color=S.TRUTH, stroke_width=3, stroke_opacity=0.5).rotate(a, about_point=ORIGIN)
                        for a in np.linspace(-0.9, 0.9, 9)]).move_to(book.get_top() + UP * 0.9)
        bglow = S.glow(book[0:2], S.TRUTH, layers=6, spread=0.05, opacity=0.12)
        disc = S.T("room for discovery", 26, S.TRUTH).next_to(book, DOWN, buff=0.35)
        with self.say("s8_19") as tr:
            self.play(FadeOut(VGroup(full, lockx)), ReplacementTransform(cb, book), run_time=1.1)
            self.sfx("shimmer", -6)
            self.play(FadeIn(bglow), LaggedStart(*[Create(r) for r in rays], lag_ratio=0.08), FadeIn(disc), run_time=1.4)
        self.wait(0.8)
        self.play(FadeOut(VGroup(title, sub, book, rays, bglow, disc)), run_time=0.7)

        self.show_statement(["INTELLECTUAL HUMILITY IS", "THE BEGINNING OF LEARNING."], [S.INK, S.INK], size=60, glow_idx=1, hold=3.0)
        self.end_scene()
