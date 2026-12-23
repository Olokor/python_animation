"""Global configuration: render settings, palette, typography, segment timing."""
import json
from pathlib import Path

import os

from manim import config

ROOT = Path(__file__).resolve().parent

# ── Render settings (identical for every clip so FFmpeg can stream-copy) ──
PIXEL_WIDTH = 1920
PIXEL_HEIGHT = 1080
FRAME_RATE = 30

# DOC_QUALITY=preview renders fast 854x480@15 drafts for layout checks.
PREVIEW = os.environ.get("DOC_QUALITY", "final") == "preview"
THUMB = os.environ.get("DOC_QUALITY", "final") == "thumb"
config.pixel_width = 854 if PREVIEW else (1280 if THUMB else PIXEL_WIDTH)
config.pixel_height = 480 if PREVIEW else (720 if THUMB else PIXEL_HEIGHT)
config.frame_rate = 15 if PREVIEW else FRAME_RATE

# High-quality H.264 (Manim's default is CRF 23).
try:
    from manim._config import video_encoder as _ve
    _ve._DEFAULT_OPTIONS["libx264"] = {"crf": "30" if PREVIEW else "18",
                                       "preset": "ultrafast" if PREVIEW else "fast"}
except Exception:  # older/newer Manim: fall back to its defaults
    pass
config.frame_height = 8.0
config.frame_width = 8.0 * PIXEL_WIDTH / PIXEL_HEIGHT
config.background_color = "#0B0D0F"

FW = config.frame_width
FH = config.frame_height

# ── Palette ──
BG = "#0B0D0F"
BG2 = "#14181C"
PANEL = "#1B2026"
PANEL_L = "#272E36"
LINE = "#39424C"
GREEN = "#76B900"
GREEN_L = "#B4EC51"
GREEN_D = "#3F6600"
WHITE_ = "#F3F5F6"
GREY_L = "#C5CCD3"
GREY_ = "#8C96A0"
GREY_D = "#56606A"
RED_ = "#E5484D"
AMBER = "#F5A524"
BLUE_ = "#4BA3F5"
PURPLE_ = "#9B7BF0"
TEAL_ = "#2CC6B4"
GOLD_ = "#E8C468"

FONT = "Inter"
FONT_DISPLAY = "Inter Display"

# ── Segment timing from the narration file ──
_SEG = json.loads((ROOT / "narration" / "narration_segments.json").read_text())
SEGMENTS = [s["scene_id"] for s in _SEG]
DURATION = {s["scene_id"]: float(s["estimated_seconds"]) for s in _SEG}
CHAPTER_OF = {s["scene_id"]: (s["chapter_number"], s["chapter"]) for s in _SEG}
START = {}
_t = 0.0
for s in _SEG:
    START[s["scene_id"]] = _t
    _t += float(s["estimated_seconds"])
TOTAL_SECONDS = _t
