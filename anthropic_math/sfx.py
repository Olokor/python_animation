"""sfx.py - generate every background bed and sound effect in code (numpy only).

    python sfx.py            writes audio/sfx/*.wav

No downloads, no copyrighted music: all sounds are synthesised here, so they are
royalty free by construction. Beds are seamless loops. Effects are short one-shots.
"""
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "audio" / "sfx"
SR = 44100
RNG = np.random.RandomState(42)


def t_(sec):
    return np.arange(int(sec * SR)) / float(SR)


def write(name, x, peak=0.9):
    x = np.asarray(x, dtype=np.float64)
    m = float(np.max(np.abs(x))) or 1.0
    x = x / m * peak
    OUT.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT / (name + ".wav")), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def env(n, a=0.01, d=0.2, s=0.0, r=0.1):
    """Simple attack/decay envelope over n samples (a,d,r in seconds)."""
    e = np.ones(n)
    na, nd = int(a * SR), int(d * SR)
    if na > 0:
        e[:na] = np.linspace(0, 1, na)
    if nd > 0 and na + nd < n:
        e[na:na + nd] = np.linspace(1, s, nd)
        e[na + nd:] = s
    nr = min(int(r * SR), n)
    if nr > 0:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def noise(sec):
    return RNG.randn(int(sec * SR))


# ------------------------------------------------------------------ beds
def loop_pad(freqs, L=40, lfo=0.05, shimmer=0.0, tremolo=0.15, detune=0.003):
    """Seamless pad: every frequency completes a whole number of cycles in L seconds."""
    t = t_(L)
    y = np.zeros_like(t)
    for i, f in enumerate(freqs):
        for dt in (-detune, 0.0, detune):
            ff = round(f * (1 + dt) * L) / float(L)
            ph = (i * 1.3 + dt * 100)
            y += np.sin(2 * np.pi * ff * t + ph) * (1.0 / (1 + 0.25 * i))
    lf = 1 - tremolo + tremolo * np.sin(2 * np.pi * round(lfo * L) / L * t)
    y *= lf
    if shimmer:
        for f in (1318.5, 1760.0, 2093.0):
            ff = round(f * L) / float(L)
            y += shimmer * np.sin(2 * np.pi * ff * t + f) * (0.5 + 0.5 * np.sin(2 * np.pi * round(0.1 * L) / L * t + f))
    return y


def bed_warm():
    return loop_pad([110.0, 130.81, 164.81, 220.0], lfo=0.05, shimmer=0.02)


def bed_wonder():
    return loop_pad([146.83, 220.0, 329.63, 440.0], lfo=0.075, shimmer=0.05, tremolo=0.2)


def bed_tense():
    y = loop_pad([73.42, 77.78, 110.0], lfo=0.1, tremolo=0.35)
    t = t_(40)
    beat = np.zeros_like(t)
    for k in range(40):  # one soft heartbeat pair per second
        for off, amp in ((0.0, 1.0), (0.22, 0.6)):
            i0 = int((k + off) * SR)
            n = int(0.18 * SR)
            if i0 + n < len(t):
                beat[i0:i0 + n] += amp * np.sin(2 * np.pi * 52 * np.arange(n) / SR) * np.exp(-np.arange(n) / (0.05 * SR))
    return y / np.max(np.abs(y)) * 0.6 + beat * 0.5


def bed_lab():
    n = noise(40)
    room = lowpass(n, 380.0)
    room /= np.max(np.abs(room))
    hum = np.sin(2 * np.pi * 60 * t_(40)) * 0.25 + np.sin(2 * np.pi * 120 * t_(40)) * 0.1
    pad = loop_pad([98.0, 146.83, 196.0], lfo=0.05, tremolo=0.1)
    return room * 0.35 + hum + pad / np.max(np.abs(pad)) * 0.35


def bed_bright():
    return loop_pad([130.81, 196.0, 261.63, 329.63, 392.0], lfo=0.1, shimmer=0.09, tremolo=0.18)


def bed_market():
    y = loop_pad([123.47, 185.0, 246.94], lfo=0.0625, shimmer=0.04)
    t = t_(40)
    tick = np.zeros_like(t)
    for k in range(int(40 * 4)):
        i0 = int(k * 0.25 * SR)
        n = int(0.03 * SR)
        if i0 + n < len(t):
            tick[i0:i0 + n] += np.sin(2 * np.pi * (880 if k % 4 == 0 else 660) * np.arange(n) / SR) * np.exp(-np.arange(n) / (0.006 * SR)) * 0.5
    return y / np.max(np.abs(y)) * 0.55 + tick * 0.25


BEDS = {"warm": bed_warm, "wonder": bed_wonder, "tense": bed_tense, "lab": bed_lab,
        "bright": bed_bright, "market": bed_market}


