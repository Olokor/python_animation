"""
render_tools.py
Shared logic for render_landscape.py and render_vertical.py:
preflight -> manim render -> audio padding/finalize -> validation.
"""
import glob
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

EDITIONS = {
    "landscape": dict(file="landscape_video.py", scene="TransformerLandscape", module="landscape_video",
                      out="Transformers_and_Attention_16x9.mp4", width=1920, height=1080, seconds=480.0),
    "vertical": dict(file="vertical_video.py", scene="TransformerVertical", module="vertical_video",
                     out="Transformers_and_Attention_9x16.mp4", width=1080, height=1920, seconds=120.0),
}

QUALITY_FLAG = {"preview": "-ql", "medium": "-qm", "final": "-qh"}


def run(cmd, env=None, check=True):
    print(">", " ".join(cmd))
    r = subprocess.run(cmd, cwd=HERE, env=env)
    if check and r.returncode != 0:
        sys.exit(r.returncode)
    return r.returncode


def newest(pattern):
    files = glob.glob(pattern, recursive=True)
    return max(files, key=os.path.getmtime) if files else None


def probe_duration(path, stream=None):
    cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]
    if stream:
        cmd = ["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries", "stream=duration",
               "-of", "csv=p=0", path]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout.strip().split("\n")[0]
    try:
        return float(out)
    except ValueError:
        return 0.0


def finalize(src, dst):
    """Pad the audio with silence to the exact video length (video is stream-copied).
    The narration itself is never trimmed, stretched or sped up."""
    vdur = probe_duration(src, "v:0") or probe_duration(src)
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", src, "-map", "0:v:0", "-map", "0:a:0", "-c:v", "copy",
           "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", "%.4f" % vdur, "-movflags", "+faststart", dst]
    run(cmd)
    return dst


def main(edition, argv):
    import argparse

    ed = EDITIONS[edition]
    ap = argparse.ArgumentParser(description="Render the %s edition." % edition)
    ap.add_argument("--quality", choices=sorted(QUALITY_FLAG), default="preview",
                    help="preview = fast low-res check, medium = 720p, final = 1080p (default: preview)")
    ap.add_argument("--sections", default="", help="comma-separated section keys for a partial render, e.g. s05,s06")
    ap.add_argument("--no-sfx", action="store_true", help="disable sound effects")
    ap.add_argument("--skip-preflight", action="store_true", help="skip the narration timing check")
    ap.add_argument("--no-validate", action="store_true")
    args = ap.parse_args(argv)

    env = os.environ.copy()
    if args.sections:
        env["TV_SECTIONS"] = args.sections
    if args.no_sfx:
        env["TV_SFX"] = "0"
    if env.get("TV_STUB_AUDIO") == "1" and args.quality == "final":
        print("Refusing to make a FINAL render with TV_STUB_AUDIO=1 (silent timing stub).")
        sys.exit(2)

    if not args.skip_preflight and not args.sections:
        rc = subprocess.run([sys.executable, "preflight.py", edition], cwd=HERE, env=env).returncode
        if rc != 0:
            print("Stopped: fix the narration timing first (see the table above).")
            sys.exit(rc)

    run([sys.executable, "-m", "manim", QUALITY_FLAG[args.quality], "--disable_caching", ed["file"], ed["scene"]],
        env=env)

    src = newest(os.path.join(HERE, "media", "videos", ed["module"], "*", ed["scene"] + ".mp4"))
    if not src:
        print("Render finished but the output MP4 was not found under media/videos.")
        sys.exit(1)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    suffix = "" if args.quality == "final" else "_" + args.quality
    dst = os.path.join(HERE, "output", ed["out"].replace(".mp4", suffix + ".mp4"))
    finalize(src, dst)
    srt = src.replace(".mp4", ".srt")
    if os.path.exists(srt):
        shutil.copy(srt, dst.replace(".mp4", ".srt"))
    print("Output:", dst)

    if not args.no_validate and not args.sections:
        cmd = [sys.executable, "validate_output.py", edition, dst]
        if args.quality != "final":
            cmd.append("--any-resolution")
        sys.exit(subprocess.run(cmd, cwd=HERE, env=env).returncode)
