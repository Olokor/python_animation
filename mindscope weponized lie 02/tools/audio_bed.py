#!/usr/bin/env python3
"""Procedural soundtrack + sound effects for MindScope, driven by timeline.json.

Pure numpy, deterministic. Builds a stereo 48 kHz WAV that runs the full length
of the video: a mood-based music bed per scene plus every sound cue the render
logged (notifications, impacts, whooshes ...). The bed is mixed quiet on
purpose; merge_voiceover.py ducks it further under the narration.

usage: python tools/audio_bed.py timeline.json out/bed.wav
"""
from __future__ import annotations

import json
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
RNG = np.random.default_rng(1234)


# ------------------------------------------------------------------ basics --
def t_axis(dur):
    return np.arange(int(dur * SR)) / SR


def db(x):
    return 10 ** (x / 20)


def env_adsr(n, a=0.01, d=0.1, s=0.6, r=0.2):
    a_n, d_n, r_n = int(a * SR), int(d * SR), int(r * SR)
    s_n = max(0, n - a_n - d_n - r_n)
    e = np.concatenate([np.linspace(0, 1, a_n, endpoint=False), np.linspace(1, s, d_n, endpoint=False),
                        np.full(s_n, s), np.linspace(s, 0, r_n)])
    return np.pad(e, (0, max(0, n - len(e))))[:n]


def lowpass(x, cutoff):
    """One-pole low-pass (cheap, smooth)."""
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    acc = 0.0
    # vectorised via lfilter-equivalent recursion in chunks
    try:
        from scipy.signal import lfilter
        return lfilter([1 - a], [1, -a], x)
    except Exception:
        for i, v in enumerate(x):
            acc = (1 - a) * v + a * acc
            y[i] = acc
        return y


def highpass(x, cutoff):
    return x - lowpass(x, cutoff)


def noise(n):
    return RNG.standard_normal(n)


def note(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def soft_tone(freq, dur, harmonics=(1, 0.35, 0.12), detune=0.0):
    t = t_axis(dur)
    out = np.zeros_like(t)
    for k, amp in enumerate(harmonics, 1):
        out += amp * np.sin(2 * np.pi * freq * k * t * (1 + detune))
    return out


def pluck(freq, dur=0.9):
    t = t_axis(dur)
    e = np.exp(-t * 5.5)
    return (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t) + 0.1 * np.sin(6 * np.pi * freq * t)) * e


# ----------------------------------------------------------------- moods ---
def drone(dur, root=45, bright=0.0):
    t = t_axis(dur)
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t)
    x = np.zeros_like(t)
    for m, a in [(root, 1.0), (root + 7, 0.55), (root + 12, 0.45), (root + 19, 0.12 + bright)]:
        f = note(m)
        x += a * np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.11 * t))
    air = lowpass(noise(len(t)), 500) * 0.6
    shimmer = 0.05 * np.sin(2 * np.pi * note(root + 36) * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.03 * t))
    return (x * 0.33 + air + shimmer) * lfo


def mood_dark(dur):
    return drone(dur, 45) * 0.9


def mood_pulse(dur):
    base = drone(dur, 43) * 0.7
    n = len(base)
    beat = 60 / 100
    kick = soft_tone(1, 0.01)  # placeholder
    t = t_axis(0.45)
    k = np.sin(2 * np.pi * (48 + 40 * np.exp(-t * 18)) * t) * np.exp(-t * 7)
    hh_t = t_axis(0.05)
    hh = highpass(noise(len(hh_t)), 6000) * np.exp(-hh_t * 70)
    out = base.copy()
    i = 0
    while True:
        pos = int(i * beat * SR)
        if pos >= n:
            break
        seg = k[: n - pos]
        out[pos:pos + len(seg)] += seg * (0.85 if i % 4 == 0 else 0.55)
        for s in (0.25, 0.5, 0.75):
            p2 = int((i + s) * beat * SR)
            if p2 < n:
                hs = hh[: n - p2]
                out[p2:p2 + len(hs)] += hs * (0.12 if s == 0.5 else 0.06)
        i += 1
    # rising tension bleep every 4 bars
    return out


