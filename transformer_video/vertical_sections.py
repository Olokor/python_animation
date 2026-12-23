"""
vertical_sections.py
Storyboard for the 9:16 short-form edition (120 seconds).

This is a separate design, not a crop of the landscape video: one focus at a
time, vertical flows, large type, and everything inside the platform-safe area
(8% side margins, 10% top, 18% bottom).
"""
import numpy as np
from manim import *  # noqa: F401,F403

from transformer_scenes import *  # noqa: F401,F403
from video_config import P, PORTRAIT

L = PORTRAIT


def head(sc, text, color=None, y=5.35, size=44):
    """Big all-caps headline at the top of a section."""
    h = txt(text, size, color if color is not None else P.WHITE, weight=BOLD)
    fit(h, L.w)
    h.move_to([0, y, 0])
    return h


# =============================================================================
# p1: hook (0:00 - 0:10)
# =============================================================================
def p1(sc, beats):
    words = ["The", "bank", "was", "crowded", "because", "people", "needed", "money"]
    sent = txt("The bank was crowded\nbecause people needed money.", 38).move_to([0, 1.2, 0])
    toks = VGroup(*[TokenBox(w, color=P.CYAN, size=34, min_w=1.2) for w in words])
    rows = [VGroup(*toks[0:3]), VGroup(*toks[3:5]), VGroup(*toks[5:8])]
    for r in rows:
        r.arrange(RIGHT, buff=0.2)
    VGroup(*rows).arrange(DOWN, buff=0.3).move_to([0, 1.4, 0])
    targets = [t.get_center().copy() for t in toks]
    for t in toks:
        t.scale(0.3).move_to([0, 1.2, 0])
    title = txt("HOW CHATGPT\nPROCESSES TEXT", 60, P.WHITE, weight=BOLD).move_to([0, 4.7, 0])
    tf = chip("TRANSFORMER", P.AMBER, w=5.0, h=1.1, size=36).move_to([0, -2.4, 0])
    tf_sub = txt("a neural network architecture", 26, P.GRAY).next_to(tf, DOWN, buff=0.3)
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 1.0, 1.0, 1.6, 1.4, 1.6)
        sc.play(FadeIn(sent, shift=0.2 * UP), run_time=t[0])
        sc.sfx("pop")
        sc.play(FadeOut(sent, scale=0.5), FadeIn(toks, scale=1.0), run_time=t[1])
        sc.sfx("swoosh")
        sc.play(*[tk.animate.scale(1 / 0.3).move_to(p) for tk, p in zip(toks, targets)], run_time=t[2], rate_func=rush_from)
        sc.play(Write(title), run_time=t[3])
        sc.play(FadeIn(tf, shift=0.3 * UP), FadeIn(tf_sub), run_time=t[4])


