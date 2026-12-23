"""scenes_long.py - "I Built a Neural Network From Scratch in 29 Lines of Python".

Eight scenes, rendered one by one and joined by render.py.
Challenge format: outcome first, a ladder of five rungs, one rung breaks,
one analogy (a ball rolling downhill), and a signature line.

Every number and picture comes from nn_lab.py (real training runs).
"""
import functools

import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from parts import *  # noqa: F401,F403
import nn_lab as nl

CODE_NEURON = """def sigmoid(z):
    return 1 / (1 + np.exp(-z))

out = sigmoid(X @ w + b)"""

CODE_LOSS = "loss = np.mean((out - y) ** 2)"

CODE_STEP = """grad = slope_of_loss(w)
w -= lr * grad"""


# ------------------------------------------------------------ cached training
@functools.lru_cache(maxsize=None)
def net_run():
    return nl.train_net(2000, 10)


@functools.lru_cache(maxsize=None)
def neuron_run(kind):
    Y = nl.Y_OR if kind == "or" else nl.Y_XOR
    return nl.train_neuron(Y, 400, 4)


def neuron_frames(params):
    return [nl.to_rgba(nl.neuron_map(w, b)) for (w, b) in params]


def net_frames(params):
    return [nl.to_rgba(nl.net_map(p)) for p in params]


def blend_frames(target_map, n=14, start=0.5):
    """Frames that fade a flat map into target_map."""
    return [nl.to_rgba((1 - t) * start + t * target_map) for t in np.linspace(0, 1, n)]


def link(prog, *plots):
    """Make each plot follow the progress tracker."""
    for p in plots:
        p.add_updater(lambda m, prog=prog: m.idx.set_value(prog.get_value()))


# ---------------------------------------------------------- prediction bars
class PredBars(VGroup):
    """Bars = the guess, rings = the truth, for the four XOR points."""

    def __init__(self, preds, targets, width=5.4, height=1.7, bar_w=0.55):
        super().__init__()
        n = len(preds)
        step = width / n
        self.xs = [(-width / 2.0 + step * (i + 0.5)) for i in range(n)]
        self.height = height
        self.base = Line([-width / 2.0, 0, 0], [width / 2.0, 0, 0],
                         stroke_color=MUTED, stroke_width=2)
        self.bars, self.rings, self.errs, self.labels = VGroup(), VGroup(), VGroup(), VGroup()
        for x, p, t, pt in zip(self.xs, preds, targets, nl.X):
            h = max(float(p) * height, 0.03)
            bar = Rectangle(width=bar_w, height=h, fill_color=C_AMBER, fill_opacity=0.9,
                            stroke_width=0)
            bar.move_to([x, h / 2.0, 0])
            ring = Circle(radius=0.14, stroke_color=C_RED if t > 0.5 else C_BLUE,
                          stroke_width=5, fill_opacity=0)
            ring.move_to([x, float(t) * height, 0])
            ex = x + bar_w / 2.0 + 0.16
            err = Line([ex, float(p) * height, 0], [ex, float(t) * height, 0],
                       stroke_color=INK, stroke_width=3)
            lab = T("(%d,%d)" % (int(pt[0]), int(pt[1])), 18, MUTED, font=MONO)
            lab.move_to([x, -0.3, 0])
            self.bars.add(bar)
            self.rings.add(ring)
            self.errs.add(err)
            self.labels.add(lab)
        self.add(self.base, self.bars, self.rings, self.labels, self.errs)


# ================================================================== SCENE 1
class Scene01Hook(CAScene):
    NARR = "long"

    def construct(self):
        ep, losses, params = net_run()
        frames = net_frames(params)
        N = len(frames) - 1
        heat = HeatPlot(frames, nl.Y_XOR, size=5.4).move_to(LEFT * 3.5 + DOWN * 0.1)
        chart = LossChart(ep, losses, width=5.4, height=3.3).move_to(RIGHT * 3.9 + UP * 0.6)
        prog = ValueTracker(N)
        link(prog, heat, chart)
        heat.set_index(N)
        chart.idx.set_value(N)
        chart._upd(chart.curve)
        loss_lbl = T("loss", 24, MUTED)
        loss_val = Readout(lambda: losses[int(round(prog.get_value()))], size=42, color=C_AMBER)
        loss_row = VGroup(loss_lbl, loss_val).arrange(RIGHT, buff=0.35)
        loss_row.move_to(RIGHT * 3.9 + DOWN * 1.95)
        chips = VGroup(chip("under 30 lines of Python", ACCENT),
                       chip("0 frameworks", C_VIOLET),
                       chip("1 puzzle", C_AMBER)).arrange(RIGHT, buff=0.35)
        chips.move_to(DOWN * 3.3)

        # outcome first: show the finished result for a moment
        self.play(FadeIn(heat), FadeIn(chart), FadeIn(loss_row), run_time=0.7)
        self.wait(0.9)
        self.play(prog.animate.set_value(0), run_time=0.8)

        self.say("s1_a")
        self.span(0.12, 0.98, prog.animate.set_value(N), rate_func=linear)

        self.say("s1_b")
        self.at(0.15)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.25) for c in chips], lag_ratio=0.35),
                  run_time=1.3)

        self.say("s1_c")
        self.span(0.0, 0.3, prog.animate.set_value(0))
        mark = wordmark(30).to_corner(UL, buff=0.5)
        self.at(0.6)
        self.play(FadeIn(mark, shift=RIGHT * 0.3), run_time=0.7)
        self.finish_line(0.5)
        self.clear_out()


