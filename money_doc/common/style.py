"""Visual identity shared by every chapter: palette, typography and sizes."""

from __future__ import annotations

import manimpango
from manim import Text, ManimColor

# ---------------------------------------------------------------- palette
BG = ManimColor("#0B1426")          # deep navy background
BG2 = ManimColor("#16223A")         # slate navy: hills, buildings, panels
BG3 = ManimColor("#22314F")         # lighter slate for mid layers
GOLD = ManimColor("#E8B84A")        # money, wealth
GOLD_DK = ManimColor("#B8862B")
GREEN = ManimColor("#3DDC97")       # gains
RED = ManimColor("#FF5A5F")         # losses, warnings
BLUE = ManimColor("#3A86FF")        # banking, technology
BLUE_DK = ManimColor("#1E4FA8")
WHITE = ManimColor("#F2F4F8")       # primary text
GREY = ManimColor("#8A94A6")        # secondary text
TEAL = ManimColor("#2EC4B6")
ORANGE = ManimColor("#FF9F43")
SAND = ManimColor("#E9D8A6")
SEA = ManimColor("#1B4F72")
SEA_DK = ManimColor("#0E2A44")
STONE = ManimColor("#C9C2B2")
CLAY = ManimColor("#B5733C")
WOOD = ManimColor("#8B5A2B")
LEAF = ManimColor("#2D9C5A")
PAPER = ManimColor("#F3E9D2")
NOTE_GREEN = ManimColor("#9DBF9E")
SKIN = [ManimColor(c) for c in ("#A86B3C", "#C68642", "#E0AC69", "#8C5A3C", "#F1C27D")]

# ---------------------------------------------------------------- type
_PREFERRED = ["Inter", "Montserrat", "DejaVu Sans"]
_available = set(manimpango.list_fonts())
FONT = next((f for f in _PREFERRED if f in _available), "Sans")

# Sizes in Manim font units (roughly pixels at 1080p)
H1 = 72        # chapter titles, the big question
H2 = 52        # key takeaways
H3 = 40        # labels that matter
BODY = 32      # normal labels
SMALL = 28     # smallest allowed label


def txt(s: str, size: int = BODY, color=WHITE, weight: str = "NORMAL", **kw) -> Text:
    """Single entry point for on-screen text so typography stays consistent."""
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def bold(s: str, size: int = BODY, color=WHITE, **kw) -> Text:
    return txt(s, size=size, color=color, weight="BOLD", **kw)


def money(value: float, decimals: int = 0, prefix: str = "$") -> str:
    """Format a number as a currency string: 10000 -> $10,000."""
    return f"{prefix}{value:,.{decimals}f}"
