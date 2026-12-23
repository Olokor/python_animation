"""
pages.py - the chalkboard, one page per idea. The same pages serve the wide lesson and the tall shorts.
Each page = a PICTURE (left in the lesson, top in a short) + WORDS (right / below). Words are rows; a row appears on its cue word.
row = (line id, cue word or None, text, colour)     table = column widths + rows of such cells
"""
import numpy as np, engine as E
from engine import *
from toolkit import *
from tools import axes, curve, pts, ticks, bell, GRN, GREY, ORG
import tools, motion as M, props as PR, data as D, steps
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
def dots_(c, P, X, Y, k=1.0, col=YEL, r=5, a=.8):
    """a cloud of many days, drawn fast: k = how much of the cloud is there"""
    n = int(len(X) * clamp(k)); c.new_path()
    for u, v in zip(X[:n], Y[:n]): x, y = P.X(u), P.Y(v); c.move_to(x + r, y); c.arc(x, y, r, 0, 7)
    c.set_source_rgba(*col, a); c.fill()
def lab(c, s, x, y, size, a, col, align='c'):
    """chalk on a dark patch, so it can be read on top of a cloud of dots"""
    if a <= .02: return
    w = text_width(c, s, size, 'Patrick Hand') + 20; x0 = x - w / 2 if align == 'c' else x - 10 if align == 'l' else x - w + 10; c.new_path(); rr(c, x0, y - size * .82, w, size * 1.08, 8); fill(c, rgb('#16291f'), .88 * a); chalk(c, s, x, y, size, a, col, align)
def fullpic(f): f.full = True; return f
# ------------------------------------------------------------------ the Miss: a character as big as our mistake
def miss(c, x, y, v, s=1.0, a=1.0):
    r = s * (16 + 120 * v / 1553.); w = math.sin(E.TNOW * 2.4) * .04; mad = clamp((v - 480) / 900.)
    if r * a < 1: return
    c.save(); c.translate(x, y); c.scale(a * (1 + w), a * (1 - w)); c.new_path()
    for k in range(25): q = k / 24 * 2 * math.pi; rr_ = r * (1 + (.04 + .05 * mad) * math.sin(q * 7 + E.TNOW * 3)); (c.line_to if k else c.move_to)(rr_ * math.cos(q), rr_ * math.sin(q))
    c.close_path(); col = mix(rgb('#8fd0a0'), rgb('#e0503c'), clamp((v - 400) / 700.)); fs(c, col, 5); M.face(c, 0, 0, r * .72, brow=-.2 + .9 * mad, smile=.7 - 1.3 * mad, mouth=.35 * mad, blink=blinking(E.TNOW, .7), skin='#%02x%02x%02x' % tuple(int(255 * q) for q in col))
    for k in (-1, 1): c.new_path(); c.move_to(0, -r * .98); c.curve_to(k * r * .5, -r * 1.45, k * r * .62, -r * .85, 0, -r * .98); fs(c, rgb('#f4d35e'), 4)          # her bow
    c.restore()
LADDER = [('lazy', 'lazy guesser'), ('one', 'temperature'), ('four', '4 clues'), ('eleven', '11 clues'), ('bend', 'the bend'), ('wide', '454, no fee'), ('ridge', 'Ridge'), ('lasso', 'Lasso'), ('final', 'final exam')]
def score(n, i, w=None, shown=None):
    """the score board after model n; the new bar grows at the cue (i, w)"""
    @fullpic
    def pic(c, A, tg):
        A = FULLA; k = M.inout(clamp(cue(i, w) / 1.0)); x0 = A[0] + (250 if TALL else 235); m = max(n + 1, 5); rh = min((A[3] - A[1] - 70) / m, 92); sc = ((A[2] - x0) * (.62 if TALL else .52)) / 1553.
        chalk(c, 'average miss, in rides', x0, A[1] + 36, 40, 1, GREY, 'l')
        for j in range(n + 1):
            key, nm = LADDER[j]; v = D.SC[key]; g = 1 if j < n else k; y = A[1] + 62 + rh * j; nw = j == n; col = RED if v > 1000 else (ORG if v > 600 else GRN)
            if g <= .01: continue
            chalk(c, nm, x0 - 16, y + rh * .6, min(40, rh * .62), 1, YEL if nw else CH, 'r', maxw=x0 - A[0] - 14); c.new_path(); c.rectangle(x0, y + rh * .12, max(3, v * sc * g), rh * .68); fs(c, col, 3, 1 if nw else .55); chalk(c, num(v * g if nw else v), x0 + v * sc * g + 14, y + rh * .62, min(44, rh * .66), 1, YEL if nw else CH, 'l')
        v0 = D.SC[LADDER[n - 1][0]] if n else D.SC['lazy']; v = lerp(v0, D.SC[LADDER[n][0]], k); miss(c, A[2] - 150, A[3] - (190 if TALL else 175), v, 1.0 if not TALL else 1.05, 1 if n else max(.02, M.spring(cue(i, w), 2, 6)))
        chalk(c, 'the Miss', A[2] - 150, A[3] - 4, 40, 1, GREY)
    return pic
# ------------------------------------------------------------------ opening and question
def day22(c, A, tg):
    x = (A[0] + A[2]) / 2; chalk(c, '29 October 2012', x, A[1] + 70, 54, 1, YEL)
    for k, (t, v, col, q) in enumerate((('our guess', '3,763', CYAN, 1), ('the truth', '22', RED, 1))): y = A[1] + 175 + k * 190; chalk(c, t, x, y, 44, q, GREY); chalk(c, v, x, y + 88, 110, q, col)
@fullpic
def road(c, A, tg):
    A = FULLA; L = (('RAW FILE', 'raw', '#d9d4c4'), ('REPAIR', 'repair', '#ff8a7a'), ('TRAIN', 'train', '#f4d35e'), ('TEST', 'test', '#9ad1d4'), ('USE IT', 'honestly', '#8fe0a0'))
    for k, (nm, w, col) in enumerate(L): x = A[0] + 120 + k * (A[2] - A[0] - 240) / 4; y = (A[1] + A[3]) / 2 + (110 if k % 2 else -110); k and ap('i2', w) > .4 and line(c, x - (A[2] - A[0] - 240) / 4 + 20, y + (-160 if k % 2 else 160), x - 20, y + (-60 if k % 2 else 60), 7, CH); PR.plate(c, x, y, nm, cue('i2', w), 50, col)
def machine(c, A, tg):
    cx, cy = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2 + 25; PR.R(c, cx - 110, cy - 95, 220, 190, 24, '#8fb8c9', 6); PR.R(c, cx - 72, cy - 60, 144, 70, 12, '#16252c', 4); M.face(c, cx, cy - 25, 34, skin='#16252c', smile=.6) if 0 else text(c, 'MACHINE', cx, cy - 14, 34, rgb('#7df9ff')); g = (E.TNOW * 2) % 6.28
    for k in (-1, 1): c.save(); c.translate(cx + k * 50, cy + 52); c.rotate(g * k); star(c, 0, 0, 26, 16, 8); fs(c, rgb('#f4d35e'), 4); c.restore()
    for k, (nm, w) in enumerate((('warm?', 'warm'), ('raining?', 'raining'), ('holiday?', 'holiday'))): u = cue('q4', w); q = (E.TNOW * .35 + k / 3) % 1; y = cy - 100 + k * 100; u > 0 and PR.plate(c, lerp(A[0] + 72, A[0] + 100, q if tg > T['q6'][0] else 0), y, nm, u, 34, '#9ad1d4', pad=18)
    cue('q5') > 0 and PR.plate(c, A[2] - 72, cy, '4,352' if tg > at('q7', 'it gives') else 'rides', cue('q5', 'number'), 46, '#f4d35e', pad=20)
    chalk(c, 'CLUES', A[0] + 90, A[1] + 45, 46, ap('q4', 'clues'), CYAN); chalk(c, 'ANSWER', A[2] - 80, A[1] + 45, 46, ap('q5', 'answer'), YEL)
# ------------------------------------------------------------------ the table
def tab731():
    r = D.ROWS; i = 'a3'; g = [[(i, None, h, GREY) for h in ('date', 'temp', 'hum', 'cnt')]]
    for k in range(4): g.append([(i, None, r[k]['dteday'], CH), (i, None, r[k]['temp'][:4], CH), (i, None, r[k]['hum'][:4], CH), (i, None, r[k]['cnt'], CH)])
    return ((1.5, 1, 1, 1), g, [])
@fullpic
def table(c, A, tg):
    A = FULLA; w = [0, .34, .56, .78, 1.]; X = [lerp(A[0], A[2], q) for q in w]; rh = 78; y0 = A[1] + 66; hd = ('date', 'temp', 'hum', 'cnt'); C = lambda j: (X[j] + X[j + 1]) / 2
    def band(x0, y, x1, y1, col, a): a > 0 and (c.new_path(), c.rectangle(x0, y, x1 - x0, y1 - y), fill(c, col, .25 * a))
    s = T['a7'][0]; band(A[0], y0 + 14, A[2], y0 + 14 + rh, YEL, ap('a4') * (tg < s) + ap('a8') * (tg < T['a9'][0]))
    for j, wd in enumerate(('the date', 'temperature', 'hum ', 'c n t')): band(X[j], A[1], X[j + 1], A[3] - 90, CYAN, ap('a7', wd) * (tg < (at('a7', ('temperature', 'hum ', 'c n t')[j]) if j < 3 else T['a8'][0])))
    band(X[1], y0 + 14, X[2], y0 + 14 + rh, RED, 2 * ap('a9')); band(X[0], A[1], X[1], A[3] - 90, CYAN, ap('a4', 'one column') * (tg < T['a5'][0]))
    for j in range(4): chalk(c, hd[j], C(j), y0 - 14, 52, 1, GREY)
    line(c, A[0], y0 + 8, A[2], y0 + 8, 4, GREY)
    for k in range(4):
        r = D.ROWS[k]; y = y0 + 14 + rh * k + 54
        for j, v in enumerate((r['dteday'], '%.2f' % float(r['temp']), '%.2f' % float(r['hum']), r['cnt'])): chalk(c, v, C(j), y, 52, 1)
    chalk(c, '... 731 rows: one row = one day', (A[0] + A[2]) / 2, A[3] - 36, 48, 1, YEL)
    tg > T['a9'][0] and chalk(c, '0.34 WHAT?', C(1) + 40, A[3] - 94, 62, ap('a9'), RED)
def stretch(c, A, tg):
    x0, x1 = A[0] + 60, A[2] - 60; y, z = A[1] + 150, A[3] - 150; X = lambda t: lerp(x0, x1, (t + 8) / 47.); k = ap('b2', 'stretch', 1.0)
    chalk(c, 'in the file', (x0 + x1) / 2, y - 85, 42, 1, GREY); line(c, x0, y, x1, y, 7, RED); chalk(c, '0', x0, y - 24, 50, ap('b1', 'zero'), RED); chalk(c, '1', x1, y - 24, 50, ap('b1', 'one.'), RED)
    chalk(c, 'real degrees', (x0 + x1) / 2, z + 108, 42, 1, GREY); line(c, x0, z, x1, z, 7, CYAN); [line(c, X(t), z - 12, X(t), z + 12, 4, CYAN) for t in range(0, 40, 10)]; [chalk(c, '%d' % t, X(t), z + 52, 38, 1, CYAN) for t in (-8, 10, 20, 39)]
    q = ap('b3', None, .4)
    if q > 0: u = D.TEMP[0]; e = M.inout(clamp(cue('b3', 'take away') / 1.0)); line(c, X(u), y, X(u), lerp(y, z, e), 6, YEL); ring(c, X(u), lerp(y, z, e), YEL, 14); chalk(c, '0.34', X(u), y - 24, 50, q, YEL); e > .9 and chalk(c, '8 degrees', X(u) + 24, z - 34, 52, 1, YEL, 'l')
