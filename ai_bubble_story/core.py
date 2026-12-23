"""core.py - The Code Artist video framework. ASCII only.

Switches (environment variables, set by render.py):
    CA_FORMAT   long | short          16:9 1920x1080  |  9:16 1080x1920
    CA_QUALITY  final | draft         30 fps full size | 15 fps half size
    CA_CHANNEL  code_artist | mindscope   colour theme

What lives here: theme, frame setup, narration timing, and CAScene, the base
class every scene uses. Reusable visual parts are in parts.py.
"""
import json
import os
import sys
from pathlib import Path

from manim import *  # noqa: F401,F403

from narration import NARRATION

ROOT = Path(__file__).resolve().parent
FORMAT = os.environ.get("CA_FORMAT", "long").strip().lower()
QUALITY = os.environ.get("CA_QUALITY", "final").strip().lower()
CHANNEL = os.environ.get("CA_CHANNEL", "mindscope").strip().lower()
IS_SHORT = FORMAT == "short"


# ------------------------------------------------------------- frame setup
def _apply_frame_settings():
    if IS_SHORT:
        px = (540, 960) if QUALITY == "draft" else (1080, 1920)
        config.frame_width = 9.0
        config.frame_height = 16.0
    else:
        px = (960, 540) if QUALITY == "draft" else (1920, 1080)
        config.frame_height = 8.0
        config.frame_width = 8.0 * 16.0 / 9.0
    config.pixel_width, config.pixel_height = px
    config.frame_rate = 15 if QUALITY == "draft" else 30


_apply_frame_settings()

FW = float(config.frame_width)
FH = float(config.frame_height)

# ------------------------------------------------------------------- theme
THEMES = {
    "code_artist": dict(
        BG="#0B1020", PANEL="#121A33", LINE="#25325A", INK="#E8ECF5",
        MUTED="#8A96B8", ACCENT="#22D3EE", WARM="#FBBF24",
        NAME="THE CODE ARTIST"),
    "mindscope": dict(
        BG="#0E0C09", PANEL="#1A1611", LINE="#3A3126", INK="#F4EFE6",
        MUTED="#A39886", ACCENT="#F5B93E", WARM="#E8743B",
        NAME="MINDSCOPE"),
}
_T = THEMES.get(CHANNEL, THEMES["code_artist"])
BG, PANEL, LINE_C, INK = _T["BG"], _T["PANEL"], _T["LINE"], _T["INK"]
MUTED, ACCENT, WARM, CHANNEL_NAME = _T["MUTED"], _T["ACCENT"], _T["WARM"], _T["NAME"]

# semantic colours (class 1 = red, class 0 = blue)
C_RED = "#FF5C6C"
C_BLUE = "#38BDF8"
C_GREEN = "#4ADE80"
C_AMBER = "#FBBF24"
C_VIOLET = "#A78BFA"
C_CYAN = "#22D3EE"

_win = sys.platform.startswith("win")
_mac = sys.platform == "darwin"
SANS = "Segoe UI" if _win else ("Helvetica Neue" if _mac else "DejaVu Sans")
MONO = "Consolas" if _win else ("Menlo" if _mac else "DejaVu Sans Mono")

# --- font fallback (added): env override, then pick an installed font on Linux/Colab
def _pick_font(wanted, candidates):
    import subprocess
    env = os.environ.get("CA_FONT")
    if env and wanted is SANS_WANTED:
        return env
    try:
        have = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True, timeout=20).stdout
    except Exception:
        return wanted
    for c in [wanted] + candidates:
        if c.lower() in have.lower():
            return c
    return wanted


if not (_win or _mac):
    SANS_WANTED = SANS
    SANS = _pick_font(SANS_WANTED, ["Liberation Sans", "Noto Sans", "FreeSans", "Ubuntu", "Arial"])
    MONO = _pick_font(MONO, ["Liberation Mono", "Noto Sans Mono", "FreeMono"])

# Short-form safe zone: keep key content out of the bottom 20 percent and the
# top 8 percent, where TikTok, Reels and Shorts draw their own interface.
SAFE_TOP = FH / 2 - 0.08 * FH
SAFE_BOTTOM = -FH / 2 + 0.20 * FH


def T(text, size=28, color=None, font=None, weight=NORMAL, **kw):
    """Text with the house font and colour."""
    return Text(text, font=font or SANS, font_size=size,
                color=color or INK, weight=weight, **kw)


def fit(mob, max_w=None, max_h=None):
    """Shrink a mobject (never enlarge) so it fits inside a box."""
    if max_w is not None and mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    if max_h is not None and mob.height > max_h:
        mob.scale_to_fit_height(max_h)
    return mob


