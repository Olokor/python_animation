"""Edge TTS speech service for manim-voiceover.

Voice: en-US-GuyNeural (American male).
No silent fallback: synthesis failures raise a clear error.
"""

import asyncio,time
from pathlib import Path

from manim_voiceover.services.base import SpeechService

VOICE = "en-US-GuyNeural"


class EdgeTTSService(SpeechService):
    def __init__(
        self,
        voice=VOICE,
        rate="+5%",
        volume="+0%",
        **kwargs,
    ):
        self.voice = voice
        self.rate = rate
        self.volume = volume
        super().__init__(**kwargs)

    def generate_from_text(
        self,
        text,
        cache_dir=None,
        path=None,
        **kwargs,
    ):
        if cache_dir is None:
            cache_dir = self.cache_dir

        Path(cache_dir).mkdir(parents=True, exist_ok=True)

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
            path
            if path is not None
            else self.get_audio_basename(input_data) + ".mp3"
        )

        out = str(Path(cache_dir) / audio_path)

        try:
            import edge_tts

            async def synthesize():
                communicate = edge_tts.Communicate(
                    text,
                    self.voice,
                    rate=self.rate,
                    volume=self.volume,
                )
                await communicate.save(out)

            # asyncio.run(synthesize())
            last_error = None
            for attempt in range(5):
                try:
                    Path(out).unlink(missing_ok=True)
                    asyncio.run(synthesize())
                    if Path(out).is_file() and Path(out).stat().st_size > 0:
                        last_error = None
                        break
                    last_error = RuntimeError("Edge TTS produced an empty file.")
                except Exception as retry_exc:
                    last_error = retry_exc
                time.sleep(2 * (attempt + 1))
            if last_error is not None:
                raise last_error

            if not Path(out).is_file() or Path(out).stat().st_size == 0:
                raise RuntimeError(
                    "Edge TTS returned without producing a valid audio file."
                )

        except Exception as exc:
            raise RuntimeError(
                f"Edge TTS failed for voice '{self.voice}' ({exc}). "
                "Internet access is required for uncached synthesis. "
                "Fix the connection and re-render. The voice will NOT "
                "be silently changed. A documented alternative is Azure "
                "TTS configured with the same voice name; see the README."
            ) from exc

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
        }
