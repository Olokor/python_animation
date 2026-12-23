#!/usr/bin/env python3
"""Collect renders into video/, verify manifest <-> video, build a silent preview master."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCENES = [
    ("s00_cold_open", "ColdOpen"), ("s01_invent_money", "L01InventMoney"),
    ("s02_assets_liabilities", "L02AssetsLiabilities"), ("s03_systems", "L03Systems"),
    ("s04_mind_your_business", "L04MindYourBusiness"), ("s05_leverage", "L05Leverage"),
    ("s06_measuring_wealth", "L06MeasuringWealth"), ("s07_go_wide", "L07GoWide"),
    ("s08_selling", "L08Selling"), ("s09_family_home", "L09FamilyHome"),
    ("s10_failure", "L10Failure"), ("s11_finale", "Finale"), ("s11_finale", "Outro"),
]


def frames(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
                          "-show_entries", "stream=nb_read_frames,width,height,r_frame_rate", "-of", "json", str(p)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)["streams"][0]


def check(src, scene):
    m = json.loads((ROOT / "manifest" / f"{scene}.json").read_text())
    st = frames(src)
    n = int(st["nb_read_frames"])
    ok = m["fps"] == 30 and abs(m["duration"] * 30 - n) <= 2
    print(f"{scene:22s} {st['width']}x{st['height']} {n:6d} frames  {n / 30:7.2f}s  manifest {m['duration']:7.2f}s  "
          f"{len(m['beats']):3d} beats  {'OK' if ok else 'MISMATCH'}")
    return ok, n


def main():
    (ROOT / "video").mkdir(exist_ok=True)
    total, bad = 0, 0
    for f, s in SCENES:
        src = ROOT / "media" / "videos" / f / "1080p30" / f"{s}.mp4"
        if not src.exists():
            print(f"{s:22s} MISSING {src}"); bad += 1; continue
        ok, n = check(src, s)
        bad += not ok
        total += n
        (ROOT / "video" / f"{s}.mp4").write_bytes(src.read_bytes())
    sh = ROOT / "media" / "videos" / "s12_shorts" / "1920p30" / "Shorts.mp4"
    if sh.exists():
        ok, n = check(sh, "Shorts")
        bad += not ok
        (ROOT / "video" / "Shorts.mp4").write_bytes(sh.read_bytes())
    else:
        print("Shorts                 MISSING"); bad += 1
    print(f"Main video: {total / 30 / 60:.2f} min of picture before voice holds")
    if "--preview" in sys.argv:
        lst = ROOT / "video" / "_list.txt"
        lst.write_text("".join(f"file '{(ROOT / 'video' / (s + '.mp4')).as_posix()}'\n" for _, s in SCENES))
        out = ROOT / "output" / "MindScope_RichDadPoorDad_SILENT_PREVIEW.mp4"
        out.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                        "-movflags", "+faststart", str(out)], check=True)
        lst.unlink()
        print(f"Preview: {out}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
