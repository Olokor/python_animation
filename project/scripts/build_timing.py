"""Generate narration.txt and scene_timing.json from the narration sources.

Estimates assume ~2.8 words/second for en-US-GuyNeural at +5% rate. The
sync script measures real durations and re-schedules; these are estimates.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)

from narration_a import NARRATION_A  # noqa: E402
from narration_b import NARRATION_B  # noqa: E402
from config import CHAPTERS  # noqa: E402

WPS = 2.8
LEAD_IN = 1.5
TAIL = 3.5
MAX_EXTRA_GAP = 1.6
MIN_GAP = 0.45

TITLES = {
    "ch01": "The AI Revolution",
    "ch02": "Understanding the CPU",
    "ch03": "Understanding the GPU",
    "ch04": "CPU vs GPU: The Mathematical Proof",
    "ch05": "How AI Uses GPUs",
    "ch06": "The NVIDIA Story",
    "ch07": "NVIDIA's Business Explosion",
    "ch08": "The Next Generation: Blackwell and Vera Rubin",
    "ch09": "The Challenges and the Future",
    "ch10": "The Big Picture",
}


def mmss(t):
    return "%02d:%05.2f" % (int(t // 60), t % 60)


def main():
    data = {}
    data.update(NARRATION_A)
    data.update(NARRATION_B)
    scenes = []
    txt = []
    total_words = 0
    for n, (key, cls, fname, start, end) in enumerate(CHAPTERS, 1):
        sents = data[key]
        dur = end - start
        lens = [len(s.split()) / WPS + 0.2 for s in sents]
        avail = dur - LEAD_IN - TAIL
        slack = avail - sum(lens) - MIN_GAP * (len(sents) - 1)
        extra = 0.0
        if slack > 0 and len(sents) > 1:
            extra = min(MAX_EXTRA_GAP, slack / (len(sents) - 1))
        if slack < 0:
            print("WARNING %s: narration may overrun by %.1fs" % (key, -slack))
        t = LEAD_IN
        cues = []
        for i, (s, ln) in enumerate(zip(sents, lens)):
            cues.append({
                "index": i,
                "text": s,
                "rel_start": round(t, 2),
                "rel_end": round(t + ln, 2),
                "start": round(start + t, 2),
                "end": round(start + t + ln, 2),
            })
            t += ln + MIN_GAP + extra
        words = sum(len(s.split()) for s in sents)
        total_words += words
        scenes.append({
            "scene_number": n,
            "key": key,
            "class": cls,
            "file": "scenes/%s.py" % fname,
            "title": TITLES[key],
            "start": start,
            "end": end,
            "duration": dur,
            "word_count": words,
            "cues": cues,
        })
        txt.append("SCENE %d - %s" % (n, TITLES[key]))
        txt.append("Start %s | End %s | Duration %ds | Words %d" % (
            mmss(start), mmss(end), dur, words))
        txt.append("-" * 60)
        for c in cues:
            txt.append("[%s] %s" % (mmss(c["start"]), c["text"]))
        txt.append("")
    out = {
        "title": "Why AI Needs GPUs",
        "voice": "en-US-GuyNeural",
        "rate": "+5%",
        "volume": "+0%",
        "fps": 30,
        "resolution": [1920, 1080],
        "total_duration": CHAPTERS[-1][4],
        "total_words": total_words,
        "estimate_words_per_second": WPS,
        "scenes": scenes,
    }
    with open(os.path.join(HERE, "scene_timing.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    with open(os.path.join(HERE, "narration.txt"), "w") as fh:
        fh.write("WHY AI NEEDS GPUs - NARRATION SCRIPT\n")
        fh.write("Voice: en-US-GuyNeural | Rate: +5% | Volume: +0%\n")
        fh.write("Total words: %d | Total duration: %s\n\n" % (
            total_words, mmss(CHAPTERS[-1][4])))
        fh.write("\n".join(txt))
    print("scenes", len(scenes), "words", total_words)


if __name__ == "__main__":
    main()
