from __future__ import annotations

import math
import random
import numpy as np
from manim import *
from manim_voiceover import VoiceoverScene
from edge_tts_service import EdgeTTSService

# Render with: manim -pqh data_science_big_picture.py DataScienceBigPicture
# Set a 16:9 frame in config; final target is 1920x1080 at 30 FPS.
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = "#07111F"

RAW = "#37D7F2"
ANALYTICS = "#4C8DFF"
ML = "#A879FF"
DL = "#F05CCB"
LLM = "#FFC857"
GOOD = "#55D68B"
BAD = "#FF6464"
WHITE = "#F3F7FC"
MUTED = "#9FB0C5"







import warnings


class ExtraVisuals:
    """Extra scenes: hook, ambient background, and real DS/ML concept visuals."""

    # ------------------------------------------------------------ helpers
    def add_ambient_background(self, n=45, seed=3):
        rng = np.random.default_rng(seed)
        self.bg_mobs = VGroup()

        def drift(m, dt):
            m.t += dt
            m.shift(UP * m.speed * dt + RIGHT * 0.15 * math.sin(m.t + m.phase) * dt)
            if m.get_y() > 4.3:
                m.set_y(-4.3)

        for _ in range(n):
            d = Dot(point=[rng.uniform(-7, 7), rng.uniform(-4, 4), 0],
                    radius=float(rng.uniform(0.015, 0.045)),
                    color=[RAW, ANALYTICS, ML, DL, LLM][int(rng.integers(0, 5))])
            d.set_opacity(float(rng.uniform(0.15, 0.45)))
            d.speed = float(rng.uniform(0.08, 0.3))
            d.phase = float(rng.uniform(0, 6.28))
            d.t = 0.0
            d.set_z_index(-10)
            d.add_updater(drift)
            self.bg_mobs.add(d)
        self.add(self.bg_mobs)

    def fade_all(self, t=0.5):
        keep = set(self.bg_mobs.submobjects) | {self.bg_mobs}
        outs = [m for m in self.mobjects if m not in keep]
        if outs:
            self.play(*[FadeOut(m) for m in outs], run_time=t)

    def glow_dot(self, point, color, r=0.12):
        g = VGroup()
        for k, op in [(4.0, 0.06), (2.6, 0.10), (1.6, 0.18), (1.0, 0.95)]:
            g.add(Dot(point, radius=r * k, color=color).set_opacity(op))
        return g

    def stinger(self, text, color=LLM):
        """Short punchy chapter title. Keeps pacing fast for social media."""
        bar = Rectangle(width=16, height=1.5, fill_color=color, fill_opacity=0.16, stroke_width=0)
        top = Line(LEFT * 8, RIGHT * 8, color=color, stroke_width=4).move_to(bar.get_top())
        bot = Line(LEFT * 8, RIGHT * 8, color=color, stroke_width=4).move_to(bar.get_bottom())
        t = Text(text, font_size=52, color=WHITE, weight=BOLD)
        self.play(FadeIn(bar), GrowFromCenter(top), GrowFromCenter(bot),
                  FadeIn(t, scale=2.2), run_time=0.4)
        self.play(Flash(t.get_center(), color=color, flash_radius=1.3,
                        line_length=0.4, num_lines=18), run_time=0.35)
        self.play(FadeOut(VGroup(bar, top, bot, t), shift=RIGHT * 2), run_time=0.35)

    def _slam(self, text, color, pos=UP * 2.7, size=42):
        t = Text(text, font_size=size, color=color, weight=BOLD).move_to(pos)
        self.play(FadeIn(t, scale=2.4), run_time=0.3)
        self.play(Flash(t.get_bottom(), color=color, flash_radius=0.9,
                        line_length=0.35, num_lines=16), run_time=0.3)
        return t

    def _curve(self, ax, vals, k, color=LLM):
        pts = [ax.c2p(i, v) for i, v in enumerate(vals[:k + 1])]
        m = VMobject(color=color, stroke_width=4)
        if len(pts) > 1:
            m.set_points_as_corners(pts)
        else:
            m.set_points_as_corners([pts[0], pts[0] + RIGHT * 0.001])
        return m

    # ------------------------------------------------------------ HOOK
    def hook_scene(self):
        # 1) keyboard prediction
        with self.voiceover(text="Your phone just guessed the next word you were about to type.") as tracker:
            self._slam("YOUR PHONE READ YOUR MIND", RAW)
            typed = Text("See you", font_size=38, color=WHITE).move_to(UP * 0.9)
            chips = VGroup()
            for txt, c in [("soon 61%", RAW), ("later 22%", MUTED), ("at 9%", MUTED)]:
                box = RoundedRectangle(width=2.7, height=0.85, corner_radius=0.22, color=c, stroke_width=3)
                if c == RAW:
                    box.set_fill(RAW, 0.3)
                chips.add(VGroup(box, Text(txt, font_size=24, color=WHITE).move_to(box)))
            chips.arrange(RIGHT, buff=0.35).move_to(DOWN * 0.6)
            self.play(FadeIn(typed), LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in chips], lag_ratio=0.15),
                      run_time=safe_time(tracker, cap=0.9))
            self.play(Indicate(chips[0], color=RAW, scale_factor=1.15), run_time=0.5)
        self.fade_all(0.25)

        # 2) fraud detection
        with self.voiceover(text="Your bank blocked a suspicious purchase before you even noticed it.") as tracker:
            self._slam("YOUR BANK CAUGHT A FAKE", BAD)
            card = RoundedRectangle(width=7.0, height=1.6, corner_radius=0.2, color=BAD, stroke_width=4)
            card.set_fill(BAD, 0.12).move_to(DOWN * 0.2)
            info = Text("$1,899.00 - UNKNOWN STORE - OTHER COUNTRY", font_size=22, color=WHITE).move_to(card)
            self.play(FadeIn(card, scale=0.6), FadeIn(info), run_time=0.5)
            self.play(Flash(card.get_center(), color=BAD, flash_radius=3.0, line_length=0.6, num_lines=24),
                      run_time=0.5)
            score = Text("FRAUD SCORE: 0.97", font_size=30, color=BAD, weight=BOLD).next_to(card, DOWN, buff=0.4)
            stamp = Text("BLOCKED", font_size=34, color=GOOD, weight=BOLD).next_to(score, DOWN, buff=0.3)
            self.play(FadeIn(score, shift=UP * 0.2), FadeIn(stamp, scale=2.0), run_time=0.5)
        self.fade_all(0.25)

        # 3) recommendation scores
        with self.voiceover(text="Your feed knew exactly what you wanted to watch next.") as tracker:
            self._slam("YOUR FEED KNEW", LLM)
            scores = [0.2, 0.35, 0.92, 0.4, 0.15]
            bars = VGroup()
            for i, s in enumerate(scores):
                col = GOOD if s == max(scores) else ANALYTICS
                b = Rectangle(width=0.9, height=3.0 * s, fill_color=col, fill_opacity=0.9, stroke_width=0)
                b.move_to([-3.2 + i * 1.6, -1.8 + 1.5 * s, 0])
                lab = Text("VIDEO " + "ABCDE"[i], font_size=17, color=WHITE).next_to(b, DOWN, buff=0.12)
                bars.add(VGroup(b, lab))
            cap = Text("WATCH-NEXT SCORE", font_size=24, color=MUTED, weight=BOLD).move_to(UP * 1.5)
            self.play(FadeIn(cap), LaggedStart(*[GrowFromEdge(b[0], DOWN) for b in bars], lag_ratio=0.12),
                      FadeIn(VGroup(*[b[1] for b in bars])), run_time=safe_time(tracker, cap=1.2))
            self.play(Flash(bars[2][0].get_top(), color=GOOD, flash_radius=1.0, num_lines=16), run_time=0.5)
        self.fade_all(0.25)

        # 4) the reveal
        with self.voiceover(text="None of that is magic. It is data science. And in a few minutes, you will see exactly how it works, from raw numbers to artificial intelligence.") as tracker:
            rng = np.random.default_rng(1)
            dots = VGroup(*[Dot([rng.uniform(-5, 5), rng.uniform(-2.5, 2.0), 0], radius=0.07,
                                color=[RAW, ML, DL, LLM][i % 4]) for i in range(30)])
            targets = [np.array([x, 0.45 * x - 0.3 + rng.normal(0, 0.25), 0]) for x in np.linspace(-4.5, 4.5, 30)]
            self.play(FadeIn(dots, lag_ratio=0.03), run_time=0.8)
            self.play(LaggedStart(*[d.animate.move_to(t) for d, t in zip(dots, targets)], lag_ratio=0.03),
                      run_time=1.8)
            line = Line(LEFT * 5.2 + DOWN * 2.64, RIGHT * 5.2 + UP * 2.04, color=LLM, stroke_width=6)
            glow = line.copy().set_stroke(LLM, 16, opacity=0.2)
            self.play(Create(glow), Create(line), run_time=0.8)
            t = self._slam("THIS IS DATA SCIENCE", WHITE, pos=UP * 3.0, size=46)
            chain = Text("DATA  >  PATTERNS  >  PREDICTIONS", font_size=28, color=RAW, weight=BOLD)
            chain.to_edge(DOWN, buff=0.5)
            self.play(FadeIn(chain, shift=UP * 0.3), run_time=0.6)
        self.fade_all(0.5)

    # ------------------------------------------------------------ EDA
    def eda_distribution(self):
        self.stinger("EXPLORE THE DATA", ANALYTICS)
        rng = np.random.default_rng(5)
        data = np.concatenate([rng.normal(50, 10, 400), [105, 110]])
        counts, edges = np.histogram(data, bins=16, range=(10, 115))
        ymax = int(counts.max()) + 10
        axes = Axes(x_range=[10, 115, 15], y_range=[0, ymax, 20], x_length=10.0, y_length=4.2,
                    axis_config={"color": MUTED, "include_tip": False}).shift(DOWN * 0.4)
        bars = VGroup()
        for i, c in enumerate(counts):
            h = max(0.02, axes.c2p(0, c)[1] - axes.c2p(0, 0)[1])
            w = axes.c2p(edges[i + 1], 0)[0] - axes.c2p(edges[i], 0)[0] - 0.05
            col = interpolate_color(ManimColor(RAW), ManimColor(ML), i / 15)
            b = Rectangle(width=w, height=h, fill_color=col, fill_opacity=0.9, stroke_width=0)
            b.move_to(axes.c2p((edges[i] + edges[i + 1]) / 2, c / 2))
            bars.add(b)
        head = Text("DISTRIBUTION OF ORDER VALUES", font_size=28, color=WHITE, weight=BOLD).to_edge(UP, buff=0.5)
        with self.voiceover(text="Before building any model, we explore the distribution of the data. A histogram shows how often each range of values appears, and the shape tells us a lot.") as tracker:
            self.play(Create(axes), FadeIn(head), run_time=0.8)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.06),
                      run_time=safe_time(tracker, cap=2.5))
        with self.voiceover(text="The mean marks the center. The standard deviation measures the spread. And values far from the rest are outliers, which may be errors, or rare events worth investigating.") as tracker:
            mean, std = float(data.mean()), float(data.std())
            band = Rectangle(width=axes.c2p(mean + std, 0)[0] - axes.c2p(mean - std, 0)[0],
                             height=axes.c2p(0, ymax)[1] - axes.c2p(0, 0)[1],
                             fill_color=ANALYTICS, fill_opacity=0.15, stroke_width=0)
            band.move_to(axes.c2p(mean, ymax / 2))
            mline = DashedLine(axes.c2p(mean, 0), axes.c2p(mean, ymax), color=LLM, stroke_width=4)
            mlab = Text("MEAN", font_size=20, color=LLM, weight=BOLD).next_to(mline, UP, buff=0.1)
            slab = Text("1 STD DEV", font_size=18, color=ANALYTICS).next_to(band, DOWN, buff=0.7)
            self.play(FadeIn(band), Create(mline), FadeIn(mlab), run_time=safe_time(tracker, cap=1.2))
            self.play(FadeIn(slab), run_time=0.4)
            out_idx = [i for i in range(16) if edges[i] >= 100]
            outs = VGroup(*[bars[i] for i in out_idx])
            self.play(*[bars[i].animate.set_fill(BAD, 1) for i in out_idx], run_time=0.5)
            olab = Text("OUTLIERS", font_size=22, color=BAD, weight=BOLD).next_to(outs, UP, buff=0.5)
            self.play(FadeIn(olab, shift=DOWN * 0.2), Indicate(outs, color=BAD), run_time=0.8)
        self.fade_all(0.5)

    # ------------------------------------------------------------ LIFECYCLE
    def lifecycle_loop(self):
        self.stinger("THE REAL WORKFLOW", RAW)
        stages = [("PROBLEM", RAW), ("COLLECT", ANALYTICS), ("CLEAN", ML),
                  ("MODEL", DL), ("EVALUATE", LLM), ("DEPLOY", GOOD)]
        ring = Ellipse(width=8.4, height=4.2, color=MUTED, stroke_width=2, stroke_opacity=0.4).move_to(DOWN * 0.2)
        boxes = VGroup()
        for i, (txt, col) in enumerate(stages):
            a = PI / 2 - i * TAU / 6
            pos = np.array([4.2 * math.cos(a), 2.1 * math.sin(a) - 0.2, 0])
            b = RoundedRectangle(width=2.2, height=0.8, corner_radius=0.15, color=col, stroke_width=3)
            b.set_fill("#0B1B30", 1).move_to(pos)
            boxes.add(VGroup(b, Text(txt, font_size=22, color=col, weight=BOLD).move_to(b)))
        center = VGroup(Text("DATA SCIENCE", font_size=30, color=WHITE, weight=BOLD),
                        Text("LIFECYCLE", font_size=24, color=MUTED)).arrange(DOWN, buff=0.15).move_to(DOWN * 0.2)
        with self.voiceover(text="Real projects are a loop, not a straight line. Define the problem, collect data, clean it, build a model, evaluate it honestly, and deploy it.") as tracker:
            self.play(Create(ring), FadeIn(center), run_time=0.6)
            dot = self.glow_dot(boxes[0].get_center(), WHITE, r=0.1)
            self.play(LaggedStart(*[FadeIn(b, scale=0.6) for b in boxes], lag_ratio=0.12),
                      run_time=safe_time(tracker, cap=1.8))
            self.add(dot)
            for b in boxes:
                self.play(dot.animate.move_to(b.get_center()), Indicate(b, color=WHITE), run_time=0.4)
        with self.voiceover(text="Then the loop continues. Monitor the model, because the world changes, and models that were accurate yesterday can quietly go stale.") as tracker:
            fb = Text("MONITOR  >  RETRAIN  >  REPEAT", font_size=26, color=GOOD, weight=BOLD).to_edge(DOWN, buff=0.5)
            self.play(FadeIn(fb, shift=UP * 0.2), Indicate(boxes[0], color=GOOD), run_time=0.8)
        self.fade_all(0.5)

    # ------------------------------------------------------------ ML: split
    def ml_train_test_split(self):
        self.stinger("TRAIN. VALIDATE. TEST.", ML)
        rng = np.random.default_rng(2)
        cells = VGroup(*[Square(side_length=0.52, color=RAW, stroke_width=3).set_fill(RAW, 0.25)
                         for _ in range(20)])
        cells.arrange(RIGHT, buff=0.1).move_to(UP * 0.4)
        pos = [c.get_center() for c in cells]
        with self.voiceover(text="Here is a dataset of twenty examples. Before training, we shuffle it, and then split it into three parts.") as tracker:
            self.play(FadeIn(cells, lag_ratio=0.04), run_time=0.8)
            perm = rng.permutation(20)
            self.play(*[cells[i].animate.move_to(pos[int(perm[i])]) for i in range(20)], run_time=1.0)
        ordered = sorted(cells, key=lambda m: m.get_x())
        groups = [(ordered[:14], ML, "TRAIN 70%"), (ordered[14:17], LLM, "VALIDATE 15%"),
                  (ordered[17:], GOOD, "TEST 15% - LOCKED")]
        with self.voiceover(text="The model learns only from the training set. The validation set is used to tune settings. The test set stays locked away until the very end, so it gives an honest estimate of performance on new data.") as tracker:
            for grp, col, txt in groups:
                g = VGroup(*grp)
                br = Brace(g, DOWN, color=col)
                lab = Text(txt, font_size=20, color=col, weight=BOLD).next_to(br, DOWN, buff=0.1)
                self.play(*[c.animate.set_fill(col, 0.9).set_stroke(col) for c in grp],
                          GrowFromCenter(br), FadeIn(lab), run_time=0.7)
            warn = Text("NEVER TRAIN ON THE TEST SET", font_size=28, color=BAD, weight=BOLD).to_edge(DOWN, buff=0.7)
            self.play(FadeIn(warn, scale=1.5), run_time=0.5)
        self.fade_all(0.5)

    # ------------------------------------------------------------ ML: regression + gradient descent
    def ml_regression_gradient_descent(self):
        self.stinger("LEARNING = MINIMIZING ERROR", RAW)
        rng = np.random.default_rng(11)
        xs = np.linspace(0.5, 9.5, 16)
        ys = 0.55 * xs + 1.0 + rng.normal(0, 0.6, xs.size)
        m, b, lr = -0.4, 5.5, 0.04
        params, losses = [], []
        for _ in range(70):
            err = (m * (xs - 5) + b) - ys
            params.append((m, b))
            losses.append(float(np.mean(err ** 2)))
            m -= lr * 2 * np.mean(err * (xs - 5))
            b -= lr * 2 * np.mean(err)
        axes = Axes(x_range=[0, 10, 1], y_range=[0, 8, 1], x_length=6.5, y_length=4.2,
                    axis_config={"color": MUTED, "include_tip": False}).shift(LEFT * 3.2 + DOWN * 0.3)
        lax = Axes(x_range=[0, 70, 10], y_range=[0, max(losses) * 1.05, max(losses) / 4],
                   x_length=4.3, y_length=3.0,
                   axis_config={"color": MUTED, "include_tip": False}).shift(RIGHT * 4.1 + DOWN * 0.3)
        pts = VGroup(*[Dot(axes.c2p(x, y), radius=0.075, color=RAW) for x, y in zip(xs, ys)])
        step = ValueTracker(0)

        def cur():
            return params[min(int(round(step.get_value())), len(params) - 1)]

        def k():
            return min(int(round(step.get_value())), len(params) - 1)

        fit_line = always_redraw(lambda: Line(
            axes.c2p(0, cur()[0] * (0 - 5) + cur()[1]), axes.c2p(10, cur()[0] * 5 + cur()[1]),
            color=LLM, stroke_width=6))
        resid = always_redraw(lambda: VGroup(*[
            Line(axes.c2p(x, y), axes.c2p(x, cur()[0] * (x - 5) + cur()[1]),
                 color=BAD, stroke_width=2, stroke_opacity=0.7) for x, y in zip(xs, ys)]))
        loss_curve = always_redraw(lambda: self._curve(lax, losses, k()))
        tip = always_redraw(lambda: Dot(lax.c2p(k(), losses[k()]), radius=0.08, color=WHITE))
        readout = always_redraw(lambda: Text("LOSS (MSE): %.2f" % losses[k()], font_size=22,
                                             color=LLM, weight=BOLD).next_to(lax, UP, buff=0.2))
        head = Text("FIT A LINE BY GRADIENT DESCENT", font_size=28, color=WHITE, weight=BOLD).to_edge(UP, buff=0.4)
        with self.voiceover(text="Linear regression fits a line to data. The red segments are errors, the gap between each prediction and the truth. The loss function squares and averages those errors into one number.") as tracker:
            self.play(Create(axes), Create(lax), FadeIn(head), FadeIn(pts, lag_ratio=0.05), run_time=1.0)
            self.add(fit_line, resid, loss_curve, tip, readout)
            self.wait(0.8)
        with self.voiceover(text="Gradient descent adjusts the slope and intercept a little at a time, always moving in the direction that reduces the loss. Watch the line settle into the data as the loss curve falls.") as tracker:
            self.play(step.animate.set_value(len(params) - 1), run_time=safe_time(tracker, cap=5.0),
                      rate_func=rate_functions.ease_out_cubic)
            self.play(Flash(tip.get_center(), color=GOOD, flash_radius=0.8), run_time=0.5)
        for mob in (fit_line, resid, loss_curve, tip, readout):
            mob.clear_updaters()
        self.fade_all(0.5)

    # ------------------------------------------------------------ ML: classification boundary
    def ml_decision_boundary(self):
        self.stinger("CLASSIFICATION", GOOD)
        rng = np.random.default_rng(21)
        A = rng.normal([-2.6, 0.8], 0.7, (24, 2))
        B = rng.normal([2.6, -0.8], 0.7, (24, 2))
        pts = np.vstack([A, B])
        labels = np.array([0] * 24 + [1] * 24)
        theta = ValueTracker(math.radians(120))

        def acc_now():
            t = theta.get_value()
            pred = ((pts[:, 0] * math.cos(t) + pts[:, 1] * math.sin(t)) > 0).astype(int)
            return float(np.mean(pred == labels))

        def make_upd(lab):
            def upd(mob):
                p = mob.get_center()
                t = theta.get_value()
                pred = 1 if (p[0] * math.cos(t) + p[1] * math.sin(t)) > 0 else 0
                if pred != lab:
                    mob.set_stroke(BAD, width=5, opacity=1)
                else:
                    mob.set_stroke(WHITE, width=0, opacity=0)
            return upd

        dots = VGroup(*[Dot([p[0], p[1], 0], radius=0.1, color=(RAW if l == 0 else DL))
                        for p, l in zip(pts, labels)])
        for d, l in zip(dots, labels):
            d.add_updater(make_upd(int(l)))

        def boundary():
            t = theta.get_value()
            d = np.array([-math.sin(t), math.cos(t), 0])
            return Line(-3.3 * d, 3.3 * d, color=LLM, stroke_width=6)

        line = always_redraw(boundary)
        acc = always_redraw(lambda: Text("ACCURACY: %d%%" % round(100 * acc_now()), font_size=32,
                                         color=LLM, weight=BOLD).to_edge(DOWN, buff=0.5))
        head = Text("DECISION BOUNDARY", font_size=28, color=WHITE, weight=BOLD).to_edge(UP, buff=0.4)
        with self.voiceover(text="Classification predicts a category. Each point here is a customer, and the colors are two classes. A model draws a boundary between them, and red rings mark its mistakes.") as tracker:
            self.play(FadeIn(dots, lag_ratio=0.02), FadeIn(head), run_time=1.0)
            self.add(line, acc)
            self.wait(0.6)
        with self.voiceover(text="Training rotates and shifts that boundary to reduce mistakes. Watch the accuracy climb as the boundary finds the gap between the classes.") as tracker:
            self.play(theta.animate.set_value(math.radians(-17)), run_time=safe_time(tracker, cap=5.0),
                      rate_func=rate_functions.ease_in_out_sine)
            self.play(Flash(ORIGIN, color=GOOD, flash_radius=1.2), run_time=0.5)
        with self.voiceover(text="In practice the model outputs a probability, and a threshold, often one half, turns that probability into a predicted class.") as tracker:
            thr = Text("P(class) > 0.5  ->  PREDICT CLASS", font_size=24, color=GOOD, weight=BOLD).next_to(head, DOWN, buff=0.2)
            self.play(FadeIn(thr, shift=DOWN * 0.2), run_time=0.6)
        for d in dots:
            d.clear_updaters()
        line.clear_updaters()
        acc.clear_updaters()
        self.fade_all(0.5)

    # ------------------------------------------------------------ ML: k-means
    def ml_kmeans(self):
        self.stinger("K-MEANS CLUSTERING", ML)
        rng = np.random.default_rng(8)
        true_c = np.array([[-3.8, 1.2], [0.5, -1.6], [3.8, 1.4]])
        pts = np.vstack([rng.normal(c, 0.8, (22, 2)) for c in true_c])
        cols = [RAW, LLM, DL]
        cent = np.array([[-1.0, 2.2], [0.0, 0.0], [1.0, -2.2]])
        a_hist, c_hist = [], [cent.copy()]
        c = cent.copy()
        for _ in range(6):
            d = np.linalg.norm(pts[:, None, :] - c[None, :, :], axis=2)
            a = d.argmin(axis=1)
            a_hist.append(a)
            for kk in range(3):
                if np.any(a == kk):
                    c[kk] = pts[a == kk].mean(axis=0)
            c_hist.append(c.copy())
        dots = VGroup(*[Dot([p[0], p[1], 0], radius=0.08, color=MUTED) for p in pts])
        markers = VGroup(*[Square(0.32, color=WHITE, stroke_width=3).set_fill(cols[kk], 1).rotate(PI / 4)
                           .move_to([cent[kk][0], cent[kk][1], 0]) for kk in range(3)])
        head = Text("UNSUPERVISED: NO LABELS", font_size=26, color=WHITE, weight=BOLD).to_edge(UP, buff=0.4)
        it_text = Text("ITERATION 0", font_size=28, color=LLM, weight=BOLD).to_edge(DOWN, buff=0.5)
        with self.voiceover(text="K-means is unsupervised, so there are no labels. We only have points, and we ask for three groups. The algorithm starts with three random centers.") as tracker:
            self.play(FadeIn(dots, lag_ratio=0.02), FadeIn(head), run_time=1.0)
            self.play(FadeIn(markers, scale=2.0), FadeIn(it_text), run_time=0.7)
        with self.voiceover(text="Then it repeats two steps. Assign every point to its nearest center, and move each center to the average of its points. After a few rounds, the clusters stop changing.") as tracker:
            for it in range(6):
                new_t = Text("ITERATION %d" % (it + 1), font_size=28, color=LLM, weight=BOLD).to_edge(DOWN, buff=0.5)
                self.play(*[dots[i].animate.set_color(cols[int(a_hist[it][i])]) for i in range(len(dots))],
                          Transform(it_text, new_t), run_time=0.5)
                self.play(*[markers[kk].animate.move_to([c_hist[it + 1][kk][0], c_hist[it + 1][kk][1], 0])
                            for kk in range(3)], run_time=0.6)
            self.play(*[Indicate(m, color=WHITE) for m in markers], run_time=0.6)
        self.fade_all(0.5)

    # ------------------------------------------------------------ ML: confusion matrix
    def ml_confusion_matrix(self):
        self.stinger("MEASURE WHAT MATTERS", LLM)
        TP, FP, FN, TN = 80, 10, 20, 90
        acc = (TP + TN) / (TP + FP + FN + TN)
        prec = TP / (TP + FP)
        rec = TP / (TP + FN)
        f1 = 2 * prec * rec / (prec + rec)
        s = 1.6
        origin = np.array([-3.2, -0.5, 0])

        def cell_pos(r, c):
            return origin + np.array([(c - 0.5) * s, (0.5 - r) * s, 0])

        spec = [(0, 0, "TP", TP, GOOD), (0, 1, "FN", FN, BAD), (1, 0, "FP", FP, LLM), (1, 1, "TN", TN, GOOD)]
        cells = VGroup()
        for r, c, nm, val, col in spec:
            sq = Square(side_length=s, color=col, stroke_width=3).set_fill(col, 0.22).move_to(cell_pos(r, c))
            txt = VGroup(Text(nm, font_size=22, color=col, weight=BOLD),
                         Text(str(val), font_size=36, color=WHITE, weight=BOLD)).arrange(DOWN, buff=0.1).move_to(sq)
            cells.add(VGroup(sq, txt))
        heads = VGroup(
            Text("PRED SPAM", font_size=18, color=MUTED).move_to(cell_pos(0, 0) + UP * 1.1),
            Text("PRED OK", font_size=18, color=MUTED).move_to(cell_pos(0, 1) + UP * 1.1),
            Text("ACTUAL SPAM", font_size=18, color=MUTED).move_to(cell_pos(0, 0) + LEFT * 1.8),
            Text("ACTUAL OK", font_size=18, color=MUTED).move_to(cell_pos(1, 0) + LEFT * 1.8),
        )
        title = Text("SPAM DETECTOR: CONFUSION MATRIX", font_size=28, color=WHITE, weight=BOLD).to_edge(UP, buff=0.4)
        with self.voiceover(text="Suppose a spam detector is tested on two hundred emails. A confusion matrix counts true positives, false negatives, false positives, and true negatives.") as tracker:
            self.play(FadeIn(title), FadeIn(heads), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in cells], lag_ratio=0.2),
                      run_time=safe_time(tracker, cap=1.6))
        with self.voiceover(text="From these counts we compute metrics. Accuracy is the share of correct predictions. Precision asks how many flagged emails were truly spam. Recall asks how much real spam we caught. F1 balances the two.") as tracker:
            metrics = VGroup(
                Text("ACCURACY  = %.2f" % acc, font_size=28, color=GOOD, weight=BOLD),
                Text("PRECISION = %.2f" % prec, font_size=28, color=ANALYTICS, weight=BOLD),
                Text("RECALL      = %.2f" % rec, font_size=28, color=DL, weight=BOLD),
                Text("F1 SCORE   = %.2f" % f1, font_size=28, color=LLM, weight=BOLD),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.4 + DOWN * 0.3)
            self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.4) for m in metrics], lag_ratio=0.3),
                      run_time=safe_time(tracker, cap=2.5))
            warn = Text("ACCURACY CAN HIDE PROBLEMS ON IMBALANCED DATA", font_size=22, color=BAD, weight=BOLD)
            warn.to_edge(DOWN, buff=0.5)
            self.play(FadeIn(warn, shift=UP * 0.2), run_time=0.6)
        self.fade_all(0.5)

    # ------------------------------------------------------------ ML: overfitting
    def ml_overfitting(self):
        self.stinger("OVERFITTING", BAD)
        rng = np.random.default_rng(4)
        f_true = lambda x: 3 + 1.8 * np.sin(x * 0.65)
        xs = np.linspace(0.6, 9.4, 14)
        ys = f_true(xs) + rng.normal(0, 0.45, xs.size)
        xt = np.linspace(0.3, 9.7, 80)
        yt = f_true(xt) + rng.normal(0, 0.45, xt.size)
        axes = Axes(x_range=[0, 10, 1], y_range=[0, 6, 1], x_length=9.5, y_length=4.0,
                    axis_config={"color": MUTED, "include_tip": False}).shift(DOWN * 0.1)
        dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.085, color=RAW) for x, y in zip(xs, ys)])

        def fit(deg):
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                co = np.polyfit(xs / 10, ys, deg)
            f = lambda x: float(np.clip(np.polyval(co, x / 10), -0.3, 6.3))
            tr = float(np.mean((np.polyval(co, xs / 10) - ys) ** 2))
            te = float(np.mean((np.polyval(co, xt / 10) - yt) ** 2))
            return f, tr, te

        head = Text("SAME DATA, THREE MODELS", font_size=28, color=WHITE, weight=BOLD).to_edge(UP, buff=0.4)
        self.play(Create(axes), FadeIn(dots, lag_ratio=0.05), FadeIn(head), run_time=1.0)
        plan = [(1, LLM, "UNDERFIT: TOO SIMPLE", "The model is too simple, so it misses the real pattern. Error is high on both training and test data."),
                (4, GOOD, "GOOD FIT: GENERALIZES", "A balanced model captures the true pattern and ignores noise. Error is low on both training and new data."),
                (10, BAD, "OVERFIT: MEMORIZES NOISE", "A very flexible model memorizes the training points, noise included. Training error is tiny, but error on new data explodes.")]
        curve, label, stats = None, None, None
        for deg, col, name, say in plan:
            f, tr, te = fit(deg)
            new_curve = axes.plot(f, x_range=[0.05, 9.95, 0.05], color=col, stroke_width=6, use_smoothing=False)
            new_label = Text(name, font_size=26, color=col, weight=BOLD).next_to(head, DOWN, buff=0.2)
            new_stats = Text("TRAIN ERROR %.2f      TEST ERROR %.2f" % (tr, te), font_size=24,
                             color=WHITE, weight=BOLD).to_edge(DOWN, buff=0.5)
            with self.voiceover(text=say) as tracker:
                if curve is None:
                    self.play(Create(new_curve), FadeIn(new_label), FadeIn(new_stats), run_time=1.0)
                else:
                    self.play(ReplacementTransform(curve, new_curve), Transform(label, new_label),
                              Transform(stats, new_stats), run_time=1.2)
                    new_curve_ref = new_curve
            if curve is None:
                label, stats = new_label, new_stats
            curve = new_curve
        self.fade_all(0.5)

    # ------------------------------------------------------------ DL: forward + backprop
    def dl_forward_pass(self):
        self.stinger("INSIDE A NEURAL NETWORK", DL)
        net = self.simple_network(layers=4, nodes_per_layer=5).scale(1.15).move_to(LEFT * 2.6 + DOWN * 0.1)
        edges, layer_groups = net[0], net[1]
        per = 25
        names = VGroup(Text("INPUT", font_size=18, color=RAW), Text("HIDDEN", font_size=18, color=DL),
                       Text("HIDDEN", font_size=18, color=DL), Text("OUTPUT", font_size=18, color=GOOD))
        for nm, lg in zip(names, layer_groups):
            nm.next_to(lg, DOWN, buff=0.35)
        head = Text("LEARNING BY ADJUSTING WEIGHTS", font_size=28, color=WHITE, weight=BOLD).to_edge(UP, buff=0.4)

        ax1 = Axes(x_range=[-3, 3, 1], y_range=[-0.5, 3, 1], x_length=2.8, y_length=1.6,
                   axis_config={"color": MUTED, "include_tip": False}).move_to(RIGHT * 4.6 + UP * 1.4)
        relu = ax1.plot(lambda x: max(0.0, x), x_range=[-3, 3, 0.05], color=LLM, stroke_width=5)
        ax2 = Axes(x_range=[-4, 4, 1], y_range=[0, 1.1, 0.5], x_length=2.8, y_length=1.6,
                   axis_config={"color": MUTED, "include_tip": False}).move_to(RIGHT * 4.6 + DOWN * 1.4)
        sig = ax2.plot(lambda x: 1 / (1 + math.exp(-x)), x_range=[-4, 4, 0.05], color=RAW, stroke_width=5)
        t1 = Text("ReLU", font_size=20, color=LLM, weight=BOLD).next_to(ax1, UP, buff=0.1)
        t2 = Text("SIGMOID", font_size=20, color=RAW, weight=BOLD).next_to(ax2, UP, buff=0.1)

        with self.voiceover(text="Every connection has a weight. Data flows forward, layer by layer. Each neuron sums its weighted inputs and applies an activation function, like ReLU or sigmoid, which lets the network learn curved, complex patterns.") as tracker:
            self.play(FadeIn(net), FadeIn(names), FadeIn(head), run_time=0.8)
            self.play(Create(ax1), Create(relu), FadeIn(t1), Create(ax2), Create(sig), FadeIn(t2), run_time=0.9)
            for kk in range(3):
                grp = edges[kk * per:(kk + 1) * per]
                self.play(*[ShowPassingFlash(e.copy().set_stroke(LLM, 4, opacity=1), time_width=0.7) for e in grp],
                          LaggedStart(*[Indicate(n, color=LLM) for n in layer_groups[kk + 1]], lag_ratio=0.1),
                          run_time=0.8)
        with self.voiceover(text="The network then compares its prediction with the truth and computes a loss. Backpropagation sends that error backward, and gradient descent nudges every weight to reduce it. Repeat this millions of times, and the network learns.") as tracker:
            loss = Text("LOSS", font_size=26, color=BAD, weight=BOLD).next_to(layer_groups[3], RIGHT, buff=0.5)
            self.play(FadeIn(loss, scale=1.8), Flash(loss.get_center(), color=BAD, flash_radius=0.9), run_time=0.6)
            for kk in reversed(range(3)):
                grp = edges[kk * per:(kk + 1) * per]
                self.play(*[ShowPassingFlash(e.copy().reverse_points().set_stroke(BAD, 4, opacity=1), time_width=0.7)
                            for e in grp], run_time=0.7)
            upd = Text("WEIGHTS UPDATED", font_size=24, color=GOOD, weight=BOLD).to_edge(DOWN, buff=0.5)
            self.play(FadeIn(upd, shift=UP * 0.2), run_time=0.5)
        self.fade_all(0.5)

    # ------------------------------------------------------------ LLM: attention + softmax
    def llm_attention_heatmap(self):
        self.stinger("HOW AN LLM CHOOSES WORDS", LLM)
        toks = ["The", "cat", "sat", "on", "the", "mat"]
        n = len(toks)
        rng = np.random.default_rng(13)
        raw = rng.normal(0, 1.3, (n, n)) + np.eye(n) * 1.0
        mask = np.tril(np.ones((n, n)))
        raw = np.where(mask > 0, raw, -1e9)
        w = np.exp(raw - raw.max(axis=1, keepdims=True))
        w = w / w.sum(axis=1, keepdims=True)
        s = 0.62
        center = np.array([-3.2, -0.2, 0])
        grid = VGroup()
        for r in range(n):
            for c in range(n):
                sq = Square(side_length=s, stroke_width=1, stroke_color=MUTED)
                if c <= r:
                    col = interpolate_color(ManimColor("#13263C"), ManimColor(LLM), float(min(1, w[r, c] * 1.6)))
                    sq.set_fill(col, 1)
                else:
                    sq.set_fill("#0A1424", 1)
                sq.move_to(center + np.array([(c - (n - 1) / 2) * s, ((n - 1) / 2 - r) * s, 0]))
                grid.add(sq)
        col_labels = VGroup(*[Text(toks[c], font_size=16, color=WHITE).next_to(grid[c], UP, buff=0.1) for c in range(n)])
        row_labels = VGroup(*[Text(toks[r], font_size=16, color=WHITE).next_to(grid[r * n], LEFT, buff=0.12) for r in range(n)])
        head = Text("ATTENTION: WHO LOOKS AT WHOM", font_size=26, color=WHITE, weight=BOLD).to_edge(UP, buff=0.4)
        with self.voiceover(text="Inside a Transformer, attention scores tell each token how much to look at the tokens before it. Brighter cells mean stronger attention. This is how the word mat can lean on the cat and the word sat.") as tracker:
            self.play(FadeIn(head), FadeIn(col_labels), FadeIn(row_labels), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.02), run_time=safe_time(tracker, cap=2.2))
            last = SurroundingRectangle(VGroup(*grid[(n - 1) * n:]), color=WHITE, buff=0.04)
            self.play(Create(last), run_time=0.5)
        cands = ["mat", "rug", "floor", "moon", "car"]
        logits = np.array([3.0, 2.0, 1.6, -0.5, -1.0])
        probs = np.exp(logits) / np.exp(logits).sum()
        title2 = Text("NEXT-TOKEN PROBABILITIES", font_size=22, color=MUTED, weight=BOLD).move_to(RIGHT * 3.4 + UP * 2.0)
        rows = VGroup()
        for i, (cn, p) in enumerate(zip(cands, probs)):
            y = 1.1 - i * 0.7
            col = GOOD if i == 0 else ANALYTICS
            bar = Rectangle(width=max(0.05, 3.2 * float(p)), height=0.4, fill_color=col, fill_opacity=0.9, stroke_width=0)
            bar.move_to([2.4 + bar.width / 2, y, 0])
            nm = Text(cn, font_size=20, color=WHITE).move_to([1.5, y, 0])
            pc = Text("%d%%" % round(100 * float(p)), font_size=18, color=col).next_to(bar, RIGHT, buff=0.12)
            rows.add(VGroup(bar, nm, pc))
        with self.voiceover(text="At the end, the model turns scores into probabilities with softmax, then picks or samples the next token. Repeat that step again and again, and you get a full response.") as tracker:
            self.play(FadeIn(title2), run_time=0.4)
            self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(r[0], LEFT), FadeIn(r[1]), FadeIn(r[2]))
                                    for r in rows], lag_ratio=0.2), run_time=safe_time(tracker, cap=2.0))
            self.play(Indicate(rows[0][0], color=WHITE), Flash(rows[0][0].get_right(), color=GOOD, flash_radius=0.7),
                      run_time=0.7)
        self.fade_all(0.5)

