"""rscene.py - scene base that also records sound cues (extra code on top of core.CAScene).

    BED = "warm"            background bed for the scene (see sfx.py)
    self.cue("pop")         play the effect fx_pop at this moment (written to cues/<kind>/<Scene>.json)
    self.cue("ding", 0.3)   same, 0.3 s later

mix.py reads those json files after the scenes are rendered and builds the sound.
"""
import json

from core import *  # noqa: F401,F403
from chars import *  # noqa: F401,F403
from parts import chip, wordmark, panel  # noqa: F401


class RS(CAScene):
    BED = None
    BED_GAIN = 1.0

    def setup(self):
        super().setup()
        self._cues = []

    def say(self, key, pad=0.2):
        """Same as CAScene.say. Dev switch: CA_STOPAT=<key> stops when the NEXT line starts,
        so a still shows the finished picture of line <key> (used by check_stills.sh)."""
        import os
        stop = os.environ.get("CA_STOPAT")
        if stop and getattr(self, "_prev_key", None) == stop:
            from manim.utils.exceptions import EndSceneEarlyException
            raise EndSceneEarlyException()
        self._prev_key = key
        return super().say(key, pad)

    def cue(self, name, dt=0.0):
        self._cues.append([round(self.now() + dt, 3), name])

    def tear_down(self):
        super().tear_down()
        d = ROOT / "cues" / FORMAT
        d.mkdir(parents=True, exist_ok=True)
        data = {"bed": self.BED, "gain": self.BED_GAIN, "dur": round(self.now(), 3), "cues": self._cues}
        (d / (type(self).__name__ + ".json")).write_text(json.dumps(data), encoding="ascii")
