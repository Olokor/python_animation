"""
sound.py - lip sync envelopes, action sound effects and scene ambience (all synthesised, royalty-free).
Used by video.py. Needs numpy and ffmpeg.
"""
import os, subprocess, math
import numpy as np
import engine as E

SR = E.SR
ENV_RATE = 100                      # lip-sync envelope samples per second


# ------------------------------------------------------------------ lip sync
def audio_envelope(mp3_path):
    """Loudness envelope of a voice file at 100 Hz, 0..1. Cached next to the mp3."""
    cache = mp3_path + '.env.npy'
    if os.path.exists(cache) and os.path.getmtime(cache) >= os.path.getmtime(mp3_path):
        return np.load(cache)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3_path, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    hop, win = 160, 400                                   # 10 ms hop, 25 ms window
    n = max(1, len(x) // hop)
    env = np.array([np.sqrt(np.mean(x[i * hop:i * hop + win] ** 2) + 1e-12) for i in range(n)])
    ref = np.percentile(env, 95) + 1e-9
    env = np.clip(env / ref, 0, 1.2)
    env = np.convolve(env, np.ones(3) / 3, 'same')        # tiny smoothing, keeps syllables crisp
    np.save(cache, env)
    return env


def text_envelope(text, dur):
    """Preview fallback (no audio): one open-close per syllable, closed between words."""
    words = text.split()
    w = [max(1, len(''.join(ch for ch in wd if ch.isalnum()))) + 1.5 for wd in words]
    tot = sum(w); n = max(2, int(dur * ENV_RATE)); env = np.zeros(n)
    t = 0.0
    for wd, wt in zip(words, w):
        span = dur * wt / tot
        vow = max(1, sum(1 for k, ch in enumerate(wd.lower()) if ch in 'aeiouy' and (k == 0 or wd.lower()[k - 1] not in 'aeiouy')))
        a = int(t * ENV_RATE); b = int((t + span * 0.82) * ENV_RATE)
        if b > a:
            xx = np.linspace(0, vow * math.pi, b - a)
            env[a:min(n, b)] = (np.abs(np.sin(xx)) ** 0.7 * (0.75 + 0.25 * np.cos(xx * 0.37)))[:max(0, min(n, b) - a)]
        if wd[-1] in '.,?!': t += 0.08
        t += span
    return env


def mouth_from_env(env, t_rel):
    """Mouth openness 0..1 at t_rel seconds into the line."""
    if env is None or t_rel < 0: return 0.0
    i = int(t_rel * ENV_RATE)
    if i >= len(env): return 0.0
    v = env[i]
    return float(min(1.0, max(0.0, (v - 0.12) / 0.6)) ** 0.8)


# ------------------------------------------------------------------ helpers
def _t(n): return np.arange(n) / SR


def _env(n, a=0.005, d=0.2): x = _t(n); return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / d)


def _lowpass(x, k): return np.convolve(x, np.ones(k) / k, 'same')


def _noise(n, seed=0): return np.random.default_rng(seed).normal(0, 1, n)


# ------------------------------------------------------------------ action sound effects
def sfx_chalk(d=0.9, seed=1):
    n = int(d * SR); x = _t(n); r = _noise(n, seed)
    hp = r - _lowpass(r, 6)
    strokes = np.abs(np.sin(2 * np.pi * 5.5 * x + 1.3 * np.sin(2 * np.pi * 1.7 * x))) ** 3
    return hp * strokes * np.minimum(1, (d - x) / 0.05) * 0.10


def sfx_typing(d=1.0, seed=2):
    n = int(d * SR); out = np.zeros(n); rng = np.random.default_rng(seed)
    t = 0.0
    while t < d - 0.05:
        i = int(t * SR); m = int(0.025 * SR)
        f = rng.uniform(1800, 3200)
        click = (np.sin(2 * np.pi * f * _t(m)) * 0.4 + rng.normal(0, 1, m) * 0.6) * _env(m, 0.0005, 0.004)
        out[i:i + m] += click[:max(0, min(m, n - i))] * rng.uniform(0.06, 0.12)
        t += rng.uniform(0.06, 0.13)
    return out


