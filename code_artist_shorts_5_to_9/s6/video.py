"""
SHORT 6 (9:16, about 2 min): YOUR SELFIE IS 6 MILLION NUMBERS (everything becomes numbers) - The Code Artist, from ML Part 1
Hook: a photo turns into 6,220,800 numbers.  One concept: models only see numbers, so data is encoded first.
By hand: one pixel's RGB, 1920 x 1080 x 3, why Paris=1 Tokyo=2 Lagos=3 is wrong, one-hot rows.
Code: numpy photo shape and size, pandas get_dummies (real output, columns in alphabetical order).

Usage:  python video.py all   -> short_numbers.mp4 + .srt     |   python video.py stills | render | mix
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
from lesson import mat

VOICES = {'NAR': ('en-US-GuyNeural', '+0%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'),
          'TEACHER': ('en-US-EmmaNeural', '-2%', '+2Hz')}

N_NUM = 1920 * 1080 * 3
PIX = (242, 140, 40)
rng = np.random.default_rng(11)
GRIDC = rng.integers(40, 255, (8, 8, 3)); GRIDC[3, 4] = PIX

L = [
    ('h1', 'MODEL', "Your selfie? To me, it's six million numbers.", None, 0.15),
    ('h2', 'TEACHER', "Because a computer can only do maths. So every photo, word and sound becomes numbers first. Watch.", None, 0.3),
    ('p1', 'NAR', "A photo is a grid of tiny squares, called pixels. Each pixel is three numbers: how much red, green and blue, each from zero to two hundred and fifty five.", None, 0.2),
    ('p2', 'TEACHER', "This pixel is red two forty two, green one forty, blue forty. What colour is it?", None, 0.2),
    ('k1', 'MODEL', "Lots of red, some green, a little blue... orange!", None, 0.2),
    ('p3', 'NAR', "A full H D photo is nineteen twenty by ten eighty pixels. Times three colours.", None, 0.2),
    ('k2', 'MODEL', "Six million, two hundred and twenty thousand, eight hundred numbers. I counted.", None, 0.3),
    ('p4', 'TEACHER', "Words are trickier. Say we have three cities: Paris, Tokyo and Lagos. Why not just number them one, two, three?", None, 0.2),
    ('k3', 'MODEL', "Easy. Paris one, Tokyo two, Lagos three... wait. Then Lagos is bigger than Tokyo? And Paris plus Tokyo equals Lagos?!", None, 0.2),
    ('p5', 'TEACHER', "Exactly. Fake order, fake maths. So we use one hot encoding. One column per city. A one where it matches, and zeros everywhere else.", None, 0.2),
    ('k4', 'MODEL', "Paris is one, zero, zero. Tokyo, zero, one, zero. Lagos, zero, zero, one. Nobody is bigger!", None, 0.3),
    ('p6', 'NAR', "Numbers come in shapes. One number is a scalar. A list is a vector. A table is a matrix. And a stack of tables, like a colour photo, is a tensor.", None, 0.2),
    ('p7', 'NAR', "In code, numpy shows a photo's shape: ten eighty rows, nineteen twenty columns, three colours. And pandas turns cities into one hot columns in one line.", None, 0.3),
    ('p8', 'TEACHER', "So before any A I learns anything, someone turns the world into numbers. That step decides what the model can see.", None, 0.2),
    ('k5', 'MODEL', "So I'm not looking at your selfie. I'm reading it. Very politely.", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_numbers.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


def pixel_grid(c, x0, y0, cs, a=1.0, hl=None):
    for r in range(8):
        for q in range(8):
            col = tuple(v / 255 for v in GRIDC[r, q])
            c.rectangle(x0 + q * cs, y0 + r * cs, cs - 3, cs - 3); fill(c, col, a)
    if hl is not None:
        c.rectangle(x0 + 4 * cs - 4, y0 + 3 * cs - 4, cs + 5, cs + 5); c.set_source_rgba(1, 1, 1, a * hl); c.set_line_width(6); c.stroke()


def board(c, tg):
    # ---- hook: a face made of pixels dissolving into numbers
    if tg < T['p1'][0] - 0.2:
        k = clamp((tg - 0.2) / 1.6)
        pixel_grid(c, 220, 320, 80, 1 - 0.7 * k)
        r = np.random.default_rng(int(tg * 12))
        for j in range(int(40 * k)):
            chalk(c, str(int(r.integers(0, 256))), 150 + r.uniform(0, 780), 330 + r.uniform(0, 640), 36, 0.9, YEL)
        n = int(N_NUM * clamp((tg - 0.3) / max(0.5, at('h1', 'numbers') - 0.3)))
        rr(c, 210, 960, 660, 110, 20); c.set_source_rgba(0, 0, 0, 0.6); c.fill()
        chalk(c, '{:,}'.format(n), 540, 1040, 80, 1, RED)
        return
    # ---- pixels and RGB
    if tg < T['p4'][0] - 0.2:
        a = appear(tg, T['p1'][0] + 0.2)
        pixel_grid(c, 120, 330, 52, a, hl=appear(tg, T['p2'][0]))
        chalk(c, 'pixels', 328, 790, 44, a, CYAN)
        for k, (nm, v, col, w0) in enumerate((('red', PIX[0], RED, 'red two'), ('green', PIX[1], (0.5, 1, 0.6), 'green one'), ('blue', PIX[2], CYAN, 'blue forty'))):
            ka = appear(tg, at('p2', w0))
            chalk(c, '%s %d' % (nm, v), 700, 400 + k * 90, 50, ka, col)
            c.rectangle(600, 425 + k * 90, 300 * v / 255 * ka, 18); fill(c, col, ka)
        chalk(c, 'each 0 - 255', 750, 700, 40, appear(tg, at('p1', 'zero to')), CH)
        ko = appear(tg, at('k1', 'orange'))
        if ko > 0 and tg < T['p3'][0] - 0.2:
            rr(c, 640, 730, 220, 100, 16); fs(c, tuple(v / 255 for v in PIX), 5, ko); chalk(c, 'orange!', 750, 870, 46, ko, YEL)
        if tg > T['p3'][0] - 0.2:
            board_clear(c, 560, 720, IX1, IY1); board_clear(c, IX0, 800, IX1, IY1)
            chalk(c, '1920 x 1080 pixels', 540, 880, 60, appear(tg, at('p3', 'nineteen')), CH)
            chalk(c, 'x 3 colours', 540, 960, 60, appear(tg, at('p3', 'times three')), CH)
            chalk(c, '= {:,} numbers'.format(N_NUM), 540, 1050, 66, appear(tg, at('k2', 'six million')), YEL, maxw=900)
        return
    # ---- cities: wrong numbering, then one-hot
    if tg < T['p6'][0] - 0.2:
        cities = ['Paris', 'Tokyo', 'Lagos']
        if tg < T['p5'][0] - 0.2:
            for k, cty in enumerate(cities):
                a = appear(tg, at('p4', cty.lower()))
                chalk(c, cty, 340, 400 + k * 100, 60, a, CH)
                chalk(c, '= %d' % (k + 1), 640, 400 + k * 100, 60, appear(tg, at('k3', 'paris one') + k * 0.4), YEL)
            chalk(c, 'Lagos > Tokyo ?', 540, 790, 62, appear(tg, at('k3', 'bigger')), RED)
            chalk(c, 'Paris + Tokyo = Lagos ?!', 540, 890, 62, appear(tg, at('k3', 'paris plus')), RED, maxw=900)
            return
        chalk(c, 'ONE-HOT', 540, 350, 64, appear(tg, at('p5', 'one hot')), YEL)
        for k, h in enumerate(cities): chalk(c, h, 450 + k * 160, 440, 40, appear(tg, at('p5', 'one column')), CYAN)
        for k, cty in enumerate(cities):
            a = appear(tg, at('k4', cty.lower()))
            chalk(c, cty, 260, 540 + k * 130, 54, a, CH, 'r')
            mat(c, 380, 480 + k * 130, np.eye(3)[k:k + 1], cs=140, a=a, hl_col=k, cell_col=(0.5, 1, 0.6))
        stamp(c, 540, 1000, 'NOBODY IS BIGGER', (tg - at('k4', 'nobody')) / 0.3, size=64, col='#f2a03a', rot=-0.04)
        return
    # ---- shapes
    if tg < T['p7'][0] - 0.2:
        a1 = appear(tg, at('p6', 'scalar')); chalk(c, 'scalar', 220, 380, 46, a1, YEL); mat(c, 175, 420, [[7]], cs=90, a=a1)
        a2 = appear(tg, at('p6', 'vector')); chalk(c, 'vector', 640, 380, 46, a2, YEL); mat(c, 500, 420, [[2, 4, 5]], cs=90, a=a2)
        a3 = appear(tg, at('p6', 'matrix')); chalk(c, 'matrix', 240, 640, 46, a3, YEL); mat(c, 130, 680, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], cs=80, a=a3)
        a4 = appear(tg, at('p6', 'tensor'))
        if a4 > 0:
            chalk(c, 'tensor', 720, 640, 46, a4, YEL)
            for j, col in enumerate((CYAN, (0.5, 1, 0.6), RED)):
                c.rectangle(600 + j * 30, 690 + j * 30, 220, 220); fs(c, col, 4, a4 * 0.85)
            chalk(c, 'R G B', 760, 1000, 40, a4, CH)
        return
    # ---- code
    if tg < T['p8'][0] - 0.2:
        src = ("import numpy as np, pandas as pd\n"
               "photo = np.zeros((1080, 1920, 3))    # rows, cols, colours\n"
               "print(photo.shape, photo.size)\n"
               "cities = pd.DataFrame({'city': ['Paris', 'Tokyo', 'Lagos']})\n"
               "print(pd.get_dummies(cities, dtype=int))")
        out = ['(1080, 1920, 3) %d' % N_NUM, '   city_Lagos  city_Paris  city_Tokyo', '0           0           1           0',
               '1           0           0           1', '2           1           0           0']
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 600, src, T['p7'][0], T['p7'][0] + 2.6, tg, size=26,
                   out_lines=out, t_out=at('p7', 'ten eighty'), hl=[(4, at('p7', 'pandas'), T['p7'][1] + 0.3)])
        chalk(c, 'columns come out A to Z', 540, 1000, 46, appear(tg, at('p7', 'one line')), CH)
        return
    # ---- takeaway
    chalk(c, 'world', 220, 450, 64, appear(tg, at('p8', 'turns the world')), CH)
    line(c, 340, 430, 600, 430, 7, YEL, appear(tg, at('p8', 'into numbers')))
    chalk(c, 'numbers', 780, 450, 64, appear(tg, at('p8', 'into numbers')), YEL)
    chalk(c, 'decides what the model can see', 540, 620, 54, appear(tg, at('p8', 'decides')), CYAN, maxw=900)
    pixel_grid(c, 380, 680, 40, appear(tg, at('k5', 'reading')))
    stamp(c, 540, 1050, 'DATA = NUMBERS', (tg - at('p10', 'follow')) / 0.3, size=70, col='#f2a03a', rot=-0.04)


def setup():
    p = VL.point
    p('h2', 'numbers first', (540, 700)); p('p2', None, (120 + 4 * 52 + 26, 330 + 3 * 52 + 26)); p('p2', 'what colour', (700, 490))
    p('p4', None, (340, 500)); p('p5', None, (540, 350)); p('p5', 'one column', (610, 440)); p('p8', None, (540, 450))
    rb = VL.robot_board
    rb(T['k1'][0] - 0.5, T['k1'][1] + 0.2, (750, 780)); rb(T['k3'][0] - 0.5, T['k3'][1] + 0.2, (540, 820))
    rb(T['k4'][0] - 0.5, T['k4'][1] + 0.2, (600, 700))
    VL.high_five(T['k4'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'happy'), ('k1', 'happy'), ('k2', 'happy'), ('k3', 'shocked'), ('k4', 'happy'), ('k5', 'happy')):
        if during(i, 0.4): rk['mood'] = m
    hk = lambda c_: (hook_banner(c_, tg, [('YOUR SELFIE =', CH, 90, 0), ('6,220,800', RED, 130, 0.25), ('NUMBERS', YEL, 100, 0.45)], 0.05, T['h1'][1] + 0.3, y=600),
                     hook_banner(c_, tg, [('COMPUTERS ONLY', CH, 84, 0), ('DO MATHS', YEL, 110, 0.25)], at('h2', 'only do'), T['h2'][1] + 0.3))
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, 'YOUR SELFIE IS NUMBERS', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)])])
E.SHAKES[:] = [(at('h1', 'six million'), 16), (at('k3', 'paris plus'), 10)]


def plan_sfx():
    s = sfx
    for k in range(20): s(0.2 + k * 0.08, 'tick', 0.5)
    s(at('h1', 'six million'), 'cash', 0.7); s(at('h2', 'only do'), 'whoosh', 0.7)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    s(T['p1'][0] + 0.2, 'sweep', 0.6)
    for w0 in ('red two', 'green one', 'blue forty'): s(at('p2', w0), 'plink', 0.6)
    s(at('k1', 'orange'), 'ding')
    s(at('p3', 'nineteen'), 'chalk', 0.6); s(at('p3', 'times three'), 'chalk', 0.6); s(at('k2', 'six million'), 'cash', 0.7)
    for cty in ('paris', 'tokyo', 'lagos'): s(at('p4', cty), 'pop', 0.5)
    s(at('k3', 'bigger'), 'buzz', 0.6); s(at('k3', 'paris plus'), 'trombone', 0.5)
    s(at('p5', 'one hot'), 'sweep', 0.6)
    for cty in ('paris', 'tokyo', 'lagos'): s(at('k4', cty), 'plink_hi', 0.6)
    s(at('k4', 'nobody'), 'thud', 0.6)
    for w0 in ('scalar', 'vector', 'matrix', 'tensor'): s(at('p6', w0), 'pop', 0.6)
    for k in range(3): s(T['p7'][0] + k * 0.8, 'typing')
    s(at('p8', 'into numbers'), 'whoosh', 0.5)
    s(T['k5'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.4, at('h1', 'numbers') + 0.3, at('h2', 'numbers first') + 0.3, at('p1', 'blue') + 0.8, at('k1', 'orange') + 0.5,
            at('k2', 'six million') + 1.0, at('k3', 'paris plus') + 1.0, at('k4', 'nobody') + 0.5, at('p6', 'tensor') + 0.8,
            at('p7', 'one line') + 0.5, at('p8', 'decides') + 0.8, T['k5'][0] + 0.5, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=36, bpm=100))
