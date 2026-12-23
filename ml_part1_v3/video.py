"""
MACHINE LEARNING, PART 1 (v3): HOW A MACHINE LEARNS, STEP BY STEP (The Code Artist)
FINGERPRINT: seed 50112 | entry: a ripe mango with no rules | lens: the beginner (the robot works every step by hand) |
structure: by hand on the board -> the same thing in code | comparison worlds: a mango stall, apartment rent, a hill in a power cut |
running gag: "Am I conscious yet?"

Teaches: rules vs examples, data tables (samples, features, label), turning everything into numbers,
a line model, predictions, errors, mean squared error, the nudge test, the gradient, learning rate,
gradient descent by hand and in a loop, hyperparameters, batches and epochs. Every number is computed here.

Usage:  python video.py all   (voices + render + sound -> ml_part1.mp4 + ml_part1.srt)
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

# ------------------------------------------------------------------ the real numbers
RX = np.array([1., 2., 3.]); RY = np.array([2., 4., 5.])
loss = lambda w, b: float(np.mean((w * RX + b - RY) ** 2))
P0 = 1 * RX + 1; E0 = P0 - RY; L0 = loss(1, 1); L_NUDGE = loss(1.01, 1)
GW = 2 * np.mean(E0 * RX); GB = 2 * np.mean(E0); W1_, B1_ = 1 - 0.1 * GW, 1 - 0.1 * GB; L1 = loss(W1_, B1_)


def descend(lr, steps=200, w=0.0, b=0.0):
    hist = [(w, b, loss(w, b))]
    for _ in range(steps):
        p = w * RX + b; w, b = w - lr * 2 * np.mean((p - RY) * RX), b - lr * 2 * np.mean(p - RY)
        hist.append((w, b, loss(w, b) if abs(w) < 1e6 else float('inf')))
    return hist


GOOD = descend(0.1); BAD = descend(0.3, 12)
f2 = lambda v: '%.2f' % v

# ------------------------------------------------------------------ script
L = [
    ('ch1', 'CARD', 'Rules or Examples', None, 0),
    ('a1', 'NAR', "Normal programs follow rules that a person wrote. Machine learning is different: the computer finds the rules by itself, from examples. Today our teacher shows the robot how, one step at a time.", None, 0.3),
    ('k1', 'MODEL', "Rules are easy. I'll just write them.", None, 0.2),
    ('a2', 'TEACHER', "Then write me the rules for a ripe mango.", None, 0.2),
    ('k2', 'MODEL', "Easy. If it's yellow, it's ripe.", None, 0.2),
    ('a3', 'TEACHER', "Some ripe mangoes stay green.", None, 0.2),
    ('k3', 'MODEL', "Then, if it's soft, it's ripe.", None, 0.2),
    ('a4', 'TEACHER', "A bruised mango is soft too.", None, 0.2),
    ('k4', 'MODEL', "Then, if it's soft, and yellow, and not bruised, and... this could take forever.", None, 0.3),
    ('a5', 'TEACHER', "Exactly. So machine learning flips it around. Instead of rules, we give the computer lots of examples, each with the right answer. It works out the rules by itself.", None, 0.3),
    ('a6', 'NAR', "A computer scientist named Arthur Samuel gave this idea its name, machine learning, in 1959. His checkers program got better by replaying games from an expert's guide, with nobody typing in the best moves.",
     "A computer scientist named Arthur Samuel gave this idea its name, machine learning, in nineteen fifty nine. His checkers program got better by replaying games from an expert's guide, with nobody typing in the best moves.", 0.6),

    ('ch2', 'CARD', 'Data Is a Table', None, 0),
    ('b1', 'TEACHER', "Every example goes into a table. Let's try to predict apartment rent.", None, 0.2),
    ('b2', 'TEACHER', "Each row is one apartment. A row is called a sample. Each column describes it: the number of rooms, and the distance to the station. Those columns are called features.", None, 0.2),
    ('k5', 'MODEL', "Rows are things. Columns are facts about them.", None, 0.2),
    ('b3', 'TEACHER', "Perfect! And the column we want to predict, the rent, is called the label.", None, 0.2),
    ('k6', 'MODEL', "The label is the answer column.", None, 0.3),
    ('b4', 'NAR', "Real tables are messy. A missing value here. A one room flat listed at three thousand square metres there. Cleaning this up is a big part of the job.", None, 0.2),
    ('k7', 'MODEL', "Three thousand square metres? A palace!", None, 0.2),
    ('b5', 'TEACHER', "A typo palace. We fix it before training.", None, 0.3),
    ('b6', 'NAR', "In Python, the pandas library holds tables like this. One line picks out the feature columns, called capital X. Another picks out the label, called small y.", None, 0.6),

    ('ch3', 'CARD', 'Everything Becomes Numbers', None, 0),
    ('c1', 'MODEL', "What if a feature is a word, like the city?", None, 0.2),
    ('c2', 'TEACHER', "Computers only understand numbers, so everything gets turned into numbers.", None, 0.2),
    ('c3', 'TEACHER', "A city becomes a row of switches, one per city. Paris, Tokyo, Lagos. The right switch is one, and the others are zero.", None, 0.2),
    ('k8', 'MODEL', "So Tokyo is zero, one, zero!", None, 0.2),
    ('c4', 'TEACHER', "Yes! That's called one hot encoding.", None, 0.3),
    ('c5', 'NAR', "A photo becomes numbers too. It's a grid of tiny squares called pixels, and each pixel is three numbers: how much red, green and blue, each from zero to two hundred and fifty five.", None, 0.2),
    ('k9', 'MODEL', "So a selfie is just a very big table of numbers.", None, 0.2),
    ('c6', 'TEACHER', "A very, very big table. Exactly.", None, 0.3),
    ('c7', 'NAR', "Some names you'll hear. One number is a scalar. A list of numbers is a vector. A table is a matrix. And a stack of tables, like the red, green and blue layers of a photo, is a tensor.", None, 0.6),

    ('ch4', 'CARD', 'A Model Is a Line', None, 0),
    ('d1', 'TEACHER', "Now let's predict rent. We'll keep it simple, with one feature: the number of rooms.", None, 0.2),
    ('d2', 'NAR', "Three apartments. One room rents for two hundred dollars a week. Two rooms, four hundred. Three rooms, five hundred. On a graph, that's three dots.", None, 0.2),
    ('d3', 'TEACHER', "The simplest model is a straight line. Rent equals w times rooms, plus b. w is the weight: how steep the line is. b is the bias: where the line starts.", None, 0.2),
    ('k10', 'MODEL', "Let me guess. w is one, and b is one.", None, 0.2),
    ('d4', 'TEACHER', "Good first guess. Now predict the rent for one room.", None, 0.2),
    ('k11', 'MODEL', "One times one, plus one. Two!", None, 0.2),
    ('d5', 'TEACHER', "Two rooms?", None, 0.2),
    ('k12', 'MODEL', "Two times one, plus one. Three.", None, 0.2),
    ('d6', 'TEACHER', "And three rooms?", None, 0.2),
    ('k13', 'MODEL', "Three plus one. Four.", None, 0.3),
    ('d7', 'NAR', "In NumPy, w times x multiplies every number in the list at once, so one line predicts all three apartments. Two, three, four.", None, 0.6),

    ('ch5', 'CARD', 'How Wrong Is It?', None, 0),
    ('e1', 'TEACHER', "So, how good is your line? Compare each guess with the real rent.", None, 0.2),
    ('k14', 'MODEL', "Two versus two. Perfect! Three versus four, off by one. Four versus five, off by one.", None, 0.2),
    ('e2', 'TEACHER', "Those differences are called errors. Guess minus answer. Now square each one.", None, 0.2),
    ('k15', 'MODEL', "Zero squared is zero. Minus one squared is one. Minus one squared is one.", None, 0.2),
    ('e3', 'TEACHER', "Why square? So minus errors and plus errors can't cancel out, and big mistakes count extra.", None, 0.2),
    ('e4', 'TEACHER', "Now take the average.", None, 0.2),
    ('k16', 'MODEL', "Zero plus one plus one is two. Divided by three. Zero point six seven.", None, 0.3),
    ('e5', 'NAR', "That number is the mean squared error, called the loss. One number that says how wrong the whole model is. Training has one goal: make the loss smaller. In code, it's one line.", None, 0.6),

    ('ch6', 'CARD', 'Which Way Is Downhill?', None, 0),
    ('f1', 'MODEL', "So how do I make the loss smaller? Just guess again?", None, 0.2),
    ('f2', 'TEACHER', "Try a tiny nudge. Make w a little bigger, one point zero one, and check the loss again.", None, 0.2),
    ('k17', 'MODEL', "Zero point six three. It went down!", None, 0.2),
    ('f3', 'TEACHER', "So a bigger w is the right direction. How fast the loss changes when you nudge a weight is called the slope, or the gradient.", None, 0.3),
    ('f4', 'NAR', "Picture the loss as a hill, and you're standing on it at night during a power cut. You can't see the bottom, but you can feel which way the ground tilts under your feet. The gradient is that tilt. Step the other way, downhill.", None, 0.3),
    ('f5', 'NAR', "There's a formula for the tilt, so you don't have to test nudges. For w, it's two times the average of error times input. Here, that's minus three point three.", None, 0.2),
    ('k18', 'MODEL', "Minus means the loss goes down as w goes up. So w should go up.", None, 0.2),
    ('f6', 'TEACHER', "And how big a step? That's called the learning rate. Let's use zero point one. New w equals old w, minus learning rate times gradient.", None, 0.2),
    ('k19', 'MODEL', "One, minus zero point one times minus three point three. One point three three!", None, 0.3),
    ('f7', 'NAR', "Do the same for b, and the loss drops from zero point six seven to zero point zero nine, in a single step. That's gradient descent.", None, 0.6),

    ('ch7', 'CARD', 'Step Size Matters', None, 0),
    ('g1', 'TEACHER', "Now, repeat it. Start from zero, and take two hundred steps.", None, 0.2),
    ('g2', 'NAR', "Watch the line swing into place, while the loss falls from fifteen to almost zero. The best line has w equal to one point five, and b equal to zero point six seven.", None, 0.2),
    ('k20', 'MODEL', "I trained a line!", None, 0.3),
    ('g3', 'TEACHER', "Now, what if the learning rate is too big? Try zero point three.", None, 0.2),
    ('g4', 'NAR', "Each step jumps over the valley and lands higher than before. Fifteen. Then eighty one. Five steps in, nearly seventy thousand. The numbers explode, until the computer just says NaN. Not a number.",
     "Each step jumps over the valley and lands higher than before. Fifteen. Then eighty one. Five steps in, nearly seventy thousand. The numbers explode, until the computer just says nan. Not a number.", 0.2),
    ('k21', 'MODEL', "My line flew off the board!", None, 0.2),
    ('g5', 'TEACHER', "Too small is slow. Too big explodes. Picking the learning rate is part of the job.", None, 0.3),
    ('g6', 'NAR', "Settings you choose yourself, like the learning rate, are called hyperparameters. And with millions of rows, each step uses a small random batch of rows instead of all of them. One full pass through every row is called an epoch.", None, 0.6),

    ('ch8', 'CARD', "The Line's Limit", None, 0),
    ('h1', 'MODEL', "So can a line learn anything?", None, 0.2),
    ('h2', 'TEACHER', "Look at this fruit data. Ripe and unripe, curled around each other like two moons.", None, 0.2),
    ('k22', 'MODEL', "This way? That way? No line works!", None, 0.2),
    ('h3', 'NAR', "No straight line can split them. In part two, we try models that don't draw lines at all: neighbours, trees and forests.", None, 0.3),
    ('k23', 'MODEL', "Am I conscious yet?", None, 0.2),
    ('k24', 'TEACHER', "No. But you can do gradient descent by hand!", None, 0.2),
    ('k25', 'MODEL', "I'll take it.", None, 2.0),
]

SH = Show(HERE, L, VOICES, 'ml_part1.mp4', part_label='MACHINE LEARNING  |  PART 1')
at, T, SPK = SH.at, SH.T, SH.SPK
LS = Lesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


# ------------------------------------------------------------------ boards
def mango(c, x, y, s, col, a=1.0):
    c.save(); c.translate(x, y); c.rotate(0.4); c.scale(s, s * 0.75); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore(); fs(c, col, 4, a)


def b_rules(c, tg):
    if tg < T['a5'][0]:
        chalk(c, 'RULES FOR A RIPE MANGO', 600, 190, 52, appear(tg, T['a2'][0]), YEL)
        rows = [('IF yellow -> ripe', at('k2', 'yellow'), CH), ('...ripe ones can stay green', T['a3'][0] + 0.3, RED),
                ('IF soft -> ripe', at('k3', 'soft'), CH), ('...bruised ones are soft too', T['a4'][0] + 0.3, RED),
                ('IF soft AND yellow AND NOT bruised AND ...', at('k4', 'and yellow'), CH)]
        for k, (s, t0, col) in enumerate(rows): chalk(c, s, 190, 280 + k * 75, 44, appear(tg, t0), col, 'l', maxw=900)
        mango(c, 1130, 300, 1.3, rgb('#f2b632'), appear(tg, T['a2'][0])); mango(c, 1130, 450, 1.3, rgb('#7cb342'), appear(tg, T['a3'][0]))
        return
    chalk(c, 'EXAMPLES  ->  computer finds the rules', 700, 190, 48, appear(tg, at('a5', 'instead of rules')), YEL, maxw=1000)
    n = int(clamp((tg - at('a5', 'lots of examples')) / 2.5) * 24)
    for k in range(n):
        x = 200 + (k % 8) * 120; y = 290 + (k // 8) * 120
        ripe = (k * 7) % 3 != 0
        mango(c, x, y, 0.9, rgb('#f2b632') if ripe else rgb('#7cb342'))
        chalk(c, 'ripe' if ripe else 'no', x + 42, y + 50, 26, 1, YEL if ripe else CYAN)
    if tg > T['a6'][0]:
        calendar(c, 1150, 520, 'NAME', '1959', 0.9)


def b_table(c, tg):
    if tg > T['b6'][0] - 0.2:
        src = ("import pandas as pd\n"
               "df = pd.DataFrame({'rooms':      [1, 2, 3],\n"
               "                   'station_km': [0.5, 1.2, 2.0],\n"
               "                   'rent':       [2, 4, 5]})   # hundreds of dollars\n"
               "X = df[['rooms', 'station_km']]   # features\n"
               "y = df['rent']                    # label\n"
               "print(X.shape, y.shape)")
        code_board(c, tg, src, T['b6'][0], T['b6'][0] + 3.5, ['(3, 2) (3,)'], at('b6', 'another picks'),
                   [(4, at('b6', 'one line picks'), at('b6', 'another picks')), (5, at('b6', 'another picks'), T['b6'][1] + 0.3)], size=32)
        return
    a = appear(tg, T['b1'][0] + 0.3)
    heads = ['rooms', 'to station (km)', 'rent ($100s)']
    xs = [330, 620, 930]
    rows = [['1', '0.5', '2'], ['2', '1.2', '4'], ['3', '2.0', '5'], ['?', '0.8', '3'], ['1', '3000 m2?', '2']]
    for k, h in enumerate(heads): chalk(c, h, xs[k], 200, 42, a, RIPE if k == 2 else CH, maxw=260)
    line(c, 200, 225, 1080, 225, 3, CH, a)
    for r, row in enumerate(rows):
        ka = appear(tg, T['b1'][0] + 0.5 + r * 0.2) if r < 3 else appear(tg, at('b4', 'a missing') if r == 3 else at('b4', 'three thousand'))
        for k, v in enumerate(row): chalk(c, v, xs[k], 290 + r * 75, 44, ka, RED if (v in ('?', '3000 m2?')) else CH)
    ks = appear(tg, at('b2', 'a row is'))
    if ks > 0: rr(c, 200, 252, 900 * ks, 60, 10); c.set_source_rgba(*YEL, 0.25); c.fill(); chalk(c, 'sample', 1150, 292, 36, ks, YEL)
    kf = appear(tg, at('b2', 'called features'))
    if kf > 0: rr(c, 190, 170, 590, 260 + 0 * kf, 14); c.set_source_rgba(*CYAN, kf); c.set_line_width(5); c.stroke(); chalk(c, 'features', 480, 460, 36, kf, CYAN)
    kl = appear(tg, at('b3', 'called the label'))
    if kl > 0: rr(c, 830, 170, 200, 260, 14); c.set_source_rgba(*RIPE, kl); c.set_line_width(5); c.stroke(); chalk(c, 'label', 930, 460, 36, kl, RIPE)
    if tg > T['b5'][0]:
        for (x, y) in ((330, 515), (620, 590)):
            c.arc(x, y - 14, 50, 0, 2 * math.pi); c.set_source_rgba(*RED, 0.9); c.set_line_width(5); c.stroke()
        chalk(c, 'fix before training', 1000, 560, 40, appear(tg, at('b5', 'we fix')), RED, maxw=330)


def b_numbers(c, tg):
    if tg < T['c5'][0]:
        a = appear(tg, T['c3'][0])
        cities = ['Paris', 'Tokyo', 'Lagos']
        for k, nm in enumerate(cities):
            chalk(c, nm, 300 + k * 230, 260, 48, a)
            on = (k == 1) and tg > at('k8', 'tokyo')
            rr(c, 250 + k * 230, 300, 100, 100, 14); fs(c, YEL if on else rgb('#2c4a3a'), 4, a)
            chalk(c, '1' if on else '0', 300 + k * 230, 370, 54, appear(tg, at('c3', 'the right switch')) if k != 1 else appear(tg, at('k8', 'zero, one')), INK if on else CH)
        chalk(c, 'Tokyo = [0, 1, 0]', 530, 500, 56, appear(tg, at('k8', 'zero, one')), YEL)
        chalk(c, 'ONE-HOT ENCODING', 530, 610, 50, appear(tg, at('c4', 'one hot')), CYAN)
        return
    if tg < T['c7'][0]:
        kp = appear(tg, at('c5', 'pixels'))
        rng = np.random.default_rng(3)
        for i in range(8):
            for j in range(8):
                c.rectangle(200 + i * 50, 200 + j * 50, 48 * kp, 48 * kp); fill(c, tuple(rng.uniform(0.2, 1, 3)), kp)
        kz = appear(tg, at('c5', 'each pixel'))
        if kz > 0:
            c.rectangle(350, 350, 48, 48); c.set_source_rgba(1, 1, 1, kz); c.set_line_width(6); c.stroke()
            line(c, 400, 375, 620, 375, 4, CH, kz)
            for k, (nm, v, col) in enumerate((('red', 242, (1, 0.4, 0.4)), ('green', 140, (0.4, 1, 0.5)), ('blue', 40, (0.4, 0.6, 1)))):
                chalk(c, '%s = %d' % (nm, v), 760, 300 + k * 80, 48, appear(tg, at('c5', nm)), col)
            chalk(c, '0 ... 255', 760, 560, 44, appear(tg, at('c5', 'each from')), YEL)
        return
    labs = (('scalar', 'scalar'), ('vector', 'vector'), ('matrix', 'matrix'), ('tensor', 'tensor'))
    for k, (nm, w) in enumerate(labs):
        a = appear(tg, at('c7', w)); x0 = 200 + k * 260
        if a <= 0: continue
        if k == 0: rr(c, x0 + 60, 360, 60, 60, 6); fs(c, YEL, 4, a)
        if k == 1:
            for j in range(4): rr(c, x0 + 60, 250 + j * 62, 60, 58, 6); fs(c, YEL, 4, a)
        if k >= 2:
            lay = 1 if k == 2 else 3
            for z in range(lay - 1, -1, -1):
                for q in range(3):
                    for j in range(3): rr(c, x0 + 20 + q * 50 + z * 22, 280 + j * 50 - z * 22, 46, 46, 5); fs(c, (YEL, CYAN, RED)[z], 3, a)
        chalk(c, nm, x0 + 90, 560, 52, a)


P_R = Plot(200, 170, 760, 640, (0, 4), (0, 6.5))


def rent_axes(c, a=1.0):
    axes(c, P_R, a, 'rooms', 'rent')
    for k in (1, 2, 3): chalk(c, str(k), P_R.X(k), 672, 30, a)
    for v in (2, 4, 6): chalk(c, str(v), 182, P_R.Y(v) + 10, 30, a, CH, 'r')


def rent_dots(c, tg, t0=-99):
    for k, (x, y) in enumerate(zip(RX, RY)):
        kk = appear(tg, t0 + k * 0.4)
        c.arc(P_R.X(x), P_R.Y(y), 14 * back(kk) + 0.01, 0, 2 * math.pi); fill(c, RIPE, kk)


def fit_line(c, w, b, a=1.0, col=CYAN, lw=6):
    x0, x1 = 0.0, 4.0
    c.save(); c.rectangle(*P_R.b[:2], P_R.b[2] - P_R.b[0], P_R.b[3] - P_R.b[1]); c.clip()
    line(c, P_R.X(x0), P_R.Y(w * x0 + b), P_R.X(x1), P_R.Y(w * x1 + b), lw, col, a)
    c.restore()


def b_line(c, tg):
    if tg > T['d7'][0] - 0.2:
        src = ("import numpy as np\n"
               "x = np.array([1, 2, 3])     # rooms\n"
               "y = np.array([2, 4, 5])     # real rent\n"
               "w, b = 1, 1                 # first guess\n"
               "pred = w * x + b            # the line, for every apartment at once\n"
               "print(pred)")
        code_board(c, tg, src, T['d7'][0], T['d7'][0] + 3.0, ['[2 3 4]'], at('d7', 'two, three'),
                   [(4, at('d7', 'w times x'), T['d7'][1] + 0.3)], size=34)
        return
    rent_axes(c, appear(tg, T['d1'][0] + 0.3))
    rent_dots(c, tg, at('d2', 'one room'))
    chalk(c, 'rent = w x rooms + b', 1000, 220, 52, appear(tg, at('d3', 'rent equals')), YEL, maxw=420)
    chalk(c, 'w = weight (steepness)', 1000, 300, 38, appear(tg, at('d3', 'w is the weight')), CYAN, maxw=420)
    chalk(c, 'b = bias (start)', 1000, 360, 38, appear(tg, at('d3', 'b is the bias')), CYAN, maxw=420)
    kg = appear(tg, at('k10', 'w is one'))
    if kg > 0:
        chalk(c, 'w = 1, b = 1', 1000, 440, 46, kg, YEL)
        fit_line(c, 1, 1, kg)
    for k, (i, word) in enumerate((('k11', 'two!'), ('k12', 'three.'), ('k13', 'four.'))):
        if tg > at(i, word):
            x = RX[k]; c.arc(P_R.X(x), P_R.Y(x + 1), 11, 0, 2 * math.pi); fill(c, CYAN)
            chalk(c, '%d -> %d' % (x, x + 1), 1000, 520 + k * 55, 42, 1, CYAN)


def b_loss(c, tg):
    if tg > at('e5', 'in code') - 0.2:
        src = ("pred = w * x + b                  # [2, 3, 4]\n"
               "errors = pred - y                 # [0, -1, -1]\n"
               "loss = np.mean(errors ** 2)       # square, then average\n"
               "print(round(loss, 2))")
        code_board(c, tg, src, at('e5', 'in code'), T['e5'][1], ['%.2f' % L0], T['e5'][1] - 0.2, [(2, at('e5', 'in code') + 0.3, T['e5'][1] + 0.3)], size=36)
        return
    heads = ['guess', 'real', 'error', 'error^2']
    for k, h in enumerate(heads): chalk(c, h, 260 + k * 220, 200, 44, appear(tg, T['e1'][0] + 0.3), YEL if k >= 2 else CH)
    tk = [at('k14', 'two versus'), at('k14', 'three versus'), at('k14', 'four versus')]
    ts = [at('k15', 'zero squared'), at('k15', 'minus one squared'), at('k15', 'minus one squared is one. minus')]
    for r in range(3):
        a = appear(tg, tk[r])
        chalk(c, '%d' % P0[r], 260, 280 + r * 80, 48, a); chalk(c, '%d' % RY[r], 480, 280 + r * 80, 48, a)
        chalk(c, '%d' % E0[r], 700, 280 + r * 80, 48, appear(tg, T['e2'][0] + 0.8 + r * 0.2) if tg > T['e2'][0] else 0, RED if E0[r] else (0.5, 1, 0.6))
        chalk(c, '%d' % (E0[r] ** 2), 920, 280 + r * 80, 48, appear(tg, ts[r]), YEL)
    line(c, 820, 510, 1020, 510, 4, CH, appear(tg, T['k16'][0]))
    chalk(c, 'average = 2 / 3 = %.2f' % L0, 920, 580, 46, appear(tg, at('k16', 'divided')), YEL, maxw=420)
    chalk(c, 'LOSS (mean squared error)', 600, 650, 44, appear(tg, at('e5', 'mean squared')), RED, maxw=700)
    chalk(c, 'no cancelling, big misses count more', 600, 650, 40, appear(tg, at('e3', 'cancel')) * (1 - appear(tg, at('e5', 'mean squared'))), CYAN, maxw=800)


def b_grad(c, tg):
    if tg > T['f7'][0] - 0.2:
        src = ("lr = 0.1\n"
               "grad_w = 2 * np.mean((pred - y) * x)   # tilt for w: -3.33\n"
               "grad_b = 2 * np.mean(pred - y)         # tilt for b: -1.33\n"
               "w = w - lr * grad_w                    # step downhill\n"
               "b = b - lr * grad_b\n"
               "print(w, b, loss)")
        code_board(c, tg, src, T['f7'][0], T['f7'][0] + 3.0, ['%.2f %.2f %.2f' % (W1_, B1_, L1)], at('f7', 'in a single'),
                   [(3, at('f7', 'do the same'), at('f7', 'the loss drops')), (4, at('f7', 'do the same'), at('f7', 'the loss drops'))], size=34)
        return
    rent_axes(c, 1.0); rent_dots(c, tg)
    wn = 1.01 if tg > at('f2', 'one point zero one') else 1.0
    if tg > at('k19', 'one point three three'): wn = W1_
    fit_line(c, wn, 1.0 if wn != W1_ else 1.0)
    chalk(c, 'w = 1.00 -> loss %.2f' % L0, 1000, 230, 42, appear(tg, T['f2'][0] + 0.4), CH, maxw=420)
    chalk(c, 'w = 1.01 -> loss %.2f' % L_NUDGE, 1000, 300, 42, appear(tg, at('k17', 'zero point six three')), (0.5, 1, 0.6), maxw=420)
    chalk(c, 'down! so w goes UP', 1000, 370, 42, appear(tg, at('k17', 'went down')), YEL, maxw=420)
    chalk(c, 'gradient = 2 x avg(error x input)', 1000, 450, 36, appear(tg, at('f5', 'two times')), CYAN, maxw=420)
    chalk(c, '= 2 x (0x1 - 1x2 - 1x3)/3 = %.1f' % GW, 1000, 500, 34, appear(tg, at('f5', 'here, that')), CYAN, maxw=420)
    chalk(c, 'new w = w - lr x gradient', 1000, 570, 40, appear(tg, at('f6', 'new w')), YEL, maxw=420)
    chalk(c, '= 1 - 0.1 x (%.1f) = %.2f' % (GW, W1_), 1000, 630, 40, appear(tg, at('k19', 'one point three three')), YEL, maxw=420)


def b_steps(c, tg):
    if tg > T['g6'][0] - 0.2:
        src = ("w, b, lr = 0.0, 0.0, 0.1          # lr is a hyperparameter\n"
               "for step in range(200):\n"
               "    pred = w * x + b\n"
               "    w -= lr * 2 * np.mean((pred - y) * x)\n"
               "    b -= lr * 2 * np.mean(pred - y)\n"
               "print(round(w, 2), round(b, 2))")
        code_board(c, tg, src, T['g6'][0], T['g6'][0] + 3.0, ['%.2f %.2f' % (GOOD[-1][0], GOOD[-1][1])], at('g6', 'one full pass'),
                   [(0, at('g6', 'hyperparameters'), at('g6', 'and with millions')), (1, at('g6', 'one full pass'), T['g6'][1] + 0.3)], size=34)
        return
    rent_axes(c, 1.0); rent_dots(c, tg)
    Pl = Plot(860, 230, 1230, 560, (0, 40), (0, 16))
    if tg < T['g3'][0]:
        k = clamp((tg - at('g2', 'watch')) / 3.5)
        n = int(k * 40)
        w, b, _ = GOOD[n]
        fit_line(c, w, b, appear(tg, T['g1'][0] + 0.3))
        axes(c, Pl, 1.0); chalk(c, 'loss', 900, 220, 34)
        c.move_to(Pl.X(0), Pl.Y(GOOD[0][2]))
        for s in range(1, n + 1): c.line_to(Pl.X(s), Pl.Y(GOOD[s][2]))
        c.set_source_rgb(*RED); c.set_line_width(5); c.stroke()
        chalk(c, 'step %d   loss %.2f' % (n * 5 if n < 40 else 200, GOOD[n][2] if n < 40 else GOOD[-1][2]), 1045, 620, 38, 1, CH)
        chalk(c, 'w = %.2f  b = %.2f' % (GOOD[-1][0], GOOD[-1][1]), 1045, 670, 38, appear(tg, at('g2', 'the best line')), YEL)
        return
    k = clamp((tg - T['g4'][0]) / 4.0)
    n = min(len(BAD) - 1, int(k * 4))
    w, b, l = BAD[n]
    fit_line(c, w, b, 1.0, RED)
    for j, (word, val) in enumerate((('fifteen', '15'), ('eighty one', '81'), ('seventy thousand', '%s (step 5)' % format(round(BAD[5][2]), ',')))):
        chalk(c, 'loss ' + val, 1045, 260 + j * 80, 50, appear(tg, at('g4', word)), RED)
    label_tag(c, 1045, 560, 'NaN', back((tg - at('g4', 'nan')) / 0.45), col='#ff8a7a', size=100, rot=0.1)
    if tg > T['g5'][0]:
        board_clear(c, 860, 200, 1250, 680)
        chalk(c, 'lr too small: slow', 1050, 300, 44, appear(tg, at('g5', 'too small')), CYAN)
        chalk(c, 'lr too big: explodes', 1050, 400, 44, appear(tg, at('g5', 'too big')), RED)
        chalk(c, 'lr = 0.1: just right', 1050, 500, 44, appear(tg, at('g5', 'picking')), (0.5, 1, 0.6))


def b_limit(c, tg):
    if tg < T['k23'][0]:
        from sklearn.datasets import make_moons
        P = Plot(200, 170, 760, 640, (-1.7, 2.7), (-1.45, 1.75))
        axes(c, P, 1.0, 'softness', 'colour')
        dots(c, P, MX, MY, tg, T['h2'][0] + 0.3, 1.5, r=6)
        if during('k22', 0.1):
            k = tg - T['k22'][0]; ang = k * 2.4; dx, dy = math.cos(ang), math.sin(ang)
            line(c, P.X(0.5 - dx * 3), P.Y(0.25 - dy * 3), P.X(0.5 + dx * 3), P.Y(0.25 + dy * 3), 6, CYAN)
        chalk(c, 'no straight line splits them', 1010, 300, 44, appear(tg, T['h3'][0]), RED, maxw=440)
        chalk(c, 'PART 2: neighbours, trees, forests', 1010, 420, 40, appear(tg, at('h3', 'neighbours')), YEL, maxw=440)
    else:
        chalk(c, 'gradient descent: by hand', 700, 380, 64, 1, YEL)


from sklearn.datasets import make_moons
MX, MY = make_moons(n_samples=200, noise=0.3, random_state=1)

BOARD = chapter_dispatch(SH, [('ch1', b_rules), ('ch2', b_table), ('ch3', b_numbers), ('ch4', b_line), ('ch5', b_loss),
                              ('ch6', b_grad), ('ch7', b_steps), ('ch8', b_limit)])


# ------------------------------------------------------------------ pointer targets, robot at the board, high fives
def setup():
    p = LS.point
    p('a2', 'rules', (600, 190)); p('a3', None, (1130, 450)); p('a4', None, (300, 505)); p('a5', 'instead', (700, 200))
    p('b1', None, (600, 300)); p('b2', 'each row', (600, 292)); p('b2', 'each column', (480, 330)); p('b3', 'the rent', (930, 330))
    p('b5', None, (330, 500))
    p('c2', None, (530, 360)); p('c3', 'paris', (300, 350)); p('c3', 'tokyo', (530, 350)); p('c3', 'lagos', (760, 350)); p('c4', None, (530, 600))
    p('c6', None, (400, 400))
    p('d1', None, (480, 400)); p('d3', 'straight line', (480, 420)); p('d3', 'w is the weight', (1000, 300)); p('d3', 'b is the bias', (1000, 360))
    p('d4', None, (P_R.X(1), P_R.Y(2))); p('d5', None, (P_R.X(2), P_R.Y(3))); p('d6', None, (P_R.X(3), P_R.Y(4)))
    p('e1', None, (370, 300)); p('e2', None, (700, 300)); p('e3', None, (920, 330)); p('e4', None, (920, 520))
    p('f2', None, (1000, 300)); p('f3', None, (1000, 370)); p('f6', 'learning rate', (1000, 570))
    p('g1', None, (480, 400)); p('g3', None, (1000, 400)); p('g5', 'too small', (1050, 300)); p('g5', 'too big', (1050, 400)); p('g5', 'picking', (1050, 500))
    p('h2', None, (480, 400)); p('k24', None, (700, 380))
    rb = LS.robot_board
    rb(T['k2'][0] - 0.8, T['k4'][1] + 0.2, (600, 400)); rb(T['k8'][0] - 0.8, T['k8'][1] + 0.3, (530, 360))
    rb(T['k11'][0] - 0.8, T['k13'][1] + 0.3, (1000, 560)); rb(T['k14'][0] - 0.8, T['k16'][1] + 0.3, (800, 400))
    rb(T['k17'][0] - 0.8, T['k17'][1] + 0.3, (1000, 300)); rb(T['k19'][0] - 0.8, T['k19'][1] + 0.3, (1000, 630))
    rb(T['k22'][0] - 0.6, T['k22'][1] + 0.3, (480, 400))
    for t_ in (T['k6'][1], T['k8'][1], T['k13'][1], T['k16'][1], T['k20'][1], T['k25'][1] - 0.1): LS.high_five(t_)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('k1', 'happy'), ('k4', 'worried'), ('k6', 'happy'), ('k7', 'shocked'), ('k8', 'happy'), ('k9', 'happy'), ('k13', 'happy'),
                 ('k14', 'happy'), ('k17', 'happy'), ('k19', 'happy'), ('k20', 'happy'), ('k21', 'shocked'), ('k22', 'angry'), ('k25', 'happy')):
        if during(i, 0.4): rk['mood'] = m
    classroom2(c, tg, BOARD, LS.people(tg, rk, tk))
    if tg > T['k25'][0] - 0.6:
        rx = LS.robot_x(tg)
        rr(c, rx - 70, 520, 140, 72, 10); fs(c, (0.95, 0.95, 0.95), 5); c.rectangle(rx - 60, 530, 120, 52); fill(c, rgb('#3cc45a'))
        text(c, '100%', rx, 572, 44, INK)
    SH.fin(c, tg)


def hill(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#0b1022'), rgb('#05060c'))
    r_ = np.random.default_rng(4)
    for k in range(120): c.arc(r_.uniform(-300, W + 300), r_.uniform(-200, 500), r_.uniform(1, 3), 0, 2 * math.pi); fill(c, (1, 1, 1), 0.3 + 0.5 * abs(math.sin(tg + k)))
    cam(c, 0.8)
    for k in range(7):
        x = -100 + k * 330; h = 120 + (k * 53) % 110
        c.rectangle(x, 560 - h, 200, h + 200); fs(c, rgb('#1d1f2a'), 4)
    cam(c, 1.0)
    f = lambda u: 0.9 * (u - 0.62) ** 2 * 4 + 0.08
    hx = lambda u: 100 + u * 1720; hy = lambda v: 960 - v * 480
    c.move_to(hx(-0.1), H + 400)
    for k in range(121): u = -0.1 + k / 100; c.line_to(hx(u), hy(f(u)))
    c.line_to(hx(1.1), H + 400); c.close_path(); fs(c, rgb('#1b2a1d'), 6)
    k = clamp((tg - at('f4', 'step the other')) / 2.0)
    u = lerp(0.12, 0.45, ease(k))
    slope = 0.9 * 2 * (u - 0.62) * 4
    c.save(); c.translate(hx(u), hy(f(u)) + 4); c.rotate(math.atan(-slope * 480 / 1720) * 0.6)
    LS.model(c, 0, 0, 0.6, walk=1.0 if 0 < k < 1 else 0.0, mood='worried')
    c.restore()
    gx, gy = hx(u), hy(f(u)) - 280
    if tg > at('f4', 'the gradient is'):
        line(c, gx, gy, gx - 140, gy - 60, 7, RED); chalk(c, 'tilt = gradient (uphill)', gx - 120, gy - 80, 38, 1, RED)
    if tg > at('f4', 'step the other'):
        line(c, gx, gy + 50, gx + 140, gy + 110, 7, CYAN); chalk(c, 'step downhill', gx + 170, gy + 150, 38, 1, CYAN)
    chalk(c, 'height = loss', 400, 220, 52, appear(tg, at('f4', 'loss as a hill')), YEL)
    label_tag(c, 960, 150, 'POWER CUT', back((tg - at('f4', 'power cut')) / 0.45) * (1 - smooth((tg - at('f4', 'power cut') - 2.5) / 0.3)), size=64)
    SH.fin(c, tg, 0.55)


PLAN = [('ch1', SH.card('ch1'), 'card', None, None), ('a1', lesson, 'l1', 'room', LS.camera)]
for cid, first in (('ch2', 'b1'), ('ch3', 'c1'), ('ch4', 'd1'), ('ch5', 'e1'), ('ch6', 'f1')):
    PLAN += [(cid, SH.card(cid), 'card', None, None), (first, lesson, 'l' + cid, 'room', LS.camera)]
PLAN += [('f4', hill, 'hill', 'winter', lambda a, b: [(a, 960, 540, 1.0), (at('f4', 'the gradient is'), 900, 560, 1.2)]),
         ('f5', lesson, 'l6b', 'room', LS.camera)]
for cid, first in (('ch7', 'g1'), ('ch8', 'h1')):
    PLAN += [(cid, SH.card(cid), 'card', None, None), (first, lesson, 'l' + cid, 'room', LS.camera)]
SCENES = build_scenes(SH, PLAN)
E.SHAKES[:] = [(at('g4', 'nan'), 22), (at('k17', 'went down'), 6)]


def plan_sfx():
    s = sfx
    for a_, b_, _ in LS.board:
        for k in range(4): s(a_ + k * 0.2, 'tick', 0.4); s(b_ + k * 0.2, 'tick', 0.4)
    for h in LS.fives: s(h, 'clap', 0.9)
    for i, w in (('k2', 'yellow'), ('k3', 'soft'), ('k4', 'and yellow')): s(at(i, w), 'chalk', 0.7)
    s(T['a3'][0] + 0.3, 'buzz', 0.4); s(T['a4'][0] + 0.3, 'buzz', 0.4)
    for k in range(12): s(at('a5', 'lots of examples') + k * 0.2, 'plink', 0.3)
    s(at('b2', 'a row is'), 'sweep', 0.5); s(at('b2', 'called features'), 'pop'); s(at('b3', 'called the label'), 'pop')
    s(at('b4', 'a missing'), 'buzz', 0.5); s(at('b4', 'three thousand'), 'buzz', 0.5); s(T['k7'][1] + 0.1, 'rimshot', 0.5)
    for t0, n in ((T['b6'][0], 4), (T['d7'][0], 3), (at('e5', 'in code'), 2), (T['f7'][0], 3), (T['g6'][0], 3)):
        for k in range(n): s(t0 + k, 'typing')
    s(at('k8', 'zero, one'), 'ding'); s(at('c4', 'one hot'), 'chime', 0.6)
    s(at('c5', 'pixels'), 'sweep', 0.5)
    for w in ('scalar', 'vector', 'matrix', 'tensor'): s(at('c7', w), 'pop', 0.6)
    for k in range(3): s(at('d2', 'one room') + k * 0.4, 'plink')
    s(at('d3', 'rent equals'), 'chalk'); s(at('k10', 'w is one'), 'sweep', 0.5)
    for i in ('k11', 'k12', 'k13'): s(T[i][1] - 0.3, 'plink_hi')
    for w in ('two versus', 'three versus', 'four versus'): s(at('k14', w), 'chalk', 0.6)
    s(at('k16', 'divided'), 'ding'); s(at('e5', 'mean squared'), 'pop')
    s(at('k17', 'went down'), 'chime'); s(at('k19', 'one point three three'), 'chime')
    s(at('f4', 'power cut'), 'thud'); s(at('f4', 'step the other'), 'whoosh', 0.6)
    s(at('f7', 'the loss drops'), 'ding')
    for k in range(8): s(at('g2', 'watch') + k * 0.45, 'plink', 0.3)
    s(at('g2', 'the best line'), 'chime')
    for w in ('fifteen', 'eighty one', 'seventy thousand'): s(at('g4', w), 'thud', 0.6)
    s(at('g4', 'nan'), 'burst'); s(at('g4', 'nan') + 0.3, 'trombone', 0.7)
    for k in range(4): s(T['k22'][0] + k * 0.5, 'swish', 0.5)
    s(T['k25'][0], 'chime'); s(T['k25'][0] + 0.3, 'slide', 0.6)


plan_sfx()


def stills_times():
    return [at('k4', 'and yellow') + 0.8, at('a5', 'lots of examples') + 2.5, at('b2', 'called features') + 0.5, at('b3', 'called the label') + 0.6,
            at('b5', 'we fix') + 0.5, at('b6', 'another picks') + 0.6, at('c3', 'tokyo') + 0.3, at('k8', 'zero, one') + 0.6, at('c5', 'each from') + 0.6,
            at('c7', 'tensor') + 0.6, at('d3', 'b is the bias') + 0.5, at('k12', 'three.') + 0.3, at('d7', 'two, three') + 0.5,
            at('k15', 'minus one squared is one. minus') + 0.6, at('k16', 'divided') + 0.6, at('e5', 'in code') + 1.5, at('k17', 'went down') + 0.5,
            at('f4', 'step the other') + 1.0, at('k19', 'one point three three') + 0.5, at('f7', 'in a single') + 0.6,
            at('g2', 'the best line') + 0.6, at('g4', 'nan') + 0.6, at('g5', 'picking') + 0.6, at('g6', 'one full pass') + 0.6,
            T['k22'][0] + 1.0, T['k25'][1]]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=112, bpm=92),
            audition_args=('TEACHER', TEACHER_CANDIDATES))
