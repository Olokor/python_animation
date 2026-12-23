# """
# House price prediction explainer - Manim Community Edition
# Vertical 9:16 video, about 60 seconds, six scenes.

# Render (fast preview, small and low fps):
#     manim -pql house_price_full.py HousePriceVideo

# Render (final, 1080 x 1920 at 30 fps):
#     manim -qh house_price_full.py HousePriceVideo

# No LaTeX is needed. Everything uses Text, so it compiles faster.
# This file is ASCII only on purpose (m2 instead of m-squared, NGN instead of
# the naira sign, y_hat instead of the y-hat symbol, -> instead of arrows).

# Scene timing (seconds):
#     1 Hook          0  - 6
#     2 Training data 6  - 15
#     3 Model learns  15 - 27
#     4 Prediction    27 - 40
#     5 Python code   40 - 51
#     6 Conclusion    51 - 60
# """
# import numpy as np
# from manim import *

# # ---------------------------------------------------------------------------
# # Portrait configuration. Resolution follows the quality flag you pass, so
# # -ql gives a small fast preview and -qh gives the full 1080 x 1920 render.
# # ---------------------------------------------------------------------------
# _PORTRAIT_SIZES = {
#     "low_quality": (480, 854),
#     "medium_quality": (720, 1280),
#     "high_quality": (1080, 1920),
# }
# _w, _h = _PORTRAIT_SIZES.get(config.quality, (1080, 1920))
# config.pixel_width = _w
# config.pixel_height = _h
# config.frame_width = 9
# config.frame_height = 16
# config.frame_rate = 15 if config.quality == "low_quality" else 30

# # ---------------------------------------------------------------------------
# # Palette and fonts. Change these to restyle the whole video.
# # ---------------------------------------------------------------------------
# BG = "#0A0F1E"
# PANEL = "#111A33"
# C_CYAN = "#00E5FF"
# C_BLUE = "#2979FF"
# C_GREEN = "#00E676"
# C_YELLOW = "#FFD54F"
# C_PINK = "#FF79C6"
# C_MUTED = "#8FA3BF"

# # "Courier New" exists on Windows and Mac. On Linux try "DejaVu Sans Mono".
# CODE_FONT = "Courier New"

# # Data used for the graph (synthetic, for illustration only)
# TRAIN_DATA = [(50, 10), (75, 15), (100, 20), (125, 25), (150, 30)]
# NEW_SIZE = 120
# SLOPE = 0.2        # the data fits price = 0.2 * size exactly
# INTERCEPT = 0.0
# NEW_PRICE = int(SLOPE * NEW_SIZE + INTERCEPT)   # 24

# CODE_LINES = [
#     "import numpy as np",
#     "from sklearn.linear_model import LinearRegression",
#     None,
#     "X = np.array([[50], [75], [100], [125], [150]])",
#     "y = np.array([10, 15, 20, 25, 30])",
#     None,
#     "model = LinearRegression()",
#     "model.fit(X, y)",
#     None,
#     "prediction = model.predict([[120]])",
#     "print(prediction[0])",
# ]


# # ---------------------------------------------------------------------------
# # Helpers
# # ---------------------------------------------------------------------------
# def T(txt, size=28, color=WHITE, **kw):
#     """Text helper that keeps everything inside the portrait frame."""
#     m = Text(txt, font_size=size, color=color, **kw)
#     if m.width > 8.4:
#         m.scale_to_fit_width(8.4)
#     return m


# def H(txt):
#     """Heading at the top of the frame."""
#     return T(txt, 44, C_CYAN, weight=BOLD).move_to(UP * 6.6)


# def make_house(color=C_CYAN):
#     """Simple geometric house icon built from basic shapes."""
#     body = Rectangle(width=2.4, height=1.8, color=color, stroke_width=4,
#                      fill_color=color, fill_opacity=0.12)
#     roof = Polygon(np.array([-1.5, 0, 0]), np.array([1.5, 0, 0]),
#                    np.array([0, 1.2, 0]), color=color, stroke_width=4,
#                    fill_color=color, fill_opacity=0.25)
#     roof.next_to(body, UP, buff=0)
#     door = Rectangle(width=0.55, height=1.0, color=color, stroke_width=3)
#     door.move_to(body.get_bottom() + UP * 0.5)
#     win_l = Square(side_length=0.5, color=color, stroke_width=3)
#     win_l.move_to(body.get_center() + UP * 0.35 + LEFT * 0.7)
#     win_r = Square(side_length=0.5, color=color, stroke_width=3)
#     win_r.move_to(body.get_center() + UP * 0.35 + RIGHT * 0.7)
#     return VGroup(body, roof, door, win_l, win_r)


# def step_box(label):
#     txt = T(label, 26, WHITE, weight=BOLD)
#     rect = RoundedRectangle(width=txt.width + 0.6, height=0.9,
#                             corner_radius=0.2, color=C_CYAN,
#                             fill_color=PANEL, fill_opacity=1)
#     txt.move_to(rect)
#     return VGroup(rect, txt)


