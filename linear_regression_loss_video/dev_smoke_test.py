"""Logic smoke test that runs WITHOUT Manim, edge-tts or internet.

It replaces `manim` and `manim_voiceover` with permissive stubs and executes
every scene method, so typos, undefined names, bad indexing, broken f-strings
and wrong narration/step wiring are caught. It does NOT render anything and
cannot prove that real Manim layouts look right - use a real preview render
for that (see README).

    python dev_smoke_test.py
"""
import contextlib
import sys
import types


class Any:
    """Absorbs any attribute access, call, or arithmetic."""

    def __init__(self, *a, **k):
        pass

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return Any()

    def __call__(self, *a, **k):
        return Any()

    def __getitem__(self, i):
        return Any()

    def __iter__(self):
        return iter([Any(), Any(), Any()])

    def __len__(self):
        return 3

    def __bool__(self):
        return True

    def __float__(self):
        return 1.0

    def __gt__(self, o):
        return True

    def __lt__(self, o):
        return False

    def __ge__(self, o):
        return True

    def __le__(self, o):
        return False

    def __neg__(self):
        return Any()

    def __abs__(self):
        return Any()


for _op in ("add", "sub", "mul", "truediv", "matmul", "pow"):
    setattr(Any, f"__{_op}__", lambda self, o: Any())
    setattr(Any, f"__r{_op}__", lambda self, o: Any())

manim_stub = types.ModuleType("manim")
manim_stub.__getattr__ = lambda name: Any() if not name.startswith("__") else (_ for _ in ()).throw(AttributeError(name))
manim_stub.config = types.SimpleNamespace()
sys.modules["manim"] = manim_stub


class VoiceoverScene:
    plays = 0
    voiceovers = 0

    def __init__(self):
        self.mobjects = []

    def set_speech_service(self, s):
        pass

    @contextlib.contextmanager
    def voiceover(self, text):
        assert isinstance(text, str) and len(text.split()) >= 3, text
        VoiceoverScene.voiceovers += 1
        yield types.SimpleNamespace(duration=6.0)

    def play(self, *anims, run_time=1.0):
        assert run_time > 0
        VoiceoverScene.plays += 1

    def wait(self, t=1.0):
        pass

    def clear(self):
        pass


vo_stub = types.ModuleType("manim_voiceover")
vo_stub.VoiceoverScene = VoiceoverScene
sys.modules["manim_voiceover"] = vo_stub

svc_stub = types.ModuleType("manim_voiceover.services.base")
svc_stub.SpeechService = object
sys.modules["manim_voiceover.services"] = types.ModuleType("manim_voiceover.services")
sys.modules["manim_voiceover.services.base"] = svc_stub

import main  # noqa: E402

main.EdgeTTSService = lambda: None
scene = main.LinearRegressionLossVideo()
scene.construct()
print("smoke test OK: %d voice-over blocks, %d play() calls" % (
    VoiceoverScene.voiceovers, VoiceoverScene.plays))