# =============================================================================
# p2: tokens and embeddings (0:10 - 0:30)
# =============================================================================
def p2(sc, beats):
    words = ["The", "cat", "sat", "on", "the", "mat"]
    ids = [17, 2043, 3101, 319, 262, 5987]
    ys = np.linspace(3.2, -2.0, 6)
    rng = np.random.RandomState(4)
    cols_x = [-2.45, 0.05, 2.45]
    hdr = VGroup(txt("TOKENS", 26, P.CYAN, weight=BOLD).move_to([cols_x[0], 4.55, 0]),
                 txt("IDs", 26, P.BLUE, weight=BOLD).move_to([cols_x[1], 4.55, 0]),
                 txt("VECTORS", 26, P.VIOLET, weight=BOLD).move_to([cols_x[2], 4.55, 0]))
    tokb = VGroup(*[TokenBox(w, color=P.CYAN, size=32, min_w=1.5).move_to([cols_x[0], y, 0]) for w, y in zip(words, ys)])
    idb = VGroup()
    for i, y in zip(ids, ys):
        b = TokenBox(str(i), color=P.BLUE, size=26, min_w=1.2, pad_x=0.15, fill=P.PANEL2)
        b[1].become(mono(str(i), 26, P.WHITE).move_to(b[0]))
        idb.add(b.move_to([cols_x[1], y, 0]))
    vecs = VGroup(*[VectorDisplay(rng.uniform(-1, 1, 4), cell_w=0.42, cell_h=0.46, horizontal=True, numbers=False)
                    .move_to([cols_x[2] + 0.1, y, 0]) for y in ys])
    a1 = VGroup(*[arrow_between(a.get_right(), b.get_left(), P.GRAY, 2.5, 0.12, 0.04) for a, b in zip(tokb, idb)])
    a2 = VGroup(*[arrow_between(a.get_right(), b.get_left(), P.GRAY, 2.5, 0.12, 0.04) for a, b in zip(idb, vecs)])
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 1.0, 2.0, 1.0)
        sc.play(FadeIn(hdr[0]), run_time=t[0])
        sc.sfx("tick")
        sc.play(lag_in(list(tokb), t[1], 0.15, shift=0.2 * RIGHT), run_time=t[1])
        sc.play(sc.cap("1  SPLIT INTO TOKENS", P.CYAN), run_time=t[2])
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 0.6, 2.0, 0.8)
        sc.play(FadeIn(hdr[1]), run_time=t[0])
        sc.play(lag_in(list(a1), t[1], 0.15, shift=0.0), lag_in(list(idb), t[1], 0.15, shift=0.2 * RIGHT), run_time=t[1])
        sc.play(sc.cap("2  EACH TOKEN GETS AN ID", P.BLUE), run_time=t[2])
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 0.8, 3.2, 1.6)
        sc.play(FadeIn(hdr[2]), run_time=t[0])
        sc.sfx("swoosh")
        sc.play(lag_in(list(a2), t[1], 0.15, shift=0.0), lag_in(list(vecs), t[1], 0.15, shift=0.2 * RIGHT), run_time=t[1])
        sc.play(sc.cap("3  IDs BECOME VECTORS", P.VIOLET),
                LaggedStart(*[Indicate(v, color=P.AMBER, scale_factor=1.12) for v in vecs], lag_ratio=0.2), run_time=t[2])


