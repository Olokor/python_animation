"""
landscape_sections.py
Storyboard for the 16:9 YouTube edition. One function per section; each takes
(scene, beats) where beats are the narration strings from narration.py.

Every animation inside `with sc.say(text) as tr:` is timed from the real
speech clip using sc.split(tr, w1, w2, ...), so nothing rushes ahead of the
narrator and nothing is left running after the clip ends.
"""
import numpy as np
from manim import *  # noqa: F401,F403

from transformer_scenes import *  # noqa: F401,F403
from video_config import P, LANDSCAPE

L = LANDSCAPE


# =============================================================================
# Scene 1: the hook
# =============================================================================
def s01(sc, beats):
    words = ["The", "bank", "was", "crowded", "because", "people", "needed", "money", "."]

    # ---- beat 0: the sentence arrives like a chat message
    bubble_txt = txt("The bank was crowded because people needed money.", 36)
    bubble = RoundedRectangle(corner_radius=0.35, width=bubble_txt.width + 1.0, height=bubble_txt.height + 0.8,
                              stroke_color=P.CYAN, stroke_width=3, fill_color=P.PANEL2, fill_opacity=0.95)
    bubble_txt.move_to(bubble)
    sender = txt("You", 18, P.GRAY).next_to(bubble, UP, buff=0.12).align_to(bubble, LEFT)
    msg = VGroup(bubble, bubble_txt, sender).move_to([0, 1.2, 0])
    with sc.say(beats[0]) as tr:
        a, b = sc.split(tr, 0.4, 0.6)
        sc.sfx("pop")
        sc.play(FadeIn(VGroup(bubble, sender), shift=0.4 * UP, scale=0.9), run_time=a)
        sc.play(Write(bubble_txt), run_time=b)

    # ---- beat 1: tokens -> processor -> vectors -> network -> response
    toks = token_row(words, size=26, color=P.CYAN, buff=0.12, max_width=12.4)
    toks.move_to([0, 2.55, 0])
    band = RoundedRectangle(corner_radius=0.25, width=11.5, height=0.8, stroke_color=P.BLUE, stroke_width=2.5,
                            fill_color=P.PANEL, fill_opacity=0.9).move_to([0, 1.15, 0])
    band_lbl = txt("TOKENIZE  +  EMBED", 20, P.BLUE, weight=BOLD).move_to(band)
    xs = [t.get_center()[0] for t in toks]
    rng = np.random.RandomState(3)
    vecs = VGroup(*[VectorDisplay(rng.uniform(-1, 1, 4), cell_w=0.55, cell_h=0.2, numbers=False, bracket=False)
                    for _ in words])
    for v, x in zip(vecs, xs):
        v.move_to([x, -0.15, 0])
    net = NeuralNet(layers=(4, 6, 6, 4), width=6.2, height=1.7, r=0.11).move_to([-1.6, -2.15, 0])
    resp = chip("context-aware\nresponse", P.AMBER, w=2.6, h=1.0, size=20).move_to([4.9, -2.15, 0])
    net_box = SurroundingRectangle(net, color=P.BLUE, buff=0.3, corner_radius=0.2, stroke_width=2, stroke_opacity=0.7)
    net_lbl = txt("Transformer", 18, P.BLUE).next_to(net_box, UP, buff=0.08).align_to(net_box, LEFT)
    net_in = VGroup(arrow_between([-1.6, -0.55, 0], [-1.6, -1.1, 0], P.CYAN, width=3, tip=0.15, buff=0.0), net_box, net_lbl)
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.1, 1.2, 1.4, 1.2, 2.6, 1.5, 1.0)
        sc.play(FadeOut(msg, shift=0.3 * UP), lag_in(list(toks), t[0], 0.12, shift=0.5 * UP, scale=1.2), run_time=t[0])
        sc.sfx("tick")
        sc.play(FadeIn(band, shift=0.2 * UP), FadeIn(band_lbl), run_time=t[1])
        sc.play(lag_in(list(vecs), t[2], 0.12, shift=0.5 * DOWN), run_time=t[2])
        sc.play(Create(net.edge_layers, lag_ratio=0.02), FadeIn(net.layers), FadeIn(net_in), run_time=t[3])
        sc.sfx("swoosh")
        sc.play(net.forward(t[4], P.CYAN), run_time=t[4])
        sc.play(FadeIn(resp, shift=0.3 * LEFT), run_time=t[5])
        sc.play(sc.cap("How can a computer turn words into math, and still find meaning?", P.AMBER), run_time=t[6])

    # ---- beat 2: the ambiguity of "bank"
    sc.clear(0.5)
    sent = txt("The bank was crowded because people needed money.", 34).move_to([0, 1.7, 0])
    bank_w = sent[3:7]
    q1 = VGroup(txt("bank = a building full of money?", 26, P.CYAN)).move_to([-3.1, -0.6, 0])
    q2 = VGroup(txt("bank = the side of a river?", 26, P.GRAY)).move_to([3.3, -0.6, 0])
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.0, 1.0, 1.0, 1.2)
        sc.play(FadeIn(sent, shift=0.3 * UP), run_time=t[0])
        sc.play(Circumscribe(bank_w, color=P.AMBER, time_width=1.0), run_time=t[1])
        sc.play(FadeIn(q1, shift=0.3 * UP), FadeIn(q2, shift=0.3 * UP), run_time=t[2])
        sc.play(q1[0].animate.set_color(P.AMBER), q2[0].animate.set_opacity(0.4), run_time=t[3])

    # ---- beat 3: title card
    sc.clear(0.5)
    title = txt("Transformers and Attention\nExplained With Animations", 56, P.WHITE, weight=BOLD, line_spacing=0.9)
    fit(title, 12.2, 2.6)
    title.move_to([0, 0.6, 0])
    sub = txt("How ChatGPT Understands Text", 34, P.CYAN).next_to(title, DOWN, buff=0.5)
    rule = Line([-3.2, 0, 0], [3.2, 0, 0], stroke_color=P.AMBER, stroke_width=4).next_to(sub, DOWN, buff=0.4)
    with sc.say(beats[3]) as tr:
        t = sc.split(tr, 1.6, 1.0, 0.6)
        sc.play(Write(title), run_time=t[0])
        sc.play(FadeIn(sub, shift=0.3 * UP), run_time=t[1])
        sc.play(Create(rule), run_time=t[2])


# =============================================================================
# Scene 2: what happens to text?
# =============================================================================
def s02(sc, beats):
    names = ["Input\ntext", "Tokenization", "Token\nIDs", "Embeddings", "Transformer\nblocks", "Output\nprobabilities"]
    cols = [P.WHITE, P.CYAN, P.CYAN, P.VIOLET, P.BLUE, P.AMBER]
    chips = VGroup(*[chip(n, c, w=1.8, h=1.0, size=18) for n, c in zip(names, cols)]).arrange(RIGHT, buff=0.42)
    chips.move_to([0, 2.55, 0])
    arrows = VGroup(*[arrow_between(chips[i].get_right(), chips[i + 1].get_left(), P.GRAY, width=3, tip=0.16, buff=0.04)
                      for i in range(5)])

    # ---- beat 0: the pipeline appears and a packet travels through it
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 4.0, 2.2)
        builders = []
        for i in range(6):
            builders.append(lambda rt, i=i: FadeIn(chips[i], shift=0.3 * UP, run_time=rt))
        parts = [AnimationGroup(FadeIn(chips[i], shift=0.3 * UP), *( [GrowArrow(arrows[i - 1])] if i else [] ))
                 for i in range(6)]
        sc.play(Succession(*parts), run_time=t[0])
        path = VMobject().set_points_as_corners([chips[0].get_center(), chips[5].get_center()])
        sc.play(packet_move(path, P.CYAN, rt=t[1], rate_func=linear), run_time=t[1])

    # ---- beat 1: tokenization
    pieces = ["The", "cat", "sat", "on", "the", "mat", "."]
    sentence = txt("The cat sat on the mat.", 40).move_to([0, 0.7, 0])
    row = token_row(pieces, size=32, color=P.CYAN, buff=0.4).move_to([0, 0.7, 0])
    note = txt("Illustrative split. Real tokenizers depend on their vocabulary.", 20, P.GRAY).move_to([0, -0.15, 0])
    ex_word = txt("tokenization", 30, P.WHITE).move_to([-2.8, -1.4, 0])
    ex_arrow = Arrow([-1.3, -1.4, 0], [-0.4, -1.4, 0], buff=0, color=P.GRAY, stroke_width=3, tip_length=0.18)
    ex_pieces = token_row(["token", "ization"], size=28, color=P.VIOLET, buff=0.12).move_to([1.7, -1.4, 0])
    ex_note = txt("one word can become several tokens", 20, P.VIOLET).move_to([0, -2.25, 0])
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.2, 1.2, 2.6, 1.4, 1.2, 1.4)
        sc.play(FadeIn(sentence, shift=0.2 * UP), run_time=t[0])
        sc.sfx("tick")
        sc.play(ReplacementTransform(sentence, row), run_time=t[1])
        sc.play(lag_in(list(row), t[2], 0.1, shift=0.0, scale=1.15), FadeIn(note), run_time=t[2])
        sc.play(FadeIn(ex_word, shift=0.2 * UP), run_time=t[3])
        sc.play(GrowArrow(ex_arrow), FadeIn(ex_pieces, shift=0.2 * RIGHT), run_time=t[4])
        sc.play(FadeIn(ex_note, shift=0.2 * UP), run_time=t[5])

    # ---- beat 2: token IDs
    ids = [17, 2043, 3101, 319, 262, 5987, 13]
    id_boxes = VGroup()
    id_arrows = VGroup()
    for tok, i in zip(row, ids):
        b = TokenBox(str(i), color=P.BLUE, size=22, min_w=tok.width, pad_x=0.2, fill=P.PANEL2)
        b[1].become(mono(str(i), 22, P.WHITE).move_to(b[0]))
        b.move_to([tok.get_center()[0], -0.9, 0])
        id_boxes.add(b)
        id_arrows.add(arrow_between(tok.get_bottom(), b.get_top(), P.GRAY, width=2.5, tip=0.14, buff=0.05))
    warn = txt("example IDs only, not real ChatGPT vocabulary IDs", 22, P.AMBER).move_to([0, -1.9, 0])
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.0, 3.2, 1.6, 3.5, 3.0)
        sc.play(FadeOut(note), FadeOut(ex_word), FadeOut(ex_arrow), FadeOut(ex_pieces), FadeOut(ex_note),
                run_time=t[0])
        sc.play(lag_in(list(id_arrows), t[1] * 0.45, 0.2, shift=0.0), lag_in(list(id_boxes), t[1], 0.15, shift=0.3 * DOWN),
                run_time=t[1])
        sc.play(FadeIn(warn, shift=0.2 * UP), run_time=t[2])
        sc.play(sc.cap("An ID is a lookup index, not a measurement"), run_time=t[3])
        sc.play(Indicate(id_boxes[1], color=P.AMBER, scale_factor=1.25),
                Indicate(id_boxes[0], color=P.AMBER, scale_factor=1.25), run_time=t[4])


