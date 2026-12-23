"""Hook + Scenes 1-5 (regression basics, residuals, MSE, RMSE, MAE).

Each method is a mixin method of the main VoiceoverScene and relies on:
    self.say(text, *steps)   narrated block; steps are played in order
    self.next_scene()        fade everything out
"""
import numpy as np
from manim import (
    Arrow, Brace, Circle, Create, DashedLine, DecimalNumber, DOWN, FadeIn,
    FadeOut, GrowFromCenter, Indicate, LaggedStart, LEFT, Line, RIGHT,
    ReplacementTransform, Square, Transform, UP, ValueTracker, WHITE, Write,
    always_redraw, Rectangle, VGroup, Text, ORIGIN, BOLD, Dot,
)
from helpers import (
    BG, DATA, ERR, GOOD, PANEL, PRED, SOFT, WARN,
    axis_labels, code_panel, fit, info_card, make_axes, plot_fn, points,
    residual_segments, stacked_bar, tex, tick_labels, title_text, txt,
)
import metrics as mt


def place_left(mob, x_left, y):
    """Put mob's vertical center at y and its left edge at x_left."""
    mob.move_to([0, y, 0])
    mob.shift(RIGHT * (x_left - mob.get_left()[0]))
    return mob


class ScenesA:
    # ------------------------------------------------------------------ HOOK
    def hook(self):
        houses = [(60, 120), (90, 165), (120, 215)]
        hx = [h[0] for h in houses]
        hy = [h[1] for h in houses]
        m_h, b_h = np.polyfit(hx, hy, 1)

        def f(x):
            return m_h * x + b_h

        ax = make_axes([40, 140, 20], [40, 260, 40], 7.4, 5.0)
        ax.to_edge(LEFT, buff=1.1).shift(DOWN * 0.3)
        ticks = tick_labels(ax, [40, 60, 80, 100, 120, 140], [40, 80, 120, 160, 200, 240])
        labels = axis_labels(ax, "House size (m²)", "Price ($ thousands)")
        cards = VGroup(*[info_card(f"{s} m²", f"${p},000") for s, p in houses])
        cards.arrange(DOWN, buff=0.3).to_edge(RIGHT, buff=0.8)

        self.say(
            "You're looking for a home. Three houses. Three prices. And each one tells a story.",
            LaggedStart(*[FadeIn(c, shift=LEFT) for c in cards], lag_ratio=0.4),
            [Create(ax), FadeIn(ticks), FadeIn(labels)],
        )

        dots = points(ax, hx, hy, DATA, 0.13)
        self.say(
            "Put them on a graph, and a pattern appears. Bigger houses cost more.",
            LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.4),
        )

        line = Line(ax.c2p(45, f(45)), ax.c2p(135, f(135)), color=PRED, stroke_width=7)
        new_x = DashedLine(ax.c2p(100, 40), ax.c2p(100, 255), color=SOFT)
        new_lbl = txt("New house: 100 m²", WHITE, 26).next_to(ax.c2p(100, 258), UP, buff=0.12)
        self.say(
            "A model draws a line through them. Now a new house shows up: one hundred square meters. "
            "What will it sell for?",
            [FadeOut(cards), Create(line, run_time=2)],
            [Create(new_x), FadeIn(new_lbl)],
        )

        col_x = ax.get_right()[0] + 0.6
        dot_a = Dot(ax.c2p(100, 180), color=PRED)
        dot_act = Dot(ax.c2p(100, 200), color=DATA)
        ring = Circle(radius=0.2, color=DATA, stroke_width=4).move_to(dot_act)
        dot_b = Dot(ax.c2p(100, 240), color=PRED)
        y_a = ax.c2p(100, 180)[1] - 0.15
        y_act = ax.c2p(100, 200)[1] + 0.3
        y_b = ax.c2p(100, 240)[1] + 0.1
        lab_a = place_left(txt("A: $180,000", PRED, 28), col_x, y_a)
        lab_act = place_left(txt("Actual: $200,000", DATA, 28), col_x, y_act)
        lab_b = place_left(txt("B: $240,000", PRED, 28), col_x, y_b)
        self.say(
            "Two models make two predictions. A says a hundred and eighty thousand. "
            "B says two hundred forty thousand. The house actually sold for two hundred thousand.",
            [GrowFromCenter(dot_a), FadeIn(lab_a)],
            [GrowFromCenter(dot_b), FadeIn(lab_b)],
            [GrowFromCenter(dot_act), Create(ring), FadeIn(lab_act)],
        )

        gap_a = Line(ax.c2p(100, 180), ax.c2p(100, 200), color=ERR, stroke_width=9)
        gap_b = Line(ax.c2p(100, 200), ax.c2p(100, 240), color=ERR, stroke_width=9)
        math_a = place_left(tex("200-180=+20", color=ERR, font_size=38), col_x, y_a)
        math_b = place_left(tex("200-240=-40", color=ERR, font_size=38), col_x, y_b)
        self.say(
            "Look at those gaps. A is twenty thousand too low. B is forty thousand too high. "
            "And those gaps are about to become math.",
            [Create(gap_a), Create(gap_b)],
            [ReplacementTransform(lab_a, math_a), ReplacementTransform(lab_b, math_b), FadeOut(lab_act)],
        )

        question = txt(
            "How do we teach a machine to recognize\nwhen its predictions are wrong,\n"
            "and measure just how wrong they are?",
            WHITE, 44, line_spacing=0.9,
        )
        self.say(
            "So here's the big question. How do we teach a machine to recognize when its "
            "predictions are wrong, and how do we measure just how wrong they are?",
            [FadeOut(*self.mobjects)],
            [Write(question)],
            frac=0.8,
        )

        t1 = txt("LINEAR REGRESSION", PRED, 78, weight=BOLD)
        t2 = txt("EVERY LOSS FUNCTION EXPLAINED", WHITE, 46, weight=BOLD)
        fit(t2, max_w=13.0)
        VGroup(t1, t2).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        bar = Line(t2.get_left() + DOWN * 0.45, t2.get_right() + DOWN * 0.45, color=DATA, stroke_width=6)
        self.say(
            "And here's the twist. Different ways of measuring the very same error "
            "can lead to completely different models. Let's find out why.",
            [FadeOut(question)],
            [Write(t1, run_time=1.6), FadeIn(t2, shift=UP * 0.3), Create(bar)],
        )

    # ---------------------------------------------------------------- SCENE 1
    def scene1(self):
        xs = [50, 60, 70, 80, 90, 100, 110, 120]
        ys = [105, 125, 128, 150, 168, 170, 200, 212]
        m_fit, b_fit = [float(v) for v in np.polyfit(xs, ys, 1)]

        title = title_text("What Is Linear Regression?")
        ax = make_axes([0, 140, 20], [0, 260, 40], 7.0, 4.5)
        ax.to_edge(LEFT, buff=0.95).shift(DOWN * 0.45)
        ticks = tick_labels(ax, [0, 20, 40, 60, 80, 100, 120, 140], [0, 80, 160, 240])
        labels = axis_labels(ax, "House size x (m²)", "Price ($ thousands)")
        dots = points(ax, xs, ys, DATA, 0.1)

        self.say(
            "Let's start with a simple question. Can we predict a house's price from its size? "
            "Here are eight houses.",
            [Write(title)],
            [Create(ax), FadeIn(ticks), FadeIn(labels)],
            [LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.2)],
        )

        eq = tex(r"\hat{y}=mx+b", font_size=64).move_to([4.2, 2.0, 0])
        self.say(
            "Linear regression says: draw a straight line. The predicted price, y-hat, "
            "equals m times x, plus b.",
            [Write(eq)],
        )

        def legend_row(sym, text):
            return VGroup(tex(sym, font_size=36), txt(text, WHITE, 24)).arrange(RIGHT, buff=0.3)

        legend = VGroup(
            legend_row("x", "input: house size"),
            legend_row(r"\hat{y}", "output: predicted price"),
            legend_row("m", "slope: price rise per m²"),
            legend_row("b", "intercept: prediction at x = 0"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        fit(legend, max_w=5.6)
        legend.move_to([4.2, 0.0, 0])
        self.say(
            "Here, x is the input, the house size. y-hat is the predicted price. "
            "m is the slope: how fast the price rises for each extra square meter. "
            "And b is the intercept: the prediction when x is zero.",
            [LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in legend], lag_ratio=0.6)],
        )

        mtr, btr = ValueTracker(0.4), ValueTracker(50.0)

        def f(x):
            return mtr.get_value() * x + btr.get_value()

        line = always_redraw(lambda: Line(ax.c2p(15, f(15)), ax.c2p(130, f(130)),
                                          color=PRED, stroke_width=6))
        resid = always_redraw(lambda: residual_segments(ax, xs, ys, [f(x) for x in xs]))
        lab_m, lab_b = tex("m=", font_size=36), tex("b=", font_size=36)
        dm = DecimalNumber(0.4, num_decimal_places=2, font_size=36, color=PRED)
        db = DecimalNumber(50.0, num_decimal_places=2, font_size=36, color=PRED)
        readout = VGroup(lab_m, dm, lab_b, db).arrange(RIGHT, buff=0.18)
        readout.move_to([4.2, -2.3, 0])
        dm.add_updater(lambda d: d.set_value(mtr.get_value()))
        db.add_updater(lambda d: d.set_value(btr.get_value()))

        self.say(
            "Right now, this line misses almost every house. Those red gaps are the residuals.",
            [FadeIn(line), FadeIn(resid), FadeIn(readout)],
        )
        self.say(
            "Turn the slope and the intercept, and the line moves, and every gap changes with it. "
            "Watch the line settle toward the points.",
            [mtr.animate.set_value(1.2), btr.animate.set_value(85.0)],
            [mtr.animate.set_value(m_fit), btr.animate.set_value(b_fit)],
            frac=0.9,
        )
        res_note = tex(r"\text{residual}=y-\hat{y}", font_size=40).move_to([4.2, -3.3, 0])
        self.say(
            "Even the best line won't hit every point, and that's fine. Regression isn't about "
            "perfect predictions. It's about learning a useful relationship from data.",
            [Write(res_note)],
        )

    # ---------------------------------------------------------------- SCENE 2
    def scene2(self):
        y, p = mt.Y_TRUE, mt.Y_PRED
        xs = [1, 2, 3, 4]
        title = title_text("Residuals, Errors, and Loss")
        ax = make_axes([0, 5, 1], [0, 300, 50], 6.0, 4.1)
        ax.to_edge(LEFT, buff=0.95).shift(DOWN * 0.5)
        ticks = tick_labels(ax, [1, 2, 3, 4], [0, 100, 200, 300])
        labels = axis_labels(ax, "House number", "Price ($ thousands)")
        act = points(ax, xs, y, DATA, 0.11)
        prd = points(ax, xs, p, PRED, 0.11)
        pred_path = VGroup(*[Line(ax.c2p(xs[i], p[i]), ax.c2p(xs[i + 1], p[i + 1]),
                                  color=PRED, stroke_width=3) for i in range(3)])

        self.say(
            "Here's a tiny dataset: four houses, prices in thousands of dollars. "
            "The actual prices are one hundred, one fifty, two hundred, and two fifty. "
            "The model predicted a hundred ten, a hundred forty, one ninety, and two eighty.",
            [Write(title)],
            [Create(ax), FadeIn(ticks), FadeIn(labels)],
            [LaggedStart(*[GrowFromCenter(d) for d in act], lag_ratio=0.3)],
            [LaggedStart(*[GrowFromCenter(d) for d in prd], lag_ratio=0.3), Create(pred_path)],
        )

        cells = [
            ["Actual"] + [str(int(v)) for v in y],
            ["Predicted"] + [str(int(v)) for v in p],
            ["Residual"] + [str(int(v)) for v in mt.RESIDUALS],
        ]
        colors = [DATA, PRED, ERR]
        flat = []
        for r, row in enumerate(cells):
            for c, s in enumerate(row):
                flat.append(txt(s, colors[r] if c > 0 else WHITE, 26))
        grid = VGroup(*flat).arrange_in_grid(rows=3, cols=5, buff=(0.5, 0.4))
        fit(grid, max_w=6.4)
        grid.move_to([3.9, 0.2, 0])
        formula = tex(r"\text{residual}=\text{actual}-\text{predicted}", font_size=38)
        fit(formula, max_w=6.4).move_to([3.9, 2.2, 0])
        self.say(
            "To get each residual, subtract the prediction from the actual value.",
            [Write(formula)],
            [FadeIn(grid)],
        )

        resids = residual_segments(ax, xs, y, p, ERR, 6)
        self.say(
            "Each residual is just a vertical gap: minus ten, plus ten, plus ten, and minus thirty.",
            [LaggedStart(*[Create(s) for s in resids], lag_ratio=0.4)],
        )

        cancel = tex(r"(+10)+(-10)=0", color=WARN, font_size=44).move_to([3.9, -1.7, 0])
        cancel_note = txt("signed errors cancel out!", WARN, 28).next_to(cancel, DOWN, buff=0.25)
        self.say(
            "Why not just add them up? Because plus ten and minus ten cancel each other. "
            "A model could look perfect on paper while being wrong everywhere.",
            [Write(cancel)],
            [FadeIn(cancel_note)],
        )

        self.next_scene()
        arrow = Arrow(LEFT * 1.2, RIGHT * 1.2, color=WHITE, buff=0)
        a = txt("error", ERR, 52)
        b = txt("penalty", WARN, 52)
        flow = VGroup(a, arrow, b).arrange(RIGHT, buff=0.5).move_to([0, 0.3, 0])
        name = txt("a loss function", PRED, 40).next_to(arrow, UP, buff=0.35)
        self.say(
            "So we need a rule that turns each error into a penalty. That rule is called a loss function.",
            [FadeIn(a, shift=RIGHT), Create(arrow), FadeIn(b, shift=LEFT)],
            [FadeIn(name)],
        )

        def term(head, body, color):
            box = RoundedRectangle_card(color)
            h = txt(head, color, 32, weight=BOLD)
            t = txt(body, WHITE, 24)
            VGroup(h, t).arrange(DOWN, buff=0.15).move_to(box.get_center())
            return VGroup(box, h, t)

        cards = VGroup(
            term("Residual", "one gap: observed - predicted", ERR),
            term("Loss function", "the penalty for one error", WARN),
            term("Training objective", "total loss the model minimizes", GOOD),
            term("Evaluation metric", "number we report to judge it", DATA),
        ).arrange_in_grid(rows=2, cols=2, buff=0.4).move_to([0, -0.2, 0])
        self.say(
            "Four words to keep straight. A residual is one gap. A loss function penalizes one error. "
            "The training objective is the total loss a model minimizes. And an evaluation metric "
            "is the number we report. They sometimes share a formula, but their jobs are different.",
            [FadeOut(VGroup(flow, name)), Write(title_text("Four Ideas, Four Jobs"))],
            [LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.5)],
            frac=0.9,
        )

    # ---------------------------------------------------------------- SCENE 3
    def scene3(self):
        res = [int(v) for v in mt.RESIDUALS]
        sq = [r * r for r in res]
        slots = [-4.8, -1.6, 1.6, 4.8]
        scale = 0.06
        title = title_text("Mean Squared Error (MSE)")
        lines = VGroup(*[
            Line(LEFT * abs(r) * scale / 2, RIGHT * abs(r) * scale / 2,
                 color=ERR, stroke_width=9).move_to([x, 0.1, 0])
            for r, x in zip(res, slots)
        ])
        signed = VGroup(*[
            txt(f"{r:+d}", ERR, 28).move_to([x, -1.3, 0])
            for r, x in zip(res, slots)
        ])
        self.say(
            "To build MSE, start with the residuals as line segments. "
            "Minus ten, plus ten, plus ten, and minus thirty.",
            [Write(title)],
            [LaggedStart(*[Create(l) for l in lines], lag_ratio=0.3), FadeIn(signed)],
        )

        squares = VGroup(*[
            Square(side_length=abs(r) * scale, fill_color=(ERR if abs(r) == 30 else WARN),
                   fill_opacity=0.7, stroke_color=WARN, stroke_width=3).move_to([x, 0.1, 0])
            for r, x in zip(res, slots)
        ])
        sq_labels = VGroup(*[
            tex(f"({r})^2={s}", color=WHITE, font_size=34).move_to([x, -1.4, 0])
            for r, s, x in zip(res, sq, slots)
        ])
        self.say(
            "Now square each one. Literally. The segment becomes a square, "
            "and the area of that square is the penalty.",
            [*[ReplacementTransform(l, s) for l, s in zip(lines, squares)],
             *[ReplacementTransform(a, b) for a, b in zip(signed, sq_labels)]],
        )
        self.say(
            "A hundred, a hundred, a hundred, and nine hundred. See how that one big miss swallows everything?",
            [Indicate(squares[3], color=ERR, scale_factor=1.15)],
        )

        f = tex(r"\text{MSE}", "=", r"\frac{1}{n}", r"\sum_{i=1}^{n}",
                r"\left(y_i-\hat{y}_i\right)^2", font_size=50)
        f.next_to(title, DOWN, buff=0.35)
        self.say(
            "Now the formula, one piece at a time. Take each error. Square it. "
            "Add them all up. And divide by how many there are.",
            [Write(f[0]), Write(f[1])],
            [Write(f[2])],
            [Write(f[3])],
            [Write(f[4])],
            frac=0.9,
        )

        calc = tex(r"\text{MSE}=\frac{100+100+100+900}{4}=300", font_size=48)
        calc.to_edge(DOWN, buff=0.35)
        self.say(
            "Add them up and you get twelve hundred. Divide by four. That's an MSE of three hundred.",
            [Write(calc)],
        )

        small = Square(side_length=0.5, fill_color=DATA, fill_opacity=0.7, stroke_color=DATA,
                       stroke_width=3).move_to([-3.2, -0.3, 0])
        big = Square(side_length=2.0, fill_color=ERR, fill_opacity=0.7, stroke_color=ERR,
                     stroke_width=3).move_to([2.6, -0.3, 0])
        lab_s = tex(r"5^2=25", font_size=40).next_to(small, DOWN, buff=1.0)
        lab_b = tex(r"20^2=400", font_size=40).next_to(big, DOWN, buff=0.35)
        lab_s.align_to(lab_b, DOWN)
        self.say(
            "Squaring does two things. Every error becomes positive, and big errors are punished "
            "far more than small ones. Compare an error of five with an error of twenty.",
            [FadeOut(VGroup(squares, sq_labels, calc))],
            [GrowFromCenter(small), FadeIn(lab_s)],
            [GrowFromCenter(big), FadeIn(lab_b)],
            frac=0.9,
        )
        note = txt("4x the error  ->  16x the penalty", WARN, 36, weight=BOLD)
        note.to_edge(DOWN, buff=0.45)
        self.say("Four times the error, sixteen times the penalty.", [Write(note)])

        card1 = info_card("Sensitive to outliers", "one big miss dominates", ERR, 4.6, 1.2)
        card2 = info_card("Squared units", "dollars become dollars²", WARN, 4.6, 1.2)
        cards = VGroup(card1, card2).arrange(RIGHT, buff=0.5).move_to([0, -0.3, 0])
        apps = txt("Used for: house prices, energy use, demand forecasting", SOFT, 26)
        apps.next_to(cards, DOWN, buff=0.6)
        self.say(
            "That's why MSE is popular for house prices, energy use, and demand forecasting, "
            "anywhere big misses are costly. But there are two catches. It's very sensitive to outliers. "
            "And its units are squared. If the target is in dollars, MSE is in squared dollars.",
            [FadeOut(VGroup(small, big, lab_s, lab_b, note)), FadeIn(apps)],
            [FadeIn(card1, shift=UP * 0.3)],
            [FadeIn(card2, shift=UP * 0.3)],
            frac=0.9,
        )

        chrome, lines_g, _ = code_panel("mse = np.mean(errors ** 2)", font_size=34, max_width=9.0)
        VGroup(chrome, lines_g).move_to([0, -0.4, 0])
        self.say(
            "In NumPy, that entire formula is one line.",
            [FadeOut(VGroup(cards, apps)), FadeIn(chrome)],
            [ReplacementTransform(f, lines_g)],
        )

    # ---------------------------------------------------------------- SCENE 4
    def scene4(self):
        title = title_text("Root Mean Squared Error (RMSE)")
        mse_f = tex(r"\text{MSE}=300", font_size=64).move_to([0, 0.8, 0])
        units = txt("300 what?  ($1,000)² ... squared thousand-dollars?", WARN, 30)
        units.next_to(mse_f, DOWN, buff=0.5)
        self.say(
            "MSE is great mathematically, but squared units are awkward. Three hundred what? "
            "Squared thousands of dollars?",
            [Write(title)],
            [Write(mse_f)],
            [FadeIn(units)],
        )

        side = 2.4
        square = Square(side_length=side, fill_color=WARN, fill_opacity=0.6, stroke_color=WARN,
                        stroke_width=4).move_to([-3.8, 0.0, 0])
        area_lab = txt("area = 300", WHITE, 30).move_to(square.get_center())
        brace = Brace(square, DOWN, color=PRED)
        brace_lab = tex(r"\sqrt{300}\approx17.32", color=PRED, font_size=38).next_to(brace, DOWN, buff=0.15)
        self.say(
            "The fix is simple. Take the square root. A square with an area of three hundred "
            "has sides about seventeen point three long.",
            [FadeOut(VGroup(mse_f, units))],
            [FadeIn(square), FadeIn(area_lab)],
            [Create(brace), Write(brace_lab)],
        )

        rmse_f = tex(r"\text{RMSE}=\sqrt{\text{MSE}}=\sqrt{300}\approx17.32", font_size=44)
        fit(rmse_f, max_w=7.4).move_to([2.8, 0.4, 0])
        self.say(
            "That gives us RMSE: root mean squared error. The square root of three hundred "
            "is about seventeen point three two.",
            [Write(rmse_f)],
        )

        self.next_scene()
        title2 = title_text("Root Mean Squared Error (RMSE)")
        y, p = mt.Y_TRUE, mt.Y_PRED
        xs = [1, 2, 3, 4]
        ax = make_axes([0, 5, 1], [0, 300, 50], 6.0, 4.0)
        ax.to_edge(LEFT, buff=0.95).shift(DOWN * 0.5)
        ticks = tick_labels(ax, [1, 2, 3, 4], [0, 100, 200, 300])
        act = points(ax, xs, y, DATA, 0.1)
        prd = points(ax, xs, p, PRED, 0.1)
        r = mt.rmse(y, p)
        bars = VGroup(*[Line(ax.c2p(x, v - r), ax.c2p(x, v + r), color=GOOD, stroke_width=7)
                        for x, v in zip(xs, p)])

        rmse_big = tex(r"\text{RMSE}\approx17.32", color=GOOD, font_size=52)
        unit1 = txt("In $ thousands, MSE = 300,000,000 $²", WARN, 24)
        unit2 = txt("...but RMSE = about $17,320", GOOD, 24)
        warn1 = txt("NOT the average absolute error", ERR, 24)
        warn2 = txt("Same best model as MSE (√ keeps order)", PRED, 24)
        apps = txt("Used for: house prices, electricity demand,\nequipment output, stakeholder reports",
                   SOFT, 22, line_spacing=0.9)
        col = VGroup(rmse_big, unit1, unit2, warn1, warn2, apps).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        fit(col, max_w=6.2, max_h=5.3)
        col.move_to([4.1, -0.3, 0])

        self.say(
            "On the graph, it's a distance. A typical miss of about seventeen point three, "
            "in the same units as the prices themselves.",
            [FadeOut(VGroup(square, area_lab, brace, brace_lab, rmse_f)), Write(title2)],
            [Create(ax), FadeIn(ticks), FadeIn(act), FadeIn(prd)],
            [LaggedStart(*[GrowFromCenter(b) for b in bars], lag_ratio=0.2), Write(col[0])],
        )
        self.say(
            "If those prices are in thousands, MSE is three hundred million squared dollars, "
            "while RMSE is about seventeen thousand three hundred dollars. Much easier to explain.",
            [FadeIn(col[1])],
            [FadeIn(col[2])],
        )
        self.say(
            "Two warnings. RMSE is not the average absolute error, and it doesn't mean every "
            "prediction is off by that amount. And because the square root preserves order, "
            "minimizing RMSE gives the same model as minimizing MSE.",
            [FadeIn(col[3])],
            [FadeIn(col[4])],
            frac=0.9,
        )
        self.say(
            "You'll see RMSE in house-price comparisons, electricity demand forecasts, equipment "
            "output estimates, and reports for non-technical audiences.",
            [FadeIn(col[5])],
        )

    # ---------------------------------------------------------------- SCENE 5
    def scene5(self):
        res = [int(v) for v in mt.RESIDUALS]
        slots = [-3.6, -1.2, 1.2, 3.6]
        base = -0.6
        k = 0.05
        title = title_text("Mean Absolute Error (MAE)")
        baseline = Line([-5.2, base, 0], [5.2, base, 0], color=SOFT, stroke_width=3)

        def bar(r, x, positive_only=False):
            h = abs(r) * k
            up = positive_only or r > 0
            c = base + (h / 2 if up else -h / 2)
            return Rectangle(width=0.9, height=h, fill_color=ERR, fill_opacity=0.8,
                             stroke_color=ERR, stroke_width=2).move_to([x, c, 0])

        bars = VGroup(*[bar(r, x) for r, x in zip(res, slots)])

        def value_label(r, x, text):
            h = abs(r) * k
            up = r > 0
            y = base + (h + 0.35 if up else -h - 0.35)
            return txt(text, WHITE, 28).move_to([x, y, 0])

        signed = VGroup(*[value_label(r, x, f"{r:+d}") for r, x in zip(res, slots)])
        self.say(
            "MAE takes a more direct route. Instead of squaring the errors, just ignore the sign.",
            [Write(title)],
            [Create(baseline), LaggedStart(*[GrowFromCenter(b) for b in bars], lag_ratio=0.2),
             FadeIn(signed)],
        )

        flip_anims = []
        flip_labels = VGroup()
        for i, r in enumerate(res):
            if r < 0:
                flip_anims.append(Transform(bars[i], bar(r, slots[i], positive_only=True)))
                new_lab = txt(str(abs(r)), WHITE, 28).move_to(
                    [slots[i], base + abs(r) * k + 0.35, 0])
                flip_anims.append(ReplacementTransform(signed[i], new_lab))
                flip_labels.add(new_lab)
            else:
                same = txt(str(r), WHITE, 28).move_to(signed[i].get_center())
                flip_anims.append(ReplacementTransform(signed[i], same))
                flip_labels.add(same)
        self.say(
            "Negative residuals flip upward and become plain distances. "
            "Now every error counts the same way: by its size.",
            flip_anims,
        )

        f = tex(r"\text{MAE}=\frac{1}{n}\sum_{i=1}^{n}\left|y_i-\hat{y}_i\right|", font_size=48)
        f.next_to(title, DOWN, buff=0.35)
        calc = tex(r"\text{MAE}=\frac{10+10+10+30}{4}=15", font_size=46).to_edge(DOWN, buff=0.4)
        self.say(
            "MAE is the average of those absolute errors. Ten plus ten plus ten plus thirty is sixty. "
            "Divide by four, and the MAE is fifteen. The typical miss is fifteen thousand dollars.",
            [Write(f)],
            [Write(calc)],
            frac=0.9,
        )

        mse_vals = [v * v for v in res]
        mae_vals = [abs(v) for v in res]
        colors = [DATA, DATA, DATA, ERR]
        bar_mse = stacked_bar(mse_vals, 7.0, 0.7, colors).move_to([0.8, 0.9, 0])
        bar_mae = stacked_bar(mae_vals, 7.0, 0.7, colors).move_to([0.8, -1.3, 0])
        lab_mse = txt("MSE", PRED, 34, weight=BOLD).next_to(bar_mse, LEFT, buff=0.5)
        lab_mae = txt("MAE", PRED, 34, weight=BOLD).next_to(bar_mae, LEFT, buff=0.5)
        share_mse = mse_vals[3] / sum(mse_vals) * 100
        share_mae = mae_vals[3] / sum(mae_vals) * 100
        ann_mse = txt(f"the 30-error supplies {share_mse:.0f}% of the total", ERR, 26).next_to(bar_mse, DOWN, buff=0.25)
        ann_mae = txt(f"the 30-error supplies {share_mae:.0f}% of the total", ERR, 26).next_to(bar_mae, DOWN, buff=0.25)
        self.say(
            "Now put MSE and MAE side by side on the same four errors. In MSE, the big miss supplies "
            "seventy-five percent of the total. In MAE, only fifty percent. MAE is calmer, "
            "but the outlier still pulls hard.",
            [FadeOut(VGroup(bars, baseline, flip_labels, f, calc))],
            [FadeIn(lab_mse), FadeIn(bar_mse), FadeIn(ann_mse)],
            [FadeIn(lab_mae), FadeIn(bar_mae), FadeIn(ann_mae)],
            frac=0.9,
        )
        apps = txt("MAE shines when each unit of error costs about the same:\n"
                   "delivery times, demand forecasts, house-price estimates.",
                   SOFT, 26, line_spacing=0.9)
        apps.to_edge(DOWN, buff=0.5)
        self.say(
            "MAE works well when every unit of error costs about the same, like delivery times, "
            "demand forecasts, or house-price estimates. It's less sensitive to outliers than MSE, "
            "but it is not immune.",
            [FadeIn(apps)],
        )


def RoundedRectangle_card(color, width=5.8, height=1.9):
    from manim import RoundedRectangle
    return RoundedRectangle(corner_radius=0.18, width=width, height=height,
                            stroke_color=color, stroke_width=3,
                            fill_color=PANEL, fill_opacity=1)