def minmax(c, A, tg):
    n = 9; v = [63, 48, 81, 0, 57, 70, 97, 44, 66]; x = (A[0] + A[2]) / 2; rh = (A[3] - A[1] - 70) / n; chalk(c, 'humidity', x, A[1] + 40, 46, 1, GREY)
    for k in range(n): q = (k == 3) * ap('c3', 'smallest') or (k == 6) * ap('c3', 'biggest'); y = A[1] + 62 + rh * (k + .72); chalk(c, '%d' % v[k], x, y, 46, 1, (RED if k == 3 else CYAN) if q > .3 else CH); q > 0 and halo(c, x, y - 15, 62, 27, RED if k == 3 else CYAN, q); q > 0 and chalk(c, 'smallest' if k == 3 else 'biggest', x + 80, y, 44, q, RED if k == 3 else CYAN, 'l')
G0, G1 = D.day('2012-08-08'), D.day('2012-08-26')
def gap(c, A, tg):
    P = P_(A, (0, G1 - G0), (-4, 36)); axes(c, P, 1, 'August 2012', 'degrees'); ticks(c, P, (), (0, 10, 20, 30)); k = ap('e1', None, 1.6); X = np.arange(G1 - G0 + 1.); j = D.day('2012-08-17') - G0
    curve(c, P, lambda u: np.interp(u, X, D.TEMP[G0:G1 + 1]), 0, X[-1], YEL, k, 7); curve(c, P, lambda u: np.interp(u, X, D.FEEL[G0:G1 + 1]), 0, X[-1], CYAN, ap('e1', 'feels like', 1.6), 7); cue('e2') > 0 and (line(c, P.X(j), P.Y(D.TEMP[G0 + j]), P.X(j), P.Y(D.FEEL[G0 + j]), 6, RED), ring(c, P.X(j), P.Y(D.FEEL[G0 + j]), RED)); chalk(c, 'temperature', P.X(1), P.Y(31.5), 40, 1, YEL, 'l'); chalk(c, 'feels like', P.X(1), P.Y(16), 40, ap('e1', 'feels like'), CYAN, 'l')
def neigh(c, A, tg):
    two = 'e8' in HAS and tg > T['e8'][0] - .1; v = (27, 26, 25) if two else (78, 71, 65); b = A[3] - 110; sc = (A[3] - A[1] - 260) / (34. if two else 95.); chalk(c, 'feels like, August' if two else 'humidity', (A[0] + A[2]) / 2, A[1] + 44, 46, 1, GREY); i = 'e8' if two else 'e6'
    for k, (w, nm) in enumerate((('day before', 'day before'), (None, 'broken day'), ('day after', 'day after'))):
        x = lerp(A[0] + 100, A[2] - 100, k / 2); mid = k == 1; g = (ap('e9' if two else 'e7', 'halfway', .7)) if mid else ap(i, w, .6); h = v[k] * sc * g
        if h > 1: PR.R(c, x - 58, b - h, 116, h, 6, '#8fe0a0' if mid else '#9ad1d4', 5); chalk(c, '%d' % v[k], x, b - h - 16, 60, g, GRN if mid else CH)
        mid and g < .05 and chalk(c, '?', x, b - 40, 110, 1, RED); chalk(c, nm, x, b + 52, 40, 1, RED if mid else CH)
O0, O1 = D.day('2012-10-23'), D.day('2012-11-04')
def bars22(c, A, tg):
    P = P_(A, (0, O1 - O0 + 1), (0, 9000)); axes(c, P, 1, 'October and November 2012', 'rides'); ticks(c, P, (), (3000, 6000)); j = D.day('2012-10-29') - O0
    for k in range(O1 - O0 + 1): v = D.CNT[O0 + k]; c.new_path(); c.rectangle(P.X(k + .14), P.Y(v), P.X(.72) - P.X(0), P.Y(0) - P.Y(v)); fs(c, RED if k == j else CYAN, 3)
    chalk(c, '22', P.X(j + .5), P.Y(0) - 22, 60, 1, RED); line(c, P.X(0), P.Y(D.MEAN), P.b[2], P.Y(D.MEAN), 4, YEL, .8 * ap('f1', 'a normal')); 'f3' in HAS and cue('f3', 'a hurricane') > 0 and spiral(c, P.X(j + .5), P.Y(5200), 60)
def spiral(c, x, y, r):
    for s in (0, math.pi):
        c.new_path()
        for k in range(40): u = k / 39; q = s + u * 5 - E.TNOW * 4; (c.line_to if k else c.move_to)(x + r * u * math.cos(q), y + r * u * math.sin(q))
        c.set_source_rgb(*CH); c.set_line_width(9); c.stroke()
# ------------------------------------------------------------------ look
def days_(c, A, tg):
    P = P_(A, (0, 731), (0, 9000)); axes(c, P, 1, 'two years, day by day', 'rides'); ticks(c, P, (), (2000, 4000, 6000, 8000)); k = ap('g1', 'left to right', 2.4); n = int(731 * k); y = D.YR == 0; X = np.arange(731.)
    dots_(c, P, X[y], D.CNT[y], k * 2, YEL, 5); dots_(c, P, X[~y], D.CNT[~y], k * 2 - 1, CYAN, 5); line(c, P.X(365), P.b[1], P.X(365), P.b[3], 3, GREY, .6); chalk(c, '2011', P.X(180), P.b[1] + 10, 44, 1, YEL); chalk(c, '2012', P.X(545), P.b[1] + 10, 44, k, CYAN)
def cloud(c, A, tg, k=1.0, top=9000, xm=36):
    P = P_(A, (-6, xm), (0, top)); axes(c, P, 1, 'degrees Celsius', 'rides'); ticks(c, P, [t for t in range(0, xm, 10)], (2000, 4000, 6000, 8000)); dots_(c, P, D.TT, D.TC, k, YEL, 5, .6); return P
def look2(c, A, tg): P = cloud(c, A, tg, ap('g8', 'every dot', 1.6)); q = ap('g10', 'hottest'); halo(c, P.X(30.5), P.Y(5000), 46, 130, RED, q * (tg > at('g10', 'hottest')))
def wicon(c, k, x, y, s=1.0):
    with PR.at(c, x, y, s):
        if k == 0: glow(c, 0, 0, 110, rgb('#fff2c4'), .5); PR.C(c, 0, 0, 44, '#ffd84d', 5); [PR.LN(c, 58 * math.cos(a), 58 * math.sin(a), 78 * math.cos(a), 78 * math.sin(a), lw=7, col='#ffd84d') for a in np.arange(8) * math.pi / 4 + E.TNOW * .5]
        else:
            [PR.C(c, dx, dy, r, '#dfe6ea' if k == 1 else '#8d99a6', 4) for dx, dy, r in ((-40, 0, 30), (38, 2, 32), (0, -16, 42))]; c.new_path(); c.rectangle(-42, -10, 84, 38); fill(c, rgb('#dfe6ea' if k == 1 else '#8d99a6'))
            if k == 1: [PR.LN(c, -60 + 6 * math.sin(E.TNOW * 2 + j), 46 + j * 16, 60 + 6 * math.sin(E.TNOW * 2 + j), 46 + j * 16, lw=6, col='#dfe6ea') for j in range(2)]
            else: [PR.LN(c, dx, 42 + (E.TNOW * 90 + dx * 7) % 34, dx - 6, 58 + (E.TNOW * 90 + dx * 7) % 34, lw=6, col='#9ad1ff') for dx in (-36, -12, 12, 36)]
def weather(i, ws):
    def pic(c, A, tg):
        b = A[3] - 75; sc = (A[3] - A[1] - 300) / 4900.; xs = [lerp(A[0] + 95, A[2] - 95, k / 2) for k in range(3)]
        for k in range(3):
            g = ap(i, ws[k], .7); v = D.N['weather'][k]; h = v * sc * g; wicon(c, k, xs[k], A[1] + 70, .8); chalk(c, ('clear', 'mist', 'rain')[k], xs[k], b + 54, 46, 1)
            if h > 1: c.new_path(); c.rectangle(xs[k] - 60, b - h, 120, h); fs(c, (YEL, CH, BLUE)[k], 5); chalk(c, num(round(v / 100) * 100), xs[k], b - h - 14, 46, g, YEL)
    return pic
# ------------------------------------------------------------------ envelope, practice exams, miss
def envelope(c, x, y, w, h, open_=0.0, label='147 days'):
    PR.R(c, x - w / 2, y - h / 2, w, h, 10, '#f3e3bd', 6)
    if open_ > 0: PR.R(c, x - w * .4, y - h / 2 - h * .62 * open_, w * .8, h * .8, 6, '#ffffff', 5); PR.R(c, x - w / 2, y - h * .1, w, h * .6, 10, '#f3e3bd', 6)
    fl = lerp(1, -1, clamp(open_)); PR.PG(c, [(x - w / 2, y - h / 2), (x, y - h / 2 + h * .52 * fl), (x + w / 2, y - h / 2)], '#e6cf98', 6)
    if open_ <= 0: PR.C(c, x, y + h * .04, h * .13, '#c8463c', 5); star(c, x, y + h * .04, h * .07, h * .035); fill(c, rgb('#f7c9b8'))
    chalk(c, label, x, y + h * .4, h * .19, 1, INK, maxw=w - 40)
def sealed(c, A, tg):
    x = (A[0] + A[2]) / 2; y = A[1] + (A[3] - A[1]) * .63; k = ap('j5', 'put them', 1.2); envelope(c, x, y, 380, 240, 0 if k >= 1 else .9 * (1 - k))
    for j in range(5): u = clamp(k * 1.6 - j * .12); u < 1 and PR.R(c, x - 190 + j * 80, lerp(A[1] + 14, y - 80, M.inout(u)), 62, 74, 6, '#fffdf4', 4)
    tg > T['j7'][0] and tg < T['j9'][0] and chalk(c, 'NO LOOKING', x, A[1] + 60, 66, ap('j8'), RED)
def shuffle(c, A, tg): pass
def folds(c, A, tg):
    n = 5; cw = (A[2] - A[0] - 20) / n; rh = (A[3] - A[1] - 30) / n; s = at('k3', 'then swap'); r_ = int(clamp((tg - s) / max(1, at('k3', 'then take') - s)) * 4.99) if tg > s else 0
    for r in range(n):
        for k in range(n):
            if (r == 0 and ap('k2', 'five piles') > 0) or (tg > s and r <= r_): hi = k == r and (r or cue('k3', 'test yourself') > 0); PR.R(c, A[0] + 10 + k * cw, A[1] + 15 + r * rh, cw - 10, rh - 12, 8, '#f2a03a' if hi else '#9ad1d4', 4); (hi or cue('k3', 'learn from') > 0) and chalk(c, 'test' if hi else 'learn', A[0] + 5 + (k + .5) * cw, A[1] + 15 + r * rh + rh * .54, 32, 1, INK)
def ruler(c, A, tg):
    y = (A[1] + A[3]) / 2 + 30; X = lambda v: lerp(A[0] + 70, A[2] - 70, (v - 2500) / 3000.); line(c, A[0] + 20, y, A[2] - 20, y, 6, CH); [(line(c, X(v), y - 14, X(v), y + 14, 5, CH), chalk(c, num(v), X(v), y + 62, 44)) for v in (3000, 4000, 5000)]; chalk(c, 'real', X(4000), y + 112, 46, ap('k5', 'the real'), GRN); ring(c, X(4000), y, GRN, 14)
    for i, w, v, k in (('k5', 'you guess', 5000, 'k6'), ('k7', None, 3000, 'k8')):
        if i in HAS and cue(i, w) > 0: ring(c, X(v), y, ORG, 14); chalk(c, 'guess', X(v), y - 40, 44, ap(i, w), ORG); a = ap(k); a > 0 and cue(k) > 0 and (line(c, X(4000), y - 110, lerp(X(4000), X(v), a), y - 110, 12, RED), chalk(c, '1,000', (X(v) + X(4000)) / 2, y - 130, 50, a, RED))
