# LinkedIn oil and gas news videos (9:16 cartoon)

Two vertical news videos, built with the cartoon documentary engine:

| File | Topic | Beats | Approx. length |
|---|---|---|---|
| `ep01_dangote.py` | Dangote Refinery lists on the NGX | 32 | ~1:45 |
| `ep02_licensing.py` | NUPRC 2026 licensing round, 40 blocks | 32 | ~1:55 |
| `ep03_ai_gas.py` | AI runs on gas (vivid style) | 26 | ~1:55 |

Lengths settle once the real Edge TTS audio exists. Every beat is timed from its own voice file.

## Setup (Windows, once)

1. Install Python packages in your venv:
   `pip install pycairo numpy pillow edge-tts`
2. Install the fonts. Download these, then right-click each file and choose "Install for all users":
   - Caveat: https://github.com/google/fonts/raw/main/ofl/caveat/Caveat%5Bwght%5D.ttf
   - Patrick Hand: https://github.com/google/fonts/raw/main/ofl/patrickhand/PatrickHand-Regular.ttf
3. `ffmpeg` must be on PATH (`ffmpeg -version` should work).

## Commands (run inside this folder)

    python ep01_dangote.py all       # voices + render + mix + mux + cover  -> out/ep01_dangote/ep01_dangote.mp4
    python ep01_dangote.py stills    # one PNG per beat + contact sheets (fast check)
    python ep01_dangote.py qa        # overlap checker, should print "beats with overlaps: 0"
    python ep01_dangote.py thumb     # cover image only
    python ep01_dangote.py tts       # voices only

    python ep03_ai_gas.py voices     # 5 narrator samples in out/voice_samples/ to pick from

Use the same commands with `ep02_licensing.py` and `ep03_ai_gas.py`. Add `--no-tts` to `stills` or `qa` to work offline with estimated timing.

## Design notes

- 1080x1920, 30 fps. Captions are burned in, because most LinkedIn viewers watch with the sound off.
- Everything important sits inside the centre 4:5 area (y 285 to 1635), so nothing is lost if the feed crops the video.
- Voices: narrator `en-US-AndrewMultilingualNeural` in all episodes. Skit voices are set in `VOICES` at the top of each episode file.
  Change any of them there. Voice files are cached in `audio/<episode>/` and only regenerated when the text changes.
- Captions use digits. The voice reads the `say` text, which writes numbers out as words and spells NUPRC and IPO letter by letter,
  so Edge TTS pronounces them properly.
- The parallel render runs one process per segment (`segment` command), which works on Windows.

## Files

- `engine.py`: the skill's drawing engine, switched to vertical
- `lib.py`: beats, Edge TTS timing, captions, sound mix, parallel render, overlap QA, shared props
- `vivid.py`: the richer look used by ep03 (gradient shading, glow, bloom, data centers, gas plants,
  turbines, LNG carriers, pipelines with flowing gas, server aisles, neon text)
- `ep01_dangote.py`, `ep02_licensing.py`, `ep03_ai_gas.py`: script beats, scenes and cover for each video
- `POSTS.md`: LinkedIn post text, titles and sources