# =============================================================================
# Scene 3: embeddings
# =============================================================================
def s03(sc, beats):
    cat_v = [0.21, -0.44, 0.73, 0.18]
    mat_v = [-0.12, 0.66, 0.31, -0.27]

    def lane(word, tid, y, vals):
        tok = TokenBox(word, color=P.CYAN, size=28, min_w=1.1).move_to([-5.4, y, 0])
        idb = TokenBox(str(tid), color=P.BLUE, size=26, min_w=1.1, fill=P.PANEL2)
        idb[1].become(mono(str(tid), 24, P.WHITE).move_to(idb[0]))
        idb.move_to([-3.5, y, 0])
        vec = VectorDisplay(vals, cell_w=1.0, cell_h=0.5, horizontal=True, size=17).move_to([3.7, y, 0])
        return tok, idb, vec

    cat_tok, cat_id, cat_vec = lane("cat", 2043, 1.1, cat_v)
    mat_tok, mat_id, mat_vec = lane("mat", 5987, -0.9, mat_v)
    table = RoundedRectangle(corner_radius=0.2, width=2.3, height=3.4, stroke_color=P.VIOLET, stroke_width=3,
                             fill_color=P.PANEL, fill_opacity=0.95).move_to([-0.8, 0.1, 0])
    grid_lines = VGroup(*[Line([-1.7, y, 0], [0.1, y, 0], stroke_color=P.DIM, stroke_width=1.2)
                          for y in np.linspace(-1.1, 1.3, 7)])
    table_lbl = txt("Embedding\ntable", 20, P.VIOLET, weight=BOLD, line_spacing=0.8).move_to([-0.8, 1.95, 0])
    grid_lines.shift(DOWN * 0.15)
    a_id1 = arrow_between(cat_id.get_right(), [-1.95, 1.1, 0], P.GRAY, width=2.5, tip=0.14)
    a_id2 = arrow_between(mat_id.get_right(), [-1.95, -0.9, 0], P.GRAY, width=2.5, tip=0.14)
    a_v1 = arrow_between([0.35, 1.1, 0], cat_vec.get_left() + LEFT * 0.1, P.VIOLET, width=2.5, tip=0.14)
    a_v2 = arrow_between([0.35, -0.9, 0], mat_vec.get_left() + LEFT * 0.1, P.VIOLET, width=2.5, tip=0.14)
    lbl_cat = txt("cat", 24, P.WHITE).next_to(cat_vec, UP, buff=0.18)
    lbl_mat = txt("mat", 24, P.WHITE).next_to(mat_vec, UP, buff=0.18)
    simple = txt("simplified example", 20, P.AMBER).move_to([3.7, -2.0, 0])

    # ---- beat 0
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 1.6, 1.6, 1.8)
        sc.play(FadeIn(cat_tok, shift=0.2 * RIGHT), FadeIn(cat_id, shift=0.2 * RIGHT),
                FadeIn(mat_tok, shift=0.2 * RIGHT), FadeIn(mat_id, shift=0.2 * RIGHT), run_time=t[0])
        sc.play(FadeIn(table), FadeIn(grid_lines), FadeIn(table_lbl), run_time=t[1])
        sc.play(GrowArrow(a_id1), GrowArrow(a_id2), run_time=t[2])

    # ---- beat 1: vectors, components light up one by one
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.5, 1.0, 2.0, 2.0, 1.0)
        sc.play(GrowArrow(a_v1), FadeIn(cat_vec, shift=0.3 * RIGHT), FadeIn(lbl_cat), run_time=t[0])
        sc.play(FadeIn(simple), run_time=t[1])
        sc.sfx("tick")
        sc.play(LaggedStart(*[Indicate(c, color=P.AMBER, scale_factor=1.15) for c in cat_vec.cells], lag_ratio=0.5),
                run_time=t[2])
        sc.play(GrowArrow(a_v2), FadeIn(mat_vec, shift=0.3 * RIGHT), FadeIn(lbl_mat), run_time=t[3] * 0.5)
        sc.play(LaggedStart(*[Indicate(c, color=P.AMBER, scale_factor=1.15) for c in mat_vec.cells], lag_ratio=0.5),
                run_time=t[3] * 0.5 + t[4])

    # ---- beat 2: real models are much bigger; no single number has a simple meaning; shared space
    sc.clear(0.5)
    big = VectorDisplay(np.random.RandomState(5).uniform(-1, 1, 24), cell_w=0.22, cell_h=0.34, horizontal=True,
                        numbers=False, bracket=True)
    fit(big, 5.0)
    big.move_to([-3.3, 1.4, 0])
    ell = txt("... hundreds to thousands of numbers", 20, P.GRAY).next_to(big, DOWN, buff=0.2)
    one = SurroundingRectangle(big.cells[9], color=P.AMBER, buff=0.04, stroke_width=3)
    qmark = txt("?", 34, P.AMBER, weight=BOLD).next_to(one, UP, buff=0.12)
    meaning = txt("meaning lives in the\npattern across all of them", 22, P.VIOLET, line_spacing=0.9).move_to([-3.3, -1.3, 0])
    space = RoundedRectangle(corner_radius=0.25, width=5.6, height=4.8, stroke_color=P.VIOLET, stroke_width=2.5,
                             fill_color=P.PANEL, fill_opacity=0.85).move_to([3.4, 0.2, 0])
    space_lbl = txt("shared representation space", 20, P.VIOLET).move_to([3.4, 2.25, 0])
    grid = VGroup(*[Line([0.8 + k * 0.6, -1.9, 0], [0.8 + k * 0.6, 1.95, 0], stroke_color=P.DIM, stroke_width=1,
                         stroke_opacity=0.5) for k in range(1, 8)],
                  *[Line([0.8 + 0.0, -1.9 + k * 0.6, 0], [6.0, -1.9 + k * 0.6, 0], stroke_color=P.DIM, stroke_width=1,
                         stroke_opacity=0.5) for k in range(1, 6)])
    pts = {"cat": [2.3, 0.7, 0], "mat": [4.6, -0.7, 0], "dog": [2.7, 1.1, 0], "river": [4.3, 1.0, 0],
           "bank": [5.0, 0.2, 0]}
    dots = VGroup()
    pkts = []
    for name, pos in pts.items():
        d = Dot(pos, radius=0.11, color=P.VIOLET)
        lb = txt(name, 18, P.WHITE).next_to(d, UP, buff=0.08)
        dots.add(VGroup(d, lb))
        pkts.append(packet_move(curve(big.get_right() + 0.2 * UP, pos, 0.4), P.VIOLET, rt=1.2))
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 2.0, 2.4, 3.4, 3.6)
        sc.play(FadeIn(big, shift=0.3 * UP), FadeIn(ell), run_time=t[0])
        sc.play(Create(one), FadeIn(qmark), run_time=t[1])
        sc.play(FadeIn(meaning, shift=0.2 * UP), FadeIn(space), FadeIn(grid), FadeIn(space_lbl), run_time=t[2])
        sc.sfx("swoosh")
        sc.play(AnimationGroup(*pkts, lag_ratio=0.25), lag_in(list(dots), t[3], 0.25, shift=0.0, scale=0.3),
                run_time=t[3])

    # ---- beat 3: embedding vs contextual representation
    sc.clear(0.5)
    s1 = token_row(["river", "bank"], size=30, color=P.CYAN).move_to([-3.4, 2.5, 0])
    s2 = token_row(["bank", "account"], size=30, color=P.CYAN).move_to([3.4, 2.5, 0])
    bank_same = [0.4, -0.3, 0.8, 0.1]
    e1 = VectorDisplay(bank_same, cell_w=0.55, cell_h=0.45, horizontal=True, numbers=False).move_to([-3.4, 1.0, 0])
    e2 = VectorDisplay(bank_same, cell_w=0.55, cell_h=0.45, horizontal=True, numbers=False).move_to([3.4, 1.0, 0])
    same_lbl = txt("same embedding for bank", 22, P.VIOLET).move_to([0, 1.0, 0])
    att = chip("attention", P.AMBER, w=2.4, h=0.8, size=22)
    att1 = att.copy().move_to([-3.4, -0.5, 0])
    att2 = att.copy().move_to([3.4, -0.5, 0])
    c1 = VectorDisplay([-0.7, 0.5, 0.2, 0.9], cell_w=0.55, cell_h=0.45, horizontal=True, numbers=False,
                       color_fn=lambda v, m: interpolate_color(P.PANEL2, P.CYAN, 0.2 + 0.8 * abs(v))).move_to([-3.4, -2.0, 0])
    c2 = VectorDisplay([0.9, -0.6, -0.1, 0.5], cell_w=0.55, cell_h=0.45, horizontal=True, numbers=False,
                       color_fn=lambda v, m: interpolate_color(P.PANEL2, P.AMBER, 0.2 + 0.8 * abs(v))).move_to([3.4, -2.0, 0])
    ctx_lbl = txt("contextual representations: different in each sentence", 22, P.AMBER).move_to([0, -3.1, 0])
    ar = lambda a, b, c=P.GRAY: arrow_between(a, b, c, width=2.5, tip=0.14, buff=0.06)
    with sc.say(beats[3]) as tr:
        t = sc.split(tr, 1.8, 2.4, 2.6, 2.6, 1.6)
        sc.play(FadeIn(s1, shift=0.2 * UP), FadeIn(s2, shift=0.2 * UP), run_time=t[0])
        sc.play(FadeIn(e1, shift=0.2 * UP), FadeIn(e2, shift=0.2 * UP), FadeIn(same_lbl), run_time=t[1])
        sc.play(FadeIn(att1), FadeIn(att2), GrowArrow(ar(e1.get_bottom(), att1.get_top())),
                GrowArrow(ar(e2.get_bottom(), att2.get_top())), run_time=t[2])
        sc.sfx("ping")
        sc.play(FadeIn(c1, shift=0.2 * DOWN), FadeIn(c2, shift=0.2 * DOWN),
                GrowArrow(ar(att1.get_bottom(), c1.get_top())), GrowArrow(ar(att2.get_bottom(), c2.get_top())),
                run_time=t[3])
        sc.play(FadeIn(ctx_lbl, shift=0.2 * UP), run_time=t[4])


