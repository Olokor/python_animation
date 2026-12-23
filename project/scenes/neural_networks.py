"""Chapter 5 - How AI uses GPUs (120 s)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.base import *
from components.neural_network import NeuralNet
from components.processor import block


def pulse_layers(net, color=NV_GREEN, per=0.45):
    return LaggedStart(*[l.animate.set_color(color) for l in net.layers],
                       lag_ratio=0.9, run_time=per * len(net.layers))


def reset_net(net):
    return [l.animate.set_color(CYAN) for l in net.layers]


class Ch05AI(ChapterScene):
    KEY = "ch05"

    def construct(self):
        # --- Layers
        self.at("A neural network is a stack")
        bar = title_bar("INSIDE A NEURAL NETWORK", CYAN)
        net = NeuralNet([4, 6, 6, 3], width=9.0, height=3.6)
        net.shift(DOWN * 0.3)
        self.play(FadeIn(bar), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(l, scale=0.6) for l in net.layers],
                              lag_ratio=0.3), run_time=1.4)
        self.play(*[Create(e, lag_ratio=0.02) for e in net.edges], run_time=1.4)
        names = [("Input", NV_GREEN), ("Hidden", CYAN), ("Hidden", CYAN),
                 ("Output", AMBER)]
        labs = VGroup(*[T(n, SZ_LABEL, c, BOLD).next_to(l, DOWN, buff=0.3)
                        for (n, c), l in zip(names, net.layers)])
        labs.set_y(net.get_bottom()[1] - 0.45)
        self.at("An input layer receives")
        ex = T("pixels, words, sound", SZ_LABEL, GREY).next_to(
            net.layers[0], UP, buff=0.35)
        self.play(FadeIn(labs[0]), FadeIn(ex), net.layers[0].animate.set_color(
            NV_GREEN), run_time=1.2)
        self.at("Hidden layers transform")
        self.play(FadeIn(labs[1]), FadeIn(labs[2]),
                  net.layers[1].animate.set_color(CYAN),
                  Indicate(net.layers[1]), Indicate(net.layers[2]), run_time=1.6)
        self.at("And an output layer")
        ex2 = T("a label, or the next word", SZ_LABEL, GREY).next_to(
            net.layers[3], UP, buff=0.35)
        self.play(FadeIn(labs[3]), FadeIn(ex2), net.layers[3].animate.set_color(
            AMBER), run_time=1.2)

        # --- Tensors
        self.at("The data itself is stored")
        self.play(FadeOut(ex), FadeOut(ex2), run_time=0.4)
        stack = VGroup(*[Square(1.0, stroke_color=AMBER, stroke_width=2,
                                fill_color=AMBER, fill_opacity=0.15)
                         for _ in range(3)])
        for i, s in enumerate(stack):
            s.move_to(np.array([0.25 * i, 0.25 * i, 0]))
        stack.move_to(UP * 2.35 + LEFT * 4.0)
        tl = T("tensors: multidimensional arrays of numbers", SZ_LABEL, AMBER)
        tl.next_to(stack, RIGHT, buff=0.5)
        self.play(FadeIn(stack, lag_ratio=0.3), Write(tl), run_time=2.0)

        # --- Forward propagation
        self.at("As information flows forward")
        self.play(FadeOut(stack), FadeOut(tl), run_time=0.5)
        self.play(*reset_net(net), run_time=0.3)
        self.play(pulse_layers(net))
        self.at("This is called forward")
        fp = T("FORWARD PROPAGATION", SZ_BODY, NV_GREEN, BOLD).next_to(
            bar, DOWN, buff=0.3)
        eq = MathTex(r"\mathbf{y} = f(W\mathbf{x} + \mathbf{b})", color=WHITE)
        eq.scale(1.1).next_to(fp, DOWN, buff=0.25)
        self.play(Write(fp), run_time=1.0)
        self.play(Write(eq), run_time=1.4)
        self.play(*reset_net(net), run_time=0.3)
        self.play(pulse_layers(net))
        mm = T("each layer = a matrix multiplication", SZ_LABEL, CYAN)
        mm.to_edge(DOWN, buff=0.25)
        self.play(FadeIn(mm, shift=UP * 0.1), run_time=0.8)

        # --- Training loop
        self.at("But how does a network learn")
        self.play(FadeOut(fp), FadeOut(eq), FadeOut(mm), FadeOut(labs),
                  FadeOut(bar), run_time=0.7)
        self.play(*reset_net(net), run_time=0.2)
        bar2 = title_bar("THE TRAINING LOOP", AMBER)
        self.play(FadeIn(bar2), net.animate.scale(0.7).move_to(
            RIGHT * 3.0 + DOWN * 0.1), run_time=1.2)
        steps = ["Input data", "Prediction", "Compare with answer",
                 "Loss measures error", "Backpropagation: gradients",
                 "Update parameters", "Repeat"]
        rows = VGroup()
        for i, s in enumerate(steps):
            circ = Circle(radius=0.22, stroke_color=GREY, stroke_width=2)
            num = T(str(i + 1), SZ_SMALL, GREY, BOLD).move_to(circ)
            txt = T(s, SZ_LABEL, GREY).next_to(circ, RIGHT, buff=0.25)
            rows.add(VGroup(circ, num, txt))
        rows.arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        rows.move_to(LEFT * 3.6 + DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.12), run_time=1.6)
        cap = T("", SZ_LABEL, WHITE)
        cap.move_to(RIGHT * 3.0 + DOWN * 2.6)

        def light(i, col):
            anims = []
            for j, r in enumerate(rows):
                if j == i:
                    anims += [r[0].animate.set_stroke(col, 3),
                              r[1].animate.set_color(col),
                              r[2].animate.set_color(WHITE)]
                else:
                    anims += [r[0].animate.set_stroke(GREY, 2),
                              r[1].animate.set_color(GREY),
                              r[2].animate.set_color(GREY)]
            return anims

        def set_cap(txt, col=WHITE):
            nonlocal cap
            new = T(txt, SZ_LABEL, col).move_to(RIGHT * 3.0 + DOWN * 2.6)
            if len(cap.submobjects) == 0:
                self.add(new)
                cap = new
                return []
            anim = ReplacementTransform(cap, new)
            cap = new
            return [anim]

        self.at("First, the network receives")
        self.play(*light(0, NV_GREEN), net.layers[0].animate.set_color(NV_GREEN),
                  run_time=0.8)
        cap = T("photo of a cat goes in", SZ_LABEL, WHITE).move_to(
            RIGHT * 3.0 + DOWN * 2.6)
        self.play(FadeIn(cap), run_time=0.5)
        self.at("Second, it makes a prediction")
        self.play(*light(1, CYAN), *set_cap("prediction: dog (62%)", CYAN),
                  pulse_layers(net, CYAN, 0.35), run_time=1.6)
        self.at("Third, the prediction is compared")
        self.play(*light(2, AMBER), *set_cap("correct answer: cat", AMBER),
                  run_time=1.0)
        self.at("Fourth, a loss function")
        self.play(*light(3, RED), *set_cap("loss = 0.84 (high error)", RED),
                  run_time=1.0)
        self.at("Fifth, backpropagation")
        back = LaggedStart(*[g.animate.set_stroke(RED, opacity=0.9)
                             for g in reversed(net.edges)], lag_ratio=0.6)
        self.play(*light(4, RED), *set_cap("gradients flow backwards", RED),
                  back, run_time=2.4)
        self.at("Sixth, the model parameters")
        self.play(*light(5, NV_GREEN), *set_cap("weights nudged to reduce error",
                                                NV_GREEN),
                  *[g.animate.set_stroke(NV_GREEN, opacity=0.6)
                    for g in net.edges], run_time=1.2)
        self.at("And seventh")
        loop = CurvedArrow(rows.get_bottom() + LEFT * 0.8 + DOWN * 0.1,
                           rows.get_top() + LEFT * 0.8 + UP * 0.1,
                           angle=TAU / 4, color=NV_GREEN, stroke_width=4)
        self.play(*light(6, NV_GREEN), *set_cap("repeat: thousands to millions of times",
                                                NV_GREEN),
                  Create(loop), run_time=1.6)

        # --- Loss curve
        self.at("Watch the loss fall")
        self.play(FadeOut(rows), FadeOut(net), FadeOut(cap), FadeOut(loop),
                  FadeOut(bar2), run_time=0.7)
        bar3 = title_bar("LOSS DECREASES AS TRAINING PROGRESSES", AMBER)
        ax = Axes(x_range=[0, 100, 20], y_range=[0, 2.5, 0.5], x_length=9.0,
                  y_length=3.9,
                  axis_config={"color": GREY, "include_numbers": False,
                               "stroke_width": 2},
                  tips=False).shift(DOWN * 0.1 + RIGHT * 0.3)
        xl = T("training iterations", SZ_LABEL, GREY).next_to(ax, DOWN, buff=0.25)
        yl = T("loss", SZ_LABEL, GREY).next_to(ax.y_axis, UP, buff=0.15)
        curve = ax.plot(lambda x: 2.2 * np.exp(-x / 22.0) + 0.15
                        + 0.06 * np.sin(x / 2.2) * np.exp(-x / 60.0),
                        x_range=[0, 100], color=AMBER, stroke_width=5)
        self.play(FadeIn(bar3), Create(ax), Write(xl), Write(yl), run_time=1.6)
        dot = Dot(color=WHITE, radius=0.1).move_to(curve.get_start())
        self.add(dot)
        mm2 = T("every pass = more matrix maths = heavy computation", SZ_BODY,
                CYAN, BOLD).to_edge(DOWN, buff=0.3)
        self.play(AnimationGroup(
            Create(curve, run_time=5.5, rate_func=linear),
            MoveAlongPath(dot, curve, run_time=5.5, rate_func=linear),
            Succession(Wait(2.0), FadeIn(mm2, shift=UP * 0.1, run_time=0.8))))
        low = T("lower loss = better predictions", SZ_BODY, NV_GREEN, BOLD)
        low.move_to(ax.get_center() + UP * 1.0 + RIGHT * 1.5)
        self.play(FadeIn(low, shift=UP * 0.1), run_time=0.8)

        # --- Training vs inference
        self.at("Once training is finished")
        self.play(FadeOut(ax), FadeOut(curve), FadeOut(dot), FadeOut(xl),
                  FadeOut(yl), FadeOut(low), FadeOut(mm2), FadeOut(bar3),
                  run_time=0.7)
        tcard = VGroup(RoundedRectangle(corner_radius=0.15, width=5.4,
                                        height=2.0, stroke_color=AMBER,
                                        stroke_width=2, fill_color=AMBER,
                                        fill_opacity=0.12),
                       T("TRAINING", SZ_HEAD, AMBER, BOLD),
                       T("learning the parameters", SZ_LABEL, WHITE))
        tcard[1].move_to(tcard[0].get_center() + UP * 0.35)
        tcard[2].move_to(tcard[0].get_center() + DOWN * 0.35)
        icard = VGroup(RoundedRectangle(corner_radius=0.15, width=5.4,
                                        height=2.0, stroke_color=NV_GREEN,
                                        stroke_width=2, fill_color=NV_GREEN,
                                        fill_opacity=0.12),
                       T("INFERENCE", SZ_HEAD, NV_GREEN, BOLD),
                       T("using the trained model", SZ_LABEL, WHITE))
        icard[1].move_to(icard[0].get_center() + UP * 0.35)
        icard[2].move_to(icard[0].get_center() + DOWN * 0.35)
        tcard.move_to(LEFT * 3.4 + UP * 1.6)
        icard.move_to(RIGHT * 3.4 + UP * 1.6)
        self.play(FadeIn(tcard, shift=RIGHT * 0.3), FadeIn(icard, shift=LEFT * 0.3),
                  run_time=1.4)
        self.at("When a chatbot writes")
        chat = RoundedRectangle(corner_radius=0.2, width=9.6, height=2.0,
                                stroke_color=CYAN, stroke_width=2,
                                fill_color=BG_PANEL, fill_opacity=1)
        chat.move_to(DOWN * 1.5)
        words = "GPUs run the same trained model for every reply".split()
        wt = VGroup(*[T(w, SZ_BODY, WHITE) for w in words]).arrange(
            RIGHT, buff=0.2)
        if wt.width > 9.0:
            wt.scale_to_fit_width(9.0)
        wt.move_to(chat)
        self.play(FadeIn(chat), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(w, shift=RIGHT * 0.1) for w in wt],
                              lag_ratio=0.5), run_time=4.0)
        self.at("GPUs help with both")
        self.play(Circumscribe(tcard, color=AMBER), Circumscribe(icard,
                                                                 color=NV_GREEN),
                  run_time=1.6)
        gp = T("GPUs help with both", SZ_BODY, WHITE, BOLD)
        gp.next_to(chat, DOWN, buff=0.35)
        self.play(FadeIn(gp), run_time=0.6)

        # --- Memory
        self.at("One more thing matters")
        self.play(FadeOut(tcard), FadeOut(icard), FadeOut(chat), FadeOut(wt),
                  FadeOut(gp), run_time=0.7)
        bar4 = title_bar("MEMORY MATTERS TOO", NV_GREEN)
        gpu = block("GPU", 3.0, 2.2, NV_GREEN, SZ_HEAD).move_to(LEFT * 3.6)
        mem = block("MEMORY", 3.0, 2.2, CYAN, SZ_HEAD).move_to(RIGHT * 3.6)
        gpu.shift(DOWN * 0.3)
        mem.shift(DOWN * 0.3)
        bus1 = Line(gpu.get_right() + UP * 0.5, mem.get_left() + UP * 0.5,
                    stroke_color=GREY, stroke_width=2)
        bus2 = Line(gpu.get_right() + DOWN * 0.5, mem.get_left() + DOWN * 0.5,
                    stroke_color=GREY, stroke_width=2)
        self.play(FadeIn(bar4), FadeIn(gpu), FadeIn(mem), Create(bus1),
                  Create(bus2), run_time=1.4)
        self.at("Large models contain billions")
        cap1 = T("capacity: billions of parameters", SZ_LABEL, CYAN)
        cap1.next_to(mem, DOWN, buff=0.35)
        cells = VGroup(*[Square(0.18, stroke_width=0.5, stroke_color=CYAN,
                                fill_color=CYAN, fill_opacity=0.5)
                         for _ in range(40)]).arrange_in_grid(5, 8, buff=0.03)
        cells.move_to(mem.get_center() + DOWN * 0.1)
        self.play(FadeOut(mem[1]), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.04),
                  Write(cap1), run_time=2.4)
        self.at("The chip must store")
        cap2 = T("bandwidth: how fast data moves", SZ_LABEL, NV_GREEN)
        cap2.next_to(gpu, DOWN, buff=0.35)
        self.play(Write(cap2), run_time=1.0)
        dots = VGroup(*[Dot(radius=0.07, color=NV_GREEN) for _ in range(6)])
        anims = []
        for i, d in enumerate(dots):
            line = bus1 if i % 2 == 0 else bus2
            path = Line(line.get_start(), line.get_end()) if i < 3 else Line(
                line.get_end(), line.get_start())
            d.move_to(path.get_start())
            anims.append(MoveAlongPath(d, path, rate_func=linear))
        self.add(dots)
        for _ in range(3):
            self.play(*[MoveAlongPath(d, Line(d.get_center(),
                                              (bus1 if i % 2 == 0 else bus2)
                                              .get_end() if i < 3 else
                                              (bus1 if i % 2 == 0 else bus2)
                                              .get_start()),
                                      rate_func=linear)
                        for i, d in enumerate(dots)], run_time=1.0)
            self.play(*[MoveAlongPath(d, Line(d.get_center(),
                                              (bus1 if i % 2 == 0 else bus2)
                                              .get_start() if i < 3 else
                                              (bus1 if i % 2 == 0 else bus2)
                                              .get_end()),
                                      rate_func=linear)
                        for i, d in enumerate(dots)], run_time=1.0)
        self.at("So who built the hardware")
        q = T("Who built the hardware and the software?", SZ_HEAD, WHITE, BOLD)
        q.to_edge(DOWN, buff=0.8)
        self.play(FadeIn(q, shift=UP * 0.2), run_time=1.0)
        self.finish()
