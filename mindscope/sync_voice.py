#!/usr/bin/env python3
"""
MindScope voice sync: Edge TTS (en-US-GuyNeural, +5% rate, +0% volume) locked to
the rendered video, beat by beat.

How the sync works
------------------
Every narrated moment in the video is a "beat". The render wrote each beat's
start and end time, and its exact narration text, into manifest/<Scene>.json.
This script:

  1. Voices every beat with Edge TTS (cached, so re-runs are instant).
  2. Starts each line on the exact frame its beat starts.
  3. If a line runs longer than its beat, holds the beat's final frame until
     the line finishes. Video is never sped up or cut, audio is never
     stretched, so the voice can't drift by even a frame across 20 minutes.
  4. Muxes everything into one finished MP4 (and the same for the Shorts).

Usage
-----
    pip install edge-tts
    python sync_voice.py                 # full video
    python sync_voice.py --shorts        # the 9:16 Short
    python sync_voice.py --music bed.mp3 # optional quiet music bed

Requires ffmpeg and ffprobe on PATH. Python 3.9+.
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import hashlib
import json
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"
SAMPLE_RATE = 24000          # Edge TTS native rate
LEAD = 0.10                  # voice starts this long after the beat's first frame
TAIL = 0.30                  # breathing room kept after a line before the next beat

ROOT = Path(__file__).resolve().parent

MAIN_ORDER = [
    "ColdOpen", "L01InventMoney", "L02AssetsLiabilities", "L03Systems",
    "L04MindYourBusiness", "L05Leverage", "L06MeasuringWealth", "L07GoWide",
    "L08Selling", "L09FamilyHome", "L10Failure", "Finale", "Outro",
]


class SyncError(RuntimeError):
    pass


# ----------------------------------------------------------------- utilities
def run(cmd, **kw):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, **kw)
    if r.returncode != 0:
        raise SyncError(f"Command failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r.stdout


def need(tool):
    if shutil.which(tool) is None:
        raise SyncError(f"'{tool}' was not found on PATH. Install ffmpeg (which includes ffprobe) first.")


def probe_video(path: Path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
               "-show_entries", "stream=nb_read_frames,r_frame_rate,width,height",
               "-of", "json", str(path)])
    s = json.loads(out)["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return dict(frames=int(s["nb_read_frames"]), fps=int(num) / int(den),
                width=int(s["width"]), height=int(s["height"]))


def decode_pcm(path: Path):
    """Decode any audio file to mono float samples at SAMPLE_RATE."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "s16le", "-ac", "1",
                          "-ar", str(SAMPLE_RATE), "-"], stdout=subprocess.PIPE, check=True).stdout
    n = len(raw) // 2
    return list(struct.unpack(f"<{n}h", raw[: n * 2]))


def trim_silence(samples, thresh=200, pad=int(0.03 * SAMPLE_RATE)):
    """Trim leading/trailing near-silence so lines land exactly on their beat."""
    i, j = 0, len(samples)
    while i < j and abs(samples[i]) < thresh:
        i += 1
    while j > i and abs(samples[j - 1]) < thresh:
        j -= 1
    i = max(0, i - pad)
    j = min(len(samples), j + pad)
    return samples[i:j]


# ----------------------------------------------------------------- TTS
def cache_key(text: str, engine: str) -> str:
    tag = f"tone{TONE_WPS}" if engine == "tone" else engine
    h = hashlib.sha1(f"{tag}|{VOICE}|{RATE}|{VOLUME}|{text}".encode()).hexdigest()[:16]
    return h


async def edge_tts_one(text: str, out: Path, retries: int = 3):
    try:
        import edge_tts  # noqa: F401
    except ImportError:
        raise SyncError("edge-tts is not installed. Run: pip install edge-tts")
    import edge_tts
    last = None
    for attempt in range(1, retries + 1):
        try:
            tmp = out.with_suffix(".part.mp3")
            com = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
            await com.save(str(tmp))
            if not tmp.exists() or tmp.stat().st_size < 1000:
                raise SyncError("Edge TTS returned an empty file")
            tmp.replace(out)
            return
        except Exception as e:  # network hiccups: retry the SAME voice only
            last = e
            await asyncio.sleep(1.5 * attempt)
    raise SyncError(f"Edge TTS failed after {retries} attempts for voice {VOICE}.\n"
                    f"Text: {text[:80]}...\nLast error: {last}\n"
                    f"No other voice was substituted. Check your internet connection and retry; "
                    f"finished lines are cached.")


