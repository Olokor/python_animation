# KNN Regression vs Logistic Regression — complete landscape lesson

This version restores the detailed teaching sequence from the original storyboard while keeping the requested 16:9 landscape format and the supplied Edge TTS speech service.

## What the video covers

1. Hook: predict the price of a new house from examples.
2. A scatter plot of all 500 synthetic houses, area vs. price, with USD labels.
3. Four-feature correlation heatmap and the reminder that correlation is not causation.
4. KNN intuition: what **K** means, animated links to the five nearest points, and the explicitly displayed **Euclidean distance formula**: `d(x,y) = √(Σ(xᵢ − yᵢ)²)`. Narration explains subtracting each feature, squaring the differences, summing them, and taking the square root. Features are standardized first because area, bedrooms, and distance use different scales.
5. A comparison of **K = 1, 5, and 25**, using the same example query.
6. A five-neighbor table showing area, bedrooms, distance, standardized Euclidean distance, and observed price. The video distinguishes the Euclidean distance formula (used to choose neighbors) from the KNN regression mean formula (used to predict the price), then displays the mean formula and numeric calculation.
7. The KNN code appears immediately after the core KNN prediction explanation, with a small scatter plot and highlighted `n_neighbors`, `fit`, and `predict` lines.
8. An animated `fit()` vs. `predict()` illustration and the feature-scaling formula.
9. Logistic Regression starts with an animated scatter plot of **sold within 30 days** vs. **not sold within 30 days** examples.
10. The linear score and sigmoid probability formulas, plus a moving point on the sigmoid curve.
11. An animated decision boundary, gradient-descent snapshots, logistic loss formula and loss values, then the fitted model boundary with probability 0.25, 0.50, and 0.75 contours. The classifier uses distance to the city and house price, matching the original distance-versus-price plot.
12. The example house probability, the 0.5 classification threshold, and the warning that a probability is not a guarantee.
13. Logistic Regression Python code beside a mini class scatter plot, with `fit()` and `predict_proba()` highlighted.
14. Model comparison, test metrics, recap, and closing.

KNN regression uses area, bedrooms, and distance to estimate price. Logistic Regression uses distance to the city and house price to estimate whether the house sells within 30 days, matching the original code structure. All prices are in **US dollars**. The 500 house records are synthetic teaching data, not real market records.

## Voice

The project uses the provided `EdgeTTSService` with `en-US-GuyNeural`, an American male voice, rate `+5%`, and volume `+0%`. There is no silent voice fallback: speech-synthesis failures raise an error. Edge TTS requires internet access when narration is not already cached.

## Install and render on Windows PowerShell

From this folder:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python data_and_models.py
manim -pqh render_video.py KNNvsLogistic
```

If PowerShell blocks virtual-environment activation, use the environment's Python directly instead, or adjust the execution policy for your user account according to your organization's rules.

## Install and render on Linux

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python data_and_models.py
manim -pqh render_video.py KNNvsLogistic
```

The script sets the frame to 1920×1080 at 30 fps (16:9). Do not add a portrait `-r 1080,1920` override.

## Notes

- Manim and Manim Voiceover must be installed for rendering. This environment did not have those packages, so the final animation has not been rendered or visually inspected here.
- `data_and_models.py` recreates the reproducible synthetic dataset and the model outputs under `assets/`.