def sfx_plink(f=1200):
    n = int(0.18 * SR); x = _t(n)
    return (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * 2 * f * x)) * _env(n, 0.002, 0.05) * 0.12


def sfx_chime():
    n = int(0.9 * SR); x = _t(n); out = np.zeros(n)
    for k, f in enumerate((880, 1318.5)):
        i = int(k * 0.12 * SR); m = n - i
        out[i:] += np.sin(2 * np.pi * f * _t(m)) * _env(m, 0.002, 0.25) * 0.14
    return out


def sfx_buzz():
    n = int(0.45 * SR); x = _t(n)
    sq = np.sign(np.sin(2 * np.pi * 130 * x)) * 0.5 + np.sign(np.sin(2 * np.pi * 137 * x)) * 0.5
    return _lowpass(sq, 8) * np.minimum(1, x / 0.01) * np.minimum(1, (0.45 - x) / 0.05) * 0.09


def sfx_burst(seed=3):
    """explosion / burst: low boom + crackling noise."""
    n = int(1.1 * SR); x = _t(n); r = _noise(n, seed)
    boom = np.sin(2 * np.pi * (70 - 35 * x) * x) * np.exp(-x / 0.25)
    crack = _lowpass(r, 4) * np.exp(-x / 0.12)
    rumble = _lowpass(r, 60) * 8 * np.exp(-x / 0.4)
    return (boom * 0.7 + crack * 0.6 + rumble * 0.5) * 0.55


def sfx_buttons(seed=4):
    """buttons popping off and pinging on the floor."""
    n = int(1.4 * SR); out = np.zeros(n); rng = np.random.default_rng(seed)
    for k in range(5):
        i = int(rng.uniform(0.0, 0.25) * SR); m = int(0.12 * SR)
        out[i:i + m] += np.sin(2 * np.pi * rng.uniform(700, 1100) * _t(m)) * _env(m, 0.001, 0.02) * 0.25
        j = int(rng.uniform(0.5, 1.2) * SR); m2 = min(int(0.1 * SR), n - j)
        out[j:j + m2] += np.sin(2 * np.pi * rng.uniform(2500, 3800) * _t(m2)) * _env(m2, 0.001, 0.03) * 0.12
    return out


def sfx_moo():
    n = int(1.3 * SR); x = _t(n)
    f = 118 - 22 * x / 1.3
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = sum(np.sin(k * ph) / k for k in range(1, 9))
    form = 0.6 + 0.4 * np.sin(2 * np.pi * 2.2 * x)
    return saw * form * np.minimum(1, x / 0.12) * np.minimum(1, (1.3 - x) / 0.3) * 0.16


def sfx_cash():
    n = int(1.0 * SR); out = np.zeros(n)
    m = int(0.8 * SR); x = _t(m)
    out[:m] += (np.sin(2 * np.pi * 2093 * x) + 0.6 * np.sin(2 * np.pi * 2637 * x)) * _env(m, 0.001, 0.2) * 0.12
    rng = np.random.default_rng(5)
    for k in range(8):
        i = int((0.15 + k * 0.05) * SR); mm = int(0.05 * SR)
        out[i:i + mm] += rng.normal(0, 1, mm) * _env(mm, 0.0005, 0.008) * 0.12
    return out


def sfx_snip():
    n = int(0.25 * SR); x = _t(n); r = _noise(n, 6)
    return (r * _env(n, 0.0005, 0.006) * 0.4 + np.sin(2 * np.pi * 1600 * x) * _env(n, 0.001, 0.05) * 0.12)


def sfx_rustle(seed=7):
    n = int(0.4 * SR); x = _t(n); r = _noise(n, seed)
    bp = _lowpass(r, 3) - _lowpass(r, 30)
    return bp * np.sin(np.pi * x / 0.4) ** 2 * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * x)) * 0.25


def sfx_sweep():
    """soft paint sweep when a decision map fills in."""
    n = int(1.2 * SR); x = _t(n); r = _noise(n, 8)
    k = np.sin(np.pi * x / 1.2) ** 2
    return (_lowpass(r, 20) * 3) * k * 0.08


