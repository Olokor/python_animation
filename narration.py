"""All spoken text. Numbers come from the fitted models, never typed by hand.
Run `python narration.py` to export narration_plan.md (segment id, timing target, text, visual, cue)."""
from models import fit_all, QUERY_REG, QUERY_CLF


def build_narration(R):
    q = QUERY_REG
    pred = round(R["pred_knn"])
    mae = round(R["mae"])
    auc = f"{R['auc']:.2f}"
    prob = round(R["prob_sold"] * 100)
    cls = R["class_sold"]
    area, beds, dist = int(q["area_m2"]), int(q["bedrooms"]), q["distance_to_city_km"]
    dist = f"{dist:g}"
    cprice = int(QUERY_CLF["house_price_thousands_usd"])
    cdist = f"{QUERY_CLF['distance_to_city_km']:g}"
    return {
        "S1a": "How can a computer learn from hundreds of houses, and make a reasonable prediction about a house it has never seen?",
        "S1b": f"Meet a new house: {area} square metres, {beds} bedrooms, {dist} kilometres from the city. Its price is a mystery. The computer must learn from examples.",
        "S2a": "This is supervised learning: we learn from examples with known answers. These are 500 synthetic houses, made for teaching, not real market data.",
        "S2b": "Each dot is a house. Bigger houses tend to cost more, but look at the spread. These two have nearly the same area, yet very different prices.",
        "S2c": "Price also depends on bedrooms and distance. This heatmap shows how features move together, but correlation does not mean causation.",
        "S3a": "Let's start with K-Nearest Neighbors. To estimate a price, look at the most similar houses. KNN measures distance, then picks the closest ones.",
        "S3b": "K is the number of neighbors we consider. Small K follows individual houses and can be jumpy. Large K smooths across many houses, but blurs local detail.",
        "S4a": f"Now KNN regression. Our query house has {area} square metres, {beds} bedrooms, and sits {dist} kilometres out. We measure its distance to every training house.",
        "S4b": "Here are the five nearest neighbors, with their observed prices.",
        "S4c": f"The prediction is their average: add the prices, divide by K. That gives about {pred} thousand dollars. Other versions weight closer neighbors more.",
        "S4d": "Slide the query along the area axis, and the prediction steps up and down as its nearest neighbors change.",
        "S5a": "Here is a surprise. KNN does not learn an equation. It stores the training examples, and does its work when a new house arrives.",
        "S5b": "Because distance mixes units like metres and kilometres, we standardize features first, using training data only.",
        "S6a": "Now, will a house sell within 30 days? The answer is zero or one. Logistic Regression handles this, and despite its name, it is a classification algorithm.",
        "S6b": "It combines features into a score called z. The sigmoid curve then squeezes that score into a probability between zero and one.",
        "S7a": "Green houses sold within 30 days; pink ones did not. Outcomes overlap, because real data is noisy. The model seeks the boundary where probability is one half.",
        "S7b": "In training, the coefficients are adjusted to make the observed outcomes more likely, which means reducing this loss. Watch the boundary settle.",
        "S7c": f"For a house priced at {cprice} thousand dollars, {cdist} kilometres out, the model gives a {prob} percent chance of selling. At the default threshold of one half, we predict class {cls}. You can change that threshold.",
        "S8a": "Now the code. KNN is a pipeline: a scaler, then a KNN regressor. The argument n neighbors equals five sets K.",
        "S8b": "Fit builds no coefficients. It stores the scaled training houses. Predict then finds neighbors and averages them.",
        "S8c": "Logistic Regression follows the same pattern: scale, then fit. Max iter just allows enough optimization steps.",
        "S8d": "Predict proba returns class probabilities. The second column is class one, the chance of selling.",
        "S9a": "Different tasks: a price, versus a sale.",
        "S9b": "KNN gives a number. Logistic Regression gives a probability and a class.",
        "S9c": "KNN uses nearby houses. Logistic Regression uses a score and a sigmoid.",
        "S9d": "KNN keeps examples. Logistic Regression fits coefficients.",
        "S9e": "You choose K for KNN; regularization and a threshold for Logistic Regression.",
        "S9f": "KNN captures local patterns. Logistic Regression is fast and interpretable.",
        "S9g": "KNN can be slow and scale-sensitive. Logistic Regression has a linear boundary.",
        "S9h": f"On held-out houses, KNN has a mean absolute error of {mae} thousand dollars, and the sale model an ROC AUC of {auc}. Different tasks, so never compare them directly.",
        "S10a": "Recap. KNN asks: which training examples are closest? Logistic Regression asks: what probability does the fitted model assign?",
        "S10b": "Machine learning is not magic. It is learning patterns from examples. Understand the data, the model, and what its prediction actually means.",
    }


