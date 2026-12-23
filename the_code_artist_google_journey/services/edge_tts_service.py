"""Edge TTS speech service for manim-voiceover.

Voice: en-US-GuyNeural, rate +5%, volume +0%.

Rules this service enforces:
  * It only ever speaks with the configured Edge voice.
  * On failure it retries, then raises EdgeTTSError. It never substitutes
    another voice and never returns silence, so a silent render is impossible.
  * It streams Edge's word boundary events so <bookmark/> tags in the
    narration fire on the exact spoken word.

Compatible with manim-voiceover 0.4.x, where generate_from_text returns the
cache dictionary.
"""

from __future__ import annotations

import asyncio
import time
from pathlib import Path

from manim import logger
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService

import audio_config as A


class EdgeTTSError(RuntimeError):
    """Raised when Edge TTS cannot produce audio with the requested voice."""


def _word_boundaries(words: list[dict], clean_text: str) -> list[dict]:
    """Map Edge word events onto offsets inside the bookmark free text.

    manim-voiceover turns a bookmark's character position into a time by
    interpolating text_offset -> audio_offset, so offsets must index clean_text.
    """
    out, cursor = [], 0
    lowered = clean_text.lower()
    for w in words:
        token = w["text"]
        idx = lowered.find(token.lower(), cursor)
        if idx == -1:  # normalised numbers or punctuation: stay monotonic
            idx = cursor
        out.append(
            {
                "audio_offset": int(w["offset"]),  # 100 ns ticks, same as AUDIO_OFFSET_RESOLUTION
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
    def __init__(
        self,
        voice: str = A.VOICE,
        rate: str = A.RATE,
        volume: str = A.VOLUME,
        pitch: str = A.PITCH,
        retries: int = A.TTS_RETRIES,
        **kwargs,
    ):
        if voice != A.VOICE:
            raise EdgeTTSError(
                f"Voice {voice!r} requested, but this production is locked to {A.VOICE!r}."
            )
        kwargs.setdefault("cache_dir", str(A.VOICE_CACHE_DIR))
        super().__init__(**kwargs)
        self.voice, self.rate, self.volume, self.pitch = voice, rate, volume, pitch
        self.retries = max(1, retries)
        try:
            import edge_tts  # noqa: F401
        except ImportError as exc:
            raise EdgeTTSError("edge-tts is not installed. Run: pip install edge-tts") from exc

    # ── synthesis ────────────────────────────────────────────────────────
    async def _synthesize(self, text: str, out_file: Path) -> list[dict]:
        import edge_tts

        communicate = edge_tts.Communicate(
            text,
            self.voice,
            rate=self.rate,
            volume=self.volume,
            pitch=self.pitch,
            boundary="WordBoundary",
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
        if n_bytes < 1024:
            raise EdgeTTSError(f"Edge TTS returned no usable audio ({n_bytes} bytes).")
        return words

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        cache_dir = Path(cache_dir or self.cache_dir)
        cache_dir.mkdir(parents=True, exist_ok=True)

        clean_text = remove_bookmarks(text).strip()
        input_data = {
            "input_text": text,
            "service": "edge_tts",
            "config": {"voice": self.voice, "rate": self.rate, "volume": self.volume, "pitch": self.pitch},
        }
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached

        audio_name = str(path) if path is not None else self.get_audio_basename(input_data) + ".mp3"
        out = cache_dir / audio_name
        tmp = out.with_suffix(".part.mp3")

        last_error: Exception | None = None
        for attempt in range(1, self.retries + 1):
            try:
                words = asyncio.run(self._synthesize(clean_text, tmp))
                tmp.replace(out)
                if attempt > 1:
                    logger.info(f"Edge TTS succeeded on attempt {attempt}.")
                return {
                    "input_text": text,
                    "input_data": input_data,
                    "original_audio": audio_name,
                    "word_boundaries": _word_boundaries(words, clean_text),
                }
            except Exception as exc:  # network, 403, empty audio
                last_error = exc
                tmp.unlink(missing_ok=True)
                if attempt < self.retries:
                    wait = 2.0 * attempt
                    logger.warning(f"Edge TTS attempt {attempt}/{self.retries} failed: {exc}. Retrying in {wait:.0f}s.")
                    time.sleep(wait)

        raise EdgeTTSError(
            f"Edge TTS could not synthesize with voice {self.voice!r} (rate {self.rate}) after "
            f"{self.retries} attempts. Last error: {last_error}. Uncached narration needs internet "
            f"access. The voice will NOT be swapped and no silent video will be rendered. "
            f"Text: {clean_text[:80]}..."
        ) from last_error
