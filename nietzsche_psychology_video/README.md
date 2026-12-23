# Nietzsche's 18 Psychological Truths - Manim project

A narrated Manim Community Edition animation (26 scene classes, 8 files).
Narration engine: manim-voiceover with the custom EdgeTTSService, voice
en-US-GuyNeural, rate +5%, volume +0%. No silent fallback: a failed
synthesis raises an error and stops the render.

## Install
1. Python 3.10+ and FFmpeg (`ffmpeg`, `ffprobe` on PATH).
2. Manim system libraries (Cairo, Pango). See https://docs.manim.community
   LaTeX is NOT needed: all text uses `Text`, never `MathTex`.
3. `pip install -r requirements.txt`
4. Font: DejaVu Sans (change FONT in components/theme.py if missing).

## Test the voice first (needs internet, uncached synthesis only)
    python -c "from components.edge_tts_service import EdgeTTSService as E; print(E().generate_from_text('Test.', cache_dir='audio'))"
Check that the mp3 in `audio/` plays, then render one short scene:
    python render_all.py --preview --only scenes/intro.py Opening

## Render
    python render_all.py --preview     # fast low-res check of everything
    python render_all.py               # final 1920x1080 at 60 fps
Single scene (manim directly):
    manim -ql scenes/part_one.py Truth01
    manim -r 1920,1080 --fps 60 scenes/part_one.py Truth01
The script renders every scene in order, joins them with FFmpeg into
`output/final.mp4`, and verifies duration and an audio stream.
Cached narration (media dir `output/voiceovers`) is reused when text,
voice, rate and volume are unchanged.

## Structure
- components/theme.py: palette, font, voice constants
- components/art.py: people, masks, bubbles, mirrors, chains, loops, icons
- components/base.py: NarratedScene, `say()` (voiceover + beats), `clear()`
- components/edge_tts_service.py: the required TTS service
- scenes/: intro, part_one(_b), part_two(_b), part_three(_b), conclusion
- config/narration_timestamps.json: script timestamps per scene

## How sync works
`say(text, B(...), B(...))` opens a `voiceover()` block, plays each visual
beat, then waits for any remaining narration time (`tracker.duration`).
If animations run longer than speech, the scene simply runs longer.

## Notes
- Background music and sound effects are not included (no assets bundled).
  Mix music at about -25 dB under narration with FFmpeg if you add it.
- Every scene fades in from and out to black.
