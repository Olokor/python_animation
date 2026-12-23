# Complete scene-by-scene storyboard

**Format:** 16:9 landscape, 1920×1080, 30 fps. **Voice:** Edge TTS `en-US-GuyNeural` (American male), `+5%` rate, no fallback voice.

1. **Hook:** A new house with area, bedrooms and distance is shown with an unknown price.
2. **Dataset:** Animate 500 synthetic house records on an area-versus-price scatter plot. Explicitly state the records are synthetic and prices are USD.
3. **Feature relationships:** Animate a heatmap for area, bedrooms, distance and price; explain correlation versus causation.
4. **KNN intuition:** Explain that K means the number of nearest examples; animate the query point, distance links and five selected neighbors.
5. **Choosing K:** Compare K=1, K=5 and K=25 estimates, noting sensitivity and smoothing.
6. **KNN regression:** Reveal a table of the five nearest records, including their feature values, scaled distance and observed price. Display `ŷ = (1/K) Σ yᵢ`, substitute the five values, and emphasize the predicted price.
7. **KNN code:** Immediately after the prediction explanation, reveal the imports and full scikit-learn pipeline line by line. Highlight `n_neighbors=5`, `fit`, and `predict` beside a miniature price scatter plot.
8. **Fit and predict:** Animate training examples being stored, then a new query searching the examples.
9. **Feature scaling:** Show raw feature-range bars and `z = (x − μ) / σ`; explain why the scaler is fit on training data only.
10. **Logistic Regression introduction:** As soon as this topic begins, animate a scatter plot of sold-within-30-days and not-sold examples. Explain the classification target and class overlap.
11. **Logistic formulas:** Display the linear score `z = β₀ + β₁x₁ + ⋯ + βₚxₚ` and `P(Y=1 | X) = 1 / (1 + e⁻ᶻ)`. Move a point along the sigmoid while the score and probability update.
12. **Model learning:** Show the 2D decision-boundary slice, holding bedrooms fixed at 3; animate gradient-descent iterations and the logistic loss formula/value. Finish with the fitted scikit-learn boundary and probability 0.25, 0.50 and 0.75 contours.
13. **Probability and threshold:** Show the model's example probability, a 50% threshold and the resulting class. Explain that a threshold is a decision rule and a probability is not a guarantee.
14. **Logistic code:** Reveal imports and the full pipeline beside a mini class scatter plot; highlight `fit()` and `predict_proba()[:, 1]`.
15. **Comparison:** Compare tasks, outputs, mechanisms and test metrics. State that dollar MAE, accuracy and ROC-AUC measure different things and should not be compared directly.
16. **Recap and close:** Revisit the question each model answers and close with the importance of understanding data, models and predictions.


## KNN formula correction
The KNN-neighbor selection section now displays the Euclidean distance formula `d(x,y) = √(Σᵢ₌₁ⁿ (xᵢ − yᵢ)²)` and narrates the subtraction, squaring, summation, and square-root steps. It explicitly notes that the features are standardized first. The later KNN regression section separately displays `ŷ = (1/K) Σᵢ₌₁ᴷ yᵢ`, explaining that this mean formula predicts the output after the nearest neighbors have been selected.
