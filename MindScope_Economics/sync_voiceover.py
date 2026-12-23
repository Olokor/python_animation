#!/usr/bin/env python3
"""
MindScope voiceover sync
========================

Takes the silent master render plus its cue sheet, generates the narration with
Edge TTS (en-US-GuyNeural, rate +5%, volume +0%), and produces a final video
where every line lands on the animation it was written for.

How the sync works
------------------
Every narration line ("cue") has a slot in the video:  start -> anim_end -> end.
  * start..anim_end  is where that line's animations play
  * anim_end..end    is a static hold, sized from an estimated speaking time

Once the real audio is measured, each slot is retimed to fit it:
  * audio longer than the slot  -> the final (static) frame is held longer
  * audio shorter than the slot -> the static hold is trimmed
Animations are never sped up, slowed down or cut. Unnarrated transitions between
cues are kept exactly as rendered.

Requirements
------------
    pip install edge-tts
    ffmpeg + ffprobe on PATH

Usage
-----
    python sync_voiceover.py \
        --video MindScope_Economics_silent_1080p30.mp4 \
        --cues  cues.json \
        --out   MindScope_Economics_final.mp4

    # optional background music, ducked under the voice
    python sync_voiceover.py ... --music bed.mp3 --music-db -22

Outputs (next to --out):
    <out>.mp4               final video with narration
    <out>.cues_synced.json  new cue timings
    <out>.srt               caption sidecar for YouTube upload (not burned in)

TTS failures raise an error. There is no silent fallback.
"""
import argparse
import asyncio
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"
SAMPLE_RATE = 48000
TTS_RETRIES = 3          # transient network hiccups only; then we raise
TTS_CONCURRENCY = 4
MIN_TAIL = 0.12          # never cut a line closer than this to the end of its speech


class SyncError(RuntimeError):
    pass


# ----------------------------------------------------------------- helpers
def run(cmd, **kw):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, **kw)
    if r.returncode != 0:
        raise SyncError(f"Command failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r.stdout


def need(binary):
    if shutil.which(binary) is None:
        raise SyncError(f"'{binary}' was not found on PATH. Install ffmpeg first.")


def probe_duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    try:
        return float(out.strip())
    except ValueError:
        raise SyncError(f"Could not read duration of {path}")


def probe_fps(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", str(path)]).strip()
    num, den = out.split("/")
    return float(num) / float(den)


# ----------------------------------------------------------------- TTS
async def _synth_one(sem, text, mp3_path, voice, rate, volume):
    import edge_tts
    async with sem:
        last = None
        for attempt in range(1, TTS_RETRIES + 1):
            try:
                tmp = mp3_path.with_suffix(".part")
                comm = edge_tts.Communicate(text, voice, rate=rate, volume=volume)
                await comm.save(str(tmp))
                if not tmp.exists() or tmp.stat().st_size < 1000:
                    raise SyncError("Edge TTS returned an empty file")
                tmp.replace(mp3_path)
                return
            except Exception as e:  # noqa: BLE001 (we re-raise below)
                last = e
                await asyncio.sleep(1.5 * attempt)
        raise SyncError(f"Speech synthesis failed after {TTS_RETRIES} attempts for:\n  \"{text[:90]}\"\n  reason: {last!r}")


async def synth_all(jobs, voice, rate, volume):
    sem = asyncio.Semaphore(TTS_CONCURRENCY)
    await asyncio.gather(*[_synth_one(sem, t, p, voice, rate, volume) for t, p in jobs])


def make_test_tone(text, mp3_path):
    """--test-tones only: a beep sized like real speech, to check the pipeline offline."""
    words = len(text.split())
    dur = 0.2 + words / 2.75
    run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"sine=frequency=440:duration={dur:.3f}",
         "-af", "volume=0.2", str(mp3_path)])


def to_wav(src, dst):
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-ar", str(SAMPLE_RATE), "-sample_fmt", "s16", str(dst)])


def wav_frames(path):
    with wave.open(str(path), "rb") as w:
        return w.getnframes()