# =============================================================================
# p3: self-attention (0:30 - 1:05)
# =============================================================================
def p3(sc, beats):
    # ---- beat 0: what does "it" refer to?
    row1 = token_row(["The", "animal", "was", "tired"], size=34, color=P.CYAN, buff=0.16).move_to([0, 3.5, 0])
    row2 = token_row(["because", "it", "ran", "all", "day"], size=34, color=P.CYAN, buff=0.14, max_width=7.5)
    row2.move_to([0, 2.1, 0])
    it, animal, tired, day = row2[1], row1[1], row1[3], row2[4]
    hl = txt("What does \"it\" refer to?", 42, P.AMBER, weight=BOLD)
    fit(hl, L.w)
    hl.move_to([0, 5.3, 0])
    ar1 = ArcBetweenPoints(it.get_top(), animal.get_bottom(), angle=-0.7, stroke_color=P.AMBER, stroke_width=8)
    ar2 = ArcBetweenPoints(it.get_top() + 0.1 * RIGHT, tired.get_bottom(), angle=0.6, stroke_color=P.CYAN, stroke_width=3.5)
    ar3 = ArcBetweenPoints(it.get_bottom(), day.get_bottom(), angle=1.2, stroke_color=P.BLUE, stroke_width=2)
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 1.4, 1.2, 1.4, 1.6, 1.6)
        sc.play(FadeIn(row1, shift=0.2 * UP), FadeIn(row2, shift=0.2 * UP), run_time=t[0])
        sc.play(Write(hl), run_time=t[1])
        sc.play(Indicate(it, color=P.AMBER, scale_factor=1.3), FadeIn(halo(it)), run_time=t[2])
        sc.play(Create(ar1), Create(ar2), Create(ar3), run_time=t[3])
        sc.play(sc.cap("EVERY TOKEN LOOKS AT EVERY TOKEN", P.WHITE, 30), run_time=t[4])

    # ---- beat 1: Q K V and the comparison
    sc.clear(0.5)
    legend = VGroup(
        VGroup(txt("Q", 52, P.CYAN, weight=BOLD), txt("what I am looking for", 30)).arrange(RIGHT, buff=0.4),
        VGroup(txt("K", 52, P.AMBER, weight=BOLD), txt("what I offer for matching", 30)).arrange(RIGHT, buff=0.4),
        VGroup(txt("V", 52, P.VIOLET, weight=BOLD), txt("what I contribute", 30)).arrange(RIGHT, buff=0.4),
    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 4.0, 0])
    names = ["animal", "tired", "day"]
    scores = [2.0, 1.0, 0.1]
    ys = [0.9, -0.5, -1.9]
    q_vec = VectorDisplay([0.7, -0.2, 0.5, 0.9], cell_w=0.42, cell_h=0.5, horizontal=True, numbers=False,
                          color_fn=lambda v, m: interpolate_color(P.PANEL2, P.CYAN, 0.2 + 0.8 * abs(v))).move_to([-2.4, -0.5, 0])
    q_lbl = txt("Q of \"it\"", 28, P.CYAN).next_to(q_vec, UP, buff=0.2)
    k_vecs = VGroup(*[VectorDisplay(np.random.RandomState(50 + i).uniform(-1, 1, 4), cell_w=0.42, cell_h=0.5,
                                    horizontal=True, numbers=False,
                                    color_fn=lambda v, m: interpolate_color(P.PANEL2, P.AMBER, 0.2 + 0.8 * abs(v)))
                      .move_to([2.5, y, 0]) for i, y in enumerate(ys)])
    k_lbls = VGroup(*[txt("K " + n, 24, P.AMBER).next_to(kv, UP, buff=0.06) for n, kv in zip(names, k_vecs)])
    qr = q_vec.get_right() + 0.05 * RIGHT
    conns = VGroup(*[Line(qr, kv.get_left() + 0.05 * LEFT, stroke_color=P.AMBER, stroke_width=2 + 5 * s / 2.0,
                          stroke_opacity=0.35 + 0.65 * s / 2.0) for kv, s in zip(k_vecs, scores)])
    badges = VGroup()
    for c, s in zip(conns, scores):
        tt = mono("%.1f" % s, 26, P.WHITE)
        bd = RoundedRectangle(corner_radius=0.12, width=tt.width + 0.3, height=0.5, stroke_color=P.AMBER, stroke_width=2,
                              fill_color=P.PANEL, fill_opacity=1)
        badges.add(VGroup(bd, tt.move_to(bd)).move_to(c.point_from_proportion(0.5)))
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 3.0, 1.2, 1.6, 1.2)
        sc.sfx("tick")
        sc.play(lag_in(list(legend), t[0], 0.35, shift=0.2 * RIGHT), sc.cap("QUERY - KEY - VALUE", P.WHITE, 32), run_time=t[0])
        sc.play(FadeIn(q_vec), FadeIn(q_lbl), FadeIn(k_vecs), FadeIn(k_lbls), run_time=t[1])
        sc.sfx("swoosh")
        sc.play(Create(conns, lag_ratio=0.2), *[packet_move(c, P.CYAN, rt=t[2]) for c in conns], run_time=t[2])
        sc.play(lag_in(list(badges), t[3], 0.3, shift=0.0, scale=0.4), run_time=t[3])

    # ---- beat 2: softmax makes weights; animal wins
    w_show = [0.66, 0.24, 0.10]
    new_badges = VGroup()
    for b, w_, c in zip(badges, w_show, conns):
        tt = mono("%.2f" % w_, 26, P.GREEN)
        bd = RoundedRectangle(corner_radius=0.12, width=tt.width + 0.3, height=0.5, stroke_color=P.GREEN, stroke_width=2,
                              fill_color=P.PANEL, fill_opacity=1)
        new_badges.add(VGroup(bd, tt.move_to(bd)).move_to(b))
    sm_lbl = txt("SOFTMAX", 34, P.GREEN, weight=BOLD).move_to([0, -3.4, 0])
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.6, 2.2, 1.0)
        sc.play(FadeIn(sm_lbl, scale=0.8), run_time=t[0])
        sc.sfx("ping")
        sc.play(*[Transform(b, nb) for b, nb in zip(badges, new_badges)],
                conns[0].animate.set_stroke(P.GREEN, width=11, opacity=1.0), conns[1].animate.set_stroke(P.GREEN, width=5, opacity=0.6),
                conns[2].animate.set_stroke(P.GREEN, width=2, opacity=0.3), run_time=t[1])
        sc.play(Indicate(badges[0], color=P.AMBER, scale_factor=1.3), Circumscribe(k_lbls[0], color=P.AMBER), run_time=t[2])

    # ---- beat 3: heatmap
    sc.clear(0.5)
    toks = ["animal", "was", "tired", "it", "ran"]
    W = np.array([
        [1.00, 0.00, 0.00, 0.00, 0.00],
        [0.70, 0.30, 0.00, 0.00, 0.00],
        [0.40, 0.15, 0.45, 0.00, 0.00],
        [0.58, 0.06, 0.16, 0.20, 0.00],
        [0.20, 0.10, 0.15, 0.35, 0.20],
    ])
    M = AttentionMatrix(toks, W, cell=0.95, label_size=24, number_size=16, causal=True)
    M.move_to([0.35, 1.3, 0])
    out_vec = VectorDisplay([0.8, -0.1, 0.3, 0.6], cell_w=0.55, cell_h=0.55, horizontal=True, numbers=False,
                            color_fn=lambda v, m: interpolate_color(P.PANEL2, P.AMBER, 0.2 + 0.8 * abs(v))).move_to([0, -2.9, 0])
    out_lbl = txt("updated representation of \"it\"", 26, P.AMBER).next_to(out_vec, UP, buff=0.25)
    head_t = txt("ATTENTION HEATMAP", 40, P.WHITE, weight=BOLD).move_to([0, 5.3, 0])
    mask = M.build_mask()
    with sc.say(beats[3]) as tr:
        t = sc.split(tr, 1.6, 2.6, 1.4, 2.0, 1.8, 1.6)
        sc.play(FadeIn(head_t), FadeIn(M.grid), FadeIn(M.top_labels), FadeIn(M.left_labels), run_time=t[0])
        sc.play(M.reveal_cells([c for i in range(5) for c in M.row_cells(i)], t[1], 0.06), run_time=t[1])
        sc.play(FadeIn(mask), run_time=t[2])
        rr = M.row_rect(3)
        sc.play(Create(rr), run_time=t[3])
        sc.play(FadeIn(out_vec, shift=0.3 * UP), FadeIn(out_lbl),
                packet_move(Line(rr.get_bottom(), out_vec.get_top()), P.AMBER, rt=t[4]), run_time=t[4])
        sc.play(Indicate(M.grid[3][0], color=P.AMBER, scale_factor=1.25), run_time=t[5])


