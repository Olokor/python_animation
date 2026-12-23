"""Reusable Manim helpers: colors, text/formula builders, plots, residuals,
code panels, stacked bars. Targets Manim Community 0.18 - 0.20."""
import numpy as np
from manim import (
    Axes, BOLD, DEGREES, DOWN, GREY_B, LEFT, ORIGIN, RIGHT, UP, WHITE,
    Dot, Line, MathTex, Rectangle, RoundedRectangle, Text, VGroup,
)

# ---- palette (consistent meaning across the whole video) -------------------
BG = "#0B1020"        # background: dark navy
PANEL = "#111A33"     # cards / code panel
DATA = "#4FD8FF"      # cyan: actual data
PRED = "#FFD93D"      # yellow: predictions / model line
ERR = "#FF5D5D"       # red: errors / residuals
WARN = "#FF9F43"      # orange: squared errors, warnings
GOOD = "#5DE08A"      # green: improvement / good
SOFT = "#8892B0"      # muted grey-blue


def tex(*parts, color=WHITE, font_size=44):
    return MathTex(*parts, color=color, font_size=font_size)


def txt(s, color=WHITE, font_size=30, **kw):
    return Text(s, color=color, font_size=font_size, **kw)


def fit(mob, max_w=None, max_h=None):
    """Scale a mobject down (never up) so it fits in the given box."""
    if max_w is not None and mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    if max_h is not None and mob.height > max_h:
        mob.scale_to_fit_height(max_h)
    return mob


def title_text(s, font_size=44):
    return Text(s, font_size=font_size, weight=BOLD, color=WHITE).to_edge(UP, buff=0.35)


def info_card(line1, line2, color=DATA, width=3.2, height=1.1):
    box = RoundedRectangle(corner_radius=0.15, width=width, height=height,
                           stroke_color=color, stroke_width=3,
                           fill_color=PANEL, fill_opacity=1)
    a = Text(line1, font_size=28, color=WHITE)
    b = Text(line2, font_size=28, color=color)
    VGroup(a, b).arrange(DOWN, buff=0.1).move_to(box.get_center())
    return VGroup(box, a, b)


def note_row(sign, text, color, font_size=24):
    s = Text(sign, font_size=font_size, color=color, weight=BOLD)
    t = Text(text, font_size=font_size, color=WHITE)
    return VGroup(s, t).arrange(RIGHT, buff=0.2)