def lazy(c, A, tg): P = cloud(c, A, tg); curve(c, P, lambda u: u * 0 + D.MEAN, -6, 36, RED, ap('x1', None, 1.6) if 'x1' in HAS else ap('l1', 'always says', 1.2), 9); ('l2' in HAS and tg > T['l2'][0] or 'x1' in HAS) and lab(c, 'always 4,600', P.X(14), P.Y(D.MEAN + 1300), 50, 1, RED)
# ------------------------------------------------------------------ one clue
def first(c, A, tg): P = cloud(c, A, tg); curve(c, P, D.LINE, -6, 36, CYAN, ap('m1', 'straight line', 1.4), 8); a = ap('m2', 'the start'); a > 0 and 'm2' in HAS and (ring(c, P.X(0), P.Y(D.B0), RED, 16), lab(c, 'start', P.X(0) + 24, P.Y(D.B0) + 70, 46, a, RED, 'l')); b = ap('m2', 'the step'); b > 0 and (line(c, P.X(10), P.Y(D.LINE(10)), P.X(20), P.Y(D.LINE(10)), 8, ORG), line(c, P.X(20), P.Y(D.LINE(10)), P.X(20), P.Y(D.LINE(20)), 8, ORG), lab(c, 'steps up', P.X(21.5), P.Y(D.LINE(13)), 44, b, ORG, 'l'))
X3, Y3 = np.array([10, 20, 30.]), np.array([3800, 4400, 5900.]); TRY = [(1000, 100), (1000, 200)]
def threep(A): return P_(A, (0, 34), (0, 8000))
def thaxes(c, P): axes(c, P, 1, 'degrees', 'rides'); ticks(c, P, (10, 20, 30), (2000, 4000, 6000))
def three(c, A, tg): P = threep(A); thaxes(c, P); [pts(c, P, X3[j:j + 1], Y3[j:j + 1], YEL, 16, ap('m4', w)) for j, w in enumerate(('at ten', 'at twenty', 'at thirty'))]
def trying(n):
    def pic(c, A, tg):
        P = threep(A); thaxes(c, P); k = M.inout(clamp(cue('m10', 'two hundred') / 1.0)) if n else 1; s, w = 1000, lerp(100, 200, k) if n else 100; f = lambda v: s + w * v; curve(c, P, f, 0, 33, CYAN, 1 if n else ap('m5', 'start at', 1.4), 8)
        for j in range(3):
            g = ap('m12') if n else ap('m%d' % (6 + j), 'i miss'); d = f(X3[j]) - Y3[j]; y1, y2 = P.Y(Y3[j]), P.Y(f(X3[j]))
            if g > 0 and k >= 1: line(c, P.X(X3[j]), y1, P.X(X3[j]), lerp(y1, y2, g), 14, RED); chalk(c, num(abs(d)), P.X(X3[j]) + (16 if j < 2 else -16), (y1 + y2) / 2 + 14, 40, g, RED, 'l' if j < 2 else 'r')
        pts(c, P, X3, Y3, YEL, 13)
    return pic
def trytab(n):
    G = 1000 + (200 if n else 100) * X3; m = np.abs(G - Y3); i0 = ('m10', 'two hundred') if n else ('m5', None); gi = [('m11', w) for w in ('three', 'five', 'seven')] if n else [('m%d' % k, 'i guess') for k in (6, 7, 8)]; mi = [('m12', w) for w in ('eight', 'six', 'and one')] if n else [('m%d' % k, 'i miss') for k in (6, 7, 8)]
    rows = [[i0 + (h, GREY) for h in ('degrees', 'real', 'guess', 'miss')]] + [[i0 + ('%d' % X3[j], CH), i0 + (num(Y3[j]), YEL), gi[j] + (num(G[j]), CYAN), mi[j] + (num(m[j]), RED)] for j in range(3)]
    return ((1, 1, 1, 1), rows, [[i0 + ('start 1000 + %d x degrees' % (200 if n else 100), CYAN)], [(('m12', "that's") if n else ('m9', None)) + ('total miss: %s' % num(m.sum()), GRN if n else RED)]])
def loop(c, A, tg):
    cx, cy = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2 + 20; R = min(A[2] - A[0], A[3] - A[1]) * .37; wx = 2.1 if TALL else .84
    for k, (s, w, col) in enumerate((('GUESS', 'guess.', '#f4d35e'), ('MEASURE THE MISS', 'measure', '#ff8a7a'), ('CHANGE', 'change', '#9ad1d4'))):
        a = -math.pi / 2 + k * 2 * math.pi / 3; b = a + 2 * math.pi / 3
        if ap('m13', w) > .5: c.new_path(); c.arc(cx, cy, R, a + .35, b - .35); c.set_source_rgb(*CH); c.set_line_width(7); c.stroke(); x, y = cx + R * math.cos(b - .35), cy + R * math.sin(b - .35); PR.C(c, x, y, 12, '#ffffff', 3)
        PR.plate(c, cx + R * wx * math.cos(a), cy + R * math.sin(a), s, cue('m13', w), 40 if TALL else 30, col)
def found(c, A, tg):
    P = cloud(c, A, tg); curve(c, P, D.LINE, -6, 36, CYAN, ap('m14', None, 1.2), 9)
    if 'm15' in HAS and tg > at('m15', 'five thousand'): y = D.LINE(20); ring(c, P.X(20), P.Y(y), GRN); lab(c, '5,200', P.X(18), P.Y(y) - 26, 50, 1, GRN, 'r')
def fivemarks(c, A, tg):
    F = D.A(D.N['folds']); P = P_(A, (0, 5), (0, 1500)); axes(c, P, 1, 'five piles', 'miss'); lo, hi = int(F.argmin()), int(F.argmax())
    for k, v in enumerate(F): g = ap('m18', 'five different', .6 + .2 * k); c.new_path(); c.rectangle(P.X(k + .15), P.Y(v * g), P.X(.7) - P.X(0), P.Y(0) - P.Y(v * g)); fs(c, GRN if k == lo and ap('m18', 'the best') > .3 else RED if k == hi and ap('m18', 'the worst') > .3 else CYAN, 4); chalk(c, num(v), P.X(k + .5), P.Y(v) - 12, 38, g)
    a = ap('m20', 'average'); line(c, P.b[0], P.Y(F.mean()), lerp(P.b[0], P.b[2], a), P.Y(F.mean()), 6, YEL, a)
# ------------------------------------------------------------------ more clues
def twodays(c, A, tg):
    b = A[3] - 120; L = 'o1' if 'o1' in HAS else 'x1'
    for k, (v, d, w) in enumerate(((4400, '2011', 'four thousand' if L == 'o1' else 'both at'), (7900, '2012', 'seven thousand' if L == 'o1' else 'but one'))):
        x = lerp(A[0] + 140, A[2] - 140, k); g = ap(L, w, .7); h = v * (A[3] - A[1] - 260) / 8000. * g; h > 1 and PR.R(c, x - 70, b - h, 140, h, 8, '#f4d35e' if k == 0 else '#9ad1d4', 6); chalk(c, num(v), x, b - h - 18, 62, g, (YEL, CYAN)[k]); chalk(c, '20 degrees', x, b + 46, 42, 1); q = ap('o3', 'twenty eleven' if k == 0 else 'and twenty'); chalk(c, d if q > 0 else '?', x, b + 96, 50, 1, RED if q <= 0 else (YEL, CYAN)[k])
def tagtable():
    i = 'o6'; return ((1.3, 1.5), [[(i, None, 'clue', GREY), (i, None, 'price tag', GREY)], [(i, 'every day starts', 'start', CH), (i, 'one thousand', '1,400', YEL)], [(i, 'every degree', 'one degree', CH), (i, 'one hundred', '+ 140', GRN)], [(i, 'and the second', 'second year', CH), (i, 'two thousand', '+ 2,000', GRN)]], [[(i, 'rounded', 'rounded, so you can do it in your head', GREY)]])
def bill(a, rows, tot):
    g = [[(a, None, 'clue', GREY), (a, None, 'price tag', GREY), (a, None, 'how many', GREY), (a, None, 'rides', GREY)]] + rows; return ((1.3, 1.2, 1.2, 1.3), g, tot)
BILL1 = bill('o7', [[('o7', None, 'start', CH), ('o7', None, '1,400', YEL), None, ('o8', 'one thousand', '1,400', CH)], [('o7', None, 'degrees', CH), ('o7', None, '140', YEL), ('o7', 'twenty', '20', CYAN), ('o8', 'two thousand eight', '2,800', CH)], [('o7', None, 'second year', CH), ('o7', None, '2,000', YEL), ('o7', 'the year', '0', CYAN), ('o8', 'nothing', '0', CH)], [None, None, ('o9', None, 'our guess', GREY), ('o9', 'four thousand two', '4,200', GRN)], [None, None, ('o9', 'the real', 'real', GREY), ('o9', 'four thousand four', '4,400', YEL)]], [])
BILL2 = bill('o10', [[('o10', None, 'start', CH), ('o10', None, '1,400', YEL), None, ('o10', None, '1,400', CH)], [('o10', None, 'degrees', CH), ('o10', None, '140', YEL), ('o10', None, '20', CYAN), ('o10', None, '2,800', CH)], [('o10', None, 'second year', CH), ('o10', None, '2,000', YEL), ('o10', 'is one', '1', CYAN), ('o11', None, '2,000', GRN)], [None, None, ('o11', None, 'our guess', GREY), ('o11', 'six thousand', '6,200', GRN)], [None, None, ('o12', None, 'real', GREY), ('o12', 'seven thousand', '7,900', YEL)]], [])
def wind(c, A, tg):
    x, y = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2; L = (('humidity', 'humidity', '#9ad1d4'), ('wind', 'the wind', '#d9d4c4'))
    for k in range(6): u = (E.TNOW * .5 + k * .17) % 1; yy = y - 10 + k * 34; line(c, lerp(A[0] + 20, A[2] - 200, u), yy, lerp(A[0] + 150, A[2] - 60, u), yy, 6, CH, .5 * ap('o15', 'the wind') * math.sin(u * 3.14))
    for k, (n, w, col) in enumerate(L): PR.plate(c, x + (k * 2 - 1) * 125, A[1] + 100, n, cue('o15', w), 56, col)
    cue('o17', 'every extra') > 0 and PR.plate(c, x, A[3] - 90, '- 60 rides', cue('o17', 'takes away'), 76, '#ff8a7a')
# ------------------------------------------------------------------ switches
def codes(c, A, tg):
    for k, (nm, w) in enumerate((('clear', 'one means'), ('mist', 'two means'), ('rain', 'and three'))): y = lerp(A[1] + 85, A[3] - 85, k / 2); a = ap('r1', w); a > .02 and wicon(c, k, A[0] + 130, y, .85 * a); chalk(c, nm, A[0] + 290, y + 18, 56, a); chalk(c, '%d' % (k + 1), A[2] - 80, y + 26, 92, a, YEL)
def switches(c, A, tg):
    st = {'r7': None, 'r8': (1, 0), 'r10': (0, 1), 'r11': (0, 0)}; cur = None
    for i, v in st.items(): cur = v if (i in HAS and tg >= T[i][0] + .3) else cur
    on = cur or ((1, 0) if tg > at('r7', 'on is') and tg < at('r7', 'off is') else (0, 0)); k = 1 if on[0] else 2 if on[1] else 0; chalk(c, 'the day:', A[0] + 120, A[1] + 80, 48, float(cur is not None)); cur is not None and wicon(c, k, A[0] + 320, A[1] + 70, .75)
    for j, (nm, w) in enumerate((('MIST', 'for mist'), ('RAIN', 'for rain'))):
        a = ap('r7', w); x = lerp(A[0] + 150, A[2] - 150, j); y = (A[1] + A[3]) / 2 + 50; o = on[j]
        if a > .02: PR.R(c, x - 62, y - 95, 124, 190, 18, '#f4f1e6', 6); PR.R(c, x - 34, y - 62, 68, 124, 10, '#8fe0a0' if o else '#c9c3b6', 5); PR.R(c, x - 28, y - 56 + (0 if o else 56), 56, 56, 8, '#ffffff', 4); chalk(c, nm, x, y - 112, 48, a, CYAN); chalk(c, '1' if o else '0', x, y + 160, 76, a, GRN if o else GREY)