LIB = {'pop': E.sfx_pop, 'ding': E.sfx_ding, 'thud': E.sfx_thud, 'tick': E.sfx_tick, 'whoosh': E.sfx_whoosh,
       'chalk': sfx_chalk, 'typing': sfx_typing, 'plink': sfx_plink, 'plink_hi': lambda: sfx_plink(1700),
       'plink_lo': lambda: sfx_plink(850), 'chime': sfx_chime, 'buzz': sfx_buzz, 'burst': sfx_burst,
       'buttons': sfx_buttons, 'moo': sfx_moo, 'cash': sfx_cash, 'snip': sfx_snip, 'rustle': sfx_rustle,
       'sweep': sfx_sweep}


# ------------------------------------------------------------------ ambience (background sound per scene)
def amb_room(n, seed=10):
    r = _noise(n, seed); b = np.cumsum(r); b -= _lowpass(b, 4000); b /= (np.abs(b).max() + 1e-9)
    return b * 0.05


def amb_crowd(n, seed=11):
    rng = np.random.default_rng(seed); x = _t(n); r = rng.normal(0, 1, n)
    voice = _lowpass(r, 18) - _lowpass(r, 90)                     # roughly 250-1200 Hz band
    mod = 0.55 + 0.25 * np.sin(2 * np.pi * 0.3 * x) + 0.2 * np.sin(2 * np.pi * 1.1 * x + 1)
    out = voice * mod * 0.5
    for k in range(int(n / SR / 1.5)):                              # distant laughs and calls
        i = int(rng.uniform(0, n / SR - 1) * SR); m = int(0.5 * SR)
        f = rng.uniform(180, 320)
        out[i:i + m] += np.sin(2 * np.pi * f * _t(m) * (1 + 0.1 * np.sin(2 * np.pi * 6 * _t(m)))) * np.sin(np.pi * _t(m) / 0.5) ** 2 * 0.05
    return out / (np.abs(out).max() + 1e-9) * 0.09 + amb_room(n, seed) * 0.5


def amb_forest(n, seed=12):
    rng = np.random.default_rng(seed); x = _t(n); r = rng.normal(0, 1, n)
    wind = _lowpass(r, 40) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.12 * x)) * 6
    out = wind / (np.abs(wind).max() + 1e-9) * 0.06
    for k in range(int(n / SR / 1.8)):
        i = int(rng.uniform(0, n / SR - 0.5) * SR); m = int(0.18 * SR)
        f0 = rng.uniform(2400, 3800)
        tt = _t(m); f = f0 + 900 * np.sin(np.pi * tt / 0.18)
        out[i:i + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.18) ** 2 * 0.025
    return out


def amb_shop(n, seed=13):
    out = amb_room(n, seed)
    for k in range(int(n / SR)):                                   # wall clock tick
        i = int(k * SR); m = int(0.02 * SR)
        if i + m < n: out[i:i + m] += _noise(m, k) * _env(m, 0.0005, 0.003) * 0.05
    return out


def amb_office(n, seed=14):
    out = amb_room(n, seed); rng = np.random.default_rng(seed)
    for k in range(int(n / SR / 3)):                               # distant typewriter bursts
        i = int(rng.uniform(0, n / SR - 1.5) * SR)
        burst = sfx_typing(1.0, seed + k) * 0.35
        out[i:i + len(burst)] += burst[:max(0, min(len(burst), n - i))]
    return out


def amb_living(n, seed=15):
    x = _t(n)
    return amb_room(n, seed) + np.sin(2 * np.pi * 60 * x) * 0.006 + np.sin(2 * np.pi * 120 * x) * 0.003


AMB = {'room': amb_room, 'crowd': amb_crowd, 'forest': amb_forest, 'shop': amb_shop,
       'office': amb_office, 'living': amb_living, 'none': lambda n, seed=0: np.zeros(n)}


