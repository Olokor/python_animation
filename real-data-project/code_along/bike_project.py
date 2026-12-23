"""
BUILD YOUR FIRST MACHINE LEARNING PROJECT WITH REAL DATA  -  The Code Artist
The full code of the video, step by step.

1. Put day.csv in the same folder as this file. Get it here (Bike Sharing, UCI):
   https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset   (Download, unzip, take day.csv)
2. python -m pip install pandas scikit-learn
3. python bike_project.py
Your numbers may differ from the video by a bike or two. That is normal.

Data: Fanaee-T, H. (2013). Bike Sharing. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894  (CC BY 4.0)
"""
import warnings
warnings.filterwarnings("ignore")      # keeps the screen tidy


# ---------------------------------------------------------------- STEP 1: Load the data
print("\nSTEP 1: Load the data")
import pandas as pd

days = pd.read_csv("day.csv")
print(days.shape)
print(days[["dteday", "temp", "hum", "cnt"]].head(3))


# ---------------------------------------------------------------- STEP 2: Turn the squeezed numbers back into normal units
print("\nSTEP 2: Turn the squeezed numbers back into normal units")
days["temp"]     = days["temp"] * 47 - 8
days["feels"]    = days["atemp"] * 66 - 16
days["humidity"] = days["hum"] * 100
days["wind"]     = days["windspeed"] * 67

print(days["temp"].head(3).round(1).tolist())


# ---------------------------------------------------------------- STEP 3: Look for numbers that cannot be true
print("\nSTEP 3: Look for numbers that cannot be true")
print(days[["humidity", "cnt"]].agg(["min", "max"]).round(0))

gap = (days["temp"] - days["feels"]).abs()
row = gap.idxmax()                  # the strangest day
strange = days.loc[[row], ["dteday", "temp", "feels"]]
print(strange.round().to_string(index=False))


# ---------------------------------------------------------------- STEP 4: Repair the two broken numbers
print("\nSTEP 4: Repair the two broken numbers")
days.loc[days["humidity"] == 0, "humidity"] = None
days.loc[gap > 15, "feels"] = None

cols = ["humidity", "feels"]
days[cols] = days[cols].interpolate()     # halfway between
print(days.loc[[68, 594], cols].round(1))


# ---------------------------------------------------------------- STEP 5: Hide the final exam
print("\nSTEP 5: Hide the final exam")
from sklearn.model_selection import train_test_split

train, test = train_test_split(days, test_size=0.2,
                               random_state=42)
print(len(train), "days to learn from")
print(len(test), "days in the envelope")


# ---------------------------------------------------------------- STEP 6: The practice exam, and the lazy guesser
print("\nSTEP 6: The practice exam, and the lazy guesser")
from sklearn.model_selection import KFold, cross_val_score
from sklearn.dummy import DummyRegressor

piles = KFold(5, shuffle=True, random_state=0)
def exam(model, clues):
    s = cross_val_score(model, train[clues], train["cnt"],
            cv=piles, scoring="neg_mean_absolute_error")
    return round(-s.mean())

print("lazy:", exam(DummyRegressor(), ["temp"]))


# ---------------------------------------------------------------- STEP 7: One clue: temperature
print("\nSTEP 7: One clue: temperature")
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(train[["temp"]], train["cnt"])
print(model.coef_.round(), model.intercept_.round())

print("one clue:", exam(model, ["temp"]))


# ---------------------------------------------------------------- STEP 8: More clues: the year, the humidity and the wind
print("\nSTEP 8: More clues: the year, the humidity and the wind")
two = ["temp", "yr"]
model.fit(train[two], train["cnt"])
print(model.coef_.round(), model.intercept_.round())
print("two clues:", exam(model, two))

four = ["temp", "yr", "humidity", "wind"]
print("four clues:", exam(model, four))


# ---------------------------------------------------------------- STEP 9: Words become switches, 0 or 1
print("\nSTEP 9: Words become switches, 0 or 1")
days["mist"]   = (days["weathersit"] == 2) * 1
days["rain"]   = (days["weathersit"] == 3) * 1
days["spring"] = (days["season"] == 2) * 1
days["summer"] = (days["season"] == 3) * 1
days["autumn"] = (days["season"] == 4) * 1
train, test = train_test_split(days, test_size=0.2,
                   random_state=42)     # same cut as before
clues = four + ["mist", "rain", "spring", "summer",
                "autumn", "workingday", "holiday"]
print("eleven clues:", exam(model, clues))


# ---------------------------------------------------------------- STEP 10: The trap: clues that contain the answer
print("\nSTEP 10: The trap: clues that contain the answer")
trap = ["casual", "registered"]
print("perfect?", exam(model, trap))