# ----------------------------------------------------------------- plan
def build_plan(cues, video_dur, fps, audio_secs):
    """Return list of segments: dict(kind, src_start, src_len, out_len, cue_index|None)."""
    segs = []
    t = 0.0
    for i, c in enumerate(cues):
        if c["start"] > t + 1e-6:
            segs.append(dict(kind="gap", src_start=t, src_len=c["start"] - t, out_len=c["start"] - t, cue=None))
        L = c["end"] - c["start"]
        A = c["anim_end"] - c["start"]
        need_len = audio_secs[i] + max(MIN_TAIL, c.get("pause", 0.0))
        out_len = max(A, need_len)
        segs.append(dict(kind="cue", src_start=c["start"], src_len=L, out_len=out_len, anim_len=A, cue=i))
        t = c["end"]
    if video_dur > t + 1e-6:
        segs.append(dict(kind="gap", src_start=t, src_len=video_dur - t, out_len=video_dur - t, cue=None))
    # quantize to whole frames so audio and video stay sample/frame locked
    for s in segs:
        s["src_frames"] = max(1, round(s["src_len"] * fps))
        s["out_frames"] = max(1, round(s["out_len"] * fps))
        # a cue may never be trimmed into its animation
        if s["kind"] == "cue":
            s["out_frames"] = max(s["out_frames"], round(s["anim_len"] * fps))
    return segs


def render_segment(video, seg, fps, out_path, crf, preset):
    # segment boundaries sit on frame times; seek a hair early so float rounding
    # never drops the first frame of the segment
    start = max(0.0, seg["src_start"] - 0.3 / fps)
    take = min(seg["src_frames"], seg["out_frames"])
    extra = seg["out_frames"] - take
    vf = f"trim=end_frame={take},setpts=PTS-STARTPTS"
    if extra > 0:
        vf += f",tpad=stop_mode=clone:stop_duration={(extra + 1) / fps:.6f}"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.6f}", "-i", str(video), "-an", "-vf", vf,
         "-frames:v", str(seg["out_frames"]), "-r", f"{fps:g}", "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
         "-pix_fmt", "yuv420p", "-video_track_timescale", "15360", str(out_path)])


def fmt_srt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


