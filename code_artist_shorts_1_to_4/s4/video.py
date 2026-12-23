"""
SHORT 4 (9:16, about 2 min): 16 NEURONS, WORSE THAN A COIN FLIP (nonlinearity / ReLU) - The Code Artist, from ML Part 3
Hook: a two-layer network scores 33% on two classes.  One concept: without a bend, stacked layers are one straight line.
By hand: x -> times 2 -> times 3 = 6x (still a line); ReLU(-2) = 0, ReLU(3) = 3.
Code: MLPClassifier(activation='identity') vs 'relu', same seed, real scores.

Usage:  python video.py all   -> short_relu.mp4 + .srt     |   python video.py stills | render | mix
"""
import os, sys, warnings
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
warnings.filterwarnings('ignore')
from sklearn.datasets import make_circles
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
X, Y = make_circles(n_samples=300, noise=0.1, factor=0.45, random_state=3)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, random_state=1)
LINE = LogisticRegression().fit(Xtr, ytr)
FLAT = MLPClassifier((8, 8), activation='identity', max_iter=3000, random_state=2).fit(Xtr, ytr)
BENT = MLPClassifier((8, 8), activation='relu', max_iter=3000, random_state=2).fit(Xtr, ytr)
S_LINE, S_FLAT, S_BENT = LINE.score(Xte, yte), FLAT.score(Xte, yte), BENT.score(Xte, yte)
pct = lambda v: '%d%%' % round(v * 100)
XR, YR = (-1.5, 1.5), (-1.5, 1.5)


def grid(m, n=56):
    g = np.linspace(XR[0], XR[1], n); h = np.linspace(YR[1], YR[0], n)
    return m.predict_proba(np.array([[x, y] for y in h for x in g]))[:, 1].reshape(n, n)


G_FLAT, G_BENT = grid(FLAT), grid(BENT)

