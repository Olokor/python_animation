"""
SHORT 8 (9:16, about 2 min): SAME MISTAKES, TWICE AS BAD (loss / mean squared error) - The Code Artist, from ML Part 1
Hook: two models both miss by 2 in total, but one scores twice as bad.  One concept: mean squared error.
By hand: guesses [2,3,4] vs real [2,4,5] -> errors [0,-1,-1] -> squares [0,1,1] -> 0.67; model B errors [0,0,-2] -> 1.33.
Code: np.mean((guess - real) ** 2).

Usage:  python video.py all   -> short_loss.mp4 + .srt     |   python video.py stills | render | mix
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

REAL = np.array([2, 4, 5]); GA = np.array([2, 3, 4]); GB = np.array([2, 4, 3])
LA = float(np.mean((GA - REAL) ** 2)); LB = float(np.mean((GB - REAL) ** 2))

L = [
    ('h1', 'MODEL', "Two models. Both missed by two in total. But one scores twice as bad. How?!", None, 0.15),
    ('h2', 'TEACHER', "Because of how we measure wrong. It's called the loss, and it's how every A I knows it's improving. Let's work it out.", None, 0.3),
    ('p1', 'NAR', "Model A guessed rents of two, three and four. The real rents were two, four and five, in hundreds.", None, 0.2),
    ('p2', 'TEACHER', "First, the error for each house. Guess, minus real.", None, 0.2),
    ('k1', 'MODEL', "Two minus two, zero. Three minus four, minus one. Four minus five, minus one.", None, 0.2),
    ('p3', 'TEACHER', "Why not just add them up?", None, 0.2),
    ('k2', 'MODEL', "Because if one error was plus one, and one was minus one, they'd cancel out. Zero. A perfect score for a wrong model!", None, 0.2),
    ('p4', 'TEACHER', "Exactly the problem. So we square every error. Squares are never negative.", None, 0.2),
    ('k3', 'MODEL', "Zero squared is zero. Minus one squared is one. And one again.", None, 0.2),
    ('p5', 'TEACHER', "Now take the average.", None, 0.2),
    ('k4', 'MODEL', "Zero plus one plus one is two. Divided by three... zero point six seven.", None, 0.3),
    ('p6', 'NAR', "That's the mean squared error. Lower is better. Now model B. It nails two houses, but misses the last one by two.", None, 0.2),
    ('k5', 'MODEL', "Errors zero, zero, minus two. Squares zero, zero, four. Divided by three... one point three three. Twice as bad!", None, 0.3),
    ('p7', 'TEACHER', "Squaring punishes big misses much more than small ones. One huge mistake hurts more than two small ones.", None, 0.2),
    ('p8', 'NAR', "In code, it's one line of numpy. Subtract, square, and take the mean.", None, 0.3),
    ('p9', 'TEACHER', "Every model you train is trying to push this one number down.", None, 0.2),
    ('k6', 'MODEL', "Lower the loss. Got it. Lowering my expectations too, just in case.", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_loss.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


COLX = [380, 560, 740, 920]           # columns: label, house 1..3


def row(c, lab, vals, y, a_list, col=CH, labcol=CYAN, fmt='%d'):
    chalk(c, lab, 300, y, 44, max(a_list) if a_list else 0, labcol, 'r')
    for k, v in enumerate(vals):
        chalk(c, fmt % v, COLX[k + 1] - 60, y, 52, a_list[k], col)


def board(c, tg):
    # ---- hook: two report cards
    if tg < T['p1'][0] - 0.2:
        for k, (nm, errs, sc, t0, col) in enumerate((('MODEL A', '0, -1, -1', LA, 0.05, (0.5, 1, 0.6)),
                                                     ('MODEL B', '0, 0, -2', LB, at('h1', 'one scores'), RED))):
            a = appear(tg, t0); y0 = 330 + k * 380
            rr(c, 130, y0, 820, 320, 24); fs(c, (0.96, 0.95, 0.9), 5, a)
            text(c, nm, 540, y0 + 70, 60, INK, a=a)
            text(c, 'misses: ' + errs, 540, y0 + 150, 44, INK, a=a, font='Patrick Hand', bold=False)
            text(c, 'loss %.2f' % sc, 540, y0 + 260, 80, col, a=appear(tg, at('h1', 'twice') if k else at('h1', 'one scores')))
        return
    if tg < T['p8'][0] - 0.2:
        model_b = tg > T['p6'][0] + 1.0
        a0 = appear(tg, T['p1'][0])
        for k in range(3): chalk(c, 'house %d' % (k + 1), COLX[k + 1] - 60, 340, 38, a0, CYAN)
        if not model_b:
            row(c, 'guess', GA, 430, [appear(tg, at('p1', 'two, three') + 0.3 * k) for k in range(3)])
            row(c, 'real', REAL, 510, [appear(tg, at('p1', 'two, four') + 0.3 * k) for k in range(3)])
            ws = ['two minus', 'three minus', 'four minus']
            row(c, 'error', GA - REAL, 620, [appear(tg, at('k1', w)) for w in ws], YEL)
            chalk(c, 'error = guess - real', 540, 700, 44, appear(tg, at('p2', 'guess, minus')), CH)
            if T['k2'][0] - 0.2 < tg < T['p4'][0] + 0.5:
                ka = appear(tg, at('k2', 'plus one'))
                chalk(c, '+1 + (-1) = 0', 540, 830, 70, ka, RED)
                chalk(c, '"perfect"?!', 540, 930, 60, appear(tg, at('k2', 'perfect')), RED)
            if tg > T['p4'][0] + 0.5:
                row(c, 'squared', (GA - REAL) ** 2, 800, [appear(tg, at('k3', w)) for w in ('zero squared', 'minus one squared', 'one again')], (0.5, 1, 0.6))
                chalk(c, 'never negative', 540, 870, 40, appear(tg, at('p4', 'never negative')), CH)
                chalk(c, '(0 + 1 + 1) / 3 = %.2f' % LA, 540, 970, 62, appear(tg, at('k4', 'divided')), YEL, maxw=900)
                label_tag(c, 540, 1060, 'MSE A = %.2f' % LA, back((tg - at('p6', 'mean squared')) / 0.35), size=64, rot=-0.03)
            return
        row(c, 'guess B', GB, 430, [1, 1, 1], labcol=RED)
        row(c, 'real', REAL, 510, [1, 1, 1])
        row(c, 'error', GB - REAL, 620, [appear(tg, at('k5', 'errors') + 0.25 * k) for k in range(3)], YEL)
        row(c, 'squared', (GB - REAL) ** 2, 720, [appear(tg, at('k5', 'squares') + 0.25 * k) for k in range(3)], (0.5, 1, 0.6))
        chalk(c, '(0 + 0 + 4) / 3 = %.2f' % LB, 540, 830, 62, appear(tg, at('k5', 'divided')), YEL, maxw=900)
        chalk(c, 'A: %.2f    B: %.2f' % (LA, LB), 540, 930, 60, appear(tg, at('k5', 'twice')), CH)
        stamp(c, 540, 1050, '2x WORSE', (tg - at('k5', 'twice')) / 0.25, size=80, col='#d62f2f', rot=-0.05)
        if tg > T['p7'][0] - 0.2:
            board_clear(c, IX0, 880, IX1, IY1)
            chalk(c, 'small miss 1 -> 1', 540, 940, 52, appear(tg, at('p7', 'small ones')), CH)
            chalk(c, 'big miss 2 -> 4', 540, 1030, 60, appear(tg, at('p7', 'big misses')), RED)
        return
    if tg < T['p9'][0] - 0.2:
        src = ("import numpy as np\n"
               "real = np.array([2, 4, 5])\n"
               "guess_a = np.array([2, 3, 4])\n"
               "guess_b = np.array([2, 4, 3])\n"
               "print(np.mean((guess_a - real) ** 2))   # model A\n"
               "print(np.mean((guess_b - real) ** 2))   # model B")
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 500, src, T['p8'][0], T['p8'][0] + 2.4, tg, size=28,
                   out_lines=['%.3f' % LA, '%.3f' % LB], t_out=at('p8', 'take the mean'),
                   hl=[(4, at('p8', 'subtract'), T['p8'][1] + 0.3)])
        chalk(c, 'subtract -> square -> mean', 540, 900, 58, appear(tg, at('p8', 'subtract')), YEL, maxw=900)
        return
    chalk(c, 'LOSS', 540, 480, 120, appear(tg, at('p9', 'push')), YEL)
    ka = appear(tg, at('p9', 'down'))
    line(c, 540, 560, 540, 760 * 1.0, 10, (0.5, 1, 0.6), ka); poly(c, [(505, 750), (575, 750), (540, 800)]); fill(c, (0.5, 1, 0.6), ka)
    chalk(c, 'lower = better', 540, 880, 60, ka, CH)
    stamp(c, 540, 1040, 'MEAN SQUARED ERROR', (tg - at('p10', 'follow')) / 0.3, size=60, col='#f2a03a', rot=-0.04)


def setup():
    p = VL.point
    p('h2', 'loss', (540, 600)); p('p2', None, (COLX[1] - 60, 620)); p('p3', None, (COLX[2] - 60, 620)); p('p4', None, (540, 800))
    p('p5', None, (540, 970)); p('p7', None, (540, 1030)); p('p9', None, (540, 480))
    rb = VL.robot_board
    rb(T['k1'][0] - 0.5, T['k1'][1] + 0.2, (COLX[2] - 60, 640)); rb(T['k3'][0] - 0.5, T['k3'][1] + 0.2, (COLX[2] - 60, 810))
    rb(T['k4'][0] - 0.5, T['k4'][1] + 0.2, (540, 980)); rb(T['k5'][0] - 0.5, T['k5'][1] + 0.2, (540, 840))
    VL.high_five(T['k4'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'shocked'), ('k1', 'neutral'), ('k2', 'shocked'), ('k3', 'happy'), ('k4', 'happy'), ('k5', 'shocked'), ('k6', 'happy')):
        if during(i, 0.4): rk['mood'] = m
    hk = lambda c_: (hook_banner(c_, tg, [('SAME MISTAKES', CH, 96, 0), ('2x WORSE?!', RED, 120, 0.25)], at('h1', 'twice'), T['h1'][1] + 0.3, y=700),
                     hook_banner(c_, tg, [('HOW AI', CH, 90, 0), ('MEASURES WRONG', YEL, 100, 0.25)], at('h2', 'measure'), T['h2'][1] - 1.0, y=700))
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, 'SAME MISTAKES, 2x WORSE', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)])])
E.SHAKES[:] = [(at('h1', 'twice'), 16), (at('k5', 'twice'), 12)]


def plan_sfx():
    s = sfx
    s(0.05, 'pop'); s(at('h1', 'one scores'), 'pop'); s(at('h1', 'twice'), 'buzz', 0.6); s(at('h1', 'twice') + 0.05, 'trombone', 0.5)
    s(at('h2', 'measure'), 'whoosh', 0.7)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    for w in ('two minus', 'three minus', 'four minus'): s(at('k1', w), 'plink', 0.6)
    s(at('k2', 'plus one'), 'chalk', 0.6); s(at('k2', 'perfect'), 'rimshot', 0.4)
    for w in ('zero squared', 'minus one squared', 'one again'): s(at('k3', w), 'plink_hi', 0.6)
    s(at('k4', 'divided'), 'ding'); s(at('p6', 'mean squared'), 'pop')
    for k in range(3): s(at('k5', 'squares') + 0.25 * k, 'plink_hi', 0.5)
    s(at('k5', 'twice'), 'thud'); s(at('p7', 'big misses'), 'burst', 0.4)
    for k in range(3): s(T['p8'][0] + k * 0.8, 'typing')
    s(at('p9', 'down'), 'slide', 0.6)
    s(T['k6'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.4, at('h1', 'twice') + 0.5, at('h2', 'measure') + 0.5, at('k1', 'four minus') + 0.8, at('k2', 'perfect') + 0.5,
            at('k3', 'one again') + 0.5, at('k4', 'divided') + 1.0, at('k5', 'twice') + 0.5, at('p7', 'small ones') + 0.5,
            at('p8', 'take the mean') + 0.8, at('p9', 'down') + 0.8, T['k6'][0] + 0.5, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=38, bpm=98))