TONE_WPS = 2.75


def tone_one(text: str, out: Path):
    """Test engine: a soft tone as long as GuyNeural +5% would take (about 2.75 words/s)."""
    words = len(text.split())
    secs = words / TONE_WPS + 0.25
    run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"sine=frequency=220:duration={secs:.3f}",
         "-af", "volume=0.2", "-ar", str(SAMPLE_RATE), "-ac", "1", str(out)])


async def synthesize_all(lines, cache_dir: Path, engine: str, workers: int = 4):
    cache_dir.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(workers)
    paths = {}

    async def one(text):
        ext = ".mp3" if engine == "edge" else ".wav"
        p = cache_dir / f"{cache_key(text, engine)}{ext}"
        paths[text] = p
        if p.exists() and p.stat().st_size > 0:
            return
        async with sem:
            if engine == "edge":
                await edge_tts_one(text, p)
            else:
                await asyncio.get_running_loop().run_in_executor(None, tone_one, text, p)

    uniq = sorted({t for t in lines if t.strip()})
    done = 0
    tasks = [asyncio.create_task(one(t)) for t in uniq]
    for t in asyncio.as_completed(tasks):
        await t
        done += 1
        print(f"\r  voice lines {done}/{len(uniq)}", end="", flush=True)
    print()
    return paths


# ----------------------------------------------------------------- planning
def plan_scene(manifest: dict, video_info: dict, clips: dict, clip_len: dict):
    """
    Split a scene into parts and decide each freeze. Returns a list of parts:
      dict(f0, f1, hold, beat, text, voice_at)  frames are source frame indices
    and the output length in frames.
    """
    fps = video_info["fps"]
    total = video_info["frames"]
    if abs(manifest["fps"] - fps) > 0.01:
        raise SyncError(f"{manifest['scene']}: manifest was written at {manifest['fps']} fps but the video is {fps} fps. "
                        f"Re-render the scene so both match.")
    if abs(manifest["duration"] * fps - total) > 2:
        raise SyncError(f"{manifest['scene']}: manifest says {manifest['duration']:.2f}s but the video has "
                        f"{total / fps:.2f}s. The video and manifest come from different renders.")
    parts = []
    cursor = 0
    for b in manifest["beats"]:
        f0 = min(total, round(b["start"] * fps))
        f1 = min(total, round(b["end"] * fps))
        if f0 > cursor:
            parts.append(dict(f0=cursor, f1=f0, hold=0, beat=None, text=""))
        text = b["text"]
        hold = 0
        if text.strip():
            need_s = LEAD + clip_len[text] + TAIL
            have_s = (f1 - f0) / fps
            if need_s > have_s:
                hold = math.ceil((need_s - have_s) * fps)
        parts.append(dict(f0=f0, f1=f1, hold=hold, beat=b["id"], text=text))
        cursor = f1
    if cursor < total:
        parts.append(dict(f0=cursor, f1=total, hold=0, beat=None, text=""))
    return [p for p in parts if p["f1"] > p["f0"] or p["hold"] > 0]


def encode_part(src: Path, part: dict, fps: float, out: Path, crf: int, preset: str):
    n = part["f1"] - part["f0"]
    if n <= 0:
        raise SyncError("empty part")
    vf = []
    if part["hold"] > 0:
        vf.append(f"tpad=stop_mode=clone:stop={part['hold']}")
    # seek half a frame early so the first decoded frame is exactly f0
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0.0, (part['f0'] - 0.5) / fps):.6f}", "-i", str(src),
           "-frames:v", str(n + part["hold"]), "-an"]
    if vf:
        cmd += ["-vf", ",".join(vf)]
    cmd += ["-r", str(fps), "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
            "-pix_fmt", "yuv420p", "-video_track_timescale", "90000", str(out)]
    run(cmd)
    return out


