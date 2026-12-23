"""data.py - every number in the video. numbers.json was written by build_numbers.py, which runs the real project code (steps.py)."""
import os, csv, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(os.path.join(HERE, 'numbers.json'))); A = lambda v: np.array(v, float)
ROWS = list(csv.DictReader(open(os.path.join(HERE, 'day.csv')))); DATE = [r['dteday'] for r in ROWS]; col = lambda k: A([r[k] for r in ROWS])
TEMP = col('temp') * 47 - 8; FEEL = col('atemp') * 66 - 16; HUM = col('hum') * 100; CNT = col('cnt'); YR = col('yr')
TT, TC, TY, TS = (A(N['tr'][k]) for k in ('temp', 'cnt', 'yr', 'season')); MEAN = N['mean']
B0, W0 = N['line']; LINE = lambda u: B0 + W0 * u
BT = N['bent']; _mid = float((TC - BT['temp'] * TT - BT['temp2'] * TT ** 2).mean()); HILL = lambda u: _mid + BT['temp'] * u + BT['temp2'] * u * u      # the bend, all other clues at their average
TOP = -BT['temp'] / 2 / BT['temp2']
OUT = N['out']; last = lambda k, r=-1: int(round(float(OUT[k][r].split()[-1])))
SC = dict(lazy=last('exam'), one=last('simple'), two=last('multi', 1), four=last('multi', 2), eleven=last('switch'), bend=last('bend'), wide=last('wide'), practice=last('wide', 0), ridge=last('ridge', 2), lasso=last('lasso', 2), net=last('net'), final=last('final', 0), future=last('future'))
KEPT = last('lasso', 4); LASSO = A(N['lassocoef']); RID = N['ridge']
def day(s): return DATE.index(s)
TESTC, TESTG = A(N['test']['cnt']), A(N['test']['guess']); FC, FG = A(N['future']['cnt']), A(N['future']['guess']); HOT = A(N['hot'])
assert (SC['lazy'], SC['one'], SC['two'], SC['four'], SC['eleven'], SC['bend'], SC['wide'], SC['practice'], SC['ridge'], SC['lasso'], SC['net'], SC['final'], SC['future'], KEPT) == (1553, 1241, 868, 820, 609, 571, 780, 315, 515, 496, 516, 455, 767, 84)        # the words in script.py say these
if __name__ == '__main__': print(SC, KEPT, TOP, _mid)
