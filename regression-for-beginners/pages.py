"""
pages.py - the chalkboard, one page per idea. The same pages serve the wide lesson and the tall shorts.
Each page = a PICTURE (left in the lesson, top in a short) + WORDS (right / below). Words are rows; a row appears on its cue word.
row = (line id, cue word or None, text, colour)     table = column widths + rows of such cells
"""
import numpy as np, engine as E
from engine import *
from toolkit import *
from tools import axes, curve, pts, gaps, ticks, bell, bars, GRN, GREY, ORG
import tools, motion as M, props as PR, data as D
TALL = H > W
BOARD = (62, 272, 1018, 1108) if TALL else (132, 122, 1268, 678)
FULLA = (90, 296, 990, 1088) if TALL else (155, 140, 1245, 664)
PICA = (80, 290, 1000, 745) if TALL else (145, 138, 700, 668)
WORDA = (90, 765, 990, 1092) if TALL else (722, 142, 1252, 664)
SH = T = None; HAS = set()
def bind(show): global SH, T; SH, T = show, show.T; HAS.update(T); tools.bind(show)
def at(i, w=None): return SH.at(i, w) if w else T[i][0]
def ap(i, w=None, d=.45):
    """0..1 from the cue on; a line that is not in this video counts as already said"""
    return appear(E.TNOW, at(i, w) + (0 if w else .1), d) if i in HAS else 1.0
def cue(i, w=None): return E.TNOW - at(i, w) if i in HAS else 9.0
def P_(A, xr, yr, l=85, t=50, r=20, b=85): return Plot(A[0] + l, A[1] + t, A[2] - r, A[3] - b, xr, yr)
def ring(c, x, y, col=RED, r=16): c.new_path(); c.arc(x, y, r + 4 * math.sin(E.TNOW * 7), 0, 7); fs(c, col, 4)
# ------------------------------------------------------------------ 1 rent
X3, Y3 = np.array([1, 2, 3.]), np.array([200, 400, 500.]); B0 = D.B1 * 100; W0 = D.W1 * 100
def rp(A, top=760): return P_(A, (0, 4.5), (0, top))
def raxes(c, P, a=1, ys=(200, 400, 600)):
    axes(c, P, a, 'rooms', 'rent in dollars'); ticks(c, P, (1, 2, 3, 4), (), a); [chalk(c, '%d' % v, P.b[0] - 10, P.Y(v) + 10, 32, a, CH, 'r') for v in ys]
def houses(c, A, tg):
    for k, w in enumerate(('one room', 'two rooms', 'three rooms')):
        a = ap('a1', w); x = lerp(A[0] + 100, A[2] - 100, k / 2); base = A[3] - 120; h = 62
        if a > .05:
            for q in range(k + 1): PR.R(c, x - 62, base - (q + 1) * h, 124, h - 4, 5, '#f3dcae', 5); PR.R(c, x - 16, base - (q + 1) * h + 14, 32, 30, 4, '#8fc4ef', 4)
            y = base - (k + 1) * h; PR.PG(c, [(x - 82, y), (x, y - 62), (x + 82, y)], '#b5452f', 5); chalk(c, '$%d' % Y3[k], x, base + 56, 56, a, YEL)
    if tg > at('a2'): q = ap('a2'); chalk(c, '4 rooms?', (A[0] + A[2]) / 2, A[1] + 50, 64, q, RED)
def line3(c, A, tg):
    P = rp(A); raxes(c, P, ap('a3')); k = M.inout(clamp(cue('a5', 'so draw') / 2.2)); f = lambda u: B0 + W0 * u
    curve(c, P, f, 0, 4.4, CYAN, k); pts(c, P, X3, Y3, YEL, 15, 1, at('a3', 'further'))
    q = ap('a5', 'read the'); y4 = float(f(4))
    if q > 0: [line(c, P.X(4), P.Y(v), P.X(4), P.Y(min(v + 28, y4 * q)), 5, ORG) for v in range(0, int(y4 * q), 50)]
    if ap('a6') > 0 and tg > at('a6'): ring(c, P.X(4), P.Y(y4)); chalk(c, '$%.0f' % y4, P.X(4) - 70, P.Y(y4) - 8, 46, ap('a6'), ORG, 'r')
def steps(c, A, tg):
    P = rp(A); raxes(c, P); s, w = B0, W0; a = ap('a8', 'the first'); line(c, P.X(0), P.Y(s), P.X(0) + 0.1, P.Y(s), 2, CH)
    if a > 0: ring(c, P.X(0), P.Y(s), RED, 15); chalk(c, 'start', P.X(0) + 14, P.Y(s) - 78, 44, a, RED, 'l')
    curve(c, P, lambda u: s + w * u, 0, 4.2, CYAN, ap('a8', 'the first', 1.4), 5, .8); go = 4 if tg > at('a12', 'then four') else (1 if tg > at('a9') else 0)
    for q in range(go):
        k = ap('a12', 'then four', .5 + q * .5) if q else ap('a9', None, .8)
        line(c, P.X(q), P.Y(s + w * q), P.X(q + k), P.Y(s + w * q), 8, ORG); k > .95 and line(c, P.X(q + 1), P.Y(s + w * q), P.X(q + 1), P.Y(s + w * (q + 1)), 8, ORG)
    if go == 1: chalk(c, 'one step up', P.X(1) + 20, P.Y(s + w / 2) + 14, 40, ap('a9', 'how much'), ORG, 'l')
    if tg > at('a12', 'six hundred'): ring(c, P.X(4), P.Y(s + 4 * w), GRN); chalk(c, '$667', P.X(4) - 34, P.Y(s + 4 * w) + 4, 48, 1, GRN, 'r')
def which(c, A, tg):
    P = rp(A); raxes(c, P); u = cue('x4' if 'x4' in HAS else 'b1'); s = 160 + 130 * math.sin(u * 1.3); w = 110 + 70 * math.sin(u * 1.9 + 1); u > 0 and curve(c, P, lambda v: s + w * v, 0, 4.4, CYAN); pts(c, P, X3, Y3, YEL, 15, 1, at('x3', 'one room') if 'x3' in HAS else None)
TRY = [(100, 100), (100, 150), (B0, W0)]
def trying(n, start):
    def pic(c, A, tg):
        P = rp(A, 620); raxes(c, P); k = M.inout(clamp(cue(*start) / 1.0)) if n else 1; p = TRY[max(0, n - 1)]; q = TRY[n]; s, w = lerp(p[0], q[0], k), lerp(p[1], q[1], k); f = lambda v: s + w * v; curve(c, P, f, 0, 4.4, CYAN, 1 if n else ap('b2', 'first', 1.2))
        for j in range(3): g = ap(*(('b%d' % (3 + j),) if n == 0 else ('b9',) if n == 1 else ('b13',))); abs(Y3[j] - f(X3[j])) > 1 and g > 0 and (line(c, P.X(X3[j]), P.Y(Y3[j]), P.X(X3[j]), lerp(P.Y(Y3[j]), P.Y(f(X3[j])), g), 16, RED), k >= 1 and chalk(c, '%.0f' % abs(Y3[j] - f(X3[j])), P.X(X3[j]) + 24, P.Y((Y3[j] + f(X3[j])) / 2) + (34 if f(X3[j]) < Y3[j] else -16), 36, g, RED, 'l'))
        pts(c, P, X3, Y3, YEL, 11)
    return pic
