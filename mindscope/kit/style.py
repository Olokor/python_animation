"""Palette, type and small text helpers shared by every scene."""
from manim import (
    BOLD, NORMAL, Text, VGroup, RoundedRectangle, Rectangle, ManimColor,
    UP, DOWN, LEFT, RIGHT, ORIGIN, config, interpolate_color,
)

# ---------------------------------------------------------------- palette
BG = ManimColor("#0E1726")
BG_DEEP = ManimColor("#0A111D")
PANEL = ManimColor("#1A2233")
PANEL_HI = ManimColor("#243049")
LINE = ManimColor("#33415C")

MONEY_IN = ManimColor("#2ECC71")
MONEY_OUT = ManimColor("#E5484D")
GOLD = ManimColor("#F5B841")
GOLD_DEEP = ManimColor("#C98F1C")
ALEX = ManimColor("#2BB3C0")
JORDAN = ManimColor("#8B7CF6")
TEXT = ManimColor("#EDEFF5")
MUTED = ManimColor("#8A94A8")
WARM = ManimColor("#FFB46B")
SKY_NIGHT = ManimColor("#121C30")
WINDOW_LIT = ManimColor("#F7D27A")
BRICK = ManimColor("#3A2E3F")
WOOD = ManimColor("#6B4A34")
WOOD_DARK = ManimColor("#4A3324")
GRASS = ManimColor("#1F3B2E")
STEEL = ManimColor("#5B6B86")
CREAM = ManimColor("#F1E7D0")
INK = ManimColor("#1B2333")
BLUE = ManimColor("#4C8DF6")

SKIN = [ManimColor(c) for c in ("#8D5524", "#C68642", "#E0AC69", "#6B3E26", "#A86B3C")]

# ---------------------------------------------------------------- fonts
HEAD = "Montserrat"       # key lines, chapter titles
BODY = "Inter"            # labels
MONO = "Liberation Mono"   # every number: fixed width, plain zero
HAND = "Caveat"           # notebook handwriting


def head(s, size=40, color=TEXT, weight=BOLD):
    return Text(s, font=HEAD, weight=weight, font_size=size, color=color)


def body(s, size=24, color=TEXT, weight=NORMAL):
    return Text(s, font=BODY, weight=weight, font_size=size, color=color)


def mono(s, size=28, color=TEXT, weight=BOLD):
    t = Text(s, font=MONO, weight=weight, font_size=size, color=color)
    t._fs = size  # pinned size, so live counters never drift
    return t


def hand(s, size=40, color=INK):
    return Text(s, font=HAND, weight=BOLD, font_size=size, color=color)


def money(v, signed=False, decimals=0):
    """Format a dollar figure the way it appears on screen."""
    sign = ""
    if signed:
        sign = "+" if v >= 0 else "-"
    elif v < 0:
        sign = "-"
    fmt = f"{{:,.{decimals}f}}"
    return f"{sign}${fmt.format(abs(v))}"


def fit_width(mob, w):
    if mob.width > w:
        mob.scale_to_fit_width(w)
    return mob


def key_line(s, size=44, width=12.4, color=TEXT):
    """A lesson's key line: two balanced lines max, never wider than frame."""
    words = s.split()
    t = head(s, size, color)
    if t.width > width and len(words) > 3:
        # split near the middle on a word boundary
        best, best_i = 1e9, 1
        for i in range(1, len(words)):
            a = " ".join(words[:i]); b = " ".join(words[i:])
            d = abs(len(a) - len(b))
            if d < best:
                best, best_i = d, i
        t = VGroup(
            head(" ".join(words[:best_i]), size, color),
            head(" ".join(words[best_i:]), size, color),
        ).arrange(DOWN, buff=0.22)
    return fit_width(t, width)


def tag(s="ILLUSTRATIVE", color=MUTED, size=16):
    t = body(s, size, color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.3, height=t.height + 0.18,
                           stroke_color=color, stroke_width=1.5, fill_opacity=0)
    return VGroup(box, t.move_to(box))


def full_bg(color=BG):
    w = config.frame_width * 3
    h = config.frame_height * 3
    r = Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1)
    r.set_z_index(-100)
    return r


def blend(a, b, t):
    return interpolate_color(ManimColor(a), ManimColor(b), t)


def fraction(num, den, rhs=None, size=30, color=TEXT, rhs_color=GOLD, op="="):
    """A typeset fraction without LaTeX: num over den, optional '= rhs'."""
    from manim import Line
    n = body(num, size, color, weight=BOLD)
    d = body(den, size, color, weight=BOLD)
    w = max(n.width, d.width) + 0.3
    bar = Line(LEFT * w / 2, RIGHT * w / 2, stroke_color=color, stroke_width=3)
    n.next_to(bar, UP, buff=0.14)
    d.next_to(bar, DOWN, buff=0.14)
    g = VGroup(n, bar, d)
    if rhs is not None:
        eq = body(op, size + 4, color, weight=BOLD).next_to(bar, RIGHT, buff=0.3)
        r = Text(rhs, font=MONO, weight=BOLD, font_size=size + 8, color=rhs_color).next_to(eq, RIGHT, buff=0.3)
        g.add(eq, r)
    return g
