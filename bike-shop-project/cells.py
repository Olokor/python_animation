"""cells.py - the real notebook of the project, cell by cell. make_notebook.py RUNS it and keeps the output."""
NAME = 'bike_project'
INTRO = '''# My AI Expected 3763 Rides And Got 22
The Code Artist - full beginner project

**Data:** Bike Sharing, UCI Machine Learning Repository (take `day.csv` from the zip)
https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset
Fanaee-T, H. (2013). https://doi.org/10.24432/C5W894 - licence CC BY 4.0

**Google Colab:** click the folder icon on the left and drop `day.csv` in there. **On your computer:** put it next to this notebook.
Your numbers may differ from the video by a ride or two. That is normal.'''
CELLS = [
('load', '1. Open the file', '''
import pandas as pd

days = pd.read_csv("day.csv")
''', ''),
('oops', None, 'day.head()', 'oops'),
('head', None, 'days[["dteday", "temp", "hum", "cnt"]].head()', ''),
('shape', None, 'days.shape', ''),
('units', '2. Back to real degrees', '''
days["temp"] = days["temp"] * 47 - 8
days["feels"] = days["atemp"] * 66 - 16
days["humidity"] = days["hum"] * 100
days["wind"] = days["windspeed"] * 67
days["temp"].head(3).round().tolist()
''', ''),
('minmax', '3. Hunt for broken numbers', '''
cols = ["temp", "humidity", "wind", "cnt"]
days[cols].agg(["min", "max"]).round()
''', ''),
('gap', None, '''
gap = (days["temp"] - days["feels"]).abs()
row = gap.idxmax()
days.loc[[row], ["dteday", "temp", "feels"]].round()
''', ''),
('fix', None, '''
days.loc[days["humidity"] == 0, "humidity"] = None
days.loc[gap > 15, "feels"] = None

cols = ["humidity", "feels"]
days[cols] = days[cols].interpolate()
days.loc[[68, 594], cols].round()
''', ''),
('plot', '4. Look at a picture', 'days.plot.scatter("temp", "cnt")', ''),
('split', '5. Hide the final exam', '''
from sklearn.model_selection import train_test_split

train, test = train_test_split(days, test_size=0.2,
                               random_state=42)
print(len(train), "to learn,", len(test), "in the envelope")
''', ''),
('exam', '6. The practice exam', '''
from sklearn.model_selection import KFold, cross_val_score
piles = KFold(5, shuffle=True, random_state=0)

def exam(model, clues):
    score = cross_val_score(model, train[clues],
               train["cnt"], cv=piles,
               scoring="neg_mean_absolute_error")
    return round(-score.mean())
''', ''),
('lazy', None, '''
from sklearn.dummy import DummyRegressor

exam(DummyRegressor(), ["temp"])
''', ''),
('fit', '7. One clue: the temperature', '''
from sklearn.linear_model import LinearRegression

line = LinearRegression()
line.fit(train[["temp"]], train["cnt"])
print(line.intercept_.round(), line.coef_.round())
''', ''),
('one', None, 'exam(line, ["temp"])', ''),
('two', '8. More clues', 'exam(line, ["temp", "yr"])', ''),
('four', None, '''
four = ["temp", "yr", "humidity", "wind"]
exam(line, four)
''', ''),
('switch', '9. Words become switches', '''
days["mist"] = (days["weathersit"] == 2) * 1
days["rain"] = (days["weathersit"] == 3) * 1
days["spring"] = (days["season"] == 2) * 1
days["summer"] = (days["season"] == 3) * 1
days["autumn"] = (days["season"] == 4) * 1
train, test = train_test_split(days, test_size=0.2,
                               random_state=42)
''', ''),
('eleven', None, '''
clues = four + ["mist", "rain", "spring", "summer",
                "autumn", "workingday", "holiday"]
exam(line, clues)
''', ''),
('leak', '10. The trap', 'exam(line, ["casual", "registered"])', ''),
('bend', '11. A line that bends', '''
train["temp2"] = train["temp"] * train["temp"]
exam(line, clues + ["temp2"])
''', ''),
('wide', '12. Every clue times every other clue', '''
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import (StandardScaler,
                                   PolynomialFeatures)
def mix(last):
    return make_pipeline(StandardScaler(),
        PolynomialFeatures(3, include_bias=False),
        StandardScaler(), last)

every = clues + ["feels"]
greedy = mix(LinearRegression())
greedy.fit(train[every], train["cnt"])
miss = (train["cnt"] - greedy.predict(train[every])).abs()
print(greedy[-1].n_features_in_, "clues, miss", round(miss.mean()))
''', ''),
('wexam', None, 'exam(greedy, every)', ''),
('ridge', '13. Ridge: a fee for big numbers', '''
from sklearn.linear_model import Ridge

for fee in [1, 10, 100, 1000]:
    print(fee, exam(mix(Ridge(fee)), every))
''', ''),
('lasso', '14. Lasso: throw out the junk', '''
from sklearn.linear_model import Lasso

lasso = mix(Lasso(20, max_iter=50000))
exam(lasso, every)
''', ''),
('kept', None, '''
lasso.fit(train[every], train["cnt"])
print((lasso[-1].coef_ != 0).sum(), "clues left")
''', ''),
('net', '15. Elastic Net: both fees', '''
from sklearn.linear_model import ElasticNet

net = mix(ElasticNet(alpha=1, l1_ratio=0.9, max_iter=50000))
exam(net, every)
''', ''),
('final', '16. Open the envelope. Once.', '''
guess = lasso.predict(test[every])
miss = (test["cnt"] - guess).abs()
print("final exam:", round(miss.mean()))
print("R squared:", round(lasso.score(test[every], test["cnt"]), 2))
''', ''),
('worst', '17. The worst mistakes', '''
report = test[["dteday", "cnt"]].copy()
report["guess"] = guess.round()
report["miss"] = miss.round()
report.sort_values("miss", ascending=False).head(3)
''', ''),
('future', '18. Guess the future', '''
past, future = days[:-92], days[-92:]
lasso.fit(past[every], past["cnt"])
miss = (future["cnt"] - lasso.predict(future[every])).abs()
round(miss.mean())
''', ''),
('use', '19. Use it', '''
lasso.fit(days[every], days["cnt"])

day = dict(temp=22, yr=1, humidity=55, wind=10, mist=0,
           rain=0, spring=0, summer=0, autumn=1,
           workingday=1, holiday=0, feels=22)
tomorrow = pd.DataFrame([day])[every]
print("expect", lasso.predict(tomorrow).round(), "rides")
''', ''),
('save', None, '''
import joblib
joblib.dump(lasso, "bike_model.joblib")
''', ''),
]
EXTRA = 'print("ok")'