def trytab(n, gi, mi, tot):
    s, w = TRY[n]; g = s + w * X3; m = np.abs(Y3 - g); hd = ('b2', 'first') if n == 0 else (('b8', 'one hundred') if n == 1 else ('b12', 'one hundred')); k0 = ('b2', 'compare') if n == 0 else hd
    rows = [[hd + ('rooms', GREY), hd + ('real', GREY), hd + ('guess', GREY), hd + ('miss', GREY)]]
    for j in range(3): rows.append([k0 + ('%d' % X3[j], CH), k0 + ('%d' % Y3[j], YEL), gi[j] + ('%.0f' % g[j], CYAN), mi[j] + ('%.0f' % m[j], GRN if m[j] < 1 else RED)])
    return ((1, 1, 1, 1), rows, [([hd + ('before: %d' % (200, 200, 100)[n], GREY)] if n else []) + [tot + ('%s: %.0f' % ('now' if n else 'total miss', m.sum()), RED if n == 0 else ORG if n == 1 else GRN)]])
def squares(c, A, tg):
    cx = (A[0] + A[2]) / 2; by = A[3] - 80; u = (A[3] - A[1] - 150) / 10
    for x, n, w, col in ((A[0] + 110, 2, 'a miss of two', GRN), (A[2] - 60 - 10 * u / 2, 10, 'a miss of ten', RED)):
        a = ap('b14', w)
        if a > .02: s = n * u * a; PR.R(c, x - s / 2, by - s, s, s, 3, '#57b36a' if n == 2 else '#d9534a', 5); chalk(c, 'miss %d' % n, x, by + 46, 44, a, col)
def loop(c, A, tg):
    cx, cy = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2 + 20; R = min(A[2] - A[0], A[3] - A[1]) * .37; wx = 2.1 if TALL else .84
    for k, (s, w, col) in enumerate((('GUESS', 'guess.', '#f4d35e'), ('MEASURE THE MISS', 'measure', '#ff8a7a'), ('CHANGE A LITTLE', 'change', '#9ad1d4'))):
        a = -math.pi / 2 + k * 2 * math.pi / 3; b = a + 2 * math.pi / 3
        if ap('b16', w) > .5: c.new_path(); c.arc(cx, cy, R, a + .35, b - .35); c.set_source_rgb(*CH); c.set_line_width(7); c.stroke(); x, y = cx + R * math.cos(b - .35), cy + R * math.sin(b - .35); PR.C(c, x, y, 12, '#ffffff', 3)
        PR.plate(c, cx + R * wx * math.cos(a), cy + R * math.sin(a), s, cue('b16', w), 40 if TALL else 30, col)
# ------------------------------------------------------------------ 2 grade
def lazy(c, A, tg):
    P = rp(A); raxes(c, P); m = float(Y3.mean()); us = ap('c4', 'our line'); f = lambda u: B0 + W0 * u; curve(c, P, lambda u: u * 0 + m, 0, 4.3, RED, ap('c2', 'whatever', 1), 7, 1 - .6 * us); curve(c, P, f, 0, 4.3, CYAN, us)
    gaps(c, P, X3, Y3, (lambda u: m), ap('c4') * (us < .5), RED, 10); gaps(c, P, X3, Y3, f, us, GRN, 12); pts(c, P, X3, Y3, YEL, 15)
WO, BO = D.np.polyfit([1, 2, 3, 3], [200, 400, 500, 2000], 1)
def palace(c, A, tg):
    P = rp(A, 2300); raxes(c, P, 1, (500, 1000, 1500, 2000)); k = M.inout(clamp(cue('c8') / 1.0)); w, b = lerp(W0, WO, k), lerp(B0, BO, k); curve(c, P, lambda u: b + w * u, 0, 4.3, CYAN); pts(c, P, X3, Y3, YEL, 14); u = cue('c7', 'three rooms')
    if u > 0: PR.pop(c, u, P.X(3), P.Y(2000), PR.i_crown, .62)
