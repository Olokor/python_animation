"""
Join the 7 rendered scene files into one episode video.

Usage (from the project folder, after rendering all scenes):
    python join_episode.py            # auto-detects the newest quality folder
    python join_episode.py 1080p60    # or name the quality folder yourself

Output: episode3_full.mp4 in the project folder.
Requires ffmpeg on your PATH.
"""

import subprocess
import sys
from pathlib import Path

SCENES = [
    "Ep3_Intro", "Ep3_Adapter", "Ep3_Decorator", "Ep3_Facade",
    "Ep3_Comparison", "Ep3_Challenge", "Ep3_Closing",
]
BASE = Path("media") / "videos" / "adapter_decorator_facade_video"
OUT = Path("episode3_full.mp4")


def pick_folder():
    if len(sys.argv) > 1:
        return BASE / sys.argv[1]
    folders = [f for f in BASE.iterdir()
               if f.is_dir() and all((f / (s + ".mp4")).exists() for s in SCENES)]
    if not folders:
        sys.exit("No quality folder under %s contains all 7 scene files. "
                 "Render every scene first." % BASE)
    return max(folders, key=lambda f: (f / (SCENES[0] + ".mp4")).stat().st_mtime)


def main():
    folder = pick_folder()
    missing = [s for s in SCENES if not (folder / (s + ".mp4")).exists()]
    if missing:
        sys.exit("Missing scene files in %s: %s" % (folder, ", ".join(missing)))

    list_file = Path("scene_list.txt")
    with open(list_file, "w", encoding="utf-8") as fh:
        for s in SCENES:
            fh.write("file '%s'\n" % (folder / (s + ".mp4")).resolve().as_posix())

    print("Joining scenes from", folder)
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
         "-c", "copy", str(OUT)],
        check=True,
    )
    list_file.unlink()
    print("Done:", OUT.resolve())


if __name__ == "__main__":
    main()