# =============================================================================
# p4: the Transformer network (1:05 - 1:30)
# =============================================================================
def p4(sc, beats):
    names = [("Input", P.WHITE), ("Multi-head\nattention", P.AMBER), ("Add & Normalize", P.GREEN),
             ("Feed-forward", P.VIOLET), ("Add & Normalize", P.GREEN), ("Output", P.WHITE)]
    ys = [4.6, 3.1, 1.6, 0.1, -1.4, -2.9]
    cx = 0.55
    chips = VGroup(*[chip(n, c, w=3.3, h=0.95, size=28).move_to([cx, y, 0]) for (n, c), y in zip(names, ys)])
    arrows = VGroup(*[arrow_between(chips[i].get_bottom(), chips[i + 1].get_top(), P.CYAN, 3.5, 0.16, 0.03) for i in range(5)])
    # parallel heads next to attention
    heads = VGroup(*[RoundedRectangle(corner_radius=0.1, width=0.5, height=0.5, stroke_color=c, stroke_width=3,
                                      fill_color=P.PANEL, fill_opacity=1) for c in (P.CYAN, P.AMBER, P.VIOLET)]
                   ).arrange(DOWN, buff=0.12).move_to([-2.9, ys[1], 0])
    heads_lbl = txt("heads", 22, P.GRAY).next_to(heads, DOWN, buff=0.1)
    heads_arrows = VGroup(*[arrow_between(h.get_right(), chips[1].get_left(), P.GRAY, 2, 0.1, 0.05) for h in heads])
    # feed-forward network detail
    net = NeuralNet(layers=(3, 5, 3), width=1.3, height=1.5, r=0.1, color=P.VIOLET, edge_opacity=0.35).move_to([-2.9, ys[3], 0])
    # residual connections on the right side
    def residual(y_from, chip_to):
        x = chips[0].get_right()[0] + 0.55
        s = [chips[0].get_right()[0] + 0.0, y_from, 0]
        p = VMobject(stroke_color=P.AMBER, stroke_width=4)
        p.set_points_as_corners([s, [x, y_from, 0], [x, chip_to.get_center()[1], 0], [chip_to.get_right()[0] + 0.02, chip_to.get_center()[1], 0]])
        tip = Triangle(fill_color=P.AMBER, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI / 2).move_to(p.get_end() + 0.1 * RIGHT)
        return p, tip
    y_a = (ys[0] + ys[1]) / 2
    y_b = (ys[2] + ys[3]) / 2
    res1, tip1 = residual(y_a, chips[2])
    res2, tip2 = residual(y_b, chips[4])
    res_lbl = txt("residual", 22, P.AMBER).rotate(-PI / 2).move_to([chips[0].get_right()[0] + 0.85, (y_a + ys[2]) / 2, 0])
    path_main = VMobject().set_points_as_corners([chips[0].get_top() + 0.3 * UP, chips[5].get_bottom() + 0.3 * DOWN])
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 1.8, 2.8, 2.0, 1.6, 2.0, 2.4)
        sc.play(FadeIn(chips[0]), GrowArrow(arrows[0]), FadeIn(chips[1], shift=0.2 * UP), run_time=t[0])
        sc.sfx("tick")
        sc.play(FadeIn(heads), FadeIn(heads_lbl), *[GrowArrow(a_) for a_ in heads_arrows],
                LaggedStart(*[Indicate(h, scale_factor=1.3) for h in heads], lag_ratio=0.3), run_time=t[1])
        sc.play(Create(res1), FadeIn(tip1), FadeIn(res_lbl), GrowArrow(arrows[1]), FadeIn(chips[2], shift=0.2 * UP),
                run_time=t[2])
        sc.play(GrowArrow(arrows[2]), FadeIn(chips[3], shift=0.2 * UP), run_time=t[3])
        sc.play(Create(net.edge_layers), FadeIn(net.layers), Create(res2), FadeIn(tip2), run_time=t[4])
        sc.play(GrowArrow(arrows[3]), FadeIn(chips[4], shift=0.2 * UP), GrowArrow(arrows[4]), FadeIn(chips[5], shift=0.2 * UP),
                net.forward(t[5], P.VIOLET), packet_move(path_main, P.CYAN, rt=t[5], rate_func=linear), run_time=t[5])

    # ---- beat 1: many blocks, representations refined
    sc.clear(0.5)
    bys = [3.4, 1.4, -0.6, -2.6]
    blocks = VGroup(*[chip("Block %d" % (i + 1) if i < 3 else "Block N", P.BLUE, w=3.4, h=1.0, size=32)
                      .move_to([0.8, y, 0]) for i, y in enumerate(bys)])
    dots_ = txt("...", 36, P.GRAY).move_to([1.9, -1.6, 0])
    link = VGroup(*[arrow_between(blocks[i].get_bottom(), blocks[i + 1].get_top(), P.CYAN, 3.5, 0.15, 0.03) for i in range(3)])
    state = VGroup()
    for i, y in enumerate(bys):
        mix = i / 3.0
        cf = (lambda mix: (lambda v, m: interpolate_color(P.PANEL2, interpolate_color(P.VIOLET, P.CYAN, mix),
                                                          0.25 + 0.75 * abs(v))))(mix)
        state.add(VectorDisplay(np.random.RandomState(70 + i).uniform(-1, 1, 4), cell_w=0.36, cell_h=0.5, horizontal=True,
                                numbers=False, color_fn=cf).move_to([-2.7, y, 0]))
    s_arrows = VGroup(*[arrow_between(s.get_right(), b.get_left(), P.GRAY, 2, 0.1, 0.1) for s, b in zip(state, blocks)])
    ttl = txt("REFINED AGAIN\nAND AGAIN", 46, P.CYAN, weight=BOLD).move_to([0, 5.1, 0])
    path = VMobject().set_points_as_corners([blocks[0].get_top() + 0.4 * UP, blocks[3].get_bottom() + 0.4 * DOWN])
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 2.0, 2.0, 3.0)
        sc.play(lag_in(list(blocks), t[0], 0.3, shift=0.2 * UP), FadeIn(link), FadeIn(dots_), FadeIn(ttl), run_time=t[0])
        sc.play(lag_in(list(state), t[1], 0.3, shift=0.2 * RIGHT), FadeIn(s_arrows), run_time=t[1])
        sc.sfx("ping")
        sc.play(packet_move(path, P.CYAN, rt=t[2], rate_func=linear),
                LaggedStart(*[Indicate(b, color=P.CYAN, scale_factor=1.06) for b in blocks], lag_ratio=0.3), run_time=t[2])


