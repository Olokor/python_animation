"""Synthesizes every segment, measures the real audio length and projects the video duration.
Usage: python check_timing.py   (needs internet for Edge TTS)"""
import asyncio, os, tempfile
import edge_tts
from mutagen.mp3 import MP3
from models import fit_all
from narration import build_narration
from edge_service import VOICE

RATE = os.environ.get("TTS_RATE", "+5%")
N = build_narration(fit_all())
total = 0.0
for sid, text in N.items():
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
        name = f.name
    asyncio.run(edge_tts.Communicate(text, VOICE, rate=RATE).save(name))
    d = MP3(name).info.length
    os.remove(name)
    total += d
    print(f"{sid:5s} {d:5.1f}s  {text[:60]}")
print(f"\nTotal narration: {total:.1f}s (target video ~240s, plus ~3s title card)")
if total > 240:
    print("Too long: raise TTS_RATE (e.g. +12%) or trim narration.py")
elif total < 225:
    print("Short: lower TTS_RATE (e.g. +0%) or add a sentence.")
