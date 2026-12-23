"""Render orchestrator for the documentary.

Usage:
  python main.py check                 # verify tools and fonts
  python main.py render [ch01 ch02..]  # render chapters at 1920x1080 30 fps
  python main.py preview [ch01 ..]     # fast 480p15 preview
  python main.py concat                # join chapters into renders/final.mp4
  python main.py verify                # ffprobe checks on the final video
  python main.py all                   # check, render everything, concat, verify

Each chapter is rendered independently (one Manim process per chapter) so a
failure only costs that chapter, then they are joined in order with ffmpeg.
"""
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from config import CHAPTERS, FONT, FONT_MONO  # noqa: E402

RENDERS = os.path.join(ROOT, "renders")
MEDIA = os.path.join(RENDERS, "media")
FINAL = os.path.join(RENDERS, "final.mp4")
W, H, FPS = 1920, 1080, 30


def chapter_path(fname, cls, quality):
    res = "1080p30" if quality == "final" else "480p15"
    return os.path.join(MEDIA, "videos", fname, res, cls + ".mp4")


def run(cmd, **kw):
    print(">>", " ".join(cmd))
    return subprocess.run(cmd, **kw)


def check():
    ok = True
    missing = []
    for tool in ("ffmpeg", "ffprobe", "latex", "dvisvgm"):
        found = shutil.which(tool)
        print("%-8s %s" % (tool, found or "MISSING"))
        ok = ok and bool(found)
        if not found:
            missing.append(tool)
    # Font check: ask Manim's own text engine (works on Windows), then fall
    # back to fc-list. On Windows a miss is only a warning, because the
    # listing can be incomplete even when the fonts are installed.
    names = None
    try:
        import manimpango
        names = set(manimpango.list_fonts())
    except Exception:
        names = None
    if not names:
        fc = shutil.which("fc-list")
        if fc:
            out = subprocess.run([fc, ":", "family"], capture_output=True,
                                 text=True, encoding="utf-8",
                                 errors="replace").stdout or ""
            names = set(out.replace(",", "\n").split("\n"))
    if not names:
        print("Cannot list fonts. Make sure %s and %s are installed." %
              (FONT, FONT_MONO))
    else:
        low = " ".join(n.lower() for n in names)
        for f in (FONT, FONT_MONO):
            has = f.lower() in low
            if has:
                print("font %-18s ok" % f)
            elif sys.platform.startswith("win"):
                print("font %-18s NOT FOUND in list (warning only on "
                      "Windows; the render will show if it is really "
                      "missing)" % f)
            else:
                print("font %-18s MISSING" % f)
                ok = False
                missing.append("font " + f)
    try:
        import manim
        print("manim", manim.__version__)
    except ImportError:
        print("manim MISSING")
        ok = False
        missing.append("manim")
    if not ok:
        print("")
        print("MISSING: " + ", ".join(missing))
        print("latex/dvisvgm: install MiKTeX (https://miktex.org) and restart "
              "the terminal. ffmpeg/ffprobe: install ffmpeg and add its bin "
              "folder to PATH. Fonts: install Fira Sans and DejaVu Sans Mono.")
        raise SystemExit("Environment check failed.")


def render(keys, quality="final"):
    failed = []
    for key, cls, fname, _s, _e in CHAPTERS:
        if keys and key not in keys:
            continue
        cmd = [sys.executable, "-m", "manim", "render",
               "--media_dir", MEDIA, "--disable_caching",
               os.path.join(ROOT, "scenes", fname + ".py"), cls]
        if quality == "final":
            cmd[4:4] = ["-r", "%d,%d" % (W, H), "--fps", str(FPS)]
        else:
            cmd[4:4] = ["-ql"]
        r = run(cmd, cwd=ROOT)
        if r.returncode != 0 or not os.path.exists(
                chapter_path(fname, cls, quality)):
            failed.append(key)
            print("!! FAILED:", key)
    if failed:
        raise SystemExit("Chapters failed: " + ", ".join(failed))


def concat(quality="final"):
    listing = os.path.join(RENDERS, "concat.txt")
    with open(listing, "w") as fh:
        for _k, cls, fname, _s, _e in CHAPTERS:
            p = chapter_path(fname, cls, quality)
            if not os.path.exists(p):
                raise SystemExit("Missing chapter file: " + p)
            fh.write("file '%s'\n" % p)
    out = FINAL if quality == "final" else os.path.join(RENDERS,
                                                        "preview.mp4")
    r = run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
             "-i", listing, "-c", "copy", out])
    if r.returncode != 0:
        raise SystemExit("ffmpeg concat failed")
    print("wrote", out)


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,r_frame_rate,nb_frames,"
         "codec_name,pix_fmt:format=duration", "-of", "json", path],
        capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def verify(path=FINAL):
    if not os.path.exists(path):
        raise SystemExit("Missing: " + path)
    info = probe(path)
    st = info["streams"][0]
    dur = float(info["format"]["duration"])
    num, den = st["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    expected = CHAPTERS[-1][4]
    print(json.dumps({"width": st["width"], "height": st["height"],
                      "fps": fps, "duration_s": round(dur, 2),
                      "expected_s": expected, "codec": st["codec_name"],
                      "pix_fmt": st["pix_fmt"]}, indent=2))
    problems = []
    if (st["width"], st["height"]) != (W, H):
        problems.append("resolution is not 1920x1080")
    if abs(fps - FPS) > 0.01:
        problems.append("frame rate is not 30")
    if abs(dur - expected) > 1.0:
        problems.append("duration differs from timing table by >1 s")
    if problems:
        raise SystemExit("VERIFY FAILED: " + "; ".join(problems))
    print("VERIFY OK")


def main():
    os.makedirs(RENDERS, exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    keys = sys.argv[2:]
    if cmd == "check":
        check()
    elif cmd == "render":
        render(keys, "final")
    elif cmd == "preview":
        render(keys, "preview")
    elif cmd == "concat":
        concat("final")
    elif cmd == "verify":
        verify()
    elif cmd == "all":
        check()
        render(keys, "final")
        concat("final")
        verify()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()