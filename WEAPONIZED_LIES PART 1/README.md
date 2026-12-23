# MindScope · Episode 1 · The Age of Weaponized Lies

Manim Community Edition documentary, 1920×1080 at 30 fps, with a synchronized Edge TTS voiceover (`en-US-GuyNeural`, rate `+5%`, volume `+0%`).

## What's in here

```
output/MindScope_E01_silent.mp4   rendered master: 1080p30, picture only
output/timeline.json              exact start time of every narration line and sound cue
output/audio/bed.flac              music + SFX bed (procedural, royalty-free), full length
merge_voiceover.py                generates the voiceover and produces the final video
mindscope/                        style system, helpers, narration, voice/timing layer
scenes/                           Scene01 ... Scene09 (one file per scene)
tools/assemble.py                 stitches rendered scenes, writes timeline + bed
tools/audio_bed.py                procedural soundtrack and SFX synth (numpy)
assets/fonts/                     Inter (OFL), auto-registered so local renders match
render_all.sh                     re-render every scene at 1080p30
PUBLISHING.md                     YouTube title, description, chapters, thumbnail prompt
```

## Make the final video (about 2 minutes)

```bash
pip install edge-tts numpy
# ffmpeg + ffprobe must be on PATH
python merge_voiceover.py
```

Output: `MindScope_E01_final.mp4`.

What the script does:

1. Synthesizes all 120 narration lines with GuyNeural +5%. Clips are cached in `voiceover/clips/`, so a re-run only fetches what's missing.
2. Trims Edge's leading silence and drops every clip on the frame-exact timestamp logged during the render.
3. If a line would run into the next one, it speeds that line up slightly (capped at 1.25×) and records it in `voiceover/sync_report.csv`. The slots were sized generously, so expect few or none.
4. Ducks the music under the voice (sidechain), loudness-normalizes to −14 LUFS for YouTube, and muxes onto the master with `-c:v copy`. The picture is not re-encoded.

If Edge TTS fails for any line, the script stops with a clear error. It never swaps in another voice.

Flags: `--no-bed` (voice only), `--bed-db -3` (quieter music), `--regen` (re-synthesize everything), `--concurrency 4`.

## How the sync works

Every narration line has a fixed slot in the render (`mindscope/narration.py`), sized from word count at a conservative speaking rate. Animations inside each `with self.say("s3_08") as tr:` block are timed to `tr.duration`, so the visual beat lands while the line is spoken. Manim's clock advances once per written frame, so the start time it logs per line is exact. `timeline.json` turns those into absolute times across the stitched master, and the merge script places the audio there.

## Option B: full live-sync re-render on your machine

If you want animation timing driven by the real audio rather than slots:

```bash
pip install manim manim-voiceover edge-tts
MINDSCOPE_MODE=tts PYTHONPATH=. manim -qh --fps 30 scenes/scene02_post_truth.py Scene02_PostTruth
```

In `tts` mode each `self.say()` becomes a real `self.voiceover()` call through `EdgeTTSService` (`mindscope/voice.py`), adapted to manim-voiceover 0.4's API with the same voice, rate and volume. To re-render the silent master instead: `./render_all.sh 2`, which also rebuilds `timeline.json` and the bed.

## Editing

* Narration text and pauses: `mindscope/narration.py` (`gap` = breathing room after a line).
* Colors, type, and reusable illustrations: `mindscope/style.py`.
* After changing a scene: render it, then run `python tools/assemble.py`, then `python merge_voiceover.py`.
