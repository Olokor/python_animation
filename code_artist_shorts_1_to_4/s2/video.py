"""
SHORT 2 (9:16, about 2 min): THIS AI LEARNS NOTHING (k nearest neighbours) - The Code Artist, from ML Part 2
Hook: zero training, still 91% correct.  One concept: ask the neighbours and let them vote.
By hand: distance with Pythagoras (0.07), sort, five nearest vote 4 to 1.  Code: KNeighborsClassifier, real score.

Usage:  python video.py all   -> short_knn.mp4 + .srt     |   python video.py stills | render | mix
"""
import os, sys
os.environ['CA_VERTICAL'] = '1'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import engine as E
from engine import *
from toolkit import *
from vlesson import *

VOICES = {'NAR': ('en-US-GuyNeural', '+0%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'),
          'TEACHER': ('en-US-EmmaNeural', '-2%', '+2Hz')}

# ------------------------------------------------------------------ real machine learning
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
X, Y = make_moons(n_samples=300, noise=0.32, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, random_state=1)
KNN = KNeighborsClassifier(5).fit(Xtr, ytr)
SCORE = KNN.score(Xte, yte); N_RIGHT = int((KNN.predict(Xte) == yte).sum())
Q = np.array([0.2, 0.2]); QD, QI = KNN.kneighbors([Q]); QD, QI = QD[0], QI[0]
NB = Xtr[QI[0]]; DX, DY = NB[0] - Q[0], NB[1] - Q[1]
N_RIPE = int(sum(ytr[QI] == 1))
XR, YR = (-1.7, 2.7), (-1.45, 1.75)
gx = np.linspace(XR[0], XR[1], 60); gy = np.linspace(YR[1], YR[0], 40)
GRID = KNN.predict_proba(np.array([[x, y] for y in gy for x in gx]))[:, 1].reshape(40, 60)

