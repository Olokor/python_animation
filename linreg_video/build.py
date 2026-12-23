"""Render every scene, join them, and add the Edge TTS voiceover.

Usage:
    python tts.py                 # once: writes audio/*.mp3 + audio/durations.json
    python build.py               # full 1920x1080 / 30 fps build -> out/linear_regression.mp4
    python build.py --preview     # fast 854x480 / 15 fps check, no audio required
    python build.py --scenes scene3 scene4   # re-render only some scenes

Each scene is rendered to its own file, then joined with ffmpeg's concat
demuxer (-c copy). Audio is added last with -c:v copy, so video is encoded once.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from narration import SCENE_ORDER

HERE = Path(__file__).parent
CLASS_FOR = {"scene1": ("scenes_a.py", "Scene1"), "scene2": ("scenes_a.py", "Scene2"),
             "scene3": ("scene3.py", "Scene3"), "scene4": ("scene4.py", "Scene4"),
             "scene5": ("scene567.py", "Scene5"), "scene6": ("scene567.py", "Scene6"),
             "scene7": ("scene567.py", "Scene7")}


def run(cmd):
    print(">", " ".join(str(c) for c in cmd))
    subprocess.run([str(c) for c in cmd], check=True, cwd=HERE)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "default=nw=1:nk=1", str(path)],
                         capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def render_scene(name, preview):
    script, cls = CLASS_FOR[name]
    res = "854,480" if preview else "1920,1080"
    fps = "15" if preview else "30"
    media = HERE / ("media_preview" if preview else "media")
    run([sys.executable, "-m", "manim", "render", script, cls,
         "--resolution", res, "--frame_rate", fps,
         "--media_dir", media, "--format", "mp4", "-o", name + ".mp4",
         "--disable_caching"])
    found = list(media.rglob(name + ".mp4"))
    if not found:
        raise RuntimeError("manim did not produce " + name + ".mp4")
    return max(found, key=lambda p: p.stat().st_mtime)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--scenes", nargs="*", default=SCENE_ORDER)
    args = ap.parse_args()

    out_dir = HERE / "out"
    out_dir.mkdir(exist_ok=True)
    tag = "preview" if args.preview else "final"
    scene_dir = out_dir / ("scenes_" + tag)
    scene_dir.mkdir(exist_ok=True)

    for name in args.scenes:
        src = render_scene(name, args.preview)
        tmp = scene_dir / (name + ".part.mp4")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-c", "copy", tmp])
        tmp.replace(scene_dir / (name + ".mp4"))

    parts = [scene_dir / (n + ".mp4") for n in SCENE_ORDER]
    if not all(p.exists() for p in parts):
        print("Not all scenes rendered yet; skipping the join.")
        return 0

    listing = scene_dir / "list.txt"
    listing.write_text("".join("file '{}'\n".format(p.name) for p in parts))
    silent = out_dir / ("linear_regression_{}_silent.mp4".format(tag))
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
         "-i", listing, "-c", "copy", silent])
    print("Silent video:", silent, round(probe(silent), 1), "seconds")

    durations = HERE / "audio" / "durations.json"
    if not durations.exists():
        print("No audio/durations.json: run  python tts.py  first to add the voiceover.")
        return 0

    # One padded audio clip per scene so voice and picture stay aligned.
    padded = []
    for n in SCENE_ORDER:
        length = probe(scene_dir / (n + ".mp4"))
        wav = scene_dir / (n + ".wav")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", HERE / "audio" / (n + ".mp3"),
             "-af", "apad=whole_dur={:.3f}".format(length), "-t", "{:.3f}".format(length),
             "-ar", "44100", "-ac", "2", wav])
        padded.append(wav)
    alist = scene_dir / "audio_list.txt"
    alist.write_text("".join("file '{}'\n".format(p.name) for p in padded))
    track = scene_dir / "voice.wav"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
         "-i", alist, "-c", "copy", track])
    final = out_dir / "linear_regression.mp4"
    tmp = out_dir / "linear_regression.part.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", track,
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-shortest", tmp])
    tmp.replace(final)
    print("Final video:", final, round(probe(final), 1), "seconds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
