"""Windows voiceover builder for the documentary (Edge TTS + ffmpeg).

Usage (from the project folder, in a terminal):
    pip install edge-tts
    python scripts/sync_voiceover.py                 # uses renders/final.mp4
    python scripts/sync_voiceover.py path\to\video.mp4 out.mp4

Voice: en-US-GuyNeural, rate +5%, volume +0%.
Every sentence is synthesised separately and placed at its cue time from
scene_timing.json. If a sentence runs long, the following sentences are pushed
back (never overlapped). Narration of a chapter must finish before that
chapter's closing transition (chapter end minus TRANSITION seconds), so it
never talks over a transition. There is NO silent fallback: any synthesis,
timing or ffmpeg failure stops the script with a clear error.
"""
import asyncio
import json
import os
import shutil
import subprocess
import sys

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"
GAP = 0.25          # minimum silence between sentences (s)
TRANSITION = 0.8    # chapter closing fade (s): no speech inside it

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TIMING = os.path.join(HERE, "scene_timing.json")
CACHE = os.path.join(ROOT, "assets", "audio")


class VoiceoverError(RuntimeError):
    pass


def need(tool):
    if not shutil.which(tool):
        raise VoiceoverError("Required tool not found on PATH: " + tool)


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        d = float(r.stdout.strip())
    except ValueError:
        raise VoiceoverError("ffprobe could not read duration of " + path)
    if d <= 0.2:
        raise VoiceoverError("Synthesised clip is empty: " + path)
    return d


async def synth_one(text, out):
    import edge_tts
    comm = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
    await comm.save(out)


def synthesise(items):
    try:
        import edge_tts  # noqa: F401
    except ImportError:
        raise VoiceoverError("edge-tts is not installed. Run: pip install edge-tts")
    os.makedirs(CACHE, exist_ok=True)
    for key, idx, text in items:
        out = os.path.join(CACHE, "%s_%03d.mp3" % (key, idx))
        if os.path.exists(out) and os.path.getsize(out) > 1000:
            continue
        ok = False
        last = None
        for attempt in range(3):
            try:
                asyncio.run(synth_one(text, out))
                ok = os.path.exists(out) and os.path.getsize(out) > 1000
            except Exception as exc:  # network or service error
                last = exc
            if ok:
                break
        if not ok:
            if os.path.exists(out):
                os.remove(out)
            raise VoiceoverError(
                "Edge TTS failed for %s sentence %d after 3 tries (%s). "
                "Check your internet connection and retry. Text: %s"
                % (key, idx, last, text[:80]))
        print("synthesised", os.path.basename(out))


def plan(data):
    """Return list of (path, start_seconds) and print a timing report."""
    placed = []
    for sc in data["scenes"]:
        t = sc["start"]
        limit = sc["end"] - TRANSITION
        for c in sc["cues"]:
            path = os.path.join(CACHE, "%s_%03d.mp3" % (sc["key"], c["index"]))
            d = duration(path)
            start = max(c["start"], t)
            if start - c["start"] > 0.05:
                print("  note: %s #%d pushed back %.2fs" %
                      (sc["key"], c["index"], start - c["start"]))
            end = start + d
            if end > limit:
                raise VoiceoverError(
                    "%s sentence %d would end at %.1fs, past the chapter "
                    "limit %.1fs (transition). Shorten that chapter's "
                    "narration in scripts/narration_*.py and rerun "
                    "build_timing.py." % (sc["key"], c["index"], end, limit))
            placed.append((path, start))
            t = end + GAP
    return placed


def mux(video, out, placed, total):
    need("ffmpeg")
    parts = []
    labels = []
    for i, (path, start) in enumerate(placed):
        ms = int(round(start * 1000))
        parts.append("[%d:a]aresample=44100,aformat=channel_layouts=stereo,"
                     "adelay=%d|%d[a%d]" % (i + 1, ms, ms, i))
        labels.append("[a%d]" % i)
    parts.append("%samix=inputs=%d:normalize=0:duration=longest,"
                 "apad=whole_dur=%.2f,atrim=0:%.2f[aout]"
                 % ("".join(labels), len(labels), total, total))
    script = os.path.join(CACHE, "filter.txt")
    with open(script, "w") as fh:
        fh.write(";\n".join(parts))
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", video]
    for path, _ in placed:
        cmd += ["-i", path]
    tail = ["-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac",
            "-b:a", "192k", "-shortest", out]
    # ffmpeg 7+ removed -filter_complex_script (use -/filter_complex);
    # older builds only know the old name. Try the new one first.
    r = None
    for opt in ("-/filter_complex", "-filter_complex_script"):
        r = subprocess.run(cmd + [opt, script] + tail)
        if r.returncode == 0:
            break
    if r is None or r.returncode != 0:
        raise VoiceoverError("ffmpeg mux failed (exit %d)" % r.returncode)


def main():
    video = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        ROOT, "renders", "final.mp4")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        ROOT, "renders", "final_with_voice.mp4")
    try:
        need("ffmpeg")
        need("ffprobe")
        if not os.path.exists(video):
            raise VoiceoverError("Video not found: " + video)
        with open(TIMING) as fh:
            data = json.load(fh)
        items = [(s["key"], c["index"], c["text"])
                 for s in data["scenes"] for c in s["cues"]]
        synthesise(items)
        placed = plan(data)
        mux(video, out, placed, data["total_duration"])
        print("DONE:", out)
    except VoiceoverError as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()