L = [
    ('h1', 'MODEL', "I have two layers and sixteen neurons... and I'm worse than a coin flip!", None, 0.15),
    ('h2', 'TEACHER', "Because you're missing one tiny function. Add it, and you'll hit ninety nine percent.", None, 0.3),
    ('p1', 'NAR', "Here's the puzzle. Blue dots in the middle. Orange dots in a ring around them. Can a straight line split them?", None, 0.2),
    ('k1', 'MODEL', "No matter how I turn it... nope.", None, 0.2),
    ('p2', 'NAR', "A straight line gets thirty eight percent. And stacking more layers doesn't help. Here's why, by hand.", None, 0.2),
    ('p3', 'TEACHER', "Layer one multiplies by two. Layer two multiplies by three. Put in x equals one. What comes out?", None, 0.2),
    ('k2', 'MODEL', "One times two is two. Two times three is six.", None, 0.2),
    ('p4', 'TEACHER', "And x equals two?", None, 0.2),
    ('k3', 'MODEL', "Four, then twelve. Wait. It's just six times x. Two layers became one straight line!", None, 0.3),
    ('p5', 'NAR', "Multiply, then multiply again, and you only ever get a straight line. That's why sixteen neurons scored thirty three percent.", None, 0.3),
    ('p6', 'TEACHER', "The fix is called ReLU. If a number is negative, make it zero. Otherwise, keep it.",
     "The fix is called relu. If a number is negative, make it zero. Otherwise, keep it.", 0.2),
    ('k4', 'MODEL', "ReLU of minus two... zero. ReLU of three... three. That's it?!",
     "Relu of minus two... zero. Relu of three... three. That's it?!", 0.2),
    ('k6', 'MODEL', "So the bend goes after every layer?", None, 0.2),
    ('p6b', 'TEACHER', "Yes. Multiply, add, then bend. Every layer, every neuron.", None, 0.3),
    ('p7', 'NAR', "That's it. That one bend lets each neuron fold the space. Many folds together can wrap around the ring.", None, 0.2),
    ('p8', 'NAR', "In code, it's one word. Activation equals relu. Same network, same data. Ninety nine percent.", None, 0.3),
    ('p9', 'TEACHER', "Without a bend, any deep network is just one straight line. The bend is what makes deep learning deep.", None, 0.2),
    ('k5', 'MODEL', "One tiny bend. Ninety nine percent. I'm bending everything from now on.", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_relu.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


P = Plot(240, 320, 840, 860, XR, YR)


def rings(c, tg, t0=-99, a=1.0, r=7):
    for p, lab in zip(Xtr, ytr):
        c.arc(P.X(p[0]), P.Y(p[1]), r, 0, 2 * math.pi); fill(c, RIPE if lab == 0 else UNRIPE, a * appear(tg, t0))


def board(c, tg):
    # ---- hook: the flat network's useless map + a coin
    if tg < T['p1'][0] - 0.2:
        decision_map(c, P, G_FLAT, 1.0, 0.4); rings(c, tg)
        label_tag(c, 540, 930, 'TEST: %s' % pct(S_FLAT), back((tg - at('h1', 'worse')) / 0.35), col='#ff8a7a', size=90, rot=-0.05)
        k = appear(tg, at('h1', 'coin flip'))
        if k > 0:
            c.save(); c.translate(870, 420); c.scale(math.cos(tg * 14), 1)
            c.arc(0, 0, 70, 0, 2 * math.pi); fs(c, rgb('#e3b341'), 5, k); text(c, '50%', 0, 16, 44, INK, a=k); c.restore()
        if tg > T['h2'][0] + 0.2:
            decision_map(c, P, G_BENT, clamp((tg - at('h2', 'add it')) / 0.8), 0.5); rings(c, tg)
            label_tag(c, 540, 1040, 'WITH IT: %s' % pct(S_BENT), back((tg - at('h2', 'ninety nine')) / 0.35), size=80, rot=0.04)
        return
    # ---- the puzzle and the spinning line
    if tg < T['p3'][0] - 0.2:
        axes(c, P, 1.0)
        rings(c, tg, T['p1'][0] + 0.2)
        a = appear(tg, at('p1', 'blue')); chalk(c, 'blue: middle', 540, 920, 50, a, UNRIPE)
        a2 = appear(tg, at('p1', 'orange')); chalk(c, 'orange: the ring', 540, 990, 50, a2, RIPE)
        if tg > at('p1', 'straight line'):
            ang = (tg - at('p1', 'straight line')) * 1.3
            dx, dy = math.cos(ang), math.sin(ang)
            c.save(); c.rectangle(P.b[0], P.b[1], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.clip()
            line(c, 540 - dx * 600, 590 - dy * 600, 540 + dx * 600, 590 + dy * 600, 7, RED); c.restore()
        label_tag(c, 540, 1070, 'LINE: %s' % pct(S_LINE), back((tg - at('p2', 'thirty eight')) / 0.35), col='#ff8a7a', size=70, rot=-0.04)
        return
    # ---- by hand: two layers = one line
    if tg < T['p6'][0] - 0.2:
        for k, (lab, t0) in enumerate((('x', at('p3', 'layer one')), ('x 2', at('p3', 'layer one')), ('x 3', at('p3', 'layer two')), ('out', at('p3', 'what comes')))):
            a = appear(tg, t0); x = 160 + k * 250
            if k in (1, 2): rr(c, x - 90, 330, 180, 110, 20); fs(c, CYAN, 4, a); chalk(c, lab, x, 400, 56, a, INK)
            else: chalk(c, lab, x, 400, 60, a, YEL)
            if k < 3: line(c, x + 90 if k else x + 40, 385, x + 160, 385, 5, CH, a)
        rows = [('1', '2', '6', at('k2', 'one times')), ('2', '4', '12', at('k3', 'four'))]
        for j, (x0, h1, o, t0) in enumerate(rows):
            for k, v in enumerate((x0, h1, o)):
                chalk(c, v, (160, 410, 910)[k] if k != 2 else 910, 520 + j * 80, 60, appear(tg, t0 + 0.5 * k), CH)
        Pl = Plot(220, 700, 860, 1060, (0, 3), (0, 18))
        kl = appear(tg, at('k3', 'six times'))
        if kl > 0:
            axes(c, Pl, kl, 'x', 'out')
            line(c, Pl.X(0), Pl.Y(0), Pl.X(3), Pl.Y(18), 7, YEL, kl)
            for xx in (1, 2): c.arc(Pl.X(xx), Pl.Y(6 * xx), 12, 0, 2 * math.pi); fill(c, RED, kl)
            chalk(c, 'out = 6 x', 680, 780, 60, kl, YEL)
        label_tag(c, 540, 640, 'STILL A LINE: %s' % pct(S_FLAT), back((tg - at('p5', 'thirty three')) / 0.35), col='#ff8a7a', size=64, rot=-0.03)
        return
    # ---- ReLU
    if tg < T['p8'][0] - 0.2:
        if tg < T['p7'][0] - 0.2:
            Pr = Plot(180, 330, 900, 820, (-4, 4), (-1, 4))
            axes(c, Pr, 1.0, 'input', 'ReLU')
            line(c, Pr.X(0), Pr.Y(-1), Pr.X(0), Pr.Y(4), 2, CH, 0.4)
            kr = appear(tg, at('p6', 'relu'))
            line(c, Pr.X(-4), Pr.Y(0), Pr.X(0), Pr.Y(0), 8, CYAN, kr); line(c, Pr.X(0), Pr.Y(0), Pr.X(4), Pr.Y(4), 8, CYAN, kr)
            chalk(c, 'negative -> 0', 360, 870, 50, appear(tg, at('p6', 'negative')), CH)
            chalk(c, 'positive -> keep', 760, 870, 50, appear(tg, at('p6', 'otherwise')), CH)
            chalk(c, 'ReLU(x) = max(0, x)', 540, 960, 60, appear(tg, at('p6', 'otherwise') + 0.6), YEL)
            chalk(c, 'each layer: multiply, add, BEND', 540, 1050, 52, appear(tg, at('p6b', 'multiply')), CYAN, maxw=900)
            for xx, w0 in ((-2, 'minus two'), (3, 'of three')):
                a = appear(tg, at('k4', w0))
                c.arc(Pr.X(xx), Pr.Y(max(0, xx)), 16, 0, 2 * math.pi); fs(c, RED, 4, a)
                chalk(c, 'ReLU(%d) = %d' % (xx, max(0, xx)), Pr.X(xx), Pr.Y(max(0, xx)) - 36, 44, a, RED)
            return
        axes(c, P, 1.0)
        decision_map(c, P, G_BENT, clamp((tg - at('p7', 'many folds')) / 1.2), 0.5)
        rings(c, tg)
        ks = clamp((tg - at('p7', 'fold')) / 2.0)
        for j in range(8):
            ang = j * math.pi / 4 + 0.2
            if ks * 8 > j:
                dx, dy = math.cos(ang), math.sin(ang); ox, oy = 540 + dx * 200, 590 + dy * 200
                c.save(); c.rectangle(P.b[0], P.b[1], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.clip()
                line(c, ox - dy * 300, oy + dx * 300, ox + dy * 300, oy - dx * 300, 4, YEL, 0.7); c.restore()
        chalk(c, 'each ReLU neuron = one fold', 540, 930, 50, appear(tg, at('p7', 'fold')), YEL, maxw=900)
        return
    # ---- code
    if tg < T['p9'][0] - 0.2:
        src = ("from sklearn.neural_network import MLPClassifier\n"
               "for act in ['identity', 'relu']:     # no bend vs bend\n"
               "    net = MLPClassifier((8, 8), activation=act,\n"
               "                        max_iter=3000, random_state=2)\n"
               "    net.fit(X_train, y_train)\n"
               "    print(act, net.score(X_test, y_test))")
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 470, src, T['p8'][0], T['p8'][0] + 2.4, tg, size=28,
                   out_lines=['identity %.3f' % S_FLAT, 'relu %.3f' % S_BENT], t_out=at('p8', 'same network'),
                   hl=[(2, at('p8', 'activation'), T['p8'][1] + 0.3)])
        chalk(c, 'no bend: %s' % pct(S_FLAT), 540, 860, 64, appear(tg, at('p8', 'same network')), RED)
        chalk(c, 'ReLU: %s' % pct(S_BENT), 540, 970, 72, appear(tg, at('p8', 'ninety nine')), (0.5, 1, 0.6))
        return
    chalk(c, 'no bend: layers = one line', 540, 420, 60, appear(tg, at('p9', 'without a bend')), RED, maxw=900)
    chalk(c, 'bend: layers = any shape', 540, 540, 60, appear(tg, at('p9', 'the bend is')), (0.5, 1, 0.6), maxw=900)
    Pm = Plot(390, 620, 690, 920, XR, YR)
    decision_map(c, Pm, G_BENT, appear(tg, at('p9', 'deep learning')), 0.5)
    stamp(c, 540, 1010, 'NONLINEARITY', (tg - at('p10', 'follow')) / 0.3, size=74, col='#f2a03a', rot=-0.04)


def setup():
    p = VL.point
    p('h2', 'one tiny', (540, 600))
    p('p3', None, (410, 385)); p('p3', 'layer two', (660, 385)); p('p3', 'what comes', (910, 400))
    p('p4', None, (160, 600)); p('p6', None, (540, 600)); p('p6', 'negative', (360, 870)); p('p6', 'otherwise', (760, 870))
    p('p6b', None, (540, 1050)); p('p9', None, (540, 420)); p('p9', 'the bend is', (540, 540))
    rb = VL.robot_board
    rb(T['k2'][0] - 0.5, T['k2'][1] + 0.2, (660, 530)); rb(T['k3'][0] - 0.5, T['k3'][1] + 0.2, (680, 780))
    rb(T['k4'][0] - 0.5, T['k4'][1] + 0.2, (600, 650))
    VL.high_five(T['k4'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'worried'), ('k1', 'angry'), ('k2', 'happy'), ('k3', 'shocked'), ('k4', 'shocked'), ('k5', 'happy'), ('k6', 'worried')):
        if during(i, 0.4): rk['mood'] = m
    hk = lambda c_: (hook_banner(c_, tg, [('16 NEURONS', CYAN, 100, 0), ('WORSE THAN', RED, 90, 0.3), ('A COIN FLIP', RED, 100, 0.45)],
                                 0.05, at('h1', 'coin flip') + 0.9),
                     hook_banner(c_, tg, [('1 TINY FUNCTION', YEL, 96, 0), ('-> 99%', (0.5, 1, 0.6), 120, 0.3)], at('h2', 'one tiny'), T['h2'][1] + 0.3, y=560))
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, 'WORSE THAN A COIN FLIP', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)])])
E.SHAKES[:] = [(at('h1', 'worse'), 18), (at('k3', 'straight line'), 12)]