# ================================================================== SCENE 2
class Scene02Puzzle(CAScene):
    NARR = "long"

    def construct(self):
        head = chrome("The puzzle: XOR", tag="THE CHALLENGE")
        heat = HeatPlot([nl.flat_map(0.5)], nl.Y_XOR, size=4.8).move_to(LEFT * 4.1 + UP * 0.15)
        for d in heat.pts:
            d.set_fill(MUTED, 1)
            d.set_color(MUTED)
            d.set_stroke(WHITE, 3)

        # truth table
        card = panel(5.4, 3.7).move_to(RIGHT * 3.4 + UP * 0.55)
        cols_x = [-1.7, -0.45, 1.25]
        hdr = VGroup(*[T(s, 24, MUTED, font=MONO) for s in ("in1", "in2", "out")])
        for h, x in zip(hdr, cols_x):
            h.move_to(card.get_center() + RIGHT * x + UP * 1.35)
        rows = []
        ys = [0.65, 0.05, -0.55, -1.15]
        for (a, b), yv, y in zip([(0, 0), (0, 1), (1, 0), (1, 1)], [0, 1, 1, 0], ys):
            col = C_RED if yv else C_BLUE
            r_in = [T(str(a), 36, INK, font=MONO, weight=BOLD), T(str(b), 36, INK, font=MONO, weight=BOLD)]
            r_out = T(str(yv), 36, col, font=MONO, weight=BOLD)
            for m, x in zip(r_in + [r_out], cols_x):
                m.move_to(card.get_center() + RIGHT * x + UP * y)
            rows.append((VGroup(*r_in), r_out))
        rule = T("red when exactly one input is on", 22, MUTED).next_to(card, DOWN, buff=0.3)

        self.say("s2_a")
        self.span(0.0, 0.4, FadeIn(heat), FadeIn(head))
        self.span(0.45, 0.95, FadeIn(card), FadeIn(hdr[0]), FadeIn(hdr[1]),
                  LaggedStart(*[FadeIn(r[0]) for r in rows], lag_ratio=0.25))

        self.say("s2_b")
        recolor = [d.animate.set_fill(C_RED if v else C_BLUE, 1)
                   for d, v in zip(heat.pts, nl.Y_XOR.ravel())]
        self.span(0.1, 0.6, FadeIn(hdr[2]),
                  LaggedStart(*[FadeIn(r[1]) for r in rows], lag_ratio=0.25), *recolor)
        self.at(0.7)
        self.play(FadeIn(rule), run_time=0.6)

        self.say("s2_c")
        q = T("?", 120, C_AMBER, weight=BOLD).move_to(heat.frame.get_center())
        np_chip = chip("only NumPy", ACCENT).move_to(RIGHT * 3.4 + DOWN * 2.85)
        self.span(0.1, 0.5, FadeIn(q, scale=0.6))
        self.span(0.55, 0.9, FadeIn(np_chip, shift=UP * 0.2))

        self.say("s2_d")
        self.play(FadeOut(q), FadeOut(np_chip), FadeOut(rule), run_time=0.4)
        names = ["1  One neuron", "2  The loss", "3  Downhill", "4  Train it", "5  Hidden layer"]
        chips = VGroup(*[chip(n, ACCENT, size=21, pad_x=0.25) for n in names]).arrange(RIGHT, buff=0.18)
        chips.move_to(DOWN * 3.2)
        self.span(0.0, 0.7, LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.3))
        self.at(0.8)
        self.play(chips[3][0].animate.set_fill(C_RED).set_stroke(C_RED),
                  Indicate(chips[3], color=C_RED, scale_factor=1.12), run_time=0.9)
        self.finish_line(0.5)
        self.clear_out()


