"""
pages.py - the chalkboard, one page per idea. The same pages serve the wide lesson and the tall shorts.
Each page = a PICTURE (left in the lesson, top in a short) + WORDS (right / below). Words are rows; a row appears on its cue word.
row = (line id, cue word or None, text, colour)     table = column widths + rows of such cells
"""
import numpy as np, engine as E
from engine import *
from toolkit import *
from tools import axes, curve, pts, ticks, bell, GRN, GREY, ORG
import tools, motion as M, props as PR, data as D
TALL = H > W
BOARD = (62, 272, 1018, 1108) if TALL else (132, 122, 1268, 678)
FULLA = (90, 296, 990, 1088) if TALL else (155, 140, 1245, 664)
PICA = (80, 290, 1000, 745) if TALL else (145, 138, 700, 668)
WORDA = (90, 765, 990, 1092) if TALL else (722, 142, 1252, 664)
SH = T = None; HAS = set(); MISSING = []; BLUE = UNRIPE
def bind(show): global SH, T; SH, T = show, show.T; HAS.update(T); tools.bind(show)
def at(i, w=None):
    if not w: return T[i][0]
    if w.lower() not in SH.TTS[i].lower(): (i, w) in MISSING or MISSING.append((i, w)); return T[i][0] + .4
    return SH.at(i, w)
def ap(i, w=None, d=.45):
    """0..1 from the cue on; a line that is not in this video counts as already said"""
    return appear(E.TNOW, at(i, w) + (0 if w else .1), d) if i in HAS else 1.0
def cue(i, w=None): return E.TNOW - at(i, w) if i in HAS else 9.0
def P_(A, xr, yr, l=85, t=50, r=20, b=85): return Plot(A[0] + l, A[1] + t, A[2] - r, A[3] - b, xr, yr)
def ring(c, x, y, col=RED, r=16): c.new_path(); c.arc(x, y, r + 4 * math.sin(E.TNOW * 7), 0, 7); fs(c, col, 4)
def halo(c, x, y, rx, ry, col=RED, a=1.0):
    if a > 0: c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*col, a); c.set_line_width(6); c.stroke()
num = lambda v: format(int(round(v)), ',')
HEAD = ('#f2c9a0', '#8a5a3b', '#c98d62', '#5b3b28')
def head(c, x, y, r, k=0, smile=.5, out=INK, a=1.0, mouth=0.0):
    """a small worker"""
    if a <= .02: return
    c.save(); c.translate(x, y); c.scale(min(a, 1.15), min(a, 1.15)); sk = HEAD[k % 4]; c.new_path(); c.arc(0, r * 2.05, r * 1.15, math.pi, 0); c.close_path(); fs(c, rgb(('#57b36a', '#e8a23a', '#9b7fe0', '#3b82c4')[k % 4]), 4)
    c.new_path(); c.arc(0, 0, r, 0, 7); fs(c, rgb(sk), 4); c.new_path(); c.arc(0, 0, r, math.pi * 1.07, math.pi * 1.93); c.close_path(); fs(c, rgb('#1b120d'), 3); M.face(c, 0, r * .12, r * .62, smile=smile, mouth=mouth, blink=blinking(E.TNOW, k * .7), skin=sk); c.restore()
def spr(i, w=None, k=0): return min(1.2, M.spring(cue(i, w) - k * .1, 2.2, 7)) if cue(i, w) - k * .1 > 0 else 0
def box(c, x, y, w, h, col, a=1.0, lw=5):
    if a > 0: c.new_path(); rr(c, x, y, w, h, 12); c.set_source_rgba(*col, a); c.set_line_width(lw); c.stroke()