# class HousePriceVideo(Scene):
#     def construct(self):
#         self.camera.background_color = BG

#         # ===================================================================
#         # SCENE 1 - THE HOOK (0 to 6 s)
#         # ===================================================================
#         title = T("CAN AI PREDICT\nHOUSE PRICES?", 54, WHITE, weight=BOLD,
#                   t2c={"AI": C_CYAN})
#         title.move_to(UP * 4.8)

#         house = make_house().move_to(LEFT * 0.9 + UP * 0.8)

#         tag_rect = RoundedRectangle(width=2.6, height=0.9, corner_radius=0.2,
#                                     color=C_GREEN)
#         tag_rect.next_to(house, RIGHT, buff=0.3).shift(UP * 0.7)
#         q_mark = T("?", 40, C_GREEN, weight=BOLD).move_to(tag_rect)

#         subtitle = T("Let's teach a machine to predict.", 30, C_MUTED)
#         subtitle.move_to(DOWN * 3.2)

#         self.play(Write(title), run_time=1.3)                          # 1.3
#         self.play(Create(house), run_time=1.5)                         # 2.8
#         self.play(FadeIn(tag_rect), FadeIn(q_mark), run_time=0.5)      # 3.3
#         price_txt = T("NGN 20M", 28, C_GREEN, weight=BOLD).move_to(tag_rect)
#         self.play(ReplacementTransform(q_mark, price_txt),
#                   run_time=0.8)                                        # 4.1
#         self.play(FadeIn(subtitle, shift=UP * 0.2), run_time=0.8)      # 4.9
#         scene1 = VGroup(title, house, tag_rect, price_txt, subtitle)
#         # slow push-in as the closing beat of the hook
#         self.play(scene1.animate.scale(1.08), run_time=1.1,
#                   rate_func=smooth)                                    # 6.0

#         # ===================================================================
#         # SCENE 2 - TRAINING DATA (6 to 15 s)
#         # ===================================================================
#         heading = H("TRAINING DATA")

#         axes = Axes(
#             x_range=[0, 175, 25], y_range=[0, 40, 10],
#             x_length=7.2, y_length=7, tips=False,
#             axis_config={"color": C_MUTED},
#         ).shift(UP * 0.8)

#         # Tick labels built from Text (DecimalNumber would need LaTeX)
#         x_ticks = VGroup(*[
#             T(str(v), 22, C_MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.2)
#             for v in (50, 100, 150)
#         ])
#         y_ticks = VGroup(*[
#             T(str(v), 22, C_MUTED).next_to(axes.c2p(0, v), LEFT, buff=0.2)
#             for v in (10, 20, 30)
#         ])
#         x_label = T("House size (m2)", 26, WHITE).next_to(axes, DOWN, buff=0.6)
#         y_label = T("Price (NGN millions)", 26, WHITE)
#         y_label.next_to(axes, UP, buff=0.2).align_to(axes, LEFT)

#         dots = VGroup(*[
#             Dot(axes.c2p(x, y), color=C_CYAN, radius=0.12)
#             for x, y in TRAIN_DATA
#         ])

#         caption = T("Historical examples = training data", 30, WHITE)
#         caption.move_to(DOWN * 4.4)
#         note = T("Illustrative data, not real market prices.", 20, C_MUTED)
#         note.move_to(DOWN * 7.4)

#         self.play(FadeOut(scene1), run_time=0.8)                       # 0.8
#         self.play(Write(heading), run_time=0.7)                        # 1.5
#         self.play(Create(axes), FadeIn(x_ticks), FadeIn(y_ticks),
#                   Write(x_label), Write(y_label), run_time=1.5)        # 3.0
#         self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots],
#                               lag_ratio=0.5, run_time=1.8))            # 4.8
#         self.play(Write(caption), run_time=1.0)                        # 5.8
#         self.play(FadeIn(note), run_time=0.5)                          # 6.3
#         self.wait(2.7)                                                 # 9.0

#         # ===================================================================
#         # SCENE 3 - THE MODEL LEARNS (15 to 27 s)
#         # NOTE: this is a visual demonstration of a line settling onto the
#         # data. It is not a real optimiser running.
#         # ===================================================================
#         h3 = H("LINEAR REGRESSION")

#         w = ValueTracker(0.05)
#         b = ValueTracker(25)
#         line = always_redraw(lambda: Line(
#             axes.c2p(0, b.get_value()),
#             axes.c2p(165, w.get_value() * 165 + b.get_value()),
#             color=C_BLUE, stroke_width=6))

#         eq = T("y_hat = w*x + b", 30, C_YELLOW, weight=BOLD)
#         eq.move_to(axes.c2p(8, 36), aligned_edge=LEFT)

#         caption3 = T("The model learns a relationship.", 30, WHITE)
#         caption3.move_to(DOWN * 4.4)

#         legend = VGroup(*[
#             T(s, 24, C_MUTED) for s in (
#                 "x = house size",
#                 "w = weight (slope)",
#                 "b = bias (intercept)",
#                 "y_hat = predicted price",
#             )
#         ]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(DOWN * 6.0)