# =============================================================================
# Scene 4: position matters
# =============================================================================
def s04(sc, beats):
    w1 = ["The", "dog", "chased", "the", "boy", "."]
    row1 = token_row(w1, size=34, color=P.CYAN, buff=0.16).move_to([0, 1.7, 0])
    row2 = row1.copy().move_to([0, -0.5, 0])
    dog2, boy2 = row2[1], row2[4]
    m1 = txt("the dog does the chasing", 22, P.CYAN).next_to(row1, UP, buff=0.3)
    m2 = txt("the boy does the chasing", 22, P.AMBER).next_to(row2, DOWN, buff=0.3)
    s_lbl = txt("same words, different order", 24, P.GRAY).move_to([0, 0.6, 0])

    # ---- beat 0: swap
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 2.2, 1.4, 2.6, 1.8)
        sc.play(lag_in(list(row1), t[0] * 0.6, 0.15, shift=0.2 * UP), FadeIn(m1), run_time=t[0] * 0.6)
        sc.play(FadeIn(row2, shift=0.3 * UP), run_time=t[0] * 0.4)
        sc.play(FadeIn(s_lbl), run_time=t[1])
        sc.sfx("swoosh")
        sc.play(CyclicReplace(dog2, boy2, path_arc=PI * 0.9), run_time=t[2])
        sc.play(FadeIn(m2, shift=0.2 * UP), run_time=t[3])

    # ---- beat 1: all tokens are processed at once
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.0)
        sc.play(LaggedStart(*[Indicate(m, color=P.AMBER, scale_factor=1.12) for m in row1], lag_ratio=0.08),
                sc.cap("All tokens are processed at once"), run_time=t[0])

    # ---- beat 2: position information added
    sc.clear(0.5)
    toks = ["The", "dog", "chased", "the", "boy"]
    xs = np.linspace(-4.4, 4.4, 5)
    rng = np.random.RandomState(11)
    tok_boxes = VGroup(*[TokenBox(t, color=P.CYAN, size=24, min_w=1.5).move_to([x, 2.4, 0]) for t, x in zip(toks, xs)])
    emb = VGroup(*[VectorDisplay(rng.uniform(-1, 1, 4), cell_w=0.9, cell_h=0.24, numbers=False, bracket=False)
                   .move_to([x, 1.05, 0]) for x in xs])
    plus = VGroup(*[txt("+", 30, P.GRAY).move_to([x, 0.2, 0]) for x in xs])
    pos_vec = VGroup(*[VectorDisplay(np.sin(np.arange(4) * (k + 1) * 0.9), cell_w=0.9, cell_h=0.24, numbers=False,
                                     bracket=False,
                                     color_fn=lambda v, m: interpolate_color(P.PANEL2, P.AMBER, 0.2 + 0.8 * abs(v)))
                       .move_to([x, -0.75, 0]) for k, x in enumerate(xs)])
    marks = VGroup(*[VGroup(Circle(0.2, stroke_color=P.AMBER, stroke_width=3, fill_color=P.PANEL, fill_opacity=1),
                            txt(str(k + 1), 22, P.AMBER, weight=BOLD)).move_to([x - 1.05, -0.75, 0])
                     for k, x in enumerate(xs)])
    for m in marks:
        m[1].move_to(m[0])
    eq = VGroup(*[txt("=", 30, P.GRAY).move_to([x, -1.6, 0]) for x in xs])
    mix = lambda v, m: interpolate_color(P.VIOLET, P.AMBER, 0.45 + 0.35 * v)
    res = VGroup(*[VectorDisplay(rng.uniform(0, 1, 4), cell_w=0.9, cell_h=0.24, numbers=False, bracket=False,
                                 color_fn=mix).move_to([x, -2.45, 0]) for x in xs])
    note = txt("position methods vary: added vectors, learned positions, rotations...", 20, P.GRAY).move_to([0, 3.15, 0])
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.6, 1.8, 2.0, 2.2, 2.6, 1.8, 2.0)
        sc.play(lag_in(list(tok_boxes), t[0], 0.15, shift=0.2 * DOWN), run_time=t[0])
        sc.play(lag_in(list(emb), t[1], 0.15, shift=0.2 * DOWN), run_time=t[1])
        sc.play(lag_in(list(marks), t[2], 0.2, shift=0.0, scale=0.4), run_time=t[2])
        sc.play(lag_in(list(pos_vec), t[3], 0.15, shift=0.2 * RIGHT), FadeIn(plus), run_time=t[3])
        sc.sfx("ping")
        sc.play(FadeIn(eq), lag_in(list(res), t[4], 0.15, shift=0.25 * DOWN), run_time=t[4])
        sc.play(FadeIn(note, shift=0.2 * UP), run_time=t[5])
        sc.play(LaggedStart(*[Indicate(r, color=P.AMBER, scale_factor=1.1) for r in res], lag_ratio=0.2), run_time=t[6])


