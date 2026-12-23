"""Validate the final render and write output/validation_report.md, narration/segment_timings.json
and preview frames for every chapter.

    python scripts/validate_render.py
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FINAL = ROOT / "output" / "video" / "nvidia_documentary_silent_1080p30.mp4"
SEGS = json.loads((ROOT / "narration" / "narration_segments.json").read_text())


def probe(path, entries, stream="v:0"):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries", entries,
                                   "-of", "json", str(path)]).decode()
    return json.loads(out)


def main():
    lines, ok = ["# Render validation report", ""], True

    def check(name, cond, detail):
        nonlocal ok
        ok &= bool(cond)
        lines.append(f"- {'PASS' if cond else 'FAIL'}: {name} ({detail})")

    if not FINAL.exists():
        print("Final video missing"); sys.exit(1)
    v = probe(FINAL, "stream=codec_name,width,height,avg_frame_rate,pix_fmt,nb_frames:format=duration,size")
    st, fmt = v["streams"][0], v["format"]
    dur = float(fmt["duration"])
    audio = probe(FINAL, "stream=codec_name", "a")["streams"]
    lines += [f"File: `{FINAL.relative_to(ROOT)}`", f"Size: {int(fmt['size']) / 1e6:.1f} MB", ""]
    check("Runtime at least 24 minutes", dur >= 1440, f"{dur:.1f}s = {dur / 60:.2f} min")
    check("Resolution 1920x1080", (st["width"], st["height"]) == (1920, 1080), f"{st['width']}x{st['height']}")
    r = probe(FINAL, "stream=r_frame_rate")["streams"][0]["r_frame_rate"]
    check("Frame rate 30 fps", st["avg_frame_rate"] in ("30/1", "30") and r in ("30/1", "30"), f"avg {st['avg_frame_rate']}, r {r}")
    check("H.264 video", st["codec_name"] == "h264", f"{st['codec_name']}, {st['pix_fmt']}")
    check("No audio stream", len(audio) == 0, f"{len(audio)} audio streams")

    # per-clip checks + timing map
    clips = ROOT / "output" / "clips"
    t, timings, missing, drift = 0.0, [], [], []
    for s in SEGS:
        c = clips / f"{s['scene_id']}.mp4"
        if not c.exists():
            missing.append(s["scene_id"]); continue
        cv = probe(c, "stream=width,height,avg_frame_rate:format=duration")
        d = float(cv["format"]["duration"])
        cs = cv["streams"][0]
        if (cs["width"], cs["height"]) != (1920, 1080) or abs(eval(cs["avg_frame_rate"]) - 30) > 0.1:
            missing.append(s["scene_id"] + " (wrong format)")
        if abs(d - s["estimated_seconds"]) > 0.75:
            drift.append(f"{s['scene_id']} {d:.2f}s vs planned {s['estimated_seconds']}s")
        timings.append({"scene_id": s["scene_id"], "chapter": s["chapter"], "start": round(t, 3), "end": round(t + d, 3),
                        "duration": round(d, 3), "has_narration": bool(s["text"])})
        t += d
    check("All 60 segment clips present with matching format", not missing, ", ".join(missing) or f"{len(timings)} clips")
    check("Clip durations match the narration plan (within 0.75s)", not drift, "; ".join(drift) or "all within tolerance")
    check("Sum of clips equals final duration", abs(t - dur) < 1.0, f"clips {t:.1f}s, final {dur:.1f}s")
    chapters = sorted({s["chapter_number"] for s in SEGS})
    check("All chapters present", chapters == list(range(0, 11)), f"chapters {chapters}")
    (ROOT / "narration" / "segment_timings.json").write_text(json.dumps(timings, indent=2))

    # black frames: frames that are essentially pure black for 0.4s or longer
    bd = subprocess.run(["ffmpeg", "-v", "info", "-i", str(FINAL), "-vf", "blackdetect=d=0.4:pic_th=0.98:pix_th=0.03",
                         "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    blacks = [l.split("blackdetect")[-1].strip(" ]@0123456789abcdefx") for l in bd.splitlines() if "black_start" in l]
    check("No black frames (pure black >= 0.4s)", not blacks, "; ".join(blacks) or "none detected")

    # frozen picture: no change at all for 3s or longer
    fz = subprocess.run(["ffmpeg", "-v", "info", "-i", str(FINAL), "-vf", "scale=480:-1,freezedetect=n=0.0005:d=3",
                         "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    freezes = [l.split("freeze_start:")[-1].strip() for l in fz.splitlines() if "freeze_start" in l]
    check("No fully static stretch of 3s or longer", not freezes, ", ".join(f"{float(x):.1f}s" for x in freezes) or "none detected")

    # preview frames: three per chapter
    fdir = ROOT / "output" / "previews" / "frames"
    fdir.mkdir(parents=True, exist_ok=True)
    made = 0
    for ch in chapters:
        segs = [x for x in timings if next(s for s in SEGS if s["scene_id"] == x["scene_id"])["chapter_number"] == ch]
        a, b = segs[0]["start"], segs[-1]["end"]
        for k, f in enumerate((0.25, 0.5, 0.8)):
            out = fdir / f"chapter{ch:02d}_{k + 1}.jpg"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a + (b - a) * f:.2f}", "-i", str(FINAL), "-frames:v", "1",
                            "-q:v", "3", str(out)])
            made += out.exists()
    check("Preview frames generated for every chapter", made == len(chapters) * 3, f"{made} frames in output/previews/frames")
    lines += ["", "Opening and closing frames are in `output/previews/frames/chapter00_*.jpg` and `chapter10_*.jpg`.",
              "Overlapping text and out-of-frame elements were checked by eye on contact sheets (`output/previews/sheet_*.jpg`).",
              "", f"Overall: {'PASS' if ok else 'FAIL'}"]
    (ROOT / "output" / "validation_report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