# =============================================================================
# p5: next-token prediction (1:30 - 1:45)
# =============================================================================
def p5(sc, beats):
    r1 = token_row(["The", "capital", "of"], size=34, color=P.CYAN, buff=0.16).move_to([0, 4.6, 0])
    r2 = token_row(["France", "is"], size=34, color=P.CYAN, buff=0.16)
    qb = TokenBox("...", color=P.AMBER, size=34, min_w=1.0)
    r2b = VGroup(r2, qb).arrange(RIGHT, buff=0.16).move_to([0, 3.5, 0])
    names = ["Paris", "London", "Berlin", "Banana"]
    probs = softmax([4.0, 2.4, 2.1, -1.5])
    ys = [1.7, 0.4, -0.9, -2.2]
    cols = [P.AMBER, P.CYAN, P.CYAN, P.GRAY]
    bars = VGroup()
    labs = VGroup()
    pct = VGroup()
    maxw = 3.6
    for n, p_, y, c in zip(names, probs, ys, cols):
        w_ = max(p_ * maxw / probs.max(), 0.05)
        b = Rectangle(width=w_, height=0.62, stroke_width=0, fill_color=c, fill_opacity=0.95)
        b.move_to([-1.4 + w_ / 2, y, 0])
        labs.add(txt(n, 32, P.WHITE, weight=BOLD).move_to([-2.9 + 0.0, y, 0]).align_to([-3.7, 0, 0], LEFT))
        pct.add(mono("%d%%" % int(round(p_ * 100)), 28, P.WHITE).move_to([-1.4 + w_ + 0.55, y, 0]))
        bars.add(b)
    scores_lbl = txt("SCORES FOR EVERY\nPOSSIBLE NEXT TOKEN", 34, P.WHITE, weight=BOLD).move_to([0, -3.7, 0])
    ill = txt("illustrative values", 22, P.GRAY).move_to([0, 2.65, 0])
    paris = TokenBox("Paris", color=P.AMBER, size=34, min_w=1.2)
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 1.4, 1.2, 2.4, 1.4, 1.6)
        sc.play(lag_in(list(r1), t[0] * 0.5, 0.2, shift=0.2 * UP), lag_in(list(r2) + [qb], t[0] * 0.5, 0.2, shift=0.2 * UP),
                run_time=t[0])
        sc.play(FadeIn(ill), FadeIn(labs), run_time=t[1])
        sc.sfx("tick")
        sc.play(*[GrowFromEdge(b, LEFT) for b in bars], lag_in(list(pct), t[2], 0.2, shift=0.0), run_time=t[2])
        sc.play(Indicate(bars[0], color=P.WHITE, scale_factor=1.06), Indicate(labs[0], color=P.AMBER), run_time=t[3])
        paris.move_to(labs[0].get_center())
        sc.play(TransformFromCopy(labs[0], paris), run_time=t[4] * 0.4)
        sc.play(paris.animate.move_to(qb.get_center()), FadeOut(qb), FadeIn(scores_lbl), run_time=t[4] * 0.6)