# =============================================================================
# Scene 5: self-attention (the centerpiece)
# =============================================================================
def s05(sc, beats):
    sent = ["The", "animal", "did", "not", "cross", "the", "street", "because", "it", "was", "tired", "."]
    row = token_row(sent, size=24, color=P.CYAN, buff=0.1, max_width=12.6).move_to([0, -1.9, 0])
    it_i, an_i, st_i = 8, 1, 6
    it, animal, street = row[it_i], row[an_i], row[st_i]

    def arc(a, b, w, col, up=True):
        p = a.get_top() + 0.02 * UP
        q = b.get_top() + 0.02 * UP
        return ArcBetweenPoints(p, q, angle=(1 if up else -1) * 1.1, stroke_color=col, stroke_width=w)

    # ---- beat 0: "what does it refer to?"
    question = txt("What does \"it\" refer to?", 40, P.AMBER, weight=BOLD).move_to([0, 2.5, 0])
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 2.6, 1.6, 1.8, 2.0)
        sc.play(lag_in(list(row), t[0], 0.08, shift=0.2 * UP), run_time=t[0])
        sc.play(Indicate(it, color=P.AMBER, scale_factor=1.3), it.box.animate.set_stroke(P.AMBER), run_time=t[1])
        sc.play(Write(question), run_time=t[2])
        sc.play(FadeIn(halo(it)), run_time=t[3])

    # ---- beat 1: connections from "it" (attention is data-dependent, not a lookup rule)
    a1 = arc(it, animal, 7, P.AMBER)
    a2 = arc(it, street, 3.5, P.CYAN)
    others = [arc(it, row[i], 1.6, P.BLUE) for i in (0, 4, 10)]
    lbl = txt("data-dependent relationships, not a hand-written pronoun rule", 22, P.GRAY).move_to([0, 1.2, 0])
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 2.4, 2.4, 2.4, 2.0)
        sc.play(Create(a1), run_time=t[0])
        sc.play(Create(a2), *[Create(o) for o in others], run_time=t[1])
        sc.play(FadeIn(lbl, shift=0.2 * UP), run_time=t[2])
        sc.play(Indicate(a1, color=P.AMBER), run_time=t[3])

    # ---- beat 2: Q, K, V for each token
    sc.clear(0.5)
    toks = ["animal", "street", "tired", "it"]
    xs = [-4.7, -1.55, 1.6, 4.75]
    rng = np.random.RandomState(21)
    cols = {"Q": P.CYAN, "K": P.AMBER, "V": P.VIOLET}
    tbs = VGroup(*[TokenBox(w, color=(P.AMBER if w == "it" else P.CYAN), size=26, min_w=1.7).move_to([x, 2.55, 0])
                   for w, x in zip(toks, xs)])
    strips = {}
    for k, y in zip("QKV", (1.4, 0.65, -0.1)):
        c = cols[k]
        cf = (lambda c: (lambda v, m: interpolate_color(P.PANEL2, c, 0.2 + 0.8 * abs(v))))(c)
        strips[k] = VGroup(*[VectorDisplay(rng.uniform(-1, 1, 4), cell_w=0.55, cell_h=0.4, horizontal=True,
                                           numbers=False, bracket=False, color_fn=cf).move_to([x + 0.15, y, 0])
                             for x in xs])
    letters = {k: VGroup(*[txt(k, 24, cols[k], weight=BOLD).move_to([x - 1.2, y, 0]) for x in xs])
               for k, y in zip("QKV", (1.4, 0.65, -0.1))}
    legend = VGroup(
        VGroup(txt("Query", 26, P.CYAN, weight=BOLD), txt("what this token is looking for", 24)).arrange(RIGHT, buff=0.3),
        VGroup(txt("Key", 26, P.AMBER, weight=BOLD), txt("what it makes available for matching", 24)).arrange(RIGHT, buff=0.3),
        VGroup(txt("Value", 26, P.VIOLET, weight=BOLD), txt("the information it contributes", 24)).arrange(RIGHT, buff=0.3),
    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, -1.85, 0])
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.2, 1.5, 1.5, 1.5, 3.2)
        sc.play(FadeIn(tbs, shift=0.2 * UP), run_time=t[0])
        sc.sfx("tick")
        sc.play(FadeIn(strips["Q"], shift=0.2 * DOWN), FadeIn(letters["Q"]), run_time=t[1])
        sc.play(FadeIn(strips["K"], shift=0.2 * DOWN), FadeIn(letters["K"]), run_time=t[2])
        sc.play(FadeIn(strips["V"], shift=0.2 * DOWN), FadeIn(letters["V"]), run_time=t[3])
        sc.play(lag_in(list(legend), t[4], 0.3, shift=0.2 * UP), run_time=t[4])

    # ---- beat 3: query vs keys, scores on the connections
    sc.clear(0.5)
    names = ["animal", "street", "tired"]
    scores = [2.0, 1.0, 0.1]
    ys = [1.7, 0.2, -1.3]
    q_vec = VectorDisplay([0.7, -0.2, 0.5, 0.9], cell_w=0.55, cell_h=0.45, horizontal=True, numbers=False, bracket=True,
                          color_fn=lambda v, m: interpolate_color(P.PANEL2, P.CYAN, 0.2 + 0.8 * abs(v))).move_to([-4.6, 0.2, 0])
    q_lbl = txt("query of \"it\"", 22, P.CYAN).next_to(q_vec, UP, buff=0.2)
    k_vecs = VGroup(*[VectorDisplay(np.random.RandomState(30 + i).uniform(-1, 1, 4), cell_w=0.55, cell_h=0.45,
                                    horizontal=True, numbers=False, bracket=True,
                                    color_fn=lambda v, m: interpolate_color(P.PANEL2, P.AMBER, 0.2 + 0.8 * abs(v)))
                      .move_to([1.7, y, 0]) for i, y in enumerate(ys)])
    k_lbls = VGroup(*[txt("key of " + n, 22, P.AMBER).next_to(kv, LEFT, buff=0.35).shift(UP * 0.0)
                      for n, kv in zip(names, k_vecs)])
    # place key labels above vectors instead of left to leave room for lines
    for lb, kv in zip(k_lbls, k_vecs):
        lb.next_to(kv, UP, buff=0.08)
    qr = q_vec.get_right() + 0.05 * RIGHT
    conns = VGroup(*[Line(qr, kv.get_left() + 0.05 * LEFT, stroke_color=P.AMBER,
                          stroke_width=2 + 5 * s / 2.0, stroke_opacity=0.35 + 0.65 * s / 2.0)
                     for kv, s in zip(k_vecs, scores)])
    score_badges = VGroup()
    for c, s in zip(conns, scores):
        tt = mono("%.1f" % s, 24, P.WHITE)
        bd = RoundedRectangle(corner_radius=0.12, width=tt.width + 0.3, height=0.45, stroke_color=P.AMBER,
                              stroke_width=2, fill_color=P.PANEL, fill_opacity=1)
        g = VGroup(bd, tt.move_to(bd)).move_to(c.point_from_proportion(0.52))
        score_badges.add(g)
    score_lbl = txt("scores = how well the query matches each key", 22, P.GRAY).move_to([0, -2.6, 0])
    with sc.say(beats[3]) as tr:
        t = sc.split(tr, 1.4, 1.8, 2.2, 2.4, 1.6, 1.8)
        sc.play(FadeIn(q_vec, shift=0.2 * RIGHT), FadeIn(q_lbl), run_time=t[0])
        sc.play(FadeIn(k_vecs, shift=0.2 * LEFT), FadeIn(k_lbls), run_time=t[1])
        sc.sfx("swoosh")
        sc.play(*[packet_move(c, P.CYAN, rt=t[2]) for c in conns], Create(conns, lag_ratio=0.2), run_time=t[2])
        sc.play(lag_in(list(score_badges), t[3], 0.3, shift=0.0, scale=0.4), run_time=t[3])
        sc.play(*[Indicate(g, color=P.AMBER, scale_factor=1.2) for g in score_badges[:1]], run_time=t[4])
        sc.play(FadeIn(score_lbl, shift=0.2 * UP), run_time=t[5])

    # ---- beat 4: the formula
    sc.clear(0.5)
    f, parts = attention_formula(54)
    f.move_to([0, 0.9, 0])
    with sc.say(beats[4]) as tr:
        t = sc.split(tr, 1.0, 1.2, 1.2, 1.2, 1.0, 1.2)
        sc.play(Write(f[0:6]), run_time=t[0] + t[1])
        sc.play(Write(f[6:]), run_time=t[2] + t[3] + t[4])
        sc.play(Indicate(f, color=P.AMBER, scale_factor=1.05), run_time=t[5])

    # ---- beat 5: the four steps, highlighted on the formula
    steps = [
        ("1", "compare queries with keys", parts["num"], P.CYAN),
        ("2", "scale by the square root of the key dimension", parts["den"], P.AMBER),
        ("3", "softmax: scores become weights that sum to 1", parts["softmax"], P.GREEN),
        ("4", "weights blend the value vectors", parts["v_out"], P.VIOLET),
    ]
    step_rows = VGroup()
    for n, label, _, col in steps:
        badge = VGroup(Circle(0.22, stroke_color=col, stroke_width=3, fill_color=P.PANEL, fill_opacity=1),
                       txt(n, 22, col, weight=BOLD))
        badge[1].move_to(badge[0])
        step_rows.add(VGroup(badge, txt(label, 26)).arrange(RIGHT, buff=0.3))
    step_rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -1.7, 0])
    with sc.say(beats[5]) as tr:
        t = sc.split(tr, 3.0, 4.4, 3.8, 3.6)
        cur = None
        for i, (n, label, target, col) in enumerate(steps):
            bx = box_around(target, col, buff=0.12)
            anims = [Create(bx), FadeIn(step_rows[i], shift=0.2 * RIGHT)]
            if cur is not None:
                anims.append(FadeOut(cur))
            sc.sfx("tick")
            sc.play(*anims, run_time=t[i])
            cur = bx
        sc.play(FadeOut(cur), run_time=0.3)

    # ---- beat 6: numerical example, softmax, weighted values
    sc.clear(0.5)
    w = softmax(scores)
    w_show = [0.66, 0.24, 0.10]
    vals = [np.array([0.9, 0.1, -0.5, 0.7]), np.array([-0.2, 0.8, 0.4, -0.3]), np.array([0.3, -0.7, 0.9, 0.2])]
    out_vals = sum(wi * v for wi, v in zip(w_show, vals))
    ry = [1.35, 0.0, -1.35]
    tok_l = VGroup(*[txt(n, 24, P.CYAN).move_to([-5.7, y, 0]) for n, y in zip(names, ry)])
    sc_t = VGroup(*[mono("%.1f" % s, 26, P.AMBER).move_to([-4.0, y, 0]) for s, y in zip(scores, ry)])
    sm_chip = chip("softmax", P.GREEN, w=1.7, h=0.8, size=22).move_to([-2.35, 0, 0])
    sm_arrows = VGroup(*[arrow_between(s.get_right() + 0.1 * RIGHT, sm_chip.get_left(), P.GRAY, 2, 0.12, 0.04)
                         for s in sc_t])
    w_t = VGroup(*[mono("%.2f" % x, 26, P.GREEN).move_to([-0.55, y, 0]) for x, y in zip(w_show, ry)])
    times = VGroup(*[txt("x", 26, P.GRAY).move_to([0.55, y, 0]) for y in ry])
    vv = VGroup(*[VectorDisplay(v, cell_w=0.62, cell_h=0.5, horizontal=True, size=14,
                                color_fn=lambda a, m: interpolate_color(P.PANEL2, P.VIOLET, 0.2 + 0.8 * abs(a)))
                  .move_to([2.35, y, 0]) for v, y in zip(vals, ry)])
    out_arrow = arrow_between([4.05, 0, 0], [4.55, 0, 0], P.GRAY, 3, 0.16, 0.0)
    out_vec = VectorDisplay(out_vals, cell_w=0.44, cell_h=0.5, horizontal=True, size=13,
                            color_fn=lambda a, m: interpolate_color(P.PANEL2, P.AMBER, 0.2 + 0.8 * abs(a))).move_to([5.55, 0, 0])
    out_lbl = txt("new representation of \"it\"", 18, P.AMBER).move_to([5.1, 0.85, 0])
    demo = txt("simplified demonstration with made-up numbers", 22, P.AMBER).move_to([0, 2.75, 0])
    hdr = VGroup(txt("scores", 20, P.GRAY).move_to([-4.0, 2.2, 0]), txt("weights", 20, P.GRAY).move_to([-0.55, 2.2, 0]),
                 txt("values", 20, P.GRAY).move_to([2.35, 2.2, 0]))
    glow = VGroup(*[halo(wt, P.GREEN) for wt in w_t])
    with sc.say(beats[6]) as tr:
        t = sc.split(tr, 1.2, 2.0, 3.2, 2.0, 2.4, 2.4, 2.0)
        sc.play(FadeIn(demo), FadeIn(tok_l), FadeIn(sc_t, shift=0.2 * RIGHT), FadeIn(hdr[0]), run_time=t[0])
        sc.sfx("swoosh")
        sc.play(FadeIn(sm_chip, scale=0.8), *[Create(a_) for a_ in sm_arrows], run_time=t[1])
        sc.play(*[TransformFromCopy(s, wt) for s, wt in zip(sc_t, w_t)], FadeIn(hdr[1]),
                *[packet_move(a_, P.GREEN, rt=t[2]) for a_ in sm_arrows], run_time=t[2])
        sc.play(FadeIn(vv, shift=0.2 * LEFT), FadeIn(times), FadeIn(hdr[2]), run_time=t[3])
        sc.sfx("ping")
        sc.play(LaggedStart(*[Indicate(wt, color=P.AMBER, scale_factor=1.3) for wt in w_t], lag_ratio=0.3),
                *[packet_move(Line(wt.get_right(), v.get_left() + 0.35 * LEFT), P.GREEN, rt=t[4]) for wt, v in zip(w_t, vv)],
                run_time=t[4])
        sc.play(*[packet_move(curve(v.get_right(), out_vec.get_left(), 0.3 if i != 1 else 0.0), P.VIOLET, rt=t[5])
                  for i, v in enumerate(vv)], run_time=t[5])
        sc.play(GrowArrow(out_arrow), FadeIn(out_vec, shift=0.3 * RIGHT), FadeIn(out_lbl), run_time=t[6])


