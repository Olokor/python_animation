from manim import *  # noqa: F401,F403

from .ep02_narration import MAIN, SHORT
from .voice import NarratedScene


class Ep2Scene(NarratedScene):
    NARRATION = MAIN
    TIMELINE_SUBDIR = "ep02"


class Ep2ShortScene(NarratedScene):
    NARRATION = SHORT
    TIMELINE_SUBDIR = "ep02_short"
