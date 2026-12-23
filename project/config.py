"""Shared configuration: brand, palette, fonts and chapter timing."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

BRAND = "THE CODE AIRTIST"
TAGLINE = "Understand the technology. Understand the future."

# Palette
BG = "#05080C"
BG_PANEL = "#0B121A"
NV_GREEN = "#76B900"
CYAN = "#00E5FF"
BLUE = "#2F7BFF"
WHITE = "#F4F7FA"
GREY = "#6B7785"
AMBER = "#FFB020"
RED = "#FF4D5E"

# Fonts (must be installed; checked by main.py)
FONT = "Fira Sans"
FONT_MONO = "DejaVu Sans Mono"

# Text sizes (Manim font_size units, readable at 1080p)
SZ_TITLE = 56
SZ_HEAD = 40
SZ_BODY = 30
SZ_LABEL = 24
SZ_SMALL = 20

# Chapter table: key, class, file, start, end (seconds)
CHAPTERS = [
    ("ch01", "Ch01Intro", "introduction", 0, 75),
    ("ch02", "Ch02CPU", "cpu_architecture", 75, 180),
    ("ch03", "Ch03GPU", "gpu_architecture", 180, 300),
    ("ch04", "Ch04Matrix", "cpu_vs_gpu", 300, 435),
    ("ch05", "Ch05AI", "neural_networks", 435, 555),
    ("ch06", "Ch06Nvidia", "nvidia_history", 555, 660),
    ("ch07", "Ch07Business", "nvidia_business", 660, 810),
    ("ch08", "Ch08NextGen", "nvidia_nextgen", 810, 930),
    ("ch09", "Ch09Future", "future_computing", 930, 1020),
    ("ch10", "Ch10Finale", "conclusion", 1020, 1080),
]


def duration(key):
    for k, _c, _f, s, e in CHAPTERS:
        if k == key:
            return e - s
    raise KeyError(key)


def load_timing():
    with open(os.path.join(ROOT, "scripts", "scene_timing.json")) as fh:
        return json.load(fh)
