#!/usr/bin/env python3
"""Stitch the rendered scenes into one silent master and build timeline.json.

Run after render_all.sh. Produces:
  output/MindScope_E01_silent.mp4   1920x1080 30 fps, no audio
  output/timeline.json              absolute start time of every narration line + sound cue
  output/audio/bed.flac             procedural music + SFX bed, same length as the video
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import audio_bed  # noqa: E402

EPISODES = {}
SCENES = [
    ("scene01_information_world", "Scene01_InformationWorld"),
    ("scene02_post_truth", "Scene02_PostTruth"),
    ("scene03_weaponized_lies", "Scene03_WeaponizedLies"),
    ("scene04_internet_credibility", "Scene04_InternetCredibility"),
    ("scene05_misinformation_network", "Scene05_MisinformationNetwork"),
    ("scene06_human_psychology", "Scene06_HumanPsychology"),
    ("scene07_facts_opinions", "Scene07_FactsAndOpinions"),
    ("scene08_critical_thinking", "Scene08_CriticalThinking"),
    ("scene09_conclusion", "Scene09_Conclusion"),
]
EPISODES["ep01"] = dict(scenes=SCENES, timeline_dir="", quality="1080p30", out="MindScope_E01", title="MindScope E01 · The Age of Weaponized Lies")
EPISODES["ep02"] = dict(scenes=[
    ("e2s1_power_of_a_number", "E2S1_PowerOfANumber"),
    ("e2s2_context", "E2S2_Context"),
    ("e2s3_charts", "E2S3_Charts"),
    ("e2s4_averages", "E2S4_Averages"),
    ("e2s5_denominator", "E2S5_Denominator"),
    ("e2s6_correlation", "E2S6_Correlation"),
    ("e2s7_selective", "E2S7_Selective"),
    ("e2s8_better_reader", "E2S8_BetterReader"),
    ("e2s9_revelation", "E2S9_Revelation"),
], timeline_dir="ep02", quality="1080p30", out="MindScope_E02_HowNumbersLie", title="MindScope E02 · How Numbers Lie")
EPISODES["ep02_short"] = dict(scenes=[("e2_short", "E2Short_HowNumbersLie")], timeline_dir="ep02_short", quality="1920p30",
                              out="MindScope_E02_Short_9x16", title="MindScope E02 Short · How Numbers Lie (9:16)")
FPS = 30


def frames(path: Path) -> int:
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
                                   "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(path)], text=True)
    return int(out.strip())


def main():
    key = sys.argv[1] if len(sys.argv) > 1 else "ep01"
    ep = EPISODES[key]
    QUALITY_DIR = ep["quality"]
    out_dir = ROOT / "output" / key if key != "ep01" else ROOT / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    concat = out_dir / "concat.txt"
    lines, scenes, segments = [], [], []
    offset = 0.0
    for f, cls in ep["scenes"]:
        vid = ROOT / "media" / "videos" / f / QUALITY_DIR / f"{cls}.mp4"
        tl = json.loads((ROOT / "build" / "timeline" / ep["timeline_dir"] / f"{cls}.json").read_text())
        n = frames(vid)
        dur = n / FPS
        drift = dur - tl["duration"]
        if abs(drift) > 2 / FPS:
            print(f"WARNING {cls}: video {dur:.3f}s vs timeline {tl['duration']:.3f}s (drift {drift:+.3f}s)")
        lines.append(f"file '{vid}'")
        scenes.append({"scene": cls, "offset": round(offset, 4), "duration": round(dur, 4), "mood": tl["mood"], "cues": tl["cues"]})
        for s in tl["segments"]:
            segments.append({"id": s["id"], "text": s["text"], "start": round(offset + s["start"], 4), "slot": s["slot"], "scene": cls})
        offset += dur
    for i, s in enumerate(segments):
        nxt = segments[i + 1]["start"] if i + 1 < len(segments) else offset
        s["window"] = round(nxt - s["start"] - 0.12, 4)   # max room before the next line starts
    concat.write_text("\n".join(lines) + "\n")
    master = out_dir / f"{ep['out']}_silent.mp4"
    subprocess.check_call(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
                           "-c", "copy", "-an", "-movflags", "+faststart", str(master)])
    timeline = {"episode": ep["title"], "video": master.name, "fps": FPS, "duration": round(offset, 4),
                "voice": {"name": "en-US-GuyNeural", "rate": "+5%", "volume": "+0%"},
                "scenes": scenes, "segments": segments}
    (out_dir / "timeline.json").write_text(json.dumps(timeline, indent=1))
    wav = out_dir / "audio" / "bed.wav"
    audio_bed.write_wav(wav, audio_bed.build(timeline))
    subprocess.check_call(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-c:a", "flac", str(wav.with_suffix(".flac"))])
    wav.unlink()
    concat.unlink()
    print(f"master: {master}  ({offset/60:.2f} min, {len(segments)} narration lines)")


if __name__ == "__main__":
    main()
