"""Timing helpers and the per-chapter mix (narration + music + SFX on separate inputs)."""
import json
import subprocess
from pathlib import Path

from services import sound_design

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "assets" / "audio"
MIXED = AUDIO / "mixed"
TIMINGS = AUDIO / "timings.json"


def load_timings():
    if not TIMINGS.exists():
        raise FileNotFoundError("timings.json missing. Run: python main.py audio")
    return json.loads(TIMINGS.read_text(encoding="utf-8"))


def chapter_total(chapter):
    return float(load_timings()[chapter]["total"])


def segment_start(chapter, key):
    """Start time (s) of a segment, computed from measured durations."""
    t = 0.0
    for k, d in load_timings()[chapter]["segments"].items():
        if k == key:
            return t
        t += d
    raise KeyError("segment %s not in chapter %s" % (key, chapter))


def mix_chapter(chapter):
    """Mix narration, music and SFX. Music is ducked under narration."""
    MIXED.mkdir(parents=True, exist_ok=True)
    total = chapter_total(chapter)
    narration = AUDIO / (chapter + ".mp3")
    if not narration.exists():
        raise FileNotFoundError("Missing narration %s" % narration)
    sfx = sound_design.ensure_sfx()
    music = sound_design.make_music(total + 1.0, sound_design.MUSIC_DIR / ("pad_%s_%d.wav" % (chapter, int(total))))

    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(narration), "-i", str(music)]
    delays = []
    for key, offset, name in sound_design.CUES.get(chapter, []):
        try:
            start = segment_start(chapter, key) + offset
        except KeyError:
            continue
        if start < total:
            cmd += ["-i", str(sfx[name])]
            delays.append(int(start * 1000))

    fmt = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo"
    f = ["[0:a]%s,asplit=2[nar][sc]" % fmt,
         "[1:a]%s,volume=0.55,afade=t=in:d=2,afade=t=out:st=%.2f:d=3[mus]" % (fmt, max(0.0, total - 3.0)),
         "[mus][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck]"]
    labels = ["[nar]", "[duck]"]
    for i, ms in enumerate(delays):
        f.append("[%d:a]%s,adelay=%d|%d,volume=0.7[s%d]" % (i + 2, fmt, ms, ms, i))
        labels.append("[s%d]" % i)
    f.append("%samix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.95[out]"
             % ("".join(labels), len(labels)))

    out = MIXED / (chapter + ".m4a")
    cmd += ["-filter_complex", ";".join(f), "-map", "[out]", "-t", "%.3f" % total,
            "-c:a", "aac", "-b:a", "192k", str(out)]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError("Mix failed for %s:\n%s" % (chapter, p.stderr[-800:]))
    return out
