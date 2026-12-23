"""Render every scene in order, then join them into one MP4.

Usage (from the project folder, venv active):
    python render_all.py            # 1080p30 (default)
    python render_all.py --low      # 480p15 quick preview
"""
import shutil
import subprocess
import sys
from pathlib import Path

from factory_method_video import SCENE_ORDER

HERE = Path(__file__).parent.resolve()
SCRIPT = "factory_method_video.py"
FINAL = HERE / "media" / "Episode01_FactoryMethod.mp4"


def need(tool):
    path = shutil.which(tool)
    if not path:
        sys.exit("'%s' was not found on PATH. Install FFmpeg (see README) "
                 "and open a NEW terminal." % tool)
    return path


def main():
    low = "--low" in sys.argv
    ffmpeg, ffprobe = need("ffmpeg"), need("ffprobe")
    if low:
        args, folder = ["-ql"], "480p15"
    else:
        args, folder = ["-r", "1920,1080", "--fps", "30"], "1080p30"

    clips = []
    for name in SCENE_ORDER:
        print("=== Rendering %s ===" % name)
        cmd = [sys.executable, "-m", "manim", *args, SCRIPT, name]
        if subprocess.run(cmd, cwd=HERE).returncode != 0:
            sys.exit("Render failed for %s. Fix the error above and re-run; "
                     "finished scenes are cached." % name)
        clip = HERE / "media" / "videos" / "factory_method_video" / folder / (
            name + ".mp4")
        if not clip.exists():
            sys.exit("Expected output not found: %s" % clip)
        clips.append(clip)

    listing = HERE / "media" / "concat_list.txt"
    listing.write_text("".join("file '%s'\n" % c.as_posix() for c in clips))
    FINAL.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i",
                    str(listing), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-b:a", "192k", str(FINAL)], check=True)

    total = 0.0
    for c in clips:
        d = float(subprocess.check_output(
            [ffprobe, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", str(c)]).decode().strip())
        total += d
        print("%-28s %6.1f s" % (c.stem, d))
    print("TOTAL %.1f s (%.1f min)" % (total, total / 60))
    print("Final video:", FINAL)


if __name__ == "__main__":
    main()