# --------------------------------------------------------- narration timing
WPM = 160.0   # used only until narrate.py has measured the real audio


def _load_timings(set_id):
    p = ROOT / "audio" / ("timings_%s.json" % set_id)
    if p.exists():
        return json.loads(p.read_text(encoding="ascii"))
    return {}


TIMINGS = {"long": _load_timings("long"), "short": _load_timings("short")}


def line_seconds(set_id, key):
    t = TIMINGS.get(set_id, {}).get(key)
    if t:
        return float(t)
    words = len(NARRATION[set_id][key].split())
    return max(1.5, words / (WPM / 60.0) + 0.45)


def audio_path(set_id, key):
    return ROOT / "audio" / set_id / (key + ".mp3")


# -------------------------------------------------------------- scene base
class CAScene(Scene):
    """Base scene. Narration drives the clock.

    self.say("key")       start a spoken line (waits for the previous one)
    self.at(0.4)          wait until 40 percent of the current line has played
    self.span(0.2, 0.7, anims...)  play animations so they fill 20-70 percent
    self.finish_line()    wait for the end of the current line
    """
    NARR = "long"
    CAPTIONS = False          # burn in captions (used by the short)
    CAP_SIZE = 58

    def setup(self):
        self.camera.background_color = BG
        self._line_start = 0.0
        self._line_end = 0.0
        self._line_dur = 0.0
        self._clock = 0.0
        self._caps = []
        self._driver = Mobject()
        self._driver.add_updater(self._tick)
        self.add(self._driver)

    # -- clock helpers
    def _tick(self, m, dt):
        self._clock += dt

    def now(self):
        return float(self.renderer.time)

    # -- narration
    def say(self, key, pad=0.2):
        self.finish_line(pad)
        dur = line_seconds(self.NARR, key)
        p = audio_path(self.NARR, key)
        if p.exists():
            self.add_sound(str(p))
        self._line_start = self.now()
        self._line_dur = dur
        self._line_end = self._line_start + dur
        if self.CAPTIONS:
            self._schedule_caption(NARRATION[self.NARR][key], dur)
        return dur

    def finish_line(self, pad=0.0):
        rem = self._line_end + pad - self.now()
        if rem > 0.02:
            self.wait(rem)

    def at(self, frac):
        target = self._line_start + frac * self._line_dur
        rem = target - self.now()
        if rem > 0.02:
            self.wait(rem)

    def span(self, a, b, *anims, **kw):
        """Wait until fraction a of the line, then play so we end at fraction b."""
        self.at(a)
        end = self._line_start + b * self._line_dur
        rt = max(0.25, end - self.now())
        self.play(*anims, run_time=rt, **kw)

    def clear_out(self, t=0.45):
        """Fade everything off (keeps the clock and caption drivers)."""
        if os.environ.get("CA_NOCLEAR"):
            return
        keep = [self._driver] + ([self._cap_driver] if hasattr(self, "_cap_driver") else [])
        mobs = [m for m in self.mobjects if all(m is not k for k in keep)]
        if mobs:
            self.play(FadeOut(*mobs), run_time=t)

    # -- captions (short form)
    def _schedule_caption(self, text, dur):
        words = text.split()
        chunks, cur = [], []
        for w in words:
            trial = " ".join(cur + [w])
            if cur and (len(trial) > 18 or len(cur) >= 3):
                chunks.append(" ".join(cur))
                cur = [w]
            else:
                cur.append(w)
        if cur:
            chunks.append(" ".join(cur))
        total = float(sum(len(c) for c in chunks))
        t = self._clock
        for c in chunks:
            span = dur * len(c) / total
            mob = Text(c, font=SANS, font_size=self.CAP_SIZE, weight=BOLD, color=INK)
            mob.set_stroke(BG, 10, background=True)
            fit(mob, max_w=FW * 0.88)
            mob.move_to(UP * (SAFE_BOTTOM + 1.1))
            mob.set_opacity(0)
            mob._on = False
            mob.set_z_index(50)
            self.add(mob)
            self._caps.append((mob, t, t + span))
            t += span
        if not hasattr(self, "_cap_driver"):
            self._cap_driver = Mobject()
            self._cap_driver.add_updater(self._cap_tick)
            self.add(self._cap_driver)

    def _cap_tick(self, m, dt):
        clk = self._clock
        for mob, a, b in self._caps:
            on = a <= clk < b
            if on != mob._on:
                mob.set_opacity(1.0 if on else 0.0)
                mob._on = on