def tagbars(c, A, tg):
    nm = [('year 2', 'yr'), ('autumn', 'autumn'), ('spring', 'spring'), ('summer', 'summer'), ('work day', 'workingday'), ('mist', 'mist'), ('holiday', 'holiday'), ('rain', 'rain')]; rh = (A[3] - A[1] - 16) / 8; x0 = A[0] + 340; sc = 190 / 2000.; line(c, x0, A[1], x0, A[3] - 10, 4, CH)
    for k, (s, q) in enumerate(nm): v = D.N['eleven'][q]; y = A[1] + 8 + rh * k; g = M.spring(cue('r15') - k * .08, 2, 7) if cue('r15') > k * .08 else 0; w = v * sc * g; hot = (q == 'rain' and cue('r15', 'rain takes') > 0) or (q == 'holiday' and 'r16' in HAS and cue('r16') > 0); c.new_path(); c.rectangle(min(x0, x0 + w), y + rh * .15, max(1, abs(w)), rh * .68); fs(c, GRN if v > 0 else RED, 3); chalk(c, s, A[0] + 8, y + rh * .68, 38, 1, YEL if hot else CH, 'l'); chalk(c, ('+' if v > 0 else '') + num(v), x0 + w + (12 if v > 0 else -12), y + rh * .68, 34, min(1, g), YEL if hot else CH, 'l' if v > 0 else 'r') if v > 0 else chalk(c, num(v), x0 + 12, y + rh * .68, 34, min(1, g), YEL if hot else CH, 'l')
# ------------------------------------------------------------------ leak
def zero(c, A, tg):
    x, y = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2; L = 't1' if 't1' in HAS else 'x1'; chalk(c, 'MISS', x, A[1] + 80, 60, 1, GREY); chalk(c, '0', x, y + 110, 330, ap(L, 'misses by'), GRN)
    if tg > (T['t4'][0] if 't4' in HAS else 1e9): PR.plate(c, x, y + 20, 'SUSPICIOUS', cue('t4', 'suspicious') if 'suspicious' in SH.TTS['t4'].lower() else cue('t4'), 74, '#ff8a7a', rot=-.14)
SUM = ((1.6, 1), [[('t6', 'casual', 'casual = visitors', CYAN), ('t7', 'three hundred', '331', CH)], [('t6', 'registered', 'registered = members', YEL), ('t7', 'six hundred', '654', CH)], [('t8', None, 'together', GREY), ('t9', None, '985', RED)], [('t9', 'that', 'the answer (cnt)', GREY), ('t9', 'that', '985', RED)]], [])
def clock(c, A, tg):
    x, y = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2; PR.C(c, x, y, 165, '#fffdf4', 9); [PR.LN(c, x + 135 * math.cos(a), y + 135 * math.sin(a), x + 152 * math.cos(a), y + 152 * math.sin(a), lw=7) for a in np.arange(12) * math.pi / 6]; PR.LN(c, x, y, x, y + 85, lw=13); PR.LN(c, x, y, x + 3, y - 125, lw=9); PR.C(c, x, y, 11, '#c8463c', 4); chalk(c, '6 in the morning', x, A[3] - 16, 48, 1, YEL)
# ------------------------------------------------------------------ the bend
def noend(c, A, tg):
    z = M.inout(clamp(cue('u3', 'climbs forever') / 1.2)) if 'u3' in HAS else 0; P = P_(A, (-6, lerp(36, 64, z)), (0, lerp(9000, 12500, z))); axes(c, P, 1, 'degrees Celsius', 'rides'); ticks(c, P, (0, 20, 40, 60) if z > .5 else (0, 10, 20, 30), (4000, 8000) if z < .5 else (4000, 8000, 12000)); dots_(c, P, D.TT, D.TC, 1, YEL, 5, .6); curve(c, P, D.LINE, -6, 64, CYAN, 1, 8)
    'u2' in HAS and tg < T['u3'][0] and halo(c, P.X(30.5), P.Y(5000), 46, 130, RED, ap('u2')); i = 'u4' if 'u4' in HAS else 'x1'; z > .9 and ring(c, P.X(60), P.Y(D.LINE(60)), RED)
def forces(c, A, tg):
    P = P_(A, (0, 36), (0, 9500)); axes(c, P, 1, 'degrees', 'rides'); ticks(c, P, (10, 20, 30), (3000, 6000, 9000)); curve(c, P, lambda u: 290 * u, 0, 32, GRN, ap('u6', 'every degree', 1.5), 9); curve(c, P, lambda u: 6 * u * u, 0, 32, RED, ap('u6', 'multiply', 3), 9); chalk(c, 'lift', P.X(16), P.Y(5600), 56, ap('u6', 'the lift'), GRN, 'r'); chalk(c, 'pull', P.X(26), P.Y(2700), 56, ap('u6', 'the pull'), RED, 'l')
def liftpull():
    g = [[('u8', 'rounded', h, k) for h, k in (('degrees', GREY), ('lift', GRN), ('pull', RED), ('= left', YEL))]]
    for t, i in ((10, 'u9'), (20, 'u10'), (30, 'u11')): g.append([(i, None, '%d' % t, CH), (i, 'the lift', num(290 * t), GRN), (i, 'the pull', '- ' + num(6 * t * t), RED), (i, 'that leaves', num(290 * t - 6 * t * t), YEL)])
    return ((1, 1.2, 1.2, 1.2), g, [[('u8', 'the lift', 'lift = 290 x degrees', GRN)], [('u8', 'and the pull', 'pull = 6 x degrees x degrees', RED)]])
def hill(c, A, tg):
    P = cloud(c, A, tg); curve(c, P, D.HILL, -6, 36, GRN, ap('u12', None, 2.0), 10); a = ap('u12', 'between'); a > 0 and (line(c, P.X(D.TOP), P.b[3], P.X(D.TOP), lerp(P.b[3], P.Y(D.HILL(D.TOP)), a), 5, RED), ring(c, P.X(D.TOP), P.Y(D.HILL(D.TOP)), RED), lab(c, '23.5', P.X(D.TOP) - 14, P.b[3] - 16, 50, a, RED, 'r'))
# ------------------------------------------------------------------ greedy
def combos(c, A, tg):
    for k, (a, b, w) in enumerate((('temperature', 'temperature', 'itself'), ('temperature', 'summer', 'temperature times'), ('humidity', 'wind x holiday', 'humidity times'))): y = A[1] + 90 + k * 150; u = cue('v3', w); x = (A[0] + A[2]) / 2; PR.plate(c, x - 145, y, a, u, 38, '#9ad1d4', pad=20); u > .2 and chalk(c, 'x', x, y + 14, 50, 1, YEL); PR.plate(c, x + 145, y, b, u - .25, 38, '#f4d35e', pad=20)
def slopes(c, A, tg):
    P = P_(A, (-6, 34), (0, 9000)); axes(c, P, 1, 'degrees Celsius', 'rides'); ticks(c, P, (0, 10, 20, 30), (2000, 4000, 6000, 8000))
    for j, (s, i, w, col, x0, x1) in enumerate(((1, 'v4', 'in winter', CYAN, -5, 18), (3, 'v4', 'in summer', ORG, 18, 32.5))): m = D.TS == s; a = ap(i, w); dots_(c, P, D.TT[m], D.TC[m], a, col, 5, .6); (q, r) = D.N['slopes'][j]; curve(c, P, lambda u: r + q * u, x0, x1, col, ap(i, w, 1.6), 10)
    chalk(c, 'winter: +216', P.X(-5), P.Y(7300), 46, ap('v4', 'two hundred'), CYAN, 'l'); chalk(c, 'summer: +2', P.X(16), P.Y(8500), 46, ap('v4', 'about two.'), ORG, 'l')