def plan_sfx():
    s = sfx
    s(0.1, 'sweep', 0.5); s(at('h1', 'sixteen'), 'pop'); s(at('h1', 'worse'), 'trombone', 0.7); s(at('h1', 'coin flip'), 'boing', 0.6)
    s(at('h2', 'one tiny'), 'whoosh', 0.7); s(at('h2', 'ninety nine'), 'chime'); s(at('h2', 'ninety nine') + 0.05, 'applause', 0.35)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    s(T['p1'][0] + 0.2, 'sweep', 0.6)
    for k in range(5): s(at('p1', 'straight line') + k * 0.6, 'swish', 0.4)
    s(at('p2', 'thirty eight'), 'buzz', 0.6)
    s(at('k2', 'one times'), 'chalk', 0.6); s(at('k3', 'four'), 'chalk', 0.6); s(at('k3', 'straight line'), 'ding')
    s(at('p5', 'thirty three'), 'buzz', 0.6)
    s(at('p6', 'relu'), 'sweep', 0.6); s(at('k4', 'minus two'), 'boing', 0.6); s(at('k4', 'of three'), 'plink_hi')
    s(at('k4', "that's it"), 'rimshot', 0.4)
    for k in range(8): s(at('p7', 'fold') + k * 0.25, 'snip', 0.4)
    s(at('p7', 'many folds'), 'sweep', 0.6)
    for k in range(3): s(T['p8'][0] + k * 0.8, 'typing')
    s(at('p8', 'ninety nine'), 'chime')
    s(T['k5'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.4, at('h1', 'coin flip') + 0.5, at('h2', 'ninety nine') + 0.4, at('p1', 'straight line') + 1.0, at('p2', 'thirty eight') + 0.6,
            at('k2', 'six') + 0.4, at('k3', 'straight line') + 0.6, at('p5', 'thirty three') + 0.6, at('k4', 'of three') + 0.6,
            at('p7', 'many folds') + 1.2, at('p8', 'ninety nine') + 0.5, at('p9', 'deep learning') + 0.6, T['k5'][0] + 0.5, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=34, bpm=102))