def bottom_notes(strength, limitation, when, max_w=12.4):
    """The three-line 'strength / limitation / when' footer used in Scene 6."""
    g = VGroup(
        note_row("+", strength, GOOD),
        note_row("-", limitation, ERR),
        note_row(">", when, PRED),
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    fit(g, max_w=max_w)
    return g.to_edge(DOWN, buff=0.3)


# ---- plots ------------------------------------------------------------------
def make_axes(x_range, y_range, x_length=7.0, y_length=4.2):
    return Axes(
        x_range=x_range, y_range=y_range,
        x_length=x_length, y_length=y_length,
        tips=False,
        axis_config={"color": GREY_B, "stroke_width": 3},
    )


def tick_labels(ax, xs, ys, font_size=20):
    """Plain-text tick labels (no LaTeX dependency, fixed positions)."""
    g = VGroup()
    y0 = ax.y_range[0]
    x0 = ax.x_range[0]
    for x in xs:
        g.add(Text(str(x), font_size=font_size, color=SOFT)
              .next_to(ax.c2p(x, y0), DOWN, buff=0.15))
    for y in ys:
        g.add(Text(str(y), font_size=font_size, color=SOFT)
              .next_to(ax.c2p(x0, y), LEFT, buff=0.15))
    return g


def axis_labels(ax, x_label, y_label, font_size=24):
    xl = Text(x_label, font_size=font_size, color=WHITE).next_to(ax, DOWN, buff=0.6)
    yl = (Text(y_label, font_size=font_size, color=WHITE)
          .rotate(90 * DEGREES).next_to(ax, LEFT, buff=0.75))
    return VGroup(xl, yl)


def plot_fn(ax, f, x_range, color, stroke_width=5):
    return ax.plot(f, x_range=x_range, color=color, stroke_width=stroke_width,
                   use_smoothing=False)


def points(ax, xs, ys, color=DATA, radius=0.1):
    return VGroup(*[Dot(ax.c2p(x, y), color=color, radius=radius) for x, y in zip(xs, ys)])


def residual_segments(ax, xs, ys, yhs, color=ERR, stroke_width=5):
    """Vertical segments between each actual point and its prediction."""
    return VGroup(*[
        Line(ax.c2p(x, y), ax.c2p(x, yh), color=color, stroke_width=stroke_width)
        for x, y, yh in zip(xs, ys, yhs)
    ])


# ---- bars ---------------------------------------------------------------------
def stacked_bar(values, total_width, height=0.55, colors=None):
    total = float(sum(values))
    colors = colors or [DATA] * len(values)
    rects = VGroup(*[
        Rectangle(width=total_width * v / total, height=height,
                  fill_color=c, fill_opacity=0.9, stroke_color=WHITE, stroke_width=1.5)
        for v, c in zip(values, colors)
    ])
    return rects.arrange(RIGHT, buff=0)


# ---- code panel ---------------------------------------------------------------
KEYWORD_COLORS = {
    "import": "#C792EA", "def": "#C792EA", "return": "#C792EA",
    "if": "#C792EA", "raise": "#C792EA", "np": "#82AAFF",
}
CODE_FONT = "Monospace"


def code_panel(code, font_size=20, max_width=8.6):
    """Editor-style panel built from per-line Text objects.

    Returns (chrome, lines_group, line_mobs). `chrome` is the window frame,
    `lines_group` holds the code lines; reveal lines one at a time with
    FadeIn(line_mobs[i]). Blank lines are invisible placeholders.
    Indentation is applied manually (Text ignores leading spaces).
    """
    raw = code.split("\n")
    cw = Text("M" * 20, font=CODE_FONT, font_size=font_size).width / 20.0
    pitch = 0.36 * font_size / 20.0
    mobs = []
    for i, line in enumerate(raw):
        if line.strip() == "":
            m = Rectangle(width=0.05, height=0.05, stroke_width=0, fill_opacity=0)
            m.move_to(np.array([0.0, -i * pitch, 0.0]))
        else:
            indent = len(line) - len(line.lstrip())
            m = Text(line.strip(), font=CODE_FONT, font_size=font_size,
                     color="#E6EDF7", t2c=KEYWORD_COLORS, disable_ligatures=True)
            m.move_to(np.array([0.0, -i * pitch, 0.0]))
            m.shift(RIGHT * (indent * cw - m.get_left()[0]))
        mobs.append(m)
    lines_group = VGroup(*mobs)
    fit(lines_group, max_w=max_width)
    bg = RoundedRectangle(
        corner_radius=0.18,
        width=lines_group.width + 0.7, height=lines_group.height + 1.0,
        fill_color="#0C1228", fill_opacity=1, stroke_color=GREY_B, stroke_width=2,
    )
    lines_group.move_to(bg.get_center() + DOWN * 0.28)
    dots = VGroup(*[Dot(radius=0.07, color=c) for c in (ERR, PRED, GOOD)])
    dots.arrange(RIGHT, buff=0.12).move_to(bg.get_corner(UP + LEFT) + RIGHT * 0.55 + DOWN * 0.3)
    chrome = VGroup(bg, dots)
    return chrome, lines_group, mobs


def output_panel(lines, font_size=22, width=4.7):
    """Dark 'terminal output' box with real printed lines (hidden until faded in)."""
    head = Text("Output", font_size=22, color=SOFT)
    mobs = [Text(l if l.strip() else " ", font=CODE_FONT, font_size=font_size,
                 color=GOOD, disable_ligatures=True) for l in lines]
    body = VGroup(*mobs).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    fit(body, max_w=width - 0.5)
    height = body.height + 1.0
    box = RoundedRectangle(corner_radius=0.18, width=width, height=height,
                           fill_color="#0C1228", fill_opacity=1,
                           stroke_color=GREY_B, stroke_width=2)
    body.move_to(box.get_center() + DOWN * 0.22)
    head.move_to(box.get_corner(UP + LEFT) + RIGHT * (head.width / 2 + 0.3) + DOWN * 0.3)
    return VGroup(box, head), mobs