def grid(i0, w0, kept=None):
    def pic(c, A, tg):
        n = 454; nc = 24; nr = 19; u = min((A[2] - A[0] - 20) / nc, (A[3] - A[1] - 20) / nr); x0 = (A[0] + A[2] - u * nc) / 2; y0 = (A[1] + A[3] - u * nr) / 2; k = int(n * ap(i0, w0, 1.8)); q = cue(*kept) if kept else -1
        for s, col, al in ((0, CYAN, .9), (1, GRN, 1)):
            c.new_path()
            for j in range(k):
                good = D.LASSO[j] != 0; out = q > 0 and not good and (j * 37 % n) / n < q / 1.6
                if s == 0 and (q <= 0 or not good) and not out or s == 1 and q > 0 and good: c.rectangle(x0 + (j % nc) * u + 2, y0 + (j // nc) * u + 2, u - 5, u - 5)
            c.set_source_rgba(*col, al); c.fill()
    return pic
def twobars(c, A, tg):
    b = A[3] - 80; sc = (A[3] - A[1] - 200) / 800.
    for k, (nm, v, i, w, col) in enumerate((('learning days', 315, 'v9', 'three hundred', GRN), ('practice exam', 780, 'v11', None, RED))): x = lerp(A[0] + 140, A[2] - 140, k); g = ap(i, w, .8); h = v * sc * g; h > 1 and PR.R(c, x - 75, b - h, 150, h, 8, '#8fe0a0' if k == 0 else '#e0503c', 6); chalk(c, num(v), x, b - h - 18, 76, g, col); chalk(c, nm, x, b + 54, 44, 1)
def giants(c, A, tg):
    y = (A[1] + A[3]) / 2 + 10; x = (A[0] + A[2]) / 2; push = math.sin(E.TNOW * 30) * 5
    for s, i, w, v, col in ((-1, 'v16', 'minus', '-507,167', '#e0503c'), (1, 'v16', 'and plus', '+501,454', '#57b36a')):
        u = cue(i, w)
        if u > 0: q = M.spring(u, 2, 6); c.save(); c.translate(x + s * 135 + push, y + 40); c.scale(q, q); PR.R(c, -105, -170, 210, 300, 60, col, 7); M.face(c, 0, -60, 74, brow=.8, smile=-.5, mouth=.4, skin=col, gaze=(-s, 0)); c.restore(); chalk(c, v, x + s * 135, A[1] + 50, 54, 1, RED if s < 0 else GRN)
    cue('v17', 'cancel') > 0 and chalk(c, 'together: about -6,000', x, A[3] - 18, 46, ap('v17', 'cancel'), YEL)
# ------------------------------------------------------------------ ridge
def lighter(c, A, tg):
    b = A[3] - 70; k = M.inout(clamp(cue('xx4', 'shrink') / 1.4)); V = [(330, 95), (42, 38), (290, 80), (28, 26), (60, 50)]
    for j, (p, q) in enumerate(V): x = lerp(A[0] + 60, A[2] - 60, j / 4); h = lerp(p, q, k); PR.R(c, x - 44, b - h, 88, h, 14, '#e0503c' if h > 150 else '#8fe0a0', 5); PR.R(c, x - 18, b - h - 18, 36, 20, 8, '#8a5a3b', 4); h > 60 and M.face(c, x, b - h / 2, 26, brow=clamp(h / 250 - .3), smile=.5 - h / 250, skin='#e0503c' if h > 150 else '#8fe0a0')
    chalk(c, 'every bag is a price tag', (A[0] + A[2]) / 2, A[3] - 16, 42, 1, GREY)
def scaler(c, A, tg):
    x0, x1 = A[0] + 40, A[2] - 40; X = lambda t: lerp(x0, x1, (t + 2) / 35.); y = A[1] + 190; z = A[3] - 120; line(c, x0, y, x1, y, 7, CYAN); line(c, x0, z, x1, z, 7, YEL); chalk(c, 'degrees', x0, A[1] + 100, 44, 1, CYAN, 'l'); chalk(c, 'steps from normal', x0, z + 90, 44, ap('xx6', 'one step'), YEL, 'l')
    for t, s, i, w in ((15.5, '0', 'xx6', 'fifteen'), (24, '+1', 'xx7', 'twenty four'), (7, '-1', 'xx7', 'seven')): a = ap(i, w); a > 0 and (ring(c, X(t), y, YEL, 12), chalk(c, '%g' % t, X(t), y - 30, 52, a), line(c, X(t), y + 24, X(t), lerp(y + 24, z - 24, a), 4, GREY), chalk(c, s, X(t), z - 30 + 0, 1, 0), ring(c, X(t), z, YEL, 12), chalk(c, s, X(t) + 22, z - 24, 56, ap('xx6', 'one step') if s == '0' else ap('xx7', 'plus one' if s == '+1' else 'minus one'), YEL, 'l'))
def valley(c, A, tg):
    P = P_(A, (-1.4, 4.3), (400, 1150), 95); axes(c, P, 1, 'fee', 'miss'); X = np.log10(D.A(D.RID[0])); Y = D.A(D.RID[1]); xk = M.keys(tg, [(at('xx10'), -1.0), (at('xx10', 'a tiny'), 0), (at('xx10', 'a fee of ten'), 1), (at('xx10', 'one hundred,'), 2), (at('xx10', 'and one thousand') + .8, 3), (T['xx10'][1], 4)]) if 'xx10' in HAS else 4
    [chalk(c, s, P.X(v), P.b[3] + 36, 32) for v, s in ((0, '1'), (1, '10'), (2, '100'), (3, '1000'), (4, '10000'))]; curve(c, P, lambda u: np.interp(u, X, Y), -1, max(-.99, xk), CYAN, 1, 8)
    z = ap('xx10', 'no fee'); z > 0 and (line(c, P.b[0], P.Y(780), lerp(P.b[0], P.b[2], z), P.Y(780), 5, RED), chalk(c, 'no fee: 780', P.X(.6), P.Y(800), 42, z, RED))
    for v, w, s in ((0, 'six hundred and eleven', 611), (1, 'five hundred and fifty', 553), (2, 'five hundred and fifteen', 515), (3, 'six hundred and thirty', 634)): a = ap('xx10', w); a > 0 and (ring(c, P.X(v), P.Y(s), GRN if v == 2 else YEL, 12), chalk(c, '%d' % s, P.X(v), P.Y(s) + (54 if v < 3 else -26), 44, a, GRN if v == 2 else CH))
CENTS = ((1.6, 1.1, 1.1), [[('y5', 'zero point', 'junk tag: 0.1', GREY), ('y6', None, 'RIDGE', CYAN), ('y8', None, 'LASSO', ORG)], [('y5', 'saves', 'it saves', CH), ('y6', None, '2 cents', GRN), ('y8', None, '2 cents', GRN)], [('y6', 'charges', 'it costs', CH), ('y7', 'only one cent', '1 cent', YEL), ('y8', 'ten cents', '10 cents', RED)], [('y7', 'i save', 'in or out?', CH), ('y7', 'stays', 'STAYS', RED), ('y9', None, 'OUT', GRN)]],
  [[('y7', None, 'Ridge fee: 0.1 x 0.1 = 0.01', CYAN)], [('y8', 'just the', 'Lasso fee: just 0.1', ORG)]])
# ------------------------------------------------------------------ twins
TW = [s.replace('[', ' ').replace(']', ' ').replace(',', ' ').split() for s in D.OUT['twins']]; TW = [[int(v) for v in r] for r in TW]       # plain, lasso, net: group 1 temp feels, group 2 temp feels
def twinpic(which, cues):
    def pic(c, A, tg):
        g2 = tg >= at(*cues[1]); r = TW[which][2:] if g2 else TW[which][:2]; y = (A[1] + A[3]) / 2 + 20; sc = (A[3] - A[1]) * .30 / 2900; t0 = at(*(cues[1] if g2 else cues[0])); chalk(c, 'GROUP %d' % (2 if g2 else 1), (A[0] + A[2]) / 2, A[1] + 44, 48, 1, YEL); line(c, A[0] + 30, y, A[2] - 30, y, 4, CH)
        for k, (nm, col) in enumerate((('temperature', '#4f7fb5'), ('feels like', '#3f8f6a'))):
            v = r[k]; x = lerp(A[0] + 150, A[2] - 150, k); g = M.spring(tg - t0 - .3 - k * .3, 2, 6) if tg > t0 + .3 + k * .3 else 0; h = v * sc * g
            if abs(h) > 1: PR.R(c, x - 62, y - max(h, 0), 124, abs(h), 8, col if v > 0 else '#e0503c', 5)
            chalk(c, nm, x, A[3] - 14, 42, 1, (CYAN, GRN)[k]); g > 0 and chalk(c, ('+' if v > 0 else '') + num(v) if v else '0  FIRED', x, y - max(h, 0) - 16 if v >= 0 else y - h + 48, 50, min(1, g), RED if v <= 0 else CH)
    return pic
def twinface(c, A, tg):
    for k, (nm, col, w) in enumerate((('temperature', '#4f7fb5', 'the temperature'), ('feels like', '#3f8f6a', 'and the feels'))): x = lerp(A[0] + 150, A[2] - 150, k); bell(c, x, A[3] - 130, 1.3, '', ap('aa1', w), 62, col, A[3] + 900); chalk(c, nm, x, A[3] - 60, 48, ap('aa1', w), (CYAN, GRN)[k])
SHARE = ((1.5, 1.5), [[('bb3', 'one twin', 'one twin takes 2', CH), ('bb4', None, '2 x 2 = 4', RED)], [('bb4', 'share', 'they share: 1 and 1', CH), ('bb4', 'plus one', '1 + 1 = 2', GRN)]], [[('bb4', 'sharing', 'Ridge fee: sharing is cheaper', CYAN)]])
# ------------------------------------------------------------------ winner, envelope, failures
@fullpic
def board_all(c, A, tg):
    A = FULLA; L = [('lazy guesser', 'lazy', 'cc2', 'the lazy'), ('1 clue', 'one', 'cc2', 'one clue'), ('4 clues', 'four', 'cc2', 'four clues'), ('11 clues', 'eleven', 'cc2', 'eleven'), ('12 + the bend', 'bend', 'cc2', 'and the bend'), ('454, no fee', 'wide', 'cc3', 'all the'), ('454, Elastic Net', 'net', 'cc3', 'elastic'), ('454, Ridge', 'ridge', 'cc3', 'ridge'), ('454, Lasso', 'lasso', 'cc3', 'and lasso')]; rh = (A[3] - A[1]) / 9; x0 = A[0] + 320; sc = (A[2] - x0 - 130) / 1553.
    for k, (nm, q, i, w) in enumerate(L): y = A[1] + rh * k; g = ap(i, w, .6); v = D.SC[q]; win = q == 'lasso' and cue('cc4') > 0; chalk(c, nm, x0 - 16, y + rh * .7, 42, 1 if g > 0 else .35, YEL if win else CH, 'r'); g > 0 and (c.new_path(), c.rectangle(x0, y + rh * .16, v * sc * g, rh * .68), fs(c, YEL if win else RED if v > 1000 else ORG if v > 600 else GRN, 3), chalk(c, num(v), x0 + v * sc * g + 14, y + rh * .72, 42, g, YEL if win else CH, 'l'))
    cue('cc4') > 0 and PR.pop(c, cue('cc4'), x0 + D.SC['lasso'] * sc + 190, A[3] - rh * .5, PR.i_crown, .42)
def duel(c, A, tg):
    for k, (nm, l, v, i, w, col) in enumerate((('THE BEND', '12 clues', '571', 'cc5', 'the bend', '#f4d35e'), ('LASSO', '84 clues', '496', 'cc6', None, '#f2a03a'))): y = A[1] + 120 + k * 250; PR.plate(c, (A[0] + A[2]) / 2, y - 40, nm, cue(i, w), 64, col); a = ap(i, w); chalk(c, '%s, miss %s' % (l, v), (A[0] + A[2]) / 2, y + 62, 54, a)
def opening(c, A, tg): k = M.inout(clamp(cue('dd4', 'open it') / .7)) if 'dd4' in HAS else 0; x, y = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2 + 60; envelope(c, x + (math.sin(tg * 40) * 5 if 0 < k < 1 else 0), y, 400, 250, .95 * k)
def realguess(c, A, tg):
    P = P_(A, (0, 9000), (0, 9000), 95); axes(c, P, 1, 'real rides', 'our guess'); ticks(c, P, (), (3000, 6000)); [chalk(c, num(v), P.X(v), P.b[3] + 36, 34) for v in (3000, 6000)]; curve(c, P, lambda u: u, 0, 9000, GRN, ap('dd8', 'perfect', 1.2), 7); dots_(c, P, D.TESTC, D.TESTG, ap('dd8', None, 1.8), YEL, 7, .9); 'dd10' not in HAS or tg < T['dd9'][0] or None
def cut(c, A, tg):
    b = A[3] - 80; sc = (A[3] - A[1] - 190) / 1712.; 
    for k, (nm, v, w, col) in enumerate((('lazy', 1712, 'one thousand', '#e0503c'), ('our model', 455, 'our model', '#8fe0a0'))): x = lerp(A[0] + 140, A[2] - 140, k); g = ap('dd10', w, .8); h = v * sc * g; h > 1 and PR.R(c, x - 75, b - h, 150, h, 8, col, 6); chalk(c, num(v), x, b - h - 16, 66, g); chalk(c, nm, x, b + 54, 46, 1)
WORST = ((1.5, 1, 1, 1), [[('ee2', None, h, GREY) for h in ('day', 'real', 'guess', 'miss')]] + [[('ee2', 'number one', a, CH), ('ee2', 'the truth', b, YEL), ('ee2', 'we guessed', g, CYAN), ('ee2', 'the truth', m, RED)] if k == 0 else [('ee2', None, a, GREY), ('ee2', None, b, GREY), ('ee2', None, g, GREY), ('ee2', None, m, GREY)] for k, (a, b, g, m) in enumerate([[l.split()[0]] + [num(float(v)) for v in l.split()[1:]] for l in D.OUT['worst'][1:4]])], [])
def strip(mode, i, w):
    def pic(c, A, tg):
        nc = 12; nr = 7; u = (A[2] - A[0] - 20) / nc; v = (A[3] - A[1] - 40) / nr; r = np.random.default_rng(5); H_ = set(r.permutation(nc * nr)[:17].tolist()) if mode else set(range(nc * nr - 12, nc * nr)); a = ap(i, w); hl = min(H_ - {0}) if mode else None
        for k in range(nc * nr): h = k in H_ and a > .3; PR.R(c, A[0] + 10 + (k % nc) * u, A[1] + 20 + (k // nc) * v, u - 6, v - 8, 6, '#f2a03a' if h else '#9ad1d4', 3); h and text(c, '?', A[0] + 7 + (k % nc + .5) * u, A[1] + 16 + (k // nc + .68) * v, 40, INK)
    return pic
def futpic(c, A, tg):
    P = P_(A, (0, 92), (0, 9000)); axes(c, P, 1, 'October to December 2012', 'rides'); ticks(c, P, (), (3000, 6000)); X = np.arange(92.); i = 'ff5' if TALL else 'ff7'; curve(c, P, lambda u: np.interp(u, X, D.FC), 0, 91, YEL, 1, 5); curve(c, P, lambda u: np.interp(u, X, D.FG), 0, 91, CYAN, ap(i, None, 1.6), 5); chalk(c, 'real', P.X(8), P.Y(8500), 44, 1, YEL); chalk(c, 'our guess', P.X(70), P.Y(8200), 44, ap(i), CYAN)
def dryrain(c, A, tg):
    b = A[3] - 80; sc = (A[3] - A[1] - 270) / 7600.; T_ = D.N['tom']
    for k, (nm, v, i, w, col) in enumerate((('dry', T_['dry'], 'gg4', None, '#f4d35e'), ('rain', T_['rain'], 'gg5', None, '#5aa9e6'))): x = lerp(A[0] + 140, A[2] - 140, k); g = ap(i, w, .8); h = v * sc * g; wicon(c, 2 * k, x, A[1] + 55, .6); h > 1 and PR.R(c, x - 70, b - h, 140, h, 8, col, 6); chalk(c, num(v), x, b - h - 14, 56, g); chalk(c, nm, x, b + 54, 46, 1)
def cliff(c, A, tg):
    P = P_(A, (18, 64), (-17000, 10000), 110); axes(c, P, 1, 'degrees', 'rides'); ticks(c, P, (30, 45, 60), ()); chalk(c, '0', P.b[0] - 12, P.Y(0) + 12, 40, 1, CH, 'r'); line(c, P.b[0], P.Y(0), P.b[2], P.Y(0), 3, GREY); c.new_path(); c.rectangle(P.X(18), P.b[1], P.X(32.5) - P.X(18), P.b[3] - P.b[1]); fill(c, GRN, .15 * ap('gg10')); chalk(c, 'seen', P.X(25), P.Y(-9000), 46, ap('gg10', 'hottest'), GRN); chalk(c, 'never seen', P.X(48), P.Y(6800), 44, ap('gg10', 'no idea'), RED)
    curve(c, P, lambda u: np.interp(u, D.HOT[:, 0], D.HOT[:, 1]), 20, 60, CYAN, ap('gg7', None, 2.4), 9); cue('gg9', 'minus') > 0 and (ring(c, P.X(60), P.Y(D.HOT[-1, 1])), chalk(c, '-15,569', P.X(58), P.Y(D.HOT[-1, 1]) + 14, 54, 1, RED, 'r'))
@fullpic
def exam(c, A, tg):
    A = FULLA
    for k, (q, w, t, ans, col) in enumerate((('hh1', 'hh2', '800 degrees in the file', 'REPAIR IT', '#ff8a7a'), ('hh3', 'hh4', 'almost empty, big storm', 'KEEP IT', '#8fe0a0'), ('hh5', 'hh6', 'the miss is zero', 'LEAK', '#ff8a7a'), ('hh7', 'hh8', 'great at home, bad at the exam', 'OVERFITTING', '#f4d35e'), ('hh9', 'hh10', 'hundreds of clues, mostly junk', 'LASSO', '#f2a03a'), ('hh11', 'hh12', 'two twins, keep both', 'ELASTIC NET', '#9ad1d4'))): y = A[1] + 45 + k * 85; chalk(c, t, A[0] + 20, y + 14, 48, ap(q), CH, 'l', maxw=640); PR.plate(c, A[2] - 190, y, ans, cue(w) - .15, 42, col)
STORY = ((1, 1), [[('kk1', a, '%d. %s' % (k + 1, b), col), ('kk1', e, '%d. %s' % (k + 5, f), col)] for k, (a, b, e, f, col) in enumerate((('ask', 'ask for a number', 'add clues', 'add clues, one by one', YEL), ('repair', 'repair the data', 'control', 'control them with a fee', CYAN), ('hide', 'hide an envelope', 'open the', 'open it once', ORG), ('beat', 'beat the lazy one', 'study', 'study your mistakes', GRN)))], [])
# ------------------------------------------------------------------ code: the source and the output both come from the real run
SRC = {k: s.strip('\n') for k, _, s in steps.STEPS}
def code(i, key, w_out, hl=(), src=None, out=None):
    """hl = (a piece of the code line, from cue word, until cue word)"""
    s = src or SRC[key]; rows = s.split('\n'); row = lambda q: next(n for n, l in enumerate(rows) if q in l)
    @fullpic
    def pic(c, A, tg):
        B = BOARD; o = out if out is not None else D.OUT[key]; n = len(rows) + len(o) + 1.2; z = min(34, (B[3] - B[1] - 80) / n / 1.32)
        code_panel(c, B[0] + 12, B[1] + 8, B[2] - B[0] - 24, B[3] - B[1] - 18, s, T[i][0], T[i][0] + .5, tg, size=z, out_lines=o, t_out=at(i, w_out) if w_out else None, hl=[(row(q), at(i, a), at(i, b) if b else T[i][1] + .3) for q, a, b in hl])
    return pic
g, N = (lambda *a: a), None
PAGES = [
 ('x1', N, N, []),
 ('i1', day22, N, [('i1', 'a real day', 'a real day', YEL), ('i1', 'a real city', 'a real city', YEL), ('i1', 'build', 'today: build the machine', GRN), ('i1', 'why it', 'and see why it failed', RED)]), ('i2', road, N, []),
 ('i4', N, N, [('i5', 'the data', 'data: free', GRN), ('i5', 'full code', 'full code: free', GRN), ('i5', 'the link', 'link: in the description', YEL), ('i5', 'press pause', 'press pause any time', CH)]),
 ('q1', machine, N, [('q1', 'a number', 'answer = a number', YEL), ('q1', 'regression problem', 'REGRESSION', YEL), ('q3', 'old days', 'learn from old days', CH), ('q4', 'those are', 'clues in', CYAN), ('q5', 'the answer', 'number out', YEL), ('q8', 'features', 'clues = features', GREY), ('q8', 'target', 'answer = target', GREY)]),
 ('s1', N, N, [('s1', 'three', 'YOU NEED 3 THINGS', GREY), ('s2', 'one.', '1. Python', YEL), ('s2', 'two.', '2. day.csv  (the link is below)', CYAN), ('s2', 'three.', '3. pandas and scikit-learn', GRN), ('s4', 'tables', 'pandas = tables', CH), ('s4', 'models', 'scikit-learn = models', CH)]),
 ('s5', code('s5', None, None, [('pip', 'one command', 'then make'), ('bike_project', 'then make', None)], src='# 1. in the terminal, once:\npython -m pip install pandas scikit-learn\n\n# 2. your folder:\n#      my_project\n#         day.csv\n#         bike_project.py\n\n# 3. run it:\npython bike_project.py', out=[]), N, []),
 ('a1', N, N, [('a1', 'bike system', 'bikes in Washington', YEL), ('a1', 'two full', '2011 and 2012', CYAN), ('a1', 'shared', 'free for everybody', GRN)]),
 ('a2', code('a2', 'load', 'then we ask', [('read_csv', 'we read', 'then we ask'), ('shape', 'then we ask', None)]), N, []), ('a3', table, N, []),
 ('b1', stretch, N, [('b2', 'forty seven steps', '-8 to 39 = 47 steps', CH), ('b2', 'multiply', 'x 47, then - 8', YEL), ('b3', "that's about", '0.34 x 47 = 16', CH), ('b3', 'take away', '16 - 8 = 8', GRN), ('b4', 'possible', 'possible? yes', CYAN), ('b6', 'eighty', '80 degrees? no!', RED)]),
 ('b7', code('b7', 'units', 'now the first', [('["temp"]     =', 'in python', 'and we do'), ('["feels"]', 'feels like', 'the humidity'), ('["humidity"]', 'the humidity', 'and the wind'), ('["wind"]', 'and the wind', 'now the')]), N, []),
 ('c1', minmax, N, [('c1', 'a sensor', 'a sensor breaks', CH), ('c1', 'somebody', 'somebody types it wrong', CH), ('c3', 'smallest', 'look at the smallest', RED), ('c3', 'biggest', 'and the biggest', CYAN)]), ('c4', code('c4', 'look', 'the smallest', [('agg', None, None)], src=SRC['look'].split('\n')[0], out=D.OUT['look'][:3]), N, []),
 ('c5', N, N, [('c5', 'zero percent', 'humidity: 0 %', RED), ('c6', N, '= no water in the air', CH), ('d2', 'raining', 'but it was raining', BLUE), ('d4', N, 'BROKEN', RED)]),
 ('e1', gap, N, [('e1', 'close together', 'should be close', CH), ('e1', 'biggest gap', 'find the biggest gap', YEL)]),
 ('e1b', code('e1b', 'look', 'then we ask', [('gap = ', 'we take', 'then we ask'), ('idxmax', 'then we ask', None)], src='\n'.join(SRC['look'].split('\n')[2:]), out=D.OUT['look'][3:]), N, []), ('e2', gap, N, [('e2', 'twenty six', 'temperature: 26', YEL), ('e2', 'zero', 'feels like: 0', RED), ('e4', 'mistake', 'a mistake', RED)]),
 ('e6', neigh, N, [('e6', 'repair', 'repair, not delete', YEL), ('e6', 'neighbours', 'ask the neighbours', CYAN), ('e7', 'halfway', 'go halfway', GRN)]), ('e10', code('e10', 'fix', 'fills every', [('== 0', 'we mark', 'then interp'), ('gap > 15', 'as missing', 'then interp'), ('interpolate', 'then interp', None)]), N, []),
 ('f1', bars22, N, [('f1', 'twenty two', '22 rides', RED), ('f3', 'look at the date', '29 October 2012', CH), ('f3', 'hurricane', 'a hurricane!', BLUE), ('f7', 'so you repair', 'broken: repair it', ORG), ('f7', 'so you keep', 'strange but true: keep it', GRN)]),
 ('g1', days_, N, [('g1', 'every day', 'every dot = a day', YEL), ('g4', N, 'summer up, winter down', CH), ('g6', N, 'year 2 is higher', CYAN), ('g7', 'strong', 'the year = a clue', GRN)]),
 ('g8', look2, N, [('g8', 'further right', 'right = warmer', CH), ('g8', 'higher up', 'up = more rides', CH), ('g9', 'warmer', 'warm days: more rides', GRN), ('g11', N, 'hot days: it stops', RED)]),
 ('g13', weather('g13', ('a clear', 'a misty', 'a rainy')), N, [('g13', 'a clear', 'clear: 4,900', YEL), ('g13', 'a misty', 'mist: 4,000', CH), ('g13', 'a rainy', 'rain: 1,800', BLUE)]), ('g15', N, N, [('g15', 'the temperature', 'temperature matters', YEL), ('g15', 'the year', 'the year matters', CYAN), ('g15', 'the rain', 'the rain matters', BLUE), ('g15', 'different', 'surprised? ask why', GRN)]),
 ('j1', N, N, [('j1', 'an exam', 'exam tomorrow', YEL), ('j1', 'the answers', '+ all the answers tonight', RED), ('j2', N, '= 100 %', GRN), ('j4', N, 'but did you learn?', CH)]), ('j5', sealed, N, [('j5', 'one hundred', '147 days: hidden', RED), ('j6', N, '584 days: to learn', GRN), ('j6', 'only once', 'open it ONCE', YEL), ('j6', 'very end', 'at the very end', CH)]),
 ('j9', code('j9', 'split', 'test size', [('test_size', 'test size', 'and random'), ('random_state', 'and random', None)]), N, []),
 ('k1', folds, N, [('k2', 'five piles', '584 days, 5 piles', YEL), ('k3', 'learn from', 'learn from 4', CYAN), ('k3', 'test yourself', 'test on 1', ORG), ('k3', 'then swap', 'swap, 5 times', CH), ('k3', 'average', 'take the average', GRN), ('k4', 'cross', 'CROSS VALIDATION', YEL)]),
 ('k5', ruler, N, [('k6', N, '5,000: miss 1,000', RED), ('k8', N, '3,000: miss 1,000', RED), ('k9', 'average', 'average of all misses', YEL), ('k9', 'smaller', 'smaller = better', GRN), ('k10', 'absolute', 'mean absolute error', GREY)]),
 ('l1', lazy, N, [('l1', 'never', 'never looks', CH), ('l1', 'always', 'always says 4,600', RED)]), ('l3', code('l3', 'exam', 'and the lazy', [('KFold(5', 'k fold', 'cross val'), ('cross_val_score(model', 'cross val', 'and the lazy'), ('lazy:', 'and the lazy', None)]), N, []), ('l4', score(0, 'l4', 'this is'), N, []),
 ('m1', first, N, [('m2', 'the start', 'start: guess at 0 degrees', RED), ('m2', 'the step', 'step: for 1 more degree', ORG), ('m3', N, 'guess = start + steps', YEL)]), ('m4', three, N, [('m4', 'rounded', '3 real days, rounded', GREY), ('m4', 'at ten', '10 degrees: 3,800', YEL), ('m4', 'at twenty', '20 degrees: 4,400', YEL), ('m4', 'at thirty', '30 degrees: 5,900', YEL)]),
 ('m5', trying(0), trytab(0), []), ('m10', trying(1), trytab(1), []), ('m13', loop, N, [('m13', 'the same job', 'all 584 days', YEL), ('m13', 'finds', 'the best two numbers', GRN)]),
 ('m14', found, N, [('m14', 'start at', 'start: 2,400', RED), ('m14', 'one hundred', 'step: 140 a degree', ORG), ('m15', 'two thousand eight', '2,400 + 2,800', CH), ('m15', 'five thousand', '= 5,200 at 20 degrees', GRN), ('m16', 'one degree', '+1 degree: +140 rides', YEL)]),
 ('m17', code('m17', 'simple', 'and it prints', [('LinearRegression()', 'we make', 'then we tell'), ('fit', 'then we tell', 'and it prints'), ('coef_', 'and it prints', 'then we run'), ('exam', 'then we run', None)]), N, []), ('m18', fivemarks, N, [('m18', 'the best', 'best pile: 1,151', GRN), ('m18', 'the worst', 'worst pile: 1,302', RED), ('m20', 'average', 'average: 1,241', YEL)]),
 ('n1', score(1, 'n1', 'down to'), N, []),
 ('o1', twodays, N, [('o1', 'both at', 'same temperature', CH), ('o4', 'the year', 'a second clue: the year', YEL), ('o4', 'zero for', '2011 = 0', CH), ('o4', 'one for', '2012 = 1', CH), ('o5', 'price tag', 'each clue has a price tag', GRN)]), ('o6', N, tagtable(), []), ('o7', N, BILL1, []), ('o10', N, BILL2, []),
 ('o13', N, N, [('o13', 'five thousand', '1 clue: 5,200', ORG), ('o13', 'so this', '2 clues: 6,200', GRN), ('o13', 'so this', 'the truth: 7,900', YEL), ('o14', 'multiple linear', 'MULTIPLE REGRESSION', CYAN), ('o14', 'price tag', 'every clue has a price tag', CH)]),
 ('o15', wind, N, [('o16', N, 'more wind?', CH), ('o16', 'fewer', 'fewer rides', RED), ('o17', 'a minus', 'minus = fewer rides', YEL)]), ('o18', code('o18', 'multi', 'with two', [('two =', 'in python', 'with two'), ('"two clues:"', 'with two', 'with four'), ('"four clues:"', 'with four', None)]), N, []), ('o19', score(2, 'o19'), N, []),
 ('o20', N, N, [('o20', 'not a proof', 'a tag is not a proof', RED), ('o20', 'move together', 'things move together', YEL), ('o20', 'people did', 'people rent bikes', GRN)]),
 ('r1', codes, N, [('r3', N, '3 and 1?', CH), ('r4', 'three times sun', 'rain = 3 x sun?', RED), ('r5', 'the jump', '1 to 2 = 2 to 3?', RED)]), ('r6', weather('r6', (N, 'to mist', 'to rain')), N, [('r6', 'eight hundred', 'clear to mist: - 800', ORG), ('r6', 'two thousand', 'mist to rain: - 2,200', RED), ('r6', "aren't", 'not the same jump!', YEL)]),
 ('r7', switches, N, [('r7', 'on is', 'on = 1,  off = 0', YEL), ('r8', 'one, zero', 'mist: 1 0', CH), ('r10', 'zero, one', 'rain: 0 1', BLUE), ('r11', 'both', 'clear: 0 0', GRN), ('r11', 'normal day', 'clear = the normal day', GRN), ('r12', 'one hot', 'ONE HOT ENCODING', GREY)]),
 ('r13', code('r13', 'switch', None, [('"mist"]', 'we ask', 'true becomes'), ('train, test', 'then we cut', 'same shuffle'), ('same cut', 'same shuffle', None)], out=[]), N, []), ('r14', code('r14', 'switch', 'six hundred', [('clues = four', 'eleven', 'and the miss'), ('eleven clues', 'and the miss', None)]), N, []),
 ('r15', tagbars, N, [('r15', 'rain takes', 'rain: - 1,700', RED), ('r16', N, 'holiday: - 550', RED), ('r17', 'how much', 'tags say: how much', YEL), ('r17', 'why', 'not: why', CH)]), ('r18', score(3, 'r18'), N, []),
 ('t1', zero, N, [('t4', "don't celebrate", 'perfect? look closer', YEL), ('t5', 'casual', 'clue: casual', CH), ('t5', 'registered', 'clue: registered', CH)]), ('t6', N, SUM, []),
 ('t10', N, N, [('t10', 'two pieces', 'the answer, in 2 pieces', RED), ('t10', 'to add', 'it only learned to add', CH)]), ('t12', clock, N, [('t12', 'today.', 'rides today: ?', YEL), ('t12', 'visitors', 'visitors today: ?', RED), ('t13', N, 'nobody knows yet!', CH)]),
 ('t14', N, N, [('t14', 'data leakage', 'DATA LEAKAGE', RED), ('t15', 'will i know', 'will I know it in time?', YEL), ('t16', 'the season', 'season, holiday: yes', GRN), ('t17', 'forecast', 'weather: yes, a forecast', GRN), ('t18', N, 'visitors: NO', RED)]), ('t19', code('t19', 'leak', 'the exam', [('perfect?', 'the exam', 'and casual'), ('days["cnt"]', 'and casual', None)]), N, []),
 ('u1', noend, N, [('u3', 'climbs forever', 'a line never stops', RED), ('u5', 'bend', 'we need a bend', YEL), ('u5', 'lifts', 'one force UP', GRN), ('u5', 'pulls', 'one force DOWN', RED)]), ('u6', forces, N, [('u6', 'by themselves', 'pull: degrees x degrees', RED), ('u6', 'ten times', '10 x 10 = 100', CH), ('u6', 'twenty times', '20 x 20 = 400', CH), ('u6', 'thirty times', '30 x 30 = 900', CH)]),
 ('u8', N, liftpull(), []), ('u12', hill, N, [('u12', 'a top', 'the hill has a top', YEL), ('u12', 'between', 'at 23.5 degrees', RED), ('u13', 'polynomial', 'POLYNOMIAL REGRESSION', GRN), ('u13', 'a clue times', 'clue x itself = new clue', CH)]), ('u14', code('u14', 'bend', 'and now', [('"temp2"] =', 'temp times', 'and now'), ('bent = ', 'with twelve', 'we miss'), ('exam', 'we miss', None)]), N, []), ('u15', score(4, 'u15', 'to five'), N, []),
 ('v1', combos, N, [('v3', N, 'everything!', RED)]), ('v4', slopes, N, [('v4', 'in winter', '+1 degree in winter', CYAN), ('v4', 'two hundred', '= + 216 rides', CYAN), ('v4', 'in summer', '+1 degree in summer', ORG), ('v4', 'about two.', '= + 2 rides', ORG), ('v7', 'interaction', 'INTERACTION', YEL), ('v7', 'multiply', 'clue x clue', CH)]),
 ('v8', grid('v8', 'that makes'), N, [('v8', 'twelve', '12 clues', CH), ('v8', 'multiply', 'mixed in every way', YEL), ('v8', 'that makes', '= 454 clues', RED)]), ('v9', twobars, N, [('v12', 'three hundred', 'days it studied: 315', GRN), ('v12', 'seven hundred', 'new days: 780', RED), ('v13', 'memorised', 'it memorised', YEL)]),
 ('v14', N, N, [('v14', 'overfitting', 'OVERFITTING', RED), ('v14', 'private', 'an excuse for every day', YEL), ('v14', 'it was windy', 'windy + misty + holiday + spring', CH), ('v14', 'gossip', 'gossip, not a pattern', RED)]), ('v15', giants, N, [('v15', 'open', 'inside the model', GREY), ('v15', 'two biggest', 'the 2 biggest tags', YEL), ('v16', N, 'two giants!', RED), ('v17', 'pulls down', 'one pulls down', CH), ('v17', 'pulls up', 'one pulls up', CH), ('v17', 'falls', 'push it: it falls', YEL)]),
 ('v18', code('v18', 'wide', 'and here', [('PolynomialFeatures(3', 'polynomial', 'and here'), ('practice miss', 'practice,', 'exam,'), ('on the exam', 'exam,', None)]), N, []), ('v19', score(5, 'v19'), N, []),
 ('xx1', lighter, N, [('xx1', 'ridge', 'RIDGE', CYAN), ('xx1', 'now it wants', 'miss + fee', YEL), ('xx1', 'and a small fee', 'fee = number x itself', CH), ('xx4', 'giants', 'giants shrink', RED), ('xx4', 'nobody', 'nobody is thrown out', GRN)]),
 ('xx5', scaler, N, [('xx5', 'fair', 'first: be fair', YEL), ('xx6', 'fifteen', 'normal: 15.5 degrees', CH), ('xx6', 'one step', '1 step = 8.5', YEL), ('xx7', 'plus one', '24 degrees = +1', GRN), ('xx7', 'minus one', '7 degrees = -1', RED), ('xx8', 'standard', 'STANDARD SCALER', CYAN)]),
 ('xx9', valley, N, [('xx9', 'test it', "don't guess, test", YEL), ('xx10', 'no fee', 'no fee: 780', RED), ('xx10', 'one hundred,', 'fee 100: 515', GRN), ('xx10', 'too strong', 'too strong: squashed', ORG)]), ('xx12', code('xx12', 'ridge', 'and every', [('for fee', 'five fees', 'and every'), ('exam', 'and every', None)]), N, []), ('xx13', score(6, 'xx13'), N, []),
 ('y1', grid('y1', N), N, [('y1', 'four hundred', '454 clues', CYAN), ('y1', 'the year', 'year x wind ???', RED), ('y3', 'throw', 'throw it out!', YEL), ('y3', 'throw', 'LASSO', ORG)]), ('y4', N, CENTS, []), ('y10', N, N, [('y10', 'for ridge', 'Ridge: tiny = almost free', CYAN), ('y10', 'for lasso', 'Lasso: earn your place', ORG)]),
 ('y11', code('y11', 'lasso', 'the best fee', [('Lasso(alpha=fee', 'we change', 'the best'), ('alpha=20', 'the best', None)]), N, []), ('y12', grid('y11', N, ('y13', N)), N, [('y13', N, 'kept: 84', GRN), ('y14', 'three hundred', 'thrown out: 370', RED), ('y15', 'useful', 'useful beats more', YEL)]), ('y16', score(7, 'y16'), N, []),
 ('aa1', twinface, N, [('aa1', 'twins', 'TWINS', YEL), ('aa3', 'one hundred and twenty', 'group 1: 120 days', CH), ('aa3', 'then we', 'group 2: 120 other days', CH)]),
 ('aa4', twinpic(0, (('aa4', 'the temperature'), ('aa6', 'the temperature'))), N, [('aa4', 'plain', 'PLAIN REGRESSION', YEL), ('aa5', N, 'warm days are bad?!', RED), ('aa7', 'opposite', 'the opposite story', RED)]), ('aa8', twinpic(1, (('aa8', 'the temperature'), ('aa10', 'feels like'))), N, [('aa8', 'lasso', 'LASSO', ORG), ('aa11', N, 'it fires any twin', RED), ('aa12', 'unlucky', 'not useless: unlucky', YEL)]),
 ('bb1', N, N, [('bb1', 'both fees', 'both fees at once', YEL), ('bb1', 'lasso fee', 'Lasso fee: no junk', ORG), ('bb1', 'ridge fee', 'Ridge fee: twins share', CYAN)]), ('bb3', N, SHARE, []), ('bb5', twinpic(2, (('bb5', 'the twins'), ('bb5', 'in the second'))), N, [('bb5', 'elastic', 'ELASTIC NET', CYAN), ('bb5', 'both twins', 'both keep their job', GRN)]), ('bb6', code('bb6', 'twins', 'three models', [('def tags', None, 'three models'), ('for last', 'three models', 'two groups'), ('print(tags', 'two groups', None)]), N, []), ('bb7', code('bb7', 'net', 'elastic net', [('l1_ratio', 'the mix', None)]), N, []),
 ('cc1', board_all, N, []), ('cc5', duel, N, [('cc5', 'one minute', 'easy to explain', GRN), ('cc6', 'nobody', 'hard to explain', RED), ('cc6', 'which one', 'which one do YOU use?', YEL), ('cc8', 'comments', 'tell us below', CYAN)]),
 ('dd1', opening, N, [('dd3', 'pick', 'practice picked the model', CH), ('dd3', 'lucky', '= maybe a little lucky', ORG), ('dd4', 'one hundred', '147 new days', YEL)]), ('dd5', code('dd5', 'final', 'four hundred', [('predict', 'we guess', 'and the average'), ('final exam', 'and the average', None)]), N, []),
 ('dd6', N, N, [('dd6', 'practice', 'practice: 496', CH), ('dd6', 'four hundred', 'final: 455', GRN), ('dd7', 'close', 'close together', YEL), ('dd7', 'it learned', 'it learned!', GRN)]), ('dd8', realguess, N, [('dd8', 'further right', 'right = real', CH), ('dd8', 'higher up', 'up = our guess', CH), ('dd8', 'exactly', 'on the line = perfect', GRN)]),
 ('dd10', cut, N, [('dd10', 'three quarters', '3/4 of the miss is gone', GRN), ('dd11', 'r squared', 'R squared', YEL), ('dd11', 'one is', '1 = perfect', CH), ('dd11', 'zero means', '0 = lazy', CH), ('dd11', 'we got', 'ours = 0.89', GRN)]), ('dd12', score(8, 'dd12'), N, []), ('dd13', N, N, [('dd13', 'four thousand', 'a normal day: 4,500 rides', CH), ('dd13', 'one ride', 'wrong by 1 in 10', GRN)]),
 ('ee1', N, WORST, []), ('ee4', bars22, N, [('ee5', 'thirteen', '13 degrees', CH), ('ee5', 'windy', 'windy, raining', CH), ('ee5', 'work day', 'a work day', CH), ('ee6', 'no clue', 'no clue "hurricane"', RED), ('ee7', 'a rule', 'storm? ask a person', GRN)]), ('ee8', N, N, [('ee8', 'holiday', 'a public holiday', YEL), ('ee8', 'twenty one', 'only 21 in the file', RED), ('ee9', N, 'few examples, weak guess', CH), ('ee10', 'here you can trust', 'say where you can trust it', GRN)]),
 ('ff1', strip(1, 'ff2', 'hidden days'), N, [('ff2', 'luck', 'hidden by luck', ORG), ('ff2', 'already seen', 'neighbours already seen', RED), ('ff3', 'easy', 'too easy', YEL)]), ('ff4', strip(0, 'ff4', 'the last'), N, [('ff4', 'learn from', 'learn from the past', CYAN), ('ff4', 'and guess', 'guess the future', ORG)]),
 ('ff5', code('ff5', 'future', 'seven hundred', [('past, future', 'by date', 'the model'), ('fit', 'the model', 'then it'), ('predict', 'then it', None)]), N, []), ('ff6', futpic, N, [('ff6', N, 'random days: 455', CH), ('ff7', 'future', 'the future: 767', RED), ('ff7', 'promise', 'promise this number', YEL), ('ff8', 'one thousand', 'lazy: 1,755', GREY), ('ff9', 'test on', 'future job? future test', GRN)]),
 ('gg1', N, N, [('gg1', 'exams', 'the exams are over', CH), ('gg1', 'all seven', 'learn from all 731 days', GRN)]), ('gg2', code('gg2', 'use', 'expect', [('joblib.dump', 'then we save', 'and now'), ('day = ', 'twenty two', 'and the machine'), ('expect', 'and the machine', None)]), N, []), ('gg4', dryrain, N, [('gg4', 'with rain', 'same day, but rain', BLUE), ('gg5', 'four thousand', '7,581 becomes 4,393', YEL), ('gg6', 'decision', 'a better decision', GRN)]),
 ('gg7', cliff, N, [('gg7', 'sixty', '60 degrees?', RED), ('gg9', 'minus', '-15,569 rides!', RED), ('gg10', 'only ask', 'ask about days it knows', GRN), ('gg11', 'milk', 'models get old', YEL), ('gg11', 'trains', 'train again', GRN)]),
 ('hh1', exam, N, []), ('kk1', N, STORY, []), ('kk2', N, N, [('kk2', 'house', 'house prices', YEL), ('kk2', 'electricity', 'electricity', CYAN), ('kk2', 'ice cream', 'ice cream', ORG), ('kk2', 'anything', 'anything you can count', GRN)]),
 ('kk3', N, N, [('kk3', 'homework', 'HOMEWORK', YEL), ('kk3', 'the bend model', 'start: the bend, 12 clues', CH), ('kk3', 'switches', '+ month and weekday switches', CYAN), ('kk3', 'five hundred', 'beat 571!', RED), ('kk5', 'practice exam', 'practice exam only', GRN)]),
 ('z1', N, N, [])]
if TALL:                                                                                                   # shorts show the result, the lesson shows the code
    _new = {'l3': (lazy, N, [('l3', 'real days', 'tested on real days', CH), ('l3', 'one thousand', 'average miss: 1,553', RED)]), 'y11': (grid('y1', N), N, [('y11', 'lasso', 'LASSO', ORG), ('y11', 'four hundred', 'miss: 496', GRN)]),
            'ff5': (futpic, N, [('ff5', 'everything', 'learn: before October', CYAN), ('ff5', 'october, november', 'guess: the last 3 months', ORG), ('ff5', 'seven hundred', 'miss: 767', RED)])}
    PAGES = [(p[0],) + _new[p[0]] if p[0] in _new else p for p in PAGES]
# ------------------------------------------------------------------ opening pictures of the shorts
def op6(c, A, tg): P = P_(A, (-6, 64), (0, 12500)); axes(c, P, 1, 'degrees Celsius', 'rides'); ticks(c, P, (0, 20, 40, 60), (4000, 8000, 12000)); dots_(c, P, D.TT, D.TC, 1, YEL, 5, .6); curve(c, P, D.LINE, -6, 62, CYAN, clamp(cue('x1') / 1.6), 9); cue('x1', 'sixty') > 0 and tg < T['x3'][0] and ring(c, P.X(60), P.Y(D.LINE(60)), RED)
def op3(c, A, tg): twodays(c, A, tg)
def op4(c, A, tg):
    y = (A[1] + A[3]) / 2 - 10; wicon(c, 2, A[0] + 150, y, 1.25); chalk(c, '=', A[0] + 320, y + 28, 110, ap('x1', None, .3), CH)
    for k in range(3): u = cue('x1', 'three times') - k * .3; q = M.spring(u, 2, 6) if u > 0 else 0; q > .05 and wicon(c, 0, A[0] + 450 + k * 170, y, q)
    tg > T['x2'][0] and chalk(c, '?', (A[0] + A[2]) / 2, A[3] - 5, 120 + 8 * math.sin(tg * 5), 1, RED)
def op8(c, A, tg):
    b = A[3] - 70; sc = (A[3] - A[1] - 190) / 800.
    for k, (nm, v, w, col) in enumerate((('the test', 455, 'passed', '#8fe0a0'), ('the future', 767, 'the future', '#e0503c'))): x = lerp(A[0] + 250, A[2] - 250, k); g = ap('x1', w, .7); h = v * sc * g; h > 1 and PR.R(c, x - 95, b - h, 190, h, 8, col, 6); chalk(c, num(v), x, b - h - 16, 66, g); chalk(c, nm, x, b + 50, 46, 1)
JOBN = [('x3', 'how many', 'guess the rides of a day', YEL)]
OPEN = {1: [('x1', bars22, N, [('x2', 'broken', 'broken?', RED), ('x2', 'or is it', 'or true?', GRN), ('x3', 'the weather', 'real days: weather + rides', CYAN)])], 2: [('x1', lazy, N, [('x2', 'lazy', 'the LAZY guesser', RED)] + JOBN)], 3: [('x1', op3, N, [])],
 4: [('x1', op4, N, JOBN)], 5: [('x1', zero, N, JOBN + [('x3', 'old days', 'learn from old days', CYAN)])], 6: [('x1', op6, N, [('x3', 'further', 'right = warmer', CH), ('x3', 'higher', 'up = more rides', CH), ('x3', 'and then they', 'they climb, then stop', RED)])],
 7: [('x1', grid('x1', 'four hundred'), N, JOBN + [('x3', 'twelve', '12 clues, mixed', CH), ('x3', 'in every', '= 454 clues', RED)])], 8: [('x1', op8, N, JOBN + [('x3', 'picked by luck', 'hidden days: by luck', ORG), ('x3', 'four hundred', 'miss: 455', GRN)])]}
TAKE = {1: 'broken: repair.  true: keep', 2: 'beat him, or learn nothing', 3: 'a guess is a bill', 4: 'words become switches', 5: 'will I know it in time?', 6: 'a clue x itself makes a bend', 7: 'useful beats more', 8: 'future job? future test'}
NAMES = {1: 'OUTLIERS', 2: 'THE BASELINE', 3: 'MULTIPLE REGRESSION', 4: 'ONE HOT ENCODING', 5: 'DATA LEAKAGE', 6: 'POLYNOMIAL REGRESSION', 7: 'LASSO', 8: 'TIME SPLIT'}
# ------------------------------------------------------------------ layout: rows become handwriting with a place on the board
class Book:
    """pages used in this video, with every note placed. items: (cue time, text, x, y, size, colour, align, line id)"""
    def __init__(s, order, n=None):
        idx = {}; allp = [p for p in PAGES if p[0] not in ('x1', 'z1')]
        if n: allp = OPEN[n] + allp + [('z1', None, None, [('z1', None, NAMES[n], YEL), ('z1', None, TAKE[n], CH)])]
        import script; full = [r[0] for r in script.lines()]; seq = (['x1', 'x2', 'x3'] if n else []) + full + ['z1', 'z2', 'z3', 'z4']; pos = {i: k for k, i in enumerate(seq)}; s.P = []
        for k, (i, pic, tab, notes) in enumerate(allp):
            e = pos[allp[k + 1][0]] if k + 1 < len(allp) else 999; mine = [j for j in order if pos[i] <= pos[j] < e]
            if mine: s.P.append((T[mine[0]][0] - .15 if s.P else 0, pic, *s.place(pic, tab, notes), i, (80, 290, 1000, 648) if TALL and tab else PICA))
        s.P.sort(key=lambda p: p[0])
    def place(s, pic, tab, notes):
        items, lines_ = [], []; A = (WORDA if not (TALL and tab) else (90, 662, 990, 1094)) if pic else FULLA; ok = lambda q: q[0] in HAS and (not q[1] or q[1].lower() in SH.TTS[q[0]].lower() or MISSING.append(tuple(q[:2]))); notes = [q for q in notes if ok(q)]
        rows = list(tab[1]) + list(tab[2]) if tab else []; nt = len(tab[1]) if tab else 0; n = len(rows) + len(notes)
        if not n: return items, lines_
        two = TALL and not tab and len(notes) > 4; m = (n + 1) // 2 if two else n
        rh = min((A[3] - A[1]) / max(m, 3 if pic else 4), 170 if not pic else 100); y0 = A[1] + ((A[3] - A[1]) - rh * m) / 2
        for r, row in enumerate(rows):
            y = y0 + rh * r; ws = tab[0] if r < nt else (1,) * len(row); x = A[0]
            for w, cell in zip(ws, row):
                cw = (A[2] - A[0]) * w / sum(ws)
                if cell and cell[0] in HAS: items.append((at(cell[0], cell[1]) + (0 if cell[1] else .1), cell[2], x + cw / 2, y + rh * .72, min(60, rh * .66), cell[3], cw - 14, cell[0]))
                x += cw
            if r < nt: t0 = min([at(q[0], q[1]) for q in row if q and q[0] in HAS] + [1e9]); lines_.append((t0, A[0], y + rh - 2, A[2]))
        for k, (i, w, txt, col) in enumerate(notes):
            r = len(rows) + (k // 2 if two else k); cw = (A[2] - A[0]) / (2 if two else 1); x = A[0] + cw * ((k % 2 if two else 0) + .5); items.append((at(i, w) + (0 if w else .1), txt, x, y0 + rh * r + rh * .68, min(64 if pic else (110 if n < 3 else 84), rh * .68), col, cw - (40 if two else 16), i))
        return items, lines_
    def draw(s, c, tg):
        p = [q for q in s.P if tg >= q[0]] or s.P[:1]; _, pic, items, lns, _, area = p[-1]; B = BOARD; c.save(); c.rectangle(B[0], B[1], B[2] - B[0], B[3] - B[1]); c.clip()
        if pic: pic(c, area, tg)
        for t0, x0, y, x1 in lns: a = appear(tg, t0, .5); a > 0 and line(c, x0, y, lerp(x0, x1, a), y, 2, GREY, .6)
        for t, txt, x, y, z, col, mw, _ in items:
            if tg > t: chalk(c, txt, x, y, z, appear(tg, t, .3), col, maxw=mw)
        c.restore()
