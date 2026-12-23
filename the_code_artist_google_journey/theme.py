"""Visual identity for The Code Artist: palette, fonts, sizes.

Colour meaning is consistent across the whole film:
    CYAN / BLUE  -> network communication
    PURPLE       -> DNS and internet infrastructure
    AMBER        -> requests and processing
    GREEN        -> successful responses
    WHITE        -> primary text
"""

from functools import lru_cache

import manimpango
from manim import ManimColor

# ── Palette ──────────────────────────────────────────────────────────────
BG = ManimColor("#070B1A")          # deep midnight
BG_PANEL = ManimColor("#0E1530")    # raised surface
BG_PANEL_2 = ManimColor("#141D40")  # higher surface
GRID = ManimColor("#1A2550")        # faint grid lines

CYAN = ManimColor("#22D3EE")
BLUE = ManimColor("#3B82F6")
PURPLE = ManimColor("#A78BFA")
AMBER = ManimColor("#F59E0B")
GREEN = ManimColor("#34D399")
RED = ManimColor("#F87171")
WHITE = ManimColor("#F1F5F9")
MUTED = ManimColor("#94A3B8")
DIM = ManimColor("#475569")

# ── Fonts ────────────────────────────────────────────────────────────────
# First installed font wins. Windows names first, then cross platform fallbacks.
_SANS_CANDIDATES = ["Segoe UI", "Inter", "Helvetica Neue", "Arial", "DejaVu Sans", "Sans"]
_MONO_CANDIDATES = ["Cascadia Code", "Consolas", "JetBrains Mono", "DejaVu Sans Mono", "Monospace"]


@lru_cache(maxsize=None)
def _pick(candidates: tuple[str, ...]) -> str:
    installed = set(manimpango.list_fonts())
    for name in candidates:
        if name in installed:
            return name
    return candidates[-1]  # generic family; Pango always resolves these


SANS = _pick(tuple(_SANS_CANDIDATES))
MONO = _pick(tuple(_MONO_CANDIDATES))

# ── Type scale (Manim font_size units) ───────────────────────────────────
TITLE = 56
HEADING = 40
BODY = 30
LABEL = 24
SMALL = 20
TINY = 16

# Chapter accent colours, used by chapter cards and the recap timeline.
CHAPTER_COLORS = {
    1: CYAN, 2: CYAN, 3: PURPLE, 4: BLUE, 5: GREEN,
    6: AMBER, 7: AMBER, 8: GREEN, 9: CYAN, 10: PURPLE,
}
