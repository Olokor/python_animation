"""
Edge TTS speech service for manim-voiceover.

NOTE: this file was written because no existing edge_tts_service.py was found
in the project. If your Episode 1-3 project already has an EdgeTTSService,
keep yours and delete this file. The video script only relies on:

    EdgeTTSService(voice=..., rate=..., volume=...)

Behaviour: if synthesis fails, an exception is raised. There is no silent
fallback to another voice.
"""

import asyncio
import threading
from pathlib import Path

from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import (
    SpeechService,
    initialize_speech_service,
    path_to_string,
)

try:
    import edge_tts
except ImportError as exc:  # pragma: no cover
    raise ImportError("edge-tts is missing. Run: pip install edge-tts") from exc


def _run_coroutine(coro):
    """Run a coroutine even if an event loop is already running."""
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro)

    result = {}

    def worker():
        try:
            result["value"] = asyncio.run(coro)
        except BaseException as exc:  # noqa: BLE001
            result["error"] = exc

    t = threading.Thread(target=worker)
    t.start()
    t.join()
    if "error" in result:
        raise result["error"]
    return result.get("value")


class EdgeTTSService(SpeechService):
    """SpeechService backed by Microsoft Edge neural voices (edge-tts)."""

    def __init__(
        self,
        voice="en-US-GuyNeural",
        rate="+5%",
        volume="+0%",
        **kwargs,
    ):
        initialize_speech_service(self, kwargs)
        self.voice = voice
        self.rate = rate
        self.volume = volume

    async def _synthesize(self, text, out_path):
        communicate = edge_tts.Communicate(
            text,
            voice=self.voice,
            rate=self.rate,
            volume=self.volume,
        )
        await communicate.save(out_path)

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
            audio_path = self.get_audio_basename(input_data) + ".mp3"
        else:
            audio_path = path_to_string(path)

        full_path = Path(cache_dir) / audio_path
        try:
            _run_coroutine(self._synthesize(input_text, str(full_path)))
        except Exception as exc:
            raise RuntimeError(
                "Edge TTS synthesis failed for voice "
                + self.voice
                + ". Check your internet connection. Text: "
                + input_text[:60]
            ) from exc

        if not full_path.exists() or full_path.stat().st_size == 0:
            raise RuntimeError("Edge TTS produced no audio for: " + input_text[:60])

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
        }


class StructureTestService(SpeechService):
    """
    TEST ONLY. Produces silent audio so scene structure can be checked
    without network access. It is enabled only when the environment variable
    DP_STRUCTURE_TEST=1 is set. Never use it for a real render.
    """

    def __init__(self, seconds_per_word=0.38, **kwargs):
        initialize_speech_service(self, kwargs)
        self.seconds_per_word = seconds_per_word

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        import wave

        if cache_dir is None:
            cache_dir = self.cache_dir
        input_text = remove_bookmarks(text)
        input_data = {"input_text": input_text, "service": "structure_test_silent"}
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached

        audio_path = (
            self.get_audio_basename(input_data) + ".wav"
            if path is None
            else path_to_string(path)
        )
        n_words = max(1, len(input_text.split()))
        rate = 22050
        frames = int(n_words * self.seconds_per_word * rate)
        with wave.open(str(Path(cache_dir) / audio_path), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            w.writeframes(b"\x00\x00" * frames)

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
        }
