# The Art of Writing Better Code - Episode 2: Singleton & Builder

One Manim scene class (`SingletonBuilderEpisode`) renders all 12 scenes as a single
continuous 16:9 video, so no concatenation is needed.

## Important: the TTS module

`edge_tts_service.py` here is a compatible stand-in (voice `en-US-GuyNeural`, rate `+5%`,
volume `+0%`, 3 retries, cache via Manim Voiceover, raises an error on failure instead of
rendering silently). If you have your exact Episode 1 `edge_tts_service.py`, overwrite this
file with it. The video only needs a class `EdgeTTSService(voice=, rate=, volume=)`; if your
constructor differs, edit the one function `make_tts()` in `singleton_builder_video.py`.

## Windows setup

```text
winget install Gyan.FFmpeg
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Check: `ffmpeg -version`, `ffprobe -version`, `python -c "import manim, manim_voiceover, edge_tts"`.
Narration generation needs internet access (Edge TTS). LaTeX is NOT required (only `Text` is used).

## Render

Quick preview (low quality, still generates narration):

```text
manim -ql --media_dir media singleton_builder_video.py SingletonBuilderEpisode
```

Final 1920x1080 video:

```text
manim -qh -r 1920,1080 --fps 30 --media_dir media singleton_builder_video.py SingletonBuilderEpisode
```

Output: `media\videos\singleton_builder_video\1080p30\SingletonBuilderEpisode.mp4`
(this is the one final video). Narration audio is cached in `media\voiceovers`, so
re-renders are fast and only changed lines are re-synthesized.

## Verification checklist

1. The render finishes with no Python errors and the mp4 exists.
2. Voice is the American male voice in every scene (no silent stretches).
3. Each visual change lands while the matching phrase is spoken.
4. Code panels are readable at 1080p (pause on each code panel).
5. Nothing overlaps or leaves the frame, in every scene.
6. Both prediction pauses are present (Scene 3 True/False, Scene 6 constructor).
7. Total runtime: `ffprobe -v error -show_entries format=duration -of csv=p=0 <video>`.
   Target 12-15 minutes. To lengthen, expand narration or add pause time in `ask(...)`.
8. The video ends after the final narration with the end card.

## Troubleshooting

- FFmpeg or ffprobe not found: reopen the terminal after installing, confirm both are on PATH.
- `ImportError: edge_tts_service`: run the command from this folder.
- Edge TTS error or timeout: retry; the service retries 3 times then stops with a clear error.
- Stale or wrong audio: delete `media\voiceovers` and re-render.
- Font warnings: Arial and Consolas ship with Windows. On other systems change `FONT` and `MONO`
  at the top of the video file.
- Manim API errors after upgrading: keep `manim>=0.18,<0.20` and `manim-voiceover>=0.3.7`.
  The file uses only core APIs (`FadeIn`, `Transform`, `ReplacementTransform`, `LaggedStart`,
  `MoveAlongPath`, `CurvedArrow`, `arrange_in_grid`). If one fails, the traceback names the line.
- Code panels use custom `Text` rows instead of Manim's `Code` class, so they do not depend on
  the `Code` constructor changes between versions.
- Slow render: use `-ql` while iterating on timing.

## Tuning

- `CodePanel` text size and panel placement: `put()` in the video file (default area x=3.3,
  width 7.4, height 5.8). Small panels are enlarged up to 1.5x, big ones shrink to fit.
- Reading time on the two "predict" moments: the `pause` argument of `ask(...)`.
- Colors and fonts: constants at the top of the video file.

## Status (what was and was not tested)

Tested in a Linux sandbox with Manim 0.19.2:
- All 12 scenes render end to end with no errors (480p, one continuous video).
- Layout was checked by eye on sampled frames; overlaps found were fixed (burger labels,
  connector lines through box text, undersized code panels).
- Because the sandbox cannot reach Edge TTS, a silent stand-in voice of realistic length
  (about 2.6 words per second) was used. With that timing the episode runs about 14 minutes.

NOT tested here:
- Real narration. Voice quality, true speech timing and audio sync need your machine.
  Real runtime may differ by about 10 percent from the estimate, so check it with ffprobe.
- 1080p output, Windows fonts (Arial, Consolas) and your exact Episode 1 TTS module.

Run the verification checklist above on your first full render.
