"""Speech services for manim-voiceover.

EdgeTTSService   The production voice: Microsoft Edge TTS, en-US-GuyNeural.
                 Caches every clip, returns word timings so bookmarks work,
                 and raises loudly on failure. It never switches voices.

PreviewTimingService
                 Opt-in silent stand-in for drafting layouts offline
                 (MONEY_TTS=preview). It writes silent clips whose length
                 matches a natural speaking pace. It is never used unless you
                 ask for it, so it is not a fallback.
"""

from __future__ import annotations

import asyncio
import os
import re
import threading
import wave
from pathlib import Path

from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService

VOICE = "en-US-GuyNeural"
TICKS_PER_SECOND = 10_000_000  # Edge TTS and manim-voiceover both use 100 ns ticks


class EdgeTTSError(RuntimeError):
    """Raised when Edge TTS cannot produce audio for the requested voice."""


def _run_coroutine(coro):
    """Run an async coroutine from synchronous Manim code, even inside a running loop."""
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro)

    result: dict = {}

    def worker():
        try:
            result["value"] = asyncio.run(coro)
        except BaseException as exc:  # re-raised in the calling thread
            result["error"] = exc

    t = threading.Thread(target=worker)
    t.start()
    t.join()
    if "error" in result:
        raise result["error"]
    return result["value"]


def _align_words(clean_text: str, words: list[dict]) -> list[dict]:
    """Attach character offsets (into the bookmark-free text) to each spoken word.

    manim-voiceover maps bookmark positions to audio time by interpolating
    text_offset -> audio_offset, so the offsets must point into clean_text.
    """
    out, cursor = [], 0
    lowered = clean_text.lower()
    for w in words:
        token = w["text"]
        idx = lowered.find(token.lower(), cursor)
        if idx == -1:  # punctuation or normalised numbers: keep monotonic order
            idx = cursor
        out.append(
            {
                "audio_offset": int(w["offset"]),
                "duration_milliseconds": int(w["duration"] / 10_000),
                "text_offset": idx,
                "word_length": len(token),
                "text": token,
                "boundary_type": "Word",
            }
        )
        cursor = idx + len(token)
    return out


class EdgeTTSService(SpeechService):
    def __init__(self, voice: str = VOICE, rate: str = "+5%", volume: str = "+0%",
                 pitch: str = "+0Hz", retries: int = 3, **kwargs):
        super().__init__(**kwargs)
        self.voice = voice
        self.rate = rate
        self.volume = volume
        self.pitch = pitch
        self.retries = retries
        try:
            import edge_tts  # noqa: F401
        except ImportError as exc:
            raise EdgeTTSError("edge-tts is not installed. Run: pip install edge-tts") from exc

    # -- synthesis ----------------------------------------------------------
    async def _synthesize(self, text: str, out_file: Path) -> list[dict]:
        import edge_tts

        communicate = edge_tts.Communicate(
            text, self.voice, rate=self.rate, volume=self.volume,
            pitch=self.pitch, boundary="WordBoundary",
        )
        words: list[dict] = []
        n_bytes = 0
        with open(out_file, "wb") as fh:
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    fh.write(chunk["data"])
                    n_bytes += len(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    words.append(chunk)
        if n_bytes == 0:
            raise EdgeTTSError(f"Edge TTS returned no audio for voice {self.voice!r}.")
        return words

    def generate_from_text(self, text: str, cache_dir=None, path=None, **kwargs) -> dict:
        cache_dir = Path(cache_dir or self.cache_dir)
        cache_dir.mkdir(parents=True, exist_ok=True)

        input_data = {
            "input_text": text,
            "service": "edge_tts",
            "config": {"voice": self.voice, "rate": self.rate,
                       "volume": self.volume, "pitch": self.pitch},
        }
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached

        audio_name = path or (self.get_audio_basename(input_data) + ".mp3")
        audio_file = cache_dir / audio_name
        clean = remove_bookmarks(text).strip()

        last_error: Exception | None = None
        for attempt in range(1, self.retries + 1):
            try:
                words = _run_coroutine(self._synthesize(clean, audio_file))
                break
            except Exception as exc:  # network hiccups: retry the SAME voice only
                last_error = exc
                audio_file.unlink(missing_ok=True)
        else:
            raise EdgeTTSError(
                f"Edge TTS failed after {self.retries} attempts with voice {self.voice!r}. "
                f"Check your internet connection. Last error: {last_error}"
            ) from last_error

        result = {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_name,
        }
        boundaries = _align_words(clean, words)
        if len(boundaries) >= 2:
            result["word_boundaries"] = boundaries
        return result


class PreviewTimingService(SpeechService):
    """Silent clips paced at ~155 words per minute, for offline layout previews."""

    WPS = 155 / 60

    def generate_from_text(self, text: str, cache_dir=None, path=None, **kwargs) -> dict:
        cache_dir = Path(cache_dir or self.cache_dir)
        cache_dir.mkdir(parents=True, exist_ok=True)
        input_data = {"input_text": text, "service": "preview_timing"}
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached

        clean = remove_bookmarks(text).strip()
        tokens = list(re.finditer(r"\S+", clean))
        pauses = len(re.findall(r"[.?!]", clean)) * 0.25 + len(re.findall(r"[,;:]", clean)) * 0.1
        duration = max(0.6, len(tokens) / self.WPS + pauses)

        audio_name = path or (self.get_audio_basename(input_data) + ".wav")
        rate = 22050
        with wave.open(str(cache_dir / audio_name), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(rate)
            wf.writeframes(b"\x00\x00" * int(duration * rate))

        boundaries = [
            {"audio_offset": int(m.start() / max(len(clean), 1) * duration * TICKS_PER_SECOND),
             "text_offset": m.start(), "word_length": len(m.group()),
             "text": m.group(), "boundary_type": "Word"}
            for m in tokens
        ]
        result = {"input_text": text, "input_data": input_data, "original_audio": audio_name}
        if len(boundaries) >= 2:
            result["word_boundaries"] = boundaries
        return result


def make_speech_service(cache_dir=None) -> SpeechService:
    """Edge TTS by default. Set MONEY_TTS=preview for silent offline drafts.

    Each chapter gets its own cache folder so chapters can render in parallel
    without two processes writing the same cache.json.
    """
    if os.environ.get("MONEY_TTS", "edge").lower() == "preview":
        return PreviewTimingService(cache_dir=cache_dir)
    return EdgeTTSService(cache_dir=cache_dir)
