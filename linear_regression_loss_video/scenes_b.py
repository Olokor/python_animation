"""Scene 6: seven additional losses/metrics (Huber, log-cosh, quantile, MAPE,
MSLE, epsilon-insensitive, MASE). Every number comes from metrics.py."""
import numpy as np
from manim import (
    DOWN, FadeIn, FadeOut, GrowFromCenter, LEFT, Line, NumberLine, RIGHT,
    Create, UP, UL, UR, VGroup, Write, Dot, Polygon, Rectangle, GREY_B,
    LaggedStart, Indicate, WHITE,
)
from helpers import (
    DATA, ERR, GOOD, PRED, SOFT, WARN,
    axis_labels, bottom_notes, fit, make_axes, plot_fn, points,
    residual_segments, tex, tick_labels, title_text, txt,
)
import metrics as mt

AX_CENTER = [3.7, 0.5, 0]


class ScenesB:
    # ------------------------------------------------------------- helpers
    def _curve_axes(self, x_range, y_range, xt, yt, xl, yl):
        ax = make_axes(x_range, y_range, 6.0, 3.3).move_to(AX_CENTER)
        ticks = tick_labels(ax, xt, yt)
        labels = axis_labels(ax, xl, yl, 22)
        return ax, ticks, labels

    def _formula(self, latex, font_size=38, max_w=5.9):
        f = tex(latex, font_size=font_size)
        fit(f, max_w=max_w)
        return f.move_to([-3.6, 1.6, 0])

    def _example(self, lines, colors=None, y=-0.3, max_w=5.9):
        colors = colors or [WHITE] * len(lines)
        g = VGroup(*[txt(l, c, 26) for l, c in zip(lines, colors)])
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        fit(g, max_w=max_w)
        return g.move_to([-3.6, y, 0])

    # --------------------------------------------------------------- scene
    def scene6(self):
        title = title_text("Other Important Loss Functions")
        self.say(
            "MSE, RMSE and MAE are the classics. But a handful of other losses solve real problems. "
            "Let's tour seven of them, quickly.",
            [Write(title)],
        )
        self._huber()
        self._log_cosh()
        self._quantile()
        self._mape()
        self._msle()
        self._epsilon()
        self._mase()

    # ------------------------------------------------------------- A Huber
    def _huber(self):
        self.next_scene()
        delta = 10.0
        title = title_text("A. Huber Loss", 40)
        f = self._formula(
            r"L_\delta(r)=\begin{cases}\frac{1}{2}r^2 & |r|\le\delta\\"
            r"\delta\left(|r|-\frac{1}{2}\delta\right) & |r|>\delta\end{cases}", 36)
        self.say(
            "Huber loss is a hybrid. Small errors get squared, smooth and gentle. "
            "Big errors switch to a straight line, so outliers can't take over.",
            [Write(title)],
            [Write(f)],
        )

        ax, ticks, labels = self._curve_axes(
            [-40, 40, 20], [0, 500, 100], [-40, -20, 0, 20, 40], [0, 100, 200, 300, 400, 500],
            "residual r", "penalty")
        half = plot_fn(ax, lambda r: 0.5 * r * r, [-31, 31], SOFT, 3)
        hub = plot_fn(ax, lambda r: float(mt.huber(r, delta)), [-40, 40], PRED, 6)
        half_lab = txt("half-squared", SOFT, 20).move_to(ax.c2p(-27, 430))
        hub_lab = txt("Huber", PRED, 22).move_to(ax.c2p(33, 330))
        rs = [5, 10, 30]
        vals = [float(mt.huber(r, delta)) for r in rs]
        cols = [DATA, GOOD, ERR]
        dots = VGroup(*[Dot(ax.c2p(r, v), color=c, radius=0.1) for r, v, c in zip(rs, vals, cols)])
        ex = self._example(
            [f"delta = {delta:g}"] + [f"r = {r}  ->  loss {v:g}" for r, v in zip(rs, vals)]
            + [f"(half-squared at 30 would be {0.5 * 30 * 30:g})"],
            [WHITE] + cols + [SOFT], y=-0.35)
        self.say(
            "With delta equal to ten, a residual of five costs twelve and a half. Ten costs fifty. "
            "Thirty costs only two fifty, where half-squared error would charge four fifty.",
            [Create(ax), FadeIn(ticks), FadeIn(labels)],
            [Create(half), FadeIn(half_lab)],
            [Create(hub), FadeIn(hub_lab)],
            [LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.5), FadeIn(ex)],
            frac=0.9,
        )
        notes = bottom_notes("smooth near zero, tames outliers", "you must choose delta",
                             "outlier-prone data: expensive houses, sensor spikes")
        self.say(
            "Reach for it when data has surprises: a few very expensive houses, or sensor spikes.",
            [FadeIn(notes)],
        )

    # ---------------------------------------------------------- B log-cosh
    def _log_cosh(self):
        self.next_scene()
        title = title_text("B. Log-Cosh Loss", 40)
        f = self._formula(r"L(r)=\log\left(\cosh(r)\right)", 44)
        ax, ticks, labels = self._curve_axes(
            [-4, 4, 2], [0, 8, 2], [-4, -2, 0, 2, 4], [0, 2, 4, 6, 8], "residual r", "penalty")
        half = plot_fn(ax, lambda r: 0.5 * r * r, [-4, 4], SOFT, 3)
        lc = plot_fn(ax, lambda r: float(mt.log_cosh(r)), [-4, 4], PRED, 6)
        half_lab = txt("half-squared", SOFT, 20).move_to(ax.c2p(-3.0, 7.2))
        lc_lab = txt("log-cosh", PRED, 22).move_to(ax.c2p(3.0, 2.0))
        small, large = 0.5, 10.0
        ex = self._example([
            f"r = {small}:  log-cosh = {float(mt.log_cosh(small)):.3f}",
            f"            half-squared = {0.5 * small ** 2:.3f}",
            f"r = {large:g}:  log-cosh = {float(mt.log_cosh(large)):.3f}",
            f"            squared = {large ** 2:g}",
        ], [GOOD, SOFT, ERR, SOFT], y=-0.35)
        self.say(
            "Log-cosh is the log of the hyperbolic cosine. Smooth everywhere. Small residuals behave "
            "like half the squared error, large ones like the absolute error.",
            [Write(title)],
            [Write(f)],
            [Create(ax), FadeIn(ticks), FadeIn(labels), Create(half), Create(lc),
             FadeIn(half_lab), FadeIn(lc_lab)],
            frac=0.9,
        )
        notes = bottom_notes("smooth everywhere, gentle on outliers",
                             "less familiar to non-technical readers",
                             "neural-network regression needing a smooth loss")
        self.say(
            "A residual of half gives about point one two. A residual of ten gives about nine point three, "
            "while squared error says one hundred. We compute it stably, so huge residuals never overflow. "
            "Popular in neural-network regression.",
            [FadeIn(ex)],
            [FadeIn(notes)],
            frac=0.9,
        )

    # ------------------------------------------------------- C quantile
    def _quantile(self):
        self.next_scene()
        tau = 0.9
        title = title_text("C. Quantile (Pinball) Loss", 40)
        f = self._formula(
            r"L_\tau=\begin{cases}\tau\,(y-\hat{y}) & y\ge\hat{y}\\"
            r"(1-\tau)\,(\hat{y}-y) & y<\hat{y}\end{cases}", 36)
        ax, ticks, labels = self._curve_axes(
            [-20, 20, 10], [0, 20, 5], [-20, -10, 0, 10, 20], [0, 5, 10, 15, 20],
            "residual r = y - y_hat", "penalty")
        curve = plot_fn(ax, lambda r: float(mt.quantile(r, 0.0, tau)), [-20, 20], PRED, 6)
        under = float(mt.quantile(110.0, 100.0, tau))
        over = float(mt.quantile(90.0, 100.0, tau))
        d_under = Dot(ax.c2p(10, under), color=ERR, radius=0.11)
        d_over = Dot(ax.c2p(-10, over), color=GOOD, radius=0.11)
        l_under = txt(f"{under:g}", ERR, 26).next_to(d_under, UL, buff=0.1)
        l_over = txt(f"{over:g}", GOOD, 26).next_to(d_over, UP, buff=0.12)
        ex = self._example([
            f"tau = {tau}",
            f"underpredict by 10  ->  {under:g}",
            f"overpredict by 10   ->  {over:g}",
        ], [WHITE, ERR, GOOD], y=-0.2)
        self.say(
            "Sometimes you don't want the average. A delivery company wants a time that's met nine times "
            "out of ten. Quantile loss, or pinball loss, penalizes mistakes unevenly.",
            [Write(title)],
            [Write(f)],
            frac=0.85,
        )
        notes = bottom_notes("predicts percentiles, not just averages",
                             "one model per quantile",
                             "delivery times, inventory, demand, risk-aware forecasts")
        self.say(
            "With tau at point nine, underpredicting by ten costs nine. Overpredicting by ten costs just one. "
            "So the model learns to lean high. Great for delivery times, inventory, and demand forecasts.",
            [Create(ax), FadeIn(ticks), FadeIn(labels), Create(curve)],
            [GrowFromCenter(d_under), FadeIn(l_under), GrowFromCenter(d_over), FadeIn(l_over), FadeIn(ex)],
            [FadeIn(notes)],
            frac=0.9,
        )

    # ---------------------------------------------------------- D MAPE
    def _mape(self):
        self.next_scene()
        y = [100.0, 200.0]
        p = [90.0, 220.0]
        title = title_text("D. MAPE", 40)
        f = self._formula(
            r"\text{MAPE}=\frac{100}{n}\sum_{i=1}^{n}\left|\frac{y_i-\hat{y}_i}{y_i}\right|", 40)
        base_y = -1.0
        k = 0.014
        groups = VGroup()
        pct_labels = VGroup()
        for cx, a, b in [(2.3, y[0], p[0]), (5.2, y[1], p[1])]:
            ra = Rectangle(width=0.75, height=a * k, fill_color=DATA, fill_opacity=0.85,
                           stroke_color=DATA).move_to([cx - 0.45, base_y + a * k / 2, 0])
            rb = Rectangle(width=0.75, height=b * k, fill_color=PRED, fill_opacity=0.85,
                           stroke_color=PRED).move_to([cx + 0.45, base_y + b * k / 2, 0])
            la = txt(f"{a:g}", DATA, 22).next_to(ra, DOWN, buff=0.12)
            lb = txt(f"{b:g}", PRED, 22).next_to(rb, DOWN, buff=0.12)
            pct = abs((a - b) / a) * 100
            lp = txt(f"{pct:g}% off", GOOD, 26).next_to(
                [cx, base_y + max(a, b) * k, 0], UP, buff=0.2)
            groups.add(ra, rb, la, lb)
            pct_labels.add(lp)
        base = Line([1.0, base_y, 0], [6.4, base_y, 0], color=GREY_B, stroke_width=3)
        val = mt.mape(y, p)
        ex = self._example([
            "|100-90| / 100 = 10%",
            "|200-220| / 200 = 10%",
            f"MAPE = {val:g}%",
        ], [WHITE, WHITE, GOOD], y=-0.1)
        self.say(
            "MAPE measures percentage error. Ninety against a hundred is off by ten percent. "
            "Two twenty against two hundred is also off by ten percent. So MAPE is ten percent. "
            "Business teams love that.",
            [Write(title)],
            [Write(f)],
            [Create(base), FadeIn(groups)],
            [FadeIn(pct_labels), FadeIn(ex)],
            frac=0.9,
        )
        warn = txt("actual = 0  ->  division by zero!", ERR, 28, weight="BOLD")
        warn.move_to([-3.6, -1.7, 0])
        notes = bottom_notes("easy to explain: 'off by 10%'",
                             "undefined at 0, unstable near 0, odd for negative targets",
                             "sales and demand forecasts with comfortably positive values")
        self.say(
            "But be careful. If an actual value is zero, MAPE is undefined. Near zero it explodes. "
            "And it behaves badly with negative targets.",
            [FadeIn(warn)],
            [FadeIn(notes)],
        )

    # ---------------------------------------------------------- E MSLE
    def _msle(self):
        self.next_scene()
        y = [100.0, 200.0]
        p = [110.0, 180.0]
        title = title_text("E. MSLE", 40)
        f = self._formula(
            r"\text{MSLE}=\frac{1}{n}\sum_{i=1}^{n}\left(\ln(1+y_i)-\ln(1+\hat{y}_i)\right)^2", 36)
        top = NumberLine(x_range=[0, 220, 50], length=5.8, include_numbers=False,
                         include_tip=False, color=GREY_B).move_to([3.7, 1.5, 0])
        bot = NumberLine(x_range=[4.5, 5.4, 0.1], length=5.8, include_numbers=False,
                         include_tip=False, color=GREY_B).move_to([3.7, -0.5, 0])
        top_lab = txt("original scale", SOFT, 22).next_to(top, UP, buff=0.25)
        bot_lab = txt("log scale:  ln(1 + value)", SOFT, 22).next_to(bot, DOWN, buff=0.3)
        vals = [(y[0], DATA), (p[0], PRED), (y[1], DATA), (p[1], PRED)]
        d_top = VGroup(*[Dot(top.n2p(v), color=c, radius=0.1) for v, c in vals])
        d_bot = VGroup(*[Dot(bot.n2p(float(np.log1p(v))), color=c, radius=0.1) for v, c in vals])
        links = VGroup(*[Line(a.get_center(), b.get_center(), color=SOFT, stroke_width=2)
                         for a, b in zip(d_top, d_bot)])
        ly = np.log1p(y)
        lp = np.log1p(p)
        ex = self._example([
            f"ln(101) = {ly[0]:.3f}   ln(111) = {lp[0]:.3f}",
            f"ln(201) = {ly[1]:.3f}   ln(181) = {lp[1]:.3f}",
            f"MSLE = {mt.msle(y, p):.5f}",
        ], [WHITE, WHITE, GOOD], y=-0.3, max_w=5.9)
        self.say(
            "MSLE first moves values onto a log scale. There, a gap of ten at a hundred, and a gap of "
            "twenty at two hundred, look similar, because MSLE cares about relative differences.",
            [Write(title)],
            [Write(f)],
            [Create(top), Create(bot), FadeIn(top_lab), FadeIn(bot_lab)],
            [FadeIn(d_top)],
            [Create(links), FadeIn(d_bot)],
            frac=0.9,
        )
        notes = bottom_notes("treats relative differences evenly",
                             "needs values >= -1; keep them non-negative in practice",
                             "sales and demand spanning wide ranges")
        self.say(
            "Here it comes to about point zero zero nine nine five. Values must be at least minus one, "
            "and in practice we keep them non-negative. Think sales and demand, where quantities span "
            "wide ranges.",
            [FadeIn(ex)],
            [FadeIn(notes)],
            frac=0.9,
        )

    # ------------------------------------------------------ F epsilon
    def _epsilon(self):
        self.next_scene()
        eps = 5.0
        title = title_text("F. Epsilon-Insensitive Loss", 40)
        f = self._formula(r"L_\varepsilon(r)=\max\left(0,\;|r|-\varepsilon\right)", 44)

        ax1 = make_axes([0, 10, 2], [0, 50, 10], 6.0, 3.3).move_to(AX_CENTER)
        t1 = tick_labels(ax1, [0, 2, 4, 6, 8, 10], [0, 10, 20, 30, 40, 50])

        def line_f(x):
            return 3.0 * x + 5.0

        line = Line(ax1.c2p(0, line_f(0)), ax1.c2p(10, line_f(10)), color=PRED, stroke_width=6)
        band = Polygon(ax1.c2p(0, line_f(0) + eps), ax1.c2p(10, line_f(10) + eps),
                       ax1.c2p(10, line_f(10) - eps), ax1.c2p(0, line_f(0) - eps),
                       fill_color=GOOD, fill_opacity=0.22, stroke_width=0)
        band_lab = txt("tolerance band (+/- epsilon)", GOOD, 20).next_to(ax1.c2p(0, 46), RIGHT, buff=0.1)
        samples = [(2, 3.0), (5, -4.0), (8, 12.0)]
        sdots = VGroup()
        slabs = VGroup()
        for x, r in samples:
            inside = abs(r) <= eps
            d = Dot(ax1.c2p(x, line_f(x) + r), color=(GOOD if inside else ERR), radius=0.11)
            loss = float(mt.epsilon_insensitive(r, eps))
            tag = txt(f"{r:+g}: loss {loss:g}", GOOD if inside else ERR, 20)
            tag.next_to(d, LEFT if x == 8 else RIGHT, buff=0.12)
            sdots.add(d)
            slabs.add(tag)
        self.say(
            "Epsilon-insensitive loss powers support vector regression. Draw a tolerance band "
            "around the prediction. Inside the band, the loss is exactly zero.",
            [Write(title)],
            [Write(f)],
            [Create(ax1), FadeIn(t1), Create(line), FadeIn(band), FadeIn(band_lab)],
            frac=0.9,
        )

        ax2, t2, l2 = self._curve_axes([-15, 15, 5], [0, 12, 2], [-15, -10, -5, 0, 5, 10, 15],
                                       [0, 4, 8, 12], "residual r", "penalty")
        curve = plot_fn(ax2, lambda r: float(mt.epsilon_insensitive(r, eps)), [-15, 15], PRED, 6)
        cd = VGroup(*[Dot(ax2.c2p(r, float(mt.epsilon_insensitive(r, eps))),
                          color=(GOOD if abs(r) <= eps else ERR), radius=0.1)
                      for _, r in samples])
        ex = self._example([f"epsilon = {eps:g}", "r = 3   ->  loss 0", "r = -4  ->  loss 0",
                            "r = 12  ->  loss 7"], [WHITE, GOOD, GOOD, ERR], y=-0.2)
        notes = bottom_notes("ignores tiny errors entirely",
                             "epsilon must be chosen; flat zone gives no signal",
                             "support vector regression, engineering tolerances")
        self.say(
            "With epsilon at five, residuals of three and minus four cost nothing. A residual of twelve "
            "overshoots by seven, so the loss is seven. Perfect for engineering tolerances.",
            [LaggedStart(*[GrowFromCenter(d) for d in sdots], lag_ratio=0.4), FadeIn(slabs)],
            [FadeOut(VGroup(ax1, t1, line, band, band_lab, sdots, slabs))],
            [Create(ax2), FadeIn(t2), FadeIn(l2), Create(curve), FadeIn(cd), FadeIn(ex)],
            [FadeIn(notes)],
            frac=0.9,
        )

    # ---------------------------------------------------------- G MASE
    def _mase(self):
        self.next_scene()
        train = mt.MASE_TRAIN
        actual, pred = mt.MASE_ACTUAL, mt.MASE_PRED
        title = title_text("G. MASE", 40)
        f = self._formula(
            r"\text{MASE}=\frac{\text{MAE}_{\text{model}}}{\text{MAE}_{\text{naive}}}", 44)
        ax = make_axes([0, 7, 1], [8, 20, 4], 6.0, 3.3).move_to(AX_CENTER)
        ticks = tick_labels(ax, list(range(8)), [8, 12, 16, 20])
        labels = axis_labels(ax, "time step", "value", 22)
        tx = list(range(len(train)))
        hist = points(ax, tx, train, DATA, 0.09)
        hist_line = VGroup(*[Line(ax.c2p(tx[i], train[i]), ax.c2p(tx[i + 1], train[i + 1]),
                                  color=DATA, stroke_width=3) for i in range(len(train) - 1)])
        fx = [5, 6]
        act = points(ax, fx, actual, DATA, 0.11)
        prd = points(ax, fx, pred, PRED, 0.11)
        errs = residual_segments(ax, fx, actual, pred, ERR, 5)
        naive = mt.mase  # keep reference for clarity
        naive_mae = float(np.mean(np.abs(np.diff(np.asarray(train, float)))))
        model_mae = mt.mae(actual, pred)
        score = mt.mase(train, actual, pred)
        ex = self._example([
            "naive = repeat the previous value",
            f"naive MAE (history) = {naive_mae:.2f}",
            f"model MAE (forecast) = {model_mae:.2f}",
            f"MASE = {model_mae:.2f} / {naive_mae:.2f} = {score:.2f}",
        ], [SOFT, WHITE, WHITE, GOOD], y=-0.3)
        self.say(
            "MASE is different. It's an evaluation metric for time series, not a pointwise training loss. "
            "We divide the model's average error by the average error of a naive forecast that repeats "
            "the previous value.",
            [Write(title)],
            [Write(f)],
            [Create(ax), FadeIn(ticks), FadeIn(labels), FadeIn(hist), Create(hist_line)],
            [FadeIn(act), FadeIn(prd), Create(errs)],
            frac=0.9,
        )
        verdict = txt("below 1  =  beats the naive baseline", GOOD, 24)
        verdict.next_to(ex, DOWN, buff=0.3)
        notes = bottom_notes("compares forecasts across different scales",
                             "an evaluation metric, not a pointwise training loss",
                             "demand and sales time series")
        self.say(
            "The naive baseline misses by one point seven five. Our model misses by one. "
            "So MASE is about point five seven. Below one means we beat the baseline, even across "
            "series with different scales.",
            [FadeIn(ex)],
            [FadeIn(verdict), FadeIn(notes)],
            frac=0.9,
        )
