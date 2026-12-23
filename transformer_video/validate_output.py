"""
validate_output.py
Measures a rendered MP4 and reports PASS / FAIL for each requirement.

    python validate_output.py landscape output\\Transformers_and_Attention_16x9.mp4
    python validate_output.py vertical  output\\Transformers_and_Attention_9x16.mp4

Checks: dimensions, frame rate, total runtime, audio presence, audio duration vs
video duration, narration coverage (silence analysis), and, from the render's
timing report, safe-area warnings and per-section overruns.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = {
    "landscape": dict(w=1920, h=1080, seconds=480.0, report="TransformerLandscape"),
    "vertical": dict(w=1080, h=1920, seconds=120.0, report="TransformerVertical"),
}


def ffprobe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", path],
                         capture_output=True, text=True)
    return json.loads(out.stdout)


def silence_fraction(path, duration):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-vn", "-af", "silencedetect=noise=-45dB:d=2.0", "-f", "null", "-"],
                       capture_output=True, text=True)
    total = 0.0
    longest = 0.0
    for m in re.finditer(r"silence_duration: ([0-9.]+)", r.stderr):
        d = float(m.group(1))
        total += d
        longest = max(longest, d)
    return total / duration if duration else 1.0, longest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edition", choices=sorted(SPEC))
    ap.add_argument("video")
    ap.add_argument("--any-resolution", action="store_true", help="skip the exact 1080p size check (preview renders)")
    a = ap.parse_args()
    spec = SPEC[a.edition]

    results = []

    def check(name, ok, detail):
        results.append(ok)
        print("%-4s %-34s %s" % ("PASS" if ok else "FAIL", name, detail))

    info = ffprobe(a.video)
    vs = [s for s in info.get("streams", []) if s["codec_type"] == "video"]
    au = [s for s in info.get("streams", []) if s["codec_type"] == "audio"]
    check("video stream present", bool(vs), "")
    if not vs:
        sys.exit(1)
    v = vs[0]
    w, h = int(v["width"]), int(v["height"])
    if a.any_resolution:
        check("aspect ratio", abs(w / h - spec["w"] / spec["h"]) < 0.01, "%dx%d" % (w, h))
    else:
        check("dimensions", (w, h) == (spec["w"], spec["h"]), "%dx%d (want %dx%d)" % (w, h, spec["w"], spec["h"]))
    num, den = v["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    if a.any_resolution:
        check("frame rate", fps > 0, "%.2f fps (preview renders use a lower rate)" % fps)
    else:
        check("frame rate", abs(fps - 30.0) < 0.01, "%.2f fps (want 30)" % fps)
    vdur = float(v.get("duration") or info["format"]["duration"])
    check("video runtime", abs(vdur - spec["seconds"]) <= 0.1, "%.3fs (want %.1fs +/- 0.1)" % (vdur, spec["seconds"]))
    check("audio stream present", bool(au), "")
    if au:
        adur = float(au[0].get("duration") or info["format"]["duration"])
        check("audio duration matches video", abs(adur - vdur) <= 0.1, "audio %.3fs, video %.3fs" % (adur, vdur))
        frac, longest = silence_fraction(a.video, vdur)
        check("narration coverage", frac < 0.2 and longest < 6.0,
              "silence %.1f%% of runtime, longest silent gap %.1fs" % (frac * 100, longest))

    rep_path = os.path.join(HERE, "media", "timing", spec["report"] + ".json")
    if os.path.exists(rep_path):
        rep = json.load(open(rep_path))
        warns = rep.get("safe_area_warnings", [])
        check("safe-area margins", not warns, "%d object(s) outside the safe area" % len(warns))
        for wmsg in warns[:5]:
            print("       " + wmsg)
        over = [s for s in rep["sections"] if s["overrun_seconds"] > 0.05]
        worst = max([s["overrun_seconds"] for s in rep["sections"]] + [0.0])
        detail = ", ".join("%s +%.2fs" % (s["key"], s["overrun_seconds"]) for s in over) or "all sections met their deadlines"
        check("section timing", worst < 2.0, detail + (" (absorbed by later holds)" if over and worst < 2.0 else ""))
        check("scene rendering report", abs(rep.get("total_seconds", 0) - spec["seconds"]) <= 0.1,
              "scene reported %.3fs" % rep.get("total_seconds", 0))
    else:
        print("note: timing report not found (%s); skipped safe-area and section checks" % rep_path)

    print("")
    print("ALL CHECKS PASSED" if all(results) else "SOME CHECKS FAILED")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
