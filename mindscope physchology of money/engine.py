"""
Timing engine. Every chapter scene subclasses DocScene.

    with self.say("c1_05"):          # opens a narration slot
        self.play(...)               # animations happen inside the slot
        self.cue("Jordan")           # wait until the narrator says "Jordan"
        self.play_to("dollars", FadeIn(x))   # animation that lands on a word

When the slot closes, the scene waits out whatever is left of the line, so each
segment occupies exactly (speech + pause + GAP) seconds.

Speech durations come from voice/timings.json (written by
`sync_voiceover.py measure`, real Edge TTS word boundaries) when it exists,
otherwise from a calibrated estimate. Each render writes timeline/<chapter>.json,
which sync_voiceover.py uses to place every line of audio.
"""
import json
import re
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from PIL import Image
from manim import *

from narration import SEGMENT_TEXT, SEGMENT_PAUSE
from theme import *

ROOT = Path(__file__).resolve().parent
TIMINGS_FILE = ROOT / "voice" / "timings.json"
TIMELINE_DIR = ROOT / "timeline"
GAP = 0.45  # breath between lines

# Calibration for en-US-GuyNeural at +5%
WPS = 2.62
SENTENCE_PAUSE = 0.28
CLAUSE_PAUSE = 0.10

TIMINGS = json.loads(TIMINGS_FILE.read_text()) if TIMINGS_FILE.exists() else {}


def estimate(text):
    words = len(text.split())
    sentences = len(re.findall(r"[.!?](\s|$)", text))
    clauses = len(re.findall(r"[,;:]", text))
    return words / WPS + SENTENCE_PAUSE * sentences + CLAUSE_PAUSE * clauses


def speech_duration(sid):
    if sid in TIMINGS:
        return TIMINGS[sid]["duration"]
    return estimate(SEGMENT_TEXT[sid])


def _norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def word_time(sid, word, nth=1):
    """Seconds from segment start until `word` (nth occurrence) is spoken."""
    text = SEGMENT_TEXT[sid]
    target = _norm(word.split()[0])
    if sid in TIMINGS and TIMINGS[sid].get("words"):
        count = 0
        for w, off in TIMINGS[sid]["words"]:
            if _norm(w) == target:
                count += 1
                if count == nth:
                    return off
    # estimate from position in the text
    tokens = text.split()
    count = 0
    for i, tok in enumerate(tokens):
        if _norm(tok) == target:
            count += 1
            if count == nth:
                prefix = " ".join(tokens[:i])
                total = estimate(text)
                frac = estimate(prefix) / total if total else 0
                return frac * speech_duration(sid)
    raise ValueError(f"cue word '{word}' not found in {sid}")


_BG_CACHE = {}


def background_image(w, h):
    key = (w, h)
    if key in _BG_CACHE:
        return _BG_CACHE[key]
    path = ROOT / "assets" / f"bg_{w}x{h}.png"
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        cx, cy = w * 0.5, h * 0.45
        d = np.sqrt(((x - cx) / (w * 0.62)) ** 2 + ((y - cy) / (h * 0.75)) ** 2)
        t = np.clip(d, 0, 1.25) / 1.25
        t = t ** 1.6
        inner = np.array([17, 33, 58], np.float32)
        outer = np.array([4, 7, 13], np.float32)
        img = inner * (1 - t[..., None]) + outer * t[..., None]
        rng = np.random.default_rng(7)
        img += rng.normal(0, 1.6, img.shape[:2])[..., None]  # faint film grain
        img = np.clip(img, 0, 255).astype(np.uint8)
        Image.fromarray(img, "RGB").convert("RGBA").save(path)
    _BG_CACHE[key] = str(path)
    return str(path)


