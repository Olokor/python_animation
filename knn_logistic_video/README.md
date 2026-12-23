# KNN vs Logistic Regression — Landscape Manim Video

This is a beginner-friendly Manim Voiceover lesson comparing K-Nearest Neighbors regression with Logistic Regression classification. It uses a reproducible **500-row synthetic house dataset** and shows all currency in **US dollars**.

## What's been revised

- **16:9 landscape** output at 1920×1080 and 30 FPS.
- Consistent title placement, generous spacing, and explicit scene cleanup to reduce text overlap.
- Clearer visual hierarchy and animated data points, neighbor highlights, probability bar, sigmoid curve, and side-by-side comparison.
- Short readable code panels built with monospace `Text` instead of Manim's version-sensitive `Code()` constructor.
- Narration blocks drive the timing: the main animation is capped at part of the speech duration, leaving reading time before the next scene.
- Uses **Edge TTS** with **`en-US-GuyNeural`**, a male American English voice. It needs internet access and does not silently switch voices if synthesis fails.
- Uses Arial for the main on-screen text to better match a Windows environment.

## Setup (Windows PowerShell)

Run these commands from the folder containing `render_video.py`:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python data_and_models.py
```

No Azure credentials or `.env` file are needed for the default Edge TTS service. The computer must have internet access when uncached narration is synthesized. If Edge TTS fails, rendering stops with an explicit error rather than silently changing voices. The service uses a +5% speaking rate and +0% volume by default. An Azure TTS implementation using the same voice name is mentioned only as an alternative, not used automatically.

Manim also needs a working LaTeX installation for any LaTeX objects in a scene. This revised scene avoids `MathTex` and `Tex`, so it does not require LaTeX for its own text/formulas. Manim still requires its normal video rendering dependencies, including FFmpeg.

## Render landscape video

Preview quality:

```powershell
manim -pql render_video.py KNNvsLogistic
```

High quality 1080p:

```powershell
manim -pqh render_video.py KNNvsLogistic
```

The script sets 1920×1080 (16:9) explicitly, so do not use the old portrait command `--resolution=1080,1920`.

## Dataset and model outputs

- `assets/synthetic_houses_500.csv` — 500 reproducible synthetic examples.
- `assets/computed_results.json` — fitted example prediction and held-out evaluation metrics.
- `assets/feature_correlations.csv` — feature correlation table.

## Important notes

- This is synthetic educational data, not real-estate advice or real market data.
- The sale probability is an estimate, not a guarantee.
- Voiceover audio is generated online by Edge TTS; the first run may take time while audio is created and cached.
- The source code has been syntax-checked, but the full render still needs to be run on your Windows setup and visually reviewed. Rendering time depends on your machine and installed dependencies.
