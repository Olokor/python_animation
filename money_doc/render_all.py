"""Render every chapter and stitch them into one video.

Examples
    python render_all.py                    # full quality 1080p60, Edge TTS voice
    python render_all.py --quality l        # quick 480p15 draft
    python render_all.py --preview          # silent timing preview, no internet needed
    python render_all.py --chapters 1 2 8   # only some chapters (still stitched in order)
    python render_all.py --jobs 3           # render up to 3 chapters at once
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHAPTERS = [
    (1, "ch01_question", "Chapter01"),
    (2, "ch02_yap", "Chapter02"),
    (3, "ch03_origins", "Chapter03"),
    (4, "ch04_measure", "Chapter04"),
    (5, "ch05_paper", "Chapter05"),
    (6, "ch06_goldsmith", "Chapter06"),
    (7, "ch07_gold_1971", "Chapter07"),
    (8, "ch08_bank_money", "Chapter08"),
    (9, "ch09_interest", "Chapter09"),
    (10, "ch10_inflation", "Chapter10"),
    (11, "ch11_savers_borrowers", "Chapter11"),
    (12, "ch12_final", "Chapter12"),
]
QUALITY_DIRS = {"l": "480p15", "m": "720p30", "h": "1080p60", "p": "1440p60", "k": "2160p60"}


def render(chapter, quality, env):
    num, module, scene = chapter
    cmd = ["manim", f"-q{quality}", str(ROOT / "chapters" / f"{module}.py"), scene]
    print(f"[{num:02d}] rendering {scene} ...", flush=True)
    result = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    if result.returncode != 0:
        sys.stderr.write(result.stdout[-3000:] + result.stderr[-3000:])
        raise SystemExit(f"[{num:02d}] {scene} failed. See the log above.")
    out = ROOT / "media" / "videos" / module / QUALITY_DIRS[quality] / f"{scene}.mp4"
    print(f"[{num:02d}] done -> {out.relative_to(ROOT)}", flush=True)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--quality", "-q", default="h", choices=QUALITY_DIRS, help="manim quality flag (default h = 1080p60)")
    ap.add_argument("--chapters", "-c", type=int, nargs="*", help="chapter numbers to render (default: all)")
    ap.add_argument("--preview", action="store_true", help="silent timing preview instead of Edge TTS")
    ap.add_argument("--jobs", "-j", type=int, default=1, help="chapters to render in parallel (default 1)")
    ap.add_argument("--output", "-o", default="output/the_money_illusion.mp4")
    args = ap.parse_args()

    env = os.environ.copy()
    env["MONEY_TTS"] = "preview" if args.preview else env.get("MONEY_TTS", "edge")
    chosen = [c for c in CHAPTERS if not args.chapters or c[0] in args.chapters]

    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        files = list(pool.map(lambda c: render(c, args.quality, env), chosen))

    out = ROOT / args.output
    out.parent.mkdir(parents=True, exist_ok=True)
    listing = out.with_suffix(".txt")
    listing.write_text("".join(f"file '{f.as_posix()}'\n" for f in files))
    # Every chapter shares codec settings, so a stream copy joins them losslessly.
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-c", "copy", "-movflags", "+faststart", str(out)], check=True)
    listing.unlink(missing_ok=True)
    print(f"\nFinished: {out}")


if __name__ == "__main__":
    main()