PLAN = [
    ("S1a", "0:00-0:07", "Question types on screen", "-", "Write(question) over 60% of audio"),
    ("S1b", "0:07-0:17", "House icon appears; area, beds, distance, then yellow Price: ?", "-", "LaggedStart info lines"),
    ("S2a", "0:17-0:25", "Scatter axes fade in; 'synthetic data' badge", "-", "axes at 20%"),
    ("S2b", "0:25-0:34", "500 dots appear; two same-area houses get tagged", "-", "dots 45%, tags 35%"),
    ("S2c", "0:34-0:42", "Correlation heatmap fills row by row", "-", "rows LaggedStart"),
    ("S3a", "0:42-0:50", "Training points, yellow query guide, 5 green rings one by one", "-", "rings last 30%"),
    ("S3b", "0:50-0:59", "K=1 ring, then K=5, then K=25 blue rings with predictions", "-", "three equal beats"),
    ("S4a", "0:59-1:07", "Table: query row, then 5 neighbors with distances", "-", "rows LaggedStart"),
    ("S4b", "1:07-1:11", "Price column revealed and highlighted", "-", "price cells LaggedStart"),
    ("S4c", "1:11-1:20", "Average formula, numbers, computed prediction", "y_hat = (1/K) sum y_i", "formula 25%, sum 25%, result 30%"),
    ("S4d", "1:20-1:27", "Dot slides along area axis drawing the KNN prediction curve", "-", "curve and dot share run_time"),
    ("S5a", "1:27-1:35", "Training points fly into a stored set; query star arrives", "-", "dots 50%, query 30%"),
    ("S5b", "1:35-1:41", "Area and distance bars shrink to the same scale", "z = (x - mean) / std", "bars morph at 50%"),
    ("S6a", "1:41-1:50", "Question, then chips: 0 = No, 1 = Yes", "-", "chips at 50%"),
    ("S6b", "1:50-1:58", "z equation, sigmoid equation, sigmoid curve, moving dot", "z = b0 + b1 x1 + ... ; P = 1/(1+e^-z)", "eq 30%, curve 30%, dot 20%"),
    ("S7a", "1:58-2:07", "Green/pink points; first (untrained) boundary", "-", "points 45%, boundary 30%"),
    ("S7b", "2:07-2:15", "Loss formula; boundary morphs through training snapshots", "binary cross-entropy", "5 snapshots, 55% of audio"),
    ("S7c", "2:15-2:27", "New house star, probability meter, 0.5 threshold", "-", "meter 40%"),
    ("S8a", "2:27-2:35", "Split screen: KNN code left, plot right; pipeline lines highlighted", "make_pipeline(...)", "highlight 4-7 then 6"),
    ("S8b", "2:35-2:42", "fit and predict lines highlighted; training dots pulse", "knn.fit / knn.predict", "highlight 8 then 9"),
    ("S8c", "2:42-2:49", "Logistic code swaps in; scale/fit lines highlighted", "LogisticRegression(max_iter=1000)", "highlight 4-7, 8"),
    ("S8d", "2:49-2:56", "predict_proba line highlighted; query star and p", "predict_proba(X_test)[:, 1]", "highlight 9"),
    ("S9a-g", "2:56-3:35", "Comparison table, one row per sentence", "-", "one voiceover per row"),
    ("S9h", "3:35-3:43", "Held-out metrics from the real models", "MAE, ROC-AUC", "metrics panel fade-in"),
    ("S10a", "3:43-3:51", "Two plots side by side, each running its prediction", "-", "rings / star"),
    ("S10b", "3:51-4:00", "Closing line, then title card", "-", "title after audio"),
]


if __name__ == "__main__":
    N = build_narration(fit_all())
    lines = ["# Narration plan (times are targets; real timing comes from the audio)\n",
             "| ID | Target | Spoken text | Visual | Equation / code | Sync cue |", "|---|---|---|---|---|---|"]
    for sid, t, vis, eq, cue in PLAN:
        text = N[sid] if sid in N else " ".join(N[k] for k in N if k.startswith("S9") and k != "S9h")
        lines.append(f"| {sid} | {t} | {text} | {vis} | {eq} | {cue} |")
    open("narration_plan.md", "w").write("\n".join(lines) + "\n")
    words = sum(len(v.split()) for v in N.values())
    print("segments:", len(N), " words:", words, " approx seconds at 2.8 words/s:", round(words / 2.8))