def pad_progression(dur, chords, chord_len, gain=1.0, arp=False, arp_step=0.375, bright=0.0):
    n = int(dur * SR)
    out = np.zeros(n + SR * 4)
    t0 = 0.0
    ci = 0
    while t0 < dur:
        ch = chords[ci % len(chords)]
        L = chord_len + 2.0
        seg = np.zeros(int(L * SR))
        for m in ch:
            seg += soft_tone(note(m), L, (1, 0.25 + bright, 0.08), detune=0.0015) + soft_tone(note(m), L, (1,), detune=-0.002) * 0.6
        seg *= env_adsr(len(seg), a=1.4, d=0.5, s=0.8, r=2.0) / len(ch)
        p = int(t0 * SR)
        if p < len(out):
            seg = seg[: len(out) - p]
            out[p:p + len(seg)] += seg
        if arp:
            notes = sorted(ch)[1:] + [sorted(ch)[1] + 12]
            k = 0
            ta = t0
            while ta < t0 + chord_len - 0.05:
                pl = pluck(note(notes[k % len(notes)] + 12), 0.9) * 0.22
                pp = int(ta * SR)
                if pp < len(out):
                    seg_pl = pl[: len(out) - pp]
                    out[pp:pp + len(seg_pl)] += seg_pl
                ta += arp_step
                k += 1
        t0 += chord_len
        ci += 1
    return out[:n] * gain


def mood_soft(dur):
    chords = [[45, 57, 60, 64], [41, 57, 60, 65], [48, 55, 60, 64], [43, 55, 59, 62]]   # Am F C G
    return pad_progression(dur, chords, 6.0, 0.9, arp=True, arp_step=0.75) + drone(dur, 33) * 0.25


def mood_hopeful(dur):
    chords = [[48, 55, 60, 64], [43, 55, 59, 62], [45, 57, 60, 64], [41, 53, 57, 60]]   # C G Am F
    return pad_progression(dur, chords, 4.0, 1.0, arp=True, arp_step=0.375, bright=0.1)


def mood_resolve(dur):
    chords = [[41, 53, 57, 60], [43, 55, 59, 62], [45, 57, 60, 64], [48, 55, 60, 64, 67]]   # F G Am C
    x = pad_progression(dur, chords, 5.0, 1.0, arp=True, arp_step=0.5, bright=0.05)
    # final swell on C major over the last 10 s
    sw = min(10.0, dur)
    t = t_axis(sw)
    ch = sum(soft_tone(note(m), sw, (1, 0.3, 0.1)) for m in [36, 48, 55, 60, 64, 67, 72]) / 7
    ch *= np.sin(np.pi * np.clip(t / sw, 0, 1)) ** 1.5
    x[-len(ch):] += ch * 1.3
    return x


def mood_drive(dur):
    """Energetic minor-key pulse with a bright 16th-note arpeggio (Episode 2)."""
    base = mood_pulse(dur) * 0.8
    chords = [[45, 57, 60, 64], [41, 53, 57, 60], [43, 55, 59, 62], [40, 52, 55, 59]]   # Am F G Em
    arp = pad_progression(dur, chords, 4.0, 0.55, arp=True, arp_step=0.1875, bright=0.15)
    return base + arp


MOODS = {"drive": mood_drive, "dark": mood_dark, "pulse": mood_pulse, "soft": mood_soft, "hopeful": mood_hopeful, "resolve": mood_resolve}


# ------------------------------------------------------------------- sfx ---
def sfx(name):
    if name == "notify":
        a = pluck(note(84), 0.35) * 0.7
        b = pluck(note(91), 0.5) * 0.7
        out = np.zeros(int(0.65 * SR)); out[:len(a)] += a; out[int(0.11 * SR):int(0.11 * SR) + len(b)] += b
        return out
    if name == "buzz":
        t = t_axis(0.42)
        x = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.5 + np.sin(2 * np.pi * 75 * t)
        gate = ((t % 0.21) < 0.15).astype(float)
        return lowpass(x * gate, 900) * env_adsr(len(t), 0.005, 0.05, 0.9, 0.05) * 0.6
    if name in ("impact", "low_hit", "thud", "pulse_hit"):
        L = {"impact": 2.6, "low_hit": 1.6, "thud": 0.7, "pulse_hit": 0.9}[name]
        t = t_axis(L)
        f0 = {"impact": 70, "low_hit": 55, "thud": 90, "pulse_hit": 110}[name]
        boom = np.sin(2 * np.pi * (f0 * 0.55 + f0 * np.exp(-t * 9)) * t) * np.exp(-t * (1.6 if name == "impact" else 4.5))
        hit = lowpass(noise(len(t)), 1800) * np.exp(-t * 25) * 0.5
        tail = lowpass(noise(len(t)), 300) * np.exp(-t * 1.2) * (0.25 if name == "impact" else 0.05)
        return (boom + hit + tail) * 0.9
    if name == "whoosh":
        t = t_axis(0.9)
        nz = noise(len(t))
        sweep = lowpass(nz, 2500) - lowpass(nz, 300)
        return sweep * np.sin(np.pi * t / 0.9) ** 2 * 0.8
    if name == "swell":
        t = t_axis(1.6)
        nz = lowpass(noise(len(t)), 1200)
        return nz * (t / 1.6) ** 2 * np.exp(-np.maximum(t - 1.45, 0) * 40) * 0.6
    if name == "freeze":
        t = t_axis(1.2)
        x = sum(np.sin(2 * np.pi * f * t) for f in (1760, 2217, 2637)) / 3
        return x * np.exp(-t * 3) * 0.25 + highpass(noise(len(t)), 5000) * np.exp(-t * 18) * 0.2
    if name == "stamp":
        t = t_axis(0.35)
        return (lowpass(noise(len(t)), 900) * np.exp(-t * 30) + np.sin(2 * np.pi * 120 * t) * np.exp(-t * 25)) * 0.8
    if name in ("pop", "tick", "click"):
        L = 0.12
        t = t_axis(L)
        f = {"pop": 700, "tick": 2200, "click": 1500}[name]
        return np.sin(2 * np.pi * f * t * (1 - 0.3 * t / L)) * np.exp(-t * (40 if name != "pop" else 28)) * 0.6
    if name == "lock":
        a = sfx("click"); b = sfx("stamp") * 0.5
        out = np.zeros(int(0.5 * SR)); out[:len(a)] += a; out[int(0.06 * SR):int(0.06 * SR) + len(b)] += b
        return out
    if name == "scan":
        t = t_axis(1.4)
        f = 300 + 900 * t / 1.4
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15 * np.sin(np.pi * t / 1.4)
    if name == "coins":
        out = np.zeros(int(1.6 * SR))
        for i in range(9):
            p = pluck(note(RNG.integers(88, 98)), 0.25) * 0.35
            s = int(i * 0.15 * SR)
            out[s:s + len(p)] += p
        return out
    if name == "glitch":
        t = t_axis(0.35)
        x = np.round(noise(len(t)) * 3) / 3
        return highpass(x, 800) * ((t * 40).astype(int) % 2) * 0.5
    if name == "shatter":
        t = t_axis(0.9)
        out = highpass(noise(len(t)), 3000) * np.exp(-t * 9) * 0.6
        for i in range(14):
            p = pluck(note(int(RNG.integers(84, 100))), 0.3) * 0.25
            q = int(RNG.uniform(0, 0.5) * SR)
            out[q:q + len(p)] += p[: len(out) - q]
        return out
    if name == "count":
        out = np.zeros(int(2.0 * SR))
        for i in range(24):
            tk = sfx("tick") * (0.5 + 0.5 * i / 24)
            q = int((1 - np.exp(-i / 9)) * 1.8 * SR)
            out[q:q + len(tk)] += tk[: len(out) - q]
        return out
    if name == "shimmer":
        t = t_axis(2.2)
        x = sum(pluck(note(m), 2.2) * 0.25 for m in (84, 88, 91, 96))
        return x * (0.6 + 0.4 * np.sin(2 * np.pi * 6 * t))
    raise KeyError(name)


# ------------------------------------------------------------------ build ---
def build(timeline: dict, music_db=-24.0, sfx_db=-14.0):
    total = timeline["duration"]
    n = int(total * SR) + SR
    bed = np.zeros(n)
    fx = np.zeros(n)
    xf = 1.5
    for sc in timeline["scenes"]:
        off, dur, mood = sc["offset"], sc["duration"], sc["mood"]
        x = MOODS[mood](dur + xf)
        x /= (np.sqrt(np.mean(x ** 2)) + 1e-9)
        e = np.ones(len(x))
        f = int(xf * SR)
        e[:f] = np.linspace(0, 1, f)
        e[-f:] = np.linspace(1, 0, f)
        p = int(max(0, off - (xf if off > 0 else 0)) * SR)
        seg = (x * e)[: n - p]
        bed[p:p + len(seg)] += seg
        for c in sc.get("cues", []):
            if c["name"].startswith("mood:"):
                continue
            s = sfx(c["name"]) * db(c.get("gain_db", 0))
            q = int((off + c["t"]) * SR)
            s = s[: n - q]
            fx[q:q + len(s)] += s
    bed *= db(music_db)
    bed[:int(2 * SR)] *= np.linspace(0, 1, int(2 * SR))
    tail = int(4 * SR)
    bed[-tail:] *= np.linspace(1, 0, tail)
    fx *= db(sfx_db) / (np.max(np.abs(fx)) + 1e-9) * 3.0
    mix = bed + fx
    peak = np.max(np.abs(mix))
    if peak > 0.89:
        mix *= 0.89 / peak
    # light stereo: slight delay on right for width
    d = int(0.012 * SR)
    left = mix
    right = np.concatenate([np.zeros(d), mix[:-d]]) * 0.92 + mix * 0.08
    return np.stack([left, right], axis=1)[: int(total * SR)]


def write_wav(path, stereo):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(stereo, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


if __name__ == "__main__":
    tl = json.loads(Path(sys.argv[1]).read_text())
    out = sys.argv[2] if len(sys.argv) > 2 else "bed.wav"
    write_wav(out, build(tl))
    print("wrote", out)
