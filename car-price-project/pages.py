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
    r = s * (16 + 120 * v / LZ); w = math.sin(E.TNOW * 2.4) * .04; mad = clamp((v / LZ - .31) / .58)
    if r * a < 1: return
    c.save(); c.translate(x, y); c.scale(a * (1 + w), a * (1 - w)); c.new_path()
    for k in range(25): q = k / 24 * 2 * math.pi; rr_ = r * (1 + (.04 + .05 * mad) * math.sin(q * 7 + E.TNOW * 3)); (c.line_to if k else c.move_to)(rr_ * math.cos(q), rr_ * math.sin(q))
    c.close_path(); col = mix(rgb('#8fd0a0'), rgb('#e0503c'), clamp((v / LZ - .26) / .45)); fs(c, col, 5); M.face(c, 0, 0, r * .72, brow=-.2 + .9 * mad, smile=.7 - 1.3 * mad, mouth=.35 * mad, blink=blinking(E.TNOW, .7), skin='#%02x%02x%02x' % tuple(int(255 * q) for q in col))
    for k in (-1, 1): c.new_path(); c.move_to(0, -r * .98); c.curve_to(k * r * .5, -r * 1.45, k * r * .62, -r * .85, 0, -r * .98); fs(c, rgb('#f4d35e'), 4)          # her bow
    c.restore()
MONEY = chr(163); UNIT = 'average miss, in pounds'; LADDER = D.LADDER; LZ = float(D.LAZY)
def score(n, i, w=None, shown=None):
    """the score board after model n; the new bar grows at the cue (i, w)"""
    @fullpic
    def pic(c, A, tg):
        A = FULLA; k = M.inout(clamp(cue(i, w) / 1.0)); x0 = A[0] + (250 if TALL else 235); m = max(n + 1, 5); rh = min((A[3] - A[1] - 70) / m, 92); sc = ((A[2] - x0) * (.62 if TALL else .52)) / LZ
        chalk(c, UNIT, x0, A[1] + 36, 40, 1, GREY, 'l')
        for j in range(n + 1):
            key, nm = LADDER[j]; v = D.SC[key]; g = 1 if j < n else k; y = A[1] + 62 + rh * j; nw = j == n; col = RED if v > LZ * .64 else (ORG if v > LZ * .386 else GRN)
            if g <= .01: continue
            chalk(c, nm, x0 - 16, y + rh * .6, min(40, rh * .62), 1, YEL if nw else CH, 'r', maxw=x0 - A[0] - 14); c.new_path(); c.rectangle(x0, y + rh * .12, max(3, v * sc * g), rh * .68); fs(c, col, 3, 1 if nw else .55); chalk(c, MONEY + num(v * g if nw else v), x0 + v * sc * g + 14, y + rh * .62, min(44, rh * .66), 1, YEL if nw else CH, 'l')
        v0 = D.SC[LADDER[n - 1][0]] if n else D.SC['lazy']; v = lerp(v0, D.SC[LADDER[n][0]], k); miss(c, A[2] - 150, A[3] - (190 if TALL else 175), v, 1.0 if not TALL else 1.05, 1 if n else max(.02, M.spring(cue(i, w), 2, 6)))
        chalk(c, 'the Miss', A[2] - 150, A[3] - 4, 40, 1, GREY)
    return pic
# ------------------------------------------------------------------ the pictures of this video
def car(c, x, y, s=1.0, col='#e0503c', name=None, roll=0.0, low=False):
    with PR.at(c, x, y, s):
        if low: c.scale(1.12, .74)
        PR.shadow(c, 0, 8, 200); c.new_path(); c.move_to(-190, -22); c.curve_to(-200, -78, -176, -92, -132, -98); c.curve_to(-96, -160, -70, -172, -10, -172); c.curve_to(58, -172, 82, -142, 112, -104); c.curve_to(166, -98, 194, -84, 192, -22); c.close_path(); fs(c, rgb(col), 7)
        PR.PG(c, [(-106, -102), (-78, -148), (-22, -152), (-22, -102)], '#cfe8f4', 5); PR.PG(c, [(-6, -102), (-6, -152), (44, -148), (84, -102)], '#cfe8f4', 5); PR.LN(c, -14, -100, -14, -34, lw=3); PR.R(c, 160, -78, 30, 20, 8, '#fff2b0', 4); PR.R(c, -192, -76, 18, 22, 5, '#c8362a', 4); PR.R(c, -2, -86, 26, 8, 4, '#2b2b33', 1)
        for wx in (-112, 112): PR.C(c, wx, -18, 36, '#2b2b33', 6); PR.C(c, wx, -18, 17, '#d9dee6', 4); [PR.LN(c, wx, -18, wx + 15 * math.cos(a + roll), -18 + 15 * math.sin(a + roll), lw=3) for a in (0, 2.09, 4.19)]
        if name: PR.plate(c, 0, -212, name, 9, 50, '#fffdf4', pad=18)
