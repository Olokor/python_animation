"""Fits both models on TRAIN data only and exposes every number the video displays."""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import mean_absolute_error, roc_auc_score
from data_gen import make_dataset, SEED

REG_FEATURES = ["area_m2", "bedrooms", "distance_to_city_km"]
REG_TARGET = "house_price_thousands_usd"
CLF_FEATURES = ["house_price_thousands_usd", "distance_to_city_km"]
CLF_TARGET = "sold_within_30_days"

QUERY_REG = dict(area_m2=120.0, bedrooms=3, distance_to_city_km=8.0)
QUERY_CLF = dict(house_price_thousands_usd=330.0, distance_to_city_km=8.0)
K = 5


def _gd_snapshots(Xs, y, iters=(0, 10, 30, 100, 300, 1000), lr=0.1):
    """Plain gradient descent on standardized features, to ANIMATE training.
    Returns a list of (iteration, w, b, loss)."""
    w = np.array([0.6, 0.6])
    b = 0.0
    snaps = []
    for it in range(max(iters) + 1):
        z = Xs @ w + b
        p = 1 / (1 + np.exp(-z))
        if it in iters:
            loss = -np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12))
            snaps.append((it, w.copy(), float(b), float(loss)))
        w = w - lr * (Xs.T @ (p - y)) / len(y)
        b = b - lr * np.mean(p - y)
    return snaps


def fit_all():
    df = make_dataset()
    R = {"df": df}

    # ---------------- KNN regression ----------------
    Xr, yr = df[REG_FEATURES], df[REG_TARGET]
    Xr_tr, Xr_te, yr_tr, yr_te = train_test_split(Xr, yr, test_size=0.2, random_state=SEED)
    knn = make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=K))
    knn.fit(Xr_tr, yr_tr)
    R.update(Xr_tr=Xr_tr, yr_tr=yr_tr, mae=float(mean_absolute_error(yr_te, knn.predict(Xr_te))))

    q = pd.DataFrame([QUERY_REG])[REG_FEATURES]
    scaler, reg = knn[0], knn[-1]
    qs = scaler.transform(q)
    dists, idx = reg.kneighbors(qs, n_neighbors=25)
    dists, idx = dists[0], idx[0]
    ytr = yr_tr.values
    R["nbr_idx"] = idx                      # positions inside the training set, nearest first
    R["nbr_dist"] = dists
    R["pred_knn"] = float(knn.predict(q)[0])
    R["pred_by_k"] = {k: float(ytr[idx[:k]].mean()) for k in (1, 5, 25)}
    assert abs(R["pred_by_k"][5] - R["pred_knn"]) < 1e-6
    R["scaler_mean"], R["scaler_std"] = scaler.mean_, scaler.scale_

    # sweep: area varies, bedrooms and distance fixed at the query values
    grid = np.linspace(50, 300, 120)
    sw = pd.DataFrame({"area_m2": grid,
                       "bedrooms": QUERY_REG["bedrooms"],
                       "distance_to_city_km": QUERY_REG["distance_to_city_km"]})[REG_FEATURES]
    R["sweep_x"], R["sweep_y"] = grid, knn.predict(sw)

    # ---------------- Logistic regression ----------------
    Xc, yc = df[CLF_FEATURES], df[CLF_TARGET]
    Xc_tr, Xc_te, yc_tr, yc_te = train_test_split(
        Xc, yc, test_size=0.2, random_state=SEED, stratify=yc)
    logi = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    logi.fit(Xc_tr, yc_tr)
    R.update(Xc_tr=Xc_tr, yc_tr=yc_tr,
             auc=float(roc_auc_score(yc_te, logi.predict_proba(Xc_te)[:, 1])))
    qc = pd.DataFrame([QUERY_CLF])[CLF_FEATURES]
    R["prob_sold"] = float(logi.predict_proba(qc)[0, 1])
    R["class_sold"] = int(R["prob_sold"] >= 0.5)

    # boundary in ORIGINAL units: c0 + c_price*price + c_dist*dist = 0
    sc, lr = logi[0], logi[-1]
    w, b = lr.coef_[0], float(lr.intercept_[0])
    mu, sd = sc.mean_, sc.scale_
    R["coef_orig"] = (b - np.sum(w * mu / sd), w[0] / sd[0], w[1] / sd[1])  # (c0, c_price, c_dist)
    R["coef_std"] = (b, w[0], w[1])

    # gradient-descent snapshots (illustrative) on the same standardized training data
    Xs = sc.transform(Xc_tr)
    R["gd"] = _gd_snapshots(Xs, yc_tr.values.astype(float))
    R["gd_scaler"] = (mu, sd)
    return R


def usd(v):
    """Format thousands of dollars: 412.3 -> '$412K'."""
    return f"${v:,.0f}K"


if __name__ == "__main__":
    R = fit_all()
    df = R["df"]
    print("class balance:", df[CLF_TARGET].mean().round(3))
    print("KNN pred for query:", usd(R["pred_knn"]), R["pred_by_k"])
    print("neighbor prices:", R["yr_tr"].values[R["nbr_idx"][:5]])
    print("MAE:", round(R["mae"], 1), " AUC:", round(R["auc"], 3))
    print("P(sold) query:", round(R["prob_sold"], 3), "class", R["class_sold"])
    print("coef orig:", R["coef_orig"])
    for it, w, b, l in R["gd"]:
        print(it, w.round(3), round(b, 3), round(l, 4))
    print(df.corr().round(2))