# ------------------------------------------------------------------ 3 price tags
def two_flats(c, A, tg):
    far = 'd2' in HAS and tg > at('d2', 'one flat'); L = 'd1' if 'd1' in HAS else 'x1'; base = A[3] - 90
    for k, (w, pr, d) in enumerate((('one costs', '$700', '8 km'), ('one thousand', '$1000', '2 km'))):
        x = lerp(A[0] + 135, A[2] - 135, k); a = ap(L, w)
        for q in range(4): PR.R(c, x - 70 + (q % 2) * 71, base - 64 - (q // 2) * 64, 67, 60, 4, '#f3dcae', 5); PR.R(c, x - 50 + (q % 2) * 71, base - 48 - (q // 2) * 64, 26, 28, 3, '#8fc4ef', 3)
        PR.PG(c, [(x - 92, base - 128), (x, base - 192), (x + 92, base - 128)], '#b5452f', 5); chalk(c, pr, x, base - 215, 62, a, (RED, GRN)[k]); chalk(c, 'far away' if k == 0 else 'near the centre', x, base + 50, 42, ap('d2', 'far away' if k == 0 else 'one flat'), CH)
MENU = ((1.5, 1.2, 1.2, 1.2), [[('d4', 'restaurant', 'item', GREY), ('d4', 'has a price', 'price', GREY), ('d4', 'how many', 'how many', GREY), ('d4', 'how many', 'amount', GREY)], [('d4', 'restaurant', 'pizza', CH), ('d4', 'has a price', '$10', YEL), ('d4', 'how many', 'x 2', CYAN), ('d4', 'and then', '$20', CH)],
  [('d4', 'restaurant', 'drink', CH), ('d4', 'has a price', '$2', YEL), ('d4', 'how many', 'x 3', CYAN), ('d4', 'and then', '$6', CH)], [None, None, ('d4', 'add it all', 'total', GREY), ('d4', 'add it all', '$26', GRN)]], [])
BILL = ((1.4, 1.3, 1.3, 1.3), [[('d5', None, 'clue', GREY), ('d5', None, 'price tag', GREY), ('d5', None, 'how many', GREY), ('d5', None, 'amount', GREY)],
  [('d5', 'starts', 'start', CH), ('d5', 'three hundred', '300', YEL), None, ('d8', None, '300', CH)],
  [('d5', 'every room', 'rooms', CH), ('d5', 'two hundred', '200', YEL), ('d8', 'four rooms', '4', CYAN), ('d9', 'eight hundred', '800', CH)],
  [('d5', 'kilometre', 'km away', CH), ('d5', 'fifty', '-50', RED), ('d8', 'eight', '8', CYAN), ('d10', 'four hundred', '-400', RED)],
  [None, None, ('d11', None, 'rent =', GREY), ('d11', 'seven', '$700', GRN)]], [[('d7', 'a minus', 'minus = more km, less rent', CYAN)]])
BILL2 = ((1.4, 1.3, 1.3, 1.3), [[('d12', None, 'clue', GREY), ('d12', None, 'price tag', GREY), ('d12', None, 'how many', GREY), ('d12', None, 'amount', GREY)], [('d12', None, 'start', CH), ('d12', None, '300', YEL), None, ('d12', None, '300', CH)],
  [('d12', None, 'rooms', CH), ('d12', None, '200', YEL), ('d12', None, '4', CYAN), ('d12', None, '800', CH)], [('d12', None, 'km away', CH), ('d12', None, '-50', RED), ('d12', 'two kilo', '2', CYAN), ('d13', None, '-100', RED)],
  [None, None, ('d13', None, 'rent =', GREY), ('d13', 'one thousand', '$1000', GRN)]], [])
def same(c, A, tg):
    base = A[3] - 130
    for j, n in enumerate((2, 3)):
        a = ap('d15', 'one more') if j else 1.; x = lerp(A[0] + 140, A[2] - 140, j)
        if a > .5: [PR.R(c, x - 70, base - 62 * (k + 1), 140, 58, 5, '#f3dcae', 5) for k in range(n)]; PR.PG(c, [(x - 90, base - 62 * n), (x, base - 62 * n - 60), (x + 90, base - 62 * n)], '#b5452f', 5)
        chalk(c, '%d rooms' % n, x, base + 46, 42, a); chalk(c, '3 km away', x, base + 92, 38, a, GREY)
    chalk(c, '+ $200', (A[0] + A[2]) / 2, A[1] + 60, 70, ap('d15', 'two hundred'), GRN)
# ------------------------------------------------------------------ 4 coffee
CX, CY = D.cx, D.cy; hill = lambda u: 1 + 4 * u - u * u
def cp(A, top=6): return P_(A, (0, 4.5), (0, top))
def caxes(c, P, a=1, ys=(1, 2, 3, 4, 5)): axes(c, P, a, 'cups of coffee', 'focus'); ticks(c, P, (0, 1, 2, 3, 4), ys, a)
def coffee(c, A, tg):
    P = cp(A); caxes(c, P)
    if 'x3' in HAS and tg < T['g1'][0] - .15: [cue('x1', w) > 0 and ring(c, P.X(u), P.Y(v), YEL, 15) for w, u, v in (('no coffee', 0, 1), ('two cups', 2, 5), ('four cups', 4, 1))]; return
    for j, w in enumerate(('no coffee', 'one cup', 'two cups', 'three cups', 'four cups')): q = M.spring(cue('g1', w), 2.2, 7) if cue('g1', w) > 0 else 0; q > .05 and (c.new_path(), c.arc(P.X(CX[j]), P.Y(CY[j]), 15 * min(q, 1.3), 0, 7), fs(c, YEL, 3))
    if cue('g2') > 0: curve(c, P, hill, 0, 4, GREY, ap('g2', None, 1.4), 4, .6)
    curve(c, P, lambda u: u * 0 + 3., 0, 4.3, RED, ap('g4', None, 1.0), 8)
def forces(c, A, tg):
    P = P_(A, (0, 4.5), (0, 17)); axes(c, P, 1, 'cups of coffee', 'strength'); ticks(c, P, (0, 1, 2, 3, 4), (4, 8, 12, 16)); curve(c, P, lambda u: 4 * u, 0, 4, GRN, ap('g6', 'every cup', 1.5), 8); curve(c, P, lambda u: u * u, 0, 4, RED, clamp(cue('g6', 'one times') / max(1, at('g6', 'four times') - at('g6', 'one times') + 1)), 8)
    for j, w in ((1, 'one times'), (2, 'two times'), (3, 'three times'), (4, 'four times')): ap('g6', w) > .3 and (c.new_path(), c.arc(P.X(j), P.Y(j * j), 11, 0, 7), fs(c, RED, 3))
def sumtab():
    L = ['g9', 'g9', 'g10', 'g11', 'g12']; g = [[('g8', 'your focus', 'cups', GREY), ('g8', 'starts at', 'start', GREY), ('g8', 'we add', '+ lift', GRN), ('g8', 'take away', '- pull', RED), ('g9', 'four!', '= focus', YEL)]]
    for n, i, w1, w2, w3, w4 in ((1, 'g9', 'one,', 'plus', 'minus', 'four!'), (2, 'g10', 'one,', 'plus', 'minus', 'five!'), (3, 'g11', 'one,', 'plus', 'minus', 'four!'), (4, 'g12', 'one,', 'plus', 'minus', 'back')): g.append([(i, None, '%d' % n, CH), (i, w1, '1', CH), (i, w2, '+ %d' % (4 * n), GRN), (i, w3, '- %d' % (n * n), RED), (i, w4, '%d' % hill(n), YEL)])
    return ((1, 1, 1, 1, 1.1), g, [])
def bend(c, A, tg):
    P = cp(A); caxes(c, P); k = clamp(cue('g13') / max(1, at('g13', "that's how") - at('g13'))); curve(c, P, hill, 0, 4.12, GRN, k, 9); pts(c, P, CX, CY, YEL, 15); u = 4.12 * k
    if 0 < k < 1: chalk(c, 'lift wins' if u < 2 else 'pull wins', P.X(2), P.Y(1.2), 56, 1, GRN if u < 2 else RED)
# ------------------------------------------------------------------ 5 memorising
wild, calm = D.PM[9], D.PM[2]
def people(c, A, tg, ten=True):
    P = cp(A, 7); caxes(c, P, 1, (0, 1, 2, 3, 4, 5)); i3 = cue('i3') if 'i3' in HAS else 9; curve(c, P, calm, 0, 4.3, GRN, ap('i4', None, 1.2), 8); curve(c, P, wild, D.px[0], D.px[-1], CYAN, clamp(cue('i2', "here's your") / 2.0) if 'i2' in HAS else 1, 6, .5 if cue('i4') > 0 else 1); pts(c, P, D.px, D.py, YEL, 14, 1, at('i2', 'here are ten'))
def cliff(c, A, tg):
    P = P_(A, (0, 4.5), (-11.5, 7)); axes(c, P, 1, 'cups of coffee', 'focus'); ticks(c, P, (1, 2, 3), (-10, -5, 0, 5)); c.rectangle(P.b[0], P.Y(5), P.b[2] - P.b[0], P.Y(0) - P.Y(5)); fill(c, GRN, .14 * ap('i6', 'the scale' if 'the scale' in SH.TTS['i6'] else 'how focused'))
    line(c, P.X(4), P.b[1], P.X(4), P.b[3], 4, YEL, .6 * ap('i6', 'four cups')); curve(c, P, calm, 0, 4, GRN, 1, 7); curve(c, P, wild, D.px[0], D.px[-1], CYAN, 1, 6); curve(c, P, wild, D.px[-1], 4., RED, clamp(cue('i7', 'and mine') / .9), 9); pts(c, P, D.px, D.py, YEL, 11)
    ap('i7') > .2 and cue('i7') > 0 and ring(c, P.X(4), P.Y(float(calm(4.))), GRN, 13); cue('i7', 'minus') > 0 and ring(c, P.X(4), P.Y(float(wild(4.))), RED, 15)
def students(c, A, tg):
    for k, (nm, w, b, col) in enumerate((('understands', 'the first', '#57b36a', GRN), ('memorises', 'the second', '#4f7fb5', RED))):
        x = lerp(A[0] + 140, A[2] - 140, k); a = ap('i10', w); bad = k and cue('i10', 'but then') > 0
        if a > .3: PR.R(c, x - 105, A[3] - 150, 210, 30, 6, '#a56a3e', 5); c.save(); c.rectangle(x - 160, A[1], 320, A[3] - 150 - A[1]); c.clip(); person(c, x, A[3] - 20, 1.05 if not TALL else .95, skin=('#8d5a3b', '#d8a074')[k], shirt=b, hair=('#2a1d16', '#5a3320')[k], style=('curly', 'short')[k], mood='worried' if bad else 'happy'); c.restore()
        chalk(c, nm, x, A[3] - 62, 44, a, col); s = ('old exam: good', 'old exam: 100%')[k]; n = ('new exam: good', 'new exam: fails')[k]; chalk(c, n if cue('i10', 'but then') > 0 else s, x, A[3] - 14, 38, ap('i10', "on last"), col if cue('i10', 'but then') > 0 else CH, maxw=270)
def newpeople(c, A, tg):
    P = cp(A, 7); caxes(c, P, 1, (0, 1, 2, 3, 4, 5)); curve(c, P, calm, 0, 4.3, GRN, 1, 8); curve(c, P, wild, D.px[0], 4., CYAN, 1, 6); pts(c, P, D.px, D.py, YEL, 10, .45); pts(c, P, D.qx, D.qy, (1, 1, 1), 11, 1, at('i13', 'here are'), True)
# ------------------------------------------------------------------ 6 ridge
def both(c, A, tg):
    P = cp(A, 7); caxes(c, P, 1, (0, 1, 2, 3, 4, 5)); s = 'x3' in HAS and tg < T['j1'][0]
    if s and tg < T['x3'][0]: curve(c, P, wild, D.px[0], 4., RED, clamp((cue('x1') - .2) / 2.5), 8); pts(c, P, D.px, D.py, YEL, 13); return
    curve(c, P, calm, 0, 4.3, GRN, ap('x3', 'the simple', 1.4) if s else 1, 8); curve(c, P, wild, D.px[0], 4., CYAN, ap('x3', 'the bendy', 3) if s else 1, 6); pts(c, P, D.px, D.py, YEL, 13, 1, at('x3', 'here are') if s else None)
PW = D.PW9[1:]
def insides(c, A, tg):
    if tg < at('j2') - .1: P = cp(A, 7); caxes(c, P, 1, (0, 1, 2, 3, 4, 5)); curve(c, P, calm, 0, 4.3, GRN, 1, 8); curve(c, P, wild, D.px[0], 4., CYAN, 1, 6); pts(c, P, D.px, D.py, YEL, 13); return
    mid = (A[1] + A[3]) / 2; x0 = A[0] + 30; st = (A[2] - A[0] - 60) / 9; a = ap('j3')
    chalk(c, 'simple curve', (A[0] + A[2]) / 2, A[1] + 36, 42, ap('j2'), GRN); line(c, x0, A[1] + 120, A[2] - 20, A[1] + 120, 4, CH, ap('j2'))
    for k, v in enumerate((D.PW2[1], D.PW2[2])): h = v * 6; c.rectangle(x0 + k * st + 8, A[1] + 120 - max(h, 0), st * .7, abs(h)); fs(c, GRN if v > 0 else RED, 3, ap('j2'))
    y = mid + (A[3] - mid) * .42; sc = (A[3] - A[1]) * .25 / 1500; chalk(c, 'bendy curve', (A[0] + A[2]) / 2, A[1] + 185, 42, a, CYAN); line(c, x0, y, A[2] - 20, y, 4, CH, a)
    if cue('j3') > 0:
        for k, v in enumerate(PW): g = M.spring(cue('j3') - k * .1, 2, 7) if cue('j3') > k * .1 else 0; h = v * sc * g; abs(h) > 1 and (c.rectangle(x0 + k * st + 8, y - max(h, 0), st * .7, abs(h)), fs(c, ORG if v > 0 else RED, 3))
FEE9 = float((PW ** 2).sum()); MISS2 = float(np.abs(D.py - calm(D.px)).mean())
FEES = ((1.5, 1.2, 1.4), [[None, ('l1', None, 'simple', GRN), ('l1', None, 'bendy', CYAN)], [('l1', 'only the', 'average miss', CH), ('l1', 'only the', '%.2f' % MISS2, CH), ('l1', 'only the', '0', CH)],
  [('l1', 'plus a fee', 'the whole fee', ORG), ('l3', 'about', '17', ORG), ('l5', None, format(int(FEE9), ','), RED)], [('l6', 'one hundredth', 'fee / 100', ORG), ('l6', 'divide', '%.2f' % .17, ORG), ('l6', 'divide', format(int(FEE9 / 100), ','), RED)],
  [('l6', 'add the', 'miss + fee', YEL), ('l7', None, '%.2f' % (MISS2 + .17), GRN), ('l7', 'mine pays', format(int(FEE9 / 100), ','), RED)]], [[('l2', 'take each', 'fee = number x itself', YEL)], [('l3', None, '4 x 4 + 1 x 1 = 17', GRN)]])
def winner(c, A, tg):
    for k, (nm, v0, v1) in enumerate((('simple', '%.2f' % MISS2, '%.2f' % (MISS2 + .17)), ('bendy', '0', format(int(FEE9 / 100), ',')))):
        x = lerp(A[0] + 135, A[2] - 135, k); fee = cue('l8', 'with the fee') > 0; win = (k == 0) == fee; chalk(c, nm, x, A[1] + 60, 52, 1, (GRN, CYAN)[k]); P = Plot(x - 105, A[1] + 90, x + 105, A[1] + 270, (0, 4.1), (-1, 7)); PR.R(c, x - 120, A[1] + 80, 240, 200, 10, '#24433a', 4); curve(c, P, (calm, wild)[k], .05, 3.94, (GRN, CYAN)[k], 1, 7); pts(c, P, D.px, D.py, YEL, 6)
        if cue('l8', 'before') > 0: chalk(c, v1 if fee else v0, x, A[1] + 340, 56, 1, GRN if win else RED); win and PR.plate(c, x, A[1] + 400, 'WINS', cue('l8', 'with the fee' if fee else 'because it'), 44, '#8fe0a0')
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge, ElasticNet
KN = [None] + [float(v) for v in 10. ** np.linspace(-5, 3, 25)]; KF = [wild] + [(lambda m: (lambda v: m.predict(np.atleast_1d(v)[:, None])))(make_pipeline(PolynomialFeatures(9, include_bias=False), StandardScaler(), Ridge(a)).fit(D.px[:, None], D.py)) for a in KN[1:]]; GG = np.linspace(D.px[0], 4.2, 160); KY = np.array([np.asarray(f(GG)) for f in KF])
def knob(c, A, tg):
    z = len(KN) - 1; mid = 17; k = M.keys(tg, [(at('l9'), 0), (at('l9', 'turn it up a'), 0), (at('l9', 'turn it up a') + 2.2, mid), (at('l9', 'turn it up much'), mid), (at('l9', 'turn it up much') + 2.6, z), (at('l10'), z), (at('l10') + 1.0, mid)]); i = int(k); q = k - i; Y = KY[i] * (1 - q) + KY[min(i + 1, z)] * q
    B = (A[0], A[1], A[2], A[3]); P = P_(B, (0, 4.5), (-1.5, 7)); caxes(c, P, 1, (0, 1, 2, 3, 4, 5)); col = mix(mix(RED, GRN, clamp(k / 10)), ORG, clamp((k - 19) / 5)); curve(c, P, lambda u: np.interp(u, GG, Y), GG[0], 4.2, col, 1, 9); pts(c, P, D.px, D.py, YEL, 12)
    x, y = P.X(1.15), P.Y(.35); r = 52; PR.C(c, x, y, r, '#d9dee6', 6); a = lerp(-2.3, 2.3, k / z); line(c, x, y, x + math.sin(a) * r * .8, y - math.cos(a) * r * .8, 9, RED)
# ------------------------------------------------------------------ 7 lasso
COLS = [GRN] * 3 + [RED] * 7
def clues(c, A, tg):
    nc = 2 if TALL else 2; x3 = 'm1'
    for k, nm in enumerate(D.NAMES): t = at(x3, 'rooms') + k * .35 if k < 3 else at(x3, 'the other') + (k - 3) * .5; x = lerp(A[0] + 150, A[2] - 150, k % 2); y = A[1] + 58 + (k // 2) * (A[3] - A[1] - 40) / 5; PR.plate(c, x, y, nm, tg - t, 40, '#8fe0a0' if k < 3 else '#d9d4c4')
def tagbars(which, line_id):
    def pic(c, A, tg):
        v = D.M10[which].coef_; n = 10; rh = (A[3] - A[1] - 20) / n; x0 = A[0] + (280 if TALL else 220); sc = (A[2] - x0 - 110) / 3.6
        for k in range(n):
            y = A[1] + 10 + rh * k; g = M.spring(cue(line_id) - k * .09, 2, 7) if cue(line_id) > k * .09 else 0; w = abs(v[k]) * sc * g; chalk(c, D.NAMES[k], x0 - 16, y + rh * .7, min(36, rh * .75), 1, COLS[k], 'r', maxw=x0 - A[0] - 10)
            if w > 1: c.rectangle(x0, y + rh * .15, w, rh * .68); fs(c, COLS[k], 3)
            chalk(c, '0' if abs(v[k]) < 1e-9 else '%.2f' % v[k], x0 + w + 14, y + rh * .72, min(34, rh * .75), min(1, g), GRN if abs(v[k]) < 1e-9 else CH, 'l')
        line(c, x0, A[1], x0, A[3], 4, CH)
    return pic
CENTS = ((1.7, 1.2, 1.2), [[('o2', None, 'shoe size: 0.1', GREY), ('o3', None, 'RIDGE', CYAN), ('o7', None, 'LASSO', ORG)], [('o2', 'it saves', 'it saves', CH), ('o3', None, '2 cents', GRN), ('o7', None, '2 cents', GRN)],
  [('o3', None, 'it costs', CH), ('o4', "that's only", '1 cent', YEL), ('o7', 'ten cents', '10 cents', RED)], [('o5', 'do you', 'keep it?', CH), ('o6', None, 'YES', RED), ('o8', 'the shoe', 'NO: zero', GRN)]],
  [[('o4', None, 'Ridge fee: 0.1 x 0.1 = 0.01', CYAN)], [('o7', 'lasso', 'Lasso fee: just 0.1', ORG)]])
FEENOTE = ((1, 1.3), [[('x3', 'ridge', 'RIDGE', CYAN), ('x3', 'the number times', 'number x itself', CYAN)], [('x3', 'lasso', 'LASSO', ORG), ('x3', 'just the', 'just the number', ORG)]], [])
# ------------------------------------------------------------------ 8 elastic net
def twins_(c, A, tg):
    mx = (A[0] + A[2]) / 2; y = A[3] - 110; sc = 46
    if cue('r3', 'or one') > 0 and tg < T['r3'][1] + .2: v = (2., 0.)
    else: v = (1., 1.)
    if cue('r3') < 0: v = (.8, .8)
    for k, (nm, col) in enumerate((('square metres', '#4f7fb5'), ('square feet', '#3f8f6a'))): bell(c, lerp(A[0] + 150, A[2] - 150, k), y, v[k], '', ap('r1', nm), sc, col, A[3] + 900); chalk(c, nm, lerp(A[0] + 150, A[2] - 150, k), A[3] - 50, 42, ap('r1', nm), (CYAN, GRN)[k]); cue('r3', 'they could') > 0 and chalk(c, '%g' % v[k], lerp(A[0] + 150, A[2] - 150, k), A[3] - 2, 50, 1, YEL)
TWIN = ((1.1, 1.3, 1.3), [[('r4', None, 'fee', GREY), ('r4', None, 'share: 1 and 1', CH), ('r4', None, 'one takes 2', CH)], [('r4', None, 'RIDGE', CYAN), ('r4', 'one times', '1 + 1 = 2', GRN), ('r4', 'two times', '2 x 2 = 4', RED)], [('r5', 'now lasso', 'LASSO', ORG), ('r6', 'one plus', '1 + 1 = 2', CH), ('r6', 'if one takes', '2', CH)]],
  [[('r5', None, 'Ridge: sharing is cheaper', CYAN)], [('r7', None, "Lasso: doesn't care, drops one", ORG)]])
def result(c, A, tg):
    k = ap('s2', 'with elastic', .8)
    for j, col in ((0, '#4f7fb5'), (1, '#3f8f6a')): v = lerp(D.EL[j], D.EE[j], k); x = lerp(A[0] + 150, A[2] - 150, j); bell(c, x, A[3] - 120, float(v), '', 1, 52, col, A[3] + 900); chalk(c, '%.2f' % v if v > .005 else '0', x, A[3] - 40, 64, ap('s2', 'with lasso'), YEL)
    chalk(c, 'ELASTIC NET' if k > .5 else 'LASSO', (A[0] + A[2]) / 2, A[1] + 45, 56, ap('s2', 'with lasso'), CYAN if k > .5 else ORG)
# ------------------------------------------------------------------ 9 the knob, 10 exam, 11 story
def folds(c, A, tg):
    n = 5; cw = (A[2] - A[0] - 20) / n; rh = (A[3] - A[1] - 30) / n; s = at('t3'); r_ = int(clamp((tg - s) / max(1, at('t3', 'then take') - s)) * 4.99) if tg > s else 0
    for r in range(n):
        for k in range(n):
            if (r == 0 and ap('t2', 'five piles') > 0) or (tg > s and r <= r_): hi = k == r and (r or cue('t2', 'check yourself') > 0); PR.R(c, A[0] + 10 + k * cw, A[1] + 15 + r * rh, cw - 10, rh - 12, 8, '#f2a03a' if hi else '#9ad1d4', 4); (hi or cue('t2', 'learn from') > 0) and chalk(c, 'check' if hi else 'learn', A[0] + 5 + (k + .5) * cw, A[1] + 15 + r * rh + rh * .54, 30, 1, INK)
def valley(c, A, tg):
    P = P_(A, (-2.2, .5), (1.2, 3.3), 60); axes(c, P, 1, 'knob setting', 'average miss'); X = np.log10(D.CVA); k = clamp(cue('t4', 'too low') / max(1, at('t4', 'the best') - at('t4', 'too low'))); [chalk(c, '%g' % v, P.X(x), P.b[3] + 34, 28) for v, x in zip(D.CVA, X)]; curve(c, P, lambda u: np.interp(u, X, D.CVE), X[0], X[-1], CYAN, k, 8); pts(c, P, X, D.CVE, YEL, 12, k); ap('t4', 'the best') > .3 and ring(c, P.X(X[3]), P.Y(D.CVE[3]), GRN, 18)
def exam(c, A, tg):
    A = FULLA
    for k, (q, w, t, ans, col) in enumerate((('u1', 'u2', 'one clue, straight', 'SIMPLE', '#f4d35e'), ('u3', 'u4', 'several clues', 'MULTIPLE', '#f4d35e'), ('u5', 'u6', 'dots make a hill', 'POLYNOMIAL', '#f4d35e'), ('u7', 'u8', 'numbers going wild', 'RIDGE', '#9ad1d4'), ('u9', 'u10', 'mostly junk', 'LASSO', '#9ad1d4'), ('u11', 'u12', 'junk and twins', 'ELASTIC NET', '#9ad1d4'))): y = A[1] + 45 + k * 85; chalk(c, t, A[0] + 40, y + 14, 52, ap(q), CH, 'l'); PR.plate(c, A[2] - 280, y, ans, cue(w) - .15, 44, col)
STORY = ((1.1, 2.4), [[('w1', a, b, col), ('w1', w, t, CH)] for a, b, col, w, t in (('simple', 'SIMPLE', YEL, 'one clue', 'one clue, one line'), ('multiple', 'MULTIPLE', YEL, 'gives every', 'a price tag for every clue'), ('polynomial', 'POLYNOMIAL', YEL, 'multiplies', 'clue x itself makes a bend'), ('ridge', 'RIDGE', CYAN, 'charges', 'fee for big numbers: calm'), ("lasso's", 'LASSO', ORG, 'throws', 'fee that throws out junk'), ('and elastic', 'ELASTIC NET', GRN, 'uses both', 'both fees together'))], [])
def home(c, A, tg): two = None; base = A[3] - 120; x = (A[0] + A[2]) / 2; [PR.R(c, x - 105 + q * 71, base - 70, 67, 66, 4, '#f3dcae', 5) for q in range(3)]; PR.PG(c, [(x - 130, base - 72), (x, base - 165), (x + 133, base - 72)], '#b5452f', 5); chalk(c, '$ ?', x, A[1] + 70, 100, ap('w3', "what's"), YEL); chalk(c, '3 rooms, 4 km away', x, base + 60, 48, ap('w3', 'three rooms'))
def family(c, A, tg):
    A = FULLA
    for k, (nm, w) in enumerate((('SIMPLE', 'simple'), ('MULTIPLE', 'multiple'), ('POLYNOMIAL', 'polynomial'), ('RIDGE', 'ridge'), ('LASSO', 'lasso'), ('ELASTIC NET', 'elastic'))): PR.plate(c, A[0] + 190 + (k % 3) * 355, A[1] + 130 + (k // 3) * 220, nm, cue('h5', w), 58, '#f4d35e' if k < 3 else '#9ad1d4')
    chalk(c, 'learn a pattern', 700, A[1] + 225, 46, ap('h5', 'learn a'), CH); chalk(c, 'keep it under control', 700, A[1] + 445, 46, ap('h5', 'keep that'), CH)
def press(c, A, tg): x, y = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2; PR.R(c, x - 190, y - 140, 380, 280, 30, '#3a4456', 7); d = 10 * (cue('h3', 'press') > 0 and cue('h3', 'press') < .5); PR.C(c, x, y + 10 + d, 84, '#e8503a', 7); chalk(c, 'GUESS', x, y + 26 + d, 50, 1); PR.plate(c, x, A[1] + 40, '$667', cue('h1', 'never'), 60)
# ------------------------------------------------------------------ code
f2 = lambda v: '[' + ' '.join('%.2f' % (q if abs(q) > 1e-9 else 0) for q in np.ravel(v)) + ']'
def code(i, src, out, w_out, hl=()):
    def pic(c, A, tg):
        B = BOARD; code_panel(c, B[0] + 12, B[1] + 8, B[2] - B[0] - 24, B[3] - B[1] - 18, src, T[i][0], T[i][0] + .4, tg, size=30, out_lines=out, t_out=at(i, w_out), hl=[(r, at(i, a), at(i, b) if b else T[i][1] + .3) for r, a, b in hl])
    return pic
_r4 = float(make_pipeline(PolynomialFeatures(9), StandardScaler(), Ridge(alpha=.1)).fit(D.px[:, None], D.py).predict([[4.]])[0])
C1 = code('b17', "from sklearn.linear_model import LinearRegression\n\nrooms = [[1], [2], [3]]\nrent  = [200, 400, 500]\n\nmodel = LinearRegression()\nmodel.fit(rooms, rent)          # go and learn\nprint(model.coef_, model.intercept_)   # step, start\nprint(model.predict([[4]]))            # four rooms", [f2([W0]) + ' %.2f' % B0, f2([B0 + 4 * W0])], 'it prints', [(2, 'here are the rooms', 'here are the rents'), (3, 'here are the rents', 'then we make'), (5, 'then we make', 'and tell'), (6, 'and tell', 'it prints'), (7, 'it prints', 'then we ask'), (8, 'then we ask', None)])
C2 = code('d16', "#        rooms, km\nflats = [[1, 2], [2, 6], [3, 2], [4, 8]]\nrent  = [400, 400, 800, 700]\n\nmodel = LinearRegression()\nmodel.fit(flats, rent)\nprint(model.coef_, model.intercept_)   # price tags, start\nprint(model.predict([[4, 8]]))", [f2(D.MM.coef_ * 100) + ' %.2f' % (D.MM.intercept_ * 100), f2(D.MM.predict([[4., 8.]]) * 100)], 'the machine prints', [(1, 'every flat', 'the machine'), (6, 'the machine', 'and for four'), (7, 'and for four', None)])
C3 = code('g15', "from sklearn.preprocessing import PolynomialFeatures\nfrom sklearn.pipeline import make_pipeline\n\ncups  = [[0], [1], [2], [3], [4]]\nfocus = [1, 4, 5, 4, 1]\n\nmodel = make_pipeline(PolynomialFeatures(2),   # adds cups x cups\n                      LinearRegression())\nmodel.fit(cups, focus)\nprint(model.predict([[3]]))", [f2([4.])], 'and for three', [(6, 'polynomial', 'after that'), (7, 'after that', 'and for three'), (9, 'and for three', None)])
C4 = code('l11', "from sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import Ridge\n\nmodel = make_pipeline(PolynomialFeatures(9),   # nine bends\n                      StandardScaler(),        # same scale\n                      Ridge(alpha=0.1))        # the fee\nmodel.fit(cups, focus)        # our ten people\nprint(model.predict([[4]]))", [f2([_r4])], 'but now', [(5, "it's called alpha", 'we kept'), (3, 'we kept', 'but now'), (7, 'but now', None)])
C5 = code('o13', "from sklearn.linear_model import Lasso\n\nmodel = Lasso(alpha=0.4)\nmodel.fit(clues, rent)        # ten clues, same scale\n\nprint((model.coef_ != 0).sum(), 'clues kept')", ['%d clues kept' % int((D.M10['lasso'].coef_ != 0).sum())], 'three.', [(2, 'we change', 'then we'), (5, 'then we', None)])
C6 = code('s3', "from sklearn.linear_model import ElasticNet\n\nmodel = ElasticNet(alpha=0.5,      # how big the fees are\n                   l1_ratio=0.5)   # 1 = Lasso, 0 = Ridge\nmodel.fit(twins, rent)\nprint(model.coef_)", [f2(D.EE)], 'half and half', [(2, 'alpha says', 'and l one'), (3, 'and l one', None)])
C7 = code('t8', "from sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import LassoCV\n\nmodel = make_pipeline(StandardScaler(),   # same scale\n                      LassoCV(cv=5))      # finds the best knob\nmodel.fit(clues, rent)", [], None, [(3, 'standard scaler', 'lasso'), (4, 'lasso', None)])
# ------------------------------------------------------------------ the order: (first line, picture, table, notes)
g, m = (lambda *a: a), (lambda i, w: (i, w))
PAGES = [
 ('x1', None, None, []),                                                                  # shorts only, replaced per short below
 ('h1', press, None, []), ('h4', press, None, [('h4', 'open the', 'open the box', YEL), ('h4', 'add', '1. add', CH), ('h4', 'multiply', '2. multiply', CH), ('h4', 'you can follow', "that's all", GRN)]), ('h5', family, None, []),
 ('a1', houses, None, [('a1', 'one room', '1 room: $200', CH), ('a1', 'two rooms', '2 rooms: $400', CH), ('a1', 'three rooms', '3 rooms: $500', CH), ('a2', None, '4 rooms: ?', RED)]),
 ('a3', line3, None, [('a3', 'further', 'right = more rooms', CH), ('a3', 'higher', 'up = more rent', CH), ('a5', 'straight line', 'one straight line', CYAN), ('a6', None, '4 rooms: about $%.0f' % (B0 + 4 * W0), ORG), ('a7', None, 'REGRESSION', YEL), ('a7', 'to guess', '= guess a number', YEL)]),
 ('a8', steps, None, [('a8', 'start', 'start: where it begins', RED), ('a9', None, 'step: for 1 more room', ORG), ('a10', None, 'guess = start + steps', YEL), ('a11', 'the start', 'start 67, step 150', CH), ('a12', None, '67 + 4 x 150', CH), ('a12', 'six hundred', '= $667', GRN), ('a13', 'weight', 'step = weight', GREY), ('a13', 'bias', 'start = bias', GREY)]),
 ('b1', which, None, [('b1', 'it tries', '1. try something', YEL), ('b1', 'checks', '2. check how wrong', RED)]),
 ('b2', trying(0, None), trytab(0, [g('b3', 'i guess'), g('b4', 'i guess'), g('b5', 'i guess')], [g('b3', 'perfect'), g('b4', 'i missed'), g('b5', 'i missed')], g('b7', None)), []),
 ('b8', trying(1, ('b8', 'one hundred')), trytab(1, [g('b9', 'two hundred'), g('b9', 'four hundred'), g('b9', 'five hundred')], [g('b9', 'by fifty'), g('b9', 'zero'), g('b9', 'and fifty')], g('b11', None)), []),
 ('b12', trying(2, ('b12', 'one hundred')), trytab(2, [g('b12', 'sixty')] * 3, [g('b13', 'seventeen'), g('b13', 'thirty'), g('b13', 'and seventeen')], g('b13', "that's")), []),
 ('b14', squares, None, [('b14', 'a miss of two', '2 x 2 = 4', GRN), ('b14', 'a miss of ten', '10 x 10 = 100', RED), ('b15', None, 'big mistakes hurt more', YEL)]),
 ('b16', loop, None, [('b16', 'guess.', '200', RED), ('b16', 'measure', '100', ORG), ('b16', 'keep what', '67', GRN), ('b16', 'the machine', 'again and again', CH)]), ('b17', C1, None, []),
 ('c1', lazy, None, [('c1', None, 'our miss: $67', GRN), ('c2', 'somebody lazy', 'lazy: always $367', RED), ('c4', None, 'lazy miss: $333', RED), ('c5', 'r squared', 'R squared', YEL), ('c5', 'one means', '1 = perfect', CH), ('c5', 'zero means', '0 = no better than lazy', CH), ('c5', 'our line', 'ours = %.2f' % D.R2, GRN)]),
 ('c7', palace, None, [('c7', 'three rooms', '3 rooms, $2000', RED), ('c8', None, 'the line jumps', CYAN), ('c9', 'outlier', 'OUTLIER', RED), ('c9', 'typing', 'typo? fix it', CH), ('c9', "if it's real", 'real? think first', CH)]),
 ('d1', two_flats, None, [('d1', None, '4 rooms and 4 rooms', CH), ('d1', 'one costs', '$700 and $1000?', RED), ('d3', 'the rooms', 'clue 1: rooms', YEL), ('d3', 'and the distance', 'clue 2: distance', YEL), ('d3', 'price tag', 'each gets a price tag', GRN)]),
 ('d4', None, MENU, []), ('d5', None, BILL, []), ('d12', None, BILL2, [('d14', 'multiple linear', 'MULTIPLE REGRESSION', YEL)]), ('d15', same, None, [('d15', 'change one', 'change ONE clue', YEL), ('d15', 'keep the', 'keep the rest the same', CH)]), ('d16', C2, None, []),
 ('g1', coffee, None, [('g2', None, 'up, then down', YEL), ('g4', None, 'best line: flat', RED), ('g5', "can't bend", "a line can't bend", CH), ('g5', 'one that lifts', 'we need: a LIFT', GRN), ('g5', 'and one that pulls', 'and later: a PULL', RED)]),
 ('g6', forces, None, [('g6', 'every cup', 'lift = 4 x cups', GRN), ('g6', 'multiply', 'pull = cups x cups', RED), ('g6', 'one times', '1 x 1 = 1', CH), ('g6', 'two times', '2 x 2 = 4', CH), ('g6', 'three times', '3 x 3 = 9', CH), ('g6', 'four times', '4 x 4 = 16', CH)]),
 ('g8', None, sumtab(), []), ('g13', bend, None, [('g13', 'at first', 'first: up', GRN), ('g13', 'later', 'later: down', RED), ('g14', 'polynomial', 'POLYNOMIAL REGRESSION', YEL), ('g14', 'multiply', 'clue x itself', CH), ('g14', 'use the', '= one extra clue', CH)]), ('g15', C3, None, []),
 ('i1', None, None, [('i1', None, 'more bends = better?', YEL)]), ('i2', people, None, [('i2', 'here are ten', '10 people', YEL), ('i3', None, 'bendy: 0 mistakes', CYAN), ('i4', None, 'simple: one bend', GRN), ('i5', None, 'small misses', GRN)]),
 ('i6', cliff, None, [('i6', 'four cups', '4 cups = ?', YEL), ('i7', None, 'simple: about 1', GRN), ('i7', 'minus', 'bendy: -10', RED), ('i8', 'out of', 'out of 5!', RED)]),
 ('i10', students, None, [('i10', 'the first', 'one understands', GRN), ('i10', 'the second', 'one memorises', RED), ('i12', 'memorised', 'bendy = memorised', CYAN), ('i12', 'overfitting', 'OVERFITTING', YEL)]),
 ('i13', newpeople, None, [('i13', 'hide', 'test on NEW people', YEL), ('i14', 'the simple', 'simple: misses by %.1f' % np.abs(D.qy - calm(D.qx)).mean(), GRN), ('i14', 'the bendy', 'bendy: misses by %.1f' % np.abs(D.qy - wild(D.qx)).mean(), RED), ('i15', 'perfect', 'old: perfect. new: bad', CH), ('i15', "that's how", '= overfitting', YEL)]),
 ('j1', insides, None, [('j2', None, 'simple: 4 and -1', GRN), ('j3', None, 'bendy: 1500, -1300', RED), ('j4', 'wild curve', 'wild = huge numbers', RED), ('j4', 'calm curve', 'calm = small numbers', GRN), ('j6', 'we make', 'so make them expensive', YEL)]),
 ('l1', None, FEES, []), ('l8', winner, None, [('l8', 'before', 'no fee: bendy wins', CYAN), ('l8', 'with the fee', 'with fee: simple wins', GRN), ('l8', 'this is ridge', 'RIDGE', YEL)]), ('l9', knob, None, [('l9', 'at zero', 'no fee: wild', RED), ('l9', 'turn it up a', 'some fee: calm', GRN), ('l9', 'turn it up much', 'too much: flat', ORG)]), ('l11', C4, None, []),
 ('m1', clues, None, [('m1', 'really', '3 clues matter', GRN), ('m1', 'the other', '7 are junk', RED)]), ('m3', tagbars('plain', 'm3'), None, [('m3', 'plain', 'PLAIN REGRESSION', YEL), ('m3', 'green', 'green matters', GRN), ('m3', 'red clues', 'red is junk', RED), ('m4', None, 'junk gets a price!', RED)]),
 ('m5', tagbars('ridge', 'm5'), None, [('m5', None, 'RIDGE', CYAN), ('m5', 'the fee is', 'fee = number x itself', CH), ('m6', 'but the', 'junk is still there', RED)]), ('m7', None, None, [('m7', 'nothing', 'worth nothing? throw it out', YEL), ('m7', "that's the lasso", 'LASSO', ORG), ('m7', 'ridge', 'RIDGE: one kind of fee', CYAN), ('m7', 'and lasso', 'LASSO: another kind', ORG)]),
 ('o1', None, CENTS, []), ('o10', tagbars('lasso', 'o10'), None, [('o10', 'lasso', 'LASSO', ORG), ('o11', None, 'kept: 3', GRN), ('o11', 'seven', 'junk: 7 zeros', GRN), ('o12', None, 'and smaller misses', YEL)]), ('o13', C5, None, []),
 ('r1', twins_, None, [('r1', 'twins', 'TWINS: same clue twice', YEL), ('r3', 'they could', 'share: 1 and 1', GRN), ('r3', 'or one', 'or: 2 and 0', RED)]), ('r4', None, TWIN, []),
 ('s1', None, None, [('s1', 'the lasso fee', 'Lasso fee: no junk', ORG), ('s1', 'the ridge fee', 'Ridge fee: twins share', CYAN), ('s1', "and that's", 'both = ELASTIC NET', GRN)]), ('s2', result, None, [('s2', 'with lasso', 'Lasso: 1.69 and 0', ORG), ('s2', 'with elastic', 'Elastic: 0.86 and 0.86', GRN)]), ('s3', C6, None, []),
 ('t1', folds, None, [('t2', 'five piles', '5 piles of examples', YEL), ('t2', 'learn from', 'learn from 4', CYAN), ('t2', 'check yourself', 'check on 1', ORG), ('t3', 'then swap', 'swap, 5 times', CH), ('t3', 'then take', 'take the average miss', GRN)]),
 ('t4', valley, None, [('t4', 'too low', 'too low: junk gets in', RED), ('t4', 'too high', 'too high: good ones go', ORG), ('t4', 'the best', 'best: 0.3', GRN), ('t5', None, 'CROSS VALIDATION', YEL)]),
 ('t6', None, None, [('t7', None, 'the fee looks at size', CH), ('t7', 'fifty dollars', '-50 per km', YEL), ('t7', 'five cents', '-0.05 per metre', YEL), ('t7', 'same city', 'same city, same rent', GRN), ('t7', 'so the fee', 'so: same scale first', ORG)]), ('t8', C7, None, []),
 ('u1', exam, None, []), ('w1', None, STORY, [('w2', 'guess.', 'guess, measure the miss, adjust', GRN)]), ('w3', home, None, [('w3', 'three hundred', 'start: 300', CH), ('w3', 'two hundred', 'room: +200', GRN), ('w3', 'takes away', 'km: -50', RED), ('w3', "what's", 'your answer?', YEL)]),
 ('z1', None, None, [])]
# ------------------------------------------------------------------ opening pictures of the shorts
def op1(c, A, tg): P = rp(A); raxes(c, P); pts(c, P, X3, Y3, YEL, 15, 1, at('x1')); curve(c, P, lambda u: B0 + W0 * u, 0, 4.4, CYAN, clamp(cue('x2') / 1.2)); cue('x1', 'never') > 0 and chalk(c, '?', P.X(4), P.Y(B0 + 4 * W0) + 30, 110 + 8 * math.sin(tg * 5), 1, RED)
def op5(c, A, tg):
    P = P_(A, (0, 4.5), (-11.5, 7)); axes(c, P, 1, 'cups of coffee', 'focus'); ticks(c, P, (1, 2, 3, 4), (-10, -5, 0, 5)); curve(c, P, wild, D.px[0], D.px[-1], CYAN, clamp((cue('x1') - .2) / 2), 7); curve(c, P, wild, D.px[-1], 4., RED, clamp(cue('x2', 'minus') / .5), 9); pts(c, P, D.px, D.py, YEL, 12); cue('x2', 'minus') > .4 and ring(c, P.X(4), P.Y(float(wild(4.))), RED)
def op7(c, A, tg):
    for k, nm in enumerate(('rooms', 'pigeons', 'shoe size')): out = k and cue('x1', 'threw') > 0; u = max(0, cue('x1', 'threw')) if out else 0; PR.plate(c, lerp(A[0] + 170, A[2] - 170, k / 2) + 300 * u * (k - .5), (A[1] + A[3]) / 2 + 900 * u * u - 200 * u, nm, cue('x1') - k * .2, 54, '#d9d4c4' if k else '#8fe0a0')
def op8(c, A, tg):
    for k, col in enumerate(('#4f7fb5', '#3f8f6a')): u = max(0, cue('x1', 'fired')) if k else 0; bell(c, lerp(A[0] + 220, A[2] - 220, k) + 500 * u, A[3] - 70 + 900 * u * u - 250 * u, 1., '', 1, 60, col, 5000)
OPEN = {1: [('x1', op1, None, [])], 2: [('x1', which, None, [('x1', 'two hundred', 'miss: 200', RED), ('x1', 'by one', 'miss: 100', ORG), ('x1', 'by sixty', 'miss: 67', GRN)]), ('x3', which, None, [('x3', 'one room', '1 room: $200', CH), ('x3', 'two rooms', '2 rooms: $400', CH), ('x3', 'three rooms', '3 rooms: $500', CH), ('x4', 'a start', 'guess = start + steps', YEL)])],
 3: [('x1', two_flats, None, [('x2', 'a bill', 'a price is a BILL', YEL), ('d3', 'the rooms', 'clue 1: rooms', YEL), ('d3', 'and the distance', 'clue 2: distance', YEL), ('d3', 'price tag', 'each gets a price tag', GRN)])],
 4: [('x1', coffee, None, [('x3', None, '0 = asleep', RED), ('x3', 'five', '5 = fully focused', GRN)])], 5: [('x1', op5, None, [('x2', 'minus', '4 cups: -10', RED), ('x2', 'out of', 'out of 5?!', YEL)]), ('x3', None, None, [('x3', 'how many', 'cups of coffee', YEL), ('x3', 'focus goes', '-> focus, 0 to 5', GRN)])],
 6: [('x1', both, None, [('x3', 'the simple', 'simple: follows the idea', GRN), ('x3', 'the bendy', 'bendy: chases every dot', CYAN), ('x3', 'falls off', 'then falls off a cliff', RED)])],
 7: [('x1', op7, None, []), ('x3', None, None, [('x3', 'the rent', 'guess the RENT', YEL), ('x3', 'every clue', 'each clue: a price tag', GRN), ('x3', 'how much', '= how much it matters', CH)])], 8: [('x1', op8, None, []), ('x3', None, FEENOTE, [])]}
TAKE = {1: 'examples in, guess out', 2: 'guess, measure, adjust', 3: 'every clue has a price tag', 4: 'cups x cups makes the bend', 5: "understand, don't memorise", 6: 'big numbers must be worth it', 7: 'every clue must earn its place', 8: 'use both fees'}
NAMES = {1: 'REGRESSION', 2: 'LEARNING', 3: 'MULTIPLE REGRESSION', 4: 'POLYNOMIAL REGRESSION', 5: 'OVERFITTING', 6: 'RIDGE', 7: 'LASSO', 8: 'ELASTIC NET'}
# ------------------------------------------------------------------ layout: rows become handwriting with a place on the board
MISSING = []
class Book:
    """pages used in this video, with every note placed. items: (cue time, text, x, y, size, colour, align, line id)"""
    def __init__(s, order, n=None):
        idx = {}; allp = [p for p in PAGES if p[0] not in ('x1', 'z1')]
        if n: allp = OPEN[n] + allp + [('z1', None, None, [('z1', None, NAMES[n], YEL), ('z1', None, TAKE[n], CH)])]
        import script; full = [r[0] for r in script.lines()]; seq = (['x1', 'x2', 'x3', 'x4'] if n else []) + full + ['z1', 'z2', 'z3']; pos = {i: k for k, i in enumerate(seq)}; s.P = []
        for k, (i, pic, tab, notes) in enumerate(allp):
            e = pos[allp[k + 1][0]] if k + 1 < len(allp) else 999; mine = [j for j in order if pos[i] <= pos[j] < e]
            if mine: s.P.append((T[mine[0]][0] - .15 if s.P else 0, pic, *s.place(pic, tab, notes), i, (80, 290, 1000, 648) if TALL and tab else PICA))
        s.P.sort(key=lambda p: p[0])
    def place(s, pic, tab, notes):
        items, lines_ = [], []; A = (WORDA if not (TALL and tab) else (90, 662, 990, 1094)) if pic else FULLA; ok = lambda q: q[0] in HAS and (not q[1] or q[1].lower() in SH.TTS[q[0]].lower() or MISSING.append(q[:2])); notes = [q for q in notes if ok(q)]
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
