"""
landscape_video.py
16:9 YouTube edition, 480 seconds.

    manim -pqh landscape_video.py TransformerLandscape

Render one or more sections only (for quick iteration):
    set TV_SECTIONS=s05,s06      (Windows cmd)
    $env:TV_SECTIONS="s05,s06"   (PowerShell)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from video_config import LANDSCAPE, apply_video_config  # noqa: E402

apply_video_config(LANDSCAPE)

import landscape_sections as S  # noqa: E402
from narration import LANDSCAPE as SPECS  # noqa: E402
from transformer_scenes import TransformerBase  # noqa: E402


class TransformerLandscape(TransformerBase):
    LAYOUT = LANDSCAPE
    SPECS = tuple(SPECS)
    VIDEO_NAME = "TransformerLandscape"
    FUNCS = {key: getattr(S, key) for key, _, _, _ in SPECS if hasattr(S, key)}
