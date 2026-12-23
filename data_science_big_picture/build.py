"""
Render every scene with Manim Voiceover (Edge TTS) and join them into one 16:9 video.

    python build.py              # final: 1920x1080 @ 30 fps  -> final/Data_Science_The_Big_Picture.mp4
    python build.py --preview    # fast draft: 854x480 @ 15 fps (still 16:9)
    python build.py Scene3_Analytics --preview   # render only the named scene(s), no join

Narration audio is created by manim-voiceover while each scene renders and is already
inside each scene's .mp4. Joining uses ffmpeg stream copy, so audio is never mixed twice.
If Edge TTS cannot be reached the render stops with an error: no voice is ever swapped.
"""
import subprocess
import sys
from pathlib import Path

SCENES = [
    "Scene1_Intro",
    "Scene2_Hierarchy",
    "Scene3_Analytics",
    "Scene4_ML",
    "Scene5_Deep",
    "Scene6_LLM",
    "Scene7_BigPicture",
]
HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "data_science_big_picture.py"


def duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
 "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def main():
    args = sys.argv[1:]
    preview = "--preview" in args
    names = [a for a in args if not a.startswith("--")]
    scenes = names or SCENES
    w, h, fps = (854, 480, 15) if preview else (1920, 1080, 30)
    folder = HERE / "media" / "videos" / SCRIPT.stem / f"{h}p{fps}"

    clips = []
    for s in scenes:
        print(f"\n=== Rendering {s} ({w}x{h} @ {fps} fps) ===", flush=True)
        cmd = [sys.executable, "-m", "manim", "render", str(SCRIPT), s,
               "-r", f"{w},{h}", "--fps", str(fps),
               "--media_dir", str(HERE / "media")]
        if subprocess.run(cmd, cwd=HERE).returncode != 0:
            sys.exit(f"\nRender failed in {s}. Fix the error above and re-run; "
                     "scenes already rendered are cached.")
        clips.append(folder / f"{s}.mp4")

    total = 0.0
    for c in clips:
        d = duration(c)
        total += d
        print(f"  {c.name:28s} {d:6.1f} s")
    print(f"  {'TOTAL':28s} {total:6.1f} s  ({total / 60:.2f} min)")
    if total > 600:
        print("  WARNING: longer than 10 minutes. Shorten narration or pauses (see README).")

    if names:
        return
    out_dir = HERE / "final"
    out_dir.mkdir(exist_ok=True)
    listing = out_dir / "clips.txt"
    listing.write_text("".join(f"file '{c.as_posix()}'\n" for c in clips), encoding="utf-8")
    out = out_dir / ("Data_Science_The_Big_Picture_PREVIEW.mp4" if preview
                     else "Data_Science_The_Big_Picture.mp4")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-c", "copy", str(out)], check=True)
    print(f"\nDone: {out}  ({duration(out) / 60:.2f} min)")


if __name__ == "__main__":
    main()