# ----------------------------------------------------------------- main build
def build(scenes, video_dir: Path, manifest_dir: Path, out_path: Path, engine: str,
          crf: int, preset: str, jobs: int, music: Path | None, music_db: float, keep: bool):
    need("ffmpeg"); need("ffprobe")
    manifests, infos, srcs = {}, {}, {}
    for s in scenes:
        mp = manifest_dir / f"{s}.json"
        vp = video_dir / f"{s}.mp4"
        if not mp.exists():
            raise SyncError(f"Missing manifest: {mp}")
        if not vp.exists():
            raise SyncError(f"Missing scene video: {vp}")
        manifests[s] = json.loads(mp.read_text())
        srcs[s] = vp
    print(f"Checking {len(scenes)} scene videos...")
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        for s, info in zip(scenes, ex.map(lambda s: probe_video(srcs[s]), scenes)):
            infos[s] = info
    fps = infos[scenes[0]]["fps"]

    lines = [b["text"] for s in scenes for b in manifests[s]["beats"]]
    print(f"Voicing {sum(1 for t in lines if t.strip())} lines with {VOICE if engine == 'edge' else 'TEST TONE'} ({RATE})")
    clips = asyncio.run(synthesize_all(lines, ROOT / ".voice_cache", engine))

    pcm, clip_len = {}, {}
    for t, p in clips.items():
        s = trim_silence(decode_pcm(p))
        if not s:
            raise SyncError(f"Voice clip is silent for line: {t[:60]}")
        pcm[t] = s
        clip_len[t] = len(s) / SAMPLE_RATE

    # plan every scene, then lay out one global timeline
    work = Path(tempfile.mkdtemp(prefix="mindscope_sync_"))
    parts_all = []          # (scene, part, part_file)
    voice_events = []       # (out_seconds, text)
    report = []
    out_frame = 0
    for s in scenes:
        parts = plan_scene(manifests[s], infos[s], clips, clip_len)
        for i, p in enumerate(parts):
            f = work / f"{s}_{i:04d}.mp4"
            parts_all.append((s, p, f))
            if p["text"].strip():
                voice_events.append(((out_frame / fps) + LEAD, p["text"]))
                report.append(dict(scene=s, beat=p["beat"], start=round(out_frame / fps, 3),
                                   beat_seconds=round((p["f1"] - p["f0"]) / fps, 3),
                                   voice_seconds=round(clip_len[p["text"]], 3),
                                   hold_added=round(p["hold"] / fps, 3), text=p["text"]))
            out_frame += (p["f1"] - p["f0"]) + p["hold"]
    total_s = out_frame / fps
    holds = sum(r["hold_added"] for r in report)
    print(f"Timeline: {total_s / 60:.2f} min, {len(parts_all)} parts, {holds:.1f}s of frame holds "
          f"across {sum(1 for r in report if r['hold_added'] > 0)} beats")

    # video parts
    print("Encoding video parts...")
    done = [0]

    def enc(item):
        s, p, f = item
        encode_part(srcs[s], p, fps, f, crf, preset)
        done[0] += 1
        print(f"\r  {done[0]}/{len(parts_all)}", end="", flush=True)

    with ThreadPoolExecutor(max_workers=jobs) as ex:
        list(ex.map(enc, parts_all))
    print()
    lst = work / "parts.txt"
    lst.write_text("".join(f"file '{f.as_posix()}'\n" for _, _, f in parts_all))
    silent = work / "video.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(silent)])

    # audio timeline
    print("Building the voice track...")
    n_total = int(math.ceil(total_s * SAMPLE_RATE)) + SAMPLE_RATE
    voice_wav = work / "voice.wav"
    try:
        import numpy as np
        buf = np.zeros(n_total, dtype=np.int32)
        for t0, text in voice_events:
            start = int(round(t0 * SAMPLE_RATE))
            clip = np.asarray(pcm[text], dtype=np.int32)[: max(0, n_total - start)]
            buf[start:start + len(clip)] += clip
        data = np.clip(buf, -32768, 32767).astype("<i2").tobytes()
    except ImportError:
        buf = [0] * n_total
        for t0, text in voice_events:
            start = int(round(t0 * SAMPLE_RATE))
            for k, v in enumerate(pcm[text]):
                idx = start + k
                if idx < n_total:
                    x = buf[idx] + v
                    buf[idx] = 32767 if x > 32767 else (-32768 if x < -32768 else x)
        data = struct.pack(f"<{len(buf)}h", *buf)
    with wave.open(str(voice_wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SAMPLE_RATE)
        w.writeframes(data)

    # mux (optional music bed underneath, voice untouched)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if music:
        if not music.exists():
            raise SyncError(f"Music file not found: {music}")
        run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(voice_wav), "-stream_loop", "-1", "-i", str(music),
             "-filter_complex",
             f"[2:a]volume={music_db}dB,afade=t=in:d=2,afade=t=out:st={max(0, total_s - 4):.2f}:d=4[m];"
             f"[1:a][m]amix=inputs=2:duration=first:normalize=0[a]",
             "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-t", f"{total_s:.3f}", "-movflags", "+faststart", str(out_path)])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(voice_wav),
             "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-t", f"{total_s:.3f}", "-movflags", "+faststart", str(out_path)])

    rep = out_path.with_suffix(".sync_report.csv")
    with open(rep, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(report[0].keys()))
        w.writeheader(); w.writerows(report)
    if not keep:
        shutil.rmtree(work, ignore_errors=True)
    print(f"\nDone: {out_path}  ({total_s / 60:.2f} min)")
    print(f"Per-beat timing report: {rep}")
    return out_path


