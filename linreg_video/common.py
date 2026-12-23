"""Shared theme, real data/model values, and reusable animation helpers."""
import json
from pathlib import Path

import numpy as np
from manim import *
from sklearn.linear_model import LinearRegression

from narration import NARRATION, TARGET_SECONDS

# ---------------------------------------------------------------- theme
BG = "#0B1020"
PANEL = "#141B34"
CYAN = "#22D3EE"
BLUE = "#3B82F6"
PURPLE = "#A855F7"
ORANGE = "#FB923C"
GREEN = "#34D399"
SOFT = "#94A3B8"
TXT = "#F1F5F9"
SANS = "DejaVu Sans"
MONO = "DejaVu Sans Mono"

HERE = Path(__file__).parent

# ------------------------------------------- real data, real model (seed 42)
np.random.seed(42)
X_RAW = np.random.randint(50, 250, 100)
Y = 50000 + (X_RAW * 1500) + np.random.normal(0, 20000, 100)
X2D = X_RAW.reshape(-1, 1)
MODEL = LinearRegression().fit(X2D, Y)
COEF = float(MODEL.coef_[0])
INTERCEPT = float(MODEL.intercept_)
PRED_150 = float(MODEL.predict(np.array([[150]]))[0])
# bedrooms column for scene 6 (drawn after the data, so scene 1-5 are unaffected)
BEDROOMS = np.random.randint(1, 6, 100)


def money(v):
    return "${:,.0f}".format(v)


# --------------------------------------------------------------- timing
def scene_seconds(name):
    """Real audio length (+ small tail) if tts.py has run, else the brief's target."""
    p = HERE / "audio" / "durations.json"
    if p.exists():
        d = json.loads(p.read_text())
        if name in d:
            # never shorter than the brief's target, so the video totals 5:00
            return max(d[name] + 0.8, float(TARGET_SECONDS[name]))
    return float(TARGET_SECONDS[name])


def audio_seconds(name):
    """Real narration length if tts.py has run, else an estimate from the target."""
    p = HERE / "audio" / "durations.json"
    if p.exists():
        d = json.loads(p.read_text())
        if name in d:
            return float(d[name])
    return float(TARGET_SECONDS[name]) - 0.8


class TimedScene(Scene):
    """Scene with a dark background and a helper that pads to the scene length."""
    SCENE_NAME = "scene1"

    def setup(self):
        self.camera.background_color = BG

    def cue(self, phrase):
        """Seconds into the scene at which the narration reaches `phrase`,
        estimated from word position within the scene's narration."""
        text = NARRATION[self.SCENE_NAME]
        words_before = len(text[:text.index(phrase)].split())
        audio = audio_seconds(self.SCENE_NAME)
        return 0.3 + audio * words_before / len(text.split())

    def wait_until(self, phrase_or_seconds):
        """Hold the picture until the narration reaches a phrase (or a time)."""
        t = (phrase_or_seconds if not isinstance(phrase_or_seconds, str)
             else self.cue(phrase_or_seconds))
        gap = t - self.renderer.time
        if gap > 0.05:
            self.wait(gap)

    def pad_to_end(self):
        print("TIMING {}: animation ends at {:.1f}s of {:.1f}s".format(
            self.SCENE_NAME, self.renderer.time, scene_seconds(self.SCENE_NAME)))
        remaining = scene_seconds(self.SCENE_NAME) - self.renderer.time
        if remaining > 0.05:
            self.wait(remaining)
        elif remaining < -1.0:
            print("WARNING: {} overran by {:.1f}s".format(
                self.SCENE_NAME, -remaining))


# ------------------------------------------------------------- mobjects
def label(text, size=30, color=TXT, weight=NORMAL):
    return Text(text, font=SANS, font_size=size, color=color, weight=weight)


def glow(mob, color=CYAN, buff=0.15):
    """Soft glowing outline around a mobject."""
    core = SurroundingRectangle(mob, color=color, buff=buff,
                                corner_radius=0.12, stroke_width=3)
    halo1 = SurroundingRectangle(mob, color=color, buff=buff + 0.06,
                                 corner_radius=0.16, stroke_width=8)
    halo1.set_stroke(opacity=0.25)
    halo2 = SurroundingRectangle(mob, color=color, buff=buff + 0.12,
                                 corner_radius=0.2, stroke_width=14)
    halo2.set_stroke(opacity=0.12)
    return VGroup(halo2, halo1, core)


def make_house(width=2.0, color=CYAN):
    """Simple stylised house: body, roof, door, window."""
    h = width * 0.7
    body = Rectangle(width=width, height=h, color=color, fill_color=PANEL,
                     fill_opacity=1, stroke_width=3)
    roof = Polygon([-width / 2 - 0.15, h / 2, 0],
                   [width / 2 + 0.15, h / 2, 0],
                   [0, h / 2 + width * 0.38, 0],
                   color=ORANGE, fill_color=ORANGE, fill_opacity=0.9,
                   stroke_width=3)
    door = Rectangle(width=width * 0.2, height=h * 0.5, color=color,
                     fill_color=color, fill_opacity=0.5, stroke_width=2)
    door.move_to(body.get_bottom() + UP * h * 0.25 + LEFT * width * 0.18)
    win = Square(side_length=width * 0.22, color=color, fill_color=BLUE,
                 fill_opacity=0.5, stroke_width=2)
    win.move_to(body.get_center() + RIGHT * width * 0.2 + UP * h * 0.1)
    return VGroup(body, roof, door, win)


def code_panel(code, width=9.0, font_size=22, title=None):
    """Readable code panel with a rounded dark background."""
    lines = code.strip("\n").split("\n")
    code_mob = Code(code_string="\n".join(lines), language="python",
                    formatter_style="monokai", add_line_numbers=False,
                    background="rectangle",
                    paragraph_config={"font": MONO, "font_size": font_size,
                                      "line_spacing": 0.9})
    if code_mob.width > width:
        code_mob.scale_to_fit_width(width)
    return code_mob


def make_axes(x_len=8.0, y_len=4.6):
    """x = house size (sqm), y = price in thousands of dollars."""
    ax = Axes(x_range=[0, 300, 50], y_range=[0, 500, 100],
              x_length=x_len, y_length=y_len, tips=False,
              axis_config={"color": SOFT, "stroke_width": 2,
                           "include_numbers": False})
    xs = VGroup(*[label(str(v), 18, SOFT).next_to(ax.c2p(v, 0), DOWN, 0.15)
                  for v in range(0, 301, 50)])
    ys = VGroup(*[label("${}k".format(v), 18, SOFT)
                  .next_to(ax.c2p(0, v), LEFT, 0.15)
                  for v in range(100, 501, 100)])
    xl = MathTex(r"\text{House Size } (\text{m}^2)", color=TXT, font_size=30)
    xl.next_to(ax, DOWN, buff=0.55)
    yl = label("House Price", 26, TXT).rotate(PI / 2).next_to(ax, LEFT, buff=0.95)
    return ax, VGroup(xs, ys, xl, yl)


def data_dots(ax, n=100, radius=0.055):
    return VGroup(*[Dot(ax.c2p(float(X_RAW[i]), float(Y[i]) / 1000.0),
                        radius=radius, color=CYAN, fill_opacity=0.85)
                    for i in range(n)])


def line_on(ax, m, c, color=ORANGE, x0=40, x1=260):
    """Regression line; m and c in real dollars, plotted in thousands."""
    return ax.plot(lambda x: (m * x + c) / 1000.0, x_range=[x0, x1],
                   color=color, stroke_width=5)
