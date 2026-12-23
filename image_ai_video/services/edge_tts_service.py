"""
EdgeTTSService for manim-voiceover.

Voice is locked to whatever the scene passes in (this project uses
en-US-GuyNeural, rate +5%, volume +0%). There is deliberately no fallback
to any other TTS engine: if Edge TTS fails five times in a row, rendering
stops with a clear error instead of producing a video with the wrong voice.

If you already have your own edge_tts_service.py, drop it in place of this
file. The scenes only rely on the constructor signature:
    EdgeTTSService(voice=..., rate=..., volume=...)
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import time
from pathlib import Path

from manim import logger
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService, initialize_speech_service, path_to_string

try:
    import edge_tts
except ImportError as exc:  # explicit, no silent fallback
    raise ImportError(
        "edge-tts is not installed. Run: pip install edge-tts"
    ) from exc


class EdgeTTSError(RuntimeError):
    """Raised when Edge TTS cannot synthesize a clip after all retries."""


class EdgeTTSService(SpeechService):
    MAX_ATTEMPTS = 5
    BASE_BACKOFF_SECONDS = 2.0

    def __init__(
        self,
        voice: str = "en-US-GuyNeural",
        rate: str = "+0%",
        volume: str = "+0%",
        pitch: str = "+0Hz",
        **kwargs: object,
    ) -> None:
        initialize_speech_service(self, kwargs)
        self.voice = voice
        self.rate = rate
        self.volume = volume
        self.pitch = pitch

    # ------------------------------------------------------------------ #
    # Cache helpers
    # ------------------------------------------------------------------ #
    def _input_data(self, text: str) -> dict:
        return {
            "input_text": text,
            "service": "edge_tts",
            "config": {
                "voice": self.voice,
                "rate": self.rate,
                "volume": self.volume,
                "pitch": self.pitch,
            },
        }

    @staticmethod
    def _basename(input_data: dict) -> str:
        digest = hashlib.sha256(
            json.dumps(input_data, sort_keys=True).encode("utf-8")
        ).hexdigest()[:24]
        return f"edge_{digest}"

    # ------------------------------------------------------------------ #
    # Synthesis
    # ------------------------------------------------------------------ #
    async def _synthesize(self, text: str, out_path: Path) -> None:
        communicate = edge_tts.Communicate(
            text,
            voice=self.voice,
            rate=self.rate,
            volume=self.volume,
            pitch=self.pitch,
        )
        await communicate.save(str(out_path))

    def _synthesize_with_retry(self, text: str, out_path: Path) -> None:
        last_error: Exception | None = None
        for attempt in range(1, self.MAX_ATTEMPTS + 1):
            tmp_path = out_path.with_suffix(".part.mp3")
            try:
                asyncio.run(self._synthesize(text, tmp_path))
                if not tmp_path.exists() or tmp_path.stat().st_size < 1024:
                    raise EdgeTTSError(
                        f"Edge TTS returned an empty or truncated file ({tmp_path})."
                    )
                tmp_path.replace(out_path)
                if attempt > 1:
                    logger.info(f"Edge TTS succeeded on attempt {attempt}.")
                return
            except Exception as exc:  # network, 403, empty audio, etc.
                last_error = exc
                tmp_path.unlink(missing_ok=True)
                logger.warning(
                    f"Edge TTS attempt {attempt}/{self.MAX_ATTEMPTS} failed "
                    f"({type(exc).__name__}: {exc})"
                )
                if attempt < self.MAX_ATTEMPTS:
                    time.sleep(self.BASE_BACKOFF_SECONDS * attempt)

        preview = text if len(text) < 90 else text[:87] + "..."
        raise EdgeTTSError(
            f"Edge TTS failed after {self.MAX_ATTEMPTS} attempts.\n"
            f"  voice : {self.voice} (rate {self.rate}, volume {self.volume})\n"
            f"  text  : {preview}\n"
            f"  error : {type(last_error).__name__}: {last_error}\n"
            "Check your internet connection or update edge-tts "
            "(pip install -U edge-tts). No fallback voice is used."
        ) from last_error

    # ------------------------------------------------------------------ #
    # manim-voiceover entry point
    # ------------------------------------------------------------------ #
    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        if cache_dir is None:
            cache_dir = self.cache_dir
        cache_dir = Path(cache_dir)
        cache_dir.mkdir(parents=True, exist_ok=True)

        input_text = remove_bookmarks(text)
        input_data = self._input_data(input_text)

        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None and (cache_dir / cached["original_audio"]).exists():
            return cached

        audio_name = (
            path_to_string(path) if path is not None else self._basename(input_data) + ".mp3"
        )
        out_path = cache_dir / audio_name

        if not (out_path.exists() and out_path.stat().st_size >= 1024):
            self._synthesize_with_retry(input_text, out_path)

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_name,
        }
