"""
say.py - free offline voices (Kokoro v1.0, Apache-2.0). Works when Edge TTS is blocked or offline.
    from say import say
    a = say("This is a barrel of oil.", voice="am_michael", speed=1.0)   # float array, 44.1 kHz, trimmed
Setup (about 120 MB, once):
    pip install --break-system-packages -q kokoro-onnx
    mkdir -p ~/voice && cd ~/voice
    B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
    curl -sSLO $B/kokoro-v1.0.int8.onnx; curl -sSLO $B/voices-v1.0.bin
Good casts: narrator am_michael | bm_george | af_heart; characters am_puck, am_fenrir, am_onyx, bf_emma, af_bella, bm_fable.
"""
import os
import numpy as np
from motion import trim, SR
DIR = os.environ.get('VOICE_DIR', os.path.expanduser('~/voice')); _K = None
def say(text, voice='am_michael', speed=1.0, pitch=1.0, lang=None):
    """pitch 1.15 = smaller/cuter character, 0.88 = bigger. Length stays the same as speed asks for."""
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(f'{DIR}/kokoro-v1.0.int8.onnx', f'{DIR}/voices-v1.0.bin')
    a, sr = _K.create(text, voice=voice, speed=speed / pitch, lang=lang or ('en-gb' if voice[0] == 'b' else 'en-us'))
    a = np.asarray(a, np.float32).ravel(); r = sr * pitch
    return trim(np.interp(np.arange(0, len(a) / r, 1 / SR), np.arange(len(a)) / r, a).astype(np.float32))
