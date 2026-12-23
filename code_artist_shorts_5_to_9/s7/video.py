"""
SHORT 7 (9:16, about 2 min): THE FORMULA INSIDE EVERY AI (a model is a line) - The Code Artist, from ML Part 1
Hook: y = w x + b, the tiny formula at the bottom of every model.  One concept: weight and bias, training = finding them.
By hand: rooms [1,2,3], rent [2,4,5] (hundreds); w=1, b=1 -> [2,3,4]; w=1.5, b=0.67 -> [2.17, 3.67, 5.17].
Code: numpy, w * rooms + b.

Usage:  python video.py all   -> short_line.mp4 + .srt     |   python video.py stills | render | mix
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

ROOMS = np.array([1, 2, 3]); RENT = np.array([2, 4, 5])
G1 = 1.0 * ROOMS + 1.0; G2 = np.round(1.5 * ROOMS + 0.67, 2)

L = [
    ('h1', 'MODEL', "Every A I prediction starts with this tiny formula. Even the giant ones.", None, 0.15),
    ('h2', 'TEACHER', "y equals w x plus b. Learn this, and you'll know what training really means. Watch.", None, 0.3),
    ('p1', 'NAR', "Let's predict rent from the number of rooms. One room, two hundred dollars. Two rooms, four hundred. Three rooms, five hundred.", None, 0.2),
    ('p2', 'TEACHER', "We'll guess the rent with a straight line. Rent equals w times rooms, plus b.", None, 0.2),
    ('k1', 'MODEL', "What are w and b?", None, 0.2),
    ('p3', 'TEACHER', "w is the weight. It sets how steep the line is: how much the rent goes up for each extra room. b is the bias. It's where the line starts.", None, 0.2),
    ('p4', 'TEACHER', "Let's guess. w equals one, and b equals one. Work out the rent for one, two and three rooms, in hundreds.", None, 0.2),
    ('k2', 'MODEL', "One times one, plus one, is two. Two plus one, three. Three plus one, four.", None, 0.2),
    ('p5', 'TEACHER', "The real rents were two, four and five. How did we do?", None, 0.2),
    ('k3', 'MODEL', "Perfect for one room. Too low for two and three. My line is too flat!", None, 0.2),
    ('p6', 'TEACHER', "So make it steeper. Try w equals one point five, and b equals zero point six seven.", None, 0.2),
    ('k4', 'MODEL', "Two point one seven. Three point six seven. Five point one seven. Much closer!", None, 0.3),
    ('p7', 'NAR', "Training a model means exactly this: finding the w and b that make the line fit the data best. In code with numpy, the whole model is one line.", None, 0.3),
    ('p8', 'TEACHER', "Big A I models work the same way. Just with billions of w's and b's instead of two.", None, 0.2),
    ('k5', 'MODEL', "Two numbers today. Billions tomorrow. I'm going to need a bigger head.", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_line.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


P = Plot(190, 330, 960, 760, (0, 4), (0, 6.5))


def line_wb(c, w, b, col, a=1.0, k=1.0):
    x1 = lerp(0, 4, k); line(c, P.X(0), P.Y(b), P.X(x1), P.Y(w * x1 + b), 7, col, a)


def board(c, tg):
    # ---- hook: the formula, then a line sweeping through many datasets
    if tg < T['p1'][0] - 0.2:
        k = appear(tg, 0.1)
        c.save(); c.translate(540, 600); c.scale(0.6 + 0.4 * back((tg - 0.1) / 0.5), 0.6 + 0.4 * back((tg - 0.1) / 0.5))
        text(c, 'y = w x + b', 0, 40, 150, YEL, a=k); c.restore()
        for j, lab in enumerate(('prices', 'weather', 'images', 'language')):
            a = appear(tg, at('h1', 'even') + j * 0.25)
            rr(c, 90 + j * 235, 860, 210, 90, 16); fs(c, CYAN, 4, a); chalk(c, lab, 195 + j * 235, 918, 38, a, INK)
        return
    # ---- the data and the line
    if tg < T['p7'][0] - 0.2:
        axes(c, P, appear(tg, T['p1'][0]), 'rooms', 'rent ($100s)')
        for v in (1, 2, 3): chalk(c, str(v), P.X(v), 800, 36, appear(tg, T['p1'][0]))
        for v in (2, 4, 6): chalk(c, str(v), 170, P.Y(v) + 12, 34, appear(tg, T['p1'][0]), CH, 'r')
        for k, (x, y, w0) in enumerate(zip(ROOMS, RENT, ('one room', 'two rooms', 'three rooms'))):
            a = appear(tg, at('p1', w0))
            c.arc(P.X(x), P.Y(y), 14, 0, 2 * math.pi); fs(c, YEL, 4, a)
        chalk(c, 'rent = w x rooms + b', 540, 870, 62, appear(tg, at('p2', 'rent equals')), YEL, maxw=900)
        if T['p3'][0] - 0.2 < tg < T['p4'][0] - 0.2:
            chalk(c, 'w = weight (steepness)', 540, 960, 50, appear(tg, at('p3', 'weight')), CYAN, maxw=900)
            chalk(c, 'b = bias (where it starts)', 540, 1040, 50, appear(tg, at('p3', 'bias')), (0.5, 1, 0.6), maxw=900)
            kw = appear(tg, at('p3', 'steep'))
            if kw > 0:
                ang = 0.6 + 0.4 * math.sin((tg - at('p3', 'steep')) * 3)
                line_wb(c, ang * 2, 1.0, CYAN, kw)
            kb = appear(tg, at('p3', 'where the line'))
            if kb > 0:
                c.arc(P.X(0), P.Y(1.0), 14, 0, 2 * math.pi); fs(c, (0.5, 1, 0.6), 4, kb)
        if tg > T['p4'][0] - 0.2:
            g1 = appear(tg, at('p4', 'w equals one'))
            line_wb(c, 1, 1, CYAN, g1 * (0.35 if tg > at('p6', 'try') else 1), clamp((tg - at('p4', 'w equals one')) / 0.8))
            chalk(c, 'w = 1, b = 1', 330, 960, 44, g1, CYAN)
            ws = ['is two', 'three.', 'four.']
            for k in range(3):
                a = appear(tg, at('k2', ws[k]))
                c.arc(P.X(ROOMS[k]), P.Y(G1[k]), 11, 0, 2 * math.pi); fill(c, CYAN, a)
                chalk(c, '%d' % G1[k], 230 + k * 100, 1030, 46, a, CYAN)
            kr = appear(tg, at('k3', 'too low'))
            for k in (1, 2):
                line(c, P.X(ROOMS[k]) + 16, P.Y(G1[k]), P.X(ROOMS[k]) + 16, P.Y(RENT[k]), 5, RED, kr)
            chalk(c, 'too flat!', 330, 1090, 44, appear(tg, at('k3', 'too flat')), RED)
            g2 = appear(tg, at('p6', 'try'))
            line_wb(c, 1.5, 0.67, (0.5, 1, 0.6), g2, clamp((tg - at('p6', 'try')) / 0.8))
            chalk(c, 'w = 1.5, b = 0.67', 750, 960, 44, g2, (0.5, 1, 0.6))
            ws2 = ['two point', 'three point', 'five point']
            for k in range(3):
                a = appear(tg, at('k4', ws2[k]))
                chalk(c, '%.2f' % G2[k], 620 + k * 130, 1030, 44, a, (0.5, 1, 0.6))
            chalk(c, 'closer!', 750, 1090, 44, appear(tg, at('k4', 'much closer')), (0.5, 1, 0.6))
        return
    # ---- code
    if tg < T['p8'][0] - 0.2:
        src = ("import numpy as np\n"
               "rooms = np.array([1, 2, 3])\n"
               "rent = np.array([2, 4, 5])      # in $100s\n"
               "w, b = 1.5, 0.67\n"
               "print(w * rooms + b)            # the whole model")
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 420, src, T['p7'][0] + 0.5, T['p7'][0] + 2.9, tg, size=30,
                   out_lines=['[2.17 3.67 5.17]'], t_out=at('p7', 'one line'), hl=[(4, at('p7', 'in code'), T['p7'][1] + 0.3)])
        chalk(c, 'training = finding w and b', 540, 860, 62, appear(tg, at('p7', 'finding')), YEL, maxw=900)
        return
    # ---- takeaway: billions
    chalk(c, 'our model: 2 numbers', 540, 420, 62, appear(tg, at('p8', 'same way')), CH)
    chalk(c, 'big AI: billions', 540, 530, 70, appear(tg, at('p8', 'billions')), YEL)
    ka = appear(tg, at('p8', 'billions'))
    r = np.random.default_rng(5)
    for j in range(int(60 * ka)):
        chalk(c, r.choice(['w', 'b']), 120 + r.uniform(0, 840), 620 + r.uniform(0, 300), 34, 0.8, CYAN)
    stamp(c, 540, 1040, 'y = w x + b', (tg - at('p10', 'follow')) / 0.3, size=80, col='#f2a03a', rot=-0.04)


def setup():
    p = VL.point
    p('h2', 'y equals', (540, 600)); p('p2', None, (540, 870)); p('p3', None, (540, 960)); p('p3', 'b is', (P.X(0), P.Y(1)))
    p('p4', None, (330, 960)); p('p5', None, (P.X(2), P.Y(4))); p('p6', None, (750, 960)); p('p8', None, (540, 530))
    rb = VL.robot_board
    rb(T['k2'][0] - 0.5, T['k2'][1] + 0.2, (330, 1030)); rb(T['k3'][0] - 0.5, T['k3'][1] + 0.2, (P.X(3), P.Y(4.5)))
    rb(T['k4'][0] - 0.5, T['k4'][1] + 0.2, (750, 1030))
    VL.high_five(T['k4'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'happy'), ('k1', 'worried'), ('k2', 'happy'), ('k3', 'worried'), ('k4', 'happy'), ('k5', 'shocked')):
        if during(i, 0.4): rk['mood'] = m
    hk = lambda c_: (hook_banner(c_, tg, [('INSIDE EVERY AI:', CH, 84, 0), ('THIS FORMULA', YEL, 110, 0.25)], 0.05, at('h1', 'even') - 0.1, y=860),
                     hook_banner(c_, tg, [('THIS IS WHAT', CH, 84, 0), ('TRAINING MEANS', YEL, 100, 0.25)], at('h2', 'learn this'), T['h2'][1] + 0.3, y=860))
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, 'THE FORMULA INSIDE AI', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)])])
E.SHAKES[:] = [(0.4, 12), (at('k3', 'too flat'), 8)]


def plan_sfx():
    s = sfx
    s(0.1, 'thud'); s(0.15, 'chime', 0.6)
    for j in range(4): s(at('h1', 'even') + j * 0.25, 'pop', 0.5)
    s(at('h2', 'learn this'), 'whoosh', 0.7)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    for w0 in ('one room', 'two rooms', 'three rooms'): s(at('p1', w0), 'plink', 0.6)
    s(at('p2', 'rent equals'), 'chalk'); s(at('p3', 'steep'), 'swish', 0.5); s(at('p3', 'where the line'), 'pop', 0.6)
    s(at('p4', 'w equals one'), 'sweep', 0.6)
    for w0 in ('is two', 'three.', 'four.'): s(at('k2', w0), 'plink_hi', 0.6)
    s(at('k3', 'too flat'), 'buzz', 0.6)
    s(at('p6', 'try'), 'sweep', 0.6)
    for w0 in ('two point', 'three point', 'five point'): s(at('k4', w0), 'plink_hi', 0.6)
    s(at('k4', 'much closer'), 'chime')
    for k in range(3): s(T['p7'][0] + 0.5 + k * 0.8, 'typing')
    s(at('p8', 'billions'), 'sweep', 0.7)
    s(T['k5'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.5, at('h1', 'even') + 1.0, at('h2', 'learn this') + 0.5, at('p1', 'three rooms') + 0.8, at('p3', 'bias') + 0.8,
            at('k2', 'four.') + 0.5, at('k3', 'too flat') + 0.5, at('k4', 'much closer') + 0.5, at('p7', 'one line') + 0.8,
            at('p8', 'billions') + 1.0, T['k5'][0] + 0.5, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=37, bpm=94))
