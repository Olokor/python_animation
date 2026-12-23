"""
edge_tts_service.py
EdgeTTSService for manim-voiceover.

Voice: en-US-GuyNeural, rate +5%, volume +0%, 3 attempts, cached.
If synthesis fails after all attempts an EdgeTTSError is raised. The service
never switches to another voice and never produces silent audio.

If you already have your own EdgeTTSService, drop it in place of this file; the
rest of the project only needs the constructor arguments used in
video_config.make_speech_service().
"""
import asyncio
import threading
import time
from pathlib import Path

from manim import logger
from manim_voiceover._typing import VoiceoverData
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import PathLike, SpeechService, initialize_speech_service, path_to_string


class EdgeTTSError(RuntimeError):
    """Raised when Edge TTS synthesis fails after every retry."""


class EdgeTTSService(SpeechService):
    def __init__(
        self,
        voice: str = "en-US-GuyNeural",
        rate: str = "+5%",
        volume: str = "+0%",
        retries: int = 3,
        retry_delay: float = 6.0,
        min_gap: float = 1.5,
        **kwargs: object,
    ) -> None:
        initialize_speech_service(self, kwargs)
        self.voice = voice
        self.rate = rate
        self.volume = volume
        self.retries = int(retries)
        self.retry_delay = float(retry_delay)
        self.min_gap = float(min_gap)
        self._last_call = 0.0

    # ------------------------------------------------------------------
    def _synthesize_bytes(self, text: str) -> bytes:
        import edge_tts

        async def _run() -> bytes:
            communicate = edge_tts.Communicate(text, self.voice, rate=self.rate, volume=self.volume)
            chunks = []
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    chunks.append(chunk["data"])
            data = b"".join(chunks)
            if len(data) < 1000:
                raise EdgeTTSError("Edge TTS returned no usable audio for: %r" % text[:80])
            return data

        # asyncio.run() fails inside a running loop (e.g. notebooks); use a thread then.
        try:
            asyncio.get_running_loop()
            running = True
        except RuntimeError:
            running = False

        if not running:
            return asyncio.run(_run())

        box = {}

        def worker():
            try:
                box["data"] = asyncio.run(_run())
            except BaseException as exc:  # noqa: BLE001
                box["error"] = exc

        th = threading.Thread(target=worker)
        th.start()
        th.join()
        if "error" in box:
            raise box["error"]
        return box["data"]

    # ------------------------------------------------------------------
    def generate_from_text(
        self,
        text: str,
        cache_dir: PathLike | None = None,
        path: PathLike | None = None,
        **kwargs: object,
    ) -> VoiceoverData:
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

        audio_path = (self.get_audio_basename(input_data) + ".mp3") if path is None else path_to_string(path)
        out_file = Path(cache_dir) / audio_path

        last_error = None
        for attempt in range(1, self.retries + 1):
            try:
                # pace requests: the free Edge endpoint throttles rapid bursts
                wait = self.min_gap - (time.time() - self._last_call)
                if wait > 0:
                    time.sleep(wait)
                self._last_call = time.time()
                data = self._synthesize_bytes(input_text)
                out_file.write_bytes(data)
                last_error = None
                break
            except Exception as exc:  # noqa: BLE001
                last_error = exc
                logger.warning("Edge TTS attempt %d/%d failed: %s", attempt, self.retries, exc)
                if attempt < self.retries:
                    time.sleep(self.retry_delay * attempt)

        if last_error is not None:
            raise EdgeTTSError(
                "Edge TTS synthesis failed after %d attempts (voice=%s). Last error: %s: %s. Text: %r"
                % (self.retries, self.voice, type(last_error).__name__, last_error, input_text[:100])
            ) from last_error

        return {
            "input_text": text,
            "input_data": input_data,
               "original_audio": audio_path,
        }