"""
Render the full video (and optionally the short), then stitch the parts.

Usage
    python render_all.py                 # 1080p30 main video
    python render_all.py --short         # also render the 9:16 short
    python render_all.py --quality l     # quick 480p preview of everything
    python render_all.py --only S06Pipeline S07VisualQA   # re-render some parts, then re-stitch

Output
    output/how_chatgpt_sees_images_16x9.mp4
    output/how_chatgpt_sees_images_short_9x16.mp4   (with --short)

Scenes render one after another on purpose: they share the voiceover cache
(media/voiceovers/cache.json), and parallel writers would corrupt it.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
QUALITY_DIR = {"l": "480p30", "m": "720p30", "h": "1080p30", "k": "2160p30"}


def run(cmd: list[str]) -> None:
    print("\n$ " + " ".join(cmd), flush=True)
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode != 0:
        sys.exit(f"Command failed with exit code {result.returncode}. Fix the error above and re-run.")


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return float(out.stdout.strip() or 0)


def stitch(parts: list[Path], target: Path) -> None:
    listing = OUT / "concat_list.txt"
    listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
         "-c", "copy", "-movflags", "+faststart", str(target)])
    listing.unlink(missing_ok=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quality", choices=list(QUALITY_DIR), default="h")
    ap.add_argument("--short", action="store_true", help="also render the 9:16 short")
    ap.add_argument("--short-only", action="store_true")
    ap.add_argument("--only", nargs="*", help="scene class names to (re)render before stitching")
    args = ap.parse_args()

    if not (ROOT / "assets" / "meta.json").exists():
        run([sys.executable, "assets/generate_assets.py"])

    sys.path.insert(0, str(ROOT))
    from main import SCENES

    OUT.mkdir(exist_ok=True)
    qdir = QUALITY_DIR[args.quality]
    t0 = time.time()

    if not args.short_only:
        todo = args.only if args.only else SCENES
        for name in todo:
            if name not in SCENES:
                sys.exit(f"Unknown scene {name}. Options: {', '.join(SCENES)}")
            run(["manim", f"-q{args.quality}", "--fps", "30", "main.py", name])
            if not (ROOT / "media" / "videos" / "main" / qdir / f"{name}.mp4").exists():
                sys.exit(f"Manim finished but {name}.mp4 was not produced. See the log above.")

        parts = [ROOT / "media" / "videos" / "main" / qdir / f"{n}.mp4" for n in SCENES]
        missing = [p.name for p in parts if not p.exists()]
        if missing:
            sys.exit(f"Missing rendered parts: {', '.join(missing)}. Render them first.")

        target = OUT / "how_chatgpt_sees_images_16x9.mp4"
        stitch(parts, target)
        total = duration(target)
        print("\nPart durations:")
        for p in parts:
            print(f"  {p.stem:<24} {duration(p) / 60:5.2f} min")
        print(f"\nMain video: {target}  ({total / 60:.1f} minutes)")

    if args.short or args.short_only:
        run(["manim", f"-q{args.quality}", "short_video.py", "ShortVideo"])
        src = next((ROOT / "media" / "videos" / "short_video").glob("*/ShortVideo.mp4"))
        target = OUT / "how_chatgpt_sees_images_short_9x16.mp4"
        target.write_bytes(src.read_bytes())
        print(f"Short: {target}  ({duration(target):.0f} seconds)")

    print(f"\nDone in {(time.time() - t0) / 60:.1f} minutes.")


if __name__ == "__main__":
    main()
