"""
MACHINE LEARNING, PART 2 (v3): NEIGHBOURS, TREES AND FORESTS, STEP BY STEP (The Code Artist)
FINGERPRINT: seed 50213 | entry: a fruit nobody has labelled | lens: the beginner (the robot works every step by hand) |
structure: by hand on the board -> the same thing in code | comparison worlds: twenty questions, a tailor, a guessing contest |
running gag: "Am I conscious yet?"

Teaches: regression vs classification, train/test split, distance (Pythagoras), k nearest neighbours, voting,
accuracy, k=1 memorising, decision trees, Gini impurity by hand, overfitting/underfitting, validation,
bootstrap sampling, random forests. Every number is computed here with scikit-learn.

Usage:  python video.py all   (voices + render + sound -> ml_part2.mp4 + ml_part2.srt)
        python video.py audition | stills | render | mix | chapters
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
from toolkit import *
from lesson import *

VOICES = {'NAR': ('en-US-GuyNeural', '+0%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'),
          'TEACHER': ('en-US-EmmaNeural', '-2%', '+2Hz')}
TEACHER_CANDIDATES = [('en-US-EmmaNeural', '-2%', '+2Hz'), ('en-US-AvaNeural', '-2%', '+2Hz'), ('en-US-AriaNeural', '-4%', '+0Hz'),
                      ('en-US-JennyNeural', '-2%', '+2Hz'), ('en-GB-LibbyNeural', '-4%', '+0Hz'), ('en-AU-NatashaNeural', '-4%', '+0Hz')]

# ------------------------------------------------------------------ real machine learning
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

X, Y = make_moons(n_samples=300, noise=0.32, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, random_state=1)
KNN5 = KNeighborsClassifier(5).fit(Xtr, ytr); KNN1 = KNeighborsClassifier(1).fit(Xtr, ytr)
TREE2 = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xtr, ytr)
TREE4 = DecisionTreeClassifier(max_depth=4, random_state=0).fit(Xtr, ytr)
TREEF = DecisionTreeClassifier(random_state=0).fit(Xtr, ytr)
FOREST = RandomForestClassifier(200, random_state=0).fit(Xtr, ytr)
SC = {k: (m.score(Xtr, ytr), m.score(Xte, yte)) for k, m in
      (('knn5', KNN5), ('knn1', KNN1), ('tree2', TREE2), ('tree4', TREE4), ('treef', TREEF), ('forest', FOREST))}
N_RIGHT = int((KNN5.predict(Xte) == yte).sum())
Q = np.array([0.2, 0.2]); QD, QI = KNN5.kneighbors([Q]); QD, QI = QD[0], QI[0]
NB = Xtr[QI[0]]; DX, DY = NB[0] - Q[0], NB[1] - Q[1]
DEPTHS = list(range(1, 13))
CURVE = [(DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr, ytr).score(Xtr, ytr),
          DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr, ytr).score(Xte, yte)) for d in DEPTHS]
T2 = TREE2.tree_
ROOT = (int(T2.n_node_samples[0]), round(float(T2.impurity[0]), 2))
LEFT = (int(T2.n_node_samples[1]), round(float(T2.impurity[1]), 2)); RIGHT = (int(T2.n_node_samples[4]), round(float(T2.impurity[4]), 2))
BOOT = np.random.default_rng(7).integers(1, 7, 6)
XR, YR = (-1.7, 2.7), (-1.45, 1.75)


def grid(model, nx=60, ny=40):
    gx = np.linspace(XR[0], XR[1], nx); gy = np.linspace(YR[1], YR[0], ny)
    return model.predict_proba(np.array([[x, y] for y in gy for x in gx]))[:, 1].reshape(ny, nx)


GRIDS = {k: grid(m) for k, m in (('knn5', KNN5), ('knn1', KNN1), ('tree2', TREE2), ('treef', TREEF), ('forest', FOREST))}
MINI = [grid(est, 30, 20) for est in FOREST.estimators_[:6]]
pct = lambda v: '%d%%' % round(v * 100)


def tree_segments(tree, node=0, b=(XR[0], XR[1], YR[0], YR[1]), depth=0, out=None):
    out = [] if out is None else out
    t = tree.tree_
    if t.children_left[node] == -1: return out
    f, th = t.feature[node], t.threshold[node]; x0, x1, y0, y1 = b
    out.append((depth, (th, y0), (th, y1)) if f == 0 else (depth, (x0, th), (x1, th)))
    lb = (x0, th, y0, y1) if f == 0 else (x0, x1, y0, th); rb = (th, x1, y0, y1) if f == 0 else (x0, x1, th, y1)
    tree_segments(tree, t.children_left[node], lb, depth + 1, out); tree_segments(tree, t.children_right[node], rb, depth + 1, out)
    return out


SEG2, SEGF = tree_segments(TREE2), tree_segments(TREEF)

# ------------------------------------------------------------------ script
L = [
    ('ch1', 'CARD', 'Two Kinds of Answers', None, 0),
    ('a1', 'NAR', "In part one, the robot trained a line to predict a number. Today, a different kind of question: which group does something belong to?", None, 0.3),
    ('a2', 'TEACHER', "Predicting a number, like rent, is called regression. Predicting a group, like ripe or unripe, is called classification.", None, 0.2),
    ('k1', 'MODEL', "Regression gives a number. Classification gives a label.", None, 0.2),
    ('a3', 'TEACHER', "Exactly! Here are three hundred fruits. Softness goes across, and colour goes up. Orange dots are ripe. Blue dots are unripe.", None, 0.2),
    ('k2', 'MODEL', "Are they real fruits?", None, 0.2),
    ('a4', 'TEACHER', "No, they're made up, so we can see everything. It's a practice dataset called two moons.", None, 0.2),
    ('k3', 'MODEL', "And no straight line can split the moons. I remember!", None, 0.6),

    ('ch2', 'CARD', 'Keep Some Hidden', None, 0),
    ('b1', 'TEACHER', "Before training, we hide some of the fruits. Why do you think we do that?", None, 0.2),
    ('k4', 'MODEL', "So I can't cheat?", None, 0.2),
    ('b2', 'TEACHER', "Right! If we test you on fruits you've already seen, we only measure your memory. So we shuffle them, and hide thirty percent.", None, 0.2),
    ('b3', 'NAR', "Three hundred fruits. Thirty percent of three hundred is ninety. Those ninety are the test set. The other two hundred and ten are the training set. The model learns from the training set, and we grade it only on the test set.", None, 0.2),
    ('k5', 'MODEL', "Two hundred and ten to learn from. Ninety for the exam.", None, 0.3),
    ('b4', 'NAR', "In scikit-learn, one function does the shuffle and the split. Test size zero point three means thirty percent. Random state fixes the shuffle, so you get the same split every time.", None, 0.6),

    ('ch3', 'CARD', 'Ask the Neighbours', None, 0),
    ('c1', 'TEACHER', "First model: k nearest neighbours. A new fruit arrives, and we don't know if it's ripe.", None, 0.2),
    ('k6', 'MODEL', "Should I ask it nicely?", None, 0.2),
    ('c2', 'TEACHER', "Ask its neighbours! Find the training fruits closest to it, and let them vote.", None, 0.2),
    ('c3', 'TEACHER', "To find the closest, we measure distance. Here's the new fruit, at zero point two, zero point two. And here's a training fruit, at zero point one five, zero point two five.", None, 0.2),
    ('c4', 'TEACHER', "First, how far apart are they across? And then, how far apart up?", None, 0.2),
    ('k7', 'MODEL', "Across: minus zero point zero five. Up: plus zero point zero five.", None, 0.2),
    ('c5', 'TEACHER', "Now square both, add them, and take the square root. That gives the straight line distance.", None, 0.2),
    ('k8', 'MODEL', "Zero point zero zero two five, plus zero point zero zero two five. Square root... zero point zero seven!", None, 0.3),
    ('c6', 'NAR', "That's the distance formula, from Pythagoras. Do it for all two hundred and ten training fruits, and sort them. The five closest are zero point zero seven, zero point zero nine, zero point one two, zero point one five, and zero point one seven away.", None, 0.2),
    ('c7', 'TEACHER', "Now the vote. Four of the five are ripe. One is unripe.", None, 0.2),
    ('k9', 'MODEL', "Four to one. Ripe!", None, 0.3),
    ('c8', 'NAR', "K is how many neighbours get a vote. Here, k is five. This model doesn't really train at all. It just stores every point, and does all the work when you ask.", None, 0.2),
    ('k10', 'MODEL', "So I'm lazy, but correct.", None, 0.6),

    ('ch4', 'CARD', 'Grading the Model', None, 0),
    ('d1', 'TEACHER', "Now let's grade it on the ninety hidden fruits. Count how many it gets right.", None, 0.2),
    ('k11', 'MODEL', "Eighty two right, out of ninety.", None, 0.2),
    ('d2', 'TEACHER', "Now divide.", None, 0.2),
    ('k12', 'MODEL', "Eighty two divided by ninety. Zero point nine one. Ninety one percent!", None, 0.3),
    ('d3', 'NAR', "That's accuracy: correct answers divided by total answers. In code, the model is three lines. Create it with k equal to five, fit it on the training set, and score it on the test set.", None, 0.3),
    ('d4', 'TEACHER', "Now try k equal to one. Each fruit only asks its single closest neighbour.", None, 0.2),
    ('d5', 'NAR', "On the training fruits it scores one hundred percent, because every training fruit's closest neighbour is itself. On the hidden fruits, it drops to eighty eight. Look at the map. It draws a tiny island around every noisy dot.", None, 0.2),
    ('k13', 'MODEL', "One hundred percent is bad?", None, 0.2),
    ('d6', 'TEACHER', "On the training data, it's suspicious. It means you memorised the dots, instead of learning the pattern.", None, 0.6),

    ('ch5', 'CARD', 'Twenty Questions', None, 0),
    ('e1', 'TEACHER', "Neighbours have a problem. To answer one question, they measure the distance to every stored point. With millions of points, that's slow. So here's a different idea.", None, 0.2),
    ('e2', 'TEACHER', "Ask yes or no questions, like the game twenty questions. Is the colour score below zero point one eight?", None, 0.2),
    ('k14', 'MODEL', "Yes goes one way, no goes the other!", None, 0.2),
    ('e3', 'NAR', "Each question cuts the board into two parts, and each part gets its own next question. That's a decision tree. Here, if yes, it asks whether the colour is below minus zero point zero five. If no, whether the softness is below one point four four.", None, 0.2),
    ('k15', 'MODEL', "But how does the tree choose its questions?", None, 0.2),
    ('e4', 'TEACHER', "It tries lots of cuts, and keeps the one that leaves each side the least mixed up. The mixed up score is called Gini impurity.", None, 0.2),
    ('e5', 'TEACHER', "Let's do it by hand. A basket of ten fruits. Nine ripe, one unripe. Square each share, add them up, and subtract from one.", None, 0.2),
    ('k16', 'MODEL', "Nine tenths squared is zero point eight one. One tenth squared is zero point zero one. Added up, zero point eight two. One minus that, zero point one eight.", None, 0.2),
    ('e6', 'TEACHER', "Now a basket where every fruit is ripe.", None, 0.2),
    ('k17', 'MODEL', "One squared is one. One minus one. Zero! Perfectly pure.", None, 0.2),
    ('e7', 'TEACHER', "And half and half?", None, 0.2),
    ('k18', 'MODEL', "A quarter plus a quarter is a half. One minus a half, zero point five. The messiest!", None, 0.3),
    ('e8', 'NAR', "Our real first cut sends ninety seven fruits one way, mostly ripe, with a Gini of zero point two six. And a hundred and thirteen the other way, mostly unripe, with a Gini of zero point three one. Before the cut, it was zero point five. Lower is better, so the cut helps.", None, 0.2),
    ('e9', 'NAR', "In code, a tree with two levels of questions scores seventy nine percent on the hidden fruits. With four levels, eighty two.", None, 0.6),

    ('ch6', 'CARD', 'Too Many Questions', None, 0),
    ('k19', 'MODEL', "Then let's ask a hundred questions!", None, 0.2),
    ('f1', 'TEACHER', "Try it. Let the tree grow with no limit.", None, 0.2),
    ('f2', 'NAR', "It keeps cutting until every training fruit sits in its own pure box, eleven levels deep. Training score: one hundred percent. Test score: eighty one. Worse than four levels.", None, 0.3),
    ('f3', 'TEACHER', "That's overfitting. Imagine a tailor who measures you while you hold your breath.", None, 0.2),
    ('k20', 'MODEL', "Perfect fit! Now breathe out... I can't breathe!", None, 0.3),
    ('f4', 'TEACHER', "It fits the training data perfectly, and nothing else. The opposite, a model too simple to catch the pattern, is called underfitting. One giant, free size robe.", None, 0.3),
    ('f5', 'NAR', "Watch both scores as the tree grows deeper. The training score keeps climbing. The test score climbs, peaks at four levels, then drops. That peak is the depth we want.", None, 0.2),
    ('k21', 'MODEL', "But I'm not allowed to peek at the test set to find it.", None, 0.2),
    ('f6', 'TEACHER', "Clever robot! So we split off a third pile, called the validation set. Train on one pile, tune on another, and grade on the test set only once, at the very end.", None, 0.6),

    ('ch7', 'CARD', 'A Forest of Guessers', None, 0),
    ('g1', 'NAR', "In 1907, Francis Galton wrote about a contest at a livestock show, where 787 people guessed an ox's weight. The middle guess was off by less than one percent. A crowd can beat most of its members. Can a crowd of trees?",
     "In nineteen oh seven, Francis Galton wrote about a contest at a livestock show, where seven hundred and eighty seven people guessed an ox's weight. The middle guess was off by less than one percent. A crowd can beat most of its members. Can a crowd of trees?", 0.3),
    ('g2', 'TEACHER', "A random forest grows many trees, and makes each one a little different. First, each tree gets its own random sample of the training fruits, drawn with replacement.", None, 0.2),
    ('k22', 'MODEL', "With replacement?", None, 0.2),
    ('g3', 'TEACHER', "Let's try it with six fruits, numbered one to six. Draw one, write it down, put it back, and draw again. Six times.", None, 0.2),
    ('k23', 'MODEL', "Six, four, five, six, four, five. Hey! Some came out twice, and one, two and three never came out at all!", None, 0.2),
    ('g4', 'TEACHER', "Exactly. So every tree learns from a slightly different set. And at every question, it may only choose from a random few features.", None, 0.3),
    ('g5', 'NAR', "Each tree makes its own mistakes. When two hundred trees vote, many of those mistakes cancel out. The forest scores ninety percent on the hidden fruits, better than any single tree.", None, 0.2),
    ('k24', 'MODEL', "But wait. The five neighbours got ninety one!", None, 0.2),
    ('g6', 'TEACHER', "Good catch! On a small, simple dataset, a simple model can win. On bigger, messier tables, forests usually pull ahead. No model is best everywhere. You test.", None, 0.3),
    ('g7', 'NAR', "In code, the forest is three lines too. N estimators is the number of trees.", None, 0.6),

    ('ch8', 'CARD', 'One Tree or a Forest?', None, 0),
    ('h1', 'NAR', "So which would you trust: one deep tree that knows its training data by heart, or two hundred rough trees that vote?", None, 0.3),
    ('h2', 'NAR', "Every model today needed a person to choose the features: softness and colour. In part three, we build models that find their own features. Neural networks.", None, 0.3),
    ('k25', 'MODEL', "Am I conscious yet?", None, 0.2),
    ('k26', 'TEACHER', "No. But you can calculate Gini by hand!", None, 0.2),
    ('k27', 'MODEL', "I'll take it.", None, 2.0),
]

SH = Show(HERE, L, VOICES, 'ml_part2.mp4', part_label='MACHINE LEARNING  |  PART 2')
at, T, SPK = SH.at, SH.T, SH.SPK
LS = Lesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


P_M = Plot(180, 160, 760, 660, XR, YR)


# ------------------------------------------------------------------ boards
def b_kinds(c, tg):
    if tg < T['a3'][0] - 0.2:
        P = Plot(200, 230, 600, 580, (0, 4), (0, 6))
        axes(c, P, appear(tg, T['a2'][0]))
        for k, (x, y) in enumerate(((1, 2), (2, 4), (3, 5))): c.arc(P.X(x), P.Y(y), 12, 0, 2 * math.pi); fill(c, YEL, appear(tg, T['a2'][0]))
        line(c, P.X(0.5), P.Y(1.4), P.X(3.5), P.Y(5.9), 5, CYAN, appear(tg, at('a2', 'regression')))
        chalk(c, 'REGRESSION -> a number', 400, 200, 44, appear(tg, at('a2', 'regression')), CYAN)
        chalk(c, 'CLASSIFICATION -> a group', 950, 200, 44, appear(tg, at('a2', 'classification')), YEL)
        for j, (nm, col) in enumerate((('ripe', RIPE), ('unripe', UNRIPE))):
            a = appear(tg, at('a2', 'ripe or') + j * 0.3)
            rr(c, 820 + j * 250, 320, 220, 100, 14); fs(c, col, 4, a); chalk(c, nm, 930 + j * 250, 385, 46, a, INK)
        return
    axes(c, P_M, 1.0, 'softness', 'colour')
    dots(c, P_M, X[:, :], Y, tg, T['a3'][0] + 0.5, 2.4, r=6)
    c.arc(950, 280, 14, 0, 2 * math.pi); fill(c, RIPE, appear(tg, at('a3', 'orange'))); chalk(c, 'ripe', 980, 292, 44, appear(tg, at('a3', 'orange')), CH, 'l')
    c.arc(950, 350, 14, 0, 2 * math.pi); fill(c, UNRIPE, appear(tg, at('a3', 'blue'))); chalk(c, 'unripe', 980, 362, 44, appear(tg, at('a3', 'blue')), CH, 'l')
    chalk(c, 'TOY DATA: two moons', 1030, 470, 44, appear(tg, at('a4', 'two moons')), YEL)
    if during('k3', 0.1):
        k = tg - T['k3'][0]; ang = k * 2.4; dx, dy = math.cos(ang), math.sin(ang)
        line(c, P_M.X(0.5 - dx * 3), P_M.Y(0.25 - dy * 3), P_M.X(0.5 + dx * 3), P_M.Y(0.25 + dy * 3), 6, RED)


def b_split(c, tg):
    if tg > T['b4'][0] - 0.2:
        src = ("from sklearn.model_selection import train_test_split\n"
               "X_train, X_test, y_train, y_test = train_test_split(\n"
               "    X, y, test_size=0.3, random_state=1)   # shuffle, then hide 30%\n"
               "print(len(X_train), len(X_test))")
        code_board(c, tg, src, T['b4'][0], T['b4'][0] + 3.0, ['%d %d' % (len(Xtr), len(Xte))], at('b4', 'random state'),
                   [(2, at('b4', 'test size'), T['b4'][1] + 0.3)], size=34)
        return
    ka = appear(tg, at('b2', 'shuffle'))
    rng = np.random.default_rng(4)
    pos = rng.permutation(300)
    for k in range(60):
        hidden = pos[k] < 90 and tg > at('b2', 'hide thirty')
        x = 200 + (k % 15) * 70; y = 220 + (k // 15) * 70
        jig = 30 * math.sin(tg * 9 + k) * (1 - appear(tg, at('b2', 'hide thirty'))) * ka
        c.arc(x + jig, y, 20, 0, 2 * math.pi); fs(c, (rgb('#555b66') if hidden else (RIPE if Y[k] else UNRIPE)), 3, max(ka, appear(tg, T['b1'][0] + 0.3)))
    kb = appear(tg, at('b3', 'test set'))
    if kb > 0:
        c.rectangle(200, 520, 735 * kb, 80); fs(c, YEL, 4); c.rectangle(935, 520, 315 * kb, 80); fs(c, RED, 4)
        chalk(c, 'TRAIN 210 (70%)', 560, 575, 44, kb, INK); chalk(c, 'TEST 90 (30%)', 1090, 575, 40, appear(tg, at('b3', 'test set') + 0.4), INK)
    chalk(c, '300 x 0.3 = 90', 1050, 470, 46, appear(tg, at('b3', 'thirty percent of')), YEL)


def b_knn(c, tg):
    axes(c, P_M, 1.0, 'softness', 'colour')
    dots(c, P_M, Xtr, ytr, tg, -99, 0.1, r=6)
    qx, qy = P_M.X(Q[0]), P_M.Y(Q[1])
    star(c, qx, qy, 20, 9); fs(c, (1, 1, 1), 4, appear(tg, T['c1'][0] + 0.5))
    # zoomed inset: the distance triangle
    if T['c3'][0] < tg < T['c6'][0] + 2:
        ix, iy, s = 860, 200, 3400
        rr(c, 820, 150, 430, 420, 12); fs(c, rgb('#173024'), 4)
        chalk(c, 'zoomed in', 1035, 190, 30, 1, CYAN)
        ax, ay = 1130, 500                                  # query in inset
        bx, by = ax + DX * s, ay - DY * s
        star(c, ax, ay, 18, 8); fs(c, (1, 1, 1), 3)
        c.arc(bx, by, 14, 0, 2 * math.pi); fill(c, UNRIPE if ytr[QI[0]] == 0 else RIPE)
        chalk(c, '(0.20, 0.20)', ax - 20, ay + 50, 30, appear(tg, at('c3', 'zero point two, zero')), CH, 'r')
        chalk(c, '(0.15, 0.25)', bx - 20, by - 30, 30, appear(tg, at('c3', 'zero point one five')), CH, 'r')
        ka = appear(tg, at('k7', 'across'))
        line(c, ax, ay, bx, ay, 5, YEL, ka); chalk(c, 'across %.2f' % DX, (ax + bx) / 2, ay + 40, 30, ka, YEL)
        ku = appear(tg, at('k7', 'up:'))
        line(c, bx, ay, bx, by, 5, CYAN, ku); chalk(c, 'up +%.2f' % DY, bx - 70, (ay + by) / 2, 30, ku, CYAN)
        kd = appear(tg, at('c5', 'square root'))
        line(c, ax, ay, bx, by, 5, RED, kd)
        chalk(c, 'd = sqrt(across^2 + up^2)', 1035, 250, 30, kd, RED)
        chalk(c, '= %.2f' % QD[0], 1035, 290, 30, appear(tg, at('k8', 'zero point zero seven')), RED)
    if tg > T['c6'][0] + 2:
        kr = clamp((tg - (T['c6'][0] + 2)) / 1.5)
        rmax = (P_M.X(QD[-1]) - P_M.X(0)) * 1.15
        c.arc(qx, qy, max(1, rmax * ease(kr)), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(4); c.stroke()
        for k, i in enumerate(QI):
            kk = appear(tg, T['c6'][0] + 2 + k * 0.3, 0.3)
            p = Xtr[i]; col = RIPE if ytr[i] else UNRIPE
            line(c, qx, qy, P_M.X(p[0]), P_M.Y(p[1]), 3, col, kk)
            chalk(c, '%d. %.2f' % (k + 1, QD[k]), 1000, 200 + k * 55, 38, kk, col)
        kv = appear(tg, T['c7'][0] + 0.3)
        nr = int(sum(ytr[QI] == 1))
        chalk(c, 'ripe %d  vs  unripe %d' % (nr, 5 - nr), 1010, 520, 46, kv, CH)
        stamp(c, 1010, 620, 'RIPE', (tg - at('k9', 'ripe')) / 0.25, size=80, col='#f2a03a', rot=-0.08)


def b_grade(c, tg):
    if tg < T['d3'][0] - 0.2:
        chalk(c, 'correct / total', 640, 260, 56, appear(tg, T['d1'][0] + 0.4), CH)
        chalk(c, '%d / %d' % (N_RIGHT, len(Xte)), 640, 380, 80, appear(tg, at('k11', 'eighty two')), YEL)
        chalk(c, '= %.2f = %s' % (N_RIGHT / len(Xte), pct(N_RIGHT / len(Xte))), 640, 500, 70, appear(tg, at('k12', 'zero point nine one')), (0.5, 1, 0.6))
        chalk(c, 'ACCURACY', 640, 620, 50, appear(tg, at('k12', 'ninety one')), CYAN)
        return
    if tg < T['d4'][0] - 0.2:
        src = ("from sklearn.neighbors import KNeighborsClassifier\n"
               "knn = KNeighborsClassifier(n_neighbors=5)   # k = 5\n"
               "knn.fit(X_train, y_train)                   # just stores the points\n"
               "print(knn.score(X_test, y_test))            # accuracy on hidden fruits")
        code_board(c, tg, src, T['d3'][0], T['d3'][0] + 3.0, ['%.3f' % SC['knn5'][1]], at('d3', 'score it'),
                   [(1, at('d3', 'create it'), at('d3', 'fit it')), (2, at('d3', 'fit it'), at('d3', 'score it')), (3, at('d3', 'score it'), T['d3'][1] + 0.3)], size=32)
        return
    Pa = Plot(160, 190, 690, 600, XR, YR); Pb = Plot(730, 190, 1250, 600, XR, YR)
    for P, g, lab, sc, t0 in ((Pa, GRIDS['knn5'], 'k = 5', SC['knn5'], T['d4'][0]), (Pb, GRIDS['knn1'], 'k = 1', SC['knn1'], at('d4', 'single'))):
        a = appear(tg, t0 - 0.3)
        axes(c, P, a); decision_map(c, P, g, clamp((tg - t0) / 1.2)); dots(c, P, Xtr, ytr, tg, -99, 0.1, r=4, a=a)
        chalk(c, lab, (P.b[0] + P.b[2]) / 2, 170, 46, a, YEL)
        chalk(c, 'train %s   test %s' % (pct(sc[0]), pct(sc[1])), (P.b[0] + P.b[2]) / 2, 650, 40,
              appear(tg, at('d5', 'on the training') if lab == 'k = 1' else t0 + 0.5), CH)
    ki = appear(tg, at('d5', 'tiny island'))
    for (xx, yy) in ((1.75, 0.65), (-0.2, -0.2), (0.95, 0.25)):
        c.arc(Pb.X(xx), Pb.Y(yy), 30, 0, 2 * math.pi); c.set_source_rgba(*RED, ki); c.set_line_width(5); c.stroke()


def b_tree(c, tg):
    if T['e4'][0] - 0.2 < tg < T['e8'][0] - 0.2:
        baskets = [('9 ripe, 1 unripe', [1] * 9 + [0], at('e5', 'a basket of ten'),
                    ['0.9^2 = 0.81', '0.1^2 = 0.01', '1 - 0.82 = 0.18'], [at('k16', 'nine tenths'), at('k16', 'one tenth'), at('k16', 'one minus')]),
                   ('all ripe', [1] * 10, T['e6'][0], ['1^2 = 1', '1 - 1 = 0'], [at('k17', 'one squared'), at('k17', 'zero!')]),
                   ('half and half', [1] * 5 + [0] * 5, T['e7'][0], ['0.25 + 0.25 = 0.5', '1 - 0.5 = 0.5'], [at('k18', 'a quarter'), at('k18', 'one minus')])]
        chalk(c, 'Gini = 1 - (share1^2 + share2^2)', 700, 175, 46, appear(tg, at('e4', 'gini')), YEL, maxw=1000)
        for j, (nm, fruits, t0, work, tw) in enumerate(baskets):
            a = appear(tg, t0); x0 = 200 + j * 360
            if a <= 0: continue
            rr(c, x0, 230, 300, 140, 20); fs(c, rgb('#6b4a2e'), 4, a)
            for k, f in enumerate(fruits): c.arc(x0 + 30 + (k % 5) * 58, 270 + (k // 5) * 60, 22, 0, 2 * math.pi); fill(c, RIPE if f else UNRIPE, a)
            chalk(c, nm, x0 + 150, 410, 36, a, CH)
            for k, (s, t_) in enumerate(zip(work, tw)): chalk(c, s, x0 + 150, 470 + k * 55, 38, appear(tg, t_), YEL if k == len(work) - 1 else CH)
        return
    if tg > T['e9'][0] - 0.2:
        chalk(c, 'depth 2:  test %s' % pct(SC['tree2'][1]), 640, 330, 64, appear(tg, at('e9', 'two levels')), CH)
        chalk(c, 'depth 4:  test %s' % pct(SC['tree4'][1]), 640, 460, 64, appear(tg, at('e9', 'four levels')), YEL)
        code_panel(c, 250, 540, 800, 120, "tree = DecisionTreeClassifier(max_depth=4)\ntree.fit(X_train, y_train)",
                   T['e9'][0], T['e9'][0] + 2.0, tg, size=26, title='')
        return
    axes(c, P_M, 1.0, 'softness', 'colour')
    if tg > T['e8'][0]: decision_map(c, P_M, GRIDS['tree2'], clamp((tg - T['e8'][0]) / 1.0))
    dots(c, P_M, Xtr, ytr, tg, -99, 0.1, r=6)
    qs = [at('e2', 'is the colour'), at('e3', 'if yes'), at('e3', 'if no')]
    for k, (dep, p0, p1) in enumerate(SEG2):
        kk = clamp((tg - qs[k]) / 0.8)
        if kk <= 0: continue
        x0, y0, x1, y1 = P_M.X(p0[0]), P_M.Y(p0[1]), P_M.X(p1[0]), P_M.Y(p1[1])
        line(c, x0, y0, lerp(x0, x1, ease(kk)), lerp(y0, y1, ease(kk)), 7 if dep == 0 else 5, YEL if dep == 0 else CYAN)
    pos = {0: (1020, 200), 1: (900, 340), 4: (1140, 340), 2: (850, 480), 3: (960, 480), 5: (1090, 480), 6: (1200, 480)}
    labs = {0: 'colour < 0.18?', 1: 'colour < -0.05?', 4: 'softness < 1.44?'}
    tshow = {0: qs[0], 1: qs[1], 4: qs[2], 2: qs[1] + 0.6, 3: qs[1] + 0.8, 5: qs[2] + 0.6, 6: qs[2] + 0.8}
    for nd, (px, py) in pos.items():
        a = appear(tg, tshow[nd])
        if a <= 0: continue
        par = {1: 0, 4: 0, 2: 1, 3: 1, 5: 4, 6: 4}.get(nd)
        if par is not None: line(c, pos[par][0], pos[par][1] + 26, px, py - 26, 3, CH, a)
        if nd in labs:
            rr(c, px - 105, py - 28, 210, 56, 12); fs(c, rgb('#2c4a3a'), 3, a); chalk(c, labs[nd], px, py + 10, 28, a, CH, maxw=195)
        else:
            v = T2.value[nd].ravel(); ripe = v[1] >= v[0]
            rr(c, px - 50, py - 24, 100, 48, 12); fs(c, RIPE if ripe else UNRIPE, 3, a); chalk(c, 'ripe' if ripe else 'unripe', px, py + 9, 26, a, INK)
    if tg > T['e8'][0]:
        chalk(c, 'before: %d fruits, Gini %.2f' % ROOT, 1030, 570, 32, appear(tg, at('e8', 'before the cut')), CH, maxw=420)
        chalk(c, 'left %d: %.2f   right %d: %.2f' % (LEFT[0], LEFT[1], RIGHT[0], RIGHT[1]), 1030, 615, 32, appear(tg, at('e8', 'ninety seven')), YEL, maxw=420)
        chalk(c, 'lower = better', 1030, 660, 32, appear(tg, at('e8', 'lower is better')), (0.5, 1, 0.6))


def b_over(c, tg):
    if tg < T['f3'][0] - 0.2:
        axes(c, P_M, 1.0, 'softness', 'colour')
        n = len(SEGF); t0 = at('f2', 'keeps cutting'); t1 = at('f2', 'eleven')
        k = clamp((tg - t0) / max(0.1, t1 - t0))
        for dep, p0, p1 in SEGF[:int(n * k)]:
            line(c, P_M.X(p0[0]), P_M.Y(p0[1]), P_M.X(p1[0]), P_M.Y(p1[1]), max(1.5, 6 - dep * 0.5), YEL if dep < 2 else CH, 0.8)
        decision_map(c, P_M, GRIDS['treef'], clamp((tg - t1) / 1.0))
        dots(c, P_M, Xtr, ytr, tg, -99, 0.1, r=6)
        chalk(c, 'depth %d' % max(1, int(TREEF.get_depth() * k)), 1020, 230, 60, appear(tg, t0), YEL)
        label_tag(c, 1020, 380, 'TRAIN ' + pct(SC['treef'][0]), back((tg - at('f2', 'training score')) / 0.45), size=58, rot=-0.05)
        label_tag(c, 1020, 520, 'TEST ' + pct(SC['treef'][1]), back((tg - at('f2', 'test score')) / 0.45), col='#ff8a7a', size=58, rot=0.05)
        return
    if tg < T['f6'][0] - 0.2:
        P = Plot(220, 170, 900, 620, (0.5, 12.5), (0.70, 1.02))
        axes(c, P, 1.0, 'tree depth', 'accuracy')
        for d in (1, 4, 8): chalk(c, str(d), P.X(d), 660, 32)
        for v in (0.7, 0.8, 0.9, 1.0): chalk(c, pct(v), 200, P.Y(v) + 10, 28, 1, CH, 'r')
        k = clamp((tg - at('f5', 'watch')) / 3.5)
        n = 1 + int((len(DEPTHS) - 1) * k)
        for j, col in ((0, YEL), (1, CYAN)):
            c.move_to(P.X(DEPTHS[0]), P.Y(CURVE[0][j]))
            for d, v in zip(DEPTHS[1:n], CURVE[1:n]): c.line_to(P.X(d), P.Y(v[j]))
            c.set_source_rgb(*col); c.set_line_width(6); c.stroke()
            for d, v in zip(DEPTHS[:n], CURVE[:n]): c.arc(P.X(d), P.Y(v[j]), 7, 0, 2 * math.pi); fill(c, col)
        chalk(c, 'train', 1040, 260, 46, appear(tg, at('f5', 'the training score')), YEL)
        chalk(c, 'test', 1040, 340, 46, appear(tg, at('f5', 'the test score')), CYAN)
        kp = appear(tg, at('f5', 'peaks'))
        if kp > 0:
            c.arc(P.X(4), P.Y(CURVE[3][1]), 24, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, kp); c.set_line_width(5); c.stroke()
            chalk(c, 'best: depth 4', 1040, 460, 46, kp, YEL)
        return
    x = 200
    for nm, frac, col, t0 in (('TRAIN', 0.6, YEL, at('f6', 'train on')), ('VALIDATION', 0.2, CYAN, at('f6', 'tune on')), ('TEST', 0.2, RED, at('f6', 'grade on'))):
        a = appear(tg, t0); w = 1000 * frac
        if a > 0:
            c.rectangle(x, 320, w * a, 140); fs(c, col, 4); chalk(c, nm, x + w / 2, 405, 44 if frac > 0.3 else 32, a, INK)
        x += w
    chalk(c, 'learn          tune          grade once', 700, 560, 44, appear(tg, at('f6', 'at the very end')), CH)


def b_forest(c, tg):
    if tg < T['g2'][0] - 0.2:
        chalk(c, '787 guesses at an ox', 640, 280, 60, appear(tg, at('g1', 'guessed')), CH)
        chalk(c, 'middle guess: off by < 1%', 640, 400, 56, appear(tg, at('g1', 'middle guess')), YEL)
        chalk(c, 'a crowd of trees?', 640, 540, 56, appear(tg, at('g1', 'crowd of trees')), CYAN)
        return
    if tg < T['g5'][0] - 0.2:
        hk = appear(tg, T['g2'][0] + 0.3) * (1 - appear(tg, at('g3', 'numbered')))
        chalk(c, 'RANDOM FOREST', 700, 300, 70, hk, YEL)
        chalk(c, 'many different trees -> one vote', 700, 400, 50, appear(tg, at('g2', 'many trees')) * hk / max(hk, 1e-6) * hk, CH, maxw=1000)
        chalk(c, 'each tree: its own random sample', 700, 490, 46, appear(tg, at('g2', 'random sample')) * hk / max(hk, 1e-6) * hk, CYAN, maxw=1000)
        chalk(c, 'bag: 1 2 3 4 5 6', 400, 200, 50, appear(tg, at('g3', 'numbered')), CH)
        rr(c, 250, 240, 300, 220, 40); fs(c, rgb('#6b4a2e'), 4, appear(tg, at('g3', 'numbered')))
        for k in range(6):
            c.arc(320 + (k % 3) * 80, 300 + (k // 3) * 80, 30, 0, 2 * math.pi); fs(c, YEL, 3, appear(tg, at('g3', 'numbered')))
            chalk(c, str(k + 1), 320 + (k % 3) * 80, 314 + (k // 3) * 80, 34, appear(tg, at('g3', 'numbered')), INK)
        words = ['six,', 'four,', 'five,', 'six, four', 'four, five', 'five. hey']
        for k, v in enumerate(BOOT):
            t_ = at('k23', 'six') + k * (T['k23'][0] + 2.4 - at('k23', 'six')) / 6
            a = appear(tg, t_)
            c.arc(700 + k * 90, 300, 34, 0, 2 * math.pi); fs(c, YEL, 3, a); chalk(c, str(v), 700 + k * 90, 316, 40, a, INK)
        chalk(c, 'drawn with replacement', 925, 400, 40, appear(tg, at('k23', 'six, four')), CH)
        kr = appear(tg, at('k23', 'twice'))
        if kr > 0:
            for k, v in enumerate(BOOT):
                if list(BOOT).count(v) > 1: c.arc(700 + k * 90, 300, 44, 0, 2 * math.pi); c.set_source_rgba(*RED, kr); c.set_line_width(4); c.stroke()
        chalk(c, 'never drawn: 1, 2, 3', 925, 480, 44, appear(tg, at('k23', 'never came')), RED)
        chalk(c, 'each tree: own sample + random features', 700, 620, 42, appear(tg, at('g4', 'random few')), YEL, maxw=1000)
        return
    if tg < T['g7'][0] - 0.2:
        for k, g in enumerate(MINI):
            a = appear(tg, T['g5'][0] + k * 0.25)
            P = Plot(170 + (k % 3) * 190, 170 + (k // 3) * 190, 340 + (k % 3) * 190, 320 + (k // 3) * 190, XR, YR)
            if a > 0:
                decision_map(c, P, g, a, 0.45); c.rectangle(*P.b[:2], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.set_source_rgba(*CH, a); c.set_line_width(2); c.stroke()
                chalk(c, 'tree %d' % (k + 1), (P.b[0] + P.b[2]) / 2, P.b[3] + 28, 26, a)
        chalk(c, '+ 194 more', 450, 590, 36, appear(tg, T['g5'][0] + 1.6), CH)
        P = Plot(800, 170, 1240, 500, XR, YR)
        decision_map(c, P, GRIDS['forest'], clamp((tg - at('g5', 'when two hundred')) / 1.0))
        chalk(c, 'vote of 200 trees', 1020, 540, 38, appear(tg, at('g5', 'when two hundred')), YEL)
        label_tag(c, 1020, 620, 'TEST ' + pct(SC['forest'][1]), back((tg - at('g5', 'ninety percent')) / 0.45), size=50, rot=0)
        if tg > T['k24'][0]:
            board_clear(c, 150, 140, 780, 670)
            bars = [('5 neighbours', SC['knn5'][1], CYAN), ('deep tree', SC['treef'][1], RED), ('depth 4', SC['tree4'][1], CH), ('forest', SC['forest'][1], YEL)]
            for k, (nm, v, col) in enumerate(bars):
                a = appear(tg, T['k24'][0] + k * 0.2); h = 380 * (v - 0.6) / 0.4 * a
                c.rectangle(190 + k * 145, 620 - h, 100, h); fs(c, col, 4); chalk(c, pct(v), 240 + k * 145, 605 - h, 36, a); chalk(c, nm, 240 + k * 145, 660, 26, a)
        return
    src = ("from sklearn.ensemble import RandomForestClassifier\n"
           "forest = RandomForestClassifier(n_estimators=200)   # 200 trees\n"
           "forest.fit(X_train, y_train)\n"
           "print(forest.score(X_test, y_test))")
    code_board(c, tg, src, T['g7'][0], T['g7'][0] + 2.5, ['%.3f' % SC['forest'][1]], T['g7'][1] - 0.4, [(1, at('g7', 'n estimators'), T['g7'][1] + 0.3)], size=32)


def b_end(c, tg):
    if tg < T['h2'][0]:
        a = appear(tg, at('h1', 'one deep'))
        c.save(); c.translate(400, 560); c.scale(1.4, 1.4)
        c.rectangle(-14, -120, 28, 120); fs(c, rgb('#6b4a2e'), 4, a)
        for (dx, dy, r) in ((0, -200, 80), (-55, -150, 60), (55, -150, 60)): c.arc(dx, dy, r, 0, 2 * math.pi); fs(c, rgb('#3d7a3a'), 5, a)
        c.restore()
        chalk(c, 'ONE DEEP TREE?', 400, 650, 46, a, YEL)
        b = appear(tg, at('h1', 'two hundred'))
        for k in range(9):
            x = 820 + (k % 3) * 140; y = 330 + (k // 3) * 110
            c.rectangle(x - 8, y, 16, 50); fs(c, rgb('#6b4a2e'), 3, b); c.arc(x, y - 20, 40, 0, 2 * math.pi); fs(c, rgb('#3d7a3a'), 4, b)
        chalk(c, 'A FOREST?', 960, 650, 46, b, CYAN)
        return
    for k, (nm, t0) in enumerate((('softness', at('h2', 'softness')), ('colour', at('h2', 'and colour')))):
        a = appear(tg, t0); rr(c, 250 + k * 400, 240, 320, 90, 16); fs(c, YEL, 4, a); chalk(c, nm, 410 + k * 400, 300, 50, a, INK)
    chalk(c, 'chosen by a person', 610, 400, 46, appear(tg, at('h2', 'softness')), CH)
    kn = appear(tg, at('h2', 'find their own'), 0.8)
    if kn > 0:
        lay = [(400, 3), (640, 4), (880, 2)]
        pts_ = [[(x, 540 + (j - (n - 1) / 2) * 50) for j in range(n)] for x, n in lay]
        for a_, b_ in zip(pts_[:-1], pts_[1:]):
            for p in a_:
                for q in b_: line(c, p[0], p[1], q[0], q[1], 2, CH, 0.5 * kn)
        for col in pts_:
            for p in col: c.arc(p[0], p[1], 16, 0, 2 * math.pi); fs(c, CYAN, 3, kn)
        chalk(c, 'PART 3: neural networks', 1080, 550, 40, appear(tg, at('h2', 'neural')), YEL, maxw=320)


BOARD = chapter_dispatch(SH, [('ch1', b_kinds), ('ch2', b_split), ('ch3', b_knn), ('ch4', b_grade), ('ch5', b_tree),
                              ('ch6', b_over), ('ch7', b_forest), ('ch8', b_end)])


# ------------------------------------------------------------------ pointing, robot at the board, high fives
def setup():
    p = LS.point
    p('a2', 'regression', (400, 400)); p('a2', 'classification', (950, 370)); p('a3', 'three hundred', (470, 410)); p('a3', 'orange', (950, 280)); p('a3', 'blue', (950, 350))
    p('a4', None, (1030, 470))
    p('b1', None, (640, 300)); p('b2', 'shuffle', (640, 330))
    p('c1', None, (P_M.X(Q[0]), P_M.Y(Q[1]))); p('c2', None, (P_M.X(Q[0]), P_M.Y(Q[1])))
    p('c3', None, (1130, 500)); p('c3', 'here\'s a training', (1130 + DX * 3400, 500 - DY * 3400)); p('c4', None, (1050, 500)); p('c5', None, (1035, 260))
    p('c7', None, (1010, 520))
    p('d1', None, (640, 300)); p('d2', None, (640, 380)); p('d4', None, (990, 400)); p('d6', None, (990, 640))
    p('e1', None, (470, 410)); p('e2', 'is the colour', (1020, 200)); p('e4', None, (700, 175)); p('e5', 'a basket', (350, 300)); p('e6', None, (710, 300)); p('e7', None, (1070, 300))
    p('f1', None, (470, 410)); p('f6', 'validation', (800, 390)); p('f6', 'train on', (500, 390)); p('f6', 'grade on', (1100, 390))
    p('g2', None, (640, 400)); p('g3', None, (400, 340)); p('g4', None, (700, 620)); p('g6', None, (480, 450))
    p('k26', None, (640, 400))
    rb = LS.robot_board
    rb(T['k3'][0] - 0.6, T['k3'][1] + 0.3, (470, 410)); rb(T['k7'][0] - 0.8, T['k8'][1] + 0.3, (1000, 470))
    rb(T['k9'][0] - 0.6, T['k9'][1] + 0.3, (1010, 600)); rb(T['k11'][0] - 0.8, T['k12'][1] + 0.3, (640, 400))
    rb(T['k16'][0] - 0.8, T['k18'][1] + 0.3, (700, 500)); rb(T['k23'][0] - 0.8, T['k23'][1] + 0.3, (925, 300))
    for t_ in (T['k1'][1], T['k9'][1], T['k12'][1], T['k17'][1], T['k21'][1] + 0.2, T['k27'][1] - 0.1): LS.high_five(t_)


setup()


def lesson(c, t, tg):
    rk = {}
    for i, m in (('k1', 'happy'), ('k3', 'angry'), ('k4', 'worried'), ('k5', 'happy'), ('k6', 'happy'), ('k8', 'happy'), ('k9', 'happy'),
                 ('k10', 'happy'), ('k12', 'happy'), ('k13', 'shocked'), ('k14', 'happy'), ('k17', 'happy'), ('k18', 'shocked'),
                 ('k19', 'happy'), ('k21', 'worried'), ('k23', 'shocked'), ('k24', 'shocked'), ('k27', 'happy')):
        if during(i, 0.4): rk['mood'] = m
    classroom2(c, tg, BOARD, LS.people(tg, rk, {}))
    if tg > T['k27'][0] - 0.6:
        rx = LS.robot_x(tg)
        rr(c, rx - 70, 520, 140, 72, 10); fs(c, (0.95, 0.95, 0.95), 5); c.rectangle(rx - 60, 530, 120, 52); fill(c, rgb('#3cc45a'))
        text(c, '100%', rx, 572, 44, INK)
    SH.fin(c, tg)


def tailor(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#5a3a3a'), rgb('#22141a'))
    for k in range(-1, 9):
        for j in range(3):
            rr(c, -100 + k * 230, 140 + j * 150, 200, 110, 50); fs(c, rgb(('#c8312c', '#2f6fb0', '#e3b341', '#2e7d5b', '#7a5c8a')[(k + j) % 5]), 4)
    cam(c, 1.0)
    c.rectangle(-400, 820, W + 800, 600); fill(c, rgb('#4a2e24'))
    rr(c, 1150, 300, 260, 520, 20); fs(c, rgb('#c9c3b6'), 6); c.rectangle(1172, 322, 216, 476); fill(c, rgb('#9fb8c4'), 0.6)
    glow(c, 900, 500, 800, rgb('#ffd59a'), 0.22)
    t_b = at('k20', 'breathe out') + 0.5
    burst = tg - t_b
    robe = (tg - at('f4', 'free size')) / 0.8
    rx, s = 860, 1.1
    LS.model(c, rx, 1000, s, mood='shocked' if 0 <= burst < 2.0 else ('happy' if robe > 0 or tg < t_b else 'neutral'),
             armL=0.3 + (1.2 if 0 <= burst < 1.5 else 0), armR=-0.3 - (1.2 if 0 <= burst < 1.5 else 0))
    if robe <= 0:
        top = 1000 - 212 * s
        if burst < 0:
            rr(c, rx - 54 * s, top, 108 * s, 146 * s, 20); fs(c, rgb('#2b2f3a'), 5)
            poly(c, [(rx - 20 * s, top), (rx, top + 52 * s), (rx + 20 * s, top)]); fs(c, (0.95, 0.95, 0.95), 3)
            for k in range(3): c.arc(rx, top + 62 * s + k * 28 * s, 7, 0, 2 * math.pi); fs(c, rgb('#e3b341'), 2)
        else:
            poly(c, [(rx - 62 * s, top), (rx - 32 * s, top), (rx - 40 * s, top + 64 * s), (rx - 66 * s, top + 94 * s)]); fs(c, rgb('#2b2f3a'), 4)
            poly(c, [(rx + 62 * s, top), (rx + 32 * s, top), (rx + 40 * s, top + 64 * s), (rx + 66 * s, top + 94 * s)]); fs(c, rgb('#2b2f3a'), 4)
            if burst < 1.6:
                rng = np.random.default_rng(9)
                for k in range(6):
                    vx, vy = rng.uniform(-700, 700), rng.uniform(-900, -400)
                    x = rx + vx * burst; y = 800 + vy * burst + 1400 * burst * burst
                    if y < 1000: c.arc(x, y, 12, 0, 2 * math.pi); fs(c, rgb('#e3b341'), 3)
                label_tag(c, rx, 380, 'POP!', back(burst / 0.3) * (1 - smooth((burst - 1.2) / 0.3)), col='#ff8a7a', size=110, rot=0.1)
    else:
        k = ease(robe); top = 1000 - 215 * s
        poly(c, [(rx - 70 * s, top), (rx + 70 * s, top), (rx + (150 * k + 70 * (1 - k)) * s, 990), (rx - (150 * k + 70 * (1 - k)) * s, 990)]); fs(c, rgb('#2e7d5b'), 5)
        for j in range(5): line(c, rx - 120 * k + j * 60 * k, top + 70, rx - 110 * k + j * 55 * k, 960, 8, YEL, 0.8 * k)
    LS.teacher(c, 380, 1020, 1.05, armR=1.5 if tg < t_b else 0.4)
    if tg < t_b:
        line(c, 470, 830, 760, 790, 8, rgb('#e3b341'))
        for k in range(8): line(c, 480 + k * 36, 828 - k * 5, 480 + k * 36, 812 - k * 5, 3, INK)
    label_tag(c, 1280, 240, 'OVERFITTING', back((tg - at('f4', 'it fits')) / 0.45) * (tg < at('f4', 'the opposite')), size=60)
    label_tag(c, 1280, 240, 'UNDERFITTING', back((tg - at('f4', 'underfitting')) / 0.45), col='#9ad1d4', size=60)
    SH.fin(c, tg)


PLAN = [('ch1', SH.card('ch1'), 'card', None, None), ('a1', lesson, 'l1', 'room', LS.camera)]
for cid, first in (('ch2', 'b1'), ('ch3', 'c1'), ('ch4', 'd1'), ('ch5', 'e1'), ('ch6', 'k19')):
    PLAN += [(cid, SH.card(cid), 'card', None, None), (first, lesson, 'l' + cid, 'room', LS.camera)]
PLAN += [('f3', tailor, 'tailor', 'shop', lambda a, b: [(a, 960, 540, 1.0), (at('f3', 'imagine'), 650, 600, 1.3), (T['k20'][0] - 0.08, 860, 620, 1.45),
                                                        (T['f4'][0] - 0.08, 600, 620, 1.2), (at('f4', 'free size'), 860, 640, 1.3)]),
         ('f5', lesson, 'l6b', 'room', LS.camera)]
for cid, first in (('ch7', 'g1'), ('ch8', 'h1')):
    PLAN += [(cid, SH.card(cid), 'card', None, None), (first, lesson, 'l' + cid, 'room', LS.camera)]
SCENES = build_scenes(SH, PLAN)
E.SHAKES[:] = [(at('k20', 'breathe out') + 0.5, 26), (at('k9', 'ripe'), 10), (at('f2', 'test score'), 8)]


def plan_sfx():
    s = sfx
    for a_, b_, _ in LS.board:
        for k in range(4): s(a_ + k * 0.2, 'tick', 0.4); s(b_ + k * 0.2, 'tick', 0.4)
    for h in LS.fives: s(h, 'clap', 0.9)
    s(at('a2', 'regression'), 'chalk'); s(at('a2', 'classification'), 'chalk')
    for k in range(20): s(T['a3'][0] + 0.5 + k * 0.12, 'plink_hi' if k % 2 else 'plink', 0.25)
    for k in range(4): s(T['k3'][0] + k * 0.5, 'swish', 0.4)
    s(at('b2', 'shuffle'), 'rustle'); s(at('b2', 'hide thirty'), 'sweep', 0.6); s(at('b3', 'test set'), 'pop')
    for t0, n in ((T['b4'][0], 3), (T['d3'][0], 3), (T['e9'][0], 2), (T['g7'][0], 3)):
        for k in range(n): s(t0 + k, 'typing')
    s(T['c1'][0] + 0.5, 'plink_hi')
    s(at('k7', 'across'), 'chalk', 0.6); s(at('k7', 'up:'), 'chalk', 0.6); s(at('k8', 'zero point zero seven'), 'ding')
    s(T['c6'][0] + 2, 'sweep', 0.6)
    for k in range(5): s(T['c6'][0] + 2 + k * 0.3, 'plink_hi' if ytr[QI[k]] else 'plink_lo', 0.7)
    s(at('k9', 'ripe'), 'thud'); s(T['k10'][1] + 0.1, 'rimshot', 0.5)
    s(at('k11', 'eighty two'), 'chalk'); s(at('k12', 'zero point nine one'), 'chime')
    s(T['d4'][0], 'sweep', 0.6); s(at('d4', 'single'), 'sweep', 0.6); s(at('d5', 'drops to'), 'buzz', 0.5); s(at('d5', 'tiny island'), 'pop', 0.7)
    for w in ('is the colour',): s(at('e2', w), 'snip')
    s(at('e3', 'if yes'), 'snip'); s(at('e3', 'if no'), 'snip')
    s(at('e5', 'a basket'), 'plink'); s(at('k16', 'one minus'), 'ding'); s(at('k17', 'zero!'), 'chime'); s(at('k18', 'messiest'), 'buzz', 0.5)
    s(T['e8'][0], 'sweep', 0.6); s(at('e9', 'four levels'), 'chime', 0.6)
    t0 = at('f2', 'keeps cutting')
    for k in range(14): s(t0 + k * (at('f2', 'eleven') - t0) / 14, 'snip', 0.4)
    s(at('f2', 'training score'), 'pop'); s(at('f2', 'test score'), 'buzz')
    t_b = at('k20', 'breathe out') + 0.5; s(t_b, 'burst'); s(t_b + 0.05, 'buttons')
    s(at('f4', 'it fits'), 'pop'); s(at('f4', 'underfitting'), 'pop'); s(at('f4', 'free size'), 'whoosh', 0.6)
    for k in range(12): s(at('f5', 'watch') + k * 3.5 / 11, 'plink', 0.3)
    s(at('f5', 'peaks'), 'ding')
    for w in ('train on', 'tune on', 'grade on'): s(at('f6', w), 'thud', 0.5)
    s(at('g1', 'guessed'), 'moo', 0.7); s(at('g1', 'middle guess'), 'chime', 0.6)
    for k in range(6): s(at('k23', 'six') + k * (T['k23'][0] + 2.4 - at('k23', 'six')) / 6, 'rustle', 0.5)
    s(at('k23', 'never came'), 'buzz', 0.5)
    for k in range(6): s(T['g5'][0] + k * 0.25, 'sweep', 0.3)
    s(at('g5', 'when two hundred'), 'sweep', 0.7); s(at('g5', 'ninety percent'), 'chime')
    for k in range(4): s(T['k24'][0] + k * 0.2, 'pop', 0.5)
    s(at('h1', 'one deep'), 'pop'); s(at('h1', 'two hundred'), 'pop'); s(at('h2', 'find their own'), 'sweep', 0.6)
    s(T['k27'][0], 'chime'); s(T['k27'][0] + 0.3, 'slide', 0.6)


plan_sfx()


def stills_times():
    return [at('a2', 'classification') + 1, at('a3', 'blue') + 1.5, T['k3'][0] + 1, at('b3', 'test set') + 1.0, at('b4', 'random state') + 0.5,
            at('c3', "here's a training") + 1.0, at('k8', 'zero point zero seven') + 0.6, T['c6'][0] + 3.6, at('k9', 'ripe') + 0.4,
            at('k12', 'ninety one') + 0.5, at('d3', 'score it') + 0.8, at('d5', 'tiny island') + 0.6, at('e3', 'if no') + 1.0,
            at('k16', 'one minus') + 0.6, at('k18', 'one minus') + 0.6, at('e8', 'lower is better') + 0.5, at('e9', 'four levels') + 0.6,
            at('f2', 'test score') + 0.6, at('k20', 'breathe out') + 0.8, at('f4', 'free size') + 1.0, at('f5', 'peaks') + 0.6,
            at('f6', 'grade on') + 0.6, at('g1', 'crowd of trees') + 0.5, at('k23', 'never came') + 0.8, at('g5', 'ninety percent') + 0.6,
            T['k24'][1] + 0.3, at('g7', 'n estimators') + 1.0, at('h2', 'neural') + 0.6, T['k27'][1]]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=213, bpm=94),
            audition_args=('TEACHER', TEACHER_CANDIDATES))
