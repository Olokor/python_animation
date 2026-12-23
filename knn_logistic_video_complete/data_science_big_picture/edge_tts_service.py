import asyncio
from pathlib import Path

from manim_voiceover.services.base import SpeechService

VOICE = "en-US-GuyNeural"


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
        out = str(Path(cache_dir) / audio_path)
        Path(cache_dir).mkdir(parents=True, exist_ok=True)

        try:
            import edge_tts

            # Edge TTS uses asyncio. If this is called inside an already-running
            # event loop, fail explicitly rather than silently changing engines.
            asyncio.run(
                edge_tts.Communicate(
                    text,
                    self.voice,
                    rate=self.rate,
                    volume=self.volume,
                ).save(out)
            )
        except Exception as exc:
            raise RuntimeError(
                "Edge TTS failed for voice '%s' (%s). It needs internet access. "
                "Fix the connection and re-render; the voice is NOT being swapped. "
                "Documented alternative: Azure TTS with the same voice name (see README)."
                % (self.voice, exc)
            ) from exc

        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
        }