def uncle(c, A, tg):
    x = (A[0] + A[2]) / 2; n = [('7,900', '#7fb0d8'), ('11,200', '#8fd0a0'), ('12,400', '#e8b04a'), ('9,600', '#c79ad8')]; i = 'b2'
    for k, (p, col) in enumerate(n): a = M.spring(cue(i, 'look at') - k * .3, 2, 7) if cue(i, 'look at') > k * .3 else 0; a > .05 and car(c, A[0] + 140 + (k % 2) * (A[2] - A[0] - 280), A[1] + 200 + (k // 2) * 215, .62 * a, col, MONEY + p)
def inout(c, A, tg):
    cx, cy = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2 + 30; PR.R(c, cx - 100, cy - 85, 200, 170, 24, '#8fb8c9', 6); PR.R(c, cx - 66, cy - 54, 132, 62, 12, '#16252c', 4); text(c, 'MACHINE', cx, cy - 12, 31, rgb('#7df9ff'))
    for k in (-1, 1): c.save(); c.translate(cx + k * 45, cy + 46); c.rotate(E.TNOW * 2 * k); star(c, 0, 0, 24, 15, 8); fs(c, rgb('#f4d35e'), 4); c.restore()
    for k, (nm, w) in enumerate((('age', 'how old'), ('miles', 'how far'), ('engine', 'how big'))): u = cue('b4', w); q = (E.TNOW * .4 + k / 3) % 1; u > 0 and PR.plate(c, A[0] + 75 + (24 * q if cue('b6') > 0 else 0), cy - 105 + k * 100, nm, u, 42, '#9ad1d4', pad=18)
    cue('b5', 'the price') > 0 and PR.plate(c, A[2] - 78, cy, MONEY + ' ?', cue('b5', 'the price'), 66, '#f4d35e', pad=20)
def rare(c, A, tg): x, y = (A[0] + A[2]) / 2, A[3] - 60; car(c, x, y, 1.15 if not TALL else 1.4, '#4a6fd0', None); PR.plate(c, x, A[1] + 70, MONEY + '54,995', 9 if 'g1' not in HAS else cue('g1', 'almost'), 78, '#f4d35e')
def envelope(c, x, y, w, h, o=0.0, label=''):
    PR.R(c, x - w / 2, y - h / 2, w, h, 10, '#f3e3bd', 6)
    if o > 0: PR.R(c, x - w * .4, y - h / 2 - h * .62 * o, w * .8, h * .8, 6, '#ffffff', 5); PR.R(c, x - w / 2, y - h * .1, w, h * .6, 10, '#f3e3bd', 6)
    fl = lerp(1, -1, clamp(o)); PR.PG(c, [(x - w / 2, y - h / 2), (x, y - h / 2 + h * .52 * fl), (x + w / 2, y - h / 2)], '#e6cf98', 6); o <= 0 and PR.C(c, x, y + h * .04, h * .13, '#c8463c', 5); chalk(c, label, x, y + h * .4, h * .18, 1, INK, maxw=w - 40)
def hide(c, A, tg):
    x, y = (A[0] + A[2]) / 2, A[1] + (A[3] - A[1]) * .66; envelope(c, x, y, 360, 230, 0 if cue('i5') > 1.6 else .9, 'final exam')
    for k in range(5): hid = k == 2; u = M.inout(clamp(cue('i1', 'we hide') / 1.0)) if hid else 0; u < 1 and car(c, A[0] + 60 + k * (A[2] - A[0] - 120) / 4, lerp(A[1] + 110, y - 60, u), .3, '#f2a03a' if hid else '#9ad1d4')
    for k, col in enumerate(('#e0503c', '#3b82c4')): u = M.inout(clamp((cue('i5') - k * .3) / .9)); 0 < u < 1 and car(c, lerp(A[0] + 80 + k * 400, x, u), lerp(A[1] + 190, y - 40, u), .42, col)
def pair(c, A, tg):
    for k, (p, i, w, d, j, col) in enumerate(((9000, 'k2', 'nine', 3000, 'k3', '#7fb0d8'), (14000, 'k4', 'fourteen', 2000, 'k5', '#8fd0a0'))):
        y = A[1] + 205 + k * 240; a = ap(i, w); car(c, A[0] + 125, y, .56 * max(.02, a), col, None); a > 0 and (chalk(c, 'real ' + MONEY + num(p), A[0] + 380, y - 62, 46, a, YEL), chalk(c, 'he says ' + MONEY + '12,000', A[0] + 380, y - 12, 42, a, GREY)); b = ap(j); b > 0 and cue(j) > 0 and chalk(c, 'wrong: ' + MONEY + num(d), A[0] + 380, y + 42, 50, b, RED)
def avgbars(line=False, bend=False, u0=None):
    def pic(c, A, tg):
        P = P_(A, (0, 13), (-2500, 22000), 95); axes(c, P, 1, 'age in years', 'price'); [chalk(c, str(v // 1000) + 'k', P.b[0] - 12, P.Y(v) + 11, 34, 1, CH, 'r') for v in (0, 5000, 10000, 15000, 20000)]; line_ = P.Y(0); c.new_path(); c.move_to(P.b[0], line_); c.line_to(P.b[2], line_); c.set_source_rgba(*CH, .5); c.set_line_width(3); c.stroke()
        g = ap('m1', None, 1.5) if not bend else 1
        for k in range(13): v = D.BYAGE[k] * clamp(g * 13 - k); v > 0 and (c.new_path(), c.rectangle(P.X(k + .12), P.Y(v), P.X(.76) - P.X(0), P.Y(0) - P.Y(v)), fs(c, YEL, 3, .85)); chalk(c, str(k), P.X(k + .5), P.b[3] - 8, 26, 1, GREY)
        q3 = ap('m3', 'start', 1.8) if 'm3' in HAS else ap('m6', 'takes away', 1.8) if TALL else 1 if 'm3' in T else 0
        if bend or q3 > 0: curve(c, P, lambda u: D.B0 + D.W0 * (u - .5), .5, 13, CYAN if not bend else RED, 1 if bend else q3, 8)
        if bend: curve(c, P, lambda u: D.C0 + D.C1 * (u - .5) + D.C2 * (u - .5) ** 2, .5, 13, GRN, ap('u6', None, 2.2), 10)
        for i, w, k in ((('m4', 'fourteen', 2), ('m5', 'eleven', 4), ('m7', 'minus one', 12)) if not bend else (('u7', 'eight thousand', 5), ('u9', 'three thousand', 12))):
            if i in HAS and cue(i, w) > 0: v = (17000 - 1500 * k) if not bend else (18800 - 2500 * k + 100 * k * k); ring(c, P.X(k + .5), P.Y(v), RED if v < 0 else GRN, 15); lab(c, MONEY + num(v) if v > 0 else '-' + MONEY + num(-v), P.X(k + .5), P.Y(v) - 30, 44, 1, RED if v < 0 else GRN, 'c' if k < 11 else 'r')
    return pic
def twins(c, A, tg):
    for k, (nm, col, w) in enumerate((('AGE', '#4f7fb5', None), ('MILES', '#3f8f6a', 'miles'))):
        x = lerp(A[0] + 150, A[2] - 150, k); a = ap('q1', w); a > 0 and bell(c, x, A[3] - 130, 1.3, '', a, 62, col, A[3] + 900); chalk(c, nm, x, A[3] - 50, 56, a, (CYAN, GRN)[k])
    k = cue('q2'); k > 0 and [chalk(c, '+1' if j == 0 else 'more', lerp(A[0] + 150, A[2] - 150, j), A[1] + 60 - 12 * math.sin(E.TNOW * 4), 52, 1, YEL) for j in (0, 1)]; cue('q3', 'twins') > 0 and PR.plate(c, (A[0] + A[2]) / 2, A[1] + 180, 'TWINS', cue('q3', 'twins'), 64, '#f4d35e')
def sizes(c, A, tg): y = A[3] - 90; a = ap('r2', 'tiny'); b = ap('r2', 'monster'); a > .02 and car(c, A[0] + 95, y, .4 * a, '#8fd0a0', None); b > .02 and car(c, A[2] - 185, y, .92 * b, '#4a4f5c', None); chalk(c, 'same age', (A[0] + A[2]) / 2, A[1] + 60, 54, ap('r1', 'the same'), YEL); chalk(c, '1 litre', A[0] + 95, y + 70, 44, a); chalk(c, '5 litres', A[2] - 185, y + 70, 44, b)
def bill():
    g = [[('r6', None, h, GREY) for h in ('clue', 'price tag', 'how many', 'pounds')]]
    g += [[('r8', None, 'start', CH), None, None, ('r8', 'nine', '9,300', CH)], [('r6', 'one year', 'year', CH), ('r6', 'one year', '- 1,200', RED), ('r7', 'two years', '2', CYAN), ('r8', 'minus two', '- 2,400', RED)], [('r6', 'a thousand', '1,000 miles', CH), ('r6', 'a thousand', '- 70', RED), ('r7', 'twenty', '20', CYAN), ('r9', 'minus one', '- 1,400', RED)], [('r6', 'one litre', 'litre', CH), ('r6', 'one litre', '+ 6,200', GRN), ('r7', 'one litre', '1', CYAN), ('r9', 'plus six', '+ 6,200', GRN)], [None, None, ('r10', None, 'together', GREY), ('r10', 'eleven', '11,700', YEL)]]; return ((1.4, 1.2, 1.1, 1.2), g, [])
def wrongsum(c, A, tg):
    y = A[1] + 130
    for k, (n, v, col, w) in enumerate((('Fiesta', 1, '#8fd0a0', 'fiesta'), ('Focus', 2, '#7fb0d8', 'focus'), ('Mustang', 3, '#e0503c', 'mustang'))): yy = A[1] + 150 + k * 160; a = ap('t2', w); a > .02 and car(c, A[0] + 140, yy, .52 * a, col, None); chalk(c, n, A[0] + 340, yy - 30, 52, a); chalk(c, '%d' % v, A[2] - 60, yy - 22, 84, a, YEL)
    cue('t5') > 0 and (line(c, A[0] + 30, A[1] + 60, A[2] - 30, A[3] - 60, 14, RED, ap('t5')), line(c, A[2] - 30, A[1] + 60, A[0] + 30, A[3] - 60, 14, RED, ap('t5')))
def switchrow(c, A, tg):
    for k, nm in enumerate(('Fiesta', 'Focus', 'Mustang')):
        on = k == 1 and cue('t6', 'one') > 0; x = A[0] + 100 + k * (A[2] - A[0] - 200) / 2; y = (A[1] + A[3]) / 2 + 10; PR.R(c, x - 56, y - 90, 112, 180, 18, '#f4f1e6', 6); PR.R(c, x - 31, y - 58, 62, 116, 10, '#8fe0a0' if on else '#c9c3b6', 5); PR.R(c, x - 25, y - 52 + (0 if on else 52), 50, 52, 8, '#ffffff', 4); chalk(c, nm, x, y - 108, 44, 1, CYAN); chalk(c, '1' if on else '0', x, y + 156, 76, 1, GRN if on else GREY)
def nametags(c, A, tg):
    L = [('Mustang', 'a mustang'), ('Kuga', None), ('Focus', 'a focus'), ('Fiesta', None), ('KA', None), ('Ka+', None)]; x0 = A[0] + 230; sc = 110 / 9000.; rh = (A[3] - A[1] - 10) / 6
    for k, (nm, w) in enumerate(L):
        v = D.TAGS[nm]; g = M.inout(clamp((cue('t10') - k * .15) / .7)); y = A[1] + 6 + rh * k; x1 = x0 + 90; c.new_path(); c.rectangle(min(x1, x1 + v * sc * g), y + rh * .18, max(2, abs(v * sc * g)), rh * .6); fs(c, GRN if v >= 0 else RED, 3); chalk(c, nm, A[0] + 6, y + rh * .64, 44, 1, YEL if w and cue('t10', w) > 0 else CH, 'l'); chalk(c, ('+' if v > 0 else '') + num(v), x1 + max(0, v * sc * g) + 14, y + rh * .64, 40, g, CH, 'l')
    line(c, x0 + 90, A[1], x0 + 90, A[3], 4, CH)
def tea(c, A, tg):
    x, y = (A[0] + A[2]) / 2, A[3] - 130; PR.R(c, x - 110, y - 130, 220, 170, 30, '#ffffff', 7); c.new_path(); c.arc(x + 118, y - 50, 44, -1.4, 1.4); c.set_source_rgb(*rgb('#ffffff')); c.set_line_width(18); c.stroke(); PR.EL(c, x, y - 128, 108, 20, '#a5622f', 5)
    for k in range(3): c.new_path(); [(c.line_to if j else c.move_to)(x - 60 + k * 60 + 16 * math.sin(j * .5 + E.TNOW * 3 + k), y - 160 - j * 9) for j in range(14)]; c.set_source_rgba(1, 1, 1, .55); c.set_line_width(9); c.stroke()
    TALL or chalk(c, 'fast, then slow', x, A[1] + 70, 60, ap('u4', 'first'), YEL)
def mixpic(c, A, tg):
    n = 5 if cue('w1', 'five clues') < 1.2 and 'w1' in HAS else 55; nc = 5 if n == 5 else 11; u = min((A[2] - A[0] - 40) / nc, (A[3] - A[1] - 150) / (1 if n == 5 else 5), 100); x0 = (A[0] + A[2] - u * nc) / 2; y0 = A[1] + 110; chalk(c, '%d clues' % n, (A[0] + A[2]) / 2, A[1] + 62, 64, 1, YEL if n == 5 else RED)
    for j in range(n): PR.R(c, x0 + (j % nc) * u + 4, y0 + (j // nc) * u + 4, u - 8, u - 8, 8, '#9ad1d4' if j < 5 else '#f2a03a', 4)
def twobars(i1, w1, i2, w2, a=1165, b=7609, la='his 200 cars', lb='new cars'):
    def pic(c, A, tg):
        base = A[3] - 80; sc = (A[3] - A[1] - 200) / float(max(a, b))
        for k, (nm, v, i, w, col) in enumerate(((la, a, i1, w1, '#8fe0a0' if a < b else '#e0503c'), (lb, b, i2, w2, '#e0503c' if b > a else '#8fe0a0'))): x = lerp(A[0] + 145, A[2] - 145, k); g = ap(i, w, .8); h = v * sc * g; h > 1 and PR.R(c, x - 75, base - h, 150, h, 8, col, 6); chalk(c, MONEY + num(v), x, base - h - 18, 64, g); chalk(c, nm, x, base + 54, 46, 1)
    return pic
def brain(c, A, tg):
    x, y = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2; V = [300, 60, 240, 40, 90]; k = M.inout(clamp(cue('aa3', 'only uses') / 1.3))
    for j, v in enumerate(V): xx = lerp(A[0] + 65, A[2] - 65, j / 4); h = lerp(v, 70 if v > 100 else v * .9, k); PR.R(c, xx - 46, A[3] - 70 - h, 92, h, 14, '#e0503c' if h > 120 else '#8fe0a0', 5); h > 56 and M.face(c, xx, A[3] - 70 - h / 2, 26, brow=clamp(h / 250 - .3), smile=.5 - h / 250, skin='#e0503c' if h > 120 else '#8fe0a0')
    chalk(c, 'price tags pay a fee', x, A[3] - 14, 46, 1, GREY)
def keep(c, A, tg):
    nc, nr = 11, 5; u = min((A[2] - A[0] - 30) / nc, (A[3] - A[1] - 120) / nr); x0 = (A[0] + A[2] - u * nc) / 2; y0 = A[1] + 90; q = cue('cc1', 'threw out')
    for j in range(55): g = D.KEPT[j]; gone = not g and q > (j * 7 % 55) / 40.; gone or PR.R(c, x0 + (j % nc) * u + 3, y0 + (j // nc) * u + 3, u - 7, u - 7, 8, '#8fe0a0' if g and q > 0 else '#f2a03a', 4)
    chalk(c, '55 clues, 16 stay', (A[0] + A[2]) / 2, A[1] + 56, 54, ap('cc1', 'kept'), GRN)
def valley(c, A, tg):
    P = P_(A, (-1.2, 3.2), (1000, 7000), 100); axes(c, P, 1, 'size of the fee', 'miss'); X = np.log10(D.A(D.RID[0])); Y = D.A(D.RID[1]); curve(c, P, lambda u: np.interp(u, X, Y), -1, 3, CYAN, ap('cc2', 'with a tiny', 3.0), 8); b = ap('cc3'); b > 0 and cue('cc3') > 0 and (ring(c, P.X(1), P.Y(1713), GRN, 18), lab(c, 'just right', P.X(1.1), P.Y(2700), 46, b, GRN)); lab(c, 'memorises', P.X(-.9), P.Y(5200), 42, ap('cc2', 'memorises'), RED, 'l'); lab(c, 'too scared', P.X(2.5), P.Y(3600), 42, ap('cc2', 'too scared'), RED)
def many(c, A, tg):
    n = int(8 + 170 * M.inout(clamp(cue('dd3') / 2.0)) if 'dd3' in HAS else 178); r = np.random.default_rng(3)
    for k in range(n): x, y = r.uniform(A[0] + 30, A[2] - 30), A[1] + 60 + (A[3] - A[1] - 80) * k / 178.; car(c, x, y, .17, ('#e0503c', '#7fb0d8', '#8fd0a0', '#e8b04a', '#c79ad8')[k % 5])
def opening(c, A, tg): k = M.inout(clamp(cue('ff4', 'open it') / .7)) if 'ff4' in HAS else 0; envelope(c, (A[0] + A[2]) / 2 + (math.sin(tg * 40) * 5 if 0 < k < 1 else 0), (A[1] + A[3]) / 2 + 60, 400, 250, .95 * k, '3,552 cars')
def realguess(c, A, tg):
    P = P_(A, (0, 45000), (0, 45000), 95); axes(c, P, 1, 'real price', 'our guess'); [chalk(c, '%dk' % v, P.X(v * 1000), P.b[3] + 36, 34) for v in (20, 40)]; [chalk(c, '%dk' % v, P.b[0] - 10, P.Y(v * 1000) + 10, 34, 1, CH, 'r') for v in (20, 40)]; dots_(c, P, D.TEST[0], np.clip(D.TEST[1], 0, 45000), ap('hh1', None, 1.8), YEL, 3.4, .55); curve(c, P, lambda u: u, 0, 45000, GRN, ap('hh1', 'on the line', 1.2), 7)
def verdict(c, A, tg):
    for k, (col, ask, fair, t, w) in enumerate((('#e0503c', '16,995', '13,509', 'expensive extras?', 'the red'), ('#3b82c4', '10,295', '12,988', 'a secret?', 'the blue'))): y = A[1] + 190 + k * 250; car(c, A[0] + 130, y, .6, col, None); chalk(c, 'wants ' + MONEY + ask, A[0] + 390, y - 84, 44, 1, YEL); chalk(c, 'fair ' + MONEY + fair, A[0] + 390, y - 34, 44, 1, GRN); chalk(c, t, A[0] + 390, y + 20, 46, ap('mm1', w), RED)
def hunt(c, A, tg):
    """short 5: the two impossible cars"""
    y = A[3] - 110; a, b = cue('qy2', 'twenty sixty'), cue('qy3', 'zero')
    for x, k, col, s in ((A[0] + 230, a, '#9b7fe0', '2060'), (A[2] - 230, b, '#8d99a6', 'engine: 0')): car(c, x, y, 1.05, col, None); PR.plate(c, x, y - 215, s if k > 0 else '?', max(k, .0) if k > 0 else 9, 74, '#ff8a7a' if k > 0 else '#fffdf4')
def knows(c, A, tg):
    """short 6: what the machine can see"""
    x = (A[0] + A[2]) / 2; car(c, x, A[3] - 90, 1.25, '#3b82c4', None)
    for k, (w, s) in enumerate((('the age', 'age'), ('the miles', 'miles'), ('the engine', 'engine'), ('the name', 'name'))): u = cue('qy1', w); u > 0 and PR.plate(c, A[0] + 120 + k * (A[2] - A[0] - 240) / 3, A[1] + 70, s, u, 62, '#8fe0a0')
def unknown(c, A, tg):
    x = (A[0] + A[2]) / 2; car(c, x, A[3] - 90, 1.25, '#3b82c4', None)
    for dx, w, s in ((-240, 'scratches', 'scratches?'), (240, 'an accident', 'accident?')): u = cue('qy4', w); u > 0 and PR.plate(c, x + dx, A[1] + 70, s, u, 74, '#ff8a7a')
@fullpic
def quiz(c, A, tg):
    A = FULLA
    for k, (q, w, t, ans, col) in enumerate((('pp1', 'pp2', 'built in 2060', 'OUT', '#ff8a7a'), ('pp3', 'pp4', 'new clue, same score', 'A TWIN', '#9ad1d4'), ('pp5', 'pp6', 'great at home, bad outside', 'MEMORISED', '#f4d35e'), ('pp7', 'pp8', 'much too cheap', 'LOOK CLOSER', '#8fe0a0'))): y = A[1] + 65 + k * 125; chalk(c, t, A[0] + 20, y + 16, 60, ap(q), CH, 'l', maxw=640); PR.plate(c, A[2] - 190, y, ans, cue(w) - .15, 52, col)
N = None
PAGES = [
 ('b1', uncle, N, [('b1', 'your uncle', 'ask my uncle', YEL), ('b2', 'the same kind', 'same kind', CH), ('b2', 'same age', 'same age', CH), ('b3', 'usually', 'the usual price', GRN)]), ('b4', inout, N, [('b4', 'clues', 'clues go in', CYAN), ('b5', 'the price', 'a price comes out', YEL), ('b7', 'regression', 'REGRESSION', GRN)]),
 ('g1', rare, N, [('g1', 'most expensive', 'the most expensive', YEL), ('g2', 'impossible', 'impossible?', RED), ('g3', 'bigger engine', 'big engine: 2.3', CH), ('g4', 'impossible goes', 'impossible: OUT', RED), ('g4', 'strange stays', 'strange: STAYS', GRN)]),
 ('i1', hide, N, [('i1', 'one car out', '1 car out of 5', YEL), ('i1', 'we hide', 'hidden in an envelope', ORG), ('i3', 'new questions', 'can it answer new ones?', CH), ('i5', 'both', 'my 2 cars are inside', RED)]),
 ('k1', pair, N, [('k1', 'the average', 'always ' + MONEY + '12,000', YEL), ('k6', 'is five', '3,000 + 2,000 = 5,000', CH), ('k7', 'two thousand', '2 cars: 2,500 each', RED), ('k8', 'on average', 'our score: average miss', GRN), ('k8', 'small', 'small = good', GRN)]),
 ('l3', score(0, 'l3'), N, []), ('m1', avgbars(), N, [('m2', 'start with', 'start with a new car', YEL), ('m2', 'take away', 'take away every year', RED), ('m3', 'start at', '17,000 - 1,500 x age', CYAN), ('m4', 'fourteen', '2 years: 14,000', GRN), ('m5', 'eleven', '4 years: 11,000', GRN), ('m7', 'minus one', '12 years: - 1,000 ?!', RED)]),
 ('o3', score(1, 'o3'), N, [])]
PAGES += [('p1', N, N, [('p1', 'what else', 'what else?', YEL), ('p2', 'mileage', 'the miles!', GRN), ('p2', 'cheaper', 'more miles = cheaper?', CH)]),
 ('q1', twins, N, [('q2', 'they go up', 'older = more miles', CH), ('q3', 'same story', 'the same story', RED), ('q4', 'something new', 'ask: is it NEW?', GRN)]), ('r1', sizes, N, [('r1', 'the same age', 'same age', CH), ('r2', 'tiny', 'different engine', YEL), ('r3', 'engine', 'that is NEW', GRN)]),
 ('r5', score(2, 'r5'), N, []), ('r6', N, bill(), []), ('r11', N, N, [('r11', 'multiple linear', 'MULTIPLE REGRESSION', CYAN), ('r11', 'more than', 'a bill with more lines', CH)]),
 ('t1', wrongsum, N, [('t1', 'word', 'a name is a word', CH), ('t2', 'number', 'Fiesta 1, Focus 2 ...', YEL), ('t3', 'you get', '1 + 2 = a Mustang?', RED)]), ('t5', switchrow, N, [('t5', 'switches', 'SWITCHES', YEL), ('t5', 'on is', 'on = 1,  off = 0', CH), ('t6', 'focus switch', 'my car: 0 1 0', GRN)]),
 ('t10', nametags, N, [('t10', 'compared', 'compared with a Fiesta', GREY), ('t10', 'a focus', 'Focus: + 2,200', GRN), ('t10', 'a mustang', 'Mustang: + 9,000', GRN), ('t11', 'takes away', 'Ka+: - 3,800', RED), ('t12', 'one hot', 'ONE HOT ENCODING', CYAN)]),
 ('u1', avgbars(), N, [('u1', 'paid you', '- 1,000 pounds?!', RED), ('u3', 'in the first', 'first years: a lot', CH), ('u3', 'later', 'later: a little', CH)]), ('u4', tea, N, [('u4', 'hot tea', 'like hot tea', ORG), ('u5', 'has to bend', 'the line must bend', YEL), ('u5', 'give a little', 'give a little back', GRN)]),
 ('u6', avgbars(bend=True), N, [('u6', 'start at', '18,800', YEL), ('u6', 'take away', '- 2,500 x age', RED), ('u7', 'give back', '+ 100 x age x age', GRN), ('u7', 'eight thousand', '5 years: 8,800', CH), ('u8', 'real average', 'really: 8,786', YEL), ('u9', 'three thousand', '12 years: 3,200', CH), ('u10', 'polynomial', 'POLYNOMIAL REGRESSION', CYAN)]),
 ('u12', score(4, 'u12'), N, []), ('w1', mixpic, N, [('w1', 'the age times', 'age x miles', CH), ('w1', 'the engine times', 'engine x age x age', CH), ('w1', 'fifty', '5 clues become 55', RED)]),
 ('y1', twobars('y2', None, 'y3', 'lost'), N, [('y2', 'by heart', 'by heart', YEL), ('y3', 'old exam', 'knows the old exam', CH), ('y3', 'lost', 'lost on a new one', RED), ('y4', 'overfitting', 'OVERFITTING', RED)]),
 ('aa1', brain, N, [('aa3', 'a fee', 'a fee for big numbers', YEL), ('aa4', 'ridge', 'RIDGE', CYAN), ('aa4', 'times itself', '2 x 2 = 4', CH), ('aa4', 'one hundred costs', '100 x 100 = 10,000', RED), ('aa6', 'lasso', 'LASSO: everybody pays', ORG), ('aa8', 'elastic', 'ELASTIC NET: both', GRN)]),
 ('cc1', keep, N, [('cc1', 'threw out', 'Lasso: 39 out', RED), ('cc1', 'kept', '16 stay', GRN)]), ('cc2', valley, N, [('cc2', 'how big', 'how big is the fee?', YEL), ('cc3', 'middle', 'in the middle', GRN), ('cc4', 'never guess', 'never guess: test', CH)]),
 ('dd1', many, N, [('dd2', 'more', 'more...', CH), ('dd3', 'more cars', 'MORE CARS!', GRN)]), ('ee2', score(5, 'ee2'), N, []), ('ee3', N, N, [('ee3', 'two hundred', '200 cars: by heart', RED), ('ee3', 'fourteen thousand', '14,000 cars: understand', GRN), ('ee4', 'a fee helps', 'a fee helps', CH), ('ee4', 'more good', 'more examples help more', YEL)]),
 ('ff1', opening, N, [('ff3', 'picked', 'we picked the best one', CH), ('ff3', 'lucky', 'maybe just lucky', ORG), ('ff4', 'three thousand', '3,552 new cars', YEL)]), ('hh1', realguess, N, [('hh1', 'further right', 'right = real price', CH), ('hh1', 'higher up', 'up = our guess', CH), ('hh1', 'on the line', 'on the line = perfect', GRN)]),
 ('hh3', twobars('hh3', 'three thousand', 'hh3', 'we lose', 3668, 1032, 'lazy dealer', 'our machine'), N, [('hh4', 'r squared', 'R squared', YEL), ('hh4', 'zero is', '0 = lazy', CH), ('hh4', 'one is', '1 = perfect', CH), ('hh4', 'we got', 'ours = 0.91', GRN)]),
 ('mm1', verdict, N, [('mm1', "doesn't say", 'not: buy it', RED), ('mm1', 'look closer', 'look closer', GRN), ('mm2', 'your brain', 'your brain decides', YEL)]), ('oo1', N, N, [('oo1', 'twenty twenty', 'adverts from 2020', YEL), ('oo1', 'changed', 'prices changed', RED), ('oo1', 'adverts from today', 'car today = data today', GRN)]),
 ('pp1', quiz, N, []), ('qq1', N, N, [('qq1', 'homework', 'HOMEWORK', YEL), ('qq1', 'other car', 'another car maker', CYAN), ('qq1', 'one word', 'change 1 file name', CH), ('qq1', 'how many', 'how many pounds wrong?', RED)])]
OPEN = {1: [('qy1', uncle, N, [('qy1', 'fourteen', '14,000 cars', YEL), ('qy1', 'usually', 'the usual price', GRN), ('qy2', 'thirteen', 'fair: ' + MONEY + '13,500', GRN), ('qy2', 'seventeen', 'he wants: ' + MONEY + '17,000', RED)])],
 3: [('qy1', sizes, N, [('qy1', 'engine', 'a NEW clue: the engine', GRN), ('qy2', 'eight hundred', MONEY + '800 better!', YEL)])],
 4: [('qy5', brain, N, [('qy5', 'costs a fee', 'wild numbers pay a fee', YEL), ('qy5', 'simple', 'simple rule', GRN), ('qy6', 'seventeen', 'new cars: ' + MONEY + '1,700', GRN)]), ('qy7', many, N, [('qy7', 'more cars', 'more cars!', YEL), ('qy7', 'fourteen', '14,000: no way by heart', GRN)])],
 5: [('qy1', hunt, N, [('qy1', 'mistakes', 'hunt for mistakes', YEL), ('qy1', 'the smallest', 'the smallest number?', CH), ('qy1', 'the biggest', 'the biggest number?', CH)]), ('qy4', rare, N, [('qy4', 'they go out', 'impossible: OUT', RED), ('qy6', 'big engine', 'big engine', CH), ('qy6', 'stays', 'strange: STAYS', GRN)])],
 6: [('qy1', knows, N, [('qy1', 'what the', 'it knows this', GRN), ('qy3', "doesn't it", 'what is missing?', RED)]), ('qy4', unknown, N, [('qy4', 'never saw', 'it never saw the car', RED), ('qy5', 'real bargain', 'cheap = a bargain', YEL), ('qy5', 'a problem', '... or a problem', RED)])]}
# ------------------------------------------------------------------ layout: rows become handwriting with a place on the board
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
        if pic: pic(c, area, tg)
        for t0, x0, y, x1 in lns: a = appear(tg, t0, .5); a > 0 and line(c, x0, y, lerp(x0, x1, a), y, 2, GREY, .6)
        for t, txt, x, y, z, col, mw, _ in items:
            if tg > t: chalk(c, txt, x, y, z, appear(tg, t, .3), col, maxw=mw)
        c.restore()
