"""Synthesize narration with Edge TTS (en-US-GuyNeural, +5% rate, +0% volume).

There is deliberately NO fallback to another voice service. If synthesis
fails for any scene, this script prints the error and exits non-zero.

Usage:  python tts.py
Output: audio/sceneN.mp3 and audio/durations.json
"""
import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path

import edge_tts

from narration import NARRATION, SCENE_ORDER

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"
OUT = Path(__file__).parent / "audio"


def probe_seconds(path: Path) -> float:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(result.stdout.strip())


async def synth(name: str, text: str) -> Path:
    path = OUT / (name + ".mp3")
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    kwargs = {"proxy": proxy} if proxy else {}
    comm = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME, **kwargs)
    await comm.save(str(path))
    if not path.exists() or path.stat().st_size < 1000:
        raise RuntimeError("Edge TTS produced no audio for " + name)
    return path


async def main() -> int:
    OUT.mkdir(exist_ok=True)
    durations = {}
    for name in SCENE_ORDER:
        print("Synthesizing", name, "...")
        path = await synth(name, NARRATION[name])
        durations[name] = round(probe_seconds(path), 3)
        print("  ", durations[name], "seconds")
    (OUT / "durations.json").write_text(json.dumps(durations, indent=2))
    print("Total narration:", round(sum(durations.values()), 1), "seconds")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(asyncio.run(main()))
    except Exception as exc:
        print("EDGE TTS FAILED: " + repr(exc), file=sys.stderr)
        print("No fallback voice is used. Fix the connection and re-run.",
              file=sys.stderr)
        sys.exit(1)
