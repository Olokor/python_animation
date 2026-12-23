"""
vertical_video.py
9:16 short-form edition (TikTok, Instagram Reels, Facebook Reels), 120 seconds.

    manim -pqh vertical_video.py TransformerVertical
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from video_config import PORTRAIT, apply_video_config  # noqa: E402

apply_video_config(PORTRAIT)

import vertical_sections as S  # noqa: E402
from narration import PORTRAIT as SPECS  # noqa: E402
from transformer_scenes import TransformerBase  # noqa: E402


class TransformerVertical(TransformerBase):
    LAYOUT = PORTRAIT
    SPECS = tuple(SPECS)
    VIDEO_NAME = "TransformerVertical"
    FUNCS = {key: getattr(S, key) for key, _, _, _ in SPECS if hasattr(S, key)}
