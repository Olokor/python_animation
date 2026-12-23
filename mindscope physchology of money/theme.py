"""Visual identity: palette, typography, text helpers."""
from manim import *

# ── Palette ──────────────────────────────────────────────────────────────────
DEEP = "#05080F"        # near-black
NAVY = "#0B1628"        # deep navy (background core)
NAVY_2 = "#12223D"      # raised navy
PANEL = "#0F1C33"       # panel fill
PANEL_EDGE = "#2A3F66"  # panel stroke
GOLD = "#E8B54A"        # wealth / growth
GOLD_LIGHT = "#F6D58A"
GOLD_DARK = "#8A6420"
WHITE_ = "#F4F1EA"      # warm white
MUTED = "#8FA3C2"       # muted blue (secondary text)
BLUE = "#4F7CAC"        # muted blue accent
BLUE_DEEP = "#2C4A73"
ORANGE = "#E07A3F"      # subtle orange accent (loss, urgency)
RED_ = "#D4574A"        # used sparingly for collapse / debt
GREY_ = "#5C6B85"
GRID = "#1C2C4A"

ALEX_C = GOLD
JORDAN_C = "#6E9BD1"

# ── Typography ───────────────────────────────────────────────────────────────
SANS = "Inter"
DISPLAY = "Inter Display"
SERIF = "TeX Gyre Pagella"

HAIR = " "


def T(text, size=34, color=WHITE_, weight=NORMAL, font=SANS, **kw):
    return Text(text, font=font, font_size=size, color=color, weight=weight, **kw)


def H(text, size=60, color=WHITE_, weight=BOLD, **kw):
    return Text(text, font=DISPLAY, font_size=size, color=color, weight=weight, **kw)


def Q(text, size=44, color=WHITE_, slant=ITALIC, **kw):
    return Text(text, font=SERIF, font_size=size, color=color, slant=slant, **kw)


def kicker(text, size=22, color=GOLD):
    spaced = HAIR.join(list(text.upper())).replace(HAIR + " " + HAIR, "   ")
    return Text(spaced, font=SANS, font_size=size, color=color, weight=SEMIBOLD)


class InterText(Text):
    """Text subclass so DecimalNumber digits render in Inter."""
    def __init__(self, text, **kw):
        kw.setdefault("font", SANS)
        kw.setdefault("weight", BOLD)
        super().__init__(text, **kw)
