"""data.py - every number in the video is computed here. Nothing on the board is typed by hand."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
rng = np.random.default_rng(7)
N, RATE = 5000, 0.02
CLUES = ['new phone', 'late night', 'big amount', 'new recipient', 'different state']
y = (rng.random(N) < RATE).astype(int)
P_HONEST = np.array([0.05, 0.10, 0.08, 0.20, 0.10])
P_FRAUD = np.array([0.70, 0.60, 0.75, 0.85, 0.40])
X = (rng.random((N, 5)) < np.where(y[:, None] == 1, P_FRAUD, P_HONEST)).astype(int)
PTS = np.array([3, 2, 4, 2, 1])                      # our hand points
SCORE = X @ PTS
NF, NH = int(y.sum()), int((1 - y).sum())
LAZY = NH / N * 100                                  # always allow
def at_line(th):
    b = SCORE >= th
    return dict(caught=int((b & (y == 1)).sum()), missed=int((~b & (y == 1)).sum()), blocked=int((b & (y == 0)).sum()))
LINES = {th: at_line(th) for th in (3, 5, 7, 10)}
EX = dict(tunde=np.array([0, 0, 0, 0, 0]), amaka=np.array([1, 1, 1, 1, 0]), you=np.array([0, 0, 1, 1, 0]))
EXP = {k: int(v @ PTS) for k, v in EX.items()}
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=1, stratify=y)
MODEL = LogisticRegression().fit(Xtr, ytr)
COEF = MODEL.coef_[0]; B0 = float(MODEL.intercept_[0])
CH = MODEL.predict_proba(Xte)[:, 1]
def at_chance(t):
    b = CH >= t
    return dict(caught=int((b & (yte == 1)).sum()), missed=int((~b & (yte == 1)).sum()), blocked=int((b & (yte == 0)).sum()))
TEST_N, TEST_F = len(yte), int(yte.sum())
C50, C10 = at_chance(0.5), at_chance(0.10)
PROB = {k: float(MODEL.predict_proba([v])[0, 1]) for k, v in EX.items()}
# the script says these numbers out loud: stop if the data ever disagrees
assert (N, NF, NH, round(LAZY, 1)) == (5000, 104, 4896, 97.9)
assert EXP == dict(tunde=0, amaka=11, you=6)
assert LINES[3] == dict(caught=101, missed=3, blocked=804) and LINES[5] == dict(caught=93, missed=11, blocked=179)
assert LINES[7] == dict(caught=80, missed=24, blocked=32) and LINES[10] == dict(caught=33, missed=71, blocked=1)
assert (TEST_N, TEST_F) == (1500, 31) and C50['caught'] == 15 and C10 == dict(caught=26, missed=5, blocked=31)
assert round(PROB['amaka'] * 100) == 93 and round(PROB['you'] * 100, 1) == 10.5
if __name__ == '__main__':
    print(NF, NH, LAZY, LINES, EXP, np.round(COEF, 2), round(B0, 2), C50, C10, PROB)