class DocScene(MovingCameraScene):
    CHAPTER = "ch00"

    def setup(self):
        super().setup()
        cam = self.camera
        cam.background_image = background_image(cam.pixel_width, cam.pixel_height)
        cam.init_background()
        self.timeline = []
        self.sfx_events = []
        self._seg = None

    # ── clock ────────────────────────────────────────────────────────────
    def now(self):
        return self.renderer.time

    @contextmanager
    def say(self, sid):
        start = self.now()
        speech = speech_duration(sid)
        slot = speech + SEGMENT_PAUSE.get(sid, 0) + GAP
        self._seg = (sid, start, speech)
        yield
        remain = start + slot - self.now()
        if remain > 1 / 60:
            self.wait(remain)
        self.timeline.append(dict(id=sid, start=round(start, 3),
                                  slot=round(self.now() - start, 3),
                                  speech=round(speech, 3)))
        self._seg = None

    def _cue_abs(self, word, nth=1, offset=0.0):
        sid, start, _ = self._seg
        return start + word_time(sid, word, nth) + offset

    def cue(self, word, nth=1, offset=0.0):
        remain = self._cue_abs(word, nth, offset) - self.now()
        if remain > 1 / 60:
            self.wait(remain)

    def play_to(self, word, *anims, nth=1, offset=0.0, min_rt=0.5, **kw):
        rt = max(min_rt, self._cue_abs(word, nth, offset) - self.now())
        self.play(*anims, run_time=rt, **kw)

    def until_end(self, slack=0.0):
        """Wait until the narrator finishes the current line."""
        sid, start, speech = self._seg
        remain = start + speech - slack - self.now()
        if remain > 1 / 60:
            self.wait(remain)

    def time_left(self):
        sid, start, speech = self._seg
        return max(0.0, start + speech - self.now())

    def sfx(self, name, gain_db=0.0, offset=0.0):
        self.sfx_events.append(dict(name=name, t=round(self.now() + offset, 3), gain=gain_db))

    # ── camera ───────────────────────────────────────────────────────────
    def cam_to(self, target=ORIGIN, width=None, run_time=1.5, **kw):
        frame = self.camera.frame
        anim = frame.animate(run_time=run_time, rate_func=smooth, **kw)
        if isinstance(target, Mobject):
            target = target.get_center()
        anim = anim.move_to(target)
        if width is not None:
            anim = anim.set(width=width)
        self.play(anim)

    def cam_anim(self, target=ORIGIN, width=None):
        frame = self.camera.frame
        anim = frame.animate.move_to(target if not isinstance(target, Mobject) else target.get_center())
        if width is not None:
            anim = anim.set(width=width)
        return anim

    def cam_reset_anim(self):
        return self.camera.frame.animate.move_to(ORIGIN).set(width=config.frame_width)

    # ── transitions ──────────────────────────────────────────────────────
    def clear_all(self, run_time=0.9, shift=0.25 * DOWN, keep=()):
        mobs = [m for m in self.mobjects if m is not self.camera.frame and m not in keep]
        if mobs:
            self.play(*[FadeOut(m, shift=shift) for m in mobs], run_time=run_time)
        for m in mobs:
            m.clear_updaters()

    def chapter_card(self, num, title, subtitle=None):
        from components import Embers
        words = ["ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE", "TEN"]
        big = H(f"{num:02d}", size=300, color=GOLD, weight=BOLD).set_fill(opacity=0.05)
        big.set_stroke(GOLD, 1.2, opacity=0.25)
        k = kicker(f"Chapter {words[num - 1]}", size=24)
        t = H(title, size=64)
        if t.width > 12:
            t.scale_to_fit_width(12)
        rule = Line(LEFT * 3, RIGHT * 3, stroke_width=2.5, color=GOLD)
        grp = VGroup(k, t).arrange(DOWN, buff=0.45)
        rule.next_to(t, DOWN, buff=0.45)
        big.move_to(ORIGIN)
        embers = Embers(n=46, width=15, height=9, color=GOLD, seed=num)
        self.add(embers)
        self.sfx("hit")
        self.play(FadeIn(big, scale=1.15), FadeIn(embers), run_time=1.0)
        self.play(FadeIn(k, shift=0.2 * DOWN),
                  LaggedStart(*[FadeIn(c, shift=0.15 * UP) for c in t], lag_ratio=0.04),
                  GrowFromCenter(rule), run_time=1.6)
        self.wait(1.8)
        self.sfx("whoosh", -4)
        self.play(FadeOut(VGroup(k, t, rule), shift=0.3 * UP), FadeOut(big, scale=0.9),
                  FadeOut(embers), run_time=1.0)
        embers.clear_updaters()
        self.remove(embers)

    def end_chapter(self, run_time=1.2):
        self.sfx("whoosh", -6)
        self.clear_all(run_time=run_time, shift=ORIGIN)
        self.play(self.cam_reset_anim(), run_time=0.01)
        self.wait(0.3)

    # ── bookkeeping ──────────────────────────────────────────────────────
    def tear_down(self):
        TIMELINE_DIR.mkdir(exist_ok=True)
        out = dict(chapter=self.CHAPTER, duration=round(self.now(), 3),
                   segments=self.timeline, sfx=self.sfx_events,
                   fps=config.frame_rate)
        (TIMELINE_DIR / f"{self.CHAPTER}.json").write_text(json.dumps(out, indent=1))
        super().tear_down()
