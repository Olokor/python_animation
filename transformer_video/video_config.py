"""
video_config.py
Shared configuration for both editions: palette, fonts, layouts, quality
mapping and the speech-service factory.

All source files in this project are plain ASCII on purpose.
"""
import os
import shutil
from dataclasses import dataclass

from manim import ManimColor, config


# ----------------------------------------------------------------------------
# Palette
# ----------------------------------------------------------------------------
class P:
    """Visual identity. Cyan/blue = data flow, violet = embeddings and hidden
    representations, amber = attention highlights."""

    BG_TOP = ManimColor("#040914")
    BG_BOT = ManimColor("#0C1838")
    PANEL = ManimColor("#0F1D3F")
    PANEL2 = ManimColor("#17285A")
    CELL0 = ManimColor("#0E1A38")
    NODE_OFF = ManimColor("#14234A")
    CYAN = ManimColor("#22D3EE")
    BLUE = ManimColor("#3B82F6")
    VIOLET = ManimColor("#8B5CF6")
    AMBER = ManimColor("#FBBF24")
    WHITE = ManimColor("#F8FAFC")
    GRAY = ManimColor("#94A3B8")
    DIM = ManimColor("#475569")
    RED = ManimColor("#F43F5E")
    GREEN = ManimColor("#34D399")


# ----------------------------------------------------------------------------
# Fonts (only fonts that Pango can actually see are used)
# ----------------------------------------------------------------------------
def _pick_font(candidates):
    try:
        import manimpango

        available = set(manimpango.list_fonts())
    except Exception:
        available = set()
    for name in candidates:
        if name and name in available:
            return name
    return ""


_SANS = [os.environ.get("TV_FONT"), "Arial", "Aptos", "Segoe UI", "Liberation Sans", "DejaVu Sans"]
_MONO = [os.environ.get("TV_MONO"), "Consolas", "Courier New", "Liberation Mono", "DejaVu Sans Mono"]
FONT = _pick_font(_SANS)
MONO = _pick_font(_MONO) or FONT

if not FONT:
    print("[video_config] WARNING: none of the preferred fonts were found; using the Pango default.")


# ----------------------------------------------------------------------------
# Layouts. Units are Manim units. Both are independent designs.
# ----------------------------------------------------------------------------
@dataclass(frozen=True)
class Layout:
    name: str
    portrait: bool
    frame_w: float
    frame_h: float
    safe_left: float
    safe_right: float
    safe_top: float
    safe_bottom: float

    @property
    def w(self):
        return self.safe_right - self.safe_left

    @property
    def h(self):
        return self.safe_top - self.safe_bottom

    @property
    def cx(self):
        return (self.safe_left + self.safe_right) / 2.0

    @property
    def cy(self):
        return (self.safe_top + self.safe_bottom) / 2.0

    def pt(self, fx, fy):
        """Point inside the safe rectangle. (0,0) = bottom-left, (1,1) = top-right."""
        return [self.safe_left + fx * self.w, self.safe_bottom + fy * self.h, 0.0]


# 16:9. Safe area: ~4.5% horizontal, ~5% vertical.
LANDSCAPE = Layout("landscape", False, 14.2222, 8.0, -6.6, 6.6, 3.55, -3.55)

# 9:16 frame is 9 x 16 units. Safe area: 8% sides, 10% top, 18% bottom.
PORTRAIT = Layout("portrait", True, 9.0, 16.0, -3.78, 3.78, 6.4, -5.12)


# ----------------------------------------------------------------------------
# Quality mapping. Honors -ql / -qm / -qh / -qp / -qk from the manim CLI.
# Final output is always 30 FPS (preview is 15 FPS for speed).
# ----------------------------------------------------------------------------
_SHORT_SIDE = {
    "low_quality": (480, 15),
    "medium_quality": (720, 30),
    "high_quality": (1080, 30),
    "production_quality": (1440, 30),
    "fourk_quality": (2160, 30),
}


def apply_video_config(layout):
    """Set pixel size, frame size and frame rate for the chosen layout. Must be
    called at import time of the video module, before the scene is created."""
    quality = getattr(config, "quality", None)
    short, fps = _SHORT_SIDE.get(quality, (1080, 30))
    long_side = int(round(short * 16 / 9.0))
    if long_side % 2:
        long_side += 1
    if layout.portrait:
        config.pixel_width, config.pixel_height = short, long_side
    else:
        config.pixel_width, config.pixel_height = long_side, short
    config.frame_width = layout.frame_w
    config.frame_height = layout.frame_h
    config.frame_rate = fps
    config.background_color = P.BG_TOP


# ----------------------------------------------------------------------------
# Speech service factory
# ----------------------------------------------------------------------------
VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"
RETRIES = 3


def make_speech_service():
    """Return the production Edge TTS service. If TV_STUB_AUDIO=1 is set, a
    clearly labelled SILENT timing stub is returned instead. The stub is for
    offline layout and timing tests only and must never be used for a final
    render."""
    if os.environ.get("TV_STUB_AUDIO") == "1":
        print("=" * 72)
        print("WARNING: TV_STUB_AUDIO=1 -> SILENT TIMING STUB IS ACTIVE.")
        print("This output has NO real narration. Do not publish it.")
        print("=" * 72)
        from dev_timing_stub import StubSpeechService

        return StubSpeechService()

    from edge_tts_service import EdgeTTSService

    return EdgeTTSService(voice=VOICE, rate=RATE, volume=VOLUME, retries=RETRIES)


def latex_available():
    return bool(shutil.which("latex")) and bool(shutil.which("dvisvgm"))
