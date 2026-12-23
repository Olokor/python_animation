"""Reproducible synthetic house data and fitted KNN / Logistic Regression models.
All monetary values are in US dollars (USD), not naira.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import mean_absolute_error, accuracy_score, roc_auc_score

SEED = 42
OUT = Path(__file__).resolve().parent / "assets"
OUT.mkdir(exist_ok=True)
FEATURES = ["area_m2", "bedrooms", "distance_to_city_km"]


def build_data(n=500, seed=SEED):
    rng = np.random.default_rng(seed)
    area = rng.integers(45, 281, size=n)
    bedrooms = np.clip(np.rint(area / 42 + rng.normal(0, 0.8, n)), 1, 6).astype(int)
    distance = np.clip(rng.gamma(shape=2.0, scale=4.0, size=n), 0.2, 28)
    # USD price scale: typical synthetic examples range from tens to hundreds of thousands.
    price = (35000 + area * 1050 + bedrooms * 9500 - distance * 1850
             + rng.normal(0, 26000, n))
    price = np.clip(price, 35000, None)
    # Sale likelihood is influenced by price, area, and distance, with substantial noise.
    logit = (0.35 + 0.018 * (area - 150) - 0.000012 * (price - 200000)
             - 0.095 * (distance - 8) + rng.normal(0, 1.0, n))
    prob = 1 / (1 + np.exp(-logit))
    sold = rng.binomial(1, prob)
    return pd.DataFrame({
        "area_m2": area,
        "bedrooms": bedrooms,
        "distance_to_city_km": np.round(distance, 2),
        "house_price_usd": np.round(price, 2),
        "sold_within_30_days": sold,
    })


def fit_models(df):
    X = df[FEATURES]
    y_price = df["house_price_usd"]
    y_sold = df["sold_within_30_days"]
    X_train, X_test, yp_train, yp_test, ys_train, ys_test = train_test_split(
        X, y_price, y_sold, test_size=0.2, random_state=SEED, stratify=y_sold
    )
    knn = make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=5))
    logistic = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=SEED))
    knn.fit(X_train, yp_train)
    logistic.fit(X_train, ys_train)
    metrics = {
        "knn_test_mae_usd": float(mean_absolute_error(yp_test, knn.predict(X_test))),
        "logistic_test_accuracy": float(accuracy_score(ys_test, logistic.predict(X_test))),
        "logistic_test_roc_auc": float(roc_auc_score(ys_test, logistic.predict_proba(X_test)[:, 1])),
    }
    query = pd.DataFrame([{"area_m2": 120, "bedrooms": 3, "distance_to_city_km": 6.0}])[FEATURES]
    query_neighbors = knn.named_steps["kneighborsregressor"]
    # Use the fitted pipeline's transformed query and training matrix to obtain actual neighbor IDs.
    scaler = knn.named_steps["standardscaler"]
    train_scaled = scaler.transform(X_train)
    query_scaled = scaler.transform(query)
    from sklearn.metrics import pairwise_distances
    distances = pairwise_distances(query_scaled, train_scaled)[0]
    idx = np.argsort(distances)[:5]
    neighbor_prices = yp_train.iloc[idx].to_numpy(dtype=float)
    result = {
        "query": {"area_m2": 120, "bedrooms": 3, "distance_to_city_km": 6.0},
        "knn_neighbor_prices_usd": [float(x) for x in neighbor_prices],
        "knn_prediction_usd": float(knn.predict(query)[0]),
        "logistic_probability": float(logistic.predict_proba(query)[0, 1]),
        "logistic_class_at_0_5": int(logistic.predict(query)[0]),
        "metrics": metrics,
    }
    return knn, logistic, (X_train, X_test, yp_train, yp_test, ys_train, ys_test), result


def main():
    df = build_data()
    knn, logistic, split, result = fit_models(df)
    df.to_csv(OUT / "synthetic_houses_500.csv", index=False)
    (OUT / "computed_results.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    df[FEATURES + ["house_price_usd"]].corr().to_csv(OUT / "feature_correlations.csv")
    print(f"Created {len(df)} synthetic records. All currency is USD.")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
