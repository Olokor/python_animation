"""
Custom Edge TTS service for manim-voiceover.

NOTE: This file is only needed if you do not already have the
EdgeTTSService file from Episodes 1 and 2. If you do, delete this
file and keep your original so all episodes share one implementation.
The class name and constructor arguments below match the usual
manim-voiceover SpeechService pattern.

Behaviour:
- Uses the voice you pass in (default en-US-GuyNeural).
- Caches audio by hash of (text, voice, rate, volume).
- Raises EdgeTTSError on failure. There is NO silent fallback and
  NO fallback voice.
"""

import asyncio
import hashlib
import json
import threading
from pathlib import Path

import edge_tts
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService


class EdgeTTSError(RuntimeError):
    """Raised when speech synthesis fails."""


class EdgeTTSService(SpeechService):
    def __init__(self, voice="en-US-GuyNeural", rate="+5%",
                 volume="+0%", attempts=3, **kwargs):
        self.voice = voice
        self.rate = rate
        self.volume = volume
        self.attempts = attempts
        SpeechService.__init__(self, **kwargs)

    # ------------------------------------------------------------------
    def _run(self, coro):
        """Run a coroutine even if an event loop is already running."""
        try:
            asyncio.get_running_loop()
        except RuntimeError:
            return asyncio.run(coro)

        result = {}

        def worker():
            try:
                result["value"] = asyncio.run(coro)
            except Exception as exc:  # noqa: BLE001
                result["error"] = exc

        thread = threading.Thread(target=worker)
        thread.start()
        thread.join()
        if "error" in result:
            raise result["error"]
        return result.get("value")

    async def _save(self, text, out_path):
        communicate = edge_tts.Communicate(
            text, self.voice, rate=self.rate, volume=self.volume
        )
        await communicate.save(str(out_path))

    def _synthesize(self, text, out_path):
        last_error = None
        for attempt in range(1, self.attempts + 1):
            try:
                self._run(self._save(text, out_path))
                if Path(out_path).exists() and Path(out_path).stat().st_size > 0:
                    return
                last_error = "Edge TTS produced an empty audio file."
            except Exception as exc:  # noqa: BLE001
                last_error = repr(exc)
            print(f"[EdgeTTSService] attempt {attempt}/{self.attempts} "
                  f"failed: {last_error}")
        raise EdgeTTSError(
            f"Edge TTS failed for voice '{self.voice}' after "
            f"{self.attempts} attempts. Last error: {last_error}. "
            f"Check your internet connection and the edge-tts version. "
            f"Text was: {text[:80]!r}"
        )

    # ------------------------------------------------------------------
    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        if cache_dir is None:
            cache_dir = self.cache_dir

        input_text = remove_bookmarks(text)
        input_data = {
            "input_text": input_text,
            "service": "edge_tts",
            "voice": self.voice,
            "rate": self.rate,
            "volume": self.volume,
        }

        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached

        if path is None:
            digest = hashlib.sha256(
                json.dumps(input_data, sort_keys=True).encode("utf-8")
            ).hexdigest()
            audio_path = digest + ".mp3"
        else:
            audio_path = path

        self._synthesize(input_text, Path(cache_dir) / audio_path)

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
        }