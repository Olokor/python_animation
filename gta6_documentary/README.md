# MindScope - GTA 6: The $3.79 Billion Game That Changed Everything

Manim + Edge TTS + FFmpeg pipeline. Narration duration is the source of truth: each scene
reads `assets/audio/timings.json` and holds until its narration segment ends.

## Install

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    # Manim also needs system packages: ffmpeg, cairo, pango (see Manim docs for your OS)

Edge TTS needs internet access when generating audio.

## Run (in this order)

    python main.py check                       # validates tools, packages, script
    python main.py audio                       # narration per segment and chapter, writes timings.json
    python main.py render --quality preview    # 854x480 15fps, all chapters, muxed with audio
    python main.py assemble --quality preview
    python main.py qc --quality preview        # automated checks

Look at the preview, then:

    python main.py render --quality final      # 1920x1080 30fps
    python main.py assemble --quality final
    python main.py qc --quality final
    python main.py thumbnail                   # background plate only

One chapter only: `python main.py render intro --quality preview`
Everything: `python main.py all --quality final`

Output: `renders/final/MindScope_GTA6_The_Billion_Dollar_Game.mp4`
Chapters: `renders/final/chapters/*.mp4`. Narration: `assets/audio/*.mp3`.

## Timing notes

- If a render prints `[sync warning] chapter/segment overran`, the animation in that segment is
  longer than its narration. Shorten the `self.wait(...)` or `run_time` values in that segment.
- If a segment finishes early the scene just holds (camera drifts), so short is safe, long is not.
- Narration is edited in `narration/script.txt` (`@chapter`, `@seg`). Changing text re-synthesizes
  only the changed segments.

## Facts kept deliberately separate

- ~$3.79 billion = estimated worldwide retail sales in the first 24 hours (not profit, not revenue).
- 32.5 million = units sold before release (a different measure).
- GTA V "nearly 235 million units" is lifetime sales.
- Verify all three against Take-Two's announcement before publishing.

## Assets and licensing

- No Rockstar logos, trailers or screenshots are used. All visuals are original vector graphics.
- Music and sound effects are synthesized by FFmpeg (original). You may swap in licensed tracks
  by replacing files in `assets/music` and `assets/sound_effects`.
- "GTA 6" appears as plain text in MindScope typography, not as the official logo.
