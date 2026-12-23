"""cells.py - the real notebook of the project, cell by cell: (key, heading or None, code, tag)."""
NAME = 'hr_project'
INTRO = '''# My AI Scored 84% And Caught Nobody
The Code Artist - code along, full beginner project

**Data:** IBM HR Analytics Employee Attrition & Performance (file `hr.csv`), Kaggle, Open Database licence
https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
IBM made this data up. These are not real workers.

**First run the loading code below.** It downloads the data from Kaggle and saves it as `hr.csv`. No login needed.
Your numbers may differ a little from the video. That is normal.'''
SNIPPET = '''
import pandas as pd

url = ("https://www.kaggle.com/api/v1/datasets/download/"
       "pavansubhasht/ibm-hr-analytics-attrition-dataset")
pd.read_csv(url, compression="zip").to_csv("hr.csv", index=False)
print("hr.csv is ready")
'''
CELLS = [
('load', '1. Open the file', '''
import pandas as pd

workers = pd.read_csv("hr.csv")
workers.head()
''', ''),
('shape', None, 'workers.shape', ''),
('count', None, 'workers["Attrition"].value_counts()', ''),
('missing', '2. Clean the table', 'workers.isna().sum().sum()', ''),
('same', None, '''
same = workers.columns[workers.nunique() == 1]
print(list(same))
''', ''),
('drop', None, '''
workers = workers.drop(columns=same)
workers = workers.drop(columns="EmployeeNumber")
workers["left"] = (workers["Attrition"] == "Yes").astype(int)
workers = workers.drop(columns="Attrition")
workers.shape
''', ''),
('overtime', '3. Look before you learn', '''
workers.groupby("OverTime")["left"].mean().round(2)
''', ''),
('bars', None, '''
workers.groupby("JobSatisfaction")["left"].mean().plot.bar()
''', ''),
('oops', None, '''
from sklearn.linear_model import LogisticRegression

LogisticRegression().fit(workers.drop(columns="left"),
                         workers["left"])
''', 'oops'),
('switch', '4. Words become switches', '''
clues = pd.get_dummies(workers.drop(columns="left"),
                       dtype=int, drop_first=True)
left = workers["left"]
clues.shape
''', ''),
('split', '5. Hide the final exam', '''
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    clues, left, test_size=0.2,
    stratify=left, random_state=42)
print(len(X_train), "to learn,", len(X_test), "in the envelope")
print(y_train.sum(), "leavers,", y_test.sum(), "leavers")
''', ''),
('exam', '6. The practice exam', '''
from sklearn.model_selection import (StratifiedKFold,
                                     cross_val_predict)
piles = StratifiedKFold(5, shuffle=True, random_state=0)

def practice(model):
    p = cross_val_predict(model, X_train, y_train,
                cv=piles, method="predict_proba")
    return p[:, 1]
''', ''),
('lazy', None, '''
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score

lazy = practice(DummyClassifier()) >= 0.5
print("accuracy", round(accuracy_score(y_train, lazy), 2))
print("leavers caught", (lazy & (y_train == 1)).sum())
''', ''),
('first', '7. The first real model', '''
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

plain = make_pipeline(StandardScaler(),
                      LogisticRegression())
risk = practice(plain)
print("accuracy", round(accuracy_score(y_train, risk >= 0.5), 2))
''', ''),
('matrix', '8. The confusion matrix', '''
from sklearn.metrics import ConfusionMatrixDisplay

ConfusionMatrixDisplay.from_predictions(
    y_train, risk >= 0.5,
    display_labels=["stayed", "left"])
''', ''),
('report', None, '''
from sklearn.metrics import precision_score, recall_score

def report(risk, line=0.5):
    alarm = risk >= line
    print("accuracy ", round(accuracy_score(y_train, alarm), 2))
    print("precision", round(precision_score(y_train, alarm), 2))
    print("recall   ", round(recall_score(y_train, alarm), 2))

report(risk)
''', ''),
('balance', '9. Class balancing', '''
fair = make_pipeline(StandardScaler(),
          LogisticRegression(class_weight="balanced"))
fair_risk = practice(fair)
report(fair_risk)
''', ''),
('matrix2', None, '''
ConfusionMatrixDisplay.from_predictions(
    y_train, fair_risk >= 0.5,
    display_labels=["stayed", "left"])
''', ''),
('trap', '10. The 97% trap', '''
from sklearn.ensemble import RandomForestClassifier

def copy_leavers(X, y):
    extra = X[y == 1].sample((y == 0).sum() - (y == 1).sum(),
                             replace=True, random_state=0)
    return pd.concat([X, extra]), pd.concat([y, y[extra.index]])

X2, y2 = copy_leavers(clues, left)      # WRONG: copies first
a, b, c, d = train_test_split(X2, y2, test_size=0.2,
                              stratify=y2, random_state=42)
forest = RandomForestClassifier(300, random_state=0)
guess = forest.fit(a, c).predict(b)
print("wrong:", round(accuracy_score(d, guess), 2))
print("caught", ((guess == 1) & (d == 1)).sum(), "of", d.sum())
''', ''),
('trap2', None, '''
study, exam = train_test_split(X_train.index, test_size=0.2,
                stratify=y_train, random_state=42)
a, c = copy_leavers(X_train.loc[study], y_train[study])
guess = forest.fit(a, c).predict(X_train.loc[exam])
print("right:", round(accuracy_score(y_train[exam], guess), 2))
print("caught", ((guess == 1) & (y_train[exam] == 1)).sum(),
      "of", y_train[exam].sum())
''', ''),
('roc', '11. The ROC curve', '''
from sklearn.metrics import RocCurveDisplay

RocCurveDisplay.from_predictions(y_train, fair_risk)
''', ''),
('auc', None, '''
from sklearn.metrics import roc_auc_score

print("plain   ", round(roc_auc_score(y_train, risk), 2))
print("balanced", round(roc_auc_score(y_train, fair_risk), 2))
''', ''),
('race', '12. The race', '''
from sklearn.tree import DecisionTreeClassifier

racers = {
    "one tree": DecisionTreeClassifier(
        class_weight="balanced", random_state=0),
    "forest": RandomForestClassifier(300, random_state=0,
        class_weight="balanced"),
    "logistic": fair}
for name, model in racers.items():
    auc = roc_auc_score(y_train, practice(model))
    print(name, round(auc, 2))
''', ''),
('tune', '13. Tuning', '''
from sklearn.model_selection import GridSearchCV

search = GridSearchCV(fair,
    {"logisticregression__C": [0.001, 0.01, 0.1, 1, 10]},
    cv=piles, scoring="roc_auc")
search.fit(X_train, y_train)
best = search.best_estimator_
print(search.best_params_, round(search.best_score_, 2))
''', ''),
('line', '14. Where do we draw the line?', '''
best_risk = practice(best)
for line in [0.3, 0.5, 0.7]:
    alarm = best_risk >= line
    missed = (~alarm & (y_train == 1)).sum()
    false = (alarm & (y_train == 0)).sum()
    print(line, "chats", alarm.sum(), "missed", missed,
          "false alarms", false)
''', ''),
('final', '15. Open the envelope', '''
best.fit(X_train, y_train)
final_risk = best.predict_proba(X_test)[:, 1]
print("AUC", round(roc_auc_score(y_test, final_risk), 2))
ConfusionMatrixDisplay.from_predictions(
    y_test, final_risk >= 0.5,
    display_labels=["stayed", "left"])
''', ''),
('remove', '16. Which clue matters?', '''
from sklearn.model_selection import (cross_validate,
                                     RepeatedStratifiedKFold)
many = RepeatedStratifiedKFold(n_splits=5, n_repeats=3,
                               random_state=0)
def score(X):
    s = cross_validate(best, X, y_train, cv=many,
                       scoring=["accuracy", "roc_auc"])
    return (s["test_accuracy"].mean() * 100,
            s["test_roc_auc"].mean() * 100)

full = score(X_train)
rows = {}
for clue in workers.columns.drop("left"):
    gone = [c for c in clues if c.split("_")[0] == clue]
    less = score(X_train.drop(columns=gone))
    rows[clue] = [full[0] - less[0], full[1] - less[1]]
lost = pd.DataFrame(rows, index=["accuracy", "AUC"]).T
lost.sort_values("AUC", ascending=False).round(1).head(6)
''', ''),
('income', None, 'lost.loc[["MonthlyIncome", "JobLevel"]].round(1)', ''),
('whatif', '17. What if?', '''
for switch in [0, 1]:
    world = X_test.copy()
    world["OverTime_Yes"] = switch
    print(switch, best.predict_proba(world)[:, 1].mean().round(2))
''', ''),
('save', '18. Keep your model', '''
import joblib

joblib.dump(best, "leaver_model.joblib")
model = joblib.load("leaver_model.joblib")
one = X_test.iloc[[int(final_risk.argmax())]]
print("risk", model.predict_proba(one)[0, 1].round(2))
''', ''),
]