# ---- comedy and scene sounds (Part 3 additions)
def sfx_sad_trombone():
    """wah wah wah waaah"""
    out = []
    for k, (f0, d) in enumerate(((311, 0.35), (293, 0.35), (277, 0.35), (262, 1.1))):
        n = int(d * SR); x = _t(n)
        f = f0 * (1 + (0.02 * np.sin(2 * np.pi * 6 * x) if k == 3 else 0))
        ph = 2 * np.pi * np.cumsum(f * np.ones(n)) / SR
        saw = sum(np.sin(j * ph) / j for j in range(1, 7))
        env = np.minimum(1, x / 0.03) * np.minimum(1, (d - x) / 0.08)
        out.append(_lowpass(saw, 6) * env * 0.12)
    return np.concatenate(out)


def sfx_record_scratch():
    n = int(0.55 * SR); x = _t(n); r = _noise(n, 21)
    f = 600 + 1800 * np.abs(np.sin(2 * np.pi * 3.2 * x))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return (tone * 0.5 + (r - _lowpass(r, 8)) * 0.8) * np.exp(-x / 0.25) * 0.22


def sfx_rimshot():
    out = np.zeros(int(0.9 * SR))
    for k, t0 in enumerate((0.0, 0.14, 0.32)):
        i = int(t0 * SR); m = int(0.5 * SR); x = _t(m); r = _noise(m, 30 + k)
        if k < 2: hit = (np.sin(2 * np.pi * 180 * x) * 0.6 + r * 0.5) * _env(m, 0.001, 0.07)
        else: hit = (r - _lowpass(r, 3)) * _env(m, 0.001, 0.35) * 1.2
        out[i:i + m] += hit * 0.3
    return out


def sfx_flash():
    """old camera flash: click + rising whine"""
    n = int(0.6 * SR); x = _t(n); r = _noise(n, 22)
    click = r * _env(n, 0.0005, 0.01) * 0.5
    whine = np.sin(2 * np.pi * np.cumsum(3000 + 5000 * x) / SR) * np.minimum(1, x / 0.05) * np.exp(-x / 0.3) * 0.04
    return click + whine


def sfx_whistle():
    n = int(0.9 * SR); x = _t(n)
    f = 2600 + 120 * np.sign(np.sin(2 * np.pi * 28 * x))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, x / 0.02) * np.minimum(1, (0.9 - x) / 0.05) * 0.1


def sfx_applause(d=2.5, seed=23):
    n = int(d * SR); out = np.zeros(n); rng = np.random.default_rng(seed)
    for k in range(int(d * 70)):
        i = int(rng.uniform(0, d - 0.05) * SR); m = int(0.03 * SR)
        out[i:i + m] += rng.normal(0, 1, m) * _env(m, 0.0005, 0.006) * rng.uniform(0.2, 0.5)
    x = _t(n)
    return out * np.minimum(1, x / 0.3) * np.minimum(1, (d - x) / 0.8) * 0.5


def sfx_swish():
    n = int(0.5 * SR); x = _t(n); r = _noise(n, 24)
    return (r - _lowpass(r, 5)) * np.sin(np.pi * x / 0.5) ** 3 * 0.2


def sfx_crowd_groan(seed=25):
    n = int(1.6 * SR); x = _t(n); rng = np.random.default_rng(seed); out = np.zeros(n)
    for k in range(12):
        f0 = rng.uniform(140, 260)
        f = f0 * (1 - 0.25 * x / 1.6)
        out += np.sin(2 * np.pi * np.cumsum(f) / SR) * rng.uniform(0.5, 1)
    return _lowpass(out, 10) * np.sin(np.pi * x / 1.6) * 0.03


def sfx_freeze():
    """ice crackle"""
    n = int(0.9 * SR); out = np.zeros(n); rng = np.random.default_rng(26)
    for k in range(40):
        i = int(rng.uniform(0, 0.8) * SR); m = int(0.008 * SR)
        out[i:i + m] += rng.normal(0, 1, m) * rng.uniform(0.1, 0.4)
    x = _t(n)
    return out + np.sin(2 * np.pi * 3500 * x) * _env(n, 0.002, 0.3) * 0.03