N = None
# ------------------------------------------------------------------ pictures
def average(c, A, tg):
    for k in range(10):
        x = A[0] + 62 + (k % 5) * 108; y = A[1] + 110 + (k // 5) * 215; g = k >= 7; head(c, x, y, 36, k, -.4 if g else .6, a=spr('d4', None, k)); chalk(c, '1' if g else '0', x, y + 118, 58, ap('d4', 'zeros') if not g else ap('d4', 'three ones'), RED if g else CH)
def envelope(c, x, y, s, k):
    c.save(); c.translate(x, y); c.scale(s, s); PR.R(c, -130, -75, 260, 160, 8, '#f3dcae', 6); PR.PG(c, [(-130, -72), (0, 25), (130, -72)] if k > .5 else [(-130, -72), (0, -165), (130, -72)], '#e8c98a', 6)
    if k > .5: PR.C(c, 0, 18, 24, '#c8463c', 4)
    c.restore()
def hide(c, A, tg):
    k = M.inout(clamp(cue('f3', 'one worker') / 1.2)); ex, ey = A[2] - 160, A[3] - 130; shut = clamp(cue('f3', 'never') / .3)
    for j in range(5):
        x, y = A[0] + 60 + j * 108, A[1] + 110
        if j == 4: x, y = lerp(x, ex, k), lerp(y, ey - 70, k)
        if j < 4 or shut < .5: head(c, x, y, 38, j)
    envelope(c, ex, ey, 1.05, shut); chalk(c, 'the exam', ex, ey + 122, 38, ap('f3', 'envelope'), YEL)
    k > .5 and chalk(c, 'to learn from', A[0] + 200, A[1] + 260, 42, 1, CH)
def piles(c, A, tg):
    u = cue('f8', 'swap'); t = int(max(0, u) / 1.1) % 5 if u > 0 else 0; g = ap('f8', 'five piles')
    for j in range(5): x = A[0] + 18 + j * 108; hot = j == t and cue('f8', 'test on') > 0; h = 260 * g; h > 4 and PR.R(c, x, A[3] - 120 - h, 90, h, 10, '#f4d35e' if hot else '#4f7fb5', 5); hot and h > 100 and text(c, 'TEST', x + 45, A[3] - 235, 30, INK); hot or h < 100 or text(c, 'learn', x + 45, A[3] - 235, 34, (1, 1, 1))
def alarm(c, A, tg):
    x, y = (A[0] + A[2]) / 2, A[1] + 90; fire_ = cue('g7'); PR.R(c, x - 105, y - 45, 210, 80, 26, '#f4efe4', 6); PR.C(c, x + 60, y, 11, '#e0503c' if fire_ > 0 and int(tg * 4) % 2 else '#7a2f28', 3); M.face(c, x - 20, y - 5, 28, lid=.8, smile=.2, skin='#f4efe4')
    [chalk(c, 'z', x + 130 + k * 32, y - 10 - k * 24 + 5 * math.sin(tg * 2 + k), 40 + 10 * k, 1, GREY) for k in range(3)]
    PR.R(c, x - 170, A[3] - 190, 340, 90, 18, '#7a5aa8', 6); PR.R(c, x - 190, A[3] - 215, 80, 115, 16, '#8d6dbb', 6); PR.R(c, x + 110, A[3] - 215, 80, 115, 16, '#8d6dbb', 6)
    if fire_ > 0: [(c.save(), c.translate(x - 95 + k * 95, A[3] - 270), c.scale(1.15, 1.15), PR.i_flame(c), c.restore()) for k in range(3)]
sig = lambda x: 1 / (1 + np.exp(-x))
def squash(c, A, tg):
    P = P_(A, (-5, 5), (0, 1.05), l=100, t=50, r=25, b=95); axes(c, P, 1, 'points'); [chalk(c, q, P.b[0] - 10, P.Y(v) + 11, 32, 1, CH, 'r') for v, q in ((0, '0%'), (.5, '50%'), (1, '100%'))]; ticks(c, P, (-4, -2, 0, 2, 4)); curve(c, P, sig, -5, 5, CYAN, ap('h1', 'points', 1.4))
    v = -2 * ap('h2', 'minus two', .6); v = lerp(v, 0, M.inout(clamp(cue('h3', 'zero points') / .7))); v = lerp(v, 2, M.inout(clamp(cue('h5', 'plus two') / .7))); v = lerp(v, -2, M.inout(clamp(cue('h6', 'without') / .8))); X, Y_ = P.X(v), P.Y(float(sig(v)))
    if cue('h2', 'minus two') > 0: line(c, X, P.b[3], X, Y_, 3, YEL, .7); line(c, P.b[0], Y_, X, Y_, 3, YEL, .7); ring(c, X, Y_, YEL, 15)
def matrix(vals, cues, x0=None):
    """four boxes: quiet and right, false alarm, missed, caught. cues = when each number appears"""
    def pic(c, A, tg):
        x0 = A[0] + 95; w, h = 215, 165; y0 = A[1] + 105
        for k, q in enumerate(('quiet', 'rings')): chalk(c, q, x0 + w * (k + .5) + 10 * k, y0 - 22, 38, 1, GREY)
        for k, q in enumerate(('stayed', 'left')): chalk(c, q, A[0] + 42, y0 + h * (k + .5) + 10 * k + 10, 36, 1, GREY, maxw=88)
        for k, (v, (i, wd), nm, col) in enumerate(zip(vals, cues, ('quiet + right', 'false alarm', 'missed', 'caught'), (CH, ORG, RED, GRN))):
            x, y = x0 + (k % 2) * (w + 10), y0 + (k // 2) * (h + 10); a = ap(i, wd); box(c, x, y, w, h, col, .35 + .65 * a); chalk(c, str(v), x + w / 2, y + 95, 84, a, col); chalk(c, nm, x + w / 2, y + 142, 36, a, col, maxw=w - 14)
    return pic
def vote(c, A, tg):
    k8 = cue('j1', 'eight'); k2 = cue('j1', 'two kids')
    for j in range(8):
        a = spr('j1', 'eight', j * .7); x, y = A[0] + 60 + (j % 4) * 92, A[1] + 165 + (j // 4) * 190; head(c, x, y, 32, j, .2, a=a, mouth=.9 * abs(math.sin(tg * 7 + j)) if a > .5 else 0)
    if k8 > .5: PR.plate(c, A[0] + 200, A[1] + 48, 'STAY!', k8 - .5, 62, '#ff9f5a')
    for j in range(2): head(c, A[2] - 70, A[1] + 230 + j * 170, 26, j + 1, -.2, a=spr('j1', 'two kids', j))
    k2 > .4 and chalk(c, 'leave...', A[2] - 78, A[1] + 170, 36, ap('j1', 'whisper'), CYAN)
def louder(c, A, tg):
    base = A[3] - 80; g = ap('j8', 'eight stay', .6); g2 = ap('j8', 'two leave', .6); up = M.inout(clamp(cue('j9', 'four') / .9)); u = 42
    if g > 0: PR.R(c, A[0] + 80, base - 8 * u * g, 150, 8 * u * g, 8, '#ff9f5a', 5); chalk(c, '8 stay', A[0] + 155, base + 50, 46, g)
    if g2 > 0:
        h = 2 * u * lerp(1, 4, up) * g2; PR.R(c, A[2] - 230, base - h, 150, h, 8, '#8fd0ff', 5); chalk(c, '2 leave', A[2] - 155, base + 50, 46, g2); up > .3 and chalk(c, 'x 4', A[2] - 155, base - h / 2 + 20, 84, up, INK)
def beforeafter(c, A, tg):
    base = A[3] - 110; sc = 1.2
    for k, (nm, p, q, col) in enumerate((('caught', D.PLAIN[3], D.FAIR[3], '#8fe0a0'), ('false alarms', D.PLAIN[1], D.FAIR[1], '#ff9f5a'))):
        for j, v in enumerate((p, q)): x = A[0] + 25 + k * 275 + j * 122; g = clamp((cue('j19') - .3 * j) / .6); h = v * sc * g; h > 1 and PR.R(c, x, base - h, 110, h, 8, col, 5); chalk(c, str(v), x + 55, base - h - 14, 54, g); chalk(c, ('before', 'after')[j], x + 55, base + 38, 34, 1, GREY)
        chalk(c, nm, A[0] + 141 + k * 275, base + 88, 44, 1, (GRN, ORG)[k])
def copies(c, A, tg):
    n = cue('k6', 'five copies'); go = M.inout(clamp(cue('k7', 'some go to learning') / .9)); go2 = M.inout(clamp(cue('k7', 'and some') / .9)); bx = (A[0] + 145, A[2] - 145)
    for k, (q, col) in enumerate((('LEARN', CYAN), ('EXAM', YEL))): box(c, bx[k] - 135, A[3] - 250, 270, 235, col); chalk(c, q, bx[k], A[3] - 270, 46, 1, col)
    for j in range(5):
        a = spr('k6') if j == 0 else spr('k6', 'five copies', j); x, y = lerp((A[0] + A[2]) / 2, A[0] + 62 + j * 108, clamp(n / .6)), A[1] + 75; e = j > 2; k = go2 if e else go; X = bx[1] - 55 + (j - 3) * 110 if e else bx[0] - 80 + j * 80; head(c, lerp(x, X, k), lerp(y, A[3] - 165, k), 33, 1, a=a)
WK = ((90, 1), (70, 0), (50, 1), (30, 0), (10, 0))
def stairs(c, A, tg):
    s = 128; x0, y0 = A[0] + 110, A[3] - 80; Wd, Ht = 3 * s, 2 * 190; box(c, x0, y0 - Ht, Wd, Ht, GREY, .8, 3); chalk(c, 'false alarms ->', x0 + Wd / 2, y0 + 50, 38, 1, GREY); c.save(); c.translate(A[0] + 66, y0 - Ht / 2); c.rotate(-math.pi / 2); chalk(c, 'caught ->', 0, 0, 38, 1, GREY); c.restore()
    a = ap('l7', 'diagonal', .8); a > 0 and line(c, x0, y0, lerp(x0, x0 + Wd, a), lerp(y0, y0 - Ht, a), 4, RED, .9); x, y = x0, y0
    for (v, l), w in zip(WK, ('ninety', 'seventy', 'fifty', 'thirty', 'and ten')):
        k = M.inout(clamp(cue('l4', w) / .4)); nx, ny = (x, y - Ht / 2) if l else (x + s, y)
        if k > 0: line(c, x, y, lerp(x, nx, k), lerp(y, ny, k), 10, GRN if l else ORG)
        x, y = nx, ny
def pairs(c, A, tg):
    X = [A[0] + 235 + k * 135 for k in range(3)]; Yy = [A[1] + 200, A[1] + 370]
    for x, v in zip(X, (70, 30, 10)): chalk(c, str(v), x, A[1] + 108, 62, 1, CYAN)
    chalk(c, 'stayed', X[1], A[1] + 28, 38, 1, GREY)
    for r, (y, v) in enumerate(zip(Yy, (90, 50))):
        chalk(c, str(v), A[0] + 80, y + 20, 66, 1, RED)
        for k, x in enumerate(X):
            win = v > (70, 30, 10)[k]; u = cue(*(('l9', 'seventy'), ('l9', 'thirty'), ('l9', 'and ten'))[k]) if r == 0 else cue(*(('l11', 'loses'), ('l11', 'thirty'), ('l11', 'and ten'))[k]); a = clamp(u / .3); box(c, x - 58, y - 62, 116, 124, GRN if win and a else RED if a else GREY, .4 + .6 * a)
            if a > 0 and win: line(c, x - 28, y + 2, x - 6, y + 26, 10, GRN, a); line(c, x - 6, y + 26, x + 32, y - 28, 10, GRN, a)
            elif a > 0: line(c, x - 26, y - 26, x + 26, y + 26, 10, RED, a); line(c, x + 26, y - 26, x - 26, y + 26, 10, RED, a)
    chalk(c, 'left', A[0] + 80, A[1] + 110, 38, 1, GREY)
def tree_(c, x, y, s): PR.R(c, x - 9 * s, y - 30 * s, 18 * s, 34 * s, 3, '#8a5a3b', 4); PR.C(c, x, y - 60 * s, 40 * s, '#57b36a', 4); M.face(c, x, y - 60 * s, 24 * s, smile=.5, skin='#57b36a')
def race(c, A, tg):
    x0, x1 = 170, 1230
    for k, nm in enumerate(('one tree', 'forest', 'logistic regression')):
        y = 250 + k * 150; line(c, x0, y + 40, x1, y + 40, 4, GREY); chalk(c, nm, x0 + 10, y - 60, 40, 1, CH, 'l'); x = x0 + 330 + 26 * math.sin(tg * (3 + k)) + 60 * clamp(cue('m2') / 4)
        if k == 0: tree_(c, x, y + 36, .95)
        if k == 1: [tree_(c, x + d, y + 36, .72) for d in (-60, 60, 0)]
        if k == 2: PR.R(c, x - 85, y - 40, 170, 48, 6, '#f4d35e', 5); [LN_(c, x - 70 + j * 20, y - 40, y - 24) for j in range(8)]; M.face(c, x, y - 12, 20, smile=.6, skin='#f4d35e'); [line(c, x + d, y + 8, x + d + 14 * math.sin(tg * 12 + d), y + 36, 8, INK) for d in (-40, 40)]
    for j in range(16): c.new_path(); c.rectangle(x1 - 40 + (j % 2) * 20, 190 + j * 26, 20, 26); fill(c, (1, 1, 1) if j % 2 else (0, 0, 0))
def LN_(c, x, y0, y1): line(c, x, y0, x, y1, 4, INK)
def duel(c, A, tg):
    base = A[3] - 110
    for k, (nm, v, cu, col, ac) in enumerate((('lazy', 0, ('o10', None), '#8d99a6', D.ACC_LAZY), ('ours', D.FINAL[3], ('o9', None), '#8fe0a0', D.ACC_FINAL))):
        x = A[0] + 145 + k * 265; g = ap(*cu, .7); h = v * 9 * g; h > 1 and PR.R(c, x - 70, base - h, 140, h, 8, col, 5); chalk(c, str(v), x, base - h - 16, 90, g, GRN if v else RED); line(c, x - 90, base, x + 90, base, 5, CH); chalk(c, nm, x, base + 46, 46, 1); chalk(c, '%d%% right' % ac, x, base + 90, 36, 1, GREY)
def witnesses(c, A, tg):
    gone = M.inout(clamp(cue('p14', 'send one home') / 1.0))
    for k, (nm, w) in enumerate((('income', 'the income'), ('job level', 'job level'))):
        x = A[0] + 145 + k * 265 - (420 * gone if k == 0 else 0); head(c, x, A[1] + 270, 62, k + 1, .4, a=spr('p14', 'two witnesses', k)); chalk(c, nm, A[0] + 145 + k * 265, A[3] - 40, 50, ap('p16', w), YEL)
        x > A[0] - 60 and cue('p14', 'same thing') > 0 and PR.plate(c, x, A[1] + 95, 'he left!', cue('p14', 'same thing') - .2 * k, 44, '#fffdf4')
def worlds(c, A, tg):
    for k, (nm, w, col) in enumerate((('no overtime', 'nobody', '#8fe0a0'), ('all overtime', 'everybody', '#ff9f5a'))):
        x = A[0] + 145 + k * 270; a = spr('q1', w); a > .02 and (PR.C(c, x, A[1] + 235, 118 * a, col, 6), [head(c, x - 55 + j * 55, A[1] + 215, 24, j + k, .7 - 1.2 * k, a=a) for j in range(3)], chalk(c, nm, x, A[1] + 420, 44, min(1, a), CH))
MX = [(CH, 0)]
BY = (13, 3, 1, 3)
PAGES = [
 ('d3', average, N, [('d5', None, '1 + 1 + 1 = 3', CH), ('d6', None, '3 / 10 workers', CH), ('d7', 'thirty', '= 30% left', YEL)]),
 ('e7', N, ((1.3, 1, 1), [[('e7', None, 'travels...', YEL), ('e7', 'frequently', 'frequently', CYAN), ('e7', 'called rarely', 'rarely', CYAN)], [('e7', 'a lot', 'a lot', CH), ('e7', 'is one', '1', GRN), ('e7', 'is zero', '0', GREY)], [('e8', None, 'never', CH), ('e9', 'zero', '0', GREY), ('e9', 'zero', '0', GREY)]], []), [('e9', 'drop first', 'no third switch: drop_first', YEL)]),
 ('f1', hide, N, [('f1', 'early', 'exam a day early?', CH), ('f2', None, 'only lucky', RED), ('f3', 'one worker', '1 of 5 is hidden', YEL), ('f3', 'never', 'never seen before!', GRN)]),
 ('f8', piles, N, [('f8', 'learn from', 'learn from 4', CH), ('f8', 'test on', 'test on 1', YEL), ('f8', 'swap', 'then swap', CH), ('f10', 'cross validation', 'CROSS VALIDATION', GRN)]),
 ('g6', alarm, N, [('g6', 'right', 'no fire: right!', GRN), ('g8', 'nothing', 'fire: silent...', RED), ('g9', 'eighty four', '84% = doing nothing', YEL)]),
 ('h1', squash, N, [('h2', 'minus two', 'start: -2', CH), ('h2', 'overtime', 'overtime: +2', ORG), ('h2', 'loving', 'loves the job: -2', GRN), ('h4', 'a boss', 'boss shouts: +2', RED), ('h5', 'eighty eight', '+2 points = 88%', YEL), ('h6', 'twelve', '-2 points = 12%', YEL)]),
 ('i1', matrix(BY, (('i6', 'thirteen'), ('i3', 'wrong'), ('i5', 'missed'), ('i3', 'caught'))), N, [('i1', 'twenty', '20 workers', CH), ('i2', 'four', '4 will leave', CH), ('i2', 'six people', 'alarm rings 6 times', CH), ('i6', 'confusion', 'CONFUSION MATRIX', YEL)]),
 ('i8', matrix(BY, (('i8', None),) * 4), N, [('i8', 'accuracy', 'ACCURACY', YEL), ('i9', 'sixteen', '16 / 20 = 80%', CH), ('i10', 'lazy', 'lazy: 80% too!', RED)]),
 ('i12', matrix(BY, (('i12', None),) * 4), N, [('i13', 'three', '3 of 4 = 75%', CH), ('i14', 'recall', 'RECALL: found them all?', GRN), ('i15', 'six', '3 of 6 = 50%', CH), ('i16', 'precision', 'PRECISION: true alarm?', ORG)]),
 ('j1', vote, N, [('j3', 'small total', 'small total mistake', CH), ('j3', 'please', 'easy: please the big group', RED)]),
 ('j4', N, N, [('j4', 'send', '1. send some home = undersampling', CH), ('j5', 'copy', '2. make copies = oversampling', CH), ('j6', 'microphone', '3. a microphone = class weights', YEL)]),
 ('j8', louder, N, [('j9', 'eight', '8 / 2 = 4 times', YEL), ('j10', 'two points', 'miss both, before: 2', CH), ('j11', 'eight', 'miss both, now: 2 x 4 = 8', RED), ('j12', 'five times', '%d / %d = about %d' % (D.STAY, D.LEFT, round(D.STAY / D.LEFT)), GRN)]),
 ('j19', beforeafter, N, [('j20', 'how are you', 'alarm = a nice chat', GRN), ('j22', 'empty desk', 'missed = an empty desk', RED), ('j22', 'expensive', 'costly alarm? choose again', CH)]),
 ('k6', copies, N, [('k7', 'exam', 'same person in both!', RED), ('k10', 'data leakage', 'DATA LEAKAGE', YEL), ('k10', 'split first', '1. split first', GRN), ('k10', 'then copy', '2. then copy', GRN)]),
 ('l1', stairs, N, [('l2', 'ninety', '90  left', RED), ('l2', 'seventy', '70  stayed', CYAN), ('l2', 'fifty', '50  left', RED), ('l2', 'thirty', '30  stayed', CYAN), ('l2', 'and ten', '10  stayed', CYAN), ('l5', 'ROC curve', 'ROC CURVE', YEL), ('l7', 'coin', 'coin = the diagonal', GREY)]),
 ('l8', pairs, N, [('l9', 'three wins', '3 wins', GRN), ('l11', 'two wins', '+ 2 wins', GRN), ('l13', 'six pairs', '2 x 3 = 6 pairs', CH), ('l13', 'five out', '5 / 6 = 0.83', YEL), ('l14', 'A U C', 'AUC: 1 = perfect', CH), ('l14', 'coin', '0.5 = a coin', GREY)]),
 ('l19', N, N, [('l19', 'louder', 'louder, not smarter', YEL), ('l20', 'moves the line', 'balancing moves the line', GRN), ('l20', "doesn't add", 'it adds no knowledge', RED)]),
 ('m1', race, N, []),
 ('o9', duel, N, [('o9', None, 'who did you catch?', CH), ('o10', None, 'lazy: nobody', RED), ('o12', None, 'ours: 31 of 47', GRN)]),
 ('p14', witnesses, N, [('p15', 'nothing', 'lose one: nothing lost', CH), ('p16', 'higher level', 'high level = high salary', CH), ('p16', 'manage without', 'not useless, just not alone', GRN)]),
 ('q1', worlds, N, [('q1', 'one clue', 'change ONE clue', YEL), ('q1', 'nothing else', 'keep all the others', CH)]),
 ('q3', N, N, [('q3', 'louder', 'a balanced model is louder', CH), ('q3', 'risk score', 'risk score, not a real chance', YEL), ('q4', "isn't proof", 'linked is not proof', RED)]),
 ('r4', N, N, [('r4', 'cleaned', 'clean the table', CH), ('r4', 'hid an exam', 'hide the exam', CH), ('r4', 'lazy', 'beat the lazy model', CH), ('r4', 'balanced', 'balance, and split first', CYAN), ('r4', 'confusion', 'confusion matrix + ROC', YEL), ('r4', 'the clue', 'find the clue that matters', GRN)]),
]
OPEN = {}
# a heading for pages that would start empty: page -> (heading, the moment the real drawing starts)
OPENERS = dict(d3=('average of 0s and 1s = ?', 'd4', None), f8=('time to practice', 'f8', 'five piles'), j1=('why is it shy?', 'j1', 'eight'), j4=('3 ways to fix it', 'j4', 'send some'),
            j8=('class weights, by hand', 'j8', 'eight stay'), q1=('what if... ?', 'q1', 'change one'), q3=('2 warnings', 'q3', 'balanced'), r4=('what we built today', 'r4', 'cleaned'))
class Book:
    """pages used in this video, with every note placed. items: (cue time, text, x, y, size, colour, align, line id)"""
    def __init__(s, order, n=None):
        idx = {}; allp = [p for p in PAGES if p[0][0] != '!']
        if n: allp = allp + OPEN.get(n, [])
        import script; full = [r[0] for r in script.lines()]; seq = ([] if n else []) + full + ['qy%d' % k for k in range(1, 10)]; pos = {i: k for k, i in enumerate(seq)}; s.P = []
        for k, (i, pic, tab, notes) in enumerate(allp):
            e = pos[allp[k + 1][0]] if k + 1 < len(allp) else 999; mine = [j for j in order if pos[i] <= pos[j] < e]
            if mine: s.P.append((T[mine[0]][0] - .15 if s.P else 0, pic, *s.place(pic, tab, notes), i, (80, 290, 1000, 648) if TALL and tab else PICA))
        s.P.sort(key=lambda p: p[0])
    def place(s, pic, tab, notes):
        items, lines_ = [], []; A = (WORDA if not (TALL and tab) else (90, 662, 990, 1094)) if pic else FULLA; ok = lambda q: q[0] in HAS and (not q[1] or q[1].lower() in SH.TTS[q[0]].lower() or MISSING.append(tuple(q[:2]))); notes = [q for q in notes if ok(q)]
        rows = list(tab[1]) + list(tab[2]) if tab else []; nt = len(tab[1]) if tab else 0; n = len(rows) + len(notes)
        if not n: return items, lines_
        two = TALL and not tab and len(notes) > 4; m = (n + 1) // 2 if two else n
        rh = min((A[3] - A[1]) / max(m, 3 if pic else 4), 170 if not pic else (125 if TALL else 100)); y0 = A[1] + ((A[3] - A[1]) - rh * m) / 2
        for r, row in enumerate(rows):
            y = y0 + rh * r; ws = tab[0] if r < nt else (1,) * len(row); x = A[0]
            for w, cell in zip(ws, row):
                cw = (A[2] - A[0]) * w / sum(ws)
                if cell and cell[0] in HAS: items.append((at(cell[0], cell[1]) + (0 if cell[1] else .1), cell[2], x + cw / 2, y + rh * .72, min(60, rh * .66), cell[3], cw - 14, cell[0]))
                x += cw
            if r < nt: t0 = min([at(q[0], q[1]) for q in row if q and q[0] in HAS] + [1e9]); lines_.append((t0, A[0], y + rh - 2, A[2]))
        for k, (i, w, txt, col) in enumerate(notes):
            r = len(rows) + (k // 2 if two else k); cw = (A[2] - A[0]) / (2 if two else 1); x = A[0] + cw * ((k % 2 if two else 0) + .5); items.append((at(i, w) + (0 if w else .1), txt, x, y0 + rh * r + rh * .68, min((86 if TALL else 64) if pic else (110 if n < 3 else 84), rh * .68), col, cw - (40 if two else 16), i))
        return items, lines_
    def draw(s, c, tg):
        p = [q for q in s.P if tg >= q[0]] or s.P[:1]; _, pic, items, lns, _, area = p[-1]; B = BOARD; c.save(); c.rectangle(B[0], B[1], B[2] - B[0], B[3] - B[1]); c.clip()
        hd = OPENERS.get(p[-1][4])
        if hd and not TALL and hd[1] in HAS:
            u = at(hd[1], hd[2]) - tg
            if u > 0: chalk(c, hd[0], (B[0] + B[2]) / 2, 420, 104, min(appear(tg, p[-1][0] + .25, .4), clamp(u / .35)), YEL, maxw=B[2] - B[0] - 160)
        if pic: pic(c, area, tg)
        for t0, x0, y, x1 in lns: a = appear(tg, t0, .5); a > 0 and line(c, x0, y, lerp(x0, x1, a), y, 2, GREY, .6)
        for t, txt, x, y, z, col, mw, _ in items:
            if tg > t: chalk(c, txt, x, y, z, appear(tg, t, .3), col, maxw=mw)
        c.restore()
