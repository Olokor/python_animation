# KNN vs. Logistic Regression - 4 minute vertical explainer

Output: `media/videos/video/1920p30/knn_vs_logistic_regression.mp4` (1080x1920, 30 fps, target ~240 s).
Voice: Microsoft Edge TTS `en-US-GuyNeural` (American male). Currency: US dollars (prices are stored in $ thousands).

## Files
| File | Purpose |
|---|---|
| `data_gen.py` | 500 synthetic houses, seed 42 (also writes `houses_synthetic.csv`) |
| `models.py` | Train/test split, KNN regression + Logistic Regression (scaler fit on train only), every displayed number |
| `narration.py` | All spoken text (numbers filled from the fitted models) and the narration plan table |
| `edge_service.py` | Edge TTS plugged into manim-voiceover (no silent voice fallback) |
| `video.py` | Manim scenes: one `voiceover` block per narration segment |
| `check_timing.py` | Measures real audio length per segment and projects total duration |

## Setup
System packages: FFmpeg, a LaTeX install (MathTex), Cairo/Pango (see the Manim install guide). Optional fonts: Inter or Montserrat.

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python models.py            # sanity check: prints the real predictions used in the video
    python narration.py         # writes narration_plan.md
    python check_timing.py      # needs internet; tune TTS_RATE until total is about 235-240 s
    manim -r 1080,1920 --fps 30 video.py KNNvsLogistic -o knn_vs_logistic_regression

Preview quickly: `manim -r 540,960 --fps 15 -p video.py KNNvsLogistic`.
If you tune speed: change `rate="+5%"` in `video.py` (construct) and use the same `TTS_RATE` in `check_timing.py`.

## How synchronization works
Each narration segment is one `with self.voiceover(text) as tr:` block. Animation `run_time` values are fractions
of `tr.duration` (the measured audio length), so the audio sets the pace. manim-voiceover pads any remaining time at
the end of each block, so the next visual starts exactly when the next sentence starts.

## Voice fallback (documented, not automatic)
If Edge TTS is unreachable the render stops with a clear error. Alternative with the same voice name:
`from manim_voiceover.services.azure import AzureService` and
`self.set_speech_service(AzureService(voice="en-US-GuyNeural", style="newscast-casual"))` (needs Azure keys).

## Dataset note
Dataset is synthetic teaching data, not real market data. Price is $ thousands (330.0 means $330,000).
