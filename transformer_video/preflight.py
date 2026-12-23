"""
preflight.py
Synthesizes every narration beat (cached) and compares the REAL clip lengths
against the section budgets, before any video is rendered.

    python preflight.py landscape
    python preflight.py vertical

Exit code 0 = timing fits. Exit code 1 = at least one cumulative deadline
cannot be met (shorten that narration in narration.py), or synthesis failed.
It never changes the voice or skips narration: a synthesis error stops here.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import config  # noqa: E402

from video_config import make_speech_service  # noqa: E402
from narration import LANDSCAPE, PORTRAIT  # noqa: E402

# Non-narration time each section needs: opening transition plus an average of
# the clears and holds that sit between beats.
TRANSITION = 0.8
CLEAR = 0.5
END_PAD = 0.25


def clip_seconds(service, text):
    from pathlib import Path

    from manim_voiceover.modify_audio import get_duration

    data = service._wrap_generate_from_text(" ".join(text.split()))
    return get_duration(Path(service.cache_dir) / data["final_audio"])


def main(which):
    sections = LANDSCAPE if which == "landscape" else PORTRAIT
    config.media_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "media")
    service = make_speech_service()
    cursor = 0.0
    prev_deadline = 0.0
    ok = True
    print("%-5s %8s %9s %9s %8s  %s" % ("sec", "budget", "narration", "needs", "slack", "status"))
    for key, title, deadline, beats in sections:
        narr = 0.0
        for b in beats:
            narr += clip_seconds(service, b)
        needs = narr + TRANSITION + CLEAR * max(len(beats) - 1, 0) * 0.5
        start = max(cursor, prev_deadline)
        end = start + needs
        slack = deadline - end
        status = "ok"
        if slack < 0:
            status = "OVER by %.1fs (will borrow from later sections)" % -slack
        print("%-5s %8.1f %9.1f %9.1f %8.1f  %s" % (key, deadline - prev_deadline, narr, needs, slack, status))
        is_last = (key == sections[-1][0])
        if is_last:
            cursor = end
            if end > deadline - END_PAD + 0.05:
                ok = False
        else:
            cursor = max(end, deadline)
        prev_deadline = deadline
    final_deadline = sections[-1][2]
    print("")
    print("projected end of narration: %.1fs   target runtime: %.1fs" % (cursor, final_deadline))
    if not ok:
        print("PREFLIGHT FAILED: the narration is too long for the target runtime.")
        print("Shorten the longest sections in narration.py. Do not speed up the voice.")
        return 1
    print("PREFLIGHT OK")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("landscape", "vertical"):
        print("usage: python preflight.py landscape|vertical")
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
