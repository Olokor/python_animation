"""
Edge TTS service for Manim Voiceover.

NOTE: This is a compatible stand-in. If you have the exact Episode 1
edge_tts_service.py, overwrite this file with it. The video file only
needs a class named EdgeTTSService that accepts voice, rate and volume.
"""
import asyncio
import time
from pathlib import Path

import edge_tts
from manim_voiceover.services.base import SpeechService


class EdgeTTSService(SpeechService):
    def __init__(
        self,
        voice="en-US-GuyNeural",
        rate="+5%",
        volume="+0%",
        retries=3,
        retry_delay=2.0,
        **kwargs,
    ):
        SpeechService.__init__(self, **kwargs)
        self.voice = voice
        self.rate = rate
        self.volume = volume
        self.retries = retries
        self.retry_delay = retry_delay

    async def _synth(self, text, out_path):
        comm = edge_tts.Communicate(
            text, self.voice, rate=self.rate, volume=self.volume
        )
        await comm.save(out_path)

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

        if path is None:
            audio_path = self.get_audio_basename(input_data) + ".mp3"
        else:
            audio_path = path

        out = Path(cache_dir) / audio_path
        out.parent.mkdir(parents=True, exist_ok=True)

        last_error = None
        for attempt in range(1, self.retries + 1):
            try:
                asyncio.run(self._synth(text, str(out)))
                if out.exists() and out.stat().st_size > 0:
                    last_error = None
                    break
                raise RuntimeError("Edge TTS returned an empty audio file")
            except Exception as exc:  # retry on any network or service error
                last_error = exc
                time.sleep(self.retry_delay * attempt)

        if last_error is not None:
            # Fail loudly. Never render silently without narration.
            raise RuntimeError(
                "Edge TTS failed after %d attempts: %s" % (self.retries, last_error)
            ) from last_error

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
        }
