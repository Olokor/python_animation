"""Edge TTS narration. Audio duration is the single source of truth for timing."""
import asyncio
import hashlib
import json
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "narration" / "script.txt"
AUDIO = ROOT / "assets" / "audio"
SEGDIR = AUDIO / "segments"
TIMINGS = AUDIO / "timings.json"

VOICE = "en-US-GuyNeural"
RATE = "+5%"
VOLUME = "+0%"
GAP = 0.35          # seconds of silence after every segment
LEAD_IN = {"intro": 2.5}        # silent dark opening before narration
TAIL = {"conclusion": 6.0}      # silent end screen after narration
SR = 44100


class TTSError(RuntimeError):
    pass


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise TTSError("Command failed: %s\n%s" % (" ".join(map(str, cmd)), p.stderr[-800:]))
    return p.stdout


def probe_duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", str(path)])
    return float(out.strip())


def parse_script(path=SCRIPT):
    """Return {chapter: {segment: text}} preserving script order."""
    chapters = {}
    chapter = None
    seg = None
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@chapter "):
            chapter = line.split(None, 1)[1]
            chapters[chapter] = {}
            seg = None
        elif line.startswith("@seg "):
            if chapter is None:
                raise TTSError("@seg before any @chapter in script")
            seg = line.split(None, 1)[1]
            chapters[chapter][seg] = []
        else:
            if seg is None:
                raise TTSError("Text outside a segment: %r" % line)
            chapters[chapter][seg].append(line)
    result = {}
    for c, segs in chapters.items():
        result[c] = {}
        for s, lines in segs.items():
            if not lines:
                raise TTSError("Empty segment %s/%s" % (c, s))
            result[c][s] = " ".join(lines)
    if not result:
        raise TTSError("No chapters found in %s" % path)
    return result


async def _synth(text, out):
    import edge_tts
    comm = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
    await comm.save(str(out))


def synth(text, out, attempts=3):
    """Synthesize with the fixed voice. Retries, then raises. Never substitutes a voice."""
    last = None
    for n in range(1, attempts + 1):
        try:
            asyncio.run(_synth(text, out))
            if Path(out).exists() and Path(out).stat().st_size > 1000:
                return
            raise TTSError("TTS produced an empty file")
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(2 * n)
    raise TTSError("TTS failed for %s after %d attempts with voice %s: %s"
                   % (Path(out).name, attempts, VOICE, last))


def make_silence(seconds, out):
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
         "-i", "anullsrc=r=%d:cl=stereo" % SR, "-t", "%.3f" % seconds, str(out)])


def pad_segment(mp3, wav):
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3),
         "-af", "aresample=%d,apad=pad_dur=%.3f" % (SR, GAP),
         "-ac", "2", str(wav)])


def concat(wavs, out_mp3):
    lst = out_mp3.with_suffix(".txt")
    lst.write_text("".join("file '%s'\n" % Path(w).resolve() for w in wavs), encoding="utf-8")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
         "-i", str(lst), "-c:a", "libmp3lame", "-b:a", "192k", str(out_mp3)])
    lst.unlink()


def generate_all(force=False, only=None):
    """Create per-segment and per-chapter narration and write timings.json."""
    AUDIO.mkdir(parents=True, exist_ok=True)
    SEGDIR.mkdir(parents=True, exist_ok=True)
    script = parse_script()
    manifest_path = SEGDIR / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    timings = json.loads(TIMINGS.read_text()) if TIMINGS.exists() else {}

    for chapter, segs in script.items():
        if only and chapter not in only:
            continue
        wavs, seg_durations = [], {}
        if chapter in LEAD_IN:
            w = SEGDIR / ("%s__lead.wav" % chapter)
            make_silence(LEAD_IN[chapter], w)
            wavs.append(w)
            seg_durations["lead"] = probe_duration(w)
        for key, text in segs.items():
            base = "%s__%s" % (chapter, key)
            mp3, wav = SEGDIR / (base + ".mp3"), SEGDIR / (base + ".wav")
            digest = hashlib.sha256((VOICE + RATE + VOLUME + text).encode("utf-8")).hexdigest()
            if force or not mp3.exists() or manifest.get(base) != digest:
                print("[tts] %s" % base)
                synth(text, mp3)
                manifest[base] = digest
            pad_segment(mp3, wav)
            wavs.append(wav)
            seg_durations[key] = probe_duration(wav)
        if chapter in TAIL:
            w = SEGDIR / ("%s__endscreen.wav" % chapter)
            make_silence(TAIL[chapter], w)
            wavs.append(w)
            seg_durations["endscreen"] = probe_duration(w)
        out = AUDIO / (chapter + ".mp3")
        concat(wavs, out)
        total = probe_duration(out)
        timings[chapter] = {"segments": seg_durations, "total": total}
        print("[tts] %s -> %.1fs" % (chapter, total))

    manifest_path.write_text(json.dumps(manifest, indent=2))
    # keep script order in timings.json
    ordered = {c: timings[c] for c in script if c in timings}
    TIMINGS.write_text(json.dumps(ordered, indent=2))
    return ordered


if __name__ == "__main__":
    generate_all()
