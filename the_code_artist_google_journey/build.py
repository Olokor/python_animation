"""Render every chapter, join them, mix music, export the final video.

    python build.py                     # full 1080p60 build
    python build.py --quality m         # 720p30 preview build
    python build.py --scenes DNSResolution SecureConnection
    python build.py --skip-render       # only re-join and re-mix existing renders

Output: build/the_code_artist_google_journey.mp4
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import audio_config as A

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
FINAL = BUILD / "the_code_artist_google_journey.mp4"

SCENES = [
    "OpeningHook", "BrowserNavigation", "DNSResolution", "InternetRouting", "SecureConnection",
    "HTTPRequest", "ServerInfrastructure", "HTTPResponse", "BrowserRendering", "FinalRecap",
]
QUALITY = {"l": "-ql", "m": "-qm", "h": "-qh", "p": "-qp", "k": "-qk"}
QUALITY_DIR = {"l": "480p15", "m": "720p30", "h": "1080p60", "p": "1440p60", "k": "2160p60"}


def run(cmd: list[str]) -> None:
    print("  $", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, check=True, cwd=ROOT)


def need(tool: str) -> None:
    if shutil.which(tool) is None:
        sys.exit(f"{tool} was not found on PATH. Install it first (see README).")


def render(scene: str, q: str) -> Path:
    print(f"\n▶ Rendering {scene}")
    run([sys.executable, "-m", "manim", "render", QUALITY[q], "main.py", scene])
    return scene_file(scene, q)


def scene_file(scene: str, q: str) -> Path:
    path = ROOT / "media" / "videos" / "main" / QUALITY_DIR[q] / f"{scene}.mp4"
    if not path.exists():
        hits = list((ROOT / "media" / "videos").rglob(f"{scene}.mp4"))
        if not hits:
            sys.exit(f"Render for {scene} not found. Render it first or drop --skip-render.")
        path = max(hits, key=lambda p: p.stat().st_mtime)
    return path


def has_audio(path: Path) -> bool:
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return bool(out.stdout.strip())


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def join(files: list[Path]) -> Path:
    for f in files:  # the brief forbids silent output, so a voiceless chapter is a hard stop
        if not has_audio(f):
            sys.exit(f"{f.name} has no audio track. Narration failed; refusing to build a silent video.")
    BUILD.mkdir(exist_ok=True)
    listing = BUILD / "concat.txt"
    listing.write_text("".join(f"file '{f.resolve().as_posix()}'\n" for f in files), encoding="utf-8")
    joined = BUILD / "narrated.mp4"
    print("\n▶ Joining chapters")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(joined)])
    return joined


def finish(joined: Path, music: Path | None) -> None:
    total = duration(joined)
    loud = f"loudnorm=I={A.LOUDNESS_TARGET_LUFS}:TP=-1.5:LRA=11"
    if music is None:
        print("\n▶ No music configured: normalising narration only")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-af", loud,
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(FINAL)])
    else:
        if not music.exists():
            sys.exit(f"MUSIC_PATH points at {music}, which doesn't exist.")
        print(f"\n▶ Mixing music: {music.name} (ducked under the voice)")
        fade_out_start = max(0.0, total - A.MUSIC_FADE_OUT_S)
        graph = (
            f"[0:a]asplit=2[voice][key];"
            f"[1:a]volume={A.MUSIC_VOLUME_DB}dB,"
            f"afade=t=in:st=0:d={A.MUSIC_FADE_IN_S},afade=t=out:st={fade_out_start:.2f}:d={A.MUSIC_FADE_OUT_S}[bed];"
            f"[bed][key]sidechaincompress=threshold=0.03:ratio={A.MUSIC_DUCK_RATIO}:attack=20:release=400[duck];"
            f"[voice][duck]amix=inputs=2:duration=first:normalize=0,{loud}[mix]"
        )
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-stream_loop", "-1", "-i", str(music),
             "-filter_complex", graph, "-map", "0:v", "-map", "[mix]", "-t", f"{total:.3f}",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(FINAL)])
    mins, secs = divmod(duration(FINAL), 60)
    print(f"\n✔ Done: {FINAL}  ({int(mins)}:{secs:04.1f})")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--quality", "-q", choices=QUALITY, default="h", help="l, m, h (1080p60, default), p, k")
    ap.add_argument("--scenes", nargs="*", default=None, help="render only these scenes (joins all)")
    ap.add_argument("--skip-render", action="store_true", help="reuse existing renders")
    ap.add_argument("--music", type=Path, default=None, help="override MUSIC_PATH from audio_config.py")
    args = ap.parse_args()

    need("ffmpeg")
    need("ffprobe")
    targets = args.scenes or SCENES
    unknown = [s for s in targets if s not in SCENES]
    if unknown:
        sys.exit(f"Unknown scene(s): {', '.join(unknown)}. Choose from: {', '.join(SCENES)}")
    if not args.skip_render:
        for s in targets:
            render(s, args.quality)
    files = [scene_file(s, args.quality) for s in SCENES]
    joined = join(files)
    finish(joined, args.music or A.MUSIC_PATH)


if __name__ == "__main__":
    main()