#         fit_label = T("price = 0.2 x size", 26, C_GREEN, weight=BOLD)
#         fit_label.move_to(axes.c2p(115, 8))

#         self.play(ReplacementTransform(heading, h3), run_time=0.8)     # 0.8
#         heading = h3
#         self.play(Write(eq), run_time=1.0)                             # 1.8
#         self.play(FadeIn(line), run_time=0.7)                          # 2.5
#         self.wait(0.3)                                                 # 2.8
#         self.play(w.animate.set_value(SLOPE),
#                   b.animate.set_value(INTERCEPT),
#                   run_time=4.0, rate_func=smooth)                      # 6.8
#         line.clear_updaters()   # freeze the line so it can fade cleanly
#         self.play(ReplacementTransform(caption, caption3),
#                   run_time=1.0)                                        # 7.8
#         self.play(LaggedStart(*[FadeIn(i, shift=RIGHT * 0.2) for i in legend],
#                               lag_ratio=0.5, run_time=1.25))           # 9.05
#         self.play(Write(fit_label), run_time=1.0)                      # 10.05
#         self.wait(1.95)                                                # 12.0

#         # ===================================================================
#         # SCENE 4 - PREDICT A NEW HOUSE (27 to 40 s)
#         # ===================================================================
#         h4 = H("PREDICTION")

#         house4 = VGroup(
#             make_house(C_GREEN).scale(0.35),
#             T("NEW HOUSE: 120 m2", 30, WHITE, weight=BOLD),
#         ).arrange(RIGHT, buff=0.3).move_to(DOWN * 4.4)

#         x_dot = Dot(axes.c2p(NEW_SIZE, 0), color=C_GREEN, radius=0.12)
#         vline = DashedLine(axes.c2p(NEW_SIZE, 0),
#                            axes.c2p(NEW_SIZE, NEW_PRICE),
#                            color=C_GREEN, dash_length=0.12)
#         pred_dot = Dot(axes.c2p(NEW_SIZE, NEW_PRICE), color=C_GREEN,
#                        radius=0.14)
#         hline = DashedLine(axes.c2p(NEW_SIZE, NEW_PRICE),
#                            axes.c2p(0, NEW_PRICE),
#                            color=C_GREEN, dash_length=0.12)
#         y_dot = Dot(axes.c2p(0, NEW_PRICE), color=C_GREEN, radius=0.12)

#         price_label = T("PREDICTED PRICE", 30, C_MUTED, weight=BOLD)
#         price_label.move_to(DOWN * 5.6)

#         val = ValueTracker(0)
#         counter = always_redraw(lambda: T(
#             "NGN " + str(int(round(val.get_value()))) + " million",
#             60, C_GREEN, weight=BOLD).move_to(DOWN * 6.6))

#         expl = T("The price comes from the learned line.", 26, C_CYAN)
#         expl.move_to(UP * 5.6)
#         note2 = T("Illustrative data. Predictions are estimates.", 20, C_MUTED)
#         note2.move_to(DOWN * 7.4)

#         self.play(FadeOut(legend), FadeOut(fit_label), FadeOut(caption3),
#                   ReplacementTransform(heading, h4), run_time=0.8)     # 0.8
#         heading = h4
#         self.play(FadeIn(house4, shift=UP * 0.2), run_time=1.0)        # 1.8
#         self.play(FadeIn(x_dot, scale=2), Create(vline),
#                   run_time=2.0)                                        # 3.8
#         self.play(FadeIn(pred_dot, scale=2), Create(hline),
#                   FadeIn(y_dot), run_time=1.5)                         # 5.3
#         self.play(Write(price_label), run_time=0.8)                    # 6.1
#         self.add(counter)
#         self.play(val.animate.set_value(NEW_PRICE), run_time=2.5,
#                   rate_func=smooth)                                    # 8.6
#         counter.clear_updaters()
#         self.play(Indicate(counter, color=C_GREEN, scale_factor=1.1),
#                   run_time=1.0)                                        # 9.6
#         self.play(Write(expl), run_time=1.2)                           # 10.8
#         self.play(ReplacementTransform(note, note2), run_time=0.8)     # 11.6
#         note = note2
#         self.wait(1.4)                                                 # 13.0

#         # ===================================================================
#         # SCENE 5 - THE REAL PYTHON CODE (40 to 51 s)
#         # ===================================================================
#         h5 = H("THE REAL PYTHON")

#         graph_parts = [axes, x_ticks, y_ticks, x_label, y_label, dots, line,
#                        eq, x_dot, vline, pred_dot, hline, y_dot]