L = [
    ('h1', 'MODEL', "This A I learns nothing. Zero training. And it still scores ninety one percent!", None, 0.15),
    ('h2', 'TEACHER', "Because it uses the oldest trick in the world. Ask the neighbours. Watch.", None, 0.3),
    ('p1', 'NAR', "Here are two hundred and ten fruits. Softness goes across, colour goes up. Orange is ripe. Blue is unripe.", None, 0.2),
    ('p2', 'TEACHER', "Now a new fruit arrives. This star. Ripe or not? Let's find its closest neighbours.", None, 0.2),
    ('p3', 'TEACHER', "Distance is just Pythagoras. How far across, and how far up?", None, 0.2),
    ('k1', 'MODEL', "Across, minus zero point zero five. Up, plus zero point zero five.", None, 0.2),
    ('p4', 'TEACHER', "Square them, add them, then square root.", None, 0.2),
    ('k2', 'MODEL', "Zero point zero zero two five, twice, makes zero point zero zero five. Square root... zero point zero seven!", None, 0.3),
    ('p5', 'NAR', "Do that for every fruit, and sort. The five closest are zero point zero seven, zero point zero nine, zero point one two, zero point one five, and zero point one seven away.", None, 0.2),
    ('p6', 'TEACHER', "Now they vote.", None, 0.2),
    ('k3', 'MODEL', "Four ripe. One unripe. Ripe wins!", None, 0.3),
    ('p7', 'NAR', "That's k nearest neighbours, with k equal to five. No training. It just remembers every fruit, and votes when you ask.", None, 0.2),
    ('k5', 'MODEL', "What if k is one?", None, 0.2),
    ('p7b', 'TEACHER', "Then you copy your single closest neighbour, mistakes and all. Five neighbours smooth the mistakes out.", None, 0.3),
    ('p8', 'NAR', "In code, it's three lines. On ninety fruits it had never seen, it got eighty two right. Ninety one percent.", None, 0.3),
    ('p9', 'TEACHER', "The big idea: things that are close together are usually alike. Houses, songs, even customers.", None, 0.2),
    ('k4', 'MODEL', "So I'm lazy, but correct. My favourite kind of smart.", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_knn.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


P = Plot(130, 320, 990, 800, XR, YR)
QX, QY = P.X(Q[0]), P.Y(Q[1])
ZS = 4200; ZQ = (720, 700); ZN = (ZQ[0] + DX * ZS, ZQ[1] - DY * ZS)        # zoomed view


def board(c, tg):
    # ---- hook: the whole map lights up, 91%
    if tg < T['p1'][0] - 0.2:
        axes(c, P, 1.0)
        decision_map(c, P, GRID, clamp((tg - at('h1', 'zero training')) / 1.0))
        dots(c, P, Xtr, ytr, tg, 0.0, 1.0, r=7)
        chalk(c, 'training time: 0.00 s', 540, 900, 58, appear(tg, at('h1', 'zero training')), CYAN)
        label_tag(c, 540, 1010, '91% CORRECT', back((tg - at('h1', 'ninety')) / 0.35), size=90, rot=-0.05)
        return
    zoomed = T['p3'][0] - 0.2 < tg < T['p5'][0] - 0.2
    if not zoomed:
        axes(c, P, 1.0, 'softness', 'colour')
        dots(c, P, Xtr, ytr, tg, T['p1'][0] + 0.3, 2.0, r=7)
        a = appear(tg, at('p1', 'orange'))
        c.arc(820, 360, 14, 0, 2 * math.pi); fill(c, RIPE, a); chalk(c, 'ripe', 850, 372, 40, a, CH, 'l')
        a = appear(tg, at('p1', 'blue'))
        c.arc(820, 420, 14, 0, 2 * math.pi); fill(c, UNRIPE, a); chalk(c, 'unripe', 850, 432, 40, a, CH, 'l')
        ks = appear(tg, at('p2', 'star'))
        if ks > 0:
            star(c, QX, QY, 24 * back((tg - at('p2', 'star')) / 0.3) + 0.1, 11); fs(c, (1, 1, 1), 4)
            chalk(c, '?', QX + 34, QY - 26, 60, ks, YEL)
    if zoomed:
        chalk(c, 'zoomed in', 540, 330, 40, 1, CYAN)
        star(c, *ZQ, 24, 11); fs(c, (1, 1, 1), 4)
        c.arc(*ZN, 18, 0, 2 * math.pi); fs(c, RIPE if ytr[QI[0]] else UNRIPE, 4)
        chalk(c, '(0.20, 0.20)', ZQ[0] + 40, ZQ[1] + 60, 40, 1, CH, 'l')
        chalk(c, '(0.15, 0.25)', ZN[0] - 30, ZN[1] - 34, 40, 1, CH, 'r')
        ka = appear(tg, at('k1', 'across'))
        line(c, ZQ[0], ZQ[1], ZN[0], ZQ[1], 7, YEL, ka); chalk(c, 'across %.2f' % DX, (ZQ[0] + ZN[0]) / 2, ZQ[1] + 60, 40, ka, YEL)
        ku = appear(tg, at('k1', 'up'))
        line(c, ZN[0], ZQ[1], ZN[0], ZN[1], 7, CYAN, ku); chalk(c, 'up +%.2f' % DY, ZN[0] - 24, (ZQ[1] + ZN[1]) / 2, 40, ku, CYAN, 'r')
        kd = appear(tg, at('p4', 'square root'))
        line(c, ZQ[0], ZQ[1], ZN[0], ZN[1], 7, RED, kd)
        chalk(c, 'd = sqrt(across^2 + up^2)', 540, 860, 54, appear(tg, at('p4', 'square them')), CH, maxw=900)
        chalk(c, '= sqrt(0.0025 + 0.0025)', 540, 940, 54, appear(tg, at('k2', 'twice')), YEL, maxw=900)
        chalk(c, '= %.2f' % QD[0], 540, 1030, 70, appear(tg, at('k2', 'square root')), RED)
        return
    if tg > T['p5'][0]:
        kr = clamp((tg - T['p5'][0] - 0.5) / 1.2)
        rmax = (P.X(QD[-1]) - P.X(0)) * 1.15
        if kr > 0:
            c.arc(QX, QY, max(1, rmax * ease(kr)), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(4); c.stroke()
        words = ['zero point zero seven', 'zero point zero nine', 'zero point one two', 'zero point one five', 'zero point one seven']
        for k, i in enumerate(QI):
            kk = appear(tg, at('p5', words[k]), 0.3)
            p = Xtr[i]; col = RIPE if ytr[i] else UNRIPE
            line(c, QX, QY, P.X(p[0]), P.Y(p[1]), 4, col, kk)
            chalk(c, '%d.  %.2f' % (k + 1, QD[k]), 170 + k * 180, 880, 46, kk, col)
        kv = appear(tg, at('p6', 'vote'))
        if kv > 0 and tg < T['p8'][0] - 0.2:
            for k, i in enumerate(QI):
                kb = appear(tg, at('p6', 'vote') + 0.2 * k)
                c.rectangle(260 + k * 120, 940, 90, 90); fs(c, RIPE if ytr[i] else UNRIPE, 4, kb)
            chalk(c, 'ripe %d  vs  unripe %d' % (N_RIPE, 5 - N_RIPE), 540, 1080, 46, appear(tg, at('k3', 'four')), CH)
            stamp(c, 840, 600, 'RIPE', (tg - at('k3', 'ripe wins')) / 0.25, size=100, col='#f2a03a', rot=-0.08)
            label_tag(c, 300, 380, 'k = 5', back((tg - at('p7', 'k equal')) / 0.35), size=70, rot=-0.05)
    if T['p8'][0] - 0.2 < tg < T['p9'][0] - 0.2:
        board_clear(c, IX0, IY0, IX1, IY1)
        src = ("from sklearn.neighbors import KNeighborsClassifier\n"
               "knn = KNeighborsClassifier(n_neighbors=5)\n"
               "knn.fit(X_train, y_train)          # just remembers\n"
               "print(knn.score(X_test, y_test))   # 90 unseen fruits")
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 420, src, T['p8'][0], T['p8'][0] + 2.4, tg, size=30,
                   out_lines=['%.3f' % SCORE], t_out=at('p8', 'on ninety'), hl=[(3, at('p8', 'on ninety'), T['p8'][1] + 0.3)])
        chalk(c, '%d / %d = %.2f' % (N_RIGHT, len(Xte), SCORE), 540, 820, 80, appear(tg, at('p8', 'eighty two')), YEL)
        chalk(c, '= %d%%' % round(SCORE * 100), 540, 950, 90, appear(tg, at('p8', 'ninety one')), (0.5, 1, 0.6))
    if tg > T['p9'][0] - 0.2:
        board_clear(c, IX0, IY0, IX1, IY1)
        chalk(c, 'close together', 540, 420, 80, appear(tg, at('p9', 'close together')), YEL)
        chalk(c, '= usually alike', 540, 530, 80, appear(tg, at('p9', 'usually alike')), YEL)
        for k, (nm, wd) in enumerate((('houses', 'houses'), ('songs', 'songs'), ('customers', 'customers'))):
            a = appear(tg, at('p9', wd)); rr(c, 90 + k * 310, 640, 280, 110, 20); fs(c, CYAN, 4, a); chalk(c, nm, 230 + k * 310, 712, 50, a, INK)
        stamp(c, 540, 930, 'K NEAREST NEIGHBOURS', (tg - at('p10', 'follow')) / 0.3, size=64, col='#f2a03a', rot=-0.04)


def setup():
    p = VL.point
    p('h2', 'neighbours', (540, 600))
    p('p1', 'softness', (540, 790)); p('p2', 'star', (QX, QY)); p('p3', None, (720, 700)); p('p4', None, (540, 860))
    p('p6', None, (540, 980)); p('p7b', None, (300, 380)); p('p9', None, (540, 470))
    rb = VL.robot_board
    rb(T['k1'][0] - 0.5, T['k1'][1] + 0.2, (600, 760)); rb(T['k2'][0] - 0.5, T['k2'][1] + 0.2, (540, 980))
    rb(T['k3'][0] - 0.5, T['k3'][1] + 0.2, (540, 1000))
    VL.high_five(T['k3'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'happy'), ('k1', 'happy'), ('k2', 'happy'), ('k3', 'happy'), ('k4', 'happy'), ('k5', 'worried')):
        if during(i, 0.4): rk['mood'] = m
    if during('h1', 0.2): rk.update(armL=2.4)
    hk = lambda c_: (hook_banner(c_, tg, [('0 TRAINING', CYAN, 100, 0), ('91% RIGHT', YEL, 110, 0.25)], 0.05, T['h1'][1]),
                     hook_banner(c_, tg, [('ASK THE', YEL, 100, 0), ('NEIGHBOURS', RIPE, 120, 0.2)], at('h2', 'ask'), T['h2'][1] + 0.4))
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, 'THIS AI LEARNS NOTHING', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)])])
E.SHAKES[:] = [(at('h1', 'ninety'), 18), (at('k3', 'ripe wins'), 12)]


