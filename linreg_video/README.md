# Linear Regression Explained - The Code Artist

Manim Community Edition project: 7 scenes, about 5 minutes, 1920x1080, 30 fps,
Edge TTS voiceover (en-US-GuyNeural, rate +5%, volume +0%).

## Project layout

| File | Purpose |
|------|---------|
| `narration.py` | Narration text per scene and target durations (sum = 300 s). The model numbers quoted in the voiceover (coefficient, intercept, 150 sqm prediction) are computed from the real seeded data, not typed in. |
| `tts.py` | Synthesizes `audio/sceneN.mp3` with Edge TTS and writes `audio/durations.json`. Retries 3 times, then raises. It never falls back to another voice. |
| `common.py` | Palette, fonts, the real dataset (`np.random.seed(42)`), the real fitted `LinearRegression`, reusable helpers (`TimedScene`, `code_panel`, `make_axes`, `data_dots`, `make_house`, `glow`, `cue`, `wait_until`). |
| `scenes_a.py` | Scene 1 (hook) and Scene 2 (what regression is). |
| `scene3.py` | Scene 3 (NumPy dataset, 1D vs 2D arrays). |
| `scene4.py` | Scene 4 (fit, residuals, learned parameters). |
| `scene567.py` | Scene 5 (prediction), Scene 6 (multiple features), Scene 7 (conclusion and subscribe). |
| `build.py` | Renders every scene, joins them, adds the voiceover. |

## Render

```
pip install manim edge-tts numpy scikit-learn
# also needed: ffmpeg and a LaTeX install (MiKTeX or TeX Live) for equations

python tts.py                  # 1. voiceover (needs internet access to Microsoft's TTS service)
python build.py                # 2. full build -> out/linear_regression.mp4
python build.py --preview      # optional fast 854x480 check
python build.py --scenes scene4   # re-render a single scene, then re-join
```

Run `tts.py` BEFORE the final `build.py`. Each scene's length is
`max(narration length + 0.8 s, target)`, and the picture waits for the narration
using sentence cues (`wait_until("...")`), so voice and animation stay in step
with the real audio. If you change the narration text, run `tts.py` again, then
re-render.

## How synchronization works

`TimedScene.cue(phrase)` estimates when a sentence starts from its word position
within the scene's narration and the real audio length. `wait_until(phrase)`
holds the picture until then. Each scene's audio starts at the scene's first
frame and is padded with silence to the scene's end, so audio and video always
line up at scene boundaries.

## Notes

- All on-screen code matches the brief, character for character.
- The scatter plot, fitted line, residual lines, squared-residual total,
  coefficient, intercept and predicted price all come from the actual seeded data
  and the actual `LinearRegression` model.
- No non-ASCII characters appear in any source file.