# ================================================================== SCENE 3
class Scene03Neuron(CAScene):
    NARR = "long"

    def construct(self):
        w0, b0 = nl.neuron_start()
        preds = nl.neuron_out(w0, b0)
        head = chrome("One neuron", 1)
        lad = ladder(1)

        def node(label, pos, r=0.36, col=INK):
            c = Circle(radius=r, stroke_color=col, stroke_width=4, fill_color=PANEL, fill_opacity=1)
            c.move_to(pos)
            t = T(label, 24, col, weight=BOLD).move_to(pos)
            return VGroup(c, t)

        x1 = node("x1", [-6.0, 1.95, 0])
        x2 = node("x2", [-6.0, 0.35, 0])
        neu = Circle(radius=0.85, stroke_color=ACCENT, stroke_width=5, fill_color=PANEL, fill_opacity=1)
        neu.move_to([-3.5, 1.15, 0])
        neu_t = VGroup(T("sum", 26, INK, weight=BOLD), T("sigmoid", 22, ACCENT)).arrange(DOWN, buff=0.08)
        neu_t.move_to(neu)
        out = node("out", [-0.9, 1.15, 0], r=0.4, col=C_AMBER)
        a1 = Arrow(x1[0].get_right(), neu.get_left() + UP * 0.35, buff=0.08, color=C_CYAN,
                   stroke_width=5, max_tip_length_to_length_ratio=0.12)
        a2 = Arrow(x2[0].get_right(), neu.get_left() + DOWN * 0.35, buff=0.08, color=C_CYAN,
                   stroke_width=5, max_tip_length_to_length_ratio=0.12)
        a3 = Arrow(neu.get_right(), out[0].get_left(), buff=0.08, color=C_AMBER, stroke_width=5,
                   max_tip_length_to_length_ratio=0.25)
        wl1 = T("w1 = %+.2f" % w0[0, 0], 22, C_CYAN, font=MONO).move_to([-4.6, 2.35, 0])
        wl2 = T("w2 = %+.2f" % w0[1, 0], 22, C_CYAN, font=MONO).move_to([-4.6, -0.05, 0])
        bias_a = Arrow([-3.5, 2.75, 0], neu.get_top(), buff=0.06, color=C_VIOLET, stroke_width=5,
                       max_tip_length_to_length_ratio=0.3)
        bias_t = T("bias b = %.2f" % b0[0, 0], 22, C_VIOLET, font=MONO).next_to(bias_a, RIGHT, buff=0.15)
        guess_t = T("guess", 22, C_AMBER).next_to(out, DOWN, buff=0.15)
        diagram = VGroup(x1, x2, neu, neu_t, out, a1, a2, a3, wl1, wl2, bias_a, bias_t, guess_t)

        # sigmoid inset
        ax = Axes(x_range=[-6, 6, 2], y_range=[0, 1, 0.5], x_length=5.4, y_length=2.1, tips=False,
                  axis_config=dict(color=MUTED, stroke_width=2, include_ticks=False))
        ax.move_to(RIGHT * 3.7 + UP * 1.7)
        sig = ax.plot(lambda z: 1 / (1 + np.exp(-z)), x_range=[-6, 6], color=ACCENT, stroke_width=6)
        s_title = T("sigmoid", 22, MUTED).next_to(ax, UP, buff=0.12).align_to(ax, LEFT)
        s_one = T("1", 20, MUTED, font=MONO).next_to(ax.c2p(-6, 1), LEFT, buff=0.12)
        s_zero = T("0", 20, MUTED, font=MONO).next_to(ax.c2p(-6, 0), LEFT, buff=0.12)
        sigmoid_grp = VGroup(ax, sig, s_title, s_one, s_zero)

        card = code_card(CODE_NEURON, font_size=20, title="neuron.py", min_width=5.4)
        fit(card, max_w=6.2)
        card.move_to(RIGHT * 3.6 + DOWN * 1.3)

        bars = PredBars(preds, nl.Y_XOR.ravel()).move_to(LEFT * 3.6 + DOWN * 1.75)
        # PredBars origin is the baseline centre; shift so bars stand on y = -2.7
        bars.shift(DOWN * 0.25)
        legend = T("bar = its guess     ring = the truth", 18, MUTED).move_to(LEFT * 3.6 + DOWN * 0.55)

        self.add(lad)
        self.say("s3_a")
        self.span(0.0, 0.15, FadeIn(head))
        self.span(0.1, 0.95,
                  LaggedStart(FadeIn(x1), FadeIn(x2), Create(a1), Create(a2), FadeIn(wl1), FadeIn(wl2),
                              FadeIn(neu), FadeIn(neu_t), FadeIn(bias_a), FadeIn(bias_t),
                              Create(a3), FadeIn(out), FadeIn(guess_t), lag_ratio=0.45))

        self.say("s3_b")
        self.span(0.0, 0.5, FadeIn(sigmoid_grp[0]), FadeIn(s_title), FadeIn(s_one), FadeIn(s_zero))
        self.span(0.5, 0.95, Create(sig))

        self.say("s3_c")
        lines = card.block.lines
        self.span(0.0, 0.25, FadeIn(card.card), FadeIn(card[1]), FadeIn(card[2]))
        self.span(0.25, 0.95, LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines if len(l) > 0],
                                          lag_ratio=0.4))
        self.add(card.block)

        self.say("s3_d")
        self.span(0.0, 0.2, FadeIn(legend))
        self.span(0.15, 0.55, FadeIn(bars.base), FadeIn(bars.labels),
                  LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars.bars], lag_ratio=0.25))
        self.span(0.55, 0.75, FadeIn(bars.rings))
        self.span(0.75, 0.95, LaggedStart(*[Create(e) for e in bars.errs], lag_ratio=0.2))
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 4
class Scene04Loss(CAScene):
    NARR = "long"

    def construct(self):
        w0, b0 = nl.neuron_start()
        preds = nl.neuron_out(w0, b0)
        targets = nl.Y_XOR.ravel()
        errs = np.abs(preds - targets)
        sq = errs ** 2
        loss = float(np.mean(sq))

        head = chrome("How wrong is it?", 2)
        lad = ladder(2)
        bars = PredBars(preds, targets, width=6.2, height=2.3, bar_w=0.62)
        bars.move_to(LEFT * 3.6 + UP * 0.55)
        base_y = bars.base.get_center()[1]
        legend = T("bar = guess   ring = truth   line = the gap", 18, MUTED)
        legend.move_to(LEFT * 3.6 + UP * 2.6)

        # squares: side = size of the mistake, so area = mistake squared
        squares, nums = VGroup(), VGroup()
        for x, e, s in zip(bars.xs, errs, sq):
            side = max(float(e) * 1.5, 0.08)
            r = Square(side_length=side, fill_color=C_AMBER, fill_opacity=0.35,
                       stroke_color=C_AMBER, stroke_width=3)
            r.move_to(bars.get_center() + RIGHT * x + DOWN * 3.2)
            r.move_to([bars.get_center()[0] + x, -2.0, 0])
            squares.add(r)
            n = T("%.2f" % s, 20, C_AMBER, font=MONO).move_to([bars.get_center()[0] + x, -3.05, 0])
            nums.add(n)

        card = code_card(CODE_LOSS, font_size=22, title="loss.py", min_width=5.6)
        card.move_to(RIGHT * 3.7 + UP * 1.9)
        val = Readout(lambda: loss, size=64, color=C_AMBER)
        val_lbl = T("loss", 26, MUTED)
        val_row = VGroup(val_lbl, val).arrange(RIGHT, buff=0.35).move_to(RIGHT * 3.7 + DOWN * 0.2)
        note = T("average of the four squares", 22, MUTED).next_to(val_row, DOWN, buff=0.25)
        goal = VGroup(T("goal:", 28, MUTED), T("make it smaller", 34, C_GREEN, weight=BOLD)).arrange(RIGHT, buff=0.25)
        goal.move_to(RIGHT * 3.7 + DOWN * 2.2)

        self.add(lad)
        self.say("s4_a")
        self.span(0.0, 0.15, FadeIn(head))
        self.span(0.1, 0.55, FadeIn(legend), FadeIn(bars.base), FadeIn(bars.labels), FadeIn(bars.bars),
                  FadeIn(bars.rings))
        self.span(0.55, 0.95, LaggedStart(*[Create(e) for e in bars.errs], lag_ratio=0.2))

        self.say("s4_b")
        self.span(0.0, 0.2, FadeIn(card))
        self.span(0.2, 0.6, LaggedStart(*[GrowFromCenter(s) for s in squares], lag_ratio=0.3),
                  FadeIn(nums))
        self.span(0.65, 0.95, FadeIn(val_row, shift=LEFT * 0.2), FadeIn(note))

        self.say("s4_c")
        big = int(np.argmax(sq))
        self.span(0.0, 0.45, Indicate(squares[big], color=C_RED, scale_factor=1.15),
                  Indicate(nums[big], color=C_RED))
        tip = T("squares never cancel out", 24, C_CYAN).move_to([bars.get_center()[0], -3.05 + 0.0, 0])
        self.at(0.55)
        self.play(FadeOut(nums), run_time=0.3)
        self.play(FadeIn(tip), run_time=0.5)

        self.say("s4_d")
        self.span(0.0, 0.4, FadeIn(goal, shift=UP * 0.2))
        self.span(0.4, 0.8, Indicate(val_row, color=C_GREEN, scale_factor=1.08))
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 5
class Scene05Downhill(CAScene):
    NARR = "long"

    def construct(self):
        f = lambda w: 0.35 * (w - 1.0) ** 2 + 0.15
        df = lambda w: 0.7 * (w - 1.0)
        w_start = -1.5

        head = chrome("Downhill is learning", 3)
        lad = ladder(3)
        axes = Axes(x_range=[-3.2, 5.2, 1], y_range=[0, 6.2, 1], x_length=7.4, y_length=4.3, tips=False,
                    axis_config=dict(color=MUTED, stroke_width=2, include_ticks=False))
        axes.move_to(LEFT * 2.9 + DOWN * 0.3)
        valley = axes.plot(f, x_range=[-3.0, 5.0], color=C_VIOLET, stroke_width=7)
        x_lab = T("weight w", 22, MUTED).next_to(axes, DOWN, buff=0.12).align_to(axes, RIGHT)
        y_lab = T("loss", 22, MUTED).next_to(axes, UP, buff=0.1).align_to(axes, LEFT)
        wt = ValueTracker(w_start)

        def ball_mob():
            w = wt.get_value()
            d = Dot(axes.c2p(w, f(w)) + UP * 0.2, radius=0.2)
            d.set_fill(C_AMBER, 1)
            d.set_stroke(WHITE, 3)
            return d

        def tangent_mob():
            w = wt.get_value()
            p = axes.c2p(w, f(w))
            q = axes.c2p(w + 1.0, f(w) + df(w))
            d = q - p
            d = d / np.linalg.norm(d)
            return Line(p - d * 1.4, p + d * 1.4, color=C_GREEN, stroke_width=5)

        ball = always_redraw(ball_mob)
        tangent = always_redraw(tangent_mob)
        slope_t = T("the slope says which way is down", 24, C_GREEN)
        slope_t.move_to(RIGHT * 3.8 + UP * 2.65)

        card = code_card(CODE_STEP, font_size=26, title="step.py", min_width=5.2)
        card.move_to(RIGHT * 3.8 + UP * 0.9)
        lr_note = T("lr = learning rate = step size", 22, C_AMBER).next_to(card, DOWN, buff=0.3)
        banner = T("Downhill is learning.", 40, C_AMBER, weight=BOLD).move_to(RIGHT * 3.8 + UP * 2.65)
        lr_tag = None

        self.add(lad)
        self.say("s5_a")
        self.span(0.0, 0.12, FadeIn(head))
        self.span(0.1, 0.6, FadeIn(axes), FadeIn(x_lab), FadeIn(y_lab), Create(valley))
        self.at(0.7)
        self.play(FadeIn(ball, scale=0.4), run_time=0.6)

        self.say("s5_b")
        self.span(0.1, 0.5, Create(tangent))
        self.span(0.5, 0.9, FadeIn(slope_t, shift=LEFT * 0.2))

        self.say("s5_c")
        self.span(0.0, 0.2, FadeOut(slope_t), FadeIn(card))
        w = w_start
        a = 0.28
        for _ in range(6):
            w = w - 0.9 * df(w)
            self.span(a, a + 0.08, wt.animate.set_value(w), rate_func=smooth)
            a += 0.09
        self.at(0.86)
        self.play(FadeIn(banner, scale=0.8), run_time=0.6)

        self.say("s5_d")
        self.play(FadeOut(banner), FadeOut(tangent), FadeIn(lr_note), run_time=0.4)
        runs = [(0.05, "lr = 0.05   crawls", C_CYAN, 6, 0.0),
                (1.2, "lr = 1.2   lands", C_GREEN, 4, 0.36),
                (3.2, "lr = 3.2   overshoots", C_RED, 3, 0.66)]
        for lr, label, col, n_steps, start in runs:
            wt.set_value(w_start)
            new_tag = T(label, 30, col, weight=BOLD, font=MONO).move_to(RIGHT * 3.8 + UP * 2.65)
            self.at(start)
            self.add(new_tag)
            if lr_tag is not None:
                self.remove(lr_tag)
            lr_tag = new_tag
            ww = w_start
            seg = 0.3 / n_steps
            for k in range(n_steps):
                ww = ww - lr * df(ww)
                ww = float(min(max(ww, -3.0), 5.0))
                self.span(start + 0.04 + seg * k, start + 0.04 + seg * (k + 1),
                          wt.animate.set_value(ww), rate_func=smooth)
        self.play(FadeOut(ball, scale=2.2), run_time=0.4)
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 6
class Scene06Break(CAScene):
    NARR = "long"

    def construct(self):
        head = chrome("Train it", 4)
        lad = ladder(4)
        ep_o, loss_o, par_o = neuron_run("or")
        ep_x, loss_x, par_x = neuron_run("xor")
        fr_o, fr_x = neuron_frames(par_o), neuron_frames(par_x)
        no, nx = len(fr_o) - 1, len(fr_x) - 1

        pos_heat = LEFT * 4.2 + DOWN * 0.15
        pos_chart = RIGHT * 3.5 + UP * 0.9
        heat_o = HeatPlot(fr_o, nl.Y_OR, size=4.9).move_to(pos_heat)
        heat_x = HeatPlot(fr_x, nl.Y_XOR, size=4.9).move_to(pos_heat)
        chart_o = LossChart(ep_o, loss_o, width=5.6, height=3.0, color=C_CYAN).move_to(pos_chart)
        chart_x = LossChart(ep_x, loss_x, width=5.6, height=3.0, color=C_CYAN).move_to(pos_chart)
        prog_o, prog_x = ValueTracker(0), ValueTracker(0)
        link(prog_o, heat_o, chart_o)
        link(prog_x, heat_x, chart_x)

        def cur_line(heat, params, prog):
            i = int(round(min(max(prog.get_value(), 0), len(params) - 1)))
            w, b = params[i]
            return heat.line_mob(float(w[0, 0]), float(w[1, 0]), float(b[0, 0]), C_AMBER, 6)

        line_o = always_redraw(lambda: cur_line(heat_o, par_o, prog_o))
        line_x = always_redraw(lambda: cur_line(heat_x, par_x, prog_x))

        val_o = Readout(lambda: loss_o[int(round(prog_o.get_value()))], size=40, color=C_AMBER)
        val_x = Readout(lambda: loss_x[int(round(prog_x.get_value()))], size=40, color=C_AMBER)
        lbl = T("loss", 24, MUTED)
        row_o = VGroup(lbl.copy(), val_o).arrange(RIGHT, buff=0.35).move_to(RIGHT * 3.5 + DOWN * 1.65)
        row_x = VGroup(lbl.copy(), val_x).arrange(RIGHT, buff=0.35).move_to(RIGHT * 3.5 + DOWN * 1.65)
        tag_o = chip("puzzle: O R", C_GREEN).move_to(RIGHT * 3.5 + UP * 3.25)
        tag_x = chip("puzzle: X O R", C_RED).move_to(RIGHT * 3.5 + UP * 3.25)
        group_o = Group(heat_o, chart_o, line_o, row_o, tag_o)
        group_x = Group(heat_x, chart_x, line_x, row_x, tag_x)

        self.add(lad)
        self.say("s6_a")
        self.span(0.0, 0.15, FadeIn(head))
        self.span(0.1, 0.6, FadeIn(heat_o), FadeIn(chart_o), FadeIn(row_o), FadeIn(tag_o))
        self.add(line_o)

        self.say("s6_b")
        self.span(0.0, 0.62, prog_o.animate.set_value(no * 0.45), rate_func=linear)
        done = T("easy", 40, C_GREEN, weight=BOLD).move_to(RIGHT * 3.5 + DOWN * 2.6)
        self.at(0.66)
        self.play(FadeIn(done, scale=0.7), run_time=0.4)
        self.at(0.82)
        self.play(FadeOut(done), run_time=0.3)

        self.say("s6_c")
        self.span(0.0, 0.4, FadeOut(group_o), FadeIn(group_x))
        self.add(line_x)
        self.span(0.45, 0.98, prog_x.animate.set_value(nx * 0.6), rate_func=linear)

        self.say("s6_d")
        val_x.recolor(C_RED)
        stuck = T("stuck at 0.25", 34, C_RED, weight=BOLD).move_to(RIGHT * 3.5 + DOWN * 2.6)
        self.span(0.0, 0.5, prog_x.animate.set_value(nx), rate_func=linear)
        self.span(0.5, 0.9, FadeIn(stuck, scale=0.8), Indicate(row_x, color=C_RED, scale_factor=1.08))
        lad2 = ladder(4, broken=4)
        self.play(Transform(lad, lad2), run_time=0.5)

        self.say("s6_e")
        self.play(FadeOut(stuck), FadeOut(line_x), run_time=0.4)
        tries = [(1.0, 1.0, -0.5), (1.0, -1.0, -0.5), (0.0, 1.0, -0.5)]
        starts = [0.12, 0.42, 0.7]
        for (w1, w2, b), st in zip(tries, starts):
            ln = heat_x.line_mob(w1, w2, b, C_AMBER, 6)
            wrong = []
            for i, (px, py) in enumerate(nl.X):
                pred = (w1 * px + w2 * py + b) > 0
                if pred != bool(nl.Y_XOR[i, 0] > 0.5):
                    wrong.append(heat_x.cross_on(i, C_AMBER))
            self.at(st)
            self.play(Create(ln), *[Create(c) for c in wrong], run_time=0.6)
            self.wait(0.7)
            self.play(FadeOut(ln), *[FadeOut(c) for c in wrong], run_time=0.3)
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 7
class Scene07Hidden(CAScene):
    NARR = "long"

    def construct(self):
        ep, losses, params = net_run()
        W1, b1, W2, b2 = params[-1]
        final_map = nl.net_map(params[-1])
        head = chrome("Add a hidden layer", 5)
        lad = ladder(5, broken=4)

        net = NetDiagram((2, 4, 1), width=6.0, height=3.7, weights=[W1, W2]).move_to(LEFT * 3.7 + UP * 0.2)
        names = ["2 inputs", "4 hidden neurons", "1 output"]
        lab = VGroup(*[T(n, 22, MUTED).move_to([net.nodes[i].get_center()[0], -2.55, 0])
                       for i, n in enumerate(names)])
        hid_chip = chip("hidden layer", C_AMBER).move_to([net.nodes[1].get_center()[0], 2.65, 0])

        frames = blend_frames(final_map, 16)
        heat = HeatPlot(frames, nl.Y_XOR, size=4.4).move_to(RIGHT * 4.1 + UP * 0.2)
        useful = [j for j in range(W1.shape[1])
                  if 0 < int(np.sum((nl.X @ W1[:, j] + b1[0, j]) > 0)) < 4]
        cols = [C_AMBER, C_CYAN, C_VIOLET, C_GREEN]

        def hid_line(j):
            return heat.line_mob(float(W1[0, j]), float(W1[1, j]), float(b1[0, j]), cols[j % 4], 5)

        self.add(lad)
        self.say("s7_a")
        self.span(0.0, 0.1, FadeIn(head))
        self.span(0.1, 0.55, LaggedStart(*[FadeIn(layer) for layer in net.nodes], lag_ratio=0.5),
                  FadeIn(lab))
        self.span(0.5, 0.8, FadeIn(net.edge_group))
        self.span(0.8, 0.98, FadeIn(hid_chip, shift=DOWN * 0.2))

        self.say("s7_b")
        self.span(0.0, 0.2, FadeIn(heat))
        l0 = hid_line(useful[0]) if useful else VGroup()
        l1 = hid_line(useful[1]) if len(useful) > 1 else VGroup()
        self.span(0.2, 0.45, Create(l0))
        self.span(0.45, 0.7, Create(l1))
        self.span(0.72, 0.98, heat.idx.animate.set_value(len(frames) - 1), FadeOut(l0), FadeOut(l1))

        self.say("s7_c")
        self.play(heat.idx.animate.set_value(0), run_time=0.5)
        lines = [hid_line(j) for j in useful]
        for k, ln in enumerate(lines):
            self.span(0.1 + 0.18 * k, 0.1 + 0.18 * k + 0.15, Create(ln))
        self.finish_line(0.3)

        self.say("s7_d")
        self.play(FadeOut(heat), *[FadeOut(l) for l in lines], run_time=0.5)
        fwd = T("forward: make a guess", 26, C_CYAN, weight=BOLD)
        bwd = T("backward: share the blame", 26, C_RED, weight=BOLD)
        info = VGroup(fwd, bwd).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 4.3 + UP * 0.2)
        self.span(0.0, 0.2, FadeIn(fwd))
        self.span(0.2, 0.4, net.flash(C_CYAN, True))
        self.span(0.42, 0.55, FadeIn(bwd))
        self.span(0.55, 0.78, net.flash(C_RED, False))
        self.span(0.8, 0.98, Indicate(bwd, color=C_RED))

        self.say("s7_e")
        self.play(FadeOut(net), FadeOut(lab), FadeOut(hid_chip), FadeOut(info), run_time=0.5)
        src = (ROOT / "network.py").read_text(encoding="ascii").strip("\n").split("\n")
        split = next(i for i, s in enumerate(src) if s.startswith("for epoch"))
        page_a = "\n".join(src[:split]).rstrip("\n")
        page_b = "\n".join(src[split:])
        card_a = code_card(page_a, font_size=22, title="network.py  (setup)", min_width=8.2)
        fit(card_a, max_h=5.5)
        card_a.move_to(RIGHT * 0.7 + DOWN * 0.4)
        self.span(0.0, 0.2, FadeIn(card_a.card), FadeIn(card_a[1]), FadeIn(card_a[2]))
        self.span(0.2, 0.95, LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in card_a.block.lines if len(l) > 0],
                                         lag_ratio=0.12))
        self.add(card_a.block)

        self.say("s7_f")
        self.play(FadeOut(card_a), run_time=0.4)
        card_b = code_card(page_b, font_size=22, title="network.py  (the loop)", min_width=8.2)
        fit(card_b, max_h=5.5)
        card_b.move_to(RIGHT * 0.7 + DOWN * 0.4)
        self.play(FadeIn(card_b), run_time=0.5)
        bl = card_b.block
        idx = {k: next(i for i, s in enumerate(bl.src) if k in s)
               for k in ("# forward", "# backward", "# gradient")}
        sections = [("forward pass", idx["# forward"], idx["# forward"] + 3, C_CYAN),
                    ("loss + blame", idx["# backward"], idx["# backward"] + 2, C_RED),
                    ("step downhill", idx["# gradient"], idx["# gradient"] + 4, C_GREEN)]
        for k, (name, a, b, col) in enumerate(sections):
            hl = bl.highlight(a, b, col, 0.22)
            tag = chip(name, col, size=18).next_to(card_b, RIGHT, buff=0.25)
            tag.align_to(bl.anchors[a], UP)
            self.at(0.12 + 0.27 * k)
            self.play(FadeIn(hl), FadeIn(tag, shift=LEFT * 0.2), run_time=0.5)
        self.finish_line(0.6)
        self.clear_out()


