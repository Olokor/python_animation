"""data.py - numbers for the chalkboard. They come from numbers.json and nb.json, written by the real notebook (make_notebook.py)."""
import os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(os.path.join(HERE, 'numbers.json'))); NB = json.load(open(os.path.join(HERE, 'nb.json'))); A = lambda v: np.array(v, float)
v = lambda k, r=-1: int(round(float(NB[k]['text'][r].split()[-1])))
SC = dict(lazy=v('lazy'), one=v('one'), two=v('two'), three=v('three'), switch=v('switch2'), bend=v('bend'), all=v('all'), final=v('final', 0), mine=v('greedy'), others=v('newcars')); LAZY = SC['lazy']
LADDER = [('lazy', 'lazy dealer'), ('one', 'age'), ('three', '+ engine'), ('switch', '+ name'), ('bend', '+ the bend'), ('all', 'every pair'), ('final', 'final exam')]
assert SC == dict(lazy=3713, one=2706, two=2695, three=1914, switch=1383, bend=1281, all=1078, final=1032, mine=1165, others=7609)        # the words in script.py say these
BYAGE = A(N['byage']); B0, W0 = N['line']; C0, C1, C2 = N['bend']; TEST = A(N['test']); RID = N['ridge']; KEPT = N['lasso']; TAGS = N['tags']
