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
from data_and_models import build_data, fit_models, FEATURES, CLF_FEATURES
from sklearn.metrics import log_loss
from sklearn.metrics import pairwise_distances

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
        X_train, X_test, Xc_train, Xc_test, yp_train, yp_test, ys_train, ys_test = split
        rng = np.random.default_rng(42)
        # The same fitted model drives the decision-boundary visualization.
        log_scaler = logistic.named_steps["standardscaler"]
        log_estimator = logistic.named_steps["logisticregression"]
        log_coef = log_estimator.coef_[0].copy()
        log_intercept = float(log_estimator.intercept_[0])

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

        def speak(narration, animate, fraction=0.82):
            """Use measured narration duration as the animation timing reference."""
            with self.voiceover(text=narration) as tracker:
                anim_time = max(0.5, tracker.duration * fraction)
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
            "How can a computer use hundreds of houses to predict the price of one it has never seen? It learns patterns from examples, then uses those patterns to make a prediction.",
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
            "These five hundred house records are synthetic: generated for learning, not collected from a real market. Each dot is one house. Larger homes often cost more, but area is not the only factor.",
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
            "We can describe a house by area, bedrooms, and distance from the city. This heatmap shows which features move together. Correlation reveals patterns; it does not prove cause and effect.",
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
        distance_card = panel(4.35, 2.55).to_edge(RIGHT, buff=0.25).shift(UP * 0.05)
        distance_title = text("EUCLIDEAN DISTANCE", 20, CYAN, BOLD).move_to(distance_card.get_center() + UP * 0.78)
        distance_formula = MathTex(
            r"d(\mathbf{x},\mathbf{y})=\sqrt{\sum_{i=1}^{n}(x_i-y_i)^2}",
            color=YELLOW,
        ).scale(0.54).move_to(distance_card.get_center() + UP * 0.12)
        distance_note = VGroup(
            text("Standardize features first", 17, WHITE, BOLD),
            text("Smaller distance = more similar", 15, GREEN),
            text("K = 5 nearest houses", 17, MUTED, BOLD),
        ).arrange(DOWN, buff=0.12).move_to(distance_card.get_center() + DOWN * 0.63)
        speak(
            "K nearest neighbors, or K N N, predicts from similar training examples instead of fitting one global equation. K is the number of neighbors used. We find similarity using Euclidean distance: subtract each feature, square each difference, add the squared differences, then take the square root. Because area, bedrooms, and city distance use different scales, we standardize the features first. Here, K equals five, so we highlight the five closest houses.",
            lambda t: self.play(
                FadeIn(cloud), FadeIn(query), FadeIn(distance_card), FadeIn(distance_title),
                Write(distance_formula), FadeIn(distance_note),
                LaggedStart(*[Create(line) for line in links], lag_ratio=0.09),
                LaggedStart(*[Create(r) for r in rings], lag_ratio=0.09),
                run_time=t,
            ),
        )
        # Compare K choices using the actual standardized training features.
        query_df = pd.DataFrame([{"area_m2": 120, "bedrooms": 3, "distance_to_city_km": 6.0}])[FEATURES]
        scaled_train = knn.named_steps["standardscaler"].transform(X_train)
        scaled_query = knn.named_steps["standardscaler"].transform(query_df)
        nearest_order = np.argsort(pairwise_distances(scaled_query, scaled_train)[0])
        k_values = [1, 5, 25]
        k_labels = []
        for kval in k_values:
            estimate = float(np.mean(yp_train.iloc[nearest_order[:kval]]))
            descriptor = "sensitive" if kval == 1 else ("balanced" if kval == 5 else "smoother")
            k_labels.append(VGroup(
                panel(3.15, 1.0, PANEL, YELLOW if kval == 5 else BLUE),
                text(f"K = {kval}  •  ${estimate:,.0f}", 20, YELLOW if kval == 5 else WHITE, BOLD),
                text(descriptor, 15, MUTED),
            ))
            k_labels[-1][1].move_to(k_labels[-1][0].get_center() + UP * 0.12)
            k_labels[-1][2].move_to(k_labels[-1][0].get_center() + DOWN * 0.25)
        k_row = VGroup(*k_labels).arrange(RIGHT, buff=0.18).move_to(DOWN * 2.55 + LEFT * 0.4)
        with self.voiceover(text="Changing K changes the estimate. K equals one is sensitive to a single example; five averages more evidence; twenty-five usually smooths the result but can blur local patterns. Choose K using validation data.") as tracker:
            self.play(FadeOut(distance_card), FadeOut(distance_title), FadeOut(distance_formula),
                      FadeOut(distance_note), FadeOut(links), FadeOut(rings),
                      LaggedStart(*[FadeIn(card, shift=UP * 0.12) for card in k_row], lag_ratio=0.14),
                      run_time=max(1.0, min(4.8, tracker.duration * 0.6)))
            self.wait(max(0, tracker.duration - min(4.8, tracker.duration * 0.6)))
        clear(h, cloud, query, links, rings, distance_card, distance_title, distance_formula, distance_note, k_row)

        # 5 — KNN regression result
        h = show_title("AFTER FINDING NEIGHBORS: PREDICT THE PRICE")
        price_list = result["knn_neighbor_prices_usd"]
        query_df_for_table = pd.DataFrame([{"area_m2": 120, "bedrooms": 3, "distance_to_city_km": 6.0}])[FEATURES]
        knn_scaler = knn.named_steps["standardscaler"]
        scaled_train_for_table = knn_scaler.transform(X_train)
        scaled_query_for_table = knn_scaler.transform(query_df_for_table)
        distances_for_table = pairwise_distances(scaled_query_for_table, scaled_train_for_table)[0]
        nearest_for_table = np.argsort(distances_for_table)[:5]
        col_x = [-5.65, -4.55, -3.5, -2.45, -1.35, -0.15]
        headers = ["#", "Area", "Beds", "Km", "Scaled dist.", "Price (USD)"]
        table_header = VGroup(*[
            text(v, 14 if i >= 4 else 15, CYAN, BOLD).move_to([col_x[i], 2.28, 0])
            for i, v in enumerate(headers)
        ])
        table_rule = Line([-6.05, 1.98, 0], [0.55, 1.98, 0], color=BLUE, stroke_width=1.5)
        query_row = VGroup(*[
            text(v, 14, YELLOW, BOLD).move_to([col_x[i], 1.65, 0])
            for i, v in enumerate(["Q", "120", "3", "6.0", "—", "?"])
        ])
        neighbor_rows = []
        for row_num, k in enumerate(nearest_for_table, start=1):
            record = X_train.iloc[int(k)]
            values = [str(row_num), f"{record['area_m2']:.0f}", f"{record['bedrooms']:.0f}",
                      f"{record['distance_to_city_km']:.1f}", f"{distances_for_table[k]:.2f}",
                      f"${yp_train.iloc[int(k)]:,.0f}"]
            y_pos = 1.05 - (row_num - 1) * 0.52
            color = GREEN if row_num <= 5 else WHITE
            row_group = VGroup(*[
                text(v, 13 if i >= 4 else 14, GREEN if i == 5 else WHITE).move_to([col_x[i], y_pos, 0])
                for i, v in enumerate(values)
            ])
            neighbor_rows.append(row_group)
        price_rows = VGroup(*neighbor_rows)
        avg = float(result["knn_prediction_usd"])
        calc_card = panel(5.2, 2.65, PANEL, GREEN).shift(RIGHT * 2.95 + DOWN * 0.05)
        formula = MathTex(r"\hat{y}=\frac{1}{K}\sum_{i=1}^{K}y_i", color=CYAN).scale(0.92).move_to(calc_card.get_center() + UP * 0.72)
        prices_expression = "(" + " + ".join(f"{p:,.0f}" for p in price_list) + ") / 5"
        numeric_calc = text(prices_expression, 14, WHITE).move_to(calc_card.get_center() + UP * 0.05)
        if numeric_calc.width > 4.65:
            numeric_calc.scale_to_fit_width(4.65)
        answer = text(f"${avg:,.0f}", 39, YELLOW, BOLD).move_to(calc_card.get_center() + DOWN * 0.55)
        query_info = text("New house: 120 m²  •  3 bedrooms  •  6 km", 19, MUTED).to_edge(DOWN, buff=0.42)
        def animate_knn_average(t):
            self.play(FadeIn(table_header), Create(table_rule), FadeIn(query_row),
                      LaggedStart(*[FadeIn(r, shift=0.12 * RIGHT) for r in price_rows], lag_ratio=0.12),
                      FadeIn(query_info), run_time=t * 0.35)
            self.play(FadeIn(calc_card, scale=0.92), Write(formula), run_time=t * 0.25)
            self.play(FadeIn(numeric_calc, shift=UP * 0.08), run_time=t * 0.12)
            self.play(GrowFromCenter(answer), Circumscribe(answer, color=YELLOW, fade_out=True), run_time=t * 0.28)

        speak(
            "Euclidean distance tells us which houses are nearest; it does not itself produce the price. For K N N regression, we then average the prices of the five nearest houses. This second formula is y hat equals one over K times the sum of the neighbor prices. Watch the five values, their average, and the prediction.",
            animate_knn_average,
        )
        clear(h, table_header, table_rule, query_row, price_rows, calc_card, formula, numeric_calc, answer, query_info)

        # 6 — KNN code immediately follows the KNN explanation
        h = show_title("PUT KNN INTO PYTHON")
        knn_code_lines = [
            "from sklearn.pipeline import make_pipeline",
            "from sklearn.preprocessing import StandardScaler",
            "from sklearn.neighbors import KNeighborsRegressor",
            "",
            "knn = make_pipeline(",
            "    StandardScaler(),",
            "    KNeighborsRegressor(n_neighbors=5)",
            ")",
            "knn.fit(X_train, y_train)",
            "prediction = knn.predict(X_test)",
        ]
        knn_code = VGroup(*[
            (Rectangle(width=0.01, height=0.18, stroke_opacity=0, fill_opacity=0) if not line else
             text(line, 16 if len(line) > 36 else 17,
                  YELLOW if "n_neighbors" in line else (GREEN if ".fit(" in line or ".predict(" in line else WHITE),
                  NORMAL, font="Consolas"))
            for line in knn_code_lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.09)
        code_panel = panel(8.75, 4.15, "#0D1527", BLUE).shift(LEFT * 1.8 + DOWN * 0.05)
        knn_code.move_to(code_panel.get_center())
        mini_ax = Axes(x_range=[40, 300, 130], y_range=[0, 450000, 225000], x_length=3.55, y_length=2.25,
                       axis_config={"color": MUTED, "include_numbers": False, "stroke_width": 1.4}).shift(RIGHT * 4.45 + UP * 0.35)
        mini_df = df.sample(n=120, random_state=42)
        mini_dots = VGroup(*[
            Dot(mini_ax.c2p(float(r.area_m2), float(r.house_price_usd)), radius=0.018,
                color=BLUE, fill_opacity=0.7) for r in mini_df.itertuples()
        ])
        mini_query = Star(n=5, outer_radius=0.13, inner_radius=0.055, color=YELLOW, fill_opacity=1).move_to(
            mini_ax.c2p(120, avg))
        mini_xlabel = text("Area (m²)", 13, CYAN).next_to(mini_ax, DOWN, buff=0.08)
        mini_ylabel = text("Price (USD)", 13, GREEN).rotate(PI / 2).next_to(mini_ax, LEFT, buff=0.08)
        mini_note = panel(4.1, 0.72, PANEL, BLUE).move_to(RIGHT * 4.45 + DOWN * 2.0)
        mini_note_text = text("Scale  →  fit  →  5 neighbors  →  average", 15, WHITE, BOLD).move_to(mini_note)
        code_lines_highlight = SurroundingRectangle(knn_code[6], color=YELLOW, buff=0.07, stroke_width=2)

        def animate_knn_code(t):
            self.play(FadeIn(code_panel), Create(mini_ax), FadeIn(mini_xlabel), FadeIn(mini_ylabel),
                      LaggedStart(*[FadeIn(d) for d in mini_dots], lag_ratio=0.001),
                      FadeIn(mini_query), FadeIn(mini_note), FadeIn(mini_note_text), run_time=t * 0.2)
            self.play(LaggedStart(*[FadeIn(line, shift=0.08 * RIGHT) for line in knn_code], lag_ratio=0.08),
                      run_time=t * 0.48)
            self.play(Create(code_lines_highlight), Indicate(knn_code[6], color=YELLOW), run_time=t * 0.16)
            next_highlight = SurroundingRectangle(knn_code[8], color=GREEN, buff=0.07, stroke_width=2)
            self.play(ReplacementTransform(code_lines_highlight, next_highlight), Indicate(knn_code[8], color=GREEN),
                      run_time=t * 0.08)
            final_highlight = SurroundingRectangle(knn_code[9], color=PINK, buff=0.07, stroke_width=2)
            self.play(ReplacementTransform(next_highlight, final_highlight), Indicate(knn_code[9], color=PINK),
                      run_time=t * 0.08)
            self.remove(final_highlight)

        speak(
            "Here is the scikit-learn workflow. StandardScaler puts features on comparable scales; n neighbors equals five, so K is five. Fit learns from the training examples, and predict estimates the price.",
            animate_knn_code,
        )
        clear(h, code_panel, knn_code, mini_ax, mini_dots, mini_query, mini_xlabel, mini_ylabel, mini_note, mini_note_text)

        # 7 — Preserve the original visual distinction between fit and predict.
        h = show_title("FIT STORES EXAMPLES. PREDICT SEARCHES.")
        store_panel = panel(6.0, 3.35, PANEL, BLUE).shift(LEFT * 2.45 + DOWN * 0.1)
        store_label = text("TRAINING EXAMPLES", 19, CYAN, BOLD).move_to(store_panel.get_top() + DOWN * 0.32)
        store_rng = np.random.default_rng(17)
        store_dots = VGroup(*[
            Dot([store_rng.uniform(-5.0, 0.05), store_rng.uniform(-1.15, 1.1), 0],
                radius=0.045, color=BLUE, fill_opacity=0.9)
            for _ in range(100)
        ])
        store_targets = [[store_rng.uniform(-5.05, 0.05), store_rng.uniform(-1.15, 0.75), 0] for _ in store_dots]
        fit_tag = panel(2.65, 0.82, PANEL, CYAN).move_to(RIGHT * 4.15 + UP * 1.0)
        fit_tag_text = text("fit()  •  learn from data", 16, CYAN, BOLD).move_to(fit_tag)
        predict_tag = panel(2.65, 0.82, PANEL, YELLOW).move_to(RIGHT * 4.15 + DOWN * 0.65)
        predict_tag_text = text("predict()  •  find neighbors", 15, YELLOW, BOLD).move_to(predict_tag)
        query_star = Star(n=5, outer_radius=0.2, inner_radius=0.085, color=YELLOW, fill_opacity=1).move_to(RIGHT * 4.2 + DOWN * 1.75)
        query_label = text("new house", 16, YELLOW).next_to(query_star, DOWN, buff=0.12)
        pulse = Circle(radius=0.22, color=YELLOW, stroke_width=3).move_to(query_star)
        def animate_store_predict(t):
            self.play(FadeIn(store_panel), FadeIn(store_label), FadeIn(store_dots),
                      FadeIn(fit_tag), FadeIn(fit_tag_text), FadeIn(predict_tag), FadeIn(predict_tag_text),
                      FadeIn(query_star), FadeIn(query_label), run_time=t * 0.22)
            self.play(LaggedStart(*[dot.animate.move_to(target) for dot, target in zip(store_dots, store_targets)],
                                  lag_ratio=0.002), run_time=t * 0.43)
            self.play(query_star.animate.move_to([0.15, -0.05, 0]), query_label.animate.move_to([0.15, -0.42, 0]),
                      run_time=t * 0.2)
            self.play(GrowFromCenter(pulse), run_time=t * 0.06)
            self.play(pulse.animate.scale(8).set_opacity(0), run_time=t * 0.09)
        speak(
            "Fit stores the scaled examples and their known answers. K N N does not need one fixed global equation: predict compares a new house with stored examples, finds the nearest neighbors, and combines their answers.",
            animate_store_predict,
        )
        clear(h, store_panel, store_label, store_dots, fit_tag, fit_tag_text, predict_tag, predict_tag_text,
              query_star, query_label, pulse)

        # 8 — KNN fitting and scaling details from the original storyboard.
        h = show_title("WHY FEATURE SCALING MATTERS")
        raw_title = text("RAW FEATURE RANGES", 21, YELLOW, BOLD).move_to(UP * 2.25)
        area_label = text("Area: 45–280 m²", 18, CYAN).move_to(LEFT * 3.2 + UP * 1.15)
        dist_label = text("Distance: 0–28 km", 18, PINK).move_to(LEFT * 3.2 + DOWN * 0.05)
        area_bar = RoundedRectangle(width=6.0, height=0.48, corner_radius=0.08, fill_color=CYAN,
                                    fill_opacity=0.85, stroke_width=0).move_to(RIGHT * 1.15 + UP * 1.15)
        dist_bar = RoundedRectangle(width=0.72, height=0.48, corner_radius=0.08, fill_color=PINK,
                                    fill_opacity=0.85, stroke_width=0).align_to(area_bar, LEFT).move_to(
                                        area_bar.get_left() + RIGHT * 0.36 + DOWN * 1.2)
        scale_formula = MathTex(r"z=\frac{x-\mu}{\sigma}", color=YELLOW).scale(1.05).move_to(DOWN * 1.25)
        scaled_title = text("AFTER STANDARDIZATION", 20, GREEN, BOLD).move_to(DOWN * 2.35)
        scaled_area = RoundedRectangle(width=3.0, height=0.38, corner_radius=0.07, fill_color=CYAN,
                                       fill_opacity=0.85, stroke_width=0).move_to(LEFT * 1.0 + DOWN * 2.95)
        scaled_dist = RoundedRectangle(width=3.0, height=0.38, corner_radius=0.07, fill_color=PINK,
                                       fill_opacity=0.85, stroke_width=0).move_to(RIGHT * 2.3 + DOWN * 2.95)
        def animate_scaling(t):
            self.play(FadeIn(raw_title), FadeIn(area_label), FadeIn(dist_label), GrowFromEdge(area_bar, LEFT),
                      GrowFromEdge(dist_bar, LEFT), run_time=t * 0.32)
            self.play(Write(scale_formula), run_time=t * 0.2)
            self.play(Transform(area_bar, scaled_area), Transform(dist_bar, scaled_dist), FadeIn(scaled_title),
                      run_time=t * 0.28)
        speak(
            "K N N relies on distance, so units matter. Area spans hundreds of square metres while distance spans only a few dozen kilometres; without scaling, area may dominate. StandardScaler uses z equals x minus the training mean, divided by the training standard deviation. Fit it on training data only, then transform new data.",
            animate_scaling,
        )
        clear(h, raw_title, area_label, dist_label, area_bar, dist_bar, scale_formula, scaled_title, scaled_area, scaled_dist)

        # 9 — Logistic Regression begins with the requested animated class scatter plot.
        h = show_title("LOGISTIC REGRESSION: WILL THE HOUSE SELL?")
        clf_axes = Axes(
            x_range=[0, 28, 7], y_range=[0, 450000, 100000],
            x_length=7.8, y_length=4.25,
            axis_config={"color": MUTED, "include_numbers": False, "stroke_width": 2},
        ).shift(LEFT * 1.45 + DOWN * 0.35)
        clf_xlab = text("Distance to city (km)", 18, CYAN).next_to(clf_axes, DOWN, buff=0.18)
        clf_ylab = text("House price (USD)", 18, GREEN).rotate(PI / 2).next_to(clf_axes, LEFT, buff=0.16)
        sold_dots = VGroup(*[
            Dot(clf_axes.c2p(float(r.distance_to_city_km), float(r.house_price_usd)), radius=0.028,
                color=GREEN, fill_opacity=0.8)
            for r in df.itertuples() if int(r.sold_within_30_days) == 1
        ])
        not_sold_dots = VGroup(*[
            Dot(clf_axes.c2p(float(r.distance_to_city_km), float(r.house_price_usd)), radius=0.028,
                color=PINK, fill_opacity=0.8)
            for r in df.itertuples() if int(r.sold_within_30_days) == 0
        ])
        legend = VGroup(
            VGroup(Dot(radius=0.07, color=GREEN), text("Sold within 30 days", 17, GREEN)).arrange(RIGHT, buff=0.12),
            VGroup(Dot(radius=0.07, color=PINK), text("Not sold in 30 days", 17, PINK)).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24).to_edge(RIGHT, buff=0.35).shift(UP * 1.0)
        classify_card = panel(3.3, 1.55, PANEL, GREEN).to_edge(RIGHT, buff=0.3).shift(DOWN * 1.1)
        classify_text = VGroup(text("CLASSIFICATION", 18, YELLOW, BOLD),
                               text("Output: probability", 18, WHITE),
                               text("then a class label", 17, WHITE)).arrange(DOWN, buff=0.12).move_to(classify_card)
        speak(
            "Now we ask a different question: will the house sell within thirty days? Green dots sold; pink dots did not. The classes overlap, so we need a probability-based classifier rather than a perfect dividing line.",
            lambda t: self.play(Create(clf_axes), FadeIn(clf_xlab), FadeIn(clf_ylab),
                                LaggedStart(*[FadeIn(d) for d in sold_dots], lag_ratio=0.001),
                                LaggedStart(*[FadeIn(d) for d in not_sold_dots], lag_ratio=0.001),
                                FadeIn(legend), FadeIn(classify_card), FadeIn(classify_text), run_time=t),
            fraction=0.56,
        )
        clear(h, clf_axes, clf_xlab, clf_ylab, sold_dots, not_sold_dots, legend, classify_card, classify_text)

        # 10 — Linear score + sigmoid formula, with a moving point.
        h = show_title("THE FORMULA: SCORE → PROBABILITY")
        score_formula = MathTex(r"z=\beta_0+\beta_1x_1+\cdots+\beta_px_p", color=CYAN).scale(0.82).move_to(UP * 2.55)
        sigmoid_formula = MathTex(r"P(Y=1\mid X)=\frac{1}{1+e^{-z}}", color=YELLOW).scale(0.9).move_to(UP * 1.72)
        if score_formula.width > 8.0: score_formula.scale_to_fit_width(8.0)
        if sigmoid_formula.width > 6.6: sigmoid_formula.scale_to_fit_width(6.6)
        ax = Axes(x_range=[-5, 5, 2.5], y_range=[0, 1, 0.25], x_length=8.2, y_length=3.1,
                  axis_config={"color": MUTED, "include_numbers": False}).shift(LEFT * 0.55 + DOWN * 1.0)
        curve = ax.plot(lambda x: 1 / (1 + np.exp(-x)), x_range=[-5, 5], color=GREEN, stroke_width=5)
        xlab = text("Linear score z", 17, CYAN).next_to(ax, DOWN, buff=0.12)
        ylab = text("Probability", 17, GREEN).rotate(PI / 2).next_to(ax, LEFT, buff=0.12)
        score = ValueTracker(-5.0)
        sig_dot = Dot(radius=0.105, color=YELLOW)
        sig_dot.add_updater(lambda m: m.move_to(ax.c2p(score.get_value(), 1 / (1 + np.exp(-score.get_value())))))
        sig_readout = always_redraw(lambda: text(
            f"z = {score.get_value():+.1f}   →   P = {1 / (1 + np.exp(-score.get_value())):.2f}",
            20, YELLOW, BOLD).to_edge(DOWN, buff=0.42))

        def animate_sigmoid(t):
            self.play(Write(score_formula), Write(sigmoid_formula), run_time=t * 0.24)
            self.play(Create(ax), FadeIn(xlab), FadeIn(ylab), run_time=t * 0.16)
            self.play(Create(curve), run_time=t * 0.22)
            self.add(sig_dot, sig_readout)
            self.play(score.animate.set_value(5.0), run_time=t * 0.38, rate_func=linear)
            sig_dot.clear_updaters()

        speak(
            "Logistic Regression combines features into a linear score, then applies the sigmoid. Unlike ordinary linear regression, this keeps the output between zero and one instead of allowing impossible probabilities below zero or above one. Watch negative scores map low and positive scores map high.",
            animate_sigmoid,
        )
        sig_dot.clear_updaters()
        self.remove(sig_dot, sig_readout)
        clear(h, score_formula, sigmoid_formula, ax, curve, xlab, ylab)

        # 11 — Show how fitting adjusts the boundary and reduces logistic loss.
        h = show_title("HOW LOGISTIC REGRESSION LEARNS")
        fit_axes = Axes(x_range=[0, 28, 7], y_range=[0, 450000, 100000], x_length=7.8, y_length=4.0,
                        axis_config={"color": MUTED, "include_numbers": False, "stroke_width": 2}).shift(LEFT * 1.45 + DOWN * 0.55)
        fit_xlab = text("Distance to city (km)", 17, CYAN).next_to(fit_axes, DOWN, buff=0.14)
        fit_ylab = text("House price (USD)", 17, GREEN).rotate(PI / 2).next_to(fit_axes, LEFT, buff=0.12)
        fit_sold = VGroup(*[
            Dot(fit_axes.c2p(float(r.distance_to_city_km), float(r.house_price_usd)), radius=0.026,
                color=GREEN if int(r.sold_within_30_days) == 1 else PINK, fill_opacity=0.72)
            for r in df.itertuples()
        ])
        # Genuine gradient-descent snapshots on standardized training features.
        # The final transition then switches to the fitted scikit-learn model.
        Xstd = log_scaler.transform(Xc_train)
        ybin = np.asarray(ys_train, dtype=float)
        w_gd = np.zeros(Xstd.shape[1], dtype=float)
        b_gd = 0.0
        fit_snapshots = []
        snapshot_iters = {0, 1, 5, 10, 20, 40}
        learning_rate = 1.0
        for iteration in range(41):
            zvals = np.clip(Xstd @ w_gd + b_gd, -35, 35)
            probs = 1 / (1 + np.exp(-zvals))
            clipped = np.clip(probs, 1e-7, 1 - 1e-7)
            loss_val = float(-np.mean(ybin * np.log(clipped) + (1 - ybin) * np.log(1 - clipped))
                             + np.sum(w_gd * w_gd) / (2 * len(ybin)))
            if iteration in snapshot_iters:
                fit_snapshots.append((iteration, w_gd.copy(), float(b_gd), loss_val))
            grad_w = Xstd.T @ (probs - ybin) / len(ybin) + w_gd / len(ybin)
            grad_b = float(np.mean(probs - ybin))
            w_gd -= learning_rate * grad_w
            b_gd -= learning_rate * grad_b

        def boundary_from_params(weights, intercept, offset=0.0):
            ds = np.linspace(0, 28, 120)
            prices = []
            for dist in ds:
                dist_z = (dist - log_scaler.mean_[0]) / log_scaler.scale_[0]
                # Logistic Regression uses distance and price, as in the original plot.
                if abs(weights[1]) < 1e-8:
                    price = 200000.0
                else:
                    price_z = (offset - intercept - weights[0] * dist_z) / weights[1]
                    price = log_scaler.mean_[1] + log_scaler.scale_[1] * price_z
                prices.append(price)
            return ds, np.asarray(prices)

        def make_boundary(weights, intercept, color=YELLOW, offset=0.0, dashed=False):
            ds, prices = boundary_from_params(weights, intercept, offset=offset)
            pts = [fit_axes.c2p(float(d), float(price)) for d, price in zip(ds, prices)
                   if np.isfinite(price) and 0 <= price <= 450000]
            if len(pts) < 2:
                base = Line(fit_axes.c2p(0, 200000), fit_axes.c2p(28, 200000), color=color, stroke_width=4)
            else:
                base = VMobject(color=color, stroke_width=3.5).set_points_as_corners(pts)
            return DashedVMobject(base, num_dashes=24) if dashed else base

        initial_boundary = make_boundary(fit_snapshots[0][1], fit_snapshots[0][2], BLUE)
        loss_formula = MathTex(r"L=-\frac{1}{N}\sum_{i=1}^{N}[y_i\log(p_i)+(1-y_i)\log(1-p_i)]", color=WHITE).scale(0.55)
        if loss_formula.width > 4.2: loss_formula.scale_to_fit_width(4.2)
        loss_formula.move_to(RIGHT * 4.35 + UP * 2.1)
        loss_label = text("LOG LOSS", 20, YELLOW, BOLD).move_to(RIGHT * 4.35 + UP * 3.0)
        iter_label = text("gradient descent: iteration 0", 16, CYAN).move_to(RIGHT * 4.35 + UP * 0.85)
        loss_value = text(f"loss = {fit_snapshots[0][3]:.3f}", 19, YELLOW).move_to(RIGHT * 4.35 + UP * 0.25)
        slice_note = text("2D classifier: distance + price", 15, MUTED).move_to(RIGHT * 4.35 + DOWN * 0.55)
        with self.voiceover(text="Gradient descent adjusts coefficients so probabilities better match the training labels. The loss formula penalizes wrong probabilities. Watch the boundary move as loss falls. This plot uses the two classification features: distance to the city and house price.") as tracker:
            first_run = max(1.0, min(4.0, tracker.duration * 0.38))
            self.play(Create(fit_axes), FadeIn(fit_xlab), FadeIn(fit_ylab), FadeIn(fit_sold),
                      Write(loss_formula), FadeIn(loss_label), FadeIn(iter_label), FadeIn(loss_value), FadeIn(slice_note),
                      Create(initial_boundary), run_time=first_run)
            current = initial_boundary
            for iteration, weights, intercept, loss_val in fit_snapshots[1:]:
                new_boundary = make_boundary(weights, intercept, BLUE)
                new_iter = text(f"gradient descent: iteration {iteration}", 16, CYAN).move_to(iter_label)
                new_loss = text(f"loss = {loss_val:.3f}", 19, YELLOW).move_to(loss_value)
                self.play(ReplacementTransform(current, new_boundary),
                          ReplacementTransform(iter_label, new_iter), ReplacementTransform(loss_value, new_loss),
                          run_time=0.32)
                current, iter_label, loss_value = new_boundary, new_iter, new_loss
            # Show the actual final fitted scikit-learn boundary, as in the original storyboard.
            fitted_boundary = make_boundary(log_coef, log_intercept, YELLOW)
            fitted_loss = float(log_loss(ybin, logistic.predict_proba(Xc_train)[:, 1], labels=[0, 1]))
            fitted_iter = text("final fitted model (scikit-learn)", 15, GREEN).move_to(iter_label)
            fitted_loss_text = text(f"training log loss = {fitted_loss:.3f}", 16, YELLOW).move_to(loss_value)
            self.play(ReplacementTransform(current, fitted_boundary),
                      ReplacementTransform(iter_label, fitted_iter),
                      ReplacementTransform(loss_value, fitted_loss_text), run_time=0.32)
            current, iter_label, loss_value = fitted_boundary, fitted_iter, fitted_loss_text
            low_contour = make_boundary(log_coef, log_intercept, PINK, offset=-1.0986, dashed=True)
            high_contour = make_boundary(log_coef, log_intercept, GREEN, offset=1.0986, dashed=True)
            contour_legend = text("Solid: p = 0.50   •   Dashed: p = 0.25 / 0.75", 13, YELLOW).move_to(RIGHT * 4.35 + DOWN * 1.25)
            self.play(Create(low_contour), Create(high_contour), FadeIn(contour_legend), run_time=0.35)
            spent = first_run + 0.32 * (len(fit_snapshots) - 1) + 0.32 + 0.35
            self.wait(max(0, tracker.duration - spent))
        clear(h, fit_axes, fit_xlab, fit_ylab, fit_sold, current, low_contour, high_contour, contour_legend,
              loss_formula, loss_label, iter_label, loss_value, slice_note)

        # 12 — Actual probability and threshold
        h = show_title("A PROBABILITY IS NOT A GUARANTEE")
        p = float(result["logistic_probability"])
        bar_bg = RoundedRectangle(width=8.3, height=0.55, corner_radius=0.12,
                                  fill_color="#26334A", fill_opacity=1, stroke_width=0).shift(UP * 0.35)
        bar = RoundedRectangle(width=max(0.1, 8.15 * p), height=0.39, corner_radius=0.08,
                               fill_color=GREEN, fill_opacity=1, stroke_width=0)
        bar.align_to(bar_bg, LEFT).shift(RIGHT * 0.08)
        prob_label = text(f"Fitted model probability: {p:.1%}", 28, GREEN, BOLD).next_to(bar_bg, UP, buff=0.42)
        query_context = text(
            f"Example house: 6 km from city  •  estimated price ${result['logistic_query']['house_price_usd']:,.0f}",
            18, MUTED).move_to(UP * 2.05)
        marker = DashedLine(bar_bg.get_left() + RIGHT * 4.15 + UP * 0.5,
                            bar_bg.get_left() + RIGHT * 4.15 + DOWN * 0.5, color=YELLOW, dash_length=0.08, stroke_width=3)
        threshold_label = text("50% example threshold", 19, YELLOW).next_to(bar_bg, DOWN, buff=0.35)
        outcome = text(f"Predicted class at 0.5: {result['logistic_class_at_0_5']}", 25, WHITE, BOLD).to_edge(DOWN, buff=0.48)
        speak(
            f"For our example house, the fitted Logistic Regression model estimates a {p:.1%} chance of selling within thirty days. The output is a probability, not a promise; it describes the model's estimate, not a guaranteed future event.",
            lambda t: self.play(FadeIn(query_context), FadeIn(bar_bg), GrowFromEdge(bar, LEFT), FadeIn(prob_label), run_time=t),
        )
        speak(
            "At a fifty-percent threshold, predict class one at or above 0.5, and class zero below it. Real applications should choose a threshold based on the cost of different mistakes.",
            lambda t: self.play(Create(marker), FadeIn(threshold_label), FadeIn(outcome), Indicate(marker, color=YELLOW), run_time=t),
        )
        clear(h, query_context, bar_bg, bar, prob_label, marker, threshold_label, outcome)

        # 13 — Logistic Regression code follows its visual explanation.
        h = show_title("THE PYTHON WORKFLOW: LOGISTIC REGRESSION")
        log_code_lines = [
            "from sklearn.pipeline import make_pipeline",
            "from sklearn.preprocessing import StandardScaler",
            "from sklearn.linear_model import LogisticRegression",
            "",
            "logistic = make_pipeline(",
            "    StandardScaler(),",
            "    LogisticRegression(max_iter=1000)",
            ")",
            "logistic.fit(X_train, y_train)",
            "probability = logistic.predict_proba(X_test)[:, 1]",
        ]
        code_panel = panel(8.75, 4.15, "#0D1527", GREEN).shift(LEFT * 1.8 + DOWN * 0.05)
        code_text = VGroup(*[
            (Rectangle(width=0.01, height=0.18, stroke_opacity=0, fill_opacity=0) if not line else
             text(line, 16 if len(line) > 40 else 17,
                  YELLOW if "max_iter" in line else (GREEN if ".fit(" in line else WHITE),
                  NORMAL, font="Consolas"))
            for line in log_code_lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.09).move_to(code_panel.get_center())
        log_ax = Axes(x_range=[0, 28, 14], y_range=[0, 450000, 225000], x_length=3.55, y_length=2.25,
                      axis_config={"color": MUTED, "include_numbers": False, "stroke_width": 1.4}).shift(RIGHT * 4.8 + UP * 0.35)
        mini_log_dots = VGroup(*[
            Dot(log_ax.c2p(float(r.distance_to_city_km), float(r.house_price_usd)), radius=0.018,
                color=GREEN if int(r.sold_within_30_days) == 1 else PINK, fill_opacity=0.7)
            for r in df.sample(n=140, random_state=43).itertuples()
        ])
        mini_log_xlabel = text("Distance (km)", 13, CYAN).next_to(log_ax, DOWN, buff=0.08)
        mini_log_ylabel = text("Price (USD)", 13, GREEN).rotate(PI / 2).next_to(log_ax, LEFT, buff=0.08)
        mini_log_note = panel(4.1, 0.72, PANEL, GREEN).move_to(RIGHT * 4.8 + DOWN * 2.0)
        mini_log_note_text = text("fit coefficients  →  predict_proba", 15, WHITE, BOLD).move_to(mini_log_note)
        log_hl = SurroundingRectangle(code_text[6], color=YELLOW, buff=0.07, stroke_width=2)

        def animate_logistic_code(t):
            self.play(FadeIn(code_panel), Create(log_ax), FadeIn(mini_log_xlabel), FadeIn(mini_log_ylabel),
                      LaggedStart(*[FadeIn(d) for d in mini_log_dots], lag_ratio=0.001),
                      FadeIn(mini_log_note), FadeIn(mini_log_note_text), run_time=t * 0.22)
            self.play(LaggedStart(*[FadeIn(line, shift=0.08 * RIGHT) for line in code_text], lag_ratio=0.08),
                      run_time=t * 0.48)
            self.play(Create(log_hl), Indicate(code_text[8], color=GREEN), run_time=t * 0.15)
            final_log_hl = SurroundingRectangle(code_text[9], color=YELLOW, buff=0.07, stroke_width=2)
            self.play(ReplacementTransform(log_hl, final_log_hl), Indicate(code_text[9], color=YELLOW),
                      run_time=t * 0.15)
            self.remove(final_log_hl)

        speak(
            "Fit learns coefficients from the training labels. Predict proba returns class probabilities; column one is the probability of class one, meaning sold within thirty days.",
            animate_logistic_code,
        )
        clear(h, code_panel, code_text, log_ax, mini_log_dots, mini_log_xlabel, mini_log_ylabel, mini_log_note, mini_log_note_text)

        # 14 — Side-by-side comparison
        h = show_title("TWO MODELS, TWO DIFFERENT JOBS")
        left = panel(5.5, 3.8, PANEL, CYAN).shift(LEFT * 3.0 + DOWN * 0.05)
        right = panel(5.5, 3.8, PANEL, GREEN).shift(RIGHT * 3.0 + DOWN * 0.05)
        left_content = VGroup(text("KNN REGRESSION", 25, CYAN, BOLD), text("Question: what price?", 21, WHITE),
                              text("Uses nearby examples", 19, WHITE), text("Output: a dollar amount", 19, YELLOW)).arrange(DOWN, buff=0.28).move_to(left)
        right_content = VGroup(text("LOGISTIC REGRESSION", 22, GREEN, BOLD), text("Question: which class?", 21, WHITE),
                               text("Fits model coefficients", 19, WHITE), text("Output: probability", 19, YELLOW)).arrange(DOWN, buff=0.28).move_to(right)
        metrics_card = panel(8.8, 1.05, PANEL, BLUE).shift(DOWN * 2.65)
        metrics_line = text(
            f"Test metrics  •  KNN MAE: ${result['metrics']['knn_test_mae_usd']:,.0f}   •   Logistic accuracy: {result['metrics']['logistic_test_accuracy']:.0%}   •   ROC-AUC: {result['metrics']['logistic_test_roc_auc']:.2f}",
            16, MUTED, NORMAL)
        if metrics_line.width > 8.25: metrics_line.scale_to_fit_width(8.25)
        metrics_line.move_to(metrics_card)
        speak(
            "K N N regression uses nearby examples to predict a number, such as price. Logistic Regression estimates a probability for a category. K N N can also classify, and Logistic Regression uses multiple features. MAE is measured in dollars; accuracy and ROC AUC evaluate classification, so compare each metric only with the same kind of metric.",
            lambda t: self.play(FadeIn(left), FadeIn(left_content), FadeIn(right), FadeIn(right_content),
                                FadeIn(metrics_card), FadeIn(metrics_line), run_time=t),
        )
        clear(h, left, left_content, right, right_content, metrics_card, metrics_line)

        # 15 — Closing
        h = show_title("THE QUESTION GUIDES THE MODEL")
        q1 = text("KNN: Which examples are closest?", 26, CYAN, BOLD).shift(UP * 0.9)
        q2 = text("Logistic Regression: What is the probability?", 24, GREEN, BOLD).shift(UP * 0.05)
        closing_card = panel(9.2, 1.2, "#111B2E", YELLOW).shift(DOWN * 1.25)
        closing = text("Learn the data. Understand the model. Interpret the prediction.", 21, YELLOW, BOLD).move_to(closing_card)
        speak(
            "K N N asks which examples are closest. Logistic Regression asks what probability the fitted model assigns. Machine learning learns patterns from examples: understand the data, the model, and what the prediction means.",
            lambda t: self.play(Write(q1), FadeIn(q2, shift=0.12 * UP), FadeIn(closing_card), FadeIn(closing), run_time=t),
        )
        clear(h, q1, q2, closing_card, closing)

        final = text("KNN  VS  LOGISTIC REGRESSION", 38, CYAN, BOLD).move_to(UP * 0.35)
        final_sub = text("Two algorithms. Two kinds of prediction.", 23, WHITE).next_to(final, DOWN, buff=0.35)
        final_note = text("A beginner-friendly machine learning lesson", 17, MUTED).to_edge(DOWN, buff=0.45)
        speak(
            "K N N versus Logistic Regression: one estimates a number from nearby examples; the other estimates a class probability. Two algorithms, two different questions. Thanks for learning with me.",
            lambda t: self.play(Write(final), FadeIn(final_sub), FadeIn(final_note), run_time=t),
        )
