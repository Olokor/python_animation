"""Audio configuration. Everything you might tweak about sound lives here.

Voice settings are fixed by the production brief and validated at start up.
Music and sound effects are optional: leave a path as None until you have
a licensed file. Nothing here invents a path for you.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
AUDIO_DIR = ROOT / "assets" / "audio"

# ── Voice (do not change without changing the brief) ────────────────────
VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"
PITCH = "+0Hz"
TTS_RETRIES = 5            # network retries before raising, never a fallback voice
VOICE_CACHE_DIR = ROOT / "media" / "voiceovers"

# ── Background music ─────────────────────────────────────────────────────
# Set to a file inside assets/audio, e.g. AUDIO_DIR / "ambient_tech.mp3".
MUSIC_PATH: Path | None = None
MUSIC_VOLUME_DB = -22.0     # bed level under narration, before ducking
MUSIC_DUCK_RATIO = 6        # sidechain ducking strength while the voice speaks
MUSIC_FADE_IN_S = 2.0
MUSIC_FADE_OUT_S = 4.0

# ── Sound effects ────────────────────────────────────────────────────────
# Each key is used by scenes via self.sfx("key"). A None path is skipped.
SFX: dict[str, Path | None] = {
    "whoosh": None,      # soft transition whoosh
    "keypress": None,    # keyboard enter press
    "ping": None,        # gentle digital notification
    "lock": None,        # TLS tunnel established
    "pulse": None,       # low cinematic pulse on chapter cards
}
SFX_GAIN_DB = -14.0

# ── Final export ─────────────────────────────────────────────────────────
LOUDNESS_TARGET_LUFS = -14.0   # YouTube normalises to roughly this level