# =============================================================================
# Scene 6: the attention heatmap
# =============================================================================
def s06(sc, beats):
    toks = ["The", "cat", "chased", "the", "ball"]
    W = np.array([
        [1.00, 0.00, 0.00, 0.00, 0.00],
        [0.35, 0.65, 0.00, 0.00, 0.00],
        [0.10, 0.55, 0.35, 0.00, 0.00],
        [0.30, 0.10, 0.20, 0.40, 0.00],
        [0.05, 0.15, 0.40, 0.10, 0.30],
    ])
    M = AttentionMatrix(toks, W, cell=0.88, label_size=22, number_size=15, causal=True)
    M.move_to([-2.6, -0.35, 0])
    key_lbl = txt("key tokens (looked at)", 20, P.GRAY).next_to(M.top_labels, UP, buff=0.15)
    qry_lbl = txt("query tokens (looking)", 18, P.GRAY).rotate(PI / 2)
    qry_lbl.move_to([M.get_left()[0] - 0.3, M.grid.get_center()[1], 0])
    side = VGroup(
        txt("Each row = one token", 26, P.CYAN, weight=BOLD),
        txt("spreading its attention", 24, P.WHITE),
        txt("over the sequence", 24, P.WHITE),
    ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([4.3, 1.6, 0])
    scale_bar = VGroup(*[Rectangle(width=0.2, height=0.12, stroke_width=0, fill_color=heat_color(v), fill_opacity=1)
                         for v in np.linspace(0, 1, 12)]).arrange(RIGHT, buff=0).move_to([4.3, -0.5, 0])
    lo = txt("0", 18, P.GRAY).next_to(scale_bar, LEFT, buff=0.12)
    hi = txt("1", 18, P.GRAY).next_to(scale_bar, RIGHT, buff=0.12)
    scale_t = txt("attention weight", 18, P.GRAY).next_to(scale_bar, UP, buff=0.12)

    # ---- beat 0: empty grid with axes
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 2.4, 2.2, 3.2)
        sc.play(FadeIn(M.grid, scale=0.95), run_time=t[0])
        sc.play(FadeIn(M.top_labels, shift=0.2 * DOWN), FadeIn(M.left_labels, shift=0.2 * RIGHT), FadeIn(key_lbl),
                FadeIn(qry_lbl), run_time=t[1])
        sc.play(FadeIn(side, shift=0.2 * LEFT), run_time=t[2])

    # ---- beat 1: fill row by row; each row sums to 1
    sums = VGroup(*[mono("sum = %.2f" % W[i].sum(), 16, P.GRAY).move_to([M.grid.get_right()[0] + 0.85, M.grid[i].get_center()[1], 0])
                    for i in range(5)])
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.2, *([1.5] * 5), 1.4)
        sc.play(FadeIn(scale_bar), FadeIn(lo), FadeIn(hi), FadeIn(scale_t), run_time=t[0])
        cur = None
        for i in range(5):
            rr = M.row_rect(i)
            anims = [M.reveal_cells(M.row_cells(i), t[i + 1], 0.2), FadeIn(sums[i], shift=0.1 * LEFT)]
            if cur is None:
                anims.append(Create(rr))
            else:
                anims.append(ReplacementTransform(cur, rr))
            sc.sfx("tick")
            sc.play(*anims, run_time=t[i + 1])
            cur = rr
        sc.play(FadeOut(cur), run_time=t[6])

    # ---- beat 2: causal mask hides future positions
    mask = M.build_mask()
    mask_lbl = txt("causal mask: future positions\nare unavailable", 22, P.AMBER).move_to([4.4, -2.1, 0])
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.2, 3.0, 2.4, 2.0)
        sc.play(FadeOut(sums), run_time=t[0])
        sc.sfx("swoosh")
        sc.play(lag_in(list(mask), t[1], 0.08, shift=0.0), run_time=t[1])
        sc.play(FadeIn(mask_lbl, shift=0.2 * UP), run_time=t[2])
        sc.play(Indicate(M.grid[4][2], color=P.AMBER, scale_factor=1.3), Circumscribe(M.grid[4][2], color=P.AMBER),
                run_time=t[3])

    # ---- beat 3: one head, one layer, an illustration
    disclaim = VGroup(
        txt("One head, one layer", 26, P.AMBER, weight=BOLD),
        txt("an illustration, not a complete\nmap of what a model understands", 22, P.WHITE),
    ).arrange(DOWN, buff=0.2).move_to([4.3, 1.5, 0])
    with sc.say(beats[3]) as tr:
        t = sc.split(tr, 2.0, 2.4, 3.2, 2.0)
        sc.play(FadeOut(side), run_time=t[0])
        sc.play(FadeIn(disclaim, shift=0.2 * LEFT), run_time=t[1])
        sc.play(*[Indicate(M.sq(4, j), color=P.AMBER, scale_factor=1.15) for j in range(5)], run_time=t[2])
        sc.play(M.sq(4, 2).animate.set_fill(heat_color(0.7)), M.sq(4, 4).animate.set_fill(heat_color(0.45)),
                M.sq(4, 0).animate.set_fill(heat_color(0.1)), run_time=t[3])


