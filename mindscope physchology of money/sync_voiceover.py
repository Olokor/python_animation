#!/usr/bin/env python3
"""
MindScope voiceover sync tool.

Generates the Edge TTS narration (en-US-GuyNeural, +5%), lines every line up with
the rendered video using the timeline the Manim scenes wrote, builds the music and
SFX bed, ducks the music under the voice and muxes the final MP4.

Commands
--------
  measure      Synthesize every narration segment with Edge TTS, store MP3s and
               real durations + word timings in voice/timings.json.
  mix          Build the soundtrack and mux it onto the assembled video.
               --no-voice builds music + SFX only (preview).
  srt          Write YouTube captions (captions.srt) from the timeline.
  all          measure + mix + srt  (the normal one-shot path)

Two ways to sync
----------------
  FIT (fast, no re-render):
      python sync_voiceover.py all
      Each line is placed at its scene's timestamp. Lines slightly longer than
      their slot are time-compressed (max 1.15x, pitch preserved). Shorter lines
      are padded with silence.

  RETIME (frame-perfect, needs a re-render):
      python sync_voiceover.py measure        # writes voice/timings.json
      ./render_all.sh                         # scenes now read real durations + word cues
      python sync_voiceover.py mix
      python sync_voiceover.py srt
      After a retime render every slot matches its audio exactly (tempo 1.00x).

Requirements: Python 3.10+, ffmpeg/ffprobe on PATH, `pip install edge-tts numpy`.
"""
import argparse
import asyncio
import hashlib
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

# Windows consoles default to cp1252, which can't print some characters used in the status messages
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from narration import CHAPTERS, VOICE, RATE, VOLUME, SEGMENT_TEXT  # noqa: E402

SR = 44100
VOICE_DIR = ROOT / "voice"
SEG_DIR = VOICE_DIR / "segments"
TIMINGS = VOICE_DIR / "timings.json"
TIMELINE_DIR = ROOT / "timeline"
BUILD = ROOT / "build"
VIDEO_SILENT = BUILD / "mindscope_video_only.mp4"
FINAL = BUILD / "MindScope_Psychology_of_Money_1080p30.mp4"
MAX_TEMPO = 1.15


class VoiceError(RuntimeError):
    pass


# ═════════════════════════════════════════════════════════════════════════════
# helpers
# ═════════════════════════════════════════════════════════════════════════════
def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise RuntimeError(f"command failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r.stdout


def probe_duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]).strip())


