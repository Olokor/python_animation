# The Art of Writing Better Code: Design Patterns from Zero
## Episode 1 - The Factory Method Pattern

Manim Community animation with narration by Edge TTS (`en-US-GuyNeural`, rate +5%, volume +0%).
Eleven scenes, rendered in order and joined into one MP4.

STATUS: the code passes a Python syntax check and has only ASCII characters. It has NOT been rendered
yet (Manim, FFmpeg and internet access for Edge TTS were not available where it was written).
Expect to fix small layout or API issues on the first render. Render with `--low` first.

## Files
- `edge_tts_service.py`   supplied TTS service, unchanged
- `factory_method_video.py`   all 11 scenes, helpers and full narration
- `render_all.py`   renders every scene in order, joins them, prints durations
- `narration_stats.py`   word count and runtime estimate (no rendering needed)
- `requirements.txt`   pinned dependency ranges
- `assets/`, `media/`   created or used by the render

## Windows setup (PowerShell, from the project folder)
```powershell
winget install Gyan.FFmpeg
# close and reopen PowerShell, then check:
ffmpeg -version
ffprobe -version

py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If activation is blocked: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
LaTeX is NOT needed (the project uses `Text` only). Fonts used: Arial and Consolas (both ship with Windows).

## Render
Quick preview (480p15, a few minutes):
```powershell
python render_all.py --low
```
Final 1920x1080 at 30 fps:
```powershell
python render_all.py
```
Output: `media/Episode01_FactoryMethod.mp4`

Single scene while debugging:
```powershell
python -m manim -ql factory_method_video.py Scene06Python
```
Order: Scene01Hook, Scene02WhatArePatterns, Scene03Categories, Scene04Problem, Scene05FactoryMethod,
Scene06Python, Scene07Java, Scene08Compare, Scene09SimpleVsFactory, Scene10RealWorld, Scene11Recap.
Every scene ends with a fade to the same dark background, and the join step re-encodes with FFmpeg,
so audio stays continuous.

## Generated outputs
- `media/voiceovers/` cached MP3 narration, one per voiceover block
- `media/videos/factory_method_video/<quality>/SceneXX.mp4` per-scene clips
- `media/concat_list.txt` join list
- `media/Episode01_FactoryMethod.mp4` final video

## Verify
- Voice: all audio comes from `EdgeTTSService(voice="en-US-GuyNeural", rate="+5%", volume="+0%")`.
  Inspect the cached JSON in `media/voiceovers/` for `"voice": "en-US-GuyNeural"`.
- Timing: animations take their run times from `tracker.duration`; each voiceover block waits for its
  audio to finish before the next one starts.
- Runtime: `python narration_stats.py` gives an estimate (undercounts a few scenes whose text is built in
  loops). `render_all.py` prints the real per-scene and total duration. Target is 10-12 minutes; the
  minimum is 7. If you are short, add narration beats rather than silence.
- Look through the video for text or arrows outside the frame, overlapping labels, and code panels that
  look too small.

## Troubleshooting
- FFmpeg/ffprobe not found: reinstall, open a NEW terminal, run `where ffmpeg` and `where ffprobe`.
  `render_all.py` stops early with a clear message if either is missing.
- Edge TTS error: needs internet. Rendering stops on purpose; it never changes voice or goes silent.
  Fix the connection and re-run (cached audio is reused).
- Stale or wrong audio: delete `media/voiceovers/` and re-render.
- Font warnings: install Consolas/Arial, or change `MONO`/`SANS` at the top of `factory_method_video.py`.
- API errors after upgrading Manim: stay within `manim>=0.18.1,<0.21`. Likely spots are `DashedLine.add_tip`,
  `Wiggle`, `DashedVMobject` and `Text(disable_ligatures=...)`.
- Code line colouring looks off: it is skipped automatically for a line whose glyph count differs from
  the text, so that line just stays white.