# =============================================================================
# Scene 7: multi-head attention and the Transformer block
# =============================================================================
def s07(sc, beats):
    mini = ["The", "cat", "saw", "the", "big", "cat"]
    head_specs = [
        ("Head 1", "nearby tokens", P.CYAN, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]),
        ("Head 2", "repeated word", P.AMBER, [(1, 5), (0, 3)]),
        ("Head 3", "long-range link", P.VIOLET, [(0, 5), (2, 5)]),
    ]
    panels = VGroup()
    pw, ph = 3.9, 3.0
    for h, (name, behaviour, col, pairs) in enumerate(head_specs):
        box = RoundedRectangle(corner_radius=0.2, width=pw, height=ph, stroke_color=col, stroke_width=3,
                               fill_color=P.PANEL, fill_opacity=0.9)
        title = txt(name, 24, col, weight=BOLD).move_to(box.get_top() + 0.32 * DOWN)
        xs = np.linspace(-pw / 2 + 0.45, pw / 2 - 0.45, 6)
        words = VGroup(*[txt(w, 16, P.WHITE).move_to([x, -0.8, 0]) for w, x in zip(mini, xs)])
        dots = VGroup(*[Dot([x, -0.4, 0], radius=0.08, color=col) for x in xs])
        g = VGroup(box, title, words, dots)
        g.move_to([[-4.5, 0, 4.5][h], 1.1, 0])
        panels.add(g)
    arcs_all = []
    tags = VGroup()
    for h, (name, behaviour, col, pairs) in enumerate(head_specs):
        g = panels[h]
        dots = g[3]
        arcs = VGroup()
        for (a, b) in pairs:
            span = abs(b - a)
            arcs.add(ArcBetweenPoints(dots[a].get_center() + 0.05 * UP, dots[b].get_center() + 0.05 * UP,
                                      angle=-0.9 if span > 1 else -1.6, stroke_color=col,
                                      stroke_width=3 + (1 if span > 1 else 0)))
        arcs_all.append(arcs)
        tags.add(txt(behaviour, 22, col).next_to(g, DOWN, buff=0.2))
    illus = txt("illustrative behaviors, not guaranteed roles for real heads", 20, P.GRAY).move_to([0, -2.55, 0])

    # ---- beat 0: heads appear in parallel
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 1.6, 1.6, 1.6)
        sc.play(lag_in(list(panels), t[0], 0.3, shift=0.3 * UP), run_time=t[0])
        sc.play(FadeIn(tags[0]), FadeIn(tags[1]), FadeIn(tags[2]), run_time=t[1])
        sc.play(*[Succession(*[Indicate(g[3][k], color=P.WHITE, scale_factor=1.6) for k in range(6)]) for g in panels],
                run_time=t[2])

    # ---- beat 1: each head draws its own pattern
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 3.4, 3.4, 3.4, 1.8)
        for h in range(3):
            sc.sfx("tick")
            sc.play(Create(arcs_all[h], lag_ratio=0.3), Indicate(panels[h][0], color=head_specs[h][2], scale_factor=1.03),
                    run_time=t[h])
        sc.play(FadeIn(illus, shift=0.2 * UP), run_time=t[3])

    # ---- beat 2: concatenate and project
    sc.clear(0.5)
    hv = VGroup(*[VectorDisplay(np.random.RandomState(40 + i).uniform(-1, 1, 3), cell_w=0.5, cell_h=0.4, horizontal=True,
                                numbers=False, bracket=False,
                                color_fn=(lambda c: (lambda v, m: interpolate_color(P.PANEL2, c, 0.2 + 0.8 * abs(v))))(head_specs[i][2]))
                  for i in range(3)]).arrange(DOWN, buff=0.5).move_to([-5.0, 0.3, 0])
    hv_lbls = VGroup(*[txt("head %d output" % (i + 1), 18, head_specs[i][2]).next_to(hv[i], UP, buff=0.07) for i in range(3)])
    cat_bar = VectorDisplay(np.concatenate([np.random.RandomState(40 + i).uniform(-1, 1, 3) for i in range(3)]),
                            cell_w=0.3, cell_h=0.4, horizontal=True, numbers=False, bracket=True,
                            color_fn=lambda v, m: interpolate_color(P.PANEL2, P.BLUE, 0.2 + 0.8 * abs(v))).move_to([-1.2, 0.3, 0])
    cat_lbl = txt("concatenate", 22, P.BLUE).next_to(cat_bar, UP, buff=0.3)
    proj = chip("output\nprojection", P.VIOLET, w=2.0, h=1.1, size=22).move_to([2.0, 0.3, 0])
    outv = VectorDisplay(np.random.RandomState(77).uniform(-1, 1, 4), cell_w=0.5, cell_h=0.4, horizontal=True,
                         numbers=False).move_to([5.2, 0.3, 0])
    out_lbl = txt("combined output", 20, P.VIOLET).next_to(outv, UP, buff=0.3)
    ar = lambda a, b, c=P.GRAY: arrow_between(a, b, c, 2.5, 0.14, 0.08)
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.0, 1.0, 1.0)
        sc.play(lag_in(list(hv), t[0], 0.2, shift=0.2 * RIGHT), FadeIn(hv_lbls), run_time=t[0])
        sc.play(FadeIn(cat_bar, shift=0.2 * RIGHT), FadeIn(cat_lbl), *[GrowArrow(ar(v.get_right(), cat_bar.get_left())) for v in hv],
                run_time=t[1])
        sc.play(FadeIn(proj), GrowArrow(ar(cat_bar.get_right(), proj.get_left())), GrowArrow(ar(proj.get_right(), outv.get_left())),
                FadeIn(outv), FadeIn(out_lbl), run_time=t[2])

    # ---- beat 3: the Transformer block
    sc.clear(0.5)
    specs = [("Input", P.WHITE, 1.3), ("Multi-head\nself-attention", P.AMBER, 2.2), ("Add &\nNormalize", P.GREEN, 1.6),
             ("Feed-forward\nnetwork", P.VIOLET, 2.0), ("Add &\nNormalize", P.GREEN, 1.6), ("Output", P.WHITE, 1.3)]
    chips = VGroup(*[chip(n, c, w=w, h=1.0, size=19) for n, c, w in specs]).arrange(RIGHT, buff=0.5).move_to([0, 0.9, 0])
    fit(chips, 12.6)
    arrows = VGroup(*[arrow_between(chips[i].get_right(), chips[i + 1].get_left(), P.CYAN, 3, 0.15, 0.04) for i in range(5)])

    def residual(src_x, dst_chip):
        b = dst_chip.get_top() + 0.02 * UP
        start = np.array([src_x, chips[0].get_top()[1] + 0.03, 0])
        p = VMobject(stroke_color=P.AMBER, stroke_width=3.5)
        top = chips[0].get_top()[1] + 0.95
        p.set_points_as_corners([start, [start[0], top, 0], [b[0], top, 0], b])
        return p

    r1_x = (chips[0].get_right()[0] + chips[1].get_left()[0]) / 2
    r2_x = (chips[2].get_right()[0] + chips[3].get_left()[0]) / 2
    res1 = residual(r1_x, chips[2])
    res2 = residual(r2_x, chips[4])
    res_tip1 = Triangle(fill_color=P.AMBER, fill_opacity=1, stroke_width=0).scale(0.09).rotate(PI).move_to(res1.get_end() + 0.07 * UP)
    res_tip2 = Triangle(fill_color=P.AMBER, fill_opacity=1, stroke_width=0).scale(0.09).rotate(PI).move_to(res2.get_end() + 0.07 * UP)
    res_lbl = txt("residual connection (input added back)", 18, P.AMBER).move_to([(r1_x + chips[2].get_center()[0]) / 2, chips[0].get_top()[1] + 1.25, 0])
    # feed-forward network detail
    ffn = chips[3]
    net = NeuralNet(layers=(3, 6, 3), width=3.4, height=1.7, r=0.12, color=P.VIOLET).move_to([ffn.get_center()[0], -2.0, 0])
    net_box = SurroundingRectangle(net, color=P.VIOLET, buff=0.3, corner_radius=0.2, stroke_width=2, stroke_opacity=0.7)
    z1 = DashedLine(ffn.get_bottom() + 0.4 * LEFT, net_box.get_top() + 0.8 * LEFT, stroke_color=P.VIOLET, stroke_width=2)
    z2 = DashedLine(ffn.get_bottom() + 0.4 * RIGHT, net_box.get_top() + 0.8 * RIGHT, stroke_color=P.VIOLET, stroke_width=2)
    net_lbl = txt("inside the feed-forward network: the same layer is applied to every token", 18, P.VIOLET).next_to(net_box, UP, buff=0.1)
    net_lbl.shift(DOWN * 0.0)
    net_lbl.move_to([0, -3.2, 0])
    path_main = VMobject().set_points_as_corners([chips[0].get_center(), chips[5].get_center()])
    path_res1 = VMobject().set_points_as_corners([res1.get_start(), res1.get_start() + UP * 0.95,
                                                  res1.get_end() + UP * 0.95, res1.get_end()])
    with sc.say(beats[3]) as tr:
        t = sc.split(tr, 2.4, 2.8, 2.6, 2.6, 2.4, 3.2)
        sc.play(Succession(*[AnimationGroup(FadeIn(chips[i], shift=0.2 * UP), *([GrowArrow(arrows[i - 1])] if i else []))
                             for i in range(6)]), run_time=t[0])
        sc.sfx("swoosh")
        sc.play(Create(res1), FadeIn(res_tip1), FadeIn(res_lbl), packet_move(path_res1, P.AMBER, rt=t[1]), run_time=t[1])
        sc.play(Create(res2), FadeIn(res_tip2), run_time=t[2])
        sc.play(Indicate(chips[2], color=P.GREEN), Indicate(chips[4], color=P.GREEN), run_time=t[3])
        sc.play(Create(net.edge_layers, lag_ratio=0.05), FadeIn(net.layers), FadeIn(net_box), Create(z1), Create(z2),
                FadeIn(net_lbl), Indicate(ffn, color=P.VIOLET), run_time=t[4])
        sc.play(net.forward(t[5], P.VIOLET), packet_move(path_main, P.CYAN, rt=t[5], rate_func=linear), run_time=t[5])

    # ---- beat 4: many stacked blocks
    sc.clear(0.5)
    ys = [2.1, 0.7, -0.7, -2.1]
    blocks = VGroup(*[chip("Transformer block %d" % (i + 1) if i < 3 else "Transformer block N", P.BLUE, w=3.6, h=0.85, size=22)
                      .move_to([0, y, 0]) for i, y in enumerate(ys)])
    dots_ = txt("...", 30, P.GRAY).move_to([0.6, -1.4, 0])
    link = VGroup(*[arrow_between(blocks[i].get_bottom(), blocks[i + 1].get_top(), P.CYAN, 3, 0.12, 0.02) for i in range(3)])
    state = VGroup()
    for i, y in enumerate(ys):
        rr = np.random.RandomState(60 + i)
        mix = i / 3.0
        cf = (lambda mix: (lambda v, m: interpolate_color(interpolate_color(P.VIOLET, P.CYAN, mix), P.WHITE, 0.0)
                           if v > 0 else interpolate_color(P.PANEL2, interpolate_color(P.VIOLET, P.CYAN, mix), 0.4)))(mix)
        state.add(VectorDisplay(rr.uniform(-1, 1, 4), cell_w=0.5, cell_h=0.4, horizontal=True, numbers=False,
                                color_fn=cf).move_to([-5.0, y, 0]))
    state_lbl = txt("representation after each block", 18, P.GRAY).move_to([-4.7, 3.0, 0])
    state_arrows = VGroup(*[arrow_between(s.get_right(), b.get_left(), P.GRAY, 2, 0.12, 0.1) for s, b in zip(state, blocks)])
    refine = txt("refined again and again", 26, P.CYAN).move_to([4.6, 0.7, 0])
    path = VMobject().set_points_as_corners([blocks[0].get_top() + UP * 0.5, blocks[3].get_bottom() + DOWN * 0.5])
    with sc.say(beats[4]) as tr:
        t = sc.split(tr, 2.6, 2.6, 3.4)
        sc.play(lag_in(list(blocks), t[0], 0.3, shift=0.3 * UP), FadeIn(link), FadeIn(dots_), run_time=t[0])
        sc.play(lag_in(list(state), t[1], 0.3, shift=0.3 * RIGHT), FadeIn(state_arrows), FadeIn(state_lbl), run_time=t[1])
        sc.sfx("ping")
        sc.play(packet_move(path, P.CYAN, rt=t[2], rate_func=linear),
                LaggedStart(*[Indicate(b, color=P.CYAN, scale_factor=1.06) for b in blocks], lag_ratio=0.3),
                FadeIn(refine, shift=0.2 * LEFT), run_time=t[2])


