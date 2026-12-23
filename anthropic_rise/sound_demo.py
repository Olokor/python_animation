"""sound_demo.py - a layered cinematic sound-design sample (numpy + scipy only).
    python sound_demo.py   -> style_out/sound_demo.wav
Layers: sub drone, evolving chord pad, heartbeat, room tone + dust, ticking clock,
riser, impact, reversed swell. Royalty free: everything is synthesised.
"""
import wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
DUR = 28.0
rng = np.random.RandomState(7)
N = int(SR * DUR)
t = np.arange(N) / SR


def lp(x, f, o=4):
    return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)


def hp(x, f, o=2):
    return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)


def bp(x, a, b, o=2):
    return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)


def saw(f, tt):
    return 2.0 * ((f * tt) % 1.0) - 1.0


def at(buf, x, sec, g=1.0):
    i = int(sec * SR)
    if i < 0 or i >= len(buf):
        return
    m = min(len(x), len(buf) - i)
    buf[i:i + m] += x[:m] * g


# sub drone: A1 + E2, slow swell
drone = (np.sin(2 * np.pi * 55 * t) + 0.5 * np.sin(2 * np.pi * 82.4 * t + 0.4)) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 14.0 - 1.2)) * 0.5

# pad: Am - F - C - G, 7 s each, detuned saws, filter opens over time
chords = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (261.6, 329.6, 392.0), (196.0, 246.9, 293.7)]
pad = np.zeros(N)
for k, ch in enumerate(chords):
    s0, s1 = int(k * 7 * SR), int(min((k + 1) * 7 + 1.5, DUR) * SR)
    seg = np.arange(s1 - s0) / SR
    layer = np.zeros(len(seg))
    for f in ch:
        for det in (-0.004, 0.0, 0.004):
            layer += saw(f * (1 + det), seg + det * 3)
    env = np.minimum(1, seg / 2.0) * np.minimum(1, (seg[-1] - seg) / 2.0)
    pad[s0:s1] += layer * env
pad = lp(pad, 900) * 0.05
pad = lp(pad, 1400)

# heartbeat 56 bpm, enters at 6 s
beat = np.zeros(N)
thump = np.sin(2 * np.pi * 52 * np.arange(int(0.35 * SR)) / SR) * np.exp(-np.arange(int(0.35 * SR)) / (0.07 * SR))
for b in np.arange(6.0, DUR - 3, 60 / 56.0):
    at(beat, thump, b, 1.0)
    at(beat, thump, b + 0.28, 0.6)

# room tone + dust
room = lp(rng.normal(0, 1, N), 400) * 0.03
dust = np.zeros(N)
for _ in range(60):
    c = np.exp(-np.arange(300) / 40.0) * rng.normal(0, 1, 300)
    at(dust, hp(c, 3000), rng.uniform(0, DUR), rng.uniform(0.05, 0.2))

# ticking clock from 10 s, speeds up
tick = np.zeros(N)
tk = hp(rng.normal(0, 1, 800), 2500) * np.exp(-np.arange(800) / 120.0)
x, gap = 10.0, 1.0
while x < 22:
    at(tick, tk, x, 0.35)
    x += gap
    gap = max(0.35, gap * 0.94)

# riser 18 -> 23 s
L = int(5 * SR)
nz = rng.normal(0, 1, L)
rs = np.zeros(L)
for i in range(0, L, 4410):
    fc = 300 + 7000 * (i / L) ** 2
    rs[i:i + 4410] = lp(nz[i:i + 4410], fc, 2)
riser = np.zeros(N)
at(riser, rs * (np.arange(L) / L) ** 2 * 0.5, 18.0)

# impact at 23 s: boom + noise burst
bl = int(3.5 * SR)
bt = np.arange(bl) / SR
boom = np.sin(2 * np.pi * (70 * np.exp(-bt * 1.2) + 28) * bt) * np.exp(-bt * 1.1)
burst = lp(rng.normal(0, 1, bl), 1800) * np.exp(-bt * 5)
impact = np.zeros(N)
at(impact, boom * 1.4 + burst * 0.5, 23.0)

# high shimmer after the impact
sh = np.zeros(N)
for f in (1318.5, 1760.0, 2093.0):
    seg = np.sin(2 * np.pi * f * t) * np.exp(-np.clip(t - 23.2, 0, None) * 0.7) * (t > 23.2)
    sh += seg * 0.02

mix = drone * 0.5 + pad + beat * 0.55 + room + dust + tick * 0.5 + riser * 0.6 + impact * 0.8 + sh
fade = np.minimum(1, t / 1.5) * np.minimum(1, (DUR - t) / 2.5)
mix = mix * fade
mix = mix / (np.max(np.abs(mix)) or 1) * 0.85
out = Path(__file__).resolve().parent / "style_out"
out.mkdir(exist_ok=True)
with wave.open(str(out / "sound_demo.wav"), "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print("wrote", out / "sound_demo.wav")