def sfx_slide_up():
    n = int(0.6 * SR); x = _t(n)
    return np.sin(2 * np.pi * np.cumsum(500 + 1600 * (x / 0.6) ** 1.5) / SR) * np.sin(np.pi * x / 0.6) * 0.1


def sfx_boing():
    n = int(0.7 * SR); x = _t(n)
    f = 220 + 160 * np.sin(2 * np.pi * 12 * x) * np.exp(-x / 0.25)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.25) * 0.18


def sfx_cards(d=1.5, seed=27):
    """punch cards feeding a 1950s reader"""
    n = int(d * SR); out = np.zeros(n); rng = np.random.default_rng(seed)
    for k in range(int(d * 16)):
        i = int(k / 16 * SR); m = int(0.04 * SR)
        out[i:i + m] += (rng.normal(0, 1, m) * 0.5 + np.sin(2 * np.pi * 900 * _t(m))) * _env(m, 0.001, 0.01) * 0.12
    return out


LIB.update({'trombone': sfx_sad_trombone, 'scratch': sfx_record_scratch, 'rimshot': sfx_rimshot, 'flash': sfx_flash,
            'whistle': sfx_whistle, 'applause': sfx_applause, 'swish': sfx_swish, 'groan': sfx_crowd_groan,
            'freeze': sfx_freeze, 'slide': sfx_slide_up, 'boing': sfx_boing, 'cards': sfx_cards})


def amb_party(n, seed=31):
    """muffled party music next door + chatter"""
    x = _t(n); out = np.zeros(n); beat = 60 / 118
    for k in np.arange(0, n / SR, beat):
        i = int(k * SR); m = min(int(0.25 * SR), n - i)
        if m > 0: out[i:i + m] += np.sin(2 * np.pi * 55 * _t(m)) * _env(m, 0.003, 0.08) * 0.5
    bass_notes = (55, 55, 65.4, 49)
    for k in np.arange(0, n / SR, beat * 2):
        i = int(k * SR); m = min(int(beat * 2 * SR), n - i)
        if m > 0: out[i:i + m] += np.sin(2 * np.pi * bass_notes[int(k / beat / 2) % 4] * 2 * _t(m)) * 0.15
    out = _lowpass(out, 30)
    return out / (np.abs(out).max() + 1e-9) * 0.07 + amb_crowd(n, seed) * 0.6


def amb_winter(n, seed=32):
    x = _t(n); r = _noise(n, seed)
    howl = _lowpass(r, 25) * 6 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.17 * x) ** 2)
    whistle = np.sin(2 * np.pi * np.cumsum(500 + 250 * np.sin(2 * np.pi * 0.09 * x)) / SR) * 0.01 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.13 * x))
    return howl / (np.abs(howl).max() + 1e-9) * 0.09 + whistle


def amb_stadium(n, seed=33):
    x = _t(n); r = _noise(n, seed)
    roar = (_lowpass(r, 12) - _lowpass(r, 80)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.2 * x))
    return roar / (np.abs(roar).max() + 1e-9) * 0.1


def amb_hall(n, seed=34):
    return amb_crowd(n, seed) * 0.7 + amb_room(n, seed)


AMB.update({'party': amb_party, 'winter': amb_winter, 'stadium': amb_stadium, 'hall': amb_hall})


def sfx_clap():
    """high five"""
    n = int(0.3 * SR); x = _t(n); r = _noise(n, 41)
    return (r - _lowpass(r, 4)) * _env(n, 0.0005, 0.03) * 0.6 + np.sin(2 * np.pi * 900 * x) * _env(n, 0.001, 0.02) * 0.1


def sfx_horn():
    """party horn"""
    n = int(0.7 * SR); x = _t(n)
    f = 520 + 60 * np.sin(2 * np.pi * 9 * x)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sq = np.sign(np.sin(ph)) * 0.6 + np.sin(2 * ph) * 0.3
    return _lowpass(sq, 5) * np.minimum(1, x / 0.03) * np.minimum(1, (0.7 - x) / 0.1) * 0.1


LIB.update({'clap': sfx_clap, 'horn': sfx_horn})