#         items, real = [], []
#         fit_mob = pred_mob = None
#         code_colors = {
#             "import": C_PINK, "from": C_PINK,
#             "LinearRegression": C_CYAN, "print": C_YELLOW,
#         }
#         for spec in CODE_LINES:
#             if spec is None:
#                 # invisible spacer so the blank lines keep their gap
#                 items.append(Rectangle(width=0.1, height=0.1,
#                                        stroke_opacity=0, fill_opacity=0))
#             else:
#                 m = Text(spec, font=CODE_FONT, font_size=24, t2c=code_colors)
#                 items.append(m)
#                 real.append(m)
#                 if "fit(" in spec:
#                     fit_mob = m
#                 if "predict(" in spec:
#                     pred_mob = m
#         code_all = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
#         if code_all.width > 7.6:
#             code_all.scale_to_fit_width(7.6)
#         code_all.move_to(UP * 2.2)
#         code_real = VGroup(*real)
#         panel = RoundedRectangle(width=8.4, height=code_all.height + 0.9,
#                                  corner_radius=0.25, stroke_color=C_CYAN,
#                                  stroke_width=2, fill_color=PANEL,
#                                  fill_opacity=1).move_to(code_all)

#         rect_fit = SurroundingRectangle(fit_mob, color=C_YELLOW, buff=0.1)
#         rect_pred = SurroundingRectangle(pred_mob, color=C_GREEN, buff=0.1)
#         ann_fit = T("fit()  ->  learns from examples", 28, C_YELLOW,
#                     weight=BOLD).move_to(DOWN * 3.5)
#         ann_pred = T("predict()  ->  estimates a new price", 28, C_GREEN,
#                      weight=BOLD).move_to(DOWN * 4.5)
#         # Real sklearn output can print a tiny float tail such as
#         # 24.000000000000004, so the video says "about 24.0".
#         out_text = T("Output: about 24.0  (NGN 24 million)", 32, WHITE,
#                      weight=BOLD).move_to(DOWN * 5.8)

#         self.play(FadeOut(*graph_parts, house4, price_label, counter, expl),
#                   ReplacementTransform(heading, h5), run_time=0.8)     # 0.8
#         heading = h5
#         self.play(FadeIn(panel), run_time=0.5)                         # 1.3
#         self.play(LaggedStart(*[Write(m) for m in real],
#                               lag_ratio=0.3, run_time=2.5))            # 3.8
#         self.play(Create(rect_fit), Write(ann_fit), run_time=1.0)      # 4.8
#         self.wait(0.7)                                                 # 5.5
#         self.play(FadeOut(rect_fit), Create(rect_pred), Write(ann_pred),
#                   run_time=1.0)                                        # 6.5
#         self.wait(0.7)                                                 # 7.2
#         self.play(FadeIn(out_text, shift=UP * 0.2), run_time=0.8)      # 8.0
#         self.play(Indicate(out_text, color=C_GREEN, scale_factor=1.05),
#                   run_time=1.0)                                        # 9.0
#         self.wait(2.0)                                                 # 11.0

#         # ===================================================================
#         # SCENE 6 - CONCLUSION (51 to 60 s)
#         # ===================================================================
#         h6 = H("THE BIG IDEA")

#         final_house = make_house(C_GREEN).scale(0.3)
#         final_house.move_to(axes.c2p(NEW_SIZE, NEW_PRICE) + UP * 0.55)

#         s1, s2, s3 = step_box("DATA"), step_box("LEARNING"), \
#             step_box("PREDICTION")
#         a1 = Arrow(LEFT * 0.25, RIGHT * 0.25, buff=0, color=C_CYAN)
#         a2 = Arrow(LEFT * 0.25, RIGHT * 0.25, buff=0, color=C_CYAN)
#         steps = VGroup(s1, a1, s2, a2, s3).arrange(RIGHT, buff=0.15)
#         if steps.width > 8.4:
#             steps.scale_to_fit_width(8.4)
#         steps.move_to(DOWN * 5.0)

#         closing = T("That is the idea behind machine learning.", 30, WHITE)
#         closing.move_to(DOWN * 6.2)
#         cta = T("Follow for more Python & AI.", 34, C_GREEN, weight=BOLD)
#         cta.move_to(DOWN * 7.1)

#         self.play(FadeOut(panel, code_real, ann_fit, ann_pred, rect_pred,
#                           out_text),
#                   FadeIn(*graph_parts, final_house),
#                   ReplacementTransform(heading, h6), run_time=0.9)     # 0.9
#         heading = h6
#         self.play(LaggedStart(FadeIn(s1), GrowArrow(a1), FadeIn(s2),
#                               GrowArrow(a2), FadeIn(s3),
#                               lag_ratio=0.4, run_time=2.0))            # 2.9
#         self.play(Write(closing), run_time=1.5)                        # 4.4
#         self.wait(0.5)                                                 # 4.9
#         self.play(FadeOut(note), Write(cta), run_time=1.2)             # 6.1
#         self.wait(1.0)                                                 # 7.1
#         self.play(Indicate(cta, color=C_GREEN, scale_factor=1.08),
#                   run_time=1.0)                                        # 8.1
#         self.wait(0.9)                                                 # 9.0

#         print("Total duration: " + str(round(self.renderer.time, 1)) + "s")




