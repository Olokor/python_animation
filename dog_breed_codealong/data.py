"""data.py - every number in the video. results.json and circ.npz were written by the real training runs (see project/dog_breeds.py).
Small sums are worked out here. The asserts at the end make sure that the words in script.py and the numbers agree."""
import json, math, os
import numpy as np
_d = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(_d, 'results.json'))); Z = np.load(os.path.join(_d, 'circ.npz'))
NICE = {'Chihuahua': 'Chihuahua', 'pug': 'pug', 'beagle': 'beagle', 'golden_retriever': 'golden retriever', 'Labrador_retriever': 'Labrador', 'German_shepherd': 'German shepherd', 'Siberian_husky': 'husky', 'malamute': 'malamute', 'Rottweiler': 'Rottweiler', 'Samoyed': 'Samoyed'}
ORDER = list(NICE.values()); NAMES = [NICE[n] for n in R['names']]
COUNT = {p: sum(v) for p, v in R['counts'].items()}; PER = {n: sum(R['counts'][p][k] for p in R['counts']) for k, n in enumerate(NAMES)}; TOTAL = sum(COUNT.values())
# ---- a neuron by hand
W_SUN, W_RAIN, START = 3, -4, 1; relu = lambda v: max(0, v); walk = lambda sun, rain: W_SUN * sun + W_RAIN * rain + START
# ---- circles
X, Y = Z['X'], Z['y']; grid = lambda k: Z[k + '_g']; acc = lambda k: float(Z[k + '_a'][1]); HILL = np.flipud(grid('deep'))
def hill(x, z):
    """how sure the deep circle network is of orange, at any place (smooth between the 64 x 64 measured points)"""
    u, v = (np.clip(x, -1.6, 1.6) + 1.6) / 3.2 * 63, (np.clip(z, -1.6, 1.6) + 1.6) / 3.2 * 63; i, j = int(min(u, 62)), int(min(v, 62)); a, b = u - i, v - j
    return float(HILL[j, i] * (1 - a) * (1 - b) + HILL[j, i + 1] * a * (1 - b) + HILL[j + 1, i] * (1 - a) * b + HILL[j + 1, i + 1] * a * b)
# ---- one window by hand
ROW, WIN = [0, 0, 0, 9, 9, 9], [-1, 0, 1]; SLIDE = [sum(a * b for a, b in zip(ROW[k:k + 3], WIN)) for k in range(4)]
NOSE = [200, 200, 30, 200, 200, 200]; NOSE2 = [200, 200, 200, 30, 200, 200]
# ---- networks
SH, BH = R['small_hist'], R['big_hist']; SMALL, BIG = R['small_test'][1], R['big_test'][1]; BF, AF = R['before'], R['after']; CM = np.array(BF['cm']); CM2 = np.array(AF['cm']); HU, MA = NAMES.index('husky'), NAMES.index('malamute')
loss = lambda p: -math.log(p); pc = lambda v: int(round(100 * v))
BASE = [('always "pug"', R['base_lazy']), ('nearest neighbours', R['base_knn']), ('logistic regression', R['base_logreg']), ('random forest', R['base_forest'])]
# ---------------------------------------------------------------- the words must match the numbers
assert [pc(v) for _, v in BASE] == [12, 17, 25, 28] and TOTAL == 1496 and list(COUNT.values()) == [1043, 223, 230]
assert (walk(1, 0), walk(0, 1), relu(walk(0, 1))) == (4, -3, 0) and SLIDE == [0, 9, 9, 0] and 160 * 160 * 3 == 76800
assert [pc(acc(k)) for k in ('line', 'fold0', 'r1', 'r2', 'r3', 'deep')] == [47, 48, 66, 72, 99, 99] and len(X) == 300
assert 2 * 16 + 16 + 16 * 16 + 16 + 17 == 337 and 2 * 3 + 3 + 4 == 13
assert R['small_params'] == 1351402 and 18 * 18 * 64 == 20736 and R['big_shapes'][-1][2] == 12810 and 2e6 < R['big_params'] < 2.5e6 and math.ceil(1043 / 32) == 33
assert [pc(v) for v in SH['accuracy'][:8]] == [10, 22, 32, 40, 51, 65, 78, 87] and pc(SH['accuracy'][-1]) == 99 and round(SH['loss'][0], 1) == 2.3
assert pc(SH['val_accuracy'][-1]) == 30 and pc(SMALL) == 30 and round(min(SH['val_loss']), 1) == 2.0 and round(SH['val_loss'][-1], 1) == 5.3
assert [round(loss(p), 1) for p in (.9, .1, .01)] == [.1, 2.3, 4.6] and [pc(v) for v in BH['val_accuracy'][:3]] == [86, 90, 90] and pc(BIG) == 90 and BF['right'] == 207
assert CM[HU, HU] == 12 and CM[HU, MA] == 14 and CM[HU].sum() == 27 and pc(AF['test']) == 90 and AF['right'] == 207 and 230 - BF['right'] == 23
assert [CM[NAMES.index(n)].tolist()[NAMES.index(n)] == CM[NAMES.index(n)].sum() for n in ('German shepherd', 'Labrador', 'Rottweiler', 'Samoyed')] == [True] * 4
assert AF['life_n'] == 152 and pc(AF['life_right'] / 152) == 74 and AF['life_husky'] == [5, 17] and AF['life_0.8'][0] == 108 and pc(AF['life_0.8'][1] / 108) == 87
assert pc(AF['flower'][0][1]) == 66 and pc(AF['china'][0][1]) == 59 and AF['flower'][0][0] == AF['china'][0][0] == 'Chihuahua' and pc(AF['app'][0][1]) == 98
assert R['all']['n'] == 120 and pc(R['all']['test'][1]) == 79 and pc(R['all']['test'][2]) == 97 and R['all']['photos'] > 17000 and pc(R['norescale']) == 31 and pc(R['bignudge']) == 40
