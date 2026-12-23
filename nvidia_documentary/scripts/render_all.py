"""Render every segment as its own clip, then concatenate with FFmpeg (stream copy).

Usage:
    python scripts/render_all.py                 # everything, final quality
    python scripts/render_all.py CH03_SC01 ...   # only some segments
    python scripts/render_all.py --preview       # 854x480@15 drafts into output/previews/clips
    python scripts/render_all.py --jobs 2 --force
    python scripts/render_all.py --concat-only
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
SEGS = json.loads((ROOT / "narration" / "narration_segments.json").read_text())
IDS = [s["scene_id"] for s in SEGS]
FINAL = ROOT / "output" / "video" / "nvidia_documentary_silent_1080p30.mp4"


def module_for(sid):
    if sid == "INTRO":
        return "intro.py"
    if sid == "OUTRO":
        return "outro.py"
    return f"chapter{sid[2:4]}.py"


def render(sid, preview, force):
    out_dir = ROOT / "output" / ("previews/clips" if preview else "clips")
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / f"{sid}.mp4"
    if dst.exists() and not force:
        return sid, True, 0.0, "cached"
    media = ROOT / "media" / ("preview" if preview else "final") / sid
    shutil.rmtree(media, ignore_errors=True)
    env = dict(os.environ, PYTHONPATH=str(ROOT), DOC_QUALITY="preview" if preview else "final")
    cmd = [sys.executable, "-m", "manim", "render", "-v", "WARNING", "--disable_caching",
           "--progress_bar", "none", "--media_dir", str(media), "-o", f"{sid}.mp4",
           str(ROOT / "scenes" / module_for(sid)), sid]
    t = time.time()
    p = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    found = list(media.rglob(f"{sid}.mp4"))
    log = (p.stdout + p.stderr)
    (ROOT / "media" / "logs").mkdir(parents=True, exist_ok=True)
    (ROOT / "media" / "logs" / f"{sid}.log").write_text(log)
    if p.returncode != 0 or not found:
        return sid, False, time.time() - t, log[-1500:]
    tmp = out_dir / f"{sid}.partial.mp4"
    shutil.move(str(found[0]), tmp)
    tmp.replace(dst)
    shutil.rmtree(media, ignore_errors=True)
    note = " ".join(l for l in log.splitlines() if "[timing]" in l)
    return sid, True, time.time() - t, note


def concat():
    clips = ROOT / "output" / "clips"
    missing = [i for i in IDS if not (clips / f"{i}.mp4").exists()]
    if missing:
        print("Cannot concatenate, missing clips:", missing)
        return False
    # Manim clips carry uneven timestamps at their internal joins (and one extra frame), which skews
    # the averaged frame rate after a plain concat. Rewrap the raw H.264 stream at exactly 30 fps:
    # lossless, no re-encode, and every frame lands on a 1/30 s grid.
    raw = clips / "all.h264"
    with open(raw, "wb") as out:
        for i in IDS:
            r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clips / f"{i}.mp4"), "-c:v", "copy", "-an",
                                "-bsf:v", "h264_mp4toannexb", "-f", "h264", "-"], capture_output=True)
            if r.returncode != 0:
                print("extract failed", i, r.stderr.decode()[-400:])
                return False
            out.write(r.stdout)
    FINAL.parent.mkdir(parents=True, exist_ok=True)
    tmp = FINAL.with_suffix(".partial.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-fflags", "+genpts", "-framerate", "30", "-f", "h264", "-i", str(raw),
                        "-c:v", "copy", "-an", "-video_track_timescale", "30", "-movflags", "+faststart", str(tmp)])
    raw.unlink(missing_ok=True)
    if r.returncode != 0:
        return False
    tmp.replace(FINAL)  # replace, not rename: Windows rename refuses to overwrite an existing file
    print("Wrote", FINAL)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--concat-only", action="store_true")
    a = ap.parse_args()
    ok = True
    if not a.concat_only:
        ids = a.ids or IDS
        with ThreadPoolExecutor(a.jobs) as ex:
            for sid, good, secs, note in ex.map(lambda i: render(i, a.preview, a.force or bool(a.ids)), ids):
                print(f"{'OK  ' if good else 'FAIL'} {sid:11s} {secs:6.1f}s {note}", flush=True)
                ok &= good
    if not a.preview and not a.ids and ok:
        ok &= concat()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