def safe_time(tracker, cap=2.4, floor=0.15):
    """A safe animation duration for a narration segment."""
    return max(floor, min(cap, float(tracker.duration) * 0.72))


def spread(scene, tracker, *steps, use=0.92, floor=0.25):
    """Spread short animation steps across a narration segment.

    Each step can be a single animation or a list/tuple of animations to play
    together. The total duration is based on the narration, with a minimum
    per-step duration so the visuals remain readable.
    """
    if not steps:
        return
    total = max(floor * len(steps), float(tracker.duration) * use)
    share = total / len(steps)
    for step in steps:
        animations = list(step) if isinstance(step, (list, tuple)) else [step]
        scene.play(*animations, run_time=share)


def label(text, size=28, color=WHITE, **kwargs):
    return Text(text, font_size=size, color=color, **kwargs)


def make_data_particles(n=28, seed=7, radius=0.035):
    random.seed(seed)
    particles = VGroup()
    for _ in range(n):
        dot = Dot(
            point=[random.uniform(-6.3, 6.3), random.uniform(-3.2, 3.2), 0],
            radius=radius,
            color=random.choice([RAW, ANALYTICS, ML, DL, LLM]),
        )
        particles.add(dot)
    return particles


def section_title(text, color=WHITE):
    t = Text(text, font_size=38, color=color, weight=BOLD)
    t.to_edge(UP, buff=0.45)
    return t