def build_soundtrack(duration, events, ambience, path, mood='warm', seed=0, bpm=90, music_gain=0.55):
    """events: [(t, kind, gain)]; ambience: [(t0, t1, kind, gain)] -> one wav (music + ambience + SFX)."""
    N = int(duration * SR)
    mix = E.music_bed(duration, mood=mood, seed=seed, bpm=bpm)[:N] * music_gain
    for k, (t0, t1, kind, g) in enumerate(ambience):
        a, b = int(max(0, t0) * SR), int(min(duration, t1) * SR)
        if b <= a: continue
        seg = AMB[kind](b - a, 20 + k) * g
        fade = int(0.3 * SR)
        if len(seg) > 2 * fade:
            seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
        mix[a:b] += seg
    cache = {}
    for tm, kind, g in events:
        if kind not in cache: cache[kind] = LIB[kind]()
        s = cache[kind]; i = int(tm * SR)
        if i < 0 or i >= N: continue
        n = min(len(s), N - i); mix[i:i + n] += g * s[:n]
    rms = np.sqrt(np.mean(mix ** 2)) + 1e-9
    mix = mix * (0.035 / rms)                      # average level about -29 dBFS
    mix = np.tanh(mix / 0.9) * 0.9                 # soft limiter: bursts stay loud without clipping
    import wave
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()


# ---- MindScope Buffett additions
def sfx_ring(d=1.2, seed=21):
    """old desk-phone bell: two short bursts of a fast warbling tone"""
    n = int(d * SR); x = _t(n)
    tone = np.sin(2 * np.pi * 900 * x) + 0.6 * np.sin(2 * np.pi * 1350 * x)
    trem = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * x))
    gate = ((x % 0.6) < 0.4).astype(float)
    return tone * trem * gate * np.minimum(1, (d - x) / 0.05) * 0.12


LIB.update({'ring': sfx_ring})


# ---- MindScope merger additions
def sfx_clank(d=0.5):
    """metal bolt clank: two inharmonic partials with a fast decay"""
    n = int(d * SR); x = np.arange(n) / SR
    s = np.sin(2 * np.pi * 520 * x) + 0.7 * np.sin(2 * np.pi * 1370 * x) + 0.4 * np.sin(2 * np.pi * 2210 * x)
    return s * np.exp(-x / 0.08) * 0.18


def sfx_click():
    n = int(0.05 * SR); x = np.arange(n) / SR
    return np.sin(2 * np.pi * 2400 * x) * np.exp(-x / 0.006) * 0.25


def sfx_gavel():
    n = int(0.4 * SR); x = np.arange(n) / SR; r = np.random.default_rng(5).normal(0, 1, n)
    return (np.sin(2 * np.pi * 180 * x) * 0.8 + r * np.exp(-x / 0.01)) * np.exp(-x / 0.06) * 0.4


def sfx_pour(d=0.9):
    n = int(d * SR); x = np.arange(n) / SR; r = np.random.default_rng(8).normal(0, 1, n)
    sm = np.convolve(r, np.ones(25) / 25, 'same')
    return sm * np.sin(np.pi * x / d) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * x)) * 0.5


def sfx_creak(d=0.8):
    n = int(d * SR); x = np.arange(n) / SR
    f = 160 + 60 * np.sin(2 * np.pi * 1.3 * x)
    saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
    return saw * np.sin(np.pi * x / d) * 0.07


LIB.update({'clank': sfx_clank, 'click': sfx_click, 'gavel': sfx_gavel, 'pour': sfx_pour, 'creak': sfx_creak, 'crowd': LIB['applause']})


# ---- MindScope Radiant additions
def sfx_horn(d=1.4):
    """ship horn: low two-tone drone with slow attack"""
    n = int(d * SR); x = np.arange(n) / SR
    s = np.sin(2 * np.pi * 98 * x) + 0.6 * np.sin(2 * np.pi * 147 * x) + 0.3 * np.sin(2 * np.pi * 196 * x)
    return s * np.minimum(1, x / 0.15) * np.minimum(1, (d - x) / 0.3) * 0.12


if 'horn' not in LIB: LIB.update({'horn': sfx_horn})
