# Episode 3 - Adapter, Decorator and Facade (Manim)

Status: the Python files compile and contain only ASCII characters.
The scenes have NOT been rendered and no audio has been generated yet,
because Manim could not be installed where this code was written.
Expect to fix small layout or API issues on your first test render.

## Project layout

```text
design_patterns_course/
  edge_tts_service.py
  adapter_decorator_facade_video.py
  requirements.txt
  README.md
  YOUTUBE.md
  media/
```

If you already have the EdgeTTSService file from Episodes 1 and 2, delete
the `edge_tts_service.py` in this folder and copy your original in. The
video file imports `from edge_tts_service import EdgeTTSService` and calls
it with `voice`, `rate` and `volume` keyword arguments. If your original
uses different argument names, change the one call in `EpisodeScene.setup`.

## Windows setup

1. Install Python 3.10 or newer (python.org, tick "Add to PATH").
2. Install FFmpeg and make sure `ffmpeg -version` works in a new terminal.
3. Install a LaTeX distribution only if you use Tex or MathTex (this
   episode does not).
4. In the project folder:

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

5. The code font is Consolas, which ships with Windows.

## Test before a full render

Low quality, one scene at a time (the first run synthesizes audio, so
you need internet access):

```bat
manim -pql adapter_decorator_facade_video.py Ep3_Intro
```

Check that no text leaves the frame and the highlights match the lines
being spoken.

## Final render (1080p60, or use -qh for 1080p30)

```bat
manim -qk adapter_decorator_facade_video.py Ep3_Intro Ep3_Adapter Ep3_Decorator Ep3_Facade Ep3_Comparison Ep3_Challenge Ep3_Closing
```

Use `-qh` for 1080p. Join the scene files in order with FFmpeg:

```bat
(for %f in (Ep3_Intro Ep3_Adapter Ep3_Decorator Ep3_Facade Ep3_Comparison Ep3_Challenge Ep3_Closing) do @echo file 'media/videos/adapter_decorator_facade_video/1080p30/%f.mp4') > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy episode3.mp4
```

Adjust the `1080p30` folder name to match the quality flag you used.

## Narration script

Every narration beat lives in the `NARR` dictionary at the top of
`adapter_decorator_facade_video.py`, in video order. Print it with:

```bat
python adapter_decorator_facade_video.py --narration
```

Voice settings: `en-US-GuyNeural`, rate `+5%`, volume `+0%`.

## Things to know

- Timing: each beat uses the real voiceover duration through
  `tracker.duration`. The only fixed waits are short result pauses and the
  3-2-1 thinking countdown in the challenge scene.
- If speech synthesis fails, `EdgeTTSError` is raised after 3 attempts.
  There is no silent fallback and no alternate voice.
- Java output: the Java adapter example prints `Paid $50.0 using the old
  gateway` because the amount is a `double`. The video shows and narrates
  that. The Python example prints `Paid $50 using the old gateway`.
- Decorator prices in the burger animation are illustrative: 5, 6, 6.50, 8.50.
- The facade scene shows four subsystems, but `check_in()` only uses three.
  `RoomService` stays reachable, which makes the "facade does not remove the
  subsystem" point.

## Troubleshooting

- `manimpango` or pangocairo build error: use Python 3.10 to 3.12 so a
  prebuilt wheel is found, and upgrade pip first.
- `No module named edge_tts_service`: run Manim from the project folder.
- `EdgeTTSError`: check internet access, then `pip install -U edge-tts`.
- Audio sounds stale after changing narration: delete the `media/voiceovers`
  folder to clear the cache.
- Code panel or text too wide: lower the `font_size` argument in that
  `code_walk` call.
- Font warning for Consolas: change `MONO` at the top of the video file.
- `Transform` or `FadeIn` keyword errors: confirm `manim --version` prints
  Manim Community v0.22.0.