# =============================================================================
# Scene 8: from representations to the next token
# =============================================================================
def s08(sc, beats):
    prompt = ["The", "capital", "of", "France", "is"]
    row = token_row(prompt, size=28, color=P.CYAN, buff=0.14).move_to([-1.2, 2.75, 0])
    qbox = TokenBox("?", color=P.AMBER, size=28, min_w=0.8).next_to(row, RIGHT, buff=0.14)
    last = row[4]

    # ---- beat 0: the prompt
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 2.2, 1.4)
        sc.play(lag_in(list(row), t[0], 0.15, shift=0.2 * UP), run_time=t[0])
        sc.play(FadeIn(qbox, scale=0.5), Indicate(last, color=P.AMBER), run_time=t[1])

    # ---- beat 1: final-position representation -> projection -> logits over the vocabulary
    rep = VectorDisplay(np.random.RandomState(8).uniform(-1, 1, 6), cell_w=0.5, cell_h=0.4, horizontal=True,
                        numbers=False).move_to([last.get_center()[0], 1.55, 0])
    rep_lbl = txt("final-position representation", 18, P.VIOLET).next_to(rep, RIGHT, buff=0.3)
    proj = chip("output projection", P.BLUE, w=3.0, h=0.7, size=20).move_to([last.get_center()[0], 0.4, 0])
    nb = 44
    heights = np.abs(np.random.RandomState(9).randn(nb)) * 0.28 + 0.06
    heights[17] = 1.25
    thin = VGroup(*[Rectangle(width=0.1, height=h, stroke_width=0, fill_color=interpolate_color(P.BLUE, P.CYAN, h / 1.3),
                              fill_opacity=0.9).move_to([-4.4 + i * 0.205, -1.3 + h / 2, 0]) for i, h in enumerate(heights)])
    thin_axis = Line([-4.6, -1.3, 0], [4.6, -1.3, 0], stroke_color=P.GRAY, stroke_width=2)
    thin_lbl = txt("one score (logit) for every token in the vocabulary", 22, P.WHITE).move_to([0, -1.95, 0])
    thin_lbl2 = txt("vocabulary-sized", 18, P.GRAY).move_to([0, -2.4, 0])
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.4, 1.6, 1.4, 3.6, 2.0)
        sc.play(Indicate(last, color=P.AMBER), TransformFromCopy(last, rep), FadeIn(rep_lbl), run_time=t[0])
        sc.play(GrowArrow(arrow_between(rep.get_bottom(), proj.get_top(), P.CYAN, 3, 0.15, 0.04)), FadeIn(proj),
                run_time=t[1])
        sc.sfx("swoosh")
        sc.play(packet_move(Line(proj.get_bottom(), proj.get_bottom() + 1.2 * DOWN), P.CYAN, rt=t[2]), run_time=t[2])
        sc.play(FadeIn(thin_axis), lag_in(list(thin), t[3], 0.05, shift=0.0, scale=0.2), run_time=t[3])
        sc.play(FadeIn(thin_lbl, shift=0.2 * UP), FadeIn(thin_lbl2), run_time=t[4])

    # ---- beat 2: four candidates (illustrative logits)
    sc.clear(0.5, keep=list(row) + [qbox])
    labels = ["Paris", "London", "Berlin", "Banana"]
    logits = [4.0, 2.4, 2.1, -1.5]
    cols = [P.AMBER, P.CYAN, P.CYAN, P.GRAY]
    bars = BarSet(labels, logits, vmin=-2.0, vmax=4.5, height=2.6, bar_w=1.0, gap=0.55, colors=cols,
                  fmt=lambda v: "%.1f" % v, label_size=22).move_to([-2.2, -0.1, 0])
    # BarSet keeps its baseline at local y=0: place the baseline explicitly
    bars.shift(np.array([0, 0.0 - bars.axis.get_center()[1], 0]))
    ill = txt("illustrative values", 20, P.AMBER).move_to([4.4, 1.6, 0])
    lg_lbl = txt("logits (raw scores)", 22, P.WHITE).move_to([-2.2, -2.55, 0])
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.8, 3.4, 2.0)
        sc.play(FadeIn(bars.axis), FadeIn(bars.cats), FadeIn(ill), run_time=t[0])
        sc.play(*[GrowFromEdge(b, DOWN if v >= 0 else UP) for b, v in zip(bars.bars, logits)],
                lag_in(list(bars.vals), t[1], 0.2, shift=0.0), run_time=t[1])
        sc.play(FadeIn(lg_lbl), Indicate(bars.bars[0], color=P.WHITE, scale_factor=1.05), run_time=t[2])

    # ---- beat 3: softmax -> probabilities; decoding choices
    sc.remove(bars.axis, bars.bars, bars.vals, bars.cats)
    sc.add(bars)
    probs = softmax(logits)
    new_bars = bars.retarget(probs, vmin=0.0, vmax=1.0, fmt=lambda v: "%d%%" % int(round(v * 100)))
    new_bars.shift(np.array([0, bars.axis.get_center()[1] - new_bars.axis.get_center()[1], 0]))
    sm = chip("softmax", P.GREEN, w=1.8, h=0.7, size=22).move_to([2.2, 1.0, 0])
    pr_lbl = txt("probabilities (sum to 100%)", 22, P.GREEN).move_to([-2.2, -2.55, 0])
    dec = VGroup(*[chip(n, P.VIOLET, w=2.2, h=0.62, size=19) for n in ("temperature", "top-k sampling", "top-p sampling")]) \
        .arrange(DOWN, buff=0.25).move_to([4.7, -0.9, 0])
    dec_lbl = txt("decoding choices", 20, P.VIOLET).next_to(dec, UP, buff=0.25)
    with sc.say(beats[3]) as tr:
        t = sc.split(tr, 1.4, 4.0, 1.2, 3.4)
        sc.play(FadeIn(sm, scale=0.8), run_time=t[0])
        sc.sfx("ping")
        sc.play(Transform(bars, new_bars), Transform(lg_lbl, pr_lbl), run_time=t[1])
        sc.play(Indicate(bars.vals[0], color=P.AMBER), run_time=t[2])
        sc.play(FadeIn(dec_lbl), lag_in(list(dec), t[3], 0.4, shift=0.2 * LEFT), run_time=t[3])

    # ---- beat 4: pick Paris, append, run again
    paris = TokenBox("Paris", color=P.AMBER, size=28, min_w=1.2)
    paris.move_to(bars.bars[0].get_top() + 0.5 * UP)
    new_row = VGroup(*[b.copy() for b in row]).arrange(RIGHT, buff=0.14)
    target = paris.copy().next_to(row, RIGHT, buff=0.14)
    tf = chip("Transformer", P.BLUE, w=3.4, h=0.9, size=24).move_to([1.2, 0.2, 0])
    nxt = TokenBox("?", color=P.AMBER, size=28, min_w=0.8)
    with sc.say(beats[4]) as tr:
        t = sc.split(tr, 1.6, 2.4, 2.2, 3.0)
        sc.play(Circumscribe(bars.bars[0], color=P.AMBER), FadeIn(paris, shift=0.2 * UP), run_time=t[0])
        sc.play(FadeOut(sm), FadeOut(dec), FadeOut(dec_lbl), FadeOut(bars), FadeOut(lg_lbl), FadeOut(ill),
                FadeOut(qbox), paris.animate.move_to(target.get_center()), run_time=t[1])
        grown = VGroup(row, paris)
        nxt.next_to(grown, RIGHT, buff=0.14)
        sc.play(FadeIn(tf, shift=0.2 * UP), GrowArrow(arrow_between(grown.get_bottom() + 0.0 * DOWN, tf.get_top(), P.CYAN, 3, 0.15, 0.1)),
                run_time=t[2])
        sc.play(packet_move(curve(tf.get_right(), nxt.get_bottom(), 0.9), P.AMBER, rt=t[3]), FadeIn(nxt, scale=0.5),
                run_time=t[3])

    # ---- beat 5: model vs product
    sc.clear(0.5)
    outer = RoundedRectangle(corner_radius=0.3, width=10.4, height=4.6, stroke_color=P.GRAY, stroke_width=3,
                             fill_color=P.PANEL, fill_opacity=0.6).move_to([0, 0.2, 0])
    outer_lbl = txt("A chat product like ChatGPT", 26, P.GRAY, weight=BOLD).move_to(outer.get_top() + 0.45 * DOWN)
    inner = chip("Transformer\nlanguage model", P.AMBER, w=4.0, h=1.6, size=28).move_to([0, 0.1, 0])
    inner_note = txt("predicts the next token", 22, P.AMBER).next_to(inner, DOWN, buff=0.3)
    extras = VGroup(*[txt(s, 20, P.GRAY) for s in ("additional systems", "extra processing", "more around the model")])
    extras[0].move_to([-3.6, 0.1, 0])
    extras[1].move_to([3.6, 0.1, 0])
    extras[2].move_to([0, -1.9, 0])
    with sc.say(beats[5]) as tr:
        t = sc.split(tr, 2.0, 2.0, 2.4)
        sc.play(FadeIn(outer), FadeIn(outer_lbl), run_time=t[0])
        sc.play(FadeIn(inner, scale=0.85), FadeIn(inner_note), run_time=t[1])
        sc.play(lag_in(list(extras), t[2], 0.3, shift=0.0), run_time=t[2])