def decode(path, tempo=1.0):
    """Decode any audio file to mono float32 @ SR, optional pitch-preserving tempo."""
    af = ["-af", f"atempo={tempo:.4f}"] if abs(tempo - 1.0) > 1e-3 else []
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), *af, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                       capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg could not decode {path}:\n{r.stderr.decode(errors='replace')[-1500:]}")
    raw = r.stdout[: len(r.stdout) // 4 * 4]
    a = np.frombuffer(raw, dtype=np.float32).copy()
    bad = int((~np.isfinite(a)).sum())
    if bad:
        print(f"   ! {Path(path).name}: {bad} invalid samples zeroed")
        a = np.nan_to_num(a, nan=0.0, posinf=0.0, neginf=0.0)
    if a.size == 0:
        raise VoiceError(f"{path} decoded to zero samples (file empty or corrupt). Delete it and run: python sync_voiceover.py measure")
    return np.clip(a, -1.0, 1.0)


def level(x):
    """(peak dBFS, rms dBFS) ignoring silence; sampled for speed."""
    v = np.asarray(x[::7], dtype=np.float32).ravel()
    v = v[np.isfinite(v)]
    if v.size == 0:
        return -999.0, -999.0
    pk = float(np.abs(v).max())
    loud = v[np.abs(v) > 1e-4]
    rms = float(np.sqrt(np.mean(loud.astype(np.float64) ** 2))) if loud.size else 0.0
    db = lambda z: 20 * np.log10(z) if z > 0 else -999.0
    return round(db(pk), 1), round(db(rms), 1)


def finite(x, name):
    bad = int((~np.isfinite(x[::5])).sum())
    if bad:
        print(f"   ! {name}: invalid samples found, zeroing them")
        np.nan_to_num(x, copy=False, nan=0.0, posinf=0.0, neginf=0.0)
    return x


def write_wav(path, stereo):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        for i in range(0, len(stereo), SR * 30):
            blk = np.clip(stereo[i:i + SR * 30], -1, 1)
            w.writeframes((blk * 32767).astype(np.int16).tobytes())


def text_hash(text):
    return hashlib.sha1(f"{VOICE}|{RATE}|{VOLUME}|{text}".encode()).hexdigest()[:12]


# ═════════════════════════════════════════════════════════════════════════════
# 1) Edge TTS
# ═════════════════════════════════════════════════════════════════════════════
async def synth_one(sid, text, out_mp3, retries=3):
    import edge_tts
    last = None
    for attempt in range(1, retries + 1):
        try:
            try:
                comm = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME, boundary="WordBoundary")
            except TypeError:  # older edge-tts
                comm = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
            words, audio = [], bytearray()
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    audio.extend(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    words.append([chunk["text"], round(chunk["offset"] / 1e7, 3)])
            if len(audio) < 2000:
                raise VoiceError(f"Edge TTS returned no audio for {sid}")
            out_mp3.write_bytes(bytes(audio))
            return words
        except Exception as e:  # network, rate limit, etc.
            last = e
            await asyncio.sleep(2 * attempt)
    raise VoiceError(f"Voice generation failed for segment {sid} after {retries} attempts: {last!r}")


def cmd_measure(args):
    SEG_DIR.mkdir(parents=True, exist_ok=True)
    timings = json.loads(TIMINGS.read_text()) if TIMINGS.exists() else {}
    todo = []
    for ch, data in CHAPTERS.items():
        for seg in data["segments"]:
            sid, text = seg[0], seg[1]
            h = text_hash(text)
            mp3 = SEG_DIR / f"{sid}.mp3"
            if not args.force and mp3.exists() and timings.get(sid, {}).get("hash") == h:
                continue
            todo.append((sid, text, h, mp3))
    print(f"Synthesizing {len(todo)} segment(s) with {VOICE} {RATE} …")

    async def runner():
        for i, (sid, text, h, mp3) in enumerate(todo, 1):
            words = await synth_one(sid, text, mp3)
            dur = probe_duration(mp3)
            timings[sid] = dict(duration=round(dur, 3), words=words, hash=h)
            print(f"  [{i}/{len(todo)}] {sid}: {dur:.2f}s")
            TIMINGS.write_text(json.dumps(timings, indent=1))
    asyncio.run(runner())
    missing = [s for s in SEGMENT_TEXT if s not in timings]
    if missing:
        raise VoiceError(f"Missing voice for: {missing}")
    total = sum(timings[s]["duration"] for s in SEGMENT_TEXT)
    print(f"Done. Total speech: {total / 60:.1f} min → {TIMINGS.relative_to(ROOT)}")


# ═════════════════════════════════════════════════════════════════════════════
# 2) Timeline
# ═════════════════════════════════════════════════════════════════════════════
def chapter_videos():
    vids = []
    for ch in CHAPTERS:
        p = ROOT / "media" / "videos" / ch / "1080p30" / f"{ch}.mp4"
        if not p.exists():
            raise FileNotFoundError(f"Missing render for {ch}: {p}  (run ./render_all.sh)")
        vids.append((ch, p))
    return vids


def chapter_durations():
    """Chapter lengths from the per-chapter renders, or timeline/chapters.json if they're absent."""
    try:
        return [(ch, probe_duration(p)) for ch, p in chapter_videos()]
    except FileNotFoundError:
        f = TIMELINE_DIR / "chapters.json"
        if not f.exists():
            raise
        return [tuple(x) for x in json.loads(f.read_text())]


def global_timeline():
    """Absolute segment + sfx times across the assembled video."""
    segs, sfx, offset, chapters = [], [], 0.0, []
    for ch, dur in chapter_durations():
        tl = json.loads((TIMELINE_DIR / f"{ch}.json").read_text())
        chapters.append((ch, offset, dur))
        for s in tl["segments"]:
            segs.append(dict(s, t=offset + s["start"], chapter=ch))
        for e in tl["sfx"]:
            sfx.append(dict(e, t=offset + e["t"], chapter=ch))
        offset += dur
    return segs, sfx, chapters, offset


def cmd_assemble(args=None):
    BUILD.mkdir(exist_ok=True)
    lst = BUILD / "concat.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for _, p in chapter_videos()))
    tmp = BUILD / "video_tmp.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(tmp)])
    tmp.replace(VIDEO_SILENT)
    (TIMELINE_DIR / "chapters.json").write_text(json.dumps([[ch, round(probe_duration(p), 4)] for ch, p in chapter_videos()]))
    t, lines = 0.0, []
    for ch, p in chapter_videos():
        lines.append(f"{int(t // 60):02d}:{int(t % 60):02d} {CHAPTERS[ch]['title']}")
        t += probe_duration(p)
    (BUILD / "chapter_times.txt").write_text("\n".join(lines) + "\n")
    print(f"Assembled {VIDEO_SILENT.relative_to(ROOT)} ({probe_duration(VIDEO_SILENT) / 60:.2f} min)")


# ═════════════════════════════════════════════════════════════════════════════
# 3) Music + SFX synthesis (deterministic, royalty-free, generated here)
# ═════════════════════════════════════════════════════════════════════════════
def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


CHORDS = {  # per-chapter mood: lists of MIDI chords, 8 s each
    "calm":    [[50, 57, 62, 65, 69], [46, 53, 58, 62, 69], [41, 53, 57, 60, 64], [48, 55, 60, 64, 67]],   # Dm9 Bbmaj7 Fmaj7 C
    "tense":   [[45, 52, 57, 60, 64], [46, 53, 58, 61, 65], [43, 50, 55, 58, 62], [45, 52, 56, 59, 64]],   # Am Bbm Gm E7-ish
    "warm":    [[41, 48, 57, 60, 64], [43, 50, 59, 62, 67], [45, 52, 60, 64, 69], [38, 50, 57, 62, 66]],   # F G Am D
}
MOOD = {"ch01": "calm", "ch02": "calm", "ch03": "calm", "ch04": "tense", "ch05": "tense", "ch06": "warm",
        "ch07": "calm", "ch08": "warm", "ch09": "calm", "ch10": "warm"}


def one_pole_lp(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    acc = 0.0
    # vectorised in blocks via lfilter-like recursion (pure numpy, chunked)
    for i in range(0, len(x), 4096):
        blk = x[i:i + 4096]
        out = np.empty_like(blk)
        for k, v in enumerate(blk):
            acc = (1 - a) * v + a * acc
            out[k] = acc
        y[i:i + 4096] = out
    return y


def pad_chord(notes, dur, rng, bright=0.5):
    t = np.arange(int(dur * SR)) / SR
    L = np.zeros_like(t)
    R = np.zeros_like(t)
    for j, n in enumerate(notes):
        f = midi(n)
        amp = 0.16 if j == 0 else 0.09
        for det, pan in ((-0.12, 0.8), (0.12, 0.2), (0.0, 0.5)):
            ph = rng.uniform(0, 2 * np.pi)
            s = np.sin(2 * np.pi * (f + det) * t + ph) + bright * 0.18 * np.sin(2 * np.pi * 2 * (f + det) * t + ph)
            L += amp * (1 - pan) * s
            R += amp * pan * s
    sub = 0.18 * np.sin(2 * np.pi * midi(notes[0] - 12) * t)
    L += sub
    R += sub
    env = np.minimum(1, t / 2.2) * np.minimum(1, (dur - t) / 2.2)
    env = np.clip(env, 0, 1) ** 1.3
    trem = 1 + 0.06 * np.sin(2 * np.pi * 0.18 * t)
    return L * env * trem, R * env * trem


def bell(freq, dur=2.4, amp=0.12):
    t = np.arange(int(dur * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * freq * m * t) * np.exp(-t * d) for m, a, d in ((1, 1, 2.2), (2.01, 0.35, 3.5), (3.98, 0.12, 6)))
    return amp * s * np.minimum(1, t / 0.005)


def build_music(total, chapters):
    rng = np.random.default_rng(7)
    M = np.zeros((int(total * SR) + SR, 2), dtype=np.float32)
    L, R = M[:, 0], M[:, 1]
    step = 8.0
    hop = 6.5  # overlapping chords crossfade
    for ch, off, dur in chapters:
        chords = CHORDS[MOOD[ch]]
        k = 0
        t0 = off
        while t0 < off + dur:
            cl, cr = pad_chord(chords[k % len(chords)], step, rng, 0.4 if MOOD[ch] != "tense" else 0.7)
            i = int(t0 * SR)
            n = min(len(cl), len(L) - i)
            L[i:i + n] += cl[:n]
            R[i:i + n] += cr[:n]
            # sparse bell motif
            if k % 2 == 0:
                for b, dt in enumerate((0.0, 1.2, 2.6)):
                    note = chords[k % len(chords)][2 + b % 3] + 12
                    bs = bell(midi(note), amp=0.05)
                    j = int((t0 + 1.5 + dt) * SR)
                    m = min(len(bs), len(L) - j)
                    if m > 0:
                        L[j:j + m] += bs[:m] * (0.7 if b % 2 else 0.4)
                        R[j:j + m] += bs[:m] * (0.4 if b % 2 else 0.7)
            if MOOD[ch] == "tense":  # soft heartbeat pulse
                for p in np.arange(0, step, 1.0):
                    tt = np.arange(int(0.25 * SR)) / SR
                    thump = 0.22 * np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 18)
                    j = int((t0 + p) * SR)
                    m = min(len(thump), len(L) - j)
                    L[j:j + m] += thump[:m]
                    R[j:j + m] += thump[:m]
            t0 += hop
            k += 1
    # gentle chapter-boundary dips so cuts breathe
    for ch, off, dur in chapters:
        for edge in (off, off + dur):
            i = int(edge * SR)
            w = int(1.2 * SR)
            a, b = max(0, i - w), min(len(L), i + w)
            x = np.abs(np.arange(a, b) - i) / w
            L[a:b] *= 0.35 + 0.65 * x
            R[a:b] *= 0.35 + 0.65 * x
    peak = max(float(np.abs(M).max()), 1e-9)
    M /= peak
    return M


def sfx_sound(name, rng):
    t = lambda d: np.arange(int(d * SR)) / SR
    if name == "whoosh":
        d = 0.9
        x = rng.normal(0, 1, int(d * SR))
        env = np.sin(np.pi * np.clip(t(d) / d, 0, 1)) ** 2
        lp = one_pole_lp(x, 1800)
        hp = x - one_pole_lp(x, 300)
        return 0.5 * (0.6 * lp + 0.25 * hp) * env
    if name in ("hit", "boom"):
        d = 1.6 if name == "hit" else 3.2
        tt = t(d)
        f = 70 if name == "hit" else 48
        body = np.sin(2 * np.pi * f * tt * (1 - 0.15 * tt / d)) * np.exp(-tt * (3.5 if name == "hit" else 1.6))
        noise = one_pole_lp(rng.normal(0, 1, len(tt)), 900) * np.exp(-tt * 9)
        tail = bell(midi(62 if name == "hit" else 50), d, 0.25)
        return 0.9 * body + 0.5 * noise + tail[:len(tt)]
    if name == "pop":
        tt = t(0.12)
        return 0.5 * np.sin(2 * np.pi * (520 + 2600 * tt) * tt) * np.exp(-tt * 40)
    if name == "tick":
        tt = t(0.05)
        return 0.35 * np.sin(2 * np.pi * 2100 * tt) * np.exp(-tt * 120)
    if name == "click":
        tt = t(0.03)
        return 0.6 * rng.normal(0, 1, len(tt)) * np.exp(-tt * 300)
    if name == "chime":
        return bell(midi(81), 2.5, 0.35) + bell(midi(88), 2.5, 0.2)
    if name == "rise":
        d = 1.8
        tt = t(d)
        f = 180 + 520 * (tt / d) ** 2
        ph = 2 * np.pi * np.cumsum(f) / SR
        return 0.25 * np.sin(ph) * (tt / d) ** 1.5 * np.minimum(1, (d - tt) / 0.15)
    if name == "drop":
        d = 1.2
        tt = t(d)
        f = 700 * np.exp(-tt * 2.6) + 50
        ph = 2 * np.pi * np.cumsum(f) / SR
        return 0.45 * np.sin(ph) * np.exp(-tt * 1.8)
    if name == "swell":
        d = 3.0
        tt = t(d)
        x = one_pole_lp(rng.normal(0, 1, len(tt)), 600)
        return 0.6 * x * (tt / d) ** 2 * np.minimum(1, (d - tt) / 0.4)
    return np.zeros(10)


def build_sfx(total, events):
    rng = np.random.default_rng(3)
    cache = {}
    out = np.zeros(int(total * SR) + SR, dtype=np.float32)
    for e in events:
        s = cache.setdefault(e["name"], sfx_sound(e["name"], rng))
        i = int(max(0, e["t"]) * SR)
        n = min(len(s), len(out) - i)
        if n > 0:
            out[i:i + n] += s[:n] * 10 ** (e.get("gain", 0) / 20)
    return out


def envelope(x, attack=0.03, release=0.5):
    a_up = np.exp(-1 / (attack * SR / 64))
    a_dn = np.exp(-1 / (release * SR / 64))
    blk = np.abs(x[: len(x) // 64 * 64]).reshape(-1, 64).max(1)
    env = np.zeros_like(blk)
    acc = 0.0
    for i, v in enumerate(blk):
        a = a_up if v > acc else a_dn
        acc = a * acc + (1 - a) * v
        env[i] = acc
    env = np.repeat(env.astype(np.float32), 64)
    return np.pad(env, (0, len(x) - len(env)))


# ═════════════════════════════════════════════════════════════════════════════
# 4) Mix
# ═════════════════════════════════════════════════════════════════════════════
def cmd_mix(args):
    global VIDEO_SILENT
    BUILD.mkdir(parents=True, exist_ok=True)
    if getattr(args, "video", None):
        VIDEO_SILENT = Path(args.video.strip().strip('"')).resolve()   # any MP4 of this render; only its video stream is used
        if not VIDEO_SILENT.exists():
            raise FileNotFoundError(f"--video file not found: {VIDEO_SILENT}\n(If the path contains spaces, wrap it in double quotes.)")
    elif not VIDEO_SILENT.exists() or args.assemble:
        cmd_assemble()
    segs, sfx_events, chapters, total = global_timeline()
    n = int(total * SR) + SR
    voice = np.zeros(n, dtype=np.float32)
    report = []
    if not args.no_voice:
        if not TIMINGS.exists():
            raise VoiceError("voice/timings.json not found. Run: python sync_voiceover.py measure")
        timings = json.loads(TIMINGS.read_text())
        for s in segs:
            sid = s["id"]
            mp3 = SEG_DIR / f"{sid}.mp3"
            if not mp3.exists() or sid not in timings:
                raise VoiceError(f"No voice audio for {sid}. Run: python sync_voiceover.py measure")
            dur = timings[sid]["duration"]
            room = s["slot"] - 0.2
            tempo = 1.0
            if dur > room:
                tempo = min(MAX_TEMPO, dur / room)
            a = decode(mp3, tempo)
            i = int(s["t"] * SR)
            m = min(len(a), n - i)
            voice[i:i + m] += a[:m]
            over = len(a) / SR - s["slot"]
            report.append((sid, dur, s["slot"], tempo, over))
        stretched = [r for r in report if r[3] > 1.001]
        overflow = [r for r in report if r[4] > 0.05]
        print(f"Placed {len(report)} lines. Time-compressed: {len(stretched)}  "
              f"(max {max([r[3] for r in report] + [1]):.3f}x). Overflowing slot: {len(overflow)}")
        for sid, d, sl, tp, ov in overflow:
            print(f"   ! {sid}: speech {d:.2f}s vs slot {sl:.2f}s, runs {ov:.2f}s long → run the RETIME workflow for perfect sync")
        (BUILD / "sync_report.json").write_text(json.dumps(report, indent=1))

    print("Generating music bed and sound effects …")
    music = finite(build_music(total, chapters)[:n], "music")
    sfx = finite(build_sfx(total, sfx_events)[:n], "sfx")
    voice = finite(voice, "voice")
    for name, x in (("voice", voice), ("music", music), ("sfx", sfx)):
        pk, rms = level(x)
        print(f"   level {name:<6} peak {pk:7.1f} dBFS   rms {rms:7.1f} dBFS")
    if not args.no_voice and level(voice)[0] < -60:
        raise VoiceError("The voice track is silent after decoding. Run: python sync_voiceover.py diagnose")
    # ducking: music sits at -22 dB, dips another ~9 dB under the voice
    if not args.no_voice:
        env = envelope(voice)
        env = env / (float(env.max()) + 1e-9)
        duck = (1.0 - 0.65 * np.clip(env * 3, 0, 1)).astype(np.float32)
        del env
    else:
        duck = np.ones(n, dtype=np.float32)
    mg = 10 ** (-22 / 20) if not args.no_voice else 10 ** (-16 / 20)
    sg = 10 ** (-12 / 20)
    duck *= mg
    mix = music
    mix *= duck[:, None]
    del duck
    sfx *= sg
    sfx += voice * 0.92
    mix += sfx[:, None]
    del sfx, voice
    finite(mix, "mix")
    pk, rms = level(mix)
    print(f"   level mix    peak {pk:7.1f} dBFS   rms {rms:7.1f} dBFS")
    if pk < -60:
        raise RuntimeError("Final mix is silent. Run: python sync_voiceover.py diagnose  and send the output.")
    BUILD.mkdir(exist_ok=True)
    wav = BUILD / ("soundtrack_preview.wav" if args.no_voice else "soundtrack.wav")
    write_wav(wav, mix)
    out = Path(args.out) if args.out else (BUILD / "MindScope_preview_music_only_1080p30.mp4" if args.no_voice else FINAL)
    tmp = out.with_name(out.stem + ".tmp.mp4")
    print("Muxing (video stream copied, audio loudness-normalised to -14 LUFS) …")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(VIDEO_SILENT), "-i", str(wav), "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-shortest", "-movflags", "+faststart", str(tmp)])
    tmp.replace(out)
    print(f"Done → {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}  ({probe_duration(out) / 60:.2f} min)")


# ═════════════════════════════════════════════════════════════════════════════
# 5) Captions
# ═════════════════════════════════════════════════════════════════════════════
def fmt_ts(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"


def cmd_srt(args):
    BUILD.mkdir(parents=True, exist_ok=True)
    segs, _, _, _ = global_timeline()
    timings = json.loads(TIMINGS.read_text()) if TIMINGS.exists() else {}
    lines, k = [], 1
    for s in segs:
        text = SEGMENT_TEXT[s["id"]]
        words = text.split()
        speech = timings.get(s["id"], {}).get("duration", s["speech"])
        speech = min(speech, s["slot"])
        # chunk ≈ 9 words, timed proportionally (or by real word boundaries if present)
        wb = timings.get(s["id"], {}).get("words") or []
        chunks = [words[i:i + 9] for i in range(0, len(words), 9)]
        idx = 0
        for c in chunks:
            if wb and len(wb) >= idx + 1:
                t0 = wb[min(idx, len(wb) - 1)][1]
                t1 = wb[min(idx + len(c), len(wb) - 1)][1] if idx + len(c) < len(wb) else speech
            else:
                t0 = speech * idx / len(words)
                t1 = speech * (idx + len(c)) / len(words)
            lines.append(f"{k}\n{fmt_ts(s['t'] + t0)} --> {fmt_ts(s['t'] + t1)}\n{' '.join(c)}\n")
            k += 1
            idx += len(c)
    out = BUILD / "captions.srt"
    BUILD.mkdir(exist_ok=True)
    out.write_text("\n".join(lines))
    print(f"Captions → {out.relative_to(ROOT)} ({k - 1} cues)")


def cmd_diagnose(args):
    import platform
    print(f"Python {sys.version.split()[0]} on {platform.platform()} · numpy {np.__version__}")
    try:
        print("ffmpeg:", run(["ffmpeg", "-version"]).splitlines()[0])
    except Exception as e:
        print("ffmpeg: NOT FOUND or failed:", e)
        return
    segs = sorted(SEG_DIR.glob("*.mp3"))
    print(f"voice segments on disk: {len(segs)} / {len(SEGMENT_TEXT)}  ({SEG_DIR})")
    for p in segs[:3] + segs[-2:]:
        try:
            a = decode(p)
            pk, rms = level(a)
            print(f"   {p.name:<12} {p.stat().st_size:>7} bytes  {len(a) / SR:5.2f}s  peak {pk} dBFS")
        except Exception as e:
            print(f"   {p.name}: FAILED {e}")
    segs_tl, sfx, chapters, total = global_timeline()
    print(f"timeline: {len(segs_tl)} lines, {len(sfx)} sfx, {total / 60:.2f} min, {len(chapters)} chapters")
    m = build_music(min(total, 20.0), [(chapters[0][0], 0.0, 20.0)])
    print("music test (20 s): peak/rms", level(m))
    for f in sorted(BUILD.glob("*.wav")):
        with wave.open(str(f)) as w:
            fr = w.readframes(SR * 60)
            x = np.frombuffer(fr, dtype=np.int16)
            print(f"   {f.name}: {w.getnchannels()}ch {w.getframerate()} Hz, first minute peak {int(np.abs(x).max()) if x.size else 0}/32767")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("measure"); m.add_argument("--force", action="store_true")
    x = sub.add_parser("mix"); x.add_argument("--no-voice", action="store_true"); x.add_argument("--assemble", action="store_true"); x.add_argument("--out")
    x.add_argument("--video", help="use this MP4's video stream (e.g. the delivered preview) instead of assembling chapter renders")
    sub.add_parser("srt")
    sub.add_parser("assemble")
    sub.add_parser("diagnose")
    a = sub.add_parser("all"); a.add_argument("--force", action="store_true"); a.add_argument("--video")
    args = ap.parse_args()
    if args.cmd == "measure":
        cmd_measure(args)
    elif args.cmd == "mix":
        cmd_mix(args)
    elif args.cmd == "srt":
        cmd_srt(args)
    elif args.cmd == "assemble":
        cmd_assemble()
    elif args.cmd == "diagnose":
        cmd_diagnose(args)
    elif args.cmd == "all":
        cmd_measure(args)
        args.no_voice, args.assemble, args.out = False, not args.video, None
        cmd_mix(args)
        cmd_srt(args)


if __name__ == "__main__":
    main()