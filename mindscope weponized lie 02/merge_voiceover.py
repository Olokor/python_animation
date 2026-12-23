#!/usr/bin/env python3
"""
MindScope E01 · voiceover generator + merger
============================================

Generates every narration line with Edge TTS (en-US-GuyNeural, rate +5%,
volume +0%), places each clip on the exact timestamp the silent render logged
for it, mixes it over the music/SFX bed with ducking, and muxes the result
onto the silent 1080p master without re-encoding the video.

Requirements
  - Python 3.9+
  - ffmpeg + ffprobe on PATH
  - pip install edge-tts numpy

Usage
  python merge_voiceover.py --episode ep02        # Episode 2 main documentary
  python merge_voiceover.py --episode ep02_short  # Episode 2 vertical short
  python merge_voiceover.py                       # Episode 1
  python merge_voiceover.py --video output/MindScope_E01_silent.mp4 \
         --timeline output/timeline.json --bed output/audio/bed.flac \
         --out MindScope_E01_final.mp4

Useful flags
  --no-bed          voice only, no music/SFX
  --bed-db -3       make the music bed 3 dB quieter (or +2 louder)
  --regen           ignore cached clips and synthesize everything again
  --concurrency 4   parallel TTS requests
  --test-tones      offline pipeline test: synthetic tones instead of TTS

No voice fallback: if Edge TTS fails for any line after retries, the script
stops with a clear error. It never substitutes another voice.
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import hashlib
import json
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"

SR = 48000
MAX_TEMPO = 1.25          # never speed a line up more than this
WARN_TEMPO = 1.10         # flag anything above this in the report
LEAD_PAD = 0.03           # keep 30 ms before the first syllable


class TTSFailure(RuntimeError):
    pass


# ------------------------------------------------------------------ utils --
def need(tool):
    if shutil.which(tool) is None:
        sys.exit(f"ERROR: '{tool}' not found on PATH. Install ffmpeg (which includes ffprobe) first.")


def clip_key(text):
    return hashlib.sha1(f"{VOICE}|{RATE}|{VOLUME}|{text}".encode()).hexdigest()[:12]


def decode(path, tempo=1.0):
    """Decode any audio file to mono float32 @ 48 kHz, optional tempo change."""
    af = []
    t = tempo
    while t > 2.0:            # atempo accepts 0.5..2.0 per stage
        af.append("atempo=2.0"); t /= 2.0
    if abs(t - 1.0) > 1e-4:
        af.append(f"atempo={t:.5f}")
    cmd = ["ffmpeg", "-v", "error", "-i", str(path)]
    if af:
        cmd += ["-af", ",".join(af)]
    cmd += ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype="<f4").astype(np.float64)


def trim_silence(x, thresh_db=-42.0):
    thr = 10 ** (thresh_db / 20)
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    a = max(0, idx[0] - int(LEAD_PAD * SR))
    b = min(len(x), idx[-1] + int(0.08 * SR))
    return x[a:b]


def write_wav(path, data, channels=1):
    pcm = (np.clip(data, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(channels)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def media_duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], text=True)
    return float(out.strip())


# -------------------------------------------------------------------- TTS --
async def synth_one(text, out_path, sem, retries=4):
    import edge_tts

    async with sem:
        last = None
        for attempt in range(1, retries + 1):
            try:
                tmp = out_path.with_suffix(".part")
                comm = edge_tts.Communicate(text=text, voice=VOICE, rate=RATE, volume=VOLUME)
                await comm.save(str(tmp))
                if not tmp.exists() or tmp.stat().st_size < 1000:
                    raise TTSFailure("empty audio returned")
                tmp.replace(out_path)
                return
            except Exception as e:  # network hiccups are common, retry with backoff
                last = e
                await asyncio.sleep(1.5 * attempt)
        raise TTSFailure(f"Edge TTS failed for voice {VOICE} after {retries} attempts.\n"
                         f"  line: {text[:80]}...\n  error: {last}\n"
                         "No other voice will be substituted. Check your internet connection and run again "
                         "(finished clips are cached and will be reused).")


async def synth_all(jobs, concurrency):
    try:
        import edge_tts  # noqa: F401
    except ImportError:
        sys.exit("ERROR: edge-tts is not installed. Run: pip install edge-tts")
    sem = asyncio.Semaphore(concurrency)
    done = 0

    async def run(text, path):
        nonlocal done
        await synth_one(text, path, sem)
        done += 1
        print(f"  [{done}/{len(jobs)}] {path.name}", flush=True)

    await asyncio.gather(*[run(t, p) for t, p in jobs])


def test_tone(seconds, path):
    """Offline stand-in: speech-shaped tone so the pipeline can be tested without TTS."""
    t = np.arange(int(seconds * SR)) / SR
    env = (0.55 + 0.45 * np.sin(2 * np.pi * 3.1 * t)) * np.minimum(1, t / 0.05) * np.minimum(1, (seconds - t) / 0.08)
    x = 0.3 * np.sin(2 * np.pi * 180 * t) * env
    x = np.concatenate([np.zeros(int(0.12 * SR)), x, np.zeros(int(0.2 * SR))])
    wp = path.with_suffix(".wav")
    write_wav(wp, x)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wp), "-b:a", "96k", str(path)], check=True)
    wp.unlink()


# ------------------------------------------------------------------- main --
def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--episode", default=None, help="ep01 | ep02 | ep02_short  (sets the default paths below)")
    ap.add_argument("--video", default=None)
    ap.add_argument("--timeline", default=None)
    ap.add_argument("--bed", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--work", default=None)
    ap.add_argument("--no-bed", action="store_true")
    ap.add_argument("--bed-db", type=float, default=0.0)
    ap.add_argument("--regen", action="store_true")
    ap.add_argument("--concurrency", type=int, default=4)
    ap.add_argument("--test-tones", action="store_true", help=argparse.SUPPRESS)
    args = ap.parse_args()
    ep = args.episode or "ep01"
    base = here / "output" if ep == "ep01" else here / "output" / ep
    tl_default = base / "timeline.json"
    if args.timeline is None:
        args.timeline = str(tl_default)
    if args.video is None:
        vid = json.loads(Path(args.timeline).read_text()).get("video") if Path(args.timeline).exists() else None
        args.video = str(base / (vid or "MindScope_E01_silent.mp4"))
    if args.bed is None:
        args.bed = str(base / "audio" / "bed.flac")
    if args.out is None:
        args.out = str(here / Path(args.video).name.replace("_silent", "_final"))
    if args.work is None:
        args.work = str(here / "voiceover" / ep) if ep != "ep01" else str(here / "voiceover")

    need("ffmpeg"); need("ffprobe")
    video, tl_path, bed = Path(args.video), Path(args.timeline), Path(args.bed)
    for p in (video, tl_path):
        if not p.exists():
            sys.exit(f"ERROR: {p} not found.")
    use_bed = not args.no_bed
    if use_bed and not bed.exists():
        print(f"note: music bed {bed} not found, continuing with voice only.")
        use_bed = False

    tl = json.loads(tl_path.read_text())
    v = tl.get("voice", {})
    if (v.get("name"), v.get("rate"), v.get("volume")) != (VOICE, RATE, VOLUME):
        sys.exit(f"ERROR: timeline expects voice {v}, this script is locked to {VOICE} {RATE} {VOLUME}.")
    segs = tl["segments"]
    total = media_duration(video)
    print(f"video: {video.name}  {total/60:.2f} min · {len(segs)} narration lines")

    work = Path(args.work)
    clips = work / "clips"
    clips.mkdir(parents=True, exist_ok=True)

    # 1. synthesize -----------------------------------------------------------
    jobs = []
    for s in segs:
        p = clips / f"{s['id']}_{clip_key(s['text'])}.mp3"
        s["clip"] = p
        if args.regen or not p.exists():
            jobs.append((s["text"], p))
    if jobs:
        print(f"synthesizing {len(jobs)} clips with {VOICE} ({RATE}) ...")
        if args.test_tones:
            slot_of = {s["clip"]: s["slot"] for s in segs}
            for _text, p in jobs:
                test_tone(slot_of[p] * 0.85, p)
        else:
            try:
                asyncio.run(synth_all(jobs, args.concurrency))
            except TTSFailure as e:
                sys.exit(f"\nERROR: {e}")
    else:
        print("all clips cached.")

    # 2. place clips on the timeline ------------------------------------------
    voice = np.zeros(int((total + 1) * SR))
    report = []
    worst = 0.0
    for s in segs:
        x = trim_silence(decode(s["clip"]))
        natural = len(x) / SR
        window = max(0.4, s["window"])
        tempo = 1.0
        if natural > window:
            tempo = min(MAX_TEMPO, natural / window)
            x = trim_silence(decode(s["clip"], tempo))
        worst = max(worst, tempo)
        start = int(s["start"] * SR)
        end = min(len(voice), start + len(x))
        voice[start:end] += x[: end - start]
        over = max(0.0, len(x) / SR - window)
        report.append({"id": s["id"], "start": f"{s['start']:.3f}", "slot": s["slot"], "window": f"{window:.2f}",
                       "spoken": f"{natural:.2f}", "tempo": f"{tempo:.3f}", "overlap_s": f"{over:.2f}",
                       "silence_after_s": f"{max(0.0, window + 0.12 - len(x) / SR):.2f}"})
    voice = voice[: int(total * SR)]

    speech = voice[np.abs(voice) > 0.01]
    rms = np.sqrt(np.mean(speech ** 2)) if len(speech) else 1.0
    voice *= 10 ** (-17 / 20) / max(rms, 1e-6)
    peak = np.max(np.abs(voice))
    if peak > 0.97:
        voice *= 0.97 / peak
    vwav = work / "voice_track.wav"
    write_wav(vwav, voice)

    with open(work / "sync_report.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(report[0].keys()))
        w.writeheader(); w.writerows(report)
    flagged = [r for r in report if float(r["tempo"]) > WARN_TEMPO or float(r["overlap_s"]) > 0]
    print(f"placed {len(report)} lines · max tempo {worst:.3f}x · flagged {len(flagged)} (see {work/'sync_report.csv'})")
    for r in flagged:
        print(f"   {r['id']}: spoken {r['spoken']}s in a {r['window']}s window -> tempo {r['tempo']}x, overlap {r['overlap_s']}s")
    gaps = sorted(report, key=lambda r: -float(r["silence_after_s"]))
    long_gaps = [r for r in gaps if float(r["silence_after_s"]) > 2.0]
    print(f"narration gaps: longest {gaps[0]['silence_after_s']}s after {gaps[0]['id']} · {len(long_gaps)} gap(s) over 2 s")

    # 3. mix + mux ------------------------------------------------------------------
    out = Path(args.out)
    if use_bed:
        fc = (f"[1:a]aformat=sample_rates={SR}:channel_layouts=stereo,asplit=2[vo][key];"
              f"[2:a]aformat=sample_rates={SR}:channel_layouts=stereo,volume={args.bed_db}dB[bed];"
              "[bed][key]sidechaincompress=threshold=0.025:ratio=7:attack=25:release=420:makeup=1[duck];"
              "[vo][duck]amix=inputs=2:duration=first:normalize=0,"
              "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(vwav), "-i", str(bed),
               "-filter_complex", fc]
    else:
        fc = "[1:a]aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]"
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(vwav), "-filter_complex", fc]
    cmd += ["-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
            "-movflags", "+faststart", str(out)]
    print("mixing and muxing ...")
    subprocess.run(cmd, check=True)
    print(f"\ndone: {out}  ({media_duration(out)/60:.2f} min)")


if __name__ == "__main__":
    main()