# ------------------------------------------------------------------ effects
def fx_pop():
    t = t_(0.14)
    return np.sin(2 * np.pi * (300 + 700 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.035)


def fx_click():
    t = t_(0.05)
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t / 0.006)


def fx_tick():
    t = t_(0.08)
    return np.sin(2 * np.pi * 1200 * t) * np.exp(-t / 0.012) * 0.8


def fx_ding():
    t = t_(0.9)
    return (np.sin(2 * np.pi * 1568 * t) + 0.5 * np.sin(2 * np.pi * 2349 * t)) * np.exp(-t / 0.22)


def fx_chime_ok():
    out = np.zeros(int(0.9 * SR))
    for k, f in enumerate((659.25, 830.61, 987.77)):
        t = t_(0.6)
        i0 = int(k * 0.09 * SR)
        out[i0:i0 + len(t)] += np.sin(2 * np.pi * f * t) * np.exp(-t / 0.18)
    return out


def fx_buzz():
    t = t_(0.35)
    return np.sign(np.sin(2 * np.pi * 110 * t)) * 0.5 * env(len(t), 0.005, 0.1, 0.8, 0.1)


def fx_whoosh():
    n = noise(0.9)
    y = lowpass(n, 1800.0) * env(len(n), 0.35, 0.3, 0.0, 0.2)
    return y


def fx_crack():
    t = t_(0.5)
    n = noise(0.5) * np.exp(-t / 0.05)
    th = np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.2)
    return n * 0.7 + th


def fx_keys():
    out = np.zeros(int(1.6 * SR))
    for k in range(13):
        i0 = int((k * 0.11 + RNG.rand() * 0.05) * SR)
        n = int(0.02 * SR)
        out[i0:i0 + n] += RNG.randn(n) * np.exp(-np.arange(n) / (0.004 * SR)) * (0.6 + 0.4 * RNG.rand())
    return out


def fx_heartbeat():
    out = np.zeros(int(1.0 * SR))
    for off, amp in ((0.0, 1.0), (0.24, 0.65)):
        i0 = int(off * SR)
        n = int(0.2 * SR)
        out[i0:i0 + n] += amp * np.sin(2 * np.pi * 55 * np.arange(n) / SR) * np.exp(-np.arange(n) / (0.06 * SR))
    return out


def fx_bell():
    t = t_(2.2)
    y = np.zeros_like(t)
    for f, a in ((880, 1.0), (1318, 0.6), (1760, 0.4), (2217, 0.25)):
        y += a * np.sin(2 * np.pi * f * t) * np.exp(-t / (0.5 + 0.2 * (880.0 / f)))
    return y


def fx_thud():
    t = t_(0.5)
    return np.sin(2 * np.pi * (90 * np.exp(-t / 0.15) + 40) * t) * np.exp(-t / 0.18)


def fx_paper():
    n = noise(0.45)
    return lowpass(n, 5000.0) * env(len(n), 0.05, 0.25, 0.0, 0.1) * 0.5


def fx_cheer():
    n = noise(1.8)
    y = lowpass(n, 2500.0) - lowpass(n, 500.0)
    return y * env(len(n), 0.3, 0.8, 0.4, 0.5) * (1 + 0.3 * np.sin(2 * np.pi * 7 * t_(1.8)))


def fx_sparkle():
    out = np.zeros(int(1.0 * SR))
    for k in range(7):
        f = 1500 + 400 * k
        t = t_(0.25)
        i0 = int(k * 0.07 * SR)
        out[i0:i0 + len(t)] += np.sin(2 * np.pi * f * t) * np.exp(-t / 0.05)
    return out


def fx_swell():
    t = t_(2.5)
    f = 110 * np.exp(t * 0.9)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 2.0, 0.0, 1.0, 0.4) * 0.6


def fx_drum():
    t = t_(0.7)
    return np.sin(2 * np.pi * (60 * np.exp(-t / 0.2) + 45) * t) * np.exp(-t / 0.28)


EFFECTS = {"pop": fx_pop, "click": fx_click, "tick": fx_tick, "ding": fx_ding, "chime_ok": fx_chime_ok,
           "buzz": fx_buzz, "whoosh": fx_whoosh, "crack": fx_crack, "keys": fx_keys,
           "heartbeat": fx_heartbeat, "bell": fx_bell, "thud": fx_thud, "paper": fx_paper,
           "cheer": fx_cheer, "sparkle": fx_sparkle, "swell": fx_swell, "drum": fx_drum}


def main():
    for k, f in BEDS.items():
        write("bed_" + k, f(), 0.6)
        print("bed", k)
    for k, f in EFFECTS.items():
        write("fx_" + k, f(), 0.8)
        print("fx ", k)


if __name__ == "__main__":
    main()