"""
House price prediction explainer - Manim Community Edition
Vertical 9:16 video, about 60 seconds, six scenes, with an American male neural voice.

Render (fast preview, small and low fps):
    manim -pql house_price_american_male.py HousePriceVideo

Render (final, 1080 x 1920 at 30 fps):
    manim -qh house_price_american_male.py HousePriceVideo

Requires manim, edge-tts, and ffmpeg. No LaTeX is needed.
This file is ASCII only on purpose (m2 instead of m-squared, NGN instead of
the naira sign, y_hat instead of the y-hat symbol, -> instead of arrows).

Scene timing (seconds):
    1 Hook          0  - 6
    2 Training data 6  - 15
    3 Model learns  15 - 27
    4 Prediction    27 - 40
    5 Python code   40 - 51
    6 Conclusion    51 - 60
"""
import asyncio
from pathlib import Path

import edge_tts
import numpy as np
from manim import *

# ---------------------------------------------------------------------------
# Portrait configuration. Resolution follows the quality flag you pass, so
# -ql gives a small fast preview and -qh gives the full 1080 x 1920 render.
# ---------------------------------------------------------------------------
_PORTRAIT_SIZES = {
    "low_quality": (480, 854),
    "medium_quality": (720, 1280),
    "high_quality": (1080, 1920),
}
_w, _h = _PORTRAIT_SIZES.get(config.quality, (1080, 1920))
config.pixel_width = _w
config.pixel_height = _h
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 15 if config.quality == "low_quality" else 30

# ---------------------------------------------------------------------------
# Palette and fonts. Change these to restyle the whole video.
# ---------------------------------------------------------------------------
BG = "#0A0F1E"
PANEL = "#111A33"
C_CYAN = "#00E5FF"
C_BLUE = "#2979FF"
C_GREEN = "#00E676"
C_YELLOW = "#FFD54F"
C_PINK = "#FF79C6"
C_MUTED = "#8FA3BF"

# "Courier New" exists on Windows and Mac. On Linux try "DejaVu Sans Mono".
CODE_FONT = "Courier New"

# Data used for the graph (synthetic, for illustration only)
TRAIN_DATA = [(50, 10), (75, 15), (100, 20), (125, 25), (150, 30)]
NEW_SIZE = 120
SLOPE = 0.2        # the data fits price = 0.2 * size exactly
INTERCEPT = 0.0
NEW_PRICE = int(SLOPE * NEW_SIZE + INTERCEPT)   # 24

CODE_LINES = [
    "import numpy as np",
    "from sklearn.linear_model import LinearRegression",
    None,
    "X = np.array([[50], [75], [100], [125], [150]])",
    "y = np.array([10, 15, 20, 25, 30])",
    None,
    "model = LinearRegression()",
    "model.fit(X, y)",
    None,
    "prediction = model.predict([[120]])",
    "print(prediction[0])",
]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def T(txt, size=28, color=WHITE, **kw):
    """Text helper that keeps everything inside the portrait frame."""
    m = Text(txt, font_size=size, color=color, **kw)
    if m.width > 8.4:
        m.scale_to_fit_width(8.4)
    return m


def H(txt):
    """Heading at the top of the frame."""
    return T(txt, 44, C_CYAN, weight=BOLD).move_to(UP * 6.6)


def make_house(color=C_CYAN):
    """Simple geometric house icon built from basic shapes."""
    body = Rectangle(width=2.4, height=1.8, color=color, stroke_width=4,
                     fill_color=color, fill_opacity=0.12)
    roof = Polygon(np.array([-1.5, 0, 0]), np.array([1.5, 0, 0]),
                   np.array([0, 1.2, 0]), color=color, stroke_width=4,
                   fill_color=color, fill_opacity=0.25)
    roof.next_to(body, UP, buff=0)
    door = Rectangle(width=0.55, height=1.0, color=color, stroke_width=3)
    door.move_to(body.get_bottom() + UP * 0.5)
    win_l = Square(side_length=0.5, color=color, stroke_width=3)
    win_l.move_to(body.get_center() + UP * 0.35 + LEFT * 0.7)
    win_r = Square(side_length=0.5, color=color, stroke_width=3)
    win_r.move_to(body.get_center() + UP * 0.35 + RIGHT * 0.7)
    return VGroup(body, roof, door, win_l, win_r)


def step_box(label):
    txt = T(label, 26, WHITE, weight=BOLD)
    rect = RoundedRectangle(width=txt.width + 0.6, height=0.9,
                            corner_radius=0.2, color=C_CYAN,
                            fill_color=PANEL, fill_opacity=1)
    txt.move_to(rect)
    return VGroup(rect, txt)