def main():
    ap = argparse.ArgumentParser(description="Voice the MindScope video with Edge TTS and lock it to the picture.")
    ap.add_argument("--shorts", action="store_true", help="build the 9:16 Short instead of the main video")
    ap.add_argument("--video-dir", default=str(ROOT / "video"), help="folder with the silent scene videos")
    ap.add_argument("--manifest-dir", default=str(ROOT / "manifest"), help="folder with the beat manifests")
    ap.add_argument("--out", default=None, help="output MP4 path")
    ap.add_argument("--engine", choices=["edge", "tone"], default="edge",
                    help="'edge' = Edge TTS GuyNeural (default). 'tone' = offline test tones, for checking the pipeline only")
    ap.add_argument("--music", default=None, help="optional music file for a quiet bed under the voice")
    ap.add_argument("--music-db", type=float, default=-24.0, help="music level in dB (default -24)")
    ap.add_argument("--crf", type=int, default=18, help="x264 quality (lower = better, default 18)")
    ap.add_argument("--preset", default="medium", help="x264 preset (default medium; use 'fast' to speed up)")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) // 2), help="parallel encodes")
    ap.add_argument("--tone-wps", type=float, default=2.75, help=argparse.SUPPRESS)
    ap.add_argument("--scenes", default=None, help="comma-separated subset of scenes (for quick checks)")
    ap.add_argument("--keep-temp", action="store_true", help="keep the working folder for inspection")
    a = ap.parse_args()

    global TONE_WPS
    TONE_WPS = a.tone_wps
    scenes = ["Shorts"] if a.shorts else MAIN_ORDER
    if a.scenes:
        scenes = [x.strip() for x in a.scenes.split(",") if x.strip()]
    default_out = ROOT / "output" / ("MindScope_RichDadPoorDad_Shorts_1080x1920.mp4" if a.shorts
                                     else "MindScope_RichDadPoorDad_1080p30.mp4")
    try:
        build(scenes, Path(a.video_dir), Path(a.manifest_dir), Path(a.out) if a.out else default_out,
              a.engine, a.crf, a.preset, a.jobs, Path(a.music) if a.music else None, a.music_db, a.keep_temp)
    except SyncError as e:
        print(f"\nERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
