"""Procedural sound design.

Every transition sound is synthesised with numpy the first time it is needed
and cached as a WAV in assets/sfx/. No downloads, no licensing questions.

Each sound is designed to *follow* a kind of motion:
    whoosh      camera moves, big wipes, objects flying across frame
    swish       quick slides, cards and labels entering
    whoosh_rev  things collapsing or being pulled in
    riser       tension before a reveal
    impact      heavy objects landing, dramatic hits
    boom        the biggest reveals (the 1971 chain snap, the question)
    pop         small objects appearing
    tick        counters and digits changing
    coin        coins and gold
    chime       resolution, lessons, approvals
    ding        UI confirmations
    snap        breaking things (chains, arrows)
    stamp       seals, stamps, red crosses
    paper       notes and receipts moving
    splash      water
    thunder     storms
    shimmer     magical morphs and transformations
    blip        UI interface beeps
    tv_on       old television powering on
"""

from __future__ import annotations

import wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, lfilter

SR = 44100
SFX_DIR = Path(__file__).resolve().parents[1] / "assets" / "sfx"
_rng = np.random.default_rng(7)


def _t(dur):
    return np.linspace(0, dur, int(SR * dur), endpoint=False)


def _noise(dur):
    return _rng.uniform(-1, 1, int(SR * dur))


def _lp(x, hz):
    b, a = butter(2, min(hz / (SR / 2), 0.99), "low")
    return lfilter(b, a, x)


def _hp(x, hz):
    b, a = butter(2, min(hz / (SR / 2), 0.99), "high")
    return lfilter(b, a, x)


def _bp(x, lo, hi):
    b, a = butter(2, [lo / (SR / 2), min(hi / (SR / 2), 0.99)], "band")
    return lfilter(b, a, x)


def _sweep_sine(f0, f1, dur, curve=1.0):
    t = _t(dur)
    f = f0 + (f1 - f0) * (t / dur) ** curve
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def _decay(dur, k):
    return np.exp(-k * _t(dur))


def _fade(x, ms_in=5, ms_out=30):
    n_in, n_out = int(SR * ms_in / 1000), int(SR * ms_out / 1000)
    x = x.copy()
    if n_in:
        x[:n_in] *= np.linspace(0, 1, n_in)
    if n_out:
        x[-n_out:] *= np.linspace(1, 0, n_out)
    return x


def _norm(x, peak=0.9):
    m = np.max(np.abs(x)) or 1.0
    return x / m * peak


def _whoosh(dur=0.9, reverse=False):
    """Band-limited noise whose brightness and loudness rise then fall."""
    t = _t(dur)
    shape = np.sin(np.pi * (t / dur)) ** 2
    low = _lp(_noise(dur), 500)
    mid = _bp(_noise(dur), 800, 3000)
    hi = _hp(_noise(dur), 3500)
    bright = np.clip((t / dur) * 1.6, 0, 1)
    x = shape * (low * (1 - bright) + mid * 0.8 + hi * bright * 0.35)
    if reverse:
        x = x[::-1] * np.linspace(0.6, 1.0, len(x))
    return _fade(x, 10, 60)


def _swish():
    return _whoosh(0.35)


def _riser(dur=1.6):
    t = _t(dur)
    env = (t / dur) ** 2
    x = _bp(_noise(dur), 1500, 6000) * env * 0.6 + _sweep_sine(200, 1400, dur, 2) * env * 0.4
    return _fade(x, 30, 20)


def _impact(dur=0.6):
    body = _sweep_sine(110, 40, dur, 0.5) * _decay(dur, 7)
    crack = _lp(_noise(dur), 1800) * _decay(dur, 30) * 0.6
    return _fade(body + crack, 1, 80)


def _boom(dur=2.2):
    body = _sweep_sine(70, 30, dur, 0.4) * _decay(dur, 2.2)
    tail = _lp(_noise(dur), 300) * _decay(dur, 1.8) * 0.5
    return _fade(body + tail, 1, 200)


def _pop():
    d = 0.14
    return _fade(_sweep_sine(900, 320, d, 0.6) * _decay(d, 30), 1, 20)


def _tick():
    d = 0.04
    return _fade(_hp(_noise(d), 2500) * _decay(d, 120) + np.sin(2 * np.pi * 2200 * _t(d)) * _decay(d, 90) * 0.5, 0, 5)


def _coin():
    d = 0.6
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((2637, 1.0), (3729, 0.6), (5274, 0.3))) * _decay(d, 9)
    return _fade(x, 1, 60)


