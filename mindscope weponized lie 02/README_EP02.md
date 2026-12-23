# MindScope · Episode 2 · How Numbers Lie

Two independent videos, both Manim Community Edition at 30 fps, with an Edge TTS voiceover (`en-US-GuyNeural`, rate `+5%`, volume `+0%`):

| Video | Resolution | File |
|---|---|---|
| Main documentary (16:9) | 1920 × 1080 | `output/ep02/MindScope_E02_HowNumbersLie_silent.mp4` |
| Vertical short (9:16) | 1080 × 1920 | `output/ep02_short/MindScope_E02_Short_9x16_silent.mp4` |

Both were rendered in full here. They're silent masters: the voice is generated and synced on your machine, because Microsoft's Edge TTS endpoint isn't reachable from the render environment.

## 1. Install

```bash
# Python 3.9+ and ffmpeg/ffprobe on PATH
pip install edge-tts numpy
# only if you want to re-render scenes yourself:
pip install manim manim-voiceover scipy
```

## 2. Produce the finished videos

```bash
python merge_voiceover.py --episode ep02          # -> MindScope_E02_HowNumbersLie_final.mp4
python merge_voiceover.py --episode ep02_short    # -> MindScope_E02_Short_9x16_final.mp4
```

Each run:

1. synthesizes every narration line with GuyNeural +5% (cached in `voiceover/<episode>/clips/`, so a re-run only fetches what's missing),
2. trims Edge's leading silence and places each clip on the frame-exact timestamp logged during the render,
3. speeds a line up slightly (max 1.25×) only if it would run into the next line,
4. ducks the music bed under the voice, normalizes to −14 LUFS, and muxes with `-c:v copy` (the picture is never re-encoded),
5. writes `voiceover/<episode>/sync_report.csv` and prints the longest gap between lines, so you can verify the "no silence over 2 seconds" rule.

If Edge TTS fails for any line, the script stops with a clear error. It never substitutes another voice.

Flags: `--no-bed`, `--bed-db -3`, `--regen`, `--concurrency 4`.

## 3. Re-render commands (optional)

```bash
./render_ep02.sh main 2      # 9 main scenes at 1920x1080 30fps, 2 in parallel, then assemble
./render_ep02.sh short       # vertical short at 1080x1920 30fps, then assemble
FORCE=1 ./render_ep02.sh all # re-render everything even if outputs exist
```

A single scene by hand:

```bash
PYTHONPATH=. manim --resolution 1920,1080 --frame_rate 30 scenes_ep02/e2s3_charts.py E2S3_Charts
PYTHONPATH=. manim --resolution 1080,1920 --frame_rate 30 scenes_ep02/e2_short.py E2Short_HowNumbersLie
python tools/assemble.py ep02          # or ep02_short
```

**Live-sync option.** `MINDSCOPE_MODE=tts` swaps every `self.say()` for a real `self.voiceover()` call through `EdgeTTSService` (`mindscope/voice.py`), so animation timing follows the actual audio. That needs Edge TTS access during rendering.

## 4. How sync works

* Narration lives in `mindscope/ep02_narration.py`: 125 main lines and 25 short lines, each a short segment.
* Every scene wraps its animation in `with self.say("e2_s3_08") as tr:` and times its animations to `tr.duration`. Key statements use `narrated_statement()`, so the text appears while the narrator says it. Chapter titles appear inside a narrated line, so they never sit silent.
* Slots are sized at 2.78 words per second, close to GuyNeural's real pace at +5%, with gaps of 0.1 to 0.6 seconds. That keeps silence between lines well under 2 seconds.
* Manim advances its clock once per written frame, so the logged start of every line is frame-exact. `tools/assemble.py` turns those into absolute times in `timeline.json`.

## 5. Project map

```
mindscope/ep02_narration.py   script for both videos (book examples attributed, invented ones labelled)
mindscope/ep02_kit.py         palette, LiveBars (animated axis), shatter/tunnel effects, dot grids, spotlight, icons
mindscope/ep02_base.py        Ep2Scene / Ep2ShortScene
mindscope/voice.py            EdgeTTSService, timed/tts modes, say(), narrated_statement(), tag_chapter()
scenes_ep02/e2s1..e2s9_*.py   main documentary, one file per scene
scenes_ep02/e2_short.py       vertical short (own composition, safe-zone aware)
tools/assemble.py             concat scenes -> silent master + timeline.json + music/SFX bed
tools/audio_bed.py            procedural soundtrack + SFX (numpy)
merge_voiceover.py            generate voice + mix + mux
EP02_PRODUCTION_NOTES.md      runtime breakdown, sourcing notes, verification checklist
PUBLISHING_EP02.md            titles, descriptions, chapters, thumbnail prompts
```
