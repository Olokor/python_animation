"""
dev_timing_stub.py
FOR DEVELOPMENT TIMING TESTS ONLY.

A silent speech service whose clip length follows a typical speaking rate
(about 2.7 words per second plus short pauses at punctuation). It lets you
check animation layout and section timing without network access.

It is only used when the environment variable TV_STUB_AUDIO=1 is set, and it
prints a loud warning when it is. It writes to its own cache folder so it can
never pollute the real voice-over cache. Final renders must NOT use it.
"""
import wave
from pathlib import Path

from manim import config
from manim_voiceover._typing import VoiceoverData
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import PathLike, SpeechService, initialize_speech_service

WORDS_PER_SECOND = 2.7
PUNCT_PAUSE = {",": 0.18, ".": 0.35, "?": 0.35, ":": 0.2, ";": 0.2}


def estimate_seconds(text: str) -> float:
    words = len(text.split())
    pauses = sum(PUNCT_PAUSE.get(ch, 0.0) for ch in text)
    return words / WORDS_PER_SECOND + pauses + 0.15


class StubSpeechService(SpeechService):
    def __init__(self, **kwargs: object) -> None:
        kwargs.setdefault("cache_dir", str(Path(config.media_dir) / "voiceovers_STUB_SILENT"))
        initialize_speech_service(self, kwargs)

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
        input_data = {"input_text": input_text, "service": "stub_silent"}
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            return cached

        audio_path = self.get_audio_basename(input_data) + ".wav"
        seconds = estimate_seconds(input_text)
        rate = 22050
        frames = int(seconds * rate)
        with wave.open(str(Path(cache_dir) / audio_path), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(rate)
            wf.writeframes(b"\x00\x00" * frames)

        return {"input_text": text, "input_data": input_data, "original_audio": audio_path}
