# Revised narration and visual storyboard (16:9)

The scene's `speak()` helper starts a narration clip and caps its associated animation at part of the clip duration. The remaining clip time is reserved for viewers to read and understand the visual before the next transition.

1. **Hook** — A new house appears beside three features and an unknown price. Ask how a computer can predict from examples.
2. **Dataset** — Plot 500 synthetic houses as area versus price. State that the data is generated for teaching and show the noisy relationship.
3. **Features** — Show a correlation heatmap for area, bedrooms, distance, and price. Clarify that correlation is not causation.
4. **KNN intuition** — Display a cloud of training examples, mark a query house, and highlight the five nearest points. Define K clearly.
5. **KNN regression** — Reveal five neighbor prices and the model's average prediction, approximately $175,731 for the reproducible example.
6. **Classification task** — Contrast price prediction with estimating whether a house sells within 30 days.
7. **Sigmoid** — Animate a sigmoid curve and explain that scores are mapped to probabilities between zero and one.
8. **Probability and threshold** — Show the fitted model's example probability (about 55.4%) and the illustrative 50% threshold. Emphasize that probability is not a guarantee.
9. **KNN code** — Show a short readable pipeline and explain scaling, `n_neighbors=5`, `fit`, and `predict`.
10. **Logistic Regression code** — Show the pipeline and explain `fit` and `predict_proba`.
11. **Comparison and recap** — Compare outputs and mechanisms; close with the question each algorithm answers.

All money values use US dollars. The 500 records are synthetic. The full video should be rendered in 16:9 landscape using `manim -pqh render_video.py KNNvsLogistic`.
