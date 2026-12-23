"""Reproducible synthetic dataset: 500 house records (educational data, NOT real market data).
Currency: US dollars. Prices are stored in thousands of dollars (e.g. 330.0 means $330,000)."""
import numpy as np
import pandas as pd

SEED = 42
N_HOUSES = 500


def make_dataset(n=N_HOUSES, seed=SEED):
    rng = np.random.default_rng(seed)
    area = np.clip(rng.normal(130, 45, n), 45, 320)
    bedrooms = np.clip(np.round(area / 45 + rng.normal(0, 0.7, n)), 1, 6).astype(int)
    dist = np.clip(rng.gamma(4.0, 3.0, n), 0.5, 40.0)

    fair = 40 + 2.1 * area + 18 * bedrooms - 4.5 * dist
    price = np.clip(fair + rng.normal(0, 35, n), 60, None)

    # Houses priced above their "fair" value and far from the city sell more slowly.
    overpriced = price - fair
    logit = 0.5 - 0.010 * (price - 310) - 0.15 * (dist - 10) - 0.01 * overpriced
    p_sold = 1.0 / (1.0 + np.exp(-logit))
    sold = (rng.random(n) < p_sold).astype(int)  # Bernoulli draw keeps classes overlapping

    return pd.DataFrame({
        "area_m2": area.round(1),
        "bedrooms": bedrooms,
        "distance_to_city_km": dist.round(1),
        "house_price_thousands_usd": price.round(1),
        "sold_within_30_days": sold,
    })


if __name__ == "__main__":
    df = make_dataset()
    df.to_csv("houses_synthetic.csv", index=False)
    print(df.describe().round(2))
    print("Share sold within 30 days:", df.sold_within_30_days.mean().round(3))