class HousePriceVideo(Scene):
    def construct(self):
        self.camera.background_color = BG

        # Microsoft Edge TTS: natural American male narration.
        # Voice generation requires internet access.
        narration = (
            "What if a computer could predict the price of a house in seconds? "
            "Machine learning starts with examples. Here, we have houses of "
            "different sizes and their prices. These examples are called training "
            "data. Each dot on the graph represents one house. The model looks for "
            "a relationship between size and price. Linear regression learns a line "
            "that best describes this relationship. In this illustration, larger "
            "houses have higher prices. Now let us predict the price of a new house "
            "with an area of one hundred and twenty square metres. We follow its size "
            "up to the learned line, then across to the predicted price. The estimate "
            "is about twenty-four million naira. This is a simple example using "
            "Python and scikit-learn. The fit method learns from the examples, while "
            "predict estimates the price of a new house. Real prices depend on many "
            "more factors, so this dataset is only for illustration. Remember the "
            "machine learning workflow: data, learning, and prediction. Follow for "
            "more Python and artificial intelligence lessons."
        )
        audio_path = Path(__file__).with_name("american_male_voice.mp3")

        async def generate_narration():
            communicate = edge_tts.Communicate(
                narration,
                voice="en-US-GuyNeural",
                rate="-5%",
                pitch="+0Hz",
            )
            await communicate.save(str(audio_path))

        if not audio_path.exists():
            asyncio.run(generate_narration())
        self.add_sound(str(audio_path))

    # ===================================================================
        # SCENE 1 - THE HOOK (0 to 6 s)
        # ===================================================================
        title = T("CAN AI PREDICT\nHOUSE PRICES?", 54, WHITE, weight=BOLD,
                  t2c={"AI": C_CYAN})
        title.move_to(UP * 4.8)

        house = make_house().move_to(LEFT * 0.9 + UP * 0.8)

        tag_rect = RoundedRectangle(width=2.6, height=0.9, corner_radius=0.2,
                                    color=C_GREEN)
        tag_rect.next_to(house, RIGHT, buff=0.3).shift(UP * 0.7)
        q_mark = T("?", 40, C_GREEN, weight=BOLD).move_to(tag_rect)

        subtitle = T("Let's teach a machine to predict.", 30, C_MUTED)
        subtitle.move_to(DOWN * 3.2)

        self.play(Write(title), run_time=1.3)                          # 1.3
        self.play(Create(house), run_time=1.5)                         # 2.8
        self.play(FadeIn(tag_rect), FadeIn(q_mark), run_time=0.5)      # 3.3
        price_txt = T("NGN 20M", 28, C_GREEN, weight=BOLD).move_to(tag_rect)
        self.play(ReplacementTransform(q_mark, price_txt),
                  run_time=0.8)                                        # 4.1
        self.play(FadeIn(subtitle, shift=UP * 0.2), run_time=0.8)      # 4.9
        scene1 = VGroup(title, house, tag_rect, price_txt, subtitle)
        # slow push-in as the closing beat of the hook
        self.play(scene1.animate.scale(1.08), run_time=1.1,
                  rate_func=smooth)                                    # 6.0

        # ===================================================================
        # SCENE 2 - TRAINING DATA (6 to 15 s)
        # ===================================================================
        heading = H("TRAINING DATA")

        axes = Axes(
            x_range=[0, 175, 25], y_range=[0, 40, 10],
            x_length=7.2, y_length=7, tips=False,
            axis_config={"color": C_MUTED},
        ).shift(UP * 0.8)

        # Tick labels built from Text (DecimalNumber would need LaTeX)
        x_ticks = VGroup(*[
            T(str(v), 22, C_MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.2)
            for v in (50, 100, 150)
        ])
        y_ticks = VGroup(*[
            T(str(v), 22, C_MUTED).next_to(axes.c2p(0, v), LEFT, buff=0.2)
            for v in (10, 20, 30)
        ])
        x_label = T("House size (m2)", 26, WHITE).next_to(axes, DOWN, buff=0.6)
        y_label = T("Price (NGN millions)", 26, WHITE)
        y_label.next_to(axes, UP, buff=0.2).align_to(axes, LEFT)

        dots = VGroup(*[
            Dot(axes.c2p(x, y), color=C_CYAN, radius=0.12)
            for x, y in TRAIN_DATA
        ])

        caption = T("Historical examples = training data", 30, WHITE)
        caption.move_to(DOWN * 4.4)
        note = T("Illustrative data, not real market prices.", 20, C_MUTED)
        note.move_to(DOWN * 7.4)

        self.play(FadeOut(scene1), run_time=0.8)                       # 0.8
        self.play(Write(heading), run_time=0.7)                        # 1.5
        self.play(Create(axes), FadeIn(x_ticks), FadeIn(y_ticks),
                  Write(x_label), Write(y_label), run_time=1.5)        # 3.0
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots],
                              lag_ratio=0.5, run_time=1.8))            # 4.8
        self.play(Write(caption), run_time=1.0)                        # 5.8
        self.play(FadeIn(note), run_time=0.5)                          # 6.3
        self.wait(2.7)                                                 # 9.0

        # ===================================================================
        # SCENE 3 - THE MODEL LEARNS (15 to 27 s)
        # NOTE: this is a visual demonstration of a line settling onto the
        # data. It is not a real optimiser running.
        # ===================================================================
        h3 = H("LINEAR REGRESSION")

        w = ValueTracker(0.05)
        b = ValueTracker(25)
        line = always_redraw(lambda: Line(
            axes.c2p(0, b.get_value()),
            axes.c2p(165, w.get_value() * 165 + b.get_value()),
            color=C_BLUE, stroke_width=6))

        eq = T("y_hat = w*x + b", 30, C_YELLOW, weight=BOLD)
        eq.move_to(axes.c2p(8, 36), aligned_edge=LEFT)

        caption3 = T("The model learns a relationship.", 30, WHITE)
        caption3.move_to(DOWN * 4.4)

        legend = VGroup(*[
            T(s, 24, C_MUTED) for s in (
                "x = house size",
                "w = weight (slope)",
                "b = bias (intercept)",
                "y_hat = predicted price",
            )
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(DOWN * 6.0)

        fit_label = T("price = 0.2 x size", 26, C_GREEN, weight=BOLD)
        fit_label.move_to(axes.c2p(115, 8))

        self.play(ReplacementTransform(heading, h3), run_time=0.8)     # 0.8
        heading = h3
        self.play(Write(eq), run_time=1.0)                             # 1.8
        self.play(FadeIn(line), run_time=0.7)                          # 2.5
        self.wait(0.3)                                                 # 2.8
        self.play(w.animate.set_value(SLOPE),
                  b.animate.set_value(INTERCEPT),
                  run_time=4.0, rate_func=smooth)                      # 6.8
        line.clear_updaters()   # freeze the line so it can fade cleanly
        self.play(ReplacementTransform(caption, caption3),
                  run_time=1.0)                                        # 7.8
        self.play(LaggedStart(*[FadeIn(i, shift=RIGHT * 0.2) for i in legend],
                              lag_ratio=0.5, run_time=1.25))           # 9.05
        self.play(Write(fit_label), run_time=1.0)                      # 10.05
        self.wait(1.95)                                                # 12.0

        # ===================================================================
        # SCENE 4 - PREDICT A NEW HOUSE (27 to 40 s)
        # ===================================================================
        h4 = H("PREDICTION")

        house4 = VGroup(
            make_house(C_GREEN).scale(0.35),
            T("NEW HOUSE: 120 m2", 30, WHITE, weight=BOLD),
        ).arrange(RIGHT, buff=0.3).move_to(DOWN * 4.4)

        x_dot = Dot(axes.c2p(NEW_SIZE, 0), color=C_GREEN, radius=0.12)
        vline = DashedLine(axes.c2p(NEW_SIZE, 0),
                           axes.c2p(NEW_SIZE, NEW_PRICE),
                           color=C_GREEN, dash_length=0.12)
        pred_dot = Dot(axes.c2p(NEW_SIZE, NEW_PRICE), color=C_GREEN,
                       radius=0.14)
        hline = DashedLine(axes.c2p(NEW_SIZE, NEW_PRICE),
                           axes.c2p(0, NEW_PRICE),
                           color=C_GREEN, dash_length=0.12)
        y_dot = Dot(axes.c2p(0, NEW_PRICE), color=C_GREEN, radius=0.12)

        price_label = T("PREDICTED PRICE", 30, C_MUTED, weight=BOLD)
        price_label.move_to(DOWN * 5.6)

        val = ValueTracker(0)
        counter = always_redraw(lambda: T(
            "NGN " + str(int(round(val.get_value()))) + " million",
            60, C_GREEN, weight=BOLD).move_to(DOWN * 6.6))

        expl = T("The price comes from the learned line.", 26, C_CYAN)
        expl.move_to(UP * 5.6)
        note2 = T("Illustrative data. Predictions are estimates.", 20, C_MUTED)
        note2.move_to(DOWN * 7.4)

        self.play(FadeOut(legend), FadeOut(fit_label), FadeOut(caption3),
                  ReplacementTransform(heading, h4), run_time=0.8)     # 0.8
        heading = h4
        self.play(FadeIn(house4, shift=UP * 0.2), run_time=1.0)        # 1.8
        self.play(FadeIn(x_dot, scale=2), Create(vline),
                  run_time=2.0)                                        # 3.8
        self.play(FadeIn(pred_dot, scale=2), Create(hline),
                  FadeIn(y_dot), run_time=1.5)                         # 5.3
        self.play(Write(price_label), run_time=0.8)                    # 6.1
        self.add(counter)
        self.play(val.animate.set_value(NEW_PRICE), run_time=2.5,
                  rate_func=smooth)                                    # 8.6
        counter.clear_updaters()
        self.play(Indicate(counter, color=C_GREEN, scale_factor=1.1),
                  run_time=1.0)                                        # 9.6
        self.play(Write(expl), run_time=1.2)                           # 10.8
        self.play(ReplacementTransform(note, note2), run_time=0.8)     # 11.6
        note = note2
        self.wait(1.4)                                                 # 13.0

        # ===================================================================
        # SCENE 5 - THE REAL PYTHON CODE (40 to 51 s)
        # ===================================================================
        h5 = H("THE REAL PYTHON")

        graph_parts = [axes, x_ticks, y_ticks, x_label, y_label, dots, line,
                       eq, x_dot, vline, pred_dot, hline, y_dot]

        items, real = [], []
        fit_mob = pred_mob = None
        code_colors = {
            "import": C_PINK, "from": C_PINK,
            "LinearRegression": C_CYAN, "print": C_YELLOW,
        }
        for spec in CODE_LINES:
            if spec is None:
                # invisible spacer so the blank lines keep their gap
                items.append(Rectangle(width=0.1, height=0.1,
                                       stroke_opacity=0, fill_opacity=0))
            else:
                m = Text(spec, font=CODE_FONT, font_size=24, t2c=code_colors)
                items.append(m)
                real.append(m)
                if "fit(" in spec:
                    fit_mob = m
                if "predict(" in spec:
                    pred_mob = m
        code_all = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        if code_all.width > 7.6:
            code_all.scale_to_fit_width(7.6)
        code_all.move_to(UP * 2.2)
        code_real = VGroup(*real)
        panel = RoundedRectangle(width=8.4, height=code_all.height + 0.9,
                                 corner_radius=0.25, stroke_color=C_CYAN,
                                 stroke_width=2, fill_color=PANEL,
                                 fill_opacity=1).move_to(code_all)

        rect_fit = SurroundingRectangle(fit_mob, color=C_YELLOW, buff=0.1)
        rect_pred = SurroundingRectangle(pred_mob, color=C_GREEN, buff=0.1)
        ann_fit = T("fit()  ->  learns from examples", 28, C_YELLOW,
                    weight=BOLD).move_to(DOWN * 3.5)
        ann_pred = T("predict()  ->  estimates a new price", 28, C_GREEN,
                     weight=BOLD).move_to(DOWN * 4.5)
        # Real sklearn output can print a tiny float tail such as
        # 24.000000000000004, so the video says "about 24.0".
        out_text = T("Output: about 24.0  (NGN 24 million)", 32, WHITE,
                     weight=BOLD).move_to(DOWN * 5.8)

        self.play(FadeOut(*graph_parts, house4, price_label, counter, expl),
                  ReplacementTransform(heading, h5), run_time=0.8)     # 0.8
        heading = h5
        self.play(FadeIn(panel), run_time=0.5)                         # 1.3
        self.play(LaggedStart(*[Write(m) for m in real],
                              lag_ratio=0.3, run_time=2.5))            # 3.8
        self.play(Create(rect_fit), Write(ann_fit), run_time=1.0)      # 4.8
        self.wait(0.7)                                                 # 5.5
        self.play(FadeOut(rect_fit), Create(rect_pred), Write(ann_pred),
                  run_time=1.0)                                        # 6.5
        self.wait(0.7)                                                 # 7.2
        self.play(FadeIn(out_text, shift=UP * 0.2), run_time=0.8)      # 8.0
        self.play(Indicate(out_text, color=C_GREEN, scale_factor=1.05),
                  run_time=1.0)                                        # 9.0
        self.wait(2.0)                                                 # 11.0

        # ===================================================================
        # SCENE 6 - CONCLUSION (51 to 60 s)
        # ===================================================================
        h6 = H("THE BIG IDEA")

        final_house = make_house(C_GREEN).scale(0.3)
        final_house.move_to(axes.c2p(NEW_SIZE, NEW_PRICE) + UP * 0.55)

        s1, s2, s3 = step_box("DATA"), step_box("LEARNING"), \
            step_box("PREDICTION")
        a1 = Arrow(LEFT * 0.25, RIGHT * 0.25, buff=0, color=C_CYAN)
        a2 = Arrow(LEFT * 0.25, RIGHT * 0.25, buff=0, color=C_CYAN)
        steps = VGroup(s1, a1, s2, a2, s3).arrange(RIGHT, buff=0.15)
        if steps.width > 8.4:
            steps.scale_to_fit_width(8.4)
        steps.move_to(DOWN * 5.0)

        closing = T("That is the idea behind machine learning.", 30, WHITE)
        closing.move_to(DOWN * 6.2)
        cta = T("Follow for more Python & AI.", 34, C_GREEN, weight=BOLD)
        cta.move_to(DOWN * 7.1)

        self.play(FadeOut(panel, code_real, ann_fit, ann_pred, rect_pred,
                          out_text),
                  FadeIn(*graph_parts, final_house),
                  ReplacementTransform(heading, h6), run_time=0.9)     # 0.9
        heading = h6
        self.play(LaggedStart(FadeIn(s1), GrowArrow(a1), FadeIn(s2),
                              GrowArrow(a2), FadeIn(s3),
                              lag_ratio=0.4, run_time=2.0))            # 2.9
        self.play(Write(closing), run_time=1.5)                        # 4.4
        self.wait(0.5)                                                 # 4.9
        self.play(FadeOut(note), Write(cta), run_time=1.2)             # 6.1
        self.wait(1.0)                                                 # 7.1
        self.play(Indicate(cta, color=C_GREEN, scale_factor=1.08),
                  run_time=1.0)                                        # 8.1
        self.wait(0.9)                                                 # 9.0

        print("Total duration: " + str(round(self.renderer.time, 1)) + "s")