# =============================================================================
# Scene 9: putting everything together
# =============================================================================
def s09(sc, beats):
    names = ["Text", "Tokens", "Embeddings\n+ position", "Self-\nattention", "Multi-head\nattention", "Feed-\nforward",
             "Output\nscores", "Next\ntoken"]
    cols = [P.WHITE, P.CYAN, P.VIOLET, P.AMBER, P.AMBER, P.VIOLET, P.BLUE, P.GREEN]
    chips = VGroup(*[chip(n, c, w=1.45, h=1.0, size=15) for n, c in zip(names, cols)]).arrange(RIGHT, buff=0.22)
    chips.move_to([0, 1.5, 0])
    arrows = VGroup(*[arrow_between(chips[i].get_right(), chips[i + 1].get_left(), P.GRAY, 2.5, 0.12, 0.02) for i in range(7)])
    x0, x1 = chips[0].get_center()[0], chips[7].get_center()[0]
    net = NeuralNet(layers=(3,) * 8, width=x1 - x0, height=1.0, r=0.1, color=P.CYAN, edge_opacity=0.18).move_to([(x0 + x1) / 2, -0.6, 0])
    sentence = txt("The capital of France is", 28, P.WHITE).move_to([0, 3.0, 0])
    pk = TokenBox("The capital of France is", color=P.CYAN, size=14, min_w=0.6)
    pk.scale(0.6).move_to(chips[0].get_center() + 1.2 * UP)

    # ---- beat 0: lay out the pipeline
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 1.5, 3.2)
        sc.play(FadeIn(sentence, shift=0.2 * DOWN), run_time=t[0])
        sc.play(Succession(*[AnimationGroup(FadeIn(chips[i], shift=0.2 * UP), *([GrowArrow(arrows[i - 1])] if i else []))
                             for i in range(8)]), run_time=t[1])
    # ---- beat 1: the data travels through all stages, nodes light up
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.0, 2.0, 2.4, 3.0, 3.4, 2.4)
        sc.play(Create(net.edge_layers, lag_ratio=0.03), FadeIn(net.layers), run_time=t[0])
        stages = [(0, 1), (2, 2), (3, 4), (5, 5), (6, 7)]
        durs = [t[1], t[2], t[3], t[4], t[5]]
        pkt = packet(P.CYAN, 0.1).move_to(chips[0].get_center())
        sc.add(pkt)
        for (a_, b_), d in zip([(0, 1), (2, 2), (3, 4), (5, 5), (6, 7)], durs):
            anims = [Indicate(chips[i], color=P.AMBER, scale_factor=1.12) for i in range(a_, b_ + 1)]
            anims.append(pkt.animate.move_to(chips[b_].get_center()))
            for li in range(a_, b_ + 1):
                anims.append(net.activate(li, None, P.CYAN, d * 0.5, seed=li))
            if a_ >= 1 and a_ - 1 < 7:
                anims.append(net.flow(a_ - 1, d * 0.7))
            sc.play(*anims, run_time=d)
        sc.remove(pkt)

    # ---- beat 2: five things not to mix up
    sc.clear(0.5)
    cards = [
        ("Token IDs", "lookup indices", P.CYAN, lambda: mono("2043", 30, P.CYAN)),
        ("Embeddings", "vectors of numbers", P.VIOLET,
         lambda: VectorDisplay([0.2, -0.4, 0.7, 0.1], cell_w=0.4, cell_h=0.3, numbers=False, bracket=False)),
        ("Attention\nweights", "how much to draw\nfrom each token", P.AMBER,
         lambda: VGroup(*[Square(0.3, stroke_width=1, fill_color=heat_color(v), fill_opacity=1)
                          for v in (0.9, 0.3, 0.1)]).arrange(RIGHT, buff=0.02)),
        ("Contextual\nrepresentations", "refined vectors", P.BLUE,
         lambda: VectorDisplay([0.9, -0.2, -0.6, 0.5], cell_w=0.4, cell_h=0.3, numbers=False, bracket=False,
                               color_fn=lambda v, m: interpolate_color(P.PANEL2, P.CYAN, 0.2 + 0.8 * abs(v)))),
        ("Output\nprobabilities", "distribution over\nnext tokens", P.GREEN,
         lambda: VGroup(*[Rectangle(width=0.22, height=h, stroke_width=0, fill_color=P.GREEN, fill_opacity=0.9)
                          for h in (0.8, 0.3, 0.2, 0.05)]).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)),
    ]
    card_groups = VGroup()
    for title, sub, col, icon in cards:
        box = RoundedRectangle(corner_radius=0.2, width=2.4, height=3.6, stroke_color=col, stroke_width=3,
                               fill_color=P.PANEL, fill_opacity=0.95)
        ttl = txt(title, 22, col, weight=BOLD)
        sb = txt(sub, 18, P.WHITE)
        ic = icon()
        fit(ic, 1.6, 1.2)
        grp = VGroup(ttl, ic, sb).arrange(DOWN, buff=0.35).move_to(box)
        card_groups.add(VGroup(box, grp))
    card_groups.arrange(RIGHT, buff=0.2).move_to([0, 0.3, 0])
    fit(card_groups, 12.8)
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.0, 3.0, 3.0, 3.0, 3.4, 3.0)
        sc.wait(t[0])
        for i in range(5):
            sc.sfx("tick")
            sc.play(FadeIn(card_groups[i], shift=0.3 * UP, scale=0.92), run_time=t[i + 1])

    # ---- beats 3..7: the summary lines
    sc.clear(0.5)
    lines = [
        ("Tokens", " give the model pieces to process.", P.CYAN),
        ("Embeddings", " turn those pieces into vectors.", P.VIOLET),
        ("Attention", " lets each position combine information from other positions.", P.AMBER),
        ("Transformer layers", " repeatedly refine those representations.", P.BLUE),
        ("The output layer", " produces scores used to predict the next token.", P.GREEN),
    ]
    ys = [2.3, 1.1, -0.1, -1.3, -2.5]
    rows = []
    for (a_, b_, col), y in zip(lines, ys):
        ta = txt(a_, 32, col, weight=BOLD)
        tb = txt(b_, 30, P.WHITE)
        r_ = VGroup(ta, tb).arrange(RIGHT, buff=0.0, aligned_edge=DOWN)
        fit(r_, 12.4)
        r_.move_to([0, y, 0])
        bar = Rectangle(width=0.1, height=0.8, stroke_width=0, fill_color=col, fill_opacity=1).move_to([-6.45, y, 0])
        rows.append(VGroup(bar, r_))
    for i in range(5):
        with sc.say(beats[3 + i]) as tr:
            t = sc.split(tr, 2.0, 1.0)
            anims = [FadeIn(rows[i], shift=0.3 * RIGHT)]
            if i > 0:
                anims.append(rows[i - 1].animate.set_opacity(0.45))
            sc.sfx("tick")
            sc.play(*anims, run_time=t[0])
            sc.play(Indicate(rows[i][1][0], color=P.WHITE, scale_factor=1.06), run_time=t[1])


# =============================================================================
# Scene 10: closing and call to action
# =============================================================================
def s10(sc, beats):
    words = ["The", "bank", "was", "crowded", "because", "people", "needed", "money", "."]
    row = token_row(words, size=24, color=P.CYAN, buff=0.12, max_width=12.4).move_to([0, 2.5, 0])

    # ---- beat 0: back to the opening sentence
    full = txt("The bank was crowded because people needed money.", 36).move_to([0, 2.5, 0])
    with sc.say(beats[0]) as tr:
        t = sc.split(tr, 2.0, 1.4)
        sc.play(Write(full), run_time=t[0])
        sc.play(Indicate(full[3:7], color=P.AMBER, scale_factor=1.2), run_time=t[1])

    # ---- beat 1: tokens -> embeddings -> attention -> prediction in one sequence
    rng = np.random.RandomState(31)
    xs = [t_.get_center()[0] for t_ in row]
    emb = VGroup(*[VectorDisplay(rng.uniform(-1, 1, 4), cell_w=0.5, cell_h=0.2, numbers=False, bracket=False)
                   .move_to([x, 1.2, 0]) for x in xs])
    bank_i, money_i, crowd_i = 1, 7, 3
    arcs = VGroup(
        ArcBetweenPoints(emb[bank_i].get_bottom() + 0.05 * DOWN, emb[money_i].get_bottom() + 0.05 * DOWN, angle=1.0,
                         stroke_color=P.AMBER, stroke_width=7),
        ArcBetweenPoints(emb[bank_i].get_bottom() + 0.05 * DOWN, emb[crowd_i].get_bottom() + 0.05 * DOWN, angle=1.4,
                         stroke_color=P.CYAN, stroke_width=3.5),
        ArcBetweenPoints(emb[bank_i].get_bottom() + 0.05 * DOWN, emb[0].get_bottom() + 0.05 * DOWN, angle=1.6,
                         stroke_color=P.BLUE, stroke_width=1.8),
    )
    ctx = VectorDisplay([0.9, -0.6, -0.1, 0.5], cell_w=0.6, cell_h=0.35, horizontal=True, numbers=False,
                        color_fn=lambda v, m: interpolate_color(P.PANEL2, P.AMBER, 0.2 + 0.8 * abs(v))).move_to([-3.8, -1.8, 0])
    ctx_lbl = txt("contextual representation of \"bank\"", 20, P.AMBER).next_to(ctx, UP, buff=0.2)
    pr = BarSet(["next token", "other", "other"], [0.7, 0.2, 0.1], 0, 1, height=1.3, bar_w=0.7, gap=0.4,
                colors=[P.GREEN, P.GRAY, P.GRAY], fmt=lambda v: "%d%%" % int(round(v * 100)), label_size=16, value_size=16)
    pr.move_to([3.6, -1.8, 0])
    pr_lbl = txt("scores for the next token", 20, P.GREEN).move_to([3.6, -0.55, 0])
    with sc.say(beats[1]) as tr:
        t = sc.split(tr, 1.8, 2.6, 3.4, 2.6, 3.6)
        sc.play(ReplacementTransform(full, row), run_time=t[0])
        sc.sfx("pop")
        sc.play(*[TransformFromCopy(r_, e) for r_, e in zip(row, emb)], run_time=t[1])
        sc.sfx("swoosh")
        sc.play(Create(arcs, lag_ratio=0.3), *[packet_move(a_, P.AMBER, rt=t[2]) for a_ in arcs], run_time=t[2])
        sc.play(TransformFromCopy(emb[bank_i], ctx), FadeIn(ctx_lbl), run_time=t[3])
        sc.sfx("ping")
        sc.play(FadeIn(pr, shift=0.3 * UP), FadeIn(pr_lbl),
                packet_move(curve(ctx.get_right(), pr.get_left() + 0.2 * LEFT, 0.5), P.GREEN, rt=t[4]), run_time=t[4])

    # ---- beat 2: scale caveat
    with sc.say(beats[2]) as tr:
        t = sc.split(tr, 1.0)
        sc.play(sc.cap("Real models are far larger, but the core ideas are the same", P.WHITE), run_time=t[0])

    # ---- beat 3: end card
    sc.clear(0.8)
    done = txt("Now you know how\nTransformers process text.", 54, P.WHITE, weight=BOLD, line_spacing=0.9).move_to([0, 1.3, 0])
    fit(done, 12.0)
    sub = txt("Subscribe for more AI, Python, and machine learning animations.", 28, P.CYAN).move_to([0, -0.7, 0])
    fit(sub, 12.4)
    btn_bg = RoundedRectangle(corner_radius=0.28, width=3.6, height=0.85, stroke_width=0, fill_color=P.RED, fill_opacity=1)
    btn_icon = play_icon(P.WHITE, 1.0)
    btn_txt = txt("SUBSCRIBE", 26, P.WHITE, weight=BOLD)
    btn = VGroup(btn_icon, btn_txt).arrange(RIGHT, buff=0.3).move_to(btn_bg)
    bell = bell_icon(P.WHITE, 0.9)
    bell_bg = Circle(0.42, stroke_width=0, fill_color=P.PANEL2, fill_opacity=1)
    bell.move_to(bell_bg)
    sub_btn = VGroup(btn_bg, btn).move_to([-0.55, -2.1, 0])
    bell_g = VGroup(bell_bg, bell).next_to(sub_btn, RIGHT, buff=0.3)
    cta = VGroup(sub_btn, bell_g).move_to([0, -2.1, 0])
    with sc.say(beats[3]) as tr:
        t = sc.split(tr, 2.6, 2.4, 1.6)
        sc.play(Write(done), run_time=t[0])
        sc.play(FadeIn(sub, shift=0.2 * UP), run_time=t[1])
        sc.play(FadeIn(cta, shift=0.3 * UP, scale=0.9), run_time=t[2] * 0.5)
        sc.play(Indicate(sub_btn, color=P.RED, scale_factor=1.08), Wiggle(bell_g, scale_value=1.15, rotation_angle=0.12 * TAU),
                run_time=t[2] * 0.5)