def make_month_chart():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    values = [2.0, 2.2, 2.4, 2.3, 2.8, 3.0, 3.2, 3.1, 3.5, 4.0, 5.2, 6.0]
    axes = Axes(
        x_range=[0, 12, 1], y_range=[0, 7, 1],
        x_length=10.5, y_length=4.3,
        axis_config={"color": MUTED, "stroke_width": 2, "include_tip": True},
        tips=True,
    ).shift(DOWN * 0.35)
    bars = VGroup()
    labels = VGroup()
    for i, value in enumerate(values):
        x = i + 0.5
        bar = Rectangle(
            width=0.56, height=max(0.03, value / 7 * 4.3),
            fill_color=ANALYTICS if i < 10 else LLM,
            fill_opacity=0.9, stroke_width=0,
        )
        bar.move_to(axes.c2p(x, value / 2))
        bars.add(bar)
        ml = Text(months[i], font_size=15, color=WHITE)
        ml.next_to(axes.c2p(x, 0), DOWN, buff=0.08)
        labels.add(ml)
    return axes, bars, labels, months, values


class DataScienceBigPicture(ExtraVisuals, VoiceoverScene):
    """One continuous, voice-synchronized overview, designed for a roughly 9-minute cut."""

    def construct(self):
        self.camera.background_color = "#07111F"
        self.set_speech_service(EdgeTTSService())

        self.add_ambient_background()
        self.hook_scene()

        # SCENE 1 — THE WORLD GENERATES DATA
        particles = make_data_particles(4, seed=2, radius=0.055)
        with self.voiceover(text="Every click leaves a trace. Every purchase creates a record. Every search, image, sensor reading, and conversation adds to the growing stream of digital data.") as tracker:
            self.play(FadeIn(particles, lag_ratio=0.12), run_time=safe_time(tracker))
            self.play(
                LaggedStart(*[
                    p.animate.move_to(np.array([
                        random.uniform(-5.7, 5.7),
                        random.uniform(-2.8, 2.8), 0
                    ])).scale(1.12)
                    for p in particles
                ], lag_ratio=0.04),
                run_time=safe_time(tracker, cap=1.5),
            )
        more = make_data_particles(38, seed=12, radius=0.035)
        with self.voiceover(text="Imagine those individual traces multiplying into millions of records. The challenge is not simply collecting data. It is discovering what the data can tell us.") as tracker:
            self.play(FadeIn(more, lag_ratio=0.015), run_time=safe_time(tracker))
            question = Text("HOW DO WE TURN DATA INTO KNOWLEDGE?", font_size=34, color=LLM, weight=BOLD)
            question.to_edge(DOWN, buff=0.55)
            self.play(Write(question), run_time=safe_time(tracker, cap=1.8))
        with self.voiceover(text="This is the big picture of data science: moving from raw information toward useful understanding, predictions, and better decisions.") as tracker:
            title = Text("DATA SCIENCE", font_size=58, weight=BOLD, color=WHITE)
            subtitle = Text("THE BIG PICTURE", font_size=34, color=RAW)
            VGroup(title, subtitle).arrange(DOWN, buff=0.15).move_to(ORIGIN)
            self.play(FadeOut(question), FadeIn(title, shift=UP * 0.25), FadeIn(subtitle), run_time=safe_time(tracker))

        self.play(FadeOut(VGroup(particles, more, title, subtitle)), run_time=0.6)

        # SCENE 2 — THE CONCEPTUAL MAP
        with self.voiceover(text="Data science is the broad practice of extracting knowledge and value from data. It can combine statistics, programming, domain expertise, visualization, and machine learning.") as tracker:
            outer = RoundedRectangle(width=11.5, height=5.7, corner_radius=0.25, color=RAW, stroke_width=3)
            outer.shift(DOWN * 0.15)
            outer_label = Text("DATA SCIENCE", font_size=31, color=RAW, weight=BOLD).next_to(outer.get_top(), DOWN, buff=0.2)
            self.play(Create(outer), Write(outer_label), run_time=safe_time(tracker))
        with self.voiceover(text="Data analytics focuses on investigating data to answer questions and support decisions. Analytics and machine learning can overlap, and analytics is not limited to one formal box.") as tracker:
            analytics_box = RoundedRectangle(width=3.8, height=2.0, corner_radius=0.18, color=ANALYTICS, stroke_width=3)
            analytics_box.move_to(LEFT * 3.3 + DOWN * 0.65)
            analytics_label = Text("DATA ANALYTICS", font_size=23, color=ANALYTICS, weight=BOLD).move_to(analytics_box.get_center())
            self.play(Create(analytics_box), FadeIn(analytics_label), run_time=safe_time(tracker))
        with self.voiceover(text="Machine learning learns patterns from examples to make predictions or decisions. Deep learning is a family of machine learning methods based on neural networks with multiple layers.") as tracker:
            ml_box = RoundedRectangle(width=4.8, height=3.3, corner_radius=0.18, color=ML, stroke_width=3)
            ml_box.move_to(RIGHT * 2.1 + DOWN * 0.65)
            dl_box = RoundedRectangle(width=3.1, height=2.15, corner_radius=0.18, color=DL, stroke_width=3)
            dl_box.move_to(RIGHT * 2.25 + DOWN * 0.9)
            ml_text = Text("MACHINE LEARNING", font_size=22, color=ML, weight=BOLD).move_to(ml_box.get_top() + DOWN * 0.42)
            dl_text = Text("DEEP LEARNING", font_size=20, color=DL, weight=BOLD).move_to(dl_box.get_top() + DOWN * 0.42)
            spread(self, tracker,
                   [Create(ml_box), FadeIn(ml_text)],
                   [Create(dl_box), FadeIn(dl_text)],
                   use=0.9, floor=0.25)
        with self.voiceover(text="Large language models, or LLMs, are specialized deep learning models for language tasks. This is a simplified conceptual map, not a universal formal classification.") as tracker:
            llm_box = RoundedRectangle(width=2.15, height=0.75, corner_radius=0.12, color=LLM, stroke_width=3)
            llm_box.move_to(dl_box.get_center() + DOWN * 0.35)
            llm_text = Text("LLMs", font_size=24, color=LLM, weight=BOLD).move_to(llm_box.get_center())
            self.play(Create(llm_box), FadeIn(llm_text), run_time=safe_time(tracker))
        self.play(FadeOut(VGroup(outer, outer_label, analytics_box, analytics_label, ml_box, dl_box, ml_text, dl_text, llm_box, llm_text)), run_time=0.7)

        # SCENE 3 — ANALYTICS AND E-COMMERCE
        with self.voiceover(text="Picture a fictional online-shopping company. Customers browse products, add items to carts, and place orders. Each interaction becomes a record the company can analyze.") as tracker:
            shop = RoundedRectangle(width=2.2, height=1.35, corner_radius=0.15, color=RAW, stroke_width=3).shift(LEFT * 4.5)
            cart = VGroup(Line(LEFT, RIGHT, color=LLM, stroke_width=5), Circle(radius=0.22, color=LLM), Circle(radius=0.22, color=LLM))
            cart.arrange(RIGHT, buff=0.25).scale(0.6).next_to(shop, RIGHT, buff=0.5)
            order = RoundedRectangle(width=3.3, height=1.7, corner_radius=0.15, color=ANALYTICS, stroke_width=3).shift(RIGHT * 3.0)
            order_text = Text("ORDER RECORDS", font_size=24, color=ANALYTICS, weight=BOLD).move_to(order)
            self.play(Create(shop), Create(cart), Create(order), FadeIn(order_text), run_time=safe_time(tracker))
            shop_arrow = Arrow(shop.get_right(), order.get_left(), color=RAW, buff=0.2)
            self.play(Create(shop_arrow), run_time=safe_time(tracker, cap=1.0))

        with self.voiceover(text="In our illustrative scenario, the database grows to ten million sales records. The number is hypothetical. It is not a claim about Amazon or any real company's private data.") as tracker:
            count = Integer(0, font_size=52, color=LLM)
            count.next_to(order, DOWN, buff=0.35)
            count_label = Text("ILLUSTRATIVE RECORD COUNT", font_size=17, color=MUTED).next_to(count, DOWN, buff=0.1)
            self.play(FadeIn(count), run_time=safe_time(tracker))
            self.play(ChangeDecimalToValue(count, 10_000_000), run_time=safe_time(tracker, cap=1.5))
            self.play(FadeIn(count_label), run_time=safe_time(tracker, cap=0.8))

        with self.voiceover(text="Real records may contain missing values, duplicated orders, inconsistent dates, or impossible quantities. Cleaning identifies these problems before they distort the analysis.") as tracker:
            table = VGroup()
            headers = ["Order ID", "Date", "Product", "Price", "Region"]
            for i, h in enumerate(headers):
                cell = Text(h, font_size=17, color=RAW, weight=BOLD).move_to([-4.7 + i * 2.35, 0.8, 0])
                table.add(cell)
            rows = [
                ["1042", "Jan 04", "Shoes", "$40", "West"],
                ["1043", "Jan 05", "Bag", "—", "East"],
                ["1043", "Jan 05", "Bag", "$25", "East"],
            ]
            row_mobs = VGroup()
            for r, row in enumerate(rows):
                row_group = VGroup()
                for i, value in enumerate(row):
                    bad_cell = (r == 1 and i == 3) or (r == 2 and i == 0)
                    c = Text(value, font_size=17, color=BAD if bad_cell else WHITE)
                    c.move_to([-4.7 + i * 2.35, 0.2 - r * 0.48, 0])
                    row_group.add(c)
                row_mobs.add(row_group)
            self.play(
                FadeOut(VGroup(shop, cart, order, order_text, count, count_label, shop_arrow)),
                FadeIn(table), FadeIn(row_mobs),
                run_time=safe_time(tracker),
            )
            clean_stamp = Text("CLEANED ✓", font_size=27, color=GOOD, weight=BOLD).to_edge(DOWN)
            self.play(Indicate(row_mobs[1][3], color=BAD), FadeIn(clean_stamp), run_time=safe_time(tracker, cap=1.2))

        with self.voiceover(text="After collection and cleaning, analysts explore the records, visualize patterns, interpret the evidence, and help teams make informed decisions.") as tracker:
            steps = ["COLLECT", "CLEAN", "EXPLORE", "VISUALIZE", "INTERPRET", "DECIDE"]
            step_mobs = VGroup(*[
                RoundedRectangle(width=1.75, height=0.75, corner_radius=0.12, color=ANALYTICS, stroke_width=2)
                for _ in steps
            ])
            for i, box in enumerate(step_mobs):
                box.move_to([-5.2 + i * 2.08, -1.65, 0])
            step_text = VGroup(*[Text(txt, font_size=15, color=WHITE, weight=BOLD).move_to(box)
                                 for txt, box in zip(steps, step_mobs)])
            self.play(FadeOut(VGroup(table, row_mobs, clean_stamp)), FadeIn(step_mobs), FadeIn(step_text),
                      run_time=safe_time(tracker))
            spread(self, tracker, *[[Indicate(box, color=LLM)] for box in step_mobs], use=0.9, floor=0.2)

        # MONTHLY SALES CHART
        self.play(FadeOut(VGroup(step_mobs, step_text)), run_time=0.4)
        with self.voiceover(text="Here are illustrative monthly sales figures for 2025, measured in millions of dollars. Watch the bars grow: sales rise overall, with a pronounced increase in November and December.") as tracker:
            axes, bars, month_labels, months, values = make_month_chart()
            title = Text("ILLUSTRATIVE MONTHLY SALES — 2025", font_size=27, color=WHITE, weight=BOLD).to_edge(UP)
            unit = Text("Millions of dollars", font_size=17, color=MUTED).next_to(title, DOWN, buff=0.1)
            self.play(Create(axes), FadeIn(title), FadeIn(unit), run_time=safe_time(tracker))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.045), run_time=max(0.4, min(3.5, tracker.duration * 0.65)))
            self.play(FadeIn(month_labels, lag_ratio=0.02), run_time=safe_time(tracker, cap=1.0))
        with self.voiceover(text="A seasonal pattern is visible, but a chart alone cannot tell us why sales increased. Discounts, advertising, holidays, and product availability may all be related to sales.") as tracker:
            highlight = SurroundingRectangle(VGroup(bars[10], bars[11]), color=LLM, buff=0.12)
            note = Text("PATTERN ≠ PROOF OF CAUSE", font_size=23, color=LLM, weight=BOLD).to_edge(DOWN)
            self.play(Create(highlight), FadeIn(note), run_time=safe_time(tracker))
        with self.voiceover(text="In this example, holiday periods coincide with higher sales. More analysis is needed to separate seasonality from the effects of discounts and advertising. The team can use the finding to plan inventory and marketing tests.") as tracker:
            decision = Text("PLAN INVENTORY  •  TEST CAMPAIGNS", font_size=24, color=GOOD, weight=BOLD).to_edge(DOWN)
            self.play(Transform(note, decision), Indicate(bars[11], color=GOOD), run_time=safe_time(tracker))
        with self.voiceover(text="Python is the programming language. Pandas organizes tabular data. NumPy provides numerical arrays. Matplotlib and Seaborn create charts. Jupyter supports interactive notebooks, and SQL queries relational databases.") as tracker:
            tools = VGroup(*[
                Text(t, font_size=25, color=c, weight=BOLD)
                for t, c in [
                    ("Python", RAW), ("Pandas", ANALYTICS), ("NumPy", LLM),
                    ("Matplotlib", GOOD), ("Seaborn", ML), ("Jupyter", DL), ("SQL", WHITE)
                ]
            ]).arrange_in_grid(rows=2, cols=4, buff=(0.55, 0.65)).scale(0.85).move_to(ORIGIN)
            self.play(FadeOut(VGroup(axes, bars, month_labels, title, unit, highlight, note)), FadeIn(tools), run_time=safe_time(tracker))
            self.play(LaggedStart(*[Indicate(t, color=WHITE) for t in tools], lag_ratio=0.12), run_time=safe_time(tracker, cap=2.0))
        self.play(FadeOut(tools), run_time=0.5)

        # SCENE 4 — MACHINE LEARNING
        self.eda_distribution()
        self.lifecycle_loop()
        with self.voiceover(text="Analytics helps us understand what happened. Machine learning asks a different question: can a computer learn patterns from examples and use them on new data?") as tracker:
            prompt = Text("CAN A MODEL LEARN A PATTERN?", font_size=34, color=ML, weight=BOLD).to_edge(UP)
            features = VGroup(*[Square(side_length=0.42, color=RAW, fill_opacity=0.8) for _ in range(12)])
            features.arrange_in_grid(rows=3, cols=4, buff=0.16).shift(LEFT * 4.1)
            model = RoundedRectangle(width=2.2, height=2.0, corner_radius=0.2, color=ML, stroke_width=3)
            model_text = Text("MODEL", font_size=29, color=ML, weight=BOLD).move_to(model)
            model.move_to(ORIGIN)
            output = RoundedRectangle(width=2.4, height=1.4, corner_radius=0.2, color=GOOD, stroke_width=3).shift(RIGHT * 4.0)
            output_text = Text("PREDICTION", font_size=22, color=GOOD, weight=BOLD).move_to(output)
            self.play(Write(prompt), FadeIn(features), Create(model), FadeIn(model_text), Create(output), FadeIn(output_text), run_time=safe_time(tracker))
            arr_in = Arrow(features.get_right(), model.get_left(), color=RAW)
            arr_out = Arrow(model.get_right(), output.get_left(), color=GOOD)
            self.play(Create(arr_in), Create(arr_out), run_time=safe_time(tracker, cap=1.0))

        with self.voiceover(text="For a dog classifier, training examples show the model labelled Beagles and German Shepherds. The model adjusts its internal parameters to reduce mistakes on those examples.") as tracker:
            beagle = self.make_dog(BEAGLE=True).move_to(LEFT * 3.4 + DOWN * 1.55).scale(0.62)
            shepherd = self.make_dog(BEAGLE=False).move_to(LEFT * 1.8 + DOWN * 1.55).scale(0.62)
            b_label = Text("BEAGLE", font_size=16, color=GOOD).next_to(beagle, DOWN, buff=0.08)
            s_label = Text("SHEPHERD", font_size=16, color=ML).next_to(shepherd, DOWN, buff=0.08)
            self.play(FadeOut(VGroup(features, model, model_text, output, output_text, prompt, arr_in, arr_out)),
                      FadeIn(beagle), FadeIn(shepherd), FadeIn(b_label), FadeIn(s_label),
                      run_time=safe_time(tracker))
            network = self.simple_network()
            network.scale(0.58).move_to(RIGHT * 2.4 + DOWN * 0.4)
            self.play(FadeIn(network), run_time=safe_time(tracker, cap=1.0))
            self.play(LaggedStart(*[Indicate(node, color=LLM) for node in network[1]], lag_ratio=0.06), run_time=safe_time(tracker, cap=1.4))
        with self.voiceover(text="Now an unseen dog arrives. Our illustrative model predicts Beagle with eighty-seven percent confidence. This is a teaching example, not a validated prediction. Real performance depends on representative data and careful evaluation.") as tracker:
            unseen = self.make_dog(BEAGLE=True).scale(0.8).move_to(LEFT * 4.2 + UP * 1.2)
            pred = Text("PREDICTED: BEAGLE", font_size=27, color=GOOD, weight=BOLD).move_to(RIGHT * 2.4 + UP * 1.55)
            conf = Text("87% MODEL CONFIDENCE*", font_size=21, color=LLM).next_to(pred, DOWN, buff=0.2)
            self.play(FadeIn(unseen, shift=RIGHT), FadeIn(pred), FadeIn(conf), run_time=safe_time(tracker))
            self.play(Indicate(pred, color=GOOD), run_time=safe_time(tracker, cap=0.8))
        with self.voiceover(text="In supervised learning, examples have known labels. House-price prediction estimates a number, while spam classification predicts a category. The trained model then applies learned patterns to new inputs.") as tracker:
            flow_labels = ["FEATURES + LABELS", "TRAINING", "TRAINED MODEL", "PREDICTION"]
            flow = VGroup()
            for i, txt in enumerate(flow_labels):
                box = RoundedRectangle(width=2.5, height=1.0, corner_radius=0.12, color=ML, stroke_width=2)
                box.move_to([-4.5 + i * 3, -1.8, 0])
                flow.add(VGroup(box, Text(txt, font_size=16, color=WHITE, weight=BOLD).move_to(box)))
            self.play(FadeOut(VGroup(beagle, shepherd, b_label, s_label, network, unseen, pred, conf)), FadeIn(flow),
                      run_time=safe_time(tracker))
            spread(self, tracker, *[[Indicate(item[0], color=LLM)] for item in flow], use=0.9, floor=0.25)

        with self.voiceover(text="Unsupervised learning starts without target labels. A clustering algorithm can group customers with similar buying behavior. People still need to interpret what those groups mean and whether they are useful.") as tracker:
            points = VGroup()
            centers = [LEFT * 3 + UP * 0.6, ORIGIN + DOWN * 0.1, RIGHT * 3 + UP * 0.5]
            for i in range(45):
                cx = centers[i % 3]
                point = Dot(cx + np.array([random.uniform(-1, 1), random.uniform(-0.8, 0.8), 0]),
                            radius=0.055, color=[RAW, ML, LLM][i % 3])
                points.add(point)
            self.play(FadeOut(flow), FadeIn(points, lag_ratio=0.015), run_time=safe_time(tracker))
            self.play(LaggedStart(*[p.animate.scale(1.12) for p in points], lag_ratio=0.01),
                      run_time=safe_time(tracker, cap=1.4))

        with self.voiceover(text="Linear regression fits a line to estimate a continuous value. Logistic regression estimates class probabilities. Decision trees split data through rules, and random forests combine many trees.") as tracker:
            mini = VGroup(
                Text("LINEAR REGRESSION", font_size=19, color=RAW),
                Text("LOGISTIC REGRESSION", font_size=19, color=GOOD),
                Text("DECISION TREE", font_size=19, color=LLM),
                Text("RANDOM FOREST", font_size=19, color=ML),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT).shift(LEFT * 0.2)
            self.play(FadeOut(points), FadeIn(mini), run_time=safe_time(tracker))

        with self.voiceover(text="K-means groups points around cluster centers. Support vector machines seek a boundary that separates classes with a useful margin. No single algorithm is best for every problem.") as tracker:
            kmeans = VGroup(*[Dot(point=[random.uniform(-5, 0), random.uniform(-1.5, 1.5), 0], color=RAW)
                              for _ in range(16)])
            svm_line = Line(UP * 2 + RIGHT * 0.6, DOWN * 2 + RIGHT * 0.6, color=LLM, stroke_width=4)
            svm_title = Text("K-MEANS  •  SVM", font_size=22, color=LLM, weight=BOLD).to_edge(UP)
            self.play(FadeOut(mini), FadeIn(kmeans), Create(svm_line), FadeIn(svm_title),
                      run_time=safe_time(tracker))
        self.play(FadeOut(VGroup(kmeans, svm_line, svm_title)), run_time=0.5)

        # Focused ML concept animations. These are separate voiceover scenes,
        # not nested inside another voiceover tracker.
        self.fade_all(0.4)
        self.stinger("INSIDE THE MODELS", ML)
        self.ml_regression_gradient_descent()
        self.ml_decision_boundary()
        self.ml_kmeans()
        self.ml_train_test_split()
        self.ml_overfitting()
        self.ml_confusion_matrix()


        # SCENE 5 — DEEP LEARNING
        with self.voiceover(text="Images, speech, and language can contain complex patterns. Deep learning uses neural networks with multiple layers to learn useful representations from data, rather than relying only on hand-written rules.") as tracker:
            left_title = Text("COMPLEX INPUTS", font_size=26, color=DL, weight=BOLD).to_edge(UP)
            icons = VGroup(
                Text("IMAGE", font_size=23, color=RAW),
                Text("AUDIO", font_size=23, color=ANALYTICS),
                Text("LANGUAGE", font_size=23, color=LLM),
            ).arrange(DOWN, buff=0.6).shift(LEFT * 4)
            net = self.simple_network(layers=4, nodes_per_layer=4).scale(0.9).move_to(RIGHT * 2.0)
            self.play(Write(left_title), FadeIn(icons, lag_ratio=0.2), FadeIn(net), run_time=safe_time(tracker))
            self.play(LaggedStart(*[Indicate(n, color=DL) for n in net[1]], lag_ratio=0.03), run_time=safe_time(tracker, cap=1.6))
        with self.voiceover(text="A simplified network has an input layer, hidden layers, and an output layer. Signals move through connections, and nodes activate according to learned parameters. Actual architectures vary, but the layered idea is central.") as tracker:
            layer_labels = VGroup(
                Text("INPUT", font_size=16, color=RAW),
                Text("HIDDEN LAYERS", font_size=16, color=DL),
                Text("OUTPUT", font_size=16, color=GOOD),
            )
            layer_labels[0].move_to(LEFT * 4.3 + DOWN * 2.3)
            layer_labels[1].move_to(DOWN * 2.3)
            layer_labels[2].move_to(RIGHT * 4.3 + DOWN * 2.3)
            self.play(FadeIn(layer_labels), run_time=safe_time(tracker))
            for layer in net[1]:
                self.play(LaggedStart(*[Indicate(node, color=LLM) for node in layer], lag_ratio=0.03), run_time=0.35)
        with self.voiceover(text="For images, learned features may progress from edges to shapes and larger visual patterns. Speech models learn from audio signals, while language models learn representations that capture aspects of context.") as tracker:
            examples = VGroup(
                Text("PIXELS → EDGES → SHAPES", font_size=20, color=RAW),
                Text("WAVEFORM → SPEECH FEATURES", font_size=20, color=ANALYTICS),
                Text("TOKENS → CONTEXT", font_size=20, color=LLM),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(LEFT).shift(RIGHT * 0.3 + DOWN * 0.3)
            self.play(FadeOut(icons), FadeIn(examples), run_time=safe_time(tracker))
            self.play(LaggedStart(*[Indicate(x, color=WHITE) for x in examples], lag_ratio=0.2), run_time=safe_time(tracker, cap=1.5))
        with self.voiceover(text="Structured data fits a defined schema, like customer ID, age, purchases, and revenue. Images, audio, video, and free-form text are more complex to represent in a simple fixed table, though they can still be stored in databases.") as tracker:
            structured = RoundedRectangle(width=5.1, height=2.2, corner_radius=0.15, color=ANALYTICS, stroke_width=2).shift(LEFT * 3.1 + DOWN * 0.5)
            unstructured = RoundedRectangle(width=5.1, height=2.2, corner_radius=0.15, color=DL, stroke_width=2).shift(RIGHT * 3.1 + DOWN * 0.5)
            st = Text("CUSTOMER | AGE | PURCHASES | REVENUE", font_size=15, color=WHITE).move_to(structured)
            ut = Text("IMAGE  •  AUDIO  •  VIDEO  •  TEXT", font_size=18, color=WHITE).move_to(unstructured)
            self.play(FadeOut(VGroup(net, layer_labels, examples, left_title)), Create(structured), Create(unstructured), FadeIn(st), FadeIn(ut), run_time=safe_time(tracker))
        with self.voiceover(text="Deep learning is powerful, but it does not always beat simpler methods. The right choice depends on the task, data quality and quantity, compute, and performance requirements.") as tracker:
            caution = Text("MORE COMPLEX ≠ ALWAYS BETTER", font_size=30, color=LLM, weight=BOLD).to_edge(DOWN)
            self.play(FadeIn(caution), Indicate(structured, color=ANALYTICS), Indicate(unstructured, color=DL), run_time=safe_time(tracker))
        self.play(FadeOut(VGroup(structured, unstructured, st, ut, caution)), run_time=0.5)
        self.fade_all(0.4)
        self.dl_forward_pass()
        
        # SCENE 6 — TRANSFORMERS AND LLMS
        with self.voiceover(text="Consider this sentence: Data science helps us understand the world. A language model processes text as tokens, which are pieces of text such as words, parts of words, or punctuation.") as tracker:
            sentence = Text("Data science helps us understand the world.", font_size=34, color=WHITE)
            sentence.to_edge(UP, buff=0.75)
            tokens = VGroup(*[
                RoundedRectangle(width=w, height=0.7, corner_radius=0.1, color=LLM, stroke_width=2)
                for w in [1.2, 1.4, 1.2, 1.0, 1.45, 1.2, 1.2, 0.8]
            ])
            words = ["Data", "science", "helps", "us", "understand", "the", "world", "."]
            token_group = VGroup()
            for box, word in zip(tokens, words):
                token_group.add(VGroup(box, Text(word, font_size=16, color=LLM).move_to(box)))
            token_group.arrange(RIGHT, buff=0.08).scale(0.85).move_to(UP * 1.2)
            self.play(Write(sentence), run_time=safe_time(tracker))
            self.play(FadeOut(sentence), FadeIn(token_group, lag_ratio=0.06), run_time=safe_time(tracker))
        with self.voiceover(text="A Transformer uses attention mechanisms to help represent relationships between tokens. Highlight one token, then connect it to others with different strengths. These lines illustrate attention, not a complete explanation of model reasoning.") as tracker:
            focus = token_group[4]
            lines = VGroup()
            for i, token in enumerate(token_group):
                if i != 4:
                    lines.add(Line(focus.get_center(), token.get_center(), color=LLM, stroke_width=1 + (i % 3), stroke_opacity=0.2 + 0.18 * (i % 4)))
            self.play(Indicate(focus, color=WHITE), Create(lines, lag_ratio=0.08), run_time=safe_time(tracker))
            self.play(LaggedStart(*[Indicate(t[0], color=RAW) for t in token_group], lag_ratio=0.06), run_time=safe_time(tracker, cap=1.3))
        with self.voiceover(text="Many large language models learn during pretraining by predicting the next token from context. Training methods differ, and later stages may further shape how a model responds.") as tracker:
            self.play(FadeOut(lines), run_time=0.25)
            pipeline_labels = ["TEXT DATA", "TOKENIZE", "TRAIN", "LANGUAGE MODEL", "GENERATE"]
            pipeline = VGroup()
            for i, txt in enumerate(pipeline_labels):
                box = RoundedRectangle(width=2.15, height=0.95, corner_radius=0.12, color=LLM, stroke_width=2)
                box.move_to([-4.8 + i * 2.4, -0.65, 0])
                pipeline.add(VGroup(box, Text(txt, font_size=15, color=WHITE, weight=BOLD).move_to(box)))
            self.play(FadeOut(token_group), FadeIn(pipeline), run_time=safe_time(tracker))
            self.play(LaggedStart(*[Indicate(x[0], color=RAW) for x in pipeline], lag_ratio=0.15), run_time=safe_time(tracker, cap=1.5))
        with self.voiceover(text="For example: the cat sat on the blank. A model scores possible continuations and generates a token such as mat. The output can be useful, but language models can also produce errors or unsupported claims.") as tracker:
            prompt = Text("THE CAT SAT ON THE ...", font_size=31, color=WHITE, weight=BOLD).move_to(UP * 1.3)
            candidates = VGroup(*[
                Text(t, font_size=27, color=c, weight=BOLD)
                for t, c in [("MAT", GOOD), ("MOON", MUTED), ("BICYCLE", MUTED)]
            ]).arrange(RIGHT, buff=1.0).move_to(DOWN * 0.4)
            arrow = Arrow(UP * 0.2, DOWN * 0.1, color=LLM)
            self.play(FadeOut(pipeline), FadeIn(prompt), FadeIn(candidates), GrowArrow(arrow), run_time=safe_time(tracker))
            self.play(Indicate(candidates[0], color=GOOD), run_time=safe_time(tracker, cap=0.8))
        with self.voiceover(text="LLMs support assistants, summarization, translation, coding help, and question answering. LLMs are a specialized category of deep learning models, often built with Transformers. Not all Transformers are LLMs, and not all deep learning models are Transformers.") as tracker:
            apps = VGroup(*[
                Text(t, font_size=22, color=c)
                for t, c in [
                    ("ASSISTANTS", LLM), ("SUMMARIZATION", RAW), ("TRANSLATION", ANALYTICS),
                    ("CODING", ML), ("QUESTION ANSWERING", GOOD)
                ]
            ]).arrange_in_grid(rows=2, cols=3, buff=(0.55, 0.75)).move_to(DOWN * 1.55)
            self.play(FadeOut(VGroup(prompt, candidates, arrow)), FadeIn(apps), run_time=safe_time(tracker))
            self.play(LaggedStart(*[Indicate(a, color=WHITE) for a in apps], lag_ratio=0.12), run_time=safe_time(tracker, cap=1.4))
        self.play(FadeOut(apps), run_time=0.5)
        self.fade_all(0.4)
        self.llm_attention_heatmap()

        # SCENE 7 — THE BIG PICTURE
        with self.voiceover(text="Bring the pieces together. Data science is the broad landscape. Analytics helps us understand data, machine learning learns patterns, deep learning models complex relationships, and large language models bring powerful language capabilities into the picture.") as tracker:
            nodes = [
                ("DATA SCIENCE", RAW, [-4.5, 1.5, 0]),
                ("DATA ANALYTICS", ANALYTICS, [-1.5, 1.5, 0]),
                ("MACHINE LEARNING", ML, [1.5, 1.5, 0]),
                ("DEEP LEARNING", DL, [4.5, 1.5, 0]),
                ("LLMs", LLM, [4.5, -0.5, 0]),
            ]
            boxes = VGroup()
            for txt, color, pos in nodes:
                b = RoundedRectangle(width=2.5 if txt != "MACHINE LEARNING" else 2.8, height=1.0, corner_radius=0.12, color=color, stroke_width=2)
                b.move_to(pos)
                boxes.add(VGroup(b, Text(txt, font_size=15 if len(txt) > 14 else 18, color=color, weight=BOLD).move_to(b)))
            arrows = VGroup(
                Arrow(boxes[0][0].get_right(), boxes[1][0].get_left(), color=MUTED, buff=0.08),
                Arrow(boxes[1][0].get_right(), boxes[2][0].get_left(), color=MUTED, buff=0.08),
                Arrow(boxes[2][0].get_right(), boxes[3][0].get_left(), color=MUTED, buff=0.08),
                Arrow(boxes[3][0].get_bottom(), boxes[4][0].get_top(), color=MUTED, buff=0.08),
            )
            self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.15), run_time=safe_time(tracker))
            self.play(Create(arrows), run_time=safe_time(tracker, cap=1.1))
        with self.voiceover(text="Remember the sales chart, the dog classifier, the neural network, and the text tokens. They are different examples of how data can be organized, analyzed, and used to build systems that learn.") as tracker:
            ecosystem = VGroup(
                Text("SALES CHART", font_size=21, color=ANALYTICS),
                Text("DOG CLASSIFIER", font_size=21, color=GOOD),
                Text("NEURAL NETWORK", font_size=21, color=DL),
                Text("TEXT TOKENS", font_size=21, color=LLM),
            ).arrange(RIGHT, buff=0.45).scale(0.8).to_edge(DOWN, buff=0.65)
            self.play(FadeIn(ecosystem, shift=UP * 0.2), run_time=safe_time(tracker))
            self.play(LaggedStart(*[Indicate(e, color=WHITE) for e in ecosystem], lag_ratio=0.16), run_time=safe_time(tracker, cap=1.5))
        with self.voiceover(text="Data is the raw material. Analytics reveals patterns. Machine learning learns from them. Deep learning models complex relationships. LLMs bring powerful language capabilities into the picture.") as tracker:
            summary = Text("RAW DATA  →  INSIGHT  →  PREDICTION  →  LANGUAGE", font_size=25, color=WHITE, weight=BOLD).move_to(ORIGIN)
            self.play(FadeIn(summary, shift=UP * 0.2), run_time=safe_time(tracker))
            self.play(Indicate(summary, color=LLM), run_time=safe_time(tracker, cap=1.0))
        with self.voiceover(text="This is the big picture of data science.") as tracker:
            end = Text("DATA SCIENCE: THE BIG PICTURE", font_size=38, color=RAW, weight=BOLD).move_to(ORIGIN)
            self.play(FadeOut(VGroup(boxes, arrows, ecosystem, summary)), FadeIn(end), run_time=safe_time(tracker))
            self.play(end.animate.scale(1.06), run_time=safe_time(tracker, cap=0.8))
            self.play(FadeOut(end), run_time=safe_time(tracker, cap=0.8))

    @staticmethod
    def make_dog(BEAGLE=True):
        """Original simple vector dog illustration; no external image assets."""
        body_color = "#C58B55" if BEAGLE else "#8B7A66"
        body = Ellipse(width=1.55, height=0.72, color=body_color, fill_color=body_color, fill_opacity=1)
        head = Circle(radius=0.42, color=body_color, fill_color=body_color, fill_opacity=1).move_to(UP * 0.28 + RIGHT * 0.7)
        muzzle = Ellipse(width=0.55, height=0.32, color="#E8D2B5", fill_color="#E8D2B5", fill_opacity=1).move_to(RIGHT * 1.02 + UP * 0.1)
        ear = Ellipse(width=0.28 if BEAGLE else 0.18, height=0.62 if BEAGLE else 0.38,
                      color="#68452E", fill_color="#68452E", fill_opacity=1).move_to(RIGHT * 0.47 + UP * 0.18)
        legs = VGroup(*[
            Line([x, -0.25, 0], [x, -0.68, 0], color=body_color, stroke_width=6)
            for x in [-0.48, 0.1, 0.55]
        ])
        eye = Dot(RIGHT * 0.78 + UP * 0.34, radius=0.035, color="#07111F")
        tail = Line(LEFT * 0.75 + UP * 0.08, LEFT * 1.05 + UP * 0.36, color=body_color, stroke_width=5)
        dog = VGroup(tail, body, legs, head, ear, muzzle, eye)
        return dog

    @staticmethod
    def simple_network(layers=3, nodes_per_layer=4):
        x_positions = np.linspace(-2.1, 2.1, layers)
        layer_groups = VGroup()
        for x in x_positions:
            ys = np.linspace(-1.3, 1.3, nodes_per_layer)
            layer_groups.add(VGroup(*[
                Circle(radius=0.105, color=DL, fill_color="#13263C", fill_opacity=1, stroke_width=2).move_to([x, y, 0])
                for y in ys
            ]))
        edges = VGroup()
        for i in range(layers - 1):
            for a in layer_groups[i]:
                for b in layer_groups[i + 1]:
                    edges.add(Line(a.get_center(), b.get_center(), color=MUTED, stroke_width=0.7, stroke_opacity=0.45))
        return VGroup(edges, layer_groups)