# ----------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--video", required=True, help="silent master render (mp4)")
    ap.add_argument("--cues", required=True, help="cues.json produced with the render")
    ap.add_argument("--out", required=True, help="output mp4 path")
    ap.add_argument("--voice", default=VOICE)
    ap.add_argument("--rate", default=RATE)
    ap.add_argument("--volume", default=VOLUME)
    ap.add_argument("--music", help="optional background music file (looped, ducked under narration)")
    ap.add_argument("--music-db", type=float, default=-22.0, help="music level in dB (default -22)")
    ap.add_argument("--crf", type=int, default=16)
    ap.add_argument("--preset", default="veryfast", help="x264 preset (veryfast default; 'slow' for best quality)")
    ap.add_argument("--work", default=None, help="working/cache folder (default: <out>_work)")
    ap.add_argument("--test-tones", action="store_true", help="TEST ONLY: beeps instead of speech, to check the pipeline offline")
    args = ap.parse_args()

    need("ffmpeg")
    need("ffprobe")
    video = Path(args.video).resolve()
    out = Path(args.out).resolve()
    if not video.exists():
        raise SyncError(f"Video not found: {video}")
    data = json.loads(Path(args.cues).read_text(encoding="utf-8"))
    cues = data["cues"]
    fps = probe_fps(video)
    vdur = probe_duration(video)
    work = Path(args.work or (str(out.with_suffix("")) + "_work"))
    (work / "tts").mkdir(parents=True, exist_ok=True)
    (work / "seg").mkdir(parents=True, exist_ok=True)
    print(f"Video {video.name}: {vdur:.1f}s @ {fps:g} fps, {len(cues)} narration cues")

    # 1) speech
    jobs, mp3s = [], []
    for c in cues:
        key = hashlib.sha1(f"{args.voice}|{args.rate}|{args.volume}|{args.test_tones}|{c['text']}".encode()).hexdigest()[:16]
        p = work / "tts" / f"{c['id']}_{key}.mp3"
        mp3s.append(p)
        if not p.exists():
            jobs.append((c["text"], p))
    if jobs:
        print(f"Synthesising {len(jobs)} lines with {args.voice} ({args.rate}) ...")
        if args.test_tones:
            for t, p in jobs:
                make_test_tone(t, p)
        else:
            try:
                import edge_tts  # noqa: F401
            except ImportError:
                raise SyncError("edge-tts is not installed. Run:  pip install edge-tts")
            asyncio.run(synth_all(jobs, args.voice, args.rate, args.volume))
    wavs, secs = [], []
    for p in mp3s:
        w = p.with_suffix(".wav")
        if not w.exists():
            to_wav(p, w)
        n = wav_frames(w)
        if n <= 0:
            raise SyncError(f"Empty audio for {p.name}")
        wavs.append(w)
        secs.append(n / SAMPLE_RATE)

    # 2) plan
    segs = build_plan(cues, vdur, fps, secs)
    longer = sum(1 for s in segs if s["kind"] == "cue" and s["out_frames"] > s["src_frames"])
    shorter = sum(1 for s in segs if s["kind"] == "cue" and s["out_frames"] < s["src_frames"])
    total_out = sum(s["out_frames"] for s in segs) / fps
    print(f"Retiming: {longer} holds extended, {shorter} holds trimmed. New length {total_out/60:.2f} min (was {vdur/60:.2f}).")

    # 3) video segments
    print("Cutting and retiming video ...")
    seg_files = []
    for k, s in enumerate(segs):
        f = work / "seg" / f"{k:04d}.mp4"
        render_segment(video, s, fps, f, args.crf, args.preset)
        seg_files.append(f)
        if (k + 1) % 25 == 0 or k == len(segs) - 1:
            print(f"  {k + 1}/{len(segs)} segments")
    lst = work / "segments.txt"
    lst.write_text("".join(f"file '{f.as_posix()}'\n" for f in seg_files), encoding="utf-8")
    vid_only = work / "video_retimed.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid_only)])

    # 4) narration track, sample-accurate
    print("Building narration track ...")
    voice_wav = work / "voice.wav"
    synced = []
    t_frames = 0
    with wave.open(str(voice_wav), "wb") as out_w:
        out_w.setnchannels(1)
        out_w.setsampwidth(2)
        out_w.setframerate(SAMPLE_RATE)
        for s in segs:
            n_total = round(s["out_frames"] / fps * SAMPLE_RATE)
            written = 0
            if s["kind"] == "cue":
                c = cues[s["cue"]]
                with wave.open(str(wavs[s["cue"]]), "rb") as w:
                    pcm = w.readframes(w.getnframes())
                n_clip = len(pcm) // 2
                if n_clip > n_total:
                    raise SyncError(f"internal: clip {c['id']} longer than its slot")
                out_w.writeframes(pcm)
                written = n_clip
                st = t_frames / fps
                synced.append({**c, "start": round(st, 3), "speech_end": round(st + n_clip / SAMPLE_RATE, 3), "end": round(st + s["out_frames"] / fps, 3)})
            if n_total > written:
                out_w.writeframes(b"\x00\x00" * (n_total - written))
            t_frames += s["out_frames"]

    # 5) mux (+ optional ducked music)
    print("Muxing ...")
    out.parent.mkdir(parents=True, exist_ok=True)
    if args.music:
        fc = (f"[1:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo,asplit=2[v1][v2];"
              f"[2:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo,volume={args.music_db}dB[m];"
              f"[m][v1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck];"
              f"[v2][duck]amix=inputs=2:duration=first:normalize=0[a]")
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(vid_only), "-i", str(voice_wav), "-stream_loop", "-1", "-i", args.music,
               "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)]
    else:
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(vid_only), "-i", str(voice_wav),
               "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-shortest", str(out)]
    run(cmd)

    stem = out.with_suffix("")
    Path(str(stem) + ".cues_synced.json").write_text(json.dumps({"cues": synced}, indent=1), encoding="utf-8")
    with open(str(stem) + ".srt", "w", encoding="utf-8") as f:
        for i, c in enumerate(synced, 1):
            f.write(f"{i}\n{fmt_srt(c['start'])} --> {fmt_srt(c['speech_end'])}\n{c['text']}\n\n")

    vd, ad = probe_duration(out), probe_duration(voice_wav)
    print(f"Done: {out}\n  length {vd/60:.2f} min, narration track {ad/60:.2f} min")
    if abs(vd - ad) > 0.2:
        print("  warning: audio and video lengths differ by more than 0.2s", file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except SyncError as e:
        print(f"\nERROR: {e}", file=sys.stderr)
        sys.exit(1)
