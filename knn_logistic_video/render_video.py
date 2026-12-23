"""Landscape Manim lesson: KNN Regression vs Logistic Regression.

Render from this folder with:
    manim -pqh render_video.py KNNvsLogistic

The scene uses short voiceover blocks. Each animation is deliberately limited to
part of its narration duration, leaving time for the viewer to read the screen.
"""
from manim import *
from manim_voiceover import VoiceoverScene
from edge_tts_service import EdgeTTSService, VOICE
import numpy as np
import pandas as pd
from data_and_models import build_data, fit_models, FEATURES

# Explicit 16:9 landscape output. These values override portrait settings from
# an older config file when this script is rendered.
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_width = 14.222
config.frame_height = 8.0
config.frame_rate = 30

BG = "#080D1B"
PANEL = "#121B30"
CYAN = "#39DDF2"
BLUE = "#538BFF"
GREEN = "#54E39A"
YELLOW = "#FFD166"
PINK = "#FF75B5"
WHITE = "#F4F7FB"
MUTED = "#A9B6CC"


class KNNvsLogistic(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        # Edge TTS male American English voice; requires internet access.
        # Synthesis errors are raised clearly; no voice fallback is used.
        self.set_speech_service(EdgeTTSService(voice=VOICE))

        df = build_data()
        knn, logistic, split, result = fit_models(df)
        X_train, X_test, yp_train, yp_test, ys_train, ys_test = split
        rng = np.random.default_rng(42)

        def text(s, size=24, color=WHITE, weight=NORMAL, font="Arial"):
            return Text(s, font=font, font_size=size, color=color, weight=weight)

        def heading(s, color=CYAN):
            return text(s, 34, color, BOLD).to_edge(UP, buff=0.38)

        def subtitle(s, size=22, color=WHITE):
            return text(s, size, color).move_to(ORIGIN)

        def panel(width, height, color=PANEL, stroke=CYAN):
            return RoundedRectangle(
                width=width, height=height, corner_radius=0.16,
                fill_color=color, fill_opacity=1, stroke_color=stroke,
                stroke_width=1.5,
            )

        def speak(narration, animate, fraction=0.68):
            """Keep the main visual action active through most of its narration."""
            with self.voiceover(text=narration) as tracker:
                anim_time = max(0.5, min(5.5, tracker.duration * fraction))
                animate(anim_time)
                self.wait(max(0, tracker.duration - anim_time))

        def clear(*mobjects):
            visible = [m for m in mobjects if m is not None]
            if visible:
                self.play(*[FadeOut(m, shift=0.08 * DOWN) for m in visible], run_time=0.35)

        def show_title(s):
            obj = heading(s)
            self.play(FadeIn(obj, shift=0.15 * DOWN), run_time=0.35)
            return obj

        # 1 — Hook
        h = show_title("CAN A COMPUTER LEARN FROM EXAMPLES?")
        roof = Polygon(LEFT * 0.95 + UP * 0.25, UP * 1.0, RIGHT * 0.95 + UP * 0.25,
                       color=CYAN, stroke_width=4).shift(LEFT * 2.6 + DOWN * 0.35)
        body = Square(side_length=1.55, color=CYAN, stroke_width=3).shift(LEFT * 2.6 + DOWN * 1.15)
        door = Rectangle(width=0.36, height=0.72, color=YELLOW, fill_opacity=0.6).move_to(body.get_center() + RIGHT * 0.38 + DOWN * 0.4)
        house = VGroup(roof, body, door)
        feature_card = panel(4.7, 2.45, PANEL, BLUE).shift(RIGHT * 2.55 + UP * 0.05)
        feature_lines = VGroup(
            text("AREA          120 m²", 24, CYAN),
            text("BEDROOMS     3", 24, BLUE),
            text("CITY DISTANCE 6 km", 21, GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(feature_card)
        question = text("PRICE  →  ?", 31, YELLOW, BOLD).to_edge(DOWN, buff=0.55)
        speak(
            "How can a computer learn from hundreds of houses and predict something about a house it has never seen? It studies examples, discovers patterns, and uses those patterns to make a prediction.",
            lambda t: self.play(Create(house), FadeIn(feature_card), FadeIn(feature_lines), Write(question), run_time=t),
        )
        clear(h, house, feature_card, feature_lines, question)

        # 2 — Data and scatter plot
        h = show_title("FIRST, LOOK AT THE DATA")
        axes = Axes(
            x_range=[40, 300, 60], y_range=[0, 450000, 100000],
            x_length=8.6, y_length=4.5,
            axis_config={"color": MUTED, "include_numbers": False, "stroke_width": 2},
        ).shift(LEFT * 1.0 + DOWN * 0.25)
        xlab = text("House area (square metres)", 18, CYAN).next_to(axes, DOWN, buff=0.18)
        ylab = text("Price in US dollars", 18, GREEN).rotate(PI / 2).next_to(axes, LEFT, buff=0.15)
        # Plot all 500 rows, but animate them in batches for a smooth render.
        dots = VGroup(*[
            Dot(axes.c2p(float(r.area_m2), float(r.house_price_usd)), radius=0.025,
                color=CYAN, fill_opacity=0.78)
            for r in df.itertuples()
        ])
        note_card = panel(3.3, 1.55).to_edge(RIGHT, buff=0.35).shift(UP * 0.4)
        note = VGroup(text("500 HOUSES", 25, YELLOW, BOLD), text("Synthetic teaching data", 17, WHITE),
                      text("Not real market records", 16, MUTED)).arrange(DOWN, buff=0.14).move_to(note_card)
        speak(
            "This lesson uses five hundred synthetic house records. Synthetic means generated for learning, not collected from a real housing market. Each dot represents one house. Bigger homes often cost more, but the spread tells us that area is not the only factor.",
            lambda t: self.play(Create(axes), FadeIn(xlab), FadeIn(ylab), FadeIn(note_card), FadeIn(note),
                                LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.0015), run_time=t),
            fraction=0.42,
        )
        clear(h, axes, xlab, ylab, dots, note_card, note)

        # 3 — Multiple features
        h = show_title("A HOUSE HAS MORE THAN ONE FEATURE")
        feature_names = ["Area", "Beds", "Distance", "Price"]
        corr = df[["area_m2", "bedrooms", "distance_to_city_km", "house_price_usd"]].corr().to_numpy()
        heatmap = VGroup()
        cell_size = 0.86
        for i in range(4):
            for j in range(4):
                v = float(corr[i, j])
                fill = GREEN if v > 0.45 else BLUE if v < -0.3 else "#25324B"
                r = RoundedRectangle(width=cell_size, height=cell_size, corner_radius=0.06,
                                     fill_color=fill, fill_opacity=0.25 + 0.65 * abs(v),
                                     stroke_color=BG, stroke_width=1)
                r.move_to([((j - 1.5) * 0.92 + 0.45), ((1.5 - i) * 0.92 - 0.1), 0])
                t = text(f"{v:+.2f}", 17, WHITE, BOLD).move_to(r)
                heatmap.add(VGroup(r, t))
        top_labels = VGroup(*[text(n, 17, CYAN).move_to([((i - 1.5) * 0.92 + 0.45), 2.0, 0]) for i, n in enumerate(feature_names)])
        side_labels = VGroup(*[text(n, 17, CYAN).move_to([-2.0, ((1.5 - i) * 0.92 - 0.1), 0]) for i, n in enumerate(feature_names)])
        expl_card = panel(4.0, 2.15).shift(RIGHT * 4.0 + DOWN * 0.1)
        expl = VGroup(text("Patterns can help.", 22, GREEN, BOLD), text("Correlation is not proof", 19, WHITE),
                      text("of cause and effect.", 19, WHITE)).arrange(DOWN, buff=0.2).move_to(expl_card)
        speak(
            "A house has several useful features: its area, number of bedrooms, and distance from the city. This heatmap shows how pairs of features move together. Correlation can reveal a pattern, but it does not prove that one feature causes another.",
            lambda t: self.play(LaggedStart(*[FadeIn(c) for c in heatmap], lag_ratio=0.025), FadeIn(top_labels),
                                FadeIn(side_labels), FadeIn(expl_card), FadeIn(expl), run_time=t),
        )
        clear(h, heatmap, top_labels, side_labels, expl_card, expl)

        # 4 — KNN intuition
        h = show_title("K-NEAREST NEIGHBORS: FIND SIMILAR HOUSES")
        rng2 = np.random.default_rng(7)
        cloud = VGroup(*[
            Dot([rng2.uniform(-4.8, 1.8), rng2.uniform(-1.9, 1.45), 0], radius=0.055,
                color=BLUE, fill_opacity=0.85)
            for _ in range(85)
        ])
        query = Star(n=5, outer_radius=0.18, inner_radius=0.08, color=YELLOW, fill_opacity=1).move_to([0.1, 0.0, 0])
        neighbors = sorted(cloud, key=lambda d: np.linalg.norm(d.get_center() - query.get_center()))[:5]
        links = VGroup(*[
            Line(query.get_center(), d.get_center(), color=YELLOW, stroke_width=2.2).set_opacity(0.78)
            for d in neighbors
        ])
        rings = VGroup(*[Circle(radius=0.16, color=GREEN, stroke_width=3).move_to(d) for d in neighbors])
        k_card = panel(3.35, 2.0).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.2)
        k_text = VGroup(text("K = 5", 32, YELLOW, BOLD), text("Five nearest", 20, WHITE),
                        text("training examples", 20, WHITE)).arrange(DOWN, buff=0.15).move_to(k_card)
        speak(
            "K nearest neighbors, usually shortened to K N N, looks for training examples that are most similar to a new case. K means the number of neighbors we use. Here, K equals five, so we highlight the five closest examples.",
            lambda t: self.play(
                FadeIn(cloud), FadeIn(query), FadeIn(k_card), FadeIn(k_text),
                LaggedStart(*[Create(line) for line in links], lag_ratio=0.09),
                LaggedStart(*[Create(r) for r in rings], lag_ratio=0.09),
                run_time=t,
            ),
        )
        clear(h, cloud, query, links, rings, k_card, k_text)

        # 5 — KNN regression result
        h = show_title("KNN REGRESSION: AVERAGE THE NEIGHBORS")
        price_list = result["knn_neighbor_prices_usd"]
        price_rows = VGroup(*[
            VGroup(Circle(radius=0.11, color=GREEN, fill_opacity=1), text(f"${p:,.0f}", 23, WHITE))
            .arrange(RIGHT, buff=0.22)
            for p in price_list
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(LEFT * 2.8 + UP * 0.1)
        avg = float(result["knn_prediction_usd"])
        calc_card = panel(5.2, 2.65, PANEL, GREEN).shift(RIGHT * 2.55 + DOWN * 0.05)
        formula = text("PREDICTION = MEAN PRICE", 21, CYAN, BOLD).move_to(calc_card.get_center() + UP * 0.65)
        answer = text(f"${avg:,.0f}", 39, YELLOW, BOLD).move_to(calc_card.get_center() + DOWN * 0.2)
        query_info = text("New house: 120 m²  •  3 bedrooms  •  6 km", 19, MUTED).to_edge(DOWN, buff=0.42)
        def animate_knn_average(t):
            self.play(LaggedStart(*[FadeIn(r, shift=0.16 * RIGHT) for r in price_rows], lag_ratio=0.12),
                      FadeIn(query_info), run_time=t * 0.42)
            self.play(FadeIn(calc_card, scale=0.92), FadeIn(formula), run_time=t * 0.22)
            self.play(GrowFromCenter(answer), Circumscribe(answer, color=YELLOW, fade_out=True), run_time=t * 0.36)

        speak(
            "For regression, K N N averages the target values of the five nearest training houses. Watch the five observed prices appear. The model calculates their mean and returns one estimated price for the new house.",
            animate_knn_average,
        )
        clear(h, price_rows, calc_card, formula, answer, query_info)

        # 6 — KNN code immediately follows the KNN explanation
        h = show_title("PUT KNN INTO PYTHON")
        knn_code_lines = [
            "knn = make_pipeline(",
            "    StandardScaler(),",
            "    KNeighborsRegressor(n_neighbors=5)",
            ")",
            "knn.fit(X_train, y_train)",
            "prediction = knn.predict(X_test)",
        ]
        knn_code = VGroup(*[
            text(line, 20, YELLOW if "n_neighbors" in line else WHITE, NORMAL, font="Consolas")
            for line in knn_code_lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        code_panel = panel(8.25, 3.45, "#0D1527", BLUE).shift(LEFT * 1.85 + DOWN * 0.05)
        knn_code.move_to(code_panel.get_center())
        side = panel(3.45, 2.55).shift(RIGHT * 4.35 + DOWN * 0.05)
        side_text = VGroup(
            text("K = 5", 31, YELLOW, BOLD),
            text("1. Scale features", 18, CYAN),
            text("2. Store examples", 18, WHITE),
            text("3. Average neighbors", 18, GREEN),
        ).arrange(DOWN, buff=0.2).move_to(side)
        code_lines_highlight = SurroundingRectangle(knn_code[2], color=YELLOW, buff=0.07, stroke_width=2)

        def animate_knn_code(t):
            self.play(FadeIn(code_panel), FadeIn(side), FadeIn(side_text), run_time=t * 0.2)
            self.play(LaggedStart(*[FadeIn(line, shift=0.08 * RIGHT) for line in knn_code], lag_ratio=0.08),
                      run_time=t * 0.48)
            self.play(Create(code_lines_highlight), Indicate(knn_code[2], color=YELLOW), run_time=t * 0.16)
            next_highlight = SurroundingRectangle(knn_code[4], color=GREEN, buff=0.07, stroke_width=2)
            self.play(ReplacementTransform(code_lines_highlight, next_highlight), Indicate(knn_code[4], color=GREEN),
                      run_time=t * 0.08)
            final_highlight = SurroundingRectangle(knn_code[5], color=PINK, buff=0.07, stroke_width=2)
            self.play(ReplacementTransform(next_highlight, final_highlight), Indicate(knn_code[5], color=PINK),
                      run_time=t * 0.08)
            self.remove(final_highlight)

        speak(
            "Now that we understand K N N, here is the code. StandardScaler puts features on comparable scales. n neighbors equals five, so K is five. Fit stores the scaled training examples, and predict finds nearby houses and averages their prices.",
            animate_knn_code,
        )
        clear(h, code_panel, knn_code, side, side_text)

        # 7 — Logistic regression concept
        h = show_title("LOGISTIC REGRESSION: ESTIMATE A PROBABILITY")
        left_card = panel(4.4, 2.65).shift(LEFT * 3.0 + DOWN * 0.05)
        right_card = panel(4.4, 2.65).shift(RIGHT * 3.0 + DOWN * 0.05)
        left_items = VGroup(text("FEATURES", 22, CYAN, BOLD), text("Area", 20), text("Bedrooms", 20), text("Distance", 20)).arrange(DOWN, buff=0.12).move_to(left_card)
        arrow = Arrow(left_card.get_right(), right_card.get_left(), color=YELLOW, stroke_width=4, buff=0.15)
        right_items = VGroup(text("PROBABILITY", 22, GREEN, BOLD), text("Will it sell", 21), text("within 30 days?", 21), text("0%  ─────  100%", 20, YELLOW)).arrange(DOWN, buff=0.16).move_to(right_card)
        speak(
            "Now the question changes. Instead of predicting a price, we want to estimate whether a house will sell within thirty days. Logistic Regression combines features into a score, then transforms that score into a probability between zero and one.",
            lambda t: self.play(FadeIn(left_card), FadeIn(left_items), GrowArrow(arrow), FadeIn(right_card), FadeIn(right_items), run_time=t),
        )
        clear(h, left_card, left_items, arrow, right_card, right_items)

        # 7 — Sigmoid curve, using axes and a plotted function
        h = show_title("THE SIGMOID TURNS A SCORE INTO A PROBABILITY")
        ax = Axes(x_range=[-5, 5, 2.5], y_range=[0, 1, 0.25], x_length=8.8, y_length=4.0,
                  axis_config={"color": MUTED, "include_numbers": False}).shift(LEFT * 0.8 + DOWN * 0.2)
        curve = ax.plot(lambda x: 1 / (1 + np.exp(-x)), x_range=[-5, 5], color=GREEN, stroke_width=5)
        xlab = text("Model score", 18, CYAN).next_to(ax, DOWN, buff=0.15)
        ylab = text("Probability", 18, GREEN).rotate(PI / 2).next_to(ax, LEFT, buff=0.15)
        card = panel(3.2, 1.6).to_edge(RIGHT, buff=0.35).shift(UP * 0.2)
        card_text = VGroup(text("OUTPUT", 18, MUTED), text("0 to 1", 31, YELLOW, BOLD), text("0% to 100%", 19, WHITE)).arrange(DOWN, buff=0.12).move_to(card)
        score = ValueTracker(-5.0)
        sig_dot = Dot(radius=0.105, color=YELLOW)
        sig_dot.add_updater(lambda m: m.move_to(ax.c2p(score.get_value(), 1 / (1 + np.exp(-score.get_value())))))
        sig_readout = always_redraw(lambda: text(
            f"score {score.get_value():+.1f}   →   P = {1 / (1 + np.exp(-score.get_value())):.2f}",
            21, YELLOW, BOLD).to_edge(DOWN, buff=0.55))

        def animate_sigmoid(t):
            self.play(Create(ax), FadeIn(xlab), FadeIn(ylab), FadeIn(card), FadeIn(card_text), run_time=t * 0.28)
            self.play(Create(curve), run_time=t * 0.28)
            self.add(sig_dot, sig_readout)
            self.play(score.animate.set_value(5.0), run_time=t * 0.44, rate_func=linear)
            sig_dot.clear_updaters()

        speak(
            "The sigmoid curve is the key idea. Watch the score move from negative to positive. Very low scores map close to zero, very high scores map close to one, and middle scores map to probabilities in between. The output is a probability, not a guaranteed outcome.",
            animate_sigmoid,
        )
        sig_dot.clear_updaters()
        self.remove(sig_dot, sig_readout)
        clear(h, ax, curve, xlab, ylab, card, card_text)

        # 8 — Actual probability and threshold
        h = show_title("A PROBABILITY IS NOT A GUARANTEE")
        p = float(result["logistic_probability"])
        bar_bg = RoundedRectangle(width=8.3, height=0.55, corner_radius=0.12,
                                  fill_color="#26334A", fill_opacity=1, stroke_width=0).shift(UP * 0.35)
        bar = RoundedRectangle(width=max(0.1, 8.15 * p), height=0.39, corner_radius=0.08,
                               fill_color=GREEN, fill_opacity=1, stroke_width=0)
        bar.align_to(bar_bg, LEFT).shift(RIGHT * 0.08)
        prob_label = text(f"Fitted model probability: {p:.1%}", 28, GREEN, BOLD).next_to(bar_bg, UP, buff=0.42)
        marker = DashedLine(bar_bg.get_left() + RIGHT * 4.15 + UP * 0.5,
                            bar_bg.get_left() + RIGHT * 4.15 + DOWN * 0.5, color=YELLOW, dash_length=0.08, stroke_width=3)
        threshold_label = text("50% example threshold", 19, YELLOW).next_to(bar_bg, DOWN, buff=0.35)
        outcome = text(f"Predicted class at 0.5: {result['logistic_class_at_0_5']}", 25, WHITE, BOLD).to_edge(DOWN, buff=0.48)
        speak(
            f"For our example house, the fitted Logistic Regression model estimates a {p:.0%} chance of selling within thirty days. This value comes from the trained model. It is an estimate, not a promise.",
            lambda t: self.play(FadeIn(bar_bg), GrowFromEdge(bar, LEFT), FadeIn(prob_label), run_time=t),
        )
        speak(
            "A common illustrative threshold is fifty percent. At or above the threshold, we predict class one; below it, class zero. In real applications, the threshold should reflect the cost of different mistakes.",
            lambda t: self.play(Create(marker), FadeIn(threshold_label), FadeIn(outcome), Indicate(marker, color=YELLOW), run_time=t),
        )
        clear(h, bar_bg, bar, prob_label, marker, threshold_label, outcome)

        # 9 — Logistic Regression code follows its visual explanation.
        h = show_title("THE PYTHON WORKFLOW: LOGISTIC REGRESSION")
        log_code_lines = [
            "logistic = make_pipeline(",
            "    StandardScaler(),",
            "    LogisticRegression(max_iter=1000)",
            ")",
            "logistic.fit(X_train, y_train)",
            "probability = logistic.predict_proba(X_test)[:, 1]",
        ]
        code_panel = panel(8.55, 3.45, "#0D1527", GREEN).shift(LEFT * 1.8 + DOWN * 0.05)
        code_text = VGroup(*[
            text(line, 19 if len(line) < 42 else 17, YELLOW if "max_iter" in line else WHITE,
                 NORMAL, font="Consolas")
            for line in log_code_lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(code_panel.get_center())
        side = panel(3.45, 2.55).shift(RIGHT * 4.35 + DOWN * 0.05)
        side_text = VGroup(
            text("Fit coefficients", 20, GREEN, BOLD),
            text("predict_proba", 19, CYAN),
            text("Column 1 = class 1", 17, WHITE),
            text("Sale within 30 days", 16, MUTED),
        ).arrange(DOWN, buff=0.18).move_to(side)
        log_hl = SurroundingRectangle(code_text[5], color=YELLOW, buff=0.07, stroke_width=2)

        def animate_logistic_code(t):
            self.play(FadeIn(code_panel), FadeIn(side), FadeIn(side_text), run_time=t * 0.22)
            self.play(LaggedStart(*[FadeIn(line, shift=0.08 * RIGHT) for line in code_text], lag_ratio=0.08),
                      run_time=t * 0.48)
            self.play(Create(log_hl), Indicate(code_text[4], color=GREEN), run_time=t * 0.15)
            final_log_hl = SurroundingRectangle(code_text[5], color=YELLOW, buff=0.07, stroke_width=2)
            self.play(ReplacementTransform(log_hl, final_log_hl), Indicate(code_text[5], color=YELLOW),
                      run_time=t * 0.15)
            self.remove(final_log_hl)

        speak(
            "For Logistic Regression, fit learns coefficients from the training labels. Predict proba returns a probability for each class. In this binary example, column one is the probability of class one, meaning sold within thirty days.",
            animate_logistic_code,
        )
        clear(h, code_panel, code_text, side, side_text)

        # 10 — Side-by-side comparison
        h = show_title("TWO MODELS, TWO DIFFERENT JOBS")
        left = panel(5.5, 3.8, PANEL, CYAN).shift(LEFT * 3.0 + DOWN * 0.05)
        right = panel(5.5, 3.8, PANEL, GREEN).shift(RIGHT * 3.0 + DOWN * 0.05)
        left_content = VGroup(text("KNN REGRESSION", 25, CYAN, BOLD), text("Question: what price?", 21, WHITE),
                              text("Uses nearby examples", 19, WHITE), text("Output: a dollar amount", 19, YELLOW)).arrange(DOWN, buff=0.28).move_to(left)
        right_content = VGroup(text("LOGISTIC REGRESSION", 22, GREEN, BOLD), text("Question: which class?", 21, WHITE),
                               text("Fits model coefficients", 19, WHITE), text("Output: probability", 19, YELLOW)).arrange(DOWN, buff=0.28).move_to(right)
        speak(
            "Remember the difference. K N N regression predicts a continuous value, such as a house price, by using nearby examples. Logistic Regression predicts a category by estimating a probability. K N N can also classify, and Logistic Regression can use multiple features.",
            lambda t: self.play(FadeIn(left), FadeIn(left_content), FadeIn(right), FadeIn(right_content), run_time=t),
        )
        clear(h, left, left_content, right, right_content)

        # 11 — Closing
        h = show_title("THE QUESTION GUIDES THE MODEL")
        q1 = text("KNN: Which examples are closest?", 26, CYAN, BOLD).shift(UP * 0.9)
        q2 = text("Logistic Regression: What is the probability?", 24, GREEN, BOLD).shift(UP * 0.05)
        closing_card = panel(9.2, 1.2, "#111B2E", YELLOW).shift(DOWN * 1.25)
        closing = text("Learn the data. Understand the model. Interpret the prediction.", 21, YELLOW, BOLD).move_to(closing_card)
        speak(
            "K N N asks, which training examples are closest to this one? Logistic Regression asks, what probability does the fitted model assign to this outcome? Machine learning is not magic. It learns patterns from examples. Understand the data, understand the model, and understand what its prediction means.",
            lambda t: self.play(Write(q1), FadeIn(q2, shift=0.12 * UP), FadeIn(closing_card), FadeIn(closing), run_time=t),
        )
        clear(h, q1, q2, closing_card, closing)

        final = text("KNN  VS  LOGISTIC REGRESSION", 38, CYAN, BOLD).move_to(UP * 0.35)
        final_sub = text("Two algorithms. Two kinds of prediction.", 23, WHITE).next_to(final, DOWN, buff=0.35)
        final_note = text("A beginner-friendly machine learning lesson", 17, MUTED).to_edge(DOWN, buff=0.45)
        speak(
            "K N N versus Logistic Regression. Two algorithms, two kinds of prediction. Thanks for learning with me.",
            lambda t: self.play(Write(final), FadeIn(final_sub), FadeIn(final_note), run_time=t),
        )
