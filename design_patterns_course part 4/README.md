# Episode 4 - Observer, Strategy & Command (Python and Java)

Playlist: The Art of Writing Better Code: Design Patterns from Zero

```text
design_patterns_course/
  edge_tts_service.py                   Edge TTS service (see note below)
  observer_strategy_command_video.py    Manim scene (one scene, whole episode)
  code_samples.py                       Every code chunk shown on screen
  verify_examples.py                    Runs/compiles all samples, checks output
  NARRATION.md                          Scene-by-scene narration (101 beats)
  requirements.txt
  README.md
  media/                                Manim writes renders and voice cache here
```

## What was and was not tested

Tested here:
- All Python samples run, and all Java samples compile and run, with the exact
  output shown in the video (`python verify_examples.py`: ALL PASSED).
- The whole scene was rendered end to end with Manim 0.22.0 at 480p using
  SILENT placeholder audio (test mode only). 462 animations played, no object
  left the frame, and about 30 sampled frames were inspected for overlap.
  With placeholder timing the episode runs about 14.7 minutes.

NOT tested here:
- Real Edge TTS audio. The build sandbox has no access to the Edge speech
  service, so voice synthesis, real narration timing, and audio/animation sync
  were never run. Expect the final length to differ a little from 14.7 minutes.
- A full-quality (1080p) render.
- Windows. The steps below are standard but were written, not run, on Windows.

## About edge_tts_service.py

No existing `EdgeTTSService` was available in this project, so a compatible
one is included. If your Episode 1-3 project already has one, keep yours and
delete this file. The script only needs:

```python
EdgeTTSService(voice="en-US-GuyNeural", rate="+5%", volume="+0%")
```

If synthesis fails it raises an error. It never falls back to another voice and
never skips narration. `StructureTestService` in the same file is silent audio
for structure tests only and is used only when `DP_STRUCTURE_TEST=1`.

## Windows setup

1. Install 64-bit Python 3.10 to 3.13 from python.org (tick "Add to PATH").
2. Install FFmpeg and confirm it works:

   ```text
   winget install Gyan.FFmpeg
   ffmpeg -version
   ```
   (Chocolatey alternative: `choco install ffmpeg`.) Open a new terminal after
   installing so PATH updates.
3. Create an environment and install dependencies:

   ```text
   cd design_patterns_course
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. LaTeX is NOT needed. This episode uses only `Text`, never `Tex` or `MathTex`.
5. The code panels use the Consolas font, which ships with Windows.
6. Optional: install a JDK (`javac -version`) to run `verify_examples.py`.

## Rendering

Step 1 - structure test with silent audio (fast, offline):

```text
set DP_STRUCTURE_TEST=1
manim -ql --fps 8 observer_strategy_command_video.py ObserverStrategyCommand
```
PowerShell: `$env:DP_STRUCTURE_TEST = "1"`. Clear it afterwards
(`set DP_STRUCTURE_TEST=` or `Remove-Item Env:DP_STRUCTURE_TEST`). While it is
set, any mobject that leaves the frame is printed as `OUT OF FRAME`. Set
`DP_FRAME_DIR` to a folder to also save one PNG per narration beat.

Step 2 - low quality with the real voice (needs internet):

```text
manim -pql observer_strategy_command_video.py ObserverStrategyCommand
```

Step 3 - final 1080p60 for YouTube:

```text
manim -pqh observer_strategy_command_video.py ObserverStrategyCommand
```
Use `-qk` for 4K. Output goes to
`media/videos/observer_strategy_command_video/<quality>/ObserverStrategyCommand.mp4`.
Synthesized audio is cached in `media/voiceovers/`, so re-renders do not call
the speech service again for unchanged sentences. Changing a sentence
re-synthesizes only that sentence.

Do not mix test and real audio in one cache run: delete `media/voiceovers` if
you want to be sure every line was re-synthesized.

## Notes on the content

- The degree sign is not used anywhere. Temperatures are written as `29 C` in
  code and output, and spoken as "degrees Celsius".
- The diagrams show Phone, Desktop, and TV displays (as the brief asks). The
  code uses Phone and TV only, to stay short; the narration says displays in
  general.
- Undo is shown with a separate code version that adds an explicit `undo()`
  method and a history list. The earlier execute-only example is not claimed to
  support undo.
- The Strategy example illustrates structure only; it does not compute roads.

## Troubleshooting

Manim / install
- `ModuleNotFoundError: manim_voiceover`: activate the venv, then
  `pip install -r requirements.txt`.
- `manimpango` fails to build: update pip (`python -m pip install -U pip`) and
  use a supported Python (3.10 to 3.13) so a prebuilt wheel is used.
- `Code.__init__() got an unexpected keyword argument ...`: this script already
  avoids `line_numbers` and `font_size`. If you edited it, use only
  `code_string`, `language`, `formatter_style`, `add_line_numbers`,
  `background`, `paragraph_config`.
- "Font Consolas not in [...]" warning on Linux/macOS: harmless; the script
  falls back to DejaVu Sans Mono there.
- "SoX could not be found": harmless for Edge TTS. SoX is only used by some
  manim-voiceover features (recording) that this project does not use.

FFmpeg
- `FileNotFoundError` or "ffmpeg not found": FFmpeg is not on PATH. Reopen the
  terminal after installing, and check `ffmpeg -version`.
- Audio missing in the final MP4: make sure the render did not run with
  `DP_STRUCTURE_TEST=1` (that uses silent audio).

LaTeX
- Errors mentioning `latex` or `dvisvgm`: they come from `Tex`/`MathTex`,
  which this script does not use. Check you are rendering the right file.

Audio synthesis
- `RuntimeError: Edge TTS synthesis failed ...`: check internet access, proxy,
  or firewall (the service is `speech.platform.bing.com`). The render stops
  on purpose rather than using another voice.
- `NoAudioReceived` or an empty mp3: retry; the text may contain characters the
  service rejects. All narration here is plain ASCII.
- Wrong or old audio after editing text: delete `media/voiceovers`.

## Thumbnail concept

Dark navy background. Three large rounded boxes in a row, left to right:
purple "Observer", orange "Strategy", orange "Command", each with a simple
icon above it (a bell, two swapping arrows, a remote control). Big white title
text across the top: "3 PATTERNS". Smaller line at the bottom in blue:
"Python + Java". A small "EP 4" badge in the top-left corner. Keep text large
and to a few words so it reads at small sizes.

## YouTube description

Observer, Strategy, and Command: three design patterns that help your code
react to events, switch behavior, and treat actions as objects. We start with
everyday pictures (a group chat, a navigation app, a remote control), see the
problem each pattern solves, then read working Python and Java code.

This is Episode 4 of "The Art of Writing Better Code: Design Patterns from Zero".

In this video:
- Observer: notify many objects when one changes
- Strategy: swap algorithms without rewriting the client
- Command: package an action as an object, with a simple undo
- Side-by-side comparison and a three-question knowledge check

Next episode: State, Template Method, and Chain of Responsibility.
Which pattern was easiest to understand? Tell me in the comments.

Chapters (adjust to the final render): 0:00 Intro, Observer, Strategy,
Command, Comparison, Knowledge check, Wrap-up.
