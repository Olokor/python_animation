"""MindScope GTA 6 documentary pipeline.

Usage:
  python main.py check                 validate environment and script
  python main.py audio                 generate narration + timings.json
  python main.py render [chapters] [--quality preview|final]
  python main.py assemble [--quality preview|final]
  python main.py all [--quality preview|final]
  python main.py qc [--quality preview|final]
  python main.py thumbnail
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

CHAPTERS = [  # (chapter id, module file, scene class)
    ("intro", "intro.py", "Intro"),
    ("business", "business.py", "Business"),
    ("technology", "technology.py", "Technology"),
    ("psychology", "psychology.py", "Psychology"),
    ("economics", "economics.py", "Economics"),
    ("future", "future.py", "Future"),
    ("conclusion", "conclusion.py", "Conclusion"),
]
QUALITY = {
    "preview": {"w": 854, "h": 480, "fps": 15, "crf": "30", "preset": "veryfast", "subdir": "preview"},
    "final": {"w": 1920, "h": 1080, "fps": 30, "crf": "18", "preset": "veryfast", "subdir": "final"},
}
FINAL_NAME = "MindScope_GTA6_The_Billion_Dollar_Game.mp4"
RENDERS = ROOT / "renders"


class PipelineError(RuntimeError):
    pass


def sh(cmd, **kw):
    p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if p.returncode != 0:
        raise PipelineError("Command failed: %s\n%s" % (" ".join(map(str, cmd)), (p.stderr or p.stdout)[-1500:]))
    return p


def cmd_check(_args=None):
    problems = []
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            problems.append("%s not found on PATH" % tool)
    for mod in ("manim", "edge_tts", "numpy"):
        try:
            __import__(mod)
        except ImportError:
            problems.append("python package '%s' missing (pip install -r requirements.txt)" % mod)
    from services import speech_service as ss
    try:
        script = ss.parse_script()
    except Exception as exc:  # noqa: BLE001
        problems.append("script error: %s" % exc)
        script = {}
    for cid, fname, _cls in CHAPTERS:
        if not (ROOT / "scenes" / fname).exists():
            problems.append("missing scene file %s" % fname)
        if script and cid not in script:
            problems.append("chapter '%s' missing from narration/script.txt" % cid)
    if shutil.which("ffmpeg"):
        filters = sh(["ffmpeg", "-hide_banner", "-filters"]).stdout
        for f in ("sidechaincompress", "alimiter", "amix", "adelay"):
            if f not in filters:
                problems.append("ffmpeg lacks the '%s' filter" % f)
    if problems:
        raise PipelineError("Environment check failed:\n - " + "\n - ".join(problems))
    print("[check] OK. Manim, edge-tts, FFmpeg and script all valid.")


def cmd_audio(args=None):
    from services import speech_service as ss
    force = bool(args and getattr(args, "force", False))
    timings = ss.generate_all(force=force)
    total = sum(v["total"] for v in timings.values())
    print("[audio] total narration timeline: %.1fs (%.1f min)" % (total, total / 60))
    if not 15 * 60 <= total <= 18 * 60:
        print("[audio] NOTE: target is 15-18 minutes. Edit narration/script.txt pacing if needed.")


def chapter_video(chapter, quality):
    return RENDERS / QUALITY[quality]["subdir"] / "chapters" / (chapter + ".mp4")


def render_chapter(chapter, quality):
    entry = next((c for c in CHAPTERS if c[0] == chapter), None)
    if entry is None:
        raise PipelineError("Unknown chapter '%s'. Choices: %s" % (chapter, [c[0] for c in CHAPTERS]))
    _cid, fname, cls = entry
    q = QUALITY[quality]
    media = RENDERS / q["subdir"] / "media"
    out_name = "%s_silent.mp4" % chapter
    cmd = [sys.executable, "-m", "manim", "render", str(ROOT / "scenes" / fname), cls,
           "-r", "%d,%d" % (q["w"], q["h"]), "--fps", str(q["fps"]),
           "--media_dir", str(media), "-o", out_name, "--disable_caching"]
    print("[render] %s @ %dx%d %dfps" % (chapter, q["w"], q["h"], q["fps"]))
    sh(cmd, cwd=str(ROOT))
    found = list(media.rglob(out_name))
    if not found:
        raise PipelineError("Manim finished but %s was not found" % out_name)
    return found[0]


def mux_chapter(chapter, silent, quality):
    from services import audio_sync
    mixed = audio_sync.mix_chapter(chapter)
    out = chapter_video(chapter, quality)
    out.parent.mkdir(parents=True, exist_ok=True)
    q = QUALITY[quality]
    audio_len = audio_sync.chapter_total(chapter)
    vid_len = probe(silent)["duration"]
    # video is the master clock; pad audio with silence if the video runs longer
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", mixed,
        "-filter_complex", "[1:a]apad[a]", "-map", "0:v", "-map", "[a]",
        "-c:v", "libx264", "-preset", q["preset"], "-crf", q["crf"], "-pix_fmt", "yuv420p",
        "-r", str(q["fps"]), "-c:a", "aac", "-b:a", "192k", "-t", "%.3f" % max(vid_len, audio_len),
        out])
    drift = vid_len - audio_len
    print("[mux] %s video %.2fs audio %.2fs drift %+.2fs" % (chapter, vid_len, audio_len, drift))
    if abs(drift) > 1.5:
        print("[mux] WARNING: %s drift above 1.5s. Check [sync warning] lines in the render log." % chapter)
    return out


def cmd_render(args):
    chapters = args.chapters or [c[0] for c in CHAPTERS]
    for ch in chapters:
        silent = render_chapter(ch, args.quality)
        mux_chapter(ch, silent, args.quality)


def cmd_assemble(args):
    q = QUALITY[args.quality]
    parts = []
    for cid, _f, _c in CHAPTERS:
        p = chapter_video(cid, args.quality)
        if not p.exists():
            raise PipelineError("Missing chapter render: %s" % p)
        parts.append(p)
    out_dir = RENDERS / q["subdir"]
    lst = out_dir / "concat.txt"
    lst.write_text("".join("file '%s'\n" % p.resolve() for p in parts), encoding="utf-8")
    out = out_dir / FINAL_NAME
    # re-encode (not stream copy) so audio/video stay in sync across joins
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
        "-c:v", "libx264", "-preset", q["preset"], "-crf", q["crf"], "-pix_fmt", "yuv420p",
        "-r", str(q["fps"]), "-c:a", "aac", "-b:a", "192k", out])
    print("[assemble] wrote %s" % out)
    return out


def probe(path):
    p = sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    data = json.loads(p.stdout)
    v = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    num, den = (v["r_frame_rate"].split("/") + ["1"])[:2] if v else ("0", "1")
    return {
        "w": int(v["width"]) if v else 0, "h": int(v["height"]) if v else 0,
        "fps": float(num) / float(den) if v else 0.0,
        "duration": float(data["format"]["duration"]), "has_audio": a is not None,
    }


def cmd_qc(args):
    q = QUALITY[args.quality]
    out = RENDERS / q["subdir"] / FINAL_NAME
    if not out.exists():
        raise PipelineError("Nothing to check: %s does not exist" % out)
    info = probe(out)
    issues = []
    if (info["w"], info["h"]) != (q["w"], q["h"]):
        issues.append("resolution %dx%d, expected %dx%d" % (info["w"], info["h"], q["w"], q["h"]))
    if abs(info["fps"] - q["fps"]) > 0.01:
        issues.append("fps %.2f, expected %d" % (info["fps"], q["fps"]))
    if not info["has_audio"]:
        issues.append("no audio stream")
    from services import audio_sync
    timings = audio_sync.load_timings()
    audio_sum = sum(v["total"] for v in timings.values())
    if info["duration"] < audio_sum - 1.0:
        issues.append("video %.1fs shorter than narration %.1fs" % (info["duration"], audio_sum))

    # black frames (more than 1.5s of black is a problem; short fades are fine)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-vf", "blackdetect=d=1.5:pix_th=0.02",
                        "-an", "-f", "null", "-"], capture_output=True, text=True)
    black = re.findall(r"black_start:([\d.]+).*?black_duration:([\d.]+)", r.stderr)
    for s, d in black:
        issues.append("black frames at %.1fs for %.1fs" % (float(s), float(d)))

    # audio levels
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128=peak=true", "-vn",
                        "-f", "null", "-"], capture_output=True, text=True)
    m_lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    m_peak = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    lufs = float(m_lufs[-1]) if m_lufs else None
    peak = float(m_peak[-1]) if m_peak else None
    if lufs is not None and not -24 <= lufs <= -12:
        issues.append("loudness %.1f LUFS outside -24..-12" % lufs)
    if peak is not None and peak > -0.1:
        issues.append("true peak %.1f dBFS is clipping" % peak)

    print("[qc] %dx%d %.0ffps %.1fs (%.1f min) loudness=%s LUFS" %
          (info["w"], info["h"], info["fps"], info["duration"], info["duration"] / 60, lufs))
    print("[qc] chapters expected: %s" % ", ".join(c[0] for c in CHAPTERS))
    if issues:
        raise PipelineError("QC failed:\n - " + "\n - ".join(issues))
    print("[qc] automated checks passed. Still review text overlap and framing by eye in the preview.")


def cmd_thumbnail(_args=None):
    """Background plate for the thumbnail: neon skyline gradient. Add text in your editor."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    import random
    w, h = 1920, 1080
    y = np.linspace(0, 1, h)[:, None]
    top, mid, bot = np.array([11, 16, 48]), np.array([123, 47, 247]), np.array([255, 138, 61])
    grad = np.where(y < 0.6, top + (mid - top) * (y / 0.6), mid + (bot - mid) * ((y - 0.6) / 0.4))
    img = Image.fromarray(np.repeat(grad[:, None, :], w, axis=1).reshape(h, w, 3).astype("uint8"))
    d = ImageDraw.Draw(img)
    d.ellipse([w * 0.5 - 260, h * 0.35 - 260, w * 0.5 + 260, h * 0.35 + 260], fill=(245, 197, 66))
    rng = random.Random(8)
    x = 0
    while x < w:
        bw, bh = rng.randint(70, 150), rng.randint(250, 620)
        d.rectangle([x, h - bh, x + bw, h], fill=(5, 6, 15), outline=(34, 211, 238))
        for wy in range(h - bh + 20, h - 20, 34):
            for wx in range(x + 14, x + bw - 14, 26):
                if rng.random() < 0.4:
                    d.rectangle([wx, wy, wx + 8, wy + 12], fill=rng.choice([(245, 197, 66), (255, 138, 61)]))
        x += bw + 4
    img = img.filter(ImageFilter.GaussianBlur(0.6))
    out = RENDERS / "thumbnail_background.png"
    RENDERS.mkdir(exist_ok=True)
    img.save(out)
    print("[thumbnail] wrote %s (add 'THE $3.79 BILLION GAME' in gold type in your editor)" % out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    a = sub.add_parser("audio")
    a.add_argument("--force", action="store_true")
    for name in ("render", "assemble", "all", "qc"):
        s = sub.add_parser(name)
        s.add_argument("--quality", choices=list(QUALITY), default="preview")
        if name == "render":
            s.add_argument("chapters", nargs="*")
    sub.add_parser("thumbnail")
    args = ap.parse_args()
    try:
        if args.cmd == "check":
            cmd_check()
        elif args.cmd == "audio":
            cmd_audio(args)
        elif args.cmd == "render":
            cmd_render(args)
        elif args.cmd == "assemble":
            cmd_assemble(args)
        elif args.cmd == "qc":
            cmd_qc(args)
        elif args.cmd == "thumbnail":
            cmd_thumbnail()
        elif args.cmd == "all":
            cmd_check()
            cmd_audio(argparse.Namespace(force=False))
            args.chapters = []
            cmd_render(args)
            cmd_assemble(args)
            cmd_qc(args)
    except PipelineError as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
