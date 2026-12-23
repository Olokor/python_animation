"""Edge TTS speech service for Manim Voiceover.

Voice is fixed to en-US-GuyNeural. It is never swapped: if Edge TTS cannot
be reached, rendering stops with a clear error instead of going silent or
using another voice.
"""
import asyncio
import threading
import time
from pathlib import Path

from manim_voiceover.services.base import SpeechService

VOICE = "en-US-GuyNeural"


def _run_coro(coro_factory):
    """Run an async call from sync code.

    Normal case: asyncio.run(). If an event loop is already running in this
    thread (Jupyter, some IDEs), run the coroutine in a worker thread so the
    call still completes and the voice is unchanged.
    """
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro_factory())

    box = {}

    def runner():
        try:
            box["result"] = asyncio.run(coro_factory())
        except BaseException as exc:  # noqa: BLE001
            box["error"] = exc

    worker = threading.Thread(target=runner)
    worker.start()
    worker.join()
    if "error" in box:
        raise box["error"]
    return box.get("result")


class EdgeTTSService(SpeechService):
    def __init__(self, voice=VOICE, rate="+5%", volume="+0%", **kwargs):
        self.voice, self.rate, self.volume = voice, rate, volume
        SpeechService.__init__(self, **kwargs)

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        if cache_dir is None:
            cache_dir = self.cache_dir

        input_data = {
            "input_text": text,
            "service": "edge_tts",
            "voice": self.voice,
            "rate": self.rate,
            "volume": self.volume,
        }

        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached

        audio_path = (
            path if path is not None
            else self.get_audio_basename(input_data) + ".mp3"
        )
        Path(cache_dir).mkdir(parents=True, exist_ok=True)
        out = str(Path(cache_dir) / audio_path)

        last_exc = None
        for attempt in range(3):  # transient network hiccups: same voice, retry
            try:
                import edge_tts

                _run_coro(
                    lambda: edge_tts.Communicate(
                        text,
                        self.voice,
                        rate=self.rate,
                        volume=self.volume,
                    ).save(out)
                )
                if not Path(out).exists() or Path(out).stat().st_size == 0:
                    raise RuntimeError("Edge TTS produced an empty audio file")
                last_exc = None
                break
            except Exception as exc:  # noqa: BLE001
                last_exc = exc
                time.sleep(1.5 * (attempt + 1))

        if last_exc is not None:
            raise RuntimeError(
                "Edge TTS failed for voice '%s' (%s). "
                "It needs internet access. Fix the connection "
                "and re-render; the voice is NOT being swapped. "
                "Documented alternative: Azure TTS with the same "
                "voice name (see README)." % (self.voice, last_exc)
            )

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
        }
