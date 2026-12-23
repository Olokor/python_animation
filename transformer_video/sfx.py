"""
sfx.py
Tiny procedural sound effects (no external assets). They are generated once
into assets/sfx and played very quietly. Disable with TV_SFX=0.
"""
import os
import wave
from pathlib import Path

import numpy as np

RATE = 44100
SFX_DIR = Path(__file__).resolve().parent / "assets" / "sfx"


def _write(path, samples):
    samples = np.clip(samples, -1.0, 1.0)
    data = (samples * 32767).astype("<i2").tobytes()
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(RATE)
        wf.writeframes(data)


def _t(seconds):
    return np.linspace(0, seconds, int(RATE * seconds), endpoint=False)


def _make_swoosh():
    t = _t(0.55)
    freq = 250 + 1700 * (t / t[-1]) ** 2
    phase = 2 * np.pi * np.cumsum(freq) / RATE
    env = np.sin(np.pi * t / t[-1]) ** 2
    rng = np.random.RandomState(1)
    noise = rng.randn(len(t)) * 0.15
    return (0.55 * np.sin(phase) + noise) * env * 0.6


def _make_ping():
    t = _t(0.5)
    env = np.exp(-7 * t)
    return (np.sin(2 * np.pi * 988 * t) + 0.35 * np.sin(2 * np.pi * 1976 * t)) * env * 0.5


def _make_tick():
    t = _t(0.07)
    env = np.exp(-60 * t)
    return np.sin(2 * np.pi * 1500 * t) * env * 0.5


def _make_pop():
    t = _t(0.14)
    freq = 620 - 3000 * t
    phase = 2 * np.pi * np.cumsum(freq) / RATE
    return np.sin(phase) * np.exp(-18 * t) * 0.6


def _make_silence():
    return np.zeros(int(RATE * 0.25))


_BUILDERS = {
    "swoosh": _make_swoosh,
    "ping": _make_ping,
    "tick": _make_tick,
    "pop": _make_pop,
    "silence": _make_silence,
}


def enabled():
    return os.environ.get("TV_SFX", "1") != "0"


def path_for(name):
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    p = SFX_DIR / (name + ".wav")
    if not p.exists():
        _write(p, _BUILDERS[name]())
    return str(p)
