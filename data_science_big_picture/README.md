# DATA SCIENCE: THE BIG PICTURE — From Raw Data to AI and LLMs

A cinematic, **16:9 (1920 × 1080, 30 fps)** Manim animation. Every scene's narration is generated
automatically by **Microsoft Edge TTS (`en-US-GuyNeural`)** through `manim-voiceover`, and every
animation is timed to the real length of its spoken audio. Target length: about 9 minutes (hard
maximum 10).

> **Status:** the code was written and syntax-checked but **has not been test-rendered in a real
> Manim environment** (the authoring sandbox could not install Manim). Do a `--preview` render first
> (below) and report any error text so it can be fixed quickly.

## Files

| File | Purpose |
|---|---|
| `data_science_big_picture.py` | All 7 scene classes, helpers, charts, diagrams and narration |
| `edge_tts_service.py` | The required Edge TTS speech service (unchanged) |
| `build.py` | Renders all scenes, prints the real duration, joins them into one video |
| `check_script.py` | Offline word count / runtime estimate of the narration |
| `requirements.txt` | Python dependencies |

Scenes: `Scene1_Intro`, `Scene2_Hierarchy`, `Scene3_Analytics`, `Scene4_ML`, `Scene5_Deep`,
`Scene6_LLM`, `Scene7_BigPicture`.

## Install on Windows

1. **Python 3.10 – 3.12** (3.11 recommended) from python.org. Tick *Add python.exe to PATH*.
2. **FFmpeg**: `winget install Gyan.FFmpeg` (or `choco install ffmpeg`), then open a new terminal and
   check `ffmpeg -version` and `ffprobe -version`.
3. **LaTeX is NOT needed.** The project uses only `Text` (no `MathTex`/`Tex`).
4. In this folder:
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python -c "import manim, manim_voiceover, edge_tts; print('imports OK')"
   ```
5. An **internet connection** is required the first time each sentence is spoken (Edge TTS).

## Render

Quick low-quality preview of one scene (still 16:9, 854×480):
```powershell
python -m manim -ql data_science_big_picture.py Scene1_Intro
```
Or via the build script:
```powershell
python build.py Scene1_Intro --preview
```
Preview the whole video (fast):
```powershell
python build.py --preview
```
**Final 1080p30 video** (all scenes, then joined):
```powershell
python build.py
```
Output: `final\Data_Science_The_Big_Picture.mp4`. `build.py` prints each scene's duration and the
total, and warns if the total exceeds 10 minutes.

Render a single scene at full quality, e.g.:
```powershell
python build.py Scene3_Analytics
```

## How audio and joining work

* `manim-voiceover` synthesises each `self.voiceover(text=...)` block, measures the audio, and
  muxes it into that scene's `.mp4`. Animations use `tracker.duration` through the `go()` helper, so
  visuals fit the actual speech; the voiceover block waits for any remaining audio, so segments
  never overlap.
* `build.py` joins the finished scene files with `ffmpeg -c copy`. Audio is not regenerated or mixed a
  second time.
* There is no background music or sound effects, so the narration stays clear.

## Voice configuration and caching

* Voice `en-US-GuyNeural`, rate `+5%`, volume `+0%` (set in `edge_tts_service.py`; do not change).
* **No silent fallback:** if Edge TTS fails, the render stops with a clear `RuntimeError`. No other voice
  or engine is ever substituted.
* Generated audio is cached in `media\voiceovers\`. Re-renders reuse it, so they are faster, work
  offline, and keep the same voice. Changing a sentence regenerates only that sentence. Delete the
  folder to force fresh audio.

## Clean-layout rules used in the code (no overlapping text)

* One **title slot** (top) and one **caption slot** (bottom); a new title/caption *replaces* the old one.
* Every section ends with `wipe()`, which fades out everything before the next section begins.
* Content stays inside y = −2.85 … +2.85; labels are width-fitted with `fit()`.
* Colours: cyan = raw data, blue = analytics, purple = ML, magenta = deep learning, gold = LLMs,
  green/red = good/error. All company data and results are labelled illustrative.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Edge TTS failed for voice 'en-US-GuyNeural'…` | No internet, proxy/VPN/firewall, or the service is down. Fix the connection and re-render; cached sentences are kept. |
| `ModuleNotFoundError: edge_tts` / `manim_voiceover` | Activate the venv and run `pip install -r requirements.txt`. |
| `ModuleNotFoundError: edge_tts_service` | Run commands from this folder (it must be importable). |
| `ffmpeg` / `ffprobe` not found | Install FFmpeg and open a **new** terminal. |
| Total over 10 minutes | Run `python check_script.py`; shorten the longest segments or reduce `(…, [])` hold steps. |
| Audio seems out of sync | Delete `media\voiceovers\` and `media\videos\` and re-render the scene. |
| Text looks different / missing glyphs | A system font lacks `✓ ✗ ≠ →`; install *DejaVu Sans* or change the font in `T()`. |
| Render is slow | Use `--preview`, or render one scene at a time. |
| Audio cut at join | Re-join with re-encoded audio: `ffmpeg -f concat -safe 0 -i final\clips.txt -c:v copy -c:a aac out.mp4`. |