def plan_sfx():
    s = sfx
    for k in range(16): s(0.05 + k * 0.06, 'plink_hi' if k % 2 else 'plink', 0.3)
    s(at('h1', 'zero training'), 'whoosh', 0.7); s(at('h1', 'ninety'), 'chime'); s(at('h1', 'ninety') + 0.05, 'cash', 0.6)
    s(at('h2', 'ask'), 'whoosh', 0.6)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    for k in range(12): s(T['p1'][0] + 0.3 + k * 0.16, 'plink_hi' if k % 2 else 'plink', 0.25)
    s(at('p2', 'star'), 'pop'); s(T['p3'][0] - 0.1, 'swish', 0.6)
    s(at('k1', 'across'), 'chalk', 0.6); s(at('k1', 'up'), 'chalk', 0.6); s(at('k2', 'square root'), 'ding')
    s(T['p5'][0] + 0.5, 'sweep', 0.6)
    for w in ('zero point zero seven', 'zero point zero nine', 'zero point one two', 'zero point one five', 'zero point one seven'):
        s(at('p5', w), 'plink_hi', 0.6)
    for k in range(5): s(at('p6', 'vote') + 0.2 * k, 'pop', 0.6)
    s(at('k3', 'ripe wins'), 'thud'); s(at('k3', 'ripe wins') + 0.05, 'applause', 0.4)
    for k in range(3): s(T['p8'][0] + k * 0.8, 'typing')
    s(at('p8', 'ninety one'), 'chime')
    for w in ('houses', 'songs', 'customers'): s(at('p9', w), 'pop', 0.6)
    s(T['k4'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.3, at('h1', 'ninety') + 0.5, T['h2'][1] - 0.3, at('p1', 'blue') + 1.0, at('p2', 'neighbours') + 0.3,
            at('k1', 'up') + 0.6, at('k2', 'square root') + 0.6, at('p5', 'one seven') + 0.6, at('k3', 'ripe wins') + 0.4,
            at('p7', 'votes') + 0.3, at('p8', 'ninety one') + 0.5, at('p9', 'customers') + 0.6, T['k4'][0] + 0.5, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=32, bpm=98))
