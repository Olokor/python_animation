"""cells.py - the real notebook of the project, cell by cell. make_notebook.py RUNS it and keeps the output."""
NAME = 'car_project'
INTRO = '''# I Built An AI To Catch Overpriced Cars
The Code Artist - full beginner project

**Data:** 100,000 UK Used Car Data set (file `ford.csv`), Kaggle, licence CC0 Public Domain
https://www.kaggle.com/datasets/adityadesai13/used-car-dataset-ford-and-mercedes

**Google Colab:** click the folder icon on the left and drop `ford.csv` in there. **On your computer:** put it next to this notebook.
Your numbers may differ from the video by a pound or two. That is normal.'''
CELLS = [
('load', '1. Open the file', '''
import pandas as pd

cars = pd.read_csv("ford.csv")
''', ''),
('head', None, 'cars.head()', ''),
('shape', None, 'cars.shape', ''),
('minmax', '2. Look for impossible cars', '''
cols = ["year", "price", "mileage", "engineSize"]
cars[cols].agg(["min", "max"])
''', ''),
('zero', None, 'print((cars["engineSize"] == 0).sum())', ''),
('clean', None, '''
cars = cars[cars["year"] <= 2020]
cars = cars[cars["engineSize"] > 0]
cars = cars.drop_duplicates()
len(cars)
''', ''),
('age', '3. How old is it?', '''
cars["age"] = 2020 - cars["year"]
cars.plot.scatter("age", "price")
''', ''),
('split', '4. Hide the final exam', '''
from sklearn.model_selection import train_test_split

train, test = train_test_split(cars, test_size=0.2,
                               random_state=42)
print(len(train), "to learn,", len(test), "in the envelope")
''', ''),
('exam', '5. The practice exam', '''
from sklearn.model_selection import KFold, cross_val_score
piles = KFold(5, shuffle=True, random_state=0)

def exam(model, clues):
    score = cross_val_score(model, train[clues],
               train["price"], cv=piles,
               scoring="neg_mean_absolute_error")
    return round(-score.mean())
''', ''),
('lazy', None, '''
from sklearn.dummy import DummyRegressor

exam(DummyRegressor(), ["age"])
''', ''),
('fit', '6. One clue: the age', '''
from sklearn.linear_model import LinearRegression

line = LinearRegression()
line.fit(train[["age"]], train["price"])
print(line.intercept_.round(), line.coef_.round())
''', ''),
('one', None, 'exam(line, ["age"])', ''),
('oops', None, 'exam(line, ["age", "Mileage"])', 'oops'),
('two', '7. Two clues: age and mileage', 'exam(line, ["age", "mileage"])', ''),
('three', '8. Three clues: and the engine', '''
clues = ["age", "mileage", "engineSize"]
exam(line, clues)
''', ''),
('switch', '9. Words become switches', '''
words = ["model", "fuelType", "transmission"]
switches = pd.get_dummies(cars[words], dtype=int)
cars = cars.join(switches)
train, test = train_test_split(cars, test_size=0.2,
                               random_state=42)
names = ["model_ Fiesta", "model_ Focus", "model_ Mustang"]
train[names].head(4)
''', ''),
('switch2', None, '''
clues = clues + list(switches.columns)
exam(line, clues)
''', ''),
('bend', '10. A line that bends', '''
train["age2"] = train["age"] * train["age"]
exam(line, clues + ["age2"])
''', ''),
('greedy', '11. The robot and his 200 cars', '''
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import (StandardScaler,
                                   PolynomialFeatures)
def mix(last, up_to):
    return make_pipeline(StandardScaler(),
        PolynomialFeatures(up_to, include_bias=False),
        StandardScaler(), last)

mine = train.sample(200, random_state=1)
five = ["age", "mileage", "engineSize", "mpg", "tax"]
def miss(model, table):
    guess = model.predict(table[five])
    return round((table["price"] - guess).abs().mean())

robot = mix(LinearRegression(), 3)
robot.fit(mine[five], mine["price"])
print("my 200 cars:", miss(robot, mine))
''', ''),
('newcars', None, '''
others = train.drop(mine.index)      # cars he never saw
print("other cars:", miss(robot, others))
''', ''),
('fees', '12. Three kinds of fee', '''
from sklearn.linear_model import Ridge, Lasso, ElasticNet

for fee in [Ridge(10), Lasso(50, max_iter=50000),
            ElasticNet(alpha=0.1, max_iter=50000)]:
    model = mix(fee, 3).fit(mine[five], mine["price"])
    print(type(fee).__name__, miss(model, others))
''', ''),
('all', '13. All the cars, every pair of clues', '''
best = mix(Ridge(10), 2)
exam(best, clues)
''', ''),
('final', '14. Open the envelope. Once.', '''
best.fit(train[clues], train["price"])
guess = best.predict(test[clues])
miss_each = (test["price"] - guess).abs()
print("final exam:", round(miss_each.mean()))
print("R squared:", round(best.score(test[clues], test["price"]), 2))
''', ''),
('two_cars', '15. The red car and the blue car', '''
two = test.loc[[9065, 9601]]
answer = two[["model", "year", "mileage", "price"]].copy()
answer["fair price"] = best.predict(two[clues]).round()
answer
''', ''),
('worst', '16. Where does it fail?', '''
report = test[["model", "year", "engineSize", "price"]].copy()
report["guess"] = guess.round()
report.loc[miss_each.sort_values().index[-1:]]
''', ''),
('save', '17. Save it', '''
import joblib
joblib.dump(best, "car_price_model.joblib")
''', ''),
]
EXTRA = '''
import json, numpy as np
N = dict(all=[cars.age.tolist(), cars.price.tolist()], mean=float(train.price.mean()), byage=[float(cars.price[cars.age==k].mean()) for k in range(13)], n=[len(train), len(test)], lazytest=float((test.price-train.price.mean()).abs().mean()))
m = LinearRegression().fit(train[["age","mileage","engineSize"]], train.price); N['three'] = [float(m.intercept_), *map(float, m.coef_)]
m = LinearRegression().fit(train[clues], train.price); c = dict(zip(clues, m.coef_)); N['tags'] = {k[7:]: float(v - c['model_ Fiesta']) for k, v in c.items() if k.startswith('model_')}
q = train.assign(a2=train.age**2); m = LinearRegression().fit(q[["age","a2"]], q.price); N['bend'] = [float(m.intercept_), *map(float, m.coef_)]; N['line'] = [float(line.intercept_)] if 0 else None
m = LinearRegression().fit(train[["age"]], train.price); N['line'] = [float(m.intercept_), float(m.coef_[0])]
fees = [0.1, 1, 3, 10, 30, 100, 300, 1000]; N['ridge'] = [fees, [miss(mix(Ridge(f), 3).fit(mine[five], mine.price), others) for f in fees]]
l = mix(Lasso(50, max_iter=50000), 3).fit(mine[five], mine.price)[-1].coef_; N['lasso'] = (l != 0).tolist(); N['nbest'] = int(best[-1].n_features_in_)
N['test'] = [test.price.tolist(), guess.round().tolist()]
N['drop'] = {k: [float(train.price[(train.model==' '+k)&(train.age==a)].mean()) for a in (1, 5)] for k in ('Fiesta', 'Kuga', 'Mustang', 'Focus')}
t = cars.loc[[9065, 9601]]; N['two'] = t[['model','year','price','transmission','mileage','fuelType','mpg','engineSize','tax']].values.tolist(); N['dup'] = int(pd.read_csv('ford.csv').duplicated().sum()); N['corr'] = float(cars[['age','mileage']].corr().iloc[0,1])
N['within1000'] = float((miss_each < 1000).mean()); N['millionaire'] = cars.sort_values('price').tail(1).values.tolist()[0][:9]
json.dump(N, open('numbers.json', 'w'), default=float); print({k: v for k, v in N.items() if k not in ('all', 'test', 'lasso')}, sum(N['lasso']))
'''
