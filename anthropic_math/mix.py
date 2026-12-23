"""mix.py - add the background beds and sound effects under the narration.

    python mix.py long          reads out/anthropic_long.mp4, writes out/anthropic_long_WITH_SOUND.mp4
    python mix.py short
    python mix.py long --draft  uses the draft file names

Needs: ffmpeg + numpy. It reads cues/<kind>/<Scene>.json (written while rendering).
Mix plan: narration stays untouched at the front; beds sit about 24 dB under it and
duck a further ~9 dB whenever the narrator speaks; effects sit about 15 dB under it.
A last loudness pass sets the finished video to about -16 LUFS.
Stems (voice / beds / effects) are saved in out/stems/ so levels can be re-balanced.
"""
import argparse
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

from render import LONG_SCENES, SHORT_SCENES, NAME

ROOT = Path(__file__).resolve().parent
SR = 44100
BED_DB = -16.0     # was -24: far too quiet to hear on phones and laptops
FX_DB = -9.0       # was -15
DUCK_DB = -5.0     # was -9: beds dip only a little under the voice


def db(x):
    return 10 ** (x / 20.0)


def read_wav(p):
    with wave.open(str(p), "rb") as w:
        d = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0
        if w.getnchannels() == 2:
            d = d.reshape(-1, 2).mean(axis=1)
    return d


def write_wav(p, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def smooth(x, sec):
    n = max(1, int(sec * SR))
    k = np.ones(n) / n
    return np.convolve(x, k, mode="same")


def rms_ref(x):
    return float(np.sqrt(np.mean(x ** 2))) or 1.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["long", "short"])
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--bed", type=float, default=None, help="bed level in dB under the voice (default -16)")
    ap.add_argument("--fx", type=float, default=None, help="effects level in dB under the voice (default -9)")
    a = ap.parse_args()
    global BED_DB, FX_DB
    if a.bed is not None:
        BED_DB = a.bed
    if a.fx is not None:
        FX_DB = a.fx
    scenes = LONG_SCENES if a.kind == "long" else SHORT_SCENES
    suffix = "_draft" if a.draft else ""
    src = ROOT / "out" / ("%s_%s%s.mp4" % (NAME, a.kind, suffix))
    dst = ROOT / "out" / ("%s_%s%s_WITH_SOUND.mp4" % (NAME, a.kind, suffix))
    stems = ROOT / "out" / "stems"
    stems.mkdir(parents=True, exist_ok=True)
    sfxdir = ROOT / "audio" / "sfx"
    if not sfxdir.exists():
        raise SystemExit("run python sfx.py first")

    voice_wav = stems / ("voice_%s.wav" % a.kind)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", str(SR),
                    str(voice_wav)], check=True)
    voice = read_wav(voice_wav)
    total = len(voice)

    bed = np.zeros(total)
    fx = np.zeros(total)
    t0 = 0.0
    for s in scenes:
        p = ROOT / "cues" / a.kind / (s + ".json")
        if not p.exists():
            raise SystemExit("missing %s - render the scenes first" % p)
        c = json.loads(p.read_text(encoding="ascii"))
        i0 = int(t0 * SR)
        n = min(int(c["dur"] * SR), total - i0)
        if c.get("bed") and n > 0:
            b = read_wav(sfxdir / ("bed_%s.wav" % c["bed"]))
            b = b / rms_ref(b)
            reps = int(np.ceil(n / float(len(b))))
            seg = np.tile(b, reps)[:n] * c.get("gain", 1.0)
            f = min(int(1.2 * SR), n // 2)
            seg[:f] *= np.linspace(0, 1, f)
            seg[-f:] *= np.linspace(1, 0, f)
            bed[i0:i0 + n] += seg          # overlapping fades give a gentle crossfade
        for tm, name in c["cues"]:
            q = sfxdir / ("fx_%s.wav" % name)
            if not q.exists():
                print("unknown effect", name)
                continue
            e = read_wav(q)
            e = e / (np.max(np.abs(e)) or 1.0)
            j = int((t0 + tm) * SR)
            if 0 <= j < total:
                m = min(len(e), total - j)
                fx[j:j + m] += e[:m]
        t0 += c["dur"]

    vr = rms_ref(voice[np.abs(voice) > 0.01]) if np.any(np.abs(voice) > 0.01) else 0.1
    env = smooth(np.abs(voice), 0.18)
    talk = np.clip(env / (0.25 * vr), 0, 1)
    talk = smooth(talk, 0.35)
    duck = 1.0 - (1.0 - db(DUCK_DB)) * np.clip(talk * 1.6, 0, 1)
    bed = bed * vr * db(BED_DB) / 1.0 * duck
    fx = fx * vr * db(FX_DB) * 2.0
    write_wav(stems / ("beds_%s.wav" % a.kind), bed)
    write_wav(stems / ("fx_%s.wav" % a.kind), fx)
    mixw = stems / ("bgmix_%s.wav" % a.kind)
    write_wav(mixw, bed + fx)

    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-i", str(mixw), "-filter_complex",
                    "[0:a][1:a]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(dst)], check=True)
    print("")
    print("DONE. Watch THIS file (it has the background sound):")
    print("   ", dst)
    print("The plain out/%s_%s%s.mp4 is narration only." % (NAME, a.kind, suffix))


if __name__ == "__main__":
    main()
