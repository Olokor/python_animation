"""narrate.py - make the voice-over with Edge TTS. Run this FIRST, on your PC.

    python narrate.py            both videos
    python narrate.py long       only the long form
    python narrate.py short      only the short

Writes audio/<set>/<key>.mp3 and audio/timings_<set>.json (seconds per line).
The scenes read those timings, so animation length follows the real voice.
Voice: en-US-GuyNeural, rate +5%, volume +0%, 3 retries, cached, and it raises
on failure (no silent fallback to a different voice).
"""
import asyncio
import json
import sys
from pathlib import Path

import edge_tts
from mutagen.mp3 import MP3

from narration import NARRATION

ROOT = Path(__file__).resolve().parent
VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"
RETRIES = 3


# ---------------------------------------------------------------------------
# Pronunciation fixes. Edge TTS normalizes some names badly (NumPy becomes
# "numberpy"), so these respellings are applied ONLY to the text sent to the
# voice. Captions and on-screen text keep the real spelling. Add new words here.
# ---------------------------------------------------------------------------
PRONOUNCE = [
    (r"\bNumPy\b", "Num Pie"),
    (r"\bnumpy\b", "num pie"),
    (r"\bSciPy\b", "Sigh Pie"),
    (r"\bPyTorch\b", "Pie Torch"),
    (r"\bPySpark\b", "Pie Spark"),
    (r"\bPyPI\b", "Pie P I"),
    (r"\bGPUs\b", "G P Us"),
    (r"\bGPU\b", "G P U"),
    (r"\bAPI\b", "A P I"),
    (r"\bSQL\b", "sequel"),
    (r"\bAnthropic\b", "An-throp-ic"),
    (r"\bAmodei\b", "Ah-moe-day"),
    (r"\bDario\b", "Dah-ree-oh"),
    (r"\bDaniela\b", "Dah-nyeh-lah"),
    (r"\bCherny\b", "Cher-nee"),
    (r"\bRLHF\b", "R L H F"),
    (r"\bANT\b", "A N T"),
    (r"\bGPT-3\b", "G P T three"),
    (r"\bGPT-2\b", "G P T two"),
    (r"\bFTX\b", "F T X"),
    (r"\bIPO\b", "I P O"),
    (r"\bNasdaq\b", "Naz-dack"),
]


def spoken(text):
    """The text the voice actually reads."""
    import re
    out = text
    for pat, rep in PRONOUNCE:
        out = re.sub(pat, rep, out)
    return out


# Shared pronunciation module (pronounce.py + pronounce_extra.json) overrides the table above.
try:
    from pronounce import spoken  # noqa: E402,F811
except ImportError:
    pass


async def synth(text, out_path):
    last = None
    for attempt in range(1, RETRIES + 1):
        try:
            tmp = out_path.with_suffix(".part.mp3")
            comm = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
            await comm.save(str(tmp))
            if tmp.stat().st_size < 1000:
                raise RuntimeError("audio file too small")
            tmp.replace(out_path)
            return
        except Exception as exc:  # noqa: BLE001
            last = exc
            print("  retry %d/%d: %s" % (attempt, RETRIES, exc))
            await asyncio.sleep(1.5 * attempt)
    raise RuntimeError("TTS failed for %r: %s" % (text[:40], last))


async def run(set_id):
    out_dir = ROOT / "audio" / set_id
    out_dir.mkdir(parents=True, exist_ok=True)
    timings = {}
    for key, text in NARRATION[set_id].items():
        path = out_dir / (key + ".mp3")
        # cache: reuse the file unless the text changed
        stamp = out_dir / (key + ".txt")
        said = spoken(text)
        fresh = path.exists() and stamp.exists() and stamp.read_text(encoding="ascii") == said
        if not fresh:
            print("speaking %s/%s" % (set_id, key))
            await synth(said, path)
            stamp.write_text(said, encoding="ascii")
        timings[key] = round(MP3(str(path)).info.length, 3)
    (ROOT / "audio" / ("timings_%s.json" % set_id)).write_text(
        json.dumps(timings, indent=2), encoding="ascii")
    print("%s: %d lines, %.1f seconds of speech" % (set_id, len(timings), sum(timings.values())))


async def pron_test():
    """Speak several spellings of each tricky word so you can pick by ear."""
    from pronounce import TEST_WORDS
    out_dir = ROOT / "audio" / "pron_test"
    out_dir.mkdir(parents=True, exist_ok=True)
    for word, variants in TEST_WORDS.items():
        for i, v in enumerate(variants):
            name = "%s_%d.mp3" % (word, i + 1)
            await synth("The word is %s. I said %s today." % (v, v), out_dir / name)
            print("%-12s variant %d  ->  %-16s  file: audio/pron_test/%s" % (word, i + 1, v, name))
    print("Listen, then put the best spelling in pronounce_extra.json, e.g.")
    print('  {"Anthropic": "An throp ik"}')


def main():
    if sys.argv[1:2] == ["--test"]:
        asyncio.run(pron_test())
        return
    sets = sys.argv[1:] or ["long", "short"]
    for s in sets:
        if s not in NARRATION:
            raise SystemExit("unknown set %r (use long or short)" % s)
    for s in sets:
        asyncio.run(run(s))


if __name__ == "__main__":
    main()
