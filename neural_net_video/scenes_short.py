"""scenes_short.py - 9:16 short: "Why one neuron can't learn XOR".

One scene, about 40 seconds, burned-in captions, safe zones respected.
The last frame matches the first one so the short loops cleanly.
Render with CA_FORMAT=short (render.py does this).
"""
import numpy as np
from manim import *  # noqa: F401,F403

from core import *  # noqa: F401,F403
from parts import *  # noqa: F401,F403
import nn_lab as nl
from scenes_long import net_run, net_frames, blend_frames, link


class ShortXor(CAScene):
    NARR = "short"
    CAPTIONS = True
    CAP_SIZE = 58

    def construct(self):
        ep, losses, params = net_run()
        frames = net_frames(params)
        N = len(frames) - 1
        W1, b1, W2, b2 = params[-1]
        final_map = nl.net_map(params[-1])

        banner = T("Why can't ONE neuron", 50, INK, weight=BOLD)
        banner2 = T("learn XOR?", 62, C_AMBER, weight=BOLD)
        head = VGroup(banner, banner2).arrange(DOWN, buff=0.12)
        fit(head, max_w=FW * 0.9)
        head.move_to(UP * (SAFE_TOP - 0.9))

        flat = [nl.flat_map(0.5)]
        morph = blend_frames(final_map, 16)
        heat = HeatPlot(flat + morph[1:] + frames, nl.Y_XOR, size=6.8, axis_text=False)
        heat.move_to(UP * 1.2)
        n_flat = 1
        n_morph = len(morph) - 1
        base_hidden = n_flat + n_morph          # index where training frames start
        heat.set_index(0)

        loss_val = Readout(lambda: losses[int(round(max(0, min(N, heat.idx.get_value() - base_hidden))))],
                           size=44, color=C_AMBER)
        loss_row = VGroup(T("loss", 30, MUTED), loss_val).arrange(RIGHT, buff=0.3)
        loss_row.move_to(UP * (SAFE_BOTTOM + 2.1))

        # opening: the XOR dots on a blank map, hook line
        self.say("sh_a")
        self.span(0.0, 0.5, FadeIn(head, shift=DOWN * 0.2), FadeIn(heat))

        self.say("sh_b")
        pulse = [Indicate(d, color=WHITE, scale_factor=1.35) for d in heat.pts]
        self.span(0.15, 0.9, LaggedStart(*pulse, lag_ratio=0.3))

        # one straight line, always one dot wrong
        self.say("sh_c")
        tries = [(1.0, 1.0, -0.5), (1.0, -1.0, -0.5), (0.0, 1.0, -0.5)]
        starts = [0.12, 0.42, 0.7]
        for (w1, w2, b), st in zip(tries, starts):
            ln = heat.line_mob(w1, w2, b, C_AMBER, 7)
            wrong = []
            for i, (px, py) in enumerate(nl.X):
                if ((w1 * px + w2 * py + b) > 0) != bool(nl.Y_XOR[i, 0] > 0.5):
                    wrong.append(heat.cross_on(i, C_AMBER))
            self.at(st)
            self.play(Create(ln), *[Create(c) for c in wrong], run_time=0.55)
            self.wait(0.6)
            self.play(FadeOut(ln), *[FadeOut(c) for c in wrong], run_time=0.3)

        # hidden layer: several lines, the space bends
        self.say("sh_d")
        cols = [C_AMBER, C_CYAN, C_VIOLET, C_GREEN]
        useful = [j for j in range(W1.shape[1])
                  if 0 < int(np.sum((nl.X @ W1[:, j] + b1[0, j]) > 0)) < 4]
        lines = [heat.line_mob(float(W1[0, j]), float(W1[1, j]), float(b1[0, j]), cols[j % 4], 6)
                 for j in useful]
        for k, ln in enumerate(lines):
            self.span(0.05 + 0.18 * k, 0.05 + 0.18 * k + 0.16, Create(ln))
        self.span(0.5, 0.95, heat.idx.animate.set_value(n_morph), *[FadeOut(l) for l in lines])

        # watch it train
        self.say("sh_e")
        heat.idx.set_value(base_hidden)
        self.span(0.0, 0.15, FadeIn(loss_row))
        self.span(0.15, 0.98, heat.idx.animate.set_value(base_hidden + N), rate_func=linear)

        # end card; the last beat fades the picture back toward the start
        self.say("sh_f")
        sig = T("Downhill is learning.", 56, C_AMBER, weight=BOLD)
        fit(sig, max_w=FW * 0.9)
        sig.move_to(UP * (SAFE_TOP - 2.9))
        tag = wordmark(30)
        tag.move_to(UP * (SAFE_BOTTOM + 1.0 + 0.0))
        self.span(0.1, 0.4, FadeOut(loss_row), FadeIn(tag))
        self.span(0.45, 0.8, FadeIn(sig, scale=0.9))
        self.finish_line(0.2)
        self.play(heat.idx.animate.set_value(0), FadeOut(sig), FadeOut(tag), run_time=0.7)
