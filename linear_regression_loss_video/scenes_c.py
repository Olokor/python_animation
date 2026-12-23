"""Scenes 7-10: NumPy walkthrough, comparison dashboard, accuracy myth, outro."""
import numpy as np
from manim import (
    Arrow, Circle, Create, Cross, DOWN, FadeIn, FadeOut, GrowFromCenter, LEFT,
    LaggedStart, Line, ORIGIN, RIGHT, Rectangle, ReplacementTransform,
    RoundedRectangle, SurroundingRectangle, Transform, UP, VGroup, WHITE, Write,
    BOLD, GREY_B, Dot,
)
from helpers import (
    DATA, ERR, GOOD, PANEL, PRED, SOFT, WARN,
    code_panel, fit, output_panel, tex, title_text, txt,
)
import metrics as mt
import snippets as sn


class ScenesC:
    # ---------------------------------------------------------------- SCENE 7
    def _code_chunk(self, code, steps, title_str=None):
        """Reveal `code` in an editor panel, step by step.

        steps: list of dicts with keys
            lines   (a, b)  half-open line range to reveal and highlight
            say     narration for this step
            caption LaTeX shown on the right (optional)
            out     (a, b)  range of real output lines to reveal (optional)
        The output text comes from actually executing the code.
        """
        out_lines = sn.run_snippet(code, self.ns)
        chrome, lines_g, mobs = code_panel(code, font_size=20, max_width=7.8)
        VGroup(chrome, lines_g).move_to([-2.6, -0.45, 0])

        panel, out_mobs = output_panel(out_lines or [" "], font_size=22, width=4.7)
        out_group = VGroup(panel, *out_mobs)
        out_group.move_to([4.6, -1.5, 0])

        title_anims = [Write(title_text(title_str))] if title_str else []
        first = True
        highlight = None
        caption = None
        for st in steps:
            a, b = st["lines"]
            sel = [m for m in mobs[a:b] if m.width > 0.06]
            new_hl = SurroundingRectangle(VGroup(*sel), color=PRED, buff=0.07, stroke_width=3)
            anims_1 = []
            if first:
                anims_1.extend(title_anims)
                anims_1.append(FadeIn(chrome))
                first = False
            anims_1.append(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in sel], lag_ratio=0.3))
            anims_1.append(Create(new_hl) if highlight is None else Transform(highlight, new_hl))
            steps_play = [anims_1]
            if highlight is None:
                highlight = new_hl
            if st.get("caption"):
                new_cap = tex(st["caption"], font_size=36)
                fit(new_cap, max_w=4.8).move_to([4.6, 1.5, 0])
                if caption is None:
                    steps_play.append([FadeIn(new_cap, shift=LEFT * 0.3)])
                else:
                    steps_play.append([ReplacementTransform(caption, new_cap)])
                caption = new_cap
            if st.get("out"):
                oa, ob = st["out"]
                if oa == 0:
                    steps_play.append([FadeIn(panel)])
                steps_play.append([FadeIn(m, shift=UP * 0.15) for m in out_mobs[oa:ob]])
            self.say(st["say"], *steps_play, frac=0.9)
        # leave the panel for the next chunk to fade out
        return VGroup(chrome, lines_g, highlight, panel, *out_mobs, *( [caption] if caption else []))

    def scene7(self):
        self.ns = {}
        self.next_scene()
        group = self._code_chunk(sn.CHUNK_BASIC, [
            dict(lines=(0, 4), say="Time to build these in NumPy. We import NumPy, then store the actual "
                 "prices and the predictions as two arrays."),
            dict(lines=(5, 6), caption=r"e_i=y_i-\hat{y}_i",
                 say="Subtracting one array from the other gives every residual at once."),
            dict(lines=(7, 9), caption=r"\text{MSE}=\frac{1}{n}\sum e_i^2,\;\;\text{RMSE}=\sqrt{\text{MSE}}",
                 say="Square them and take the mean for MSE. Then take the square root for RMSE."),
            dict(lines=(9, 10), caption=r"\text{MAE}=\frac{1}{n}\sum |e_i|",
                 say="Take absolute values and the mean, and you have MAE."),
            dict(lines=(11, 15), out=(0, 4),
                 say="Run it, and there are our numbers: MSE of three hundred, RMSE of about seventeen "
                 "point three two, and MAE of fifteen."),
        ], title_str="Build the Loss Functions in NumPy")

        self.say("Now let's code the other losses, starting with Huber and log-cosh.", [FadeOut(group)], frac=0.5)

        group = self._code_chunk(sn.CHUNK_HUBER_LOGCOSH, [
            dict(lines=(0, 3), caption=r"L_\delta(r)",
                 say="Huber uses np.where to pick the quadratic or the linear branch for each residual."),
            dict(lines=(4, 7), caption=r"\log(\cosh r)",
                 say="Log-cosh uses a stable rewrite, so even enormous residuals can't overflow."),
            dict(lines=(8, 10), out=(0, 2),
                 say="Huber gives twelve and a half, fifty, and two fifty. Log-cosh gives point one two "
                 "and nine point three."),
        ])
        self.say("Next, quantile loss and the epsilon-insensitive loss.", [FadeOut(group)], frac=0.5)

        group = self._code_chunk(sn.CHUNK_QUANTILE_EPS, [
            dict(lines=(0, 3), caption=r"L_\tau",
                 say="Quantile loss takes the larger of two lines, one for each side of the error."),
            dict(lines=(4, 6), caption=r"\max(0,|r|-\varepsilon)",
                 say="The epsilon-insensitive loss is just a clipped absolute value."),
            dict(lines=(7, 9), out=(0, 2),
                 say="Underpredicting by ten costs nine, overpredicting costs one. And only the residual "
                 "of twelve pays anything in the epsilon band, a loss of seven."),
        ])
        self.say("And finally, MAPE and MSLE.", [FadeOut(group)], frac=0.5)

        group = self._code_chunk(sn.CHUNK_MAPE_MSLE, [
            dict(lines=(0, 5), caption=r"\text{MAPE}",
                 say="MAPE checks for zero actual values first, and refuses to divide by zero."),
            dict(lines=(6, 11), caption=r"\text{MSLE}",
                 say="MSLE validates its input domain, then compares log-transformed values."),
            dict(lines=(12, 14), out=(0, 2),
                 say="MAPE comes out at ten percent, and MSLE at about point zero zero nine nine five."),
        ])
        self.last_code_group = group

    # ---------------------------------------------------------------- SCENE 8
    def scene8(self):
        self.next_scene()
        header = ["Metric", "Measures", "Outliers", "Use when"]
        rows = [
            ["MSE", "mean squared error", "very sensitive", "big misses cost a lot"],
            ["RMSE", "typical error, same units", "very sensitive", "reporting error size"],
            ["MAE", "mean absolute error", "moderate", "all errors cost alike"],
            ["Huber", "squared, then linear", "reduced", "data with outliers"],
            ["Log-cosh", "smooth, ~ Huber-like", "reduced", "smooth neural nets"],
            ["Quantile", "tilted absolute error", "depends on tau", "percentile forecasts"],
            ["MAPE", "percentage error", "small y inflates", "business % reports"],
            ["MSLE", "squared log difference", "dampened", "wide positive ranges"],
            ["Epsilon-ins.", "error beyond a band", "low", "SVR, tolerances"],
            ["MASE", "error vs naive baseline", "moderate", "compare time series"],
        ]
        outlier_color = {"very sensitive": ERR, "moderate": WARN, "reduced": GOOD,
                         "dampened": GOOD, "low": GOOD, "depends on tau": WARN,
                         "small y inflates": ERR}
        cells = []
        for c, h in enumerate(header):
            cells.append(txt(h, PRED, 24, weight=BOLD))
        for r in rows:
            cells.append(txt(r[0], DATA, 22, weight=BOLD))
            cells.append(txt(r[1], WHITE, 22))
            cells.append(txt(r[2], outlier_color[r[2]], 22))
            cells.append(txt(r[3], WHITE, 22))
        grid = VGroup(*cells).arrange_in_grid(rows=len(rows) + 1, cols=4, buff=(0.6, 0.24),
                                              col_alignments="llll")
        fit(grid, max_w=13.0, max_h=5.6)
        grid.move_to([0, -0.35, 0])
        row_groups = [VGroup(*grid[i * 4:(i + 1) * 4]) for i in range(len(rows) + 1)]
        rule = Line(grid.get_corner(UP + LEFT) + DOWN * (row_groups[0].height + 0.1),
                    grid.get_corner(UP + RIGHT) + DOWN * (row_groups[0].height + 0.1),
                    color=GREY_B, stroke_width=2)
        title = title_text("Compare the Metrics")
        self.say(
            "Let's put them all side by side: what each one measures, how it reacts to outliers, "
            "and when to use it.",
            [Write(title)],
            [FadeIn(row_groups[0]), Create(rule)],
            [LaggedStart(*[FadeIn(g, shift=RIGHT * 0.3) for g in row_groups[1:]], lag_ratio=0.35)],
            frac=0.9,
        )
        self.say(
            "Notice the pattern. The squared losses are sensitive to outliers. Absolute and "
            "hybrid losses are calmer. And MAPE, MSLE, and MASE exist for percentages, relative "
            "differences, and forecasting.",
            [*[Indicate_row(g) for g in row_groups[1:3]]],
            [*[Indicate_row(g) for g in row_groups[4:5]]],
            frac=0.8,
        )

        self.next_scene()
        res = [int(abs(v)) for v in mt.RESIDUALS]
        pen = {
            "MSE": [v * v for v in res],
            "MAE": [float(v) for v in res],
            "Huber": [float(mt.huber(v, 10.0)) for v in res],
        }
        title2 = title_text("Same Errors, Different Penalties")
        slots = [-2.6, -1.3, 0.0, 1.3]
        row_y = {"MSE": 1.6, "MAE": -0.2, "Huber": -2.0}
        shown = VGroup()
        means = VGroup()
        shares = VGroup()
        for name, vals in pen.items():
            y0 = row_y[name]
            mx = max(vals)
            lab = txt(name, PRED, 30, weight=BOLD).move_to([-5.2, y0 - 0.1, 0])
            rects = VGroup()
            for v, x in zip(vals, slots):
                h = max(0.08, 1.2 * v / mx)
                color = ERR if v == mx else DATA
                rects.add(Rectangle(width=0.9, height=h, fill_color=color, fill_opacity=0.85,
                                    stroke_color=color).move_to([x, y0 - 0.45 + h / 2, 0]))
            nums = VGroup(*[txt(f"{v:g}", WHITE, 20).next_to(r, DOWN, buff=0.06)
                            for v, r in zip(vals, rects)])
            mean = txt(f"mean = {np.mean(vals):g}", GOOD, 28).move_to([4.0, y0 - 0.1, 0])
            share = txt(f"outlier share {vals[3] / sum(vals) * 100:.1f}%", ERR, 22)
            share.next_to(mean, DOWN, buff=0.12)
            shown.add(lab, rects, nums)
            means.add(mean)
            shares.add(share)
        self.say(
            "Here's one dataset, our four errors, run through three losses. Squared error turns the "
            "thirty into nine hundred. Absolute error keeps it at thirty. Huber with delta ten lands in "
            "between, at two fifty. Same errors, three different stories.",
            [Write(title2)],
            [LaggedStart(*[FadeIn(g) for g in shown], lag_ratio=0.15)],
            [FadeIn(means), FadeIn(shares)],
            frac=0.9,
        )
        warn = txt("Only compare metric values when you know the metric, units,\n"
                   "target transformation, and evaluation dataset.", SOFT, 24, line_spacing=0.9)
        warn.to_edge(DOWN, buff=0.25)
        self.say(
            "One warning. Metric values are only comparable when you know which metric, which units, "
            "which target transformation, and which dataset produced them.",
            [FadeIn(warn)],
        )

    # ---------------------------------------------------------------- SCENE 9
    def scene9(self):
        self.next_scene()
        actual, a, b = 200.0, 198.0, 150.0
        title = title_text("What About Accuracy?")
        k = 0.02
        base_y = -2.0
        xs = [-4.8, -3.2, -1.6]
        names = [("Actual", actual, DATA), ("A", a, PRED), ("B", b, PRED)]
        bars = VGroup()
        for (n, v, c), x in zip(names, xs):
            r = Rectangle(width=1.0, height=v * k, fill_color=c, fill_opacity=0.85,
                          stroke_color=c).move_to([x, base_y + v * k / 2, 0])
            t = txt(f"${v * 1000:,.0f}", WHITE, 22).next_to(r, UP, buff=0.1)
            lab = txt(n, c, 26, weight=BOLD).next_to(r, DOWN, buff=0.15)
            bars.add(VGroup(r, t, lab))
        base = Line([-6.0, base_y, 0], [-0.7, base_y, 0], color=GREY_B, stroke_width=3)
        q = txt("Accuracy = ?", WHITE, 52, weight=BOLD).move_to([3.4, 1.9, 0])
        self.say(
            "In classification, accuracy is simple: the percentage of correct answers. Regression is "
            "different. The house sold for two hundred thousand. Prediction A says a hundred ninety-eight "
            "thousand. Prediction B says a hundred fifty thousand. Which one is, say, eighty percent accurate?",
            [Write(title)],
            [Create(base), LaggedStart(*[FadeIn(g, shift=UP * 0.2) for g in bars], lag_ratio=0.4)],
            [Write(q)],
            frac=0.9,
        )

        err_a, err_b = abs(actual - a), abs(actual - b)
        lines = VGroup(
            txt(f"A: off by ${err_a * 1000:,.0f}  ({err_a / actual * 100:.0f}%)", GOOD, 28),
            txt(f"B: off by ${err_b * 1000:,.0f}  ({err_b / actual * 100:.0f}%)", ERR, 28),
            txt("within 5%?   A: yes   B: no", WHITE, 28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.4, 0.3, 0])
        cross = Cross(q, stroke_color=ERR, stroke_width=6)
        self.say(
            "The question doesn't make sense. Regression has no single built-in accuracy. Instead we "
            "report an error like MAE or RMSE, or a tolerance we define ourselves, like within five percent.",
            [Create(cross)],
            [LaggedStart(*[FadeIn(l, shift=LEFT * 0.3) for l in lines], lag_ratio=0.5)],
            frac=0.9,
        )

        r2 = tex(r"R^2=1-\frac{\sum (y_i-\hat{y}_i)^2}{\sum (y_i-\bar{y})^2}", font_size=40)
        r2.move_to([3.4, -1.7, 0])
        r2_note = txt("compares to always guessing the mean - not '% correct'", SOFT, 22)
        r2_note.next_to(r2, DOWN, buff=0.2)
        fit(r2_note, max_w=6.6)
        self.say(
            "You might also hear about R-squared. It compares your model to a baseline that always "
            "guesses the average. It is a goodness-of-fit score. It is not the percentage of predictions "
            "that are correct.",
            [FadeIn(r2), FadeIn(r2_note)],
            frac=0.9,
        )

        self.next_scene()
        title2 = title_text("Three Different Things")
        cards = []
        for head, body, color in [("Regression line", "the model's predictions", PRED),
                                  ("Residuals", "the gap for each point", ERR),
                                  ("Metrics", "one summary number of the gaps", GOOD)]:
            box = RoundedRectangle(corner_radius=0.18, width=3.9, height=1.9, stroke_color=color,
                                   stroke_width=3, fill_color=PANEL, fill_opacity=1)
            h = txt(head, color, 32, weight=BOLD)
            t = txt(body, WHITE, 22)
            fit(t, max_w=3.5)
            VGroup(h, t).arrange(DOWN, buff=0.2).move_to(box.get_center())
            cards.append(VGroup(box, h, t))
        row = VGroup(*cards).arrange(RIGHT, buff=0.9).move_to([0, 0.2, 0])
        arrows = VGroup(*[Arrow(cards[i].get_right(), cards[i + 1].get_left(), buff=0.1, color=WHITE)
                          for i in range(2)])
        self.say(
            "So keep three things apart. The regression line makes predictions. Residuals are the gaps. "
            "And metrics boil those gaps down to a number.",
            [Write(title2)],
            [LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.5), Create(arrows)],
            frac=0.9,
        )

    # --------------------------------------------------------------- SCENE 10
    def scene10(self):
        self.next_scene()
        title = title_text("Quick Recap")
        items = [
            ("MSE", "punishes large errors hard", ERR),
            ("RMSE", "error scale in original units", WARN),
            ("MAE", "straightforward average miss", DATA),
            ("Huber", "squared up close, linear far away", GOOD),
            ("Quantile", "predicts percentiles", PRED),
            ("MAPE", "percentage errors, with limits", WARN),
            ("MSLE", "compares log-transformed values", DATA),
            ("Epsilon-insensitive", "ignores errors inside a band", GOOD),
            ("MASE", "forecast error vs a naive baseline", PRED),
        ]
        rows = VGroup(*[
            VGroup(txt(n, c, 28, weight=BOLD), txt(d, WHITE, 26)).arrange(RIGHT, buff=0.35)
            for n, d, c in items
        ])
        # align description column
        name_w = max(r[0].width for r in rows)
        for r in rows:
            r[1].next_to(r[0], RIGHT, buff=0.35)
            r[1].shift(RIGHT * (name_w - r[0].width))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        fit(rows, max_w=12.5, max_h=5.4)
        rows.move_to([0, -0.4, 0])
        self.say(
            "Quick recap. MSE punishes large errors hard. RMSE puts the error back in original units. "
            "MAE is the straightforward average miss. Huber blends squared and absolute. Quantile loss "
            "predicts percentiles. MAPE gives percentages, with real limits. MSLE compares log values. "
            "Epsilon-insensitive ignores errors inside a band. And MASE measures forecasts against a "
            "naive baseline.",
            [Write(title)],
            [LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.7)],
            frac=0.95,
        )

        self.next_scene()
        msg = txt("The best loss function is not necessarily\nthe one with the smallest number.",
                  WHITE, 46, line_spacing=0.95)
        msg2 = txt("It is the one that matches the mistakes\nyou care about in the real world.",
                   PRED, 46, line_spacing=0.95, weight=BOLD)
        VGroup(msg, msg2).arrange(DOWN, buff=0.7).move_to(ORIGIN)
        self.say(
            "Here's the big idea. The best loss function is not necessarily the one with the smallest "
            "number. It is the one that matches the mistakes you care about in the real world.",
            [Write(msg)],
            [Write(msg2)],
            frac=0.9,
        )

        self.next_scene()
        button = RoundedRectangle(corner_radius=0.3, width=4.6, height=1.2, fill_color=ERR,
                                  fill_opacity=1, stroke_width=0)
        btn_txt = txt("SUBSCRIBE", WHITE, 44, weight=BOLD).move_to(button.get_center())
        btn = VGroup(button, btn_txt).move_to([0, 1.0, 0])
        ask = txt("Comment the next machine-learning\nconcept you want explained!", WHITE, 40,
                  line_spacing=0.95).move_to([0, -1.5, 0])
        self.say(
            "If this helped, subscribe, and tell me in the comments which machine-learning concept "
            "you want explained next. See you in the next one.",
            [GrowFromCenter(btn)],
            [Write(ask)],
            frac=0.85,
        )
        self.play(FadeOut(VGroup(btn, ask)), run_time=1.0)


def Indicate_row(group):
    from manim import Indicate
    return Indicate(group, color=PRED, scale_factor=1.04)
