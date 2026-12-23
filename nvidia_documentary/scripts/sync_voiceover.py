#!/usr/bin/env python3
"""
Voiceover sync for the NVIDIA documentary.

Each narration segment is synthesized on its own (Edge TTS, en-US-GuyNeural +5%) and placed at
the exact `start` time of its scene from narration/segment_timings.json, so the voice can never
drift from the picture. Concatenating the lines back to back would drift: the slots are sized at
144 wpm plus a 2 s pad, and the voice reads at ~155 wpm, so every line ends a few seconds early.

    python scripts/sync_voiceover.py            # synth (cached) + place + mux
    python scripts/sync_voiceover.py --force    # re-synthesize every line

Outputs: voice/segments/*.mp3, voice/voice.wav, output/video/nvidia_documentary_1080p30.mp4
"""
import argparse
import asyncio
import hashlib
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
SEGMENTS = ROOT / "narration" / "narration_segments.json"
TIMINGS = ROOT / "narration" / "segment_timings.json"
VOICE_DIR = ROOT / "voice"
SEG_DIR = VOICE_DIR / "segments"
CACHE = VOICE_DIR / "durations.json"
VIDEO = ROOT / "output" / "video" / "nvidia_documentary_silent_1080p30.mp4"
FINAL = ROOT / "output" / "video" / "nvidia_documentary_1080p30.mp4"

VOICE, RATE, VOLUME = "en-US-GuyNeural", "+5%", "+0%"
SR = 48000
LEAD_IN = 0.35      # seconds after the cut before the voice starts
TAIL = 0.25         # keep this much air before the next cut
MAX_TEMPO = 1.15


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-1500:]}")
    return r.stdout


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]))


def decode(path, tempo=1.0):
    af = ["-af", f"atempo={tempo:.4f}"] if tempo > 1.001 else []
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), *af, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                       capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise RuntimeError(f"could not decode {path}: {r.stderr.decode(errors='replace')[-500:]}")
    return np.frombuffer(r.stdout[: len(r.stdout) // 4 * 4], dtype=np.float32)


def text_hash(text):
    return hashlib.sha1(f"{VOICE}|{RATE}|{VOLUME}|{text}".encode()).hexdigest()[:12]


async def synth(sid, text, out, retries=4):
    import edge_tts
    last = None
    for attempt in range(1, retries + 1):
        try:
            audio = bytearray()
            async for chunk in edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME).stream():
                if chunk["type"] == "audio":
                    audio.extend(chunk["data"])
            if len(audio) < 2000:
                raise RuntimeError("no audio returned")
            out.write_bytes(bytes(audio))
            return
        except Exception as e:
            last = e
            await asyncio.sleep(2 * attempt)
    raise RuntimeError(f"TTS failed for {sid}: {last!r}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="re-synthesize every line")
    ap.add_argument("--measure-only", action="store_true",
                    help="only synthesize + record durations (then: build_narration.py, render_all.py)")
    args = ap.parse_args()

    texts = {s["scene_id"]: s["text"].strip() for s in json.loads(SEGMENTS.read_text(encoding="utf-8"))}

    SEG_DIR.mkdir(parents=True, exist_ok=True)
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    todo = []
    for sid, text in texts.items():
        if not text:
            continue
        mp3 = SEG_DIR / f"{sid}.mp3"
        if args.force or not mp3.exists() or cache.get(sid, {}).get("hash") != text_hash(text):
            todo.append((sid, text, mp3))

    async def synth_all():
        for i, (sid, text, mp3) in enumerate(todo, 1):
            await synth(sid, text, mp3)
            cache[sid] = {"hash": text_hash(text), "duration": round(duration(mp3), 3)}
            CACHE.write_text(json.dumps(cache, indent=1))
            print(f"  [{i}/{len(todo)}] {sid}: {cache[sid]['duration']:.2f}s")
    if todo:
        print(f"Synthesizing {len(todo)} line(s) with {VOICE} {RATE} ...")
        asyncio.run(synth_all())
    if args.measure_only:
        print(f"Durations in {CACHE.relative_to(ROOT)}. Next: python scripts/build_narration.py, then render.")
        return

    slots = json.loads(TIMINGS.read_text(encoding="utf-8"))
    video_len = duration(VIDEO)
    if abs(video_len - slots[-1]["end"]) > 0.5:
        sys.exit(f"segment_timings.json ends at {slots[-1]['end']:.2f}s but the video is {video_len:.2f}s. "
                 "Re-run the render/concat so both come from the same build.")

    n = int(video_len * SR)
    voice = np.zeros(n, dtype=np.float32)
    report = []
    for s in slots:
        sid, text = s["scene_id"], texts.get(s["scene_id"], "")
        if not text:
            continue
        mp3 = SEG_DIR / f"{sid}.mp3"
        dur = cache[sid]["duration"]
        room = s["end"] - s["start"] - LEAD_IN - TAIL
        tempo = min(MAX_TEMPO, dur / room) if dur > room else 1.0
        a = decode(mp3, tempo)
        i = int(round((s["start"] + LEAD_IN) * SR))
        m = min(len(a), n - i)
        voice[i:i + m] += a[:m]
        ends = s["start"] + LEAD_IN + len(a) / SR
        report.append((sid, dur, s["end"] - s["start"], tempo, ends - s["end"]))

    over = [r for r in report if r[4] > 0]
    squeezed = [r for r in report if r[3] > 1.001]
    print(f"Placed {len(report)} lines at their scene start times. Time-compressed: {len(squeezed)}. Overrunning cut: {len(over)}")
    for sid, d, sl, tp, ov in over:
        print(f"   ! {sid}: speech {d:.2f}s in a {sl:.2f}s slot, runs {ov:.2f}s past the cut. Lengthen that scene or trim its text.")
    gaps = [sl - d for _, d, sl, _, _ in report]
    print(f"Silence after each line: {min(gaps):.1f}-{max(gaps):.1f}s (avg {sum(gaps) / len(gaps):.1f}s)")

    peak = float(np.abs(voice).max())
    if peak < 1e-3:
        sys.exit("Voice track is silent; check the mp3s in voice/segments.")
    voice *= 0.89 / peak
    wav = VOICE_DIR / "voice.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)  # stereo: some players mishandle mono AAC
        w.writeframes(np.repeat((np.clip(voice, -1, 1) * 32767).astype(np.int16), 2).tobytes())

    tmp = FINAL.with_name(FINAL.stem + ".partial.mp4")
    print("Muxing (video copied, voice loudness-normalised to -16 LUFS) ...")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(VIDEO), "-i", str(wav), "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-movflags", "+faststart", str(tmp)])
    tmp.replace(FINAL)
    print(f"Done -> {FINAL}  (video {video_len:.2f}s, audio {duration(FINAL):.2f}s)")


if __name__ == "__main__":
    main()
