"""Render every scene in order and assemble one continuous video.

Usage (run from the project root):
    python render_all.py --preview          # 854x480, 15 fps, fast check
    python render_all.py                    # final 1920x1080, 60 fps
    python render_all.py --only scenes/intro.py Opening   # one scene
Each scene starts and ends on black, so scenes join without a visual jump.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCENES = [
    ("intro", ["Opening", "Roadmap"]),
    ("part_one", ["PartOneIntro", "Truth01", "Truth02", "Truth03"]),
    ("part_one_b", ["Truth04", "Truth05", "Truth06", "PartOneOutro"]),
    ("part_two", ["PartTwoIntro", "Truth07", "Truth08", "Truth09"]),
    ("part_two_b", ["Truth10", "Truth11", "Truth12", "PartTwoOutro"]),
    ("part_three", ["PartThreeIntro", "Truth13", "Truth14", "Truth15"]),
    ("part_three_b", ["Truth16", "Truth17", "Truth18"]),
    ("conclusion", ["Conclusion"]),
]


def render(module, cls, preview):
    flags = ["-ql"] if preview else ["-r", "1920,1080", "--fps", "60"]
    cmd = [sys.executable, "-m", "manim", *flags, "--media_dir", str(ROOT / "output"),
           str(ROOT / "scenes" / (module + ".py")), cls]
    print("RENDER", module, cls, flush=True)
    subprocess.run(cmd, check=True, cwd=ROOT)   # a failure stops the build
    res = "480p15" if preview else "1080p60"
    out = ROOT / "output" / "videos" / module / res / (cls + ".mp4")
    if not out.is_file():
        raise SystemExit("Expected output missing: %s" % out)
    return out


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type",
                        "-show_entries", "format=duration", "-of", "json", str(path)],
                       capture_output=True, text=True, check=True)
    info = json.loads(r.stdout)
    kinds = [s["codec_type"] for s in info["streams"]]
    return float(info["format"]["duration"]), kinds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--only", nargs=2, metavar=("FILE", "CLASS"))
    a = ap.parse_args()
    if a.only:
        render(Path(a.only[0]).stem, a.only[1], a.preview)
        return
    files = [render(m, c, a.preview) for m, cs in SCENES for c in cs]
    lst = ROOT / "output" / "concat.txt"
    lst.write_text("".join("file '%s'\n" % f.as_posix() for f in files))
    final = ROOT / "output" / ("final_preview.mp4" if a.preview else "final.mp4")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k", "-pix_fmt", "yuv420p", str(final)],
                   check=True)
    dur, kinds = probe(final)
    print("FINAL", final, "duration %.1fs" % dur, "streams", kinds)
    if "audio" not in kinds:
        raise SystemExit("Final file has no audio stream.")


if __name__ == "__main__":
    main()