def _chime(dur=1.6):
    t = _t(dur)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-k * t)
            for f, a, k in ((880, 1.0, 2.5), (1318.5, 0.7, 3.0), (1760, 0.4, 3.6), (2637, 0.2, 5)))
    return _fade(x, 3, 200)


def _ding():
    d = 0.7
    t = _t(d)
    return _fade((np.sin(2 * np.pi * 1568 * t) + 0.4 * np.sin(2 * np.pi * 3136 * t)) * _decay(d, 6), 1, 60)


def _snap():
    d = 0.7
    t = _t(d)
    crack = _bp(_noise(d), 1500, 8000) * _decay(d, 40)
    ring = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((2100, 0.5), (3330, 0.35), (4870, 0.2))) * _decay(d, 7)
    return _fade(crack + ring, 0, 60)


def _stamp():
    d = 0.35
    body = _sweep_sine(160, 60, d) * _decay(d, 18)
    slap = _bp(_noise(d), 400, 3000) * _decay(d, 45) * 0.8
    return _fade(body + slap, 0, 40)


def _paper():
    d = 0.3
    t = _t(d)
    shape = np.sin(np.pi * t / d)
    return _fade(_hp(_noise(d), 2000) * shape * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)), 5, 40)


def _splash():
    d = 1.0
    return _fade(_bp(_noise(d), 300, 5000) * _decay(d, 4.5) + _lp(_noise(d), 250) * _decay(d, 6) * 0.6, 2, 120)


def _thunder():
    d = 2.6
    t = _t(d)
    rumble = _lp(_noise(d), 160) * (np.exp(-1.2 * t) * (1 + 0.5 * np.sin(2 * np.pi * 1.7 * t)))
    crack = _bp(_noise(d), 800, 5000) * _decay(d, 18) * 0.5
    return _fade(rumble * 1.4 + crack, 2, 300)


def _shimmer():
    d = 1.2
    t = _t(d)
    x = np.zeros_like(t)
    for i, f in enumerate((1760, 2093, 2637, 3136, 3520, 4186)):
        start = int(i * 0.09 * SR)
        seg = np.sin(2 * np.pi * f * t[: len(t) - start]) * np.exp(-6 * t[: len(t) - start])
        x[start:] += seg * 0.4
    return _fade(x + _hp(_noise(d), 6000) * np.exp(-3 * t) * 0.15, 5, 150)


def _blip():
    d = 0.09
    return _fade(np.sin(2 * np.pi * 1300 * _t(d)) * _decay(d, 25), 1, 15)


def _tv_on():
    d = 0.9
    t = _t(d)
    hum = np.sin(2 * np.pi * 60 * t) * 0.3 + _sweep_sine(14000, 15500, d) * 0.08
    static = _hp(_noise(d), 1500) * np.exp(-4 * t) * 0.7
    return _fade(hum + static, 2, 150)


_BUILDERS = {
    "whoosh": _whoosh, "whoosh_rev": lambda: _whoosh(0.8, reverse=True), "swish": _swish,
    "riser": _riser, "impact": _impact, "boom": _boom, "pop": _pop, "tick": _tick,
    "coin": _coin, "chime": _chime, "ding": _ding, "snap": _snap, "stamp": _stamp,
    "paper": _paper, "splash": _splash, "thunder": _thunder, "shimmer": _shimmer,
    "blip": _blip, "tv_on": _tv_on,
}

# Default playback gain in dB, tuned so narration always sits on top.
GAIN = {
    "whoosh": -12, "whoosh_rev": -13, "swish": -15, "riser": -14, "impact": -10,
    "boom": -8, "pop": -16, "tick": -20, "coin": -17, "chime": -14, "ding": -16,
    "snap": -11, "stamp": -12, "paper": -16, "splash": -12, "thunder": -10,
    "shimmer": -15, "blip": -18, "tv_on": -13,
}


def _write(path: Path, x: np.ndarray):
    data = (_norm(x) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(data.tobytes())


def sfx_path(name: str) -> str:
    """Return the WAV path for a named sound, synthesising it on first use."""
    if name not in _BUILDERS:
        raise KeyError(f"Unknown sound {name!r}. Options: {sorted(_BUILDERS)}")
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    path = SFX_DIR / f"{name}.wav"
    if not path.exists():
        _write(path, _BUILDERS[name]())
    return str(path)


def build_all():
    for name in _BUILDERS:
        sfx_path(name)


if __name__ == "__main__":
    build_all()
    print(f"Wrote {len(_BUILDERS)} sounds to {SFX_DIR}")
