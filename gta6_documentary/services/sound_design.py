"""Original, royalty-free sound design generated with FFmpeg synth sources.

No third-party audio is used. Everything here is synthesized, so it is original.
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SFX_DIR = ROOT / "assets" / "sound_effects"
MUSIC_DIR = ROOT / "assets" / "music"
SR = 44100


def _ff(args):
    p = subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + args, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError("ffmpeg failed: %s" % p.stderr[-600:])


def _aeval(expr, dur, out):
    _ff(["-f", "lavfi", "-i", "aevalsrc=%s:s=%d:d=%s" % (expr, SR, dur), str(out)])


def ensure_sfx():
    """Create impact, whoosh, riser, blip and city ambience if missing."""
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    jobs = {
        "impact": lambda o: _aeval("0.9*sin(2*PI*(50+120*exp(-6*t))*t)*exp(-3*t)", 1.6, o),
        "riser": lambda o: _aeval("0.35*sin(2*PI*(200+600*t)*t)*t/3", 3.0, o),
        "blip": lambda o: _aeval("0.4*sin(2*PI*1400*t)*exp(-25*t)", 0.25, o),
        "whoosh": lambda o: _ff([
            "-f", "lavfi", "-i", "anoisesrc=d=1.2:c=pink:r=%d:a=0.5" % SR,
            "-af", "highpass=f=400,lowpass=f=6000,afade=t=in:d=0.5,afade=t=out:st=0.5:d=0.7", str(o)]),
        "city": lambda o: _ff([
            "-f", "lavfi", "-i", "anoisesrc=d=20:c=brown:r=%d:a=0.3" % SR,
            "-af", "lowpass=f=500,volume=0.5", str(o)]),
    }
    paths = {}
    for name, job in jobs.items():
        p = SFX_DIR / (name + ".wav")
        if not p.exists():
            job(p)
        paths[name] = p
    return paths


def make_music(duration, out=None):
    """Slow ambient pad built from layered sines with a gentle swell."""
    MUSIC_DIR.mkdir(parents=True, exist_ok=True)
    out = out or (MUSIC_DIR / ("pad_%d.wav" % int(duration)))
    if not Path(out).exists():
        expr = ("0.30*sin(2*PI*110*t)+0.20*sin(2*PI*165*t)"
                "+0.15*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*0.1*t))")
        _aeval(expr, "%.2f" % duration, out)
    return Path(out)


# (segment key, offset seconds inside that segment, sfx name)
CUES = {
    "intro": [("lead", 0.2, "riser"), ("hook", 0.0, "impact"), ("number", 0.0, "impact"),
              ("title", 0.0, "whoosh"), ("welcome", 0.0, "impact")],
    "business": [("open", 0.0, "whoosh"), ("gtav", 0.0, "blip"), ("gta6", 0.0, "blip"),
                 ("caveat", 0.0, "blip")],
    "technology": [("open", 0.0, "whoosh"), ("gpu", 0.0, "blip"), ("parallel", 0.0, "blip"),
                   ("npc", 0.0, "blip")],
    "psychology": [("open", 0.0, "whoosh"), ("proof", 0.0, "blip"), ("viral", 0.0, "whoosh")],
    "economics": [("open", 0.0, "whoosh"), ("hardware", 0.0, "blip"), ("ecosystem", 0.0, "whoosh")],
    "future": [("open", 0.0, "whoosh"), ("ai", 0.0, "blip"), ("procedural", 0.0, "blip")],
    "conclusion": [("represent", 0.0, "whoosh"), ("tagline", 0.0, "impact"),
                   ("endscreen", 0.0, "riser")],
}