# =============================================================================
# p6: pipeline recap and call to action (1:45 - 2:00)
# =============================================================================
def p6(sc, beats):
    names = ["Text", "Tokens", "Vectors", "Attention", "Next token"]
    cols = [P.WHITE, P.CYAN, P.VIOLET, P.AMBER, P.GREEN]
    ys = np.linspace(4.6, -2.6, 5)
    chips = VGroup(*[chip(n, c, w=4.4, h=0.95, size=34).move_to([0, y, 0]) for n, c, y in zip(names, cols, ys)])
    arrows = VGroup(*[arrow_between(chips[i].get_bottom(), chips[i + 1].get_top(), P.GRAY, 3.5, 0.15, 0.03) for i in range(4)])
    path = VMobject().set_points_as_corners([chips[0].get_center(), chips[4].get_center()])

    # ---- beat 0: the whole pipeline in one vertical diagram
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 6.0, 3.6)
        sc.play(Succession(*[AnimationGroup(FadeIn(chips[i], shift=0.2 * UP), *([GrowArrow(arrows[i - 1])] if i else []))
                             for i in range(5)]), run_time=t[0])
        sc.sfx("swoosh")
        sc.play(packet_move(path, P.CYAN, rt=t[1], rate_func=linear),
                LaggedStart(*[Indicate(c, color=P.AMBER, scale_factor=1.08) for c in chips], lag_ratio=0.2), run_time=t[1])

    # ---- beat 1: call to action
    full = txt("FULL 8-MINUTE\nEXPLANATION", 54, P.CYAN, weight=BOLD)
    yt_bg = RoundedRectangle(corner_radius=0.4, width=6.4, height=1.4, stroke_width=0, fill_color=P.RED, fill_opacity=1)
    yt_icon = play_icon(P.WHITE, 1.8)
    yt_txt = txt("WATCH ON YOUTUBE", 38, P.WHITE, weight=BOLD)
    yt = VGroup(yt_icon, yt_txt).arrange(RIGHT, buff=0.3)
    fit(yt, 5.8)
    yt.move_to(yt_bg)
    yt_btn = VGroup(yt_bg, yt)
    name = txt("Transformers and Attention\nExplained With Animations", 36, P.WHITE, weight=BOLD)
    fit(name, L.w)
    full.move_to([0, 4.5, 0])
    yt_btn.move_to([0, 1.9, 0])
    name.move_to([0, -0.4, 0])
    sub = txt("search it on my channel", 28, P.GRAY).move_to([0, -2.1, 0])
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.0, 2.4, 2.4, 2.6, 2.2, 2.4)
        sc.play(*[c.animate.set_opacity(0.0) for c in chips], *[a_.animate.set_opacity(0.0) for a_ in arrows], run_time=t[0])
        sc.remove(chips, arrows)
        sc.sfx("pop")
        sc.play(FadeIn(full, shift=0.3 * UP, scale=0.9), run_time=t[1])
        sc.play(FadeIn(yt_btn, shift=0.3 * UP, scale=0.9), run_time=t[2])
        sc.play(FadeIn(name, shift=0.3 * UP), run_time=t[3])
        sc.play(FadeIn(sub), Indicate(yt_btn, color=P.RED, scale_factor=1.06), run_time=t[4])
        sc.play(Indicate(name, color=P.AMBER, scale_factor=1.04), run_time=t[5])
