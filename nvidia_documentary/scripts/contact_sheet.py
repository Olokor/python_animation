"""Tile evenly spaced frames of clips into contact sheets for visual QA.

    python scripts/contact_sheet.py [--final] ID [ID ...]
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sheet(sid, final=False, n=9, cols=3):
    src = ROOT / "output" / ("clips" if final else "previews/clips") / f"{sid}.mp4"
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", str(src)]).decode().strip())
    out = ROOT / "output" / "previews" / f"sheet_{sid}.jpg"
    fr = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                  "stream=avg_frame_rate", "-of", "csv=p=0", str(src)]).decode().strip()
    fps = eval(fr)
    idx = [int((k + 0.5) * dur / n * fps) for k in range(n)]
    sel = "+".join(f"eq(n\\,{i})" for i in idx)
    vf = f"select='{sel}',scale=640:-1,tile={cols}x{(n + cols - 1) // cols}"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", vf, "-vsync", "0", "-frames:v", "1",
                    "-q:v", "3", str(out)], check=True)
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for s in args:
        print(sheet(s, "--final" in sys.argv))