# ================================================================== SCENE 8
class Scene08Payoff(CAScene):
    NARR = "long"

    def construct(self):
        ep, losses, params = net_run()
        frames = net_frames(params)
        N = len(frames) - 1
        head = chrome("Press run", tag="THE RESULT")
        lad = ladder(6)
        heat = HeatPlot(frames, nl.Y_XOR, size=5.4).move_to(LEFT * 3.8 + DOWN * 0.05)
        chart = LossChart(ep, losses, width=5.6, height=3.1).move_to(RIGHT * 3.7 + UP * 0.8)
        prog = ValueTracker(0)
        link(prog, heat, chart)
        ep_val = Readout(lambda: ep[int(round(prog.get_value()))], fmt="{:>4d}", size=34, color=INK)
        loss_val = Readout(lambda: losses[int(round(prog.get_value()))], size=34, color=C_AMBER)
        ep_row = VGroup(T("epoch", 22, MUTED), ep_val).arrange(RIGHT, buff=0.25)
        loss_row = VGroup(T("loss", 22, MUTED), loss_val).arrange(RIGHT, buff=0.25)
        rows = VGroup(ep_row, loss_row).arrange(RIGHT, buff=0.9).move_to(RIGHT * 3.7 + DOWN * 1.55)

        final = nl.net_out(params[-1])
        pred_chips = VGroup(*[
            T("(%d,%d) -> %.2f" % (int(p[0]), int(p[1]), v), 24, C_RED if t > 0.5 else C_BLUE,
              font=MONO, weight=BOLD)
            for p, v, t in zip(nl.X, final, nl.Y_XOR.ravel())]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        pred_card = panel(4.2, 2.35).move_to(RIGHT * 3.7 + DOWN * 2.35)
        pred_chips.move_to(pred_card)

        self.add(lad)
        self.say("s8_a")
        self.span(0.0, 0.3, FadeIn(head), FadeIn(heat), FadeIn(chart), FadeIn(rows))
        self.span(0.4, 1.0, prog.animate.set_value(22), rate_func=linear)

        self.say("s8_b")
        plateau = T("the plateau", 24, C_AMBER, weight=BOLD)
        plateau.move_to(chart.axes.c2p(450, 0.31))
        self.span(0.0, 0.45, prog.animate.set_value(40), rate_func=linear)
        self.span(0.0, 0.5, FadeIn(plateau))
        self.span(0.5, 0.9, prog.animate.set_value(100), rate_func=smooth)

        self.say("s8_c")
        self.play(FadeOut(plateau), run_time=0.3)
        self.span(0.0, 0.4, prog.animate.set_value(N), rate_func=linear)
        self.span(0.4, 0.95, FadeIn(pred_card), FadeIn(pred_chips, shift=UP * 0.2))

        self.say("s8_d")
        self.span(0.0, 0.1, FadeOut(heat), FadeOut(chart), FadeOut(rows), FadeOut(pred_card),
                  FadeOut(pred_chips), FadeOut(head))
        line = T("Downhill is learning.", 64, C_AMBER, weight=BOLD).move_to(UP * 1.4)
        btn_r = RoundedRectangle(corner_radius=0.3, width=3.6, height=0.95, fill_color=C_RED,
                                 fill_opacity=1, stroke_width=0)
        btn_t = T("Subscribe", 36, WHITE, weight=BOLD).move_to(btn_r)
        btn = VGroup(btn_r, btn_t).move_to(DOWN * 0.4)
        nxt = chip("next: reading handwritten digits", ACCENT, size=26).move_to(DOWN * 1.7)
        mark = wordmark(34).move_to(DOWN * 2.8)
        self.span(0.12, 0.4, FadeIn(line, scale=0.85))
        self.span(0.5, 0.7, FadeIn(btn, shift=UP * 0.2))
        self.span(0.72, 0.9, FadeIn(nxt, shift=UP * 0.2), FadeIn(mark))
        self.finish_line(1.2)