total = days["casual"] + days["registered"]
print((total == days["cnt"]).all())


# ---------------------------------------------------------------- STEP 11: A bend: temperature times itself
print("\nSTEP 11: A bend: temperature times itself")
days["temp2"] = days["temp"] * days["temp"]
train, test = train_test_split(days, test_size=0.2,
                               random_state=42)
bent = clues + ["temp2"]
model.fit(train[bent], train["cnt"])
print("with a bend:", exam(model, bent))


# ---------------------------------------------------------------- STEP 12: Every clue times every other clue: too much
print("\nSTEP 12: Every clue times every other clue: too much")
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import (StandardScaler,
                                   PolynomialFeatures)
def mixed(last):
    return make_pipeline(StandardScaler(),
        PolynomialFeatures(3, include_bias=False),
        StandardScaler(), last)

every = clues + ["feels"]
wide = mixed(LinearRegression()).fit(train[every], train["cnt"])
miss = (train["cnt"] - wide.predict(train[every])).abs().mean()
print(wide[-1].n_features_in_, "clues, practice miss", round(miss))
print("on the exam:", exam(wide, every))


# ---------------------------------------------------------------- STEP 13: Ridge: a fee for big numbers
print("\nSTEP 13: Ridge: a fee for big numbers")
from sklearn.linear_model import Ridge

for fee in [1, 10, 100, 1000, 10000]:
    print(fee, exam(mixed(Ridge(alpha=fee)), every))


# ---------------------------------------------------------------- STEP 14: Lasso: throw out the junk
print("\nSTEP 14: Lasso: throw out the junk")
from sklearn.linear_model import Lasso

for fee in [1, 10, 20, 100]:
    print(fee, exam(mixed(Lasso(alpha=fee, max_iter=50000)), every))

lasso = mixed(Lasso(alpha=20, max_iter=50000))
lasso.fit(train[every], train["cnt"])
print("clues kept:", (lasso[-1].coef_ != 0).sum())


# ---------------------------------------------------------------- STEP 15: Twins: temperature and feels-like, in two groups of days
print("\nSTEP 15: Twins: temperature and feels-like, in two groups of days")
from sklearn.linear_model import ElasticNet

def tags(last, seed):             # price tags of the twins
    some = train.sample(120, random_state=seed)
    m = make_pipeline(StandardScaler(), last)
    m.fit(some[every], some["cnt"])
    return m[-1].coef_[[0, -1]].round().astype(int).tolist()

for last in [LinearRegression(), Lasso(alpha=40),
             ElasticNet(alpha=0.1, l1_ratio=0.5)]:
    print(tags(last, 1), tags(last, 6))


# ---------------------------------------------------------------- STEP 16: Elastic Net: both fees
print("\nSTEP 16: Elastic Net: both fees")
net = mixed(ElasticNet(alpha=1, l1_ratio=0.9, max_iter=50000))
print("elastic net:", exam(net, every))


# ---------------------------------------------------------------- STEP 17: Open the envelope. Once.
print("\nSTEP 17: Open the envelope. Once.")
guess = lasso.predict(test[every])
miss = (test["cnt"] - guess).abs()

print("final exam:", round(miss.mean()))
print("R squared:", round(lasso.score(test[every], test["cnt"]), 2))


# ---------------------------------------------------------------- STEP 18: Where does it fail?
print("\nSTEP 18: Where does it fail?")
report = test[["dteday", "cnt"]].copy()
report["guess"] = guess.round()
report["miss"] = miss.round()
worst = report.sort_values("miss", ascending=False)
print(worst.head(3).to_string(index=False))


# ---------------------------------------------------------------- STEP 19: The time test: learn from the past, guess the future
print("\nSTEP 19: The time test: learn from the past, guess the future")
past, future = days[:-92], days[-92:]   # hide 3 months

model = mixed(Lasso(alpha=20, max_iter=50000))
model.fit(past[every], past["cnt"])
miss = (future["cnt"] - model.predict(future[every])).abs()
print("the future:", round(miss.mean()))


# ---------------------------------------------------------------- STEP 20: Use it, and save it
print("\nSTEP 20: Use it, and save it")
import joblib

lasso.fit(days[every], days["cnt"])     # now use every day
joblib.dump(lasso, "bike_model.joblib")

day = dict(temp=22, yr=1, humidity=55, wind=10, mist=0, rain=0,
           spring=0, summer=0, autumn=1, workingday=1,
           holiday=0, feels=22)
tomorrow = pd.DataFrame([day])[every]
print("expect", round(lasso.predict(tomorrow)[0]), "rides")
