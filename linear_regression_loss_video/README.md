# Linear Regression: Every Loss Function Explained (MSE, RMSE, MAE & More!)

A Manim Community project that renders a ~10 minute, 1080p / 30 FPS, 16:9 YouTube lesson with a
synchronized American male voice-over (Edge TTS, `en-US-GuyNeural`).

## Honest status

* Verified here: every number and every code snippet shown on screen was executed
  (`python metrics.py`, `python snippets.py`); all files compile; and
  `python dev_smoke_test.py` runs all 84 narrated blocks through stubs to catch wiring/name errors.
* **Not verified here: an actual Manim render.** The build sandbox could not install Manim or
  edge-tts (package index blocked), so nothing was rendered, no video dimensions or duration were
  measured, and layouts have not been viewed. Do a low-quality preview first (below) and report any
  error you hit; the most likely issues are small layout nudges or a Manim-version API difference.
* Estimated length: ~1,736 narrated words, about 10 minutes of speech plus transitions
  (`python export_script.py`). Real length follows the generated audio.

## Files

| File | Purpose |
|---|---|
| `main.py` | The scene class `LinearRegressionLossVideo`, video config, narration/animation sync (`say`) |
| `scenes_a.py` | Hook + Scenes 1-5 (regression, residuals/loss, MSE, RMSE, MAE) |
| `scenes_b.py` | Scene 6 (Huber, log-cosh, quantile, MAPE, MSLE, epsilon-insensitive, MASE) |
| `scenes_c.py` | Scenes 7-10 (NumPy code walkthrough, comparison, accuracy myth, outro) |
| `helpers.py` | Colors, axes, residuals, code panel, bars, notes |
| `metrics.py` | NumPy implementations + `self_check()` (run automatically before rendering) |
| `snippets.py` | Code shown in Scene 7; it is executed so the displayed output is real |
| `voice_service.py` | `EdgeTTSService` (voice fixed to `en-US-GuyNeural`, never swapped) |
| `check_env.py` | Pre-flight check (Manim, ffmpeg, LaTeX, Edge TTS voice) |
| `export_script.py` / `narration_script.txt` | Full narration text and length estimate |
| `dev_smoke_test.py` | Manim-free logic test |

## Setup

Use Python 3.10-3.12 (best Manim support).

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

System dependencies Manim needs: **FFmpeg**, a **LaTeX** distribution (TeX Live / MiKTeX with
`amsmath`), and Cairo/Pango (see the Manim installation guide for your OS).
Edge TTS needs **internet access** the first time each sentence is synthesized (audio is cached
in `media/voiceovers/`, so re-renders are fast and offline).

```bash
python check_env.py     # everything should say [ OK ]
```

## Render

Final video (1920x1080, 30 FPS). The narration is mixed into the mp4 automatically by
manim-voiceover - no separate audio step is needed:

```bash
manim -r 1920,1080 --fps 30 main.py LinearRegressionLossVideo
# output: media/videos/main/1080p30/LinearRegressionLossVideo.mp4
```

Quick low-quality preview (not 1080p) of the whole video or only some scenes:

```bash
LRV_PREVIEW=1 manim -ql main.py LinearRegressionLossVideo
LRV_PREVIEW=1 LRV_ONLY="3,4" manim -ql main.py LinearRegressionLossVideo   # scenes 3 and 4
# scene names: hook, 1, 2, ... 10    (Windows PowerShell: $env:LRV_PREVIEW=1)
```

Check the result:

```bash
ffprobe -v error -show_entries stream=width,height,r_frame_rate,codec_type -show_entries format=duration media/videos/main/1080p30/LinearRegressionLossVideo.mp4
```
You should see a video stream 1920x1080 at 30/1 and an audio stream.

## How sync works

`main.say(text, *steps)` opens a `self.voiceover(text=...)` block, reads the **real duration of the
generated audio** from the tracker, and spreads the animation steps over 85% of it (90-95% in some
dense blocks). manim-voiceover waits out the remainder, so visuals finish with the sentence.

## Voice

Always `en-US-GuyNeural` (`rate +5%`). If Edge TTS cannot be reached the render **stops with a clear
error** (after 3 retries) rather than going silent or using another voice. An event loop that is
already running (Jupyter) is handled by running the TTS call in a worker thread.
Documented alternative if Edge TTS is blocked on your network: Azure Speech with the same voice
name `en-US-GuyNeural`, via manim-voiceover's `AzureService`
(`pip install "manim-voiceover[azure]"`, then in `main.py` use
`self.set_speech_service(AzureService(voice="en-US-GuyNeural", style="newscast-casual"))`
with `AZURE_SUBSCRIPTION_KEY` / `AZURE_SERVICE_REGION` set).

## Troubleshooting

* **`latex` / `dvisvgm` not found** - install TeX Live (or MiKTeX) and make sure `latex` is on PATH.
* **`Edge TTS failed ...`** - internet/proxy issue; fix the connection and re-render (cached lines are reused).
* **Font warning for `Monospace`** - harmless; install a monospace font (e.g. DejaVu Sans Mono) for crisp code.
* **Text slightly overlapping** - nudge the `move_to([...])` coordinates near the affected `say(...)` in
  `scenes_*.py`; layouts are built from named positions at the top of each scene.
* **API differences** - written for Manim Community 0.18-0.20. Code blocks use a custom editor panel built from
  `Text` (not `manim.Code`), because `Code`'s arguments changed between releases.
* **Render is long** - use `LRV_PREVIEW=1 manim -ql` while editing; render 1080p only at the end.
* **Cache reset** - delete `media/voiceovers/` to regenerate all audio.

## Scene map (target timings)

Hook 0:00 - Regression 0:30 - Residuals/loss 1:30 - MSE 2:10 - RMSE 3:15 - MAE 4:05 - Other losses 4:55
(Huber, log-cosh, quantile, MAPE, MSLE, epsilon-insensitive, MASE) - NumPy 7:20 - Comparison 8:25 -
Accuracy myth 9:10 - Conclusion 9:40. Timings follow the narration; scene lengths will shift slightly.
