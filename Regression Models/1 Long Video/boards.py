"""boards.py - what is on the chalkboard, page by page. NOTES = handwriting (line id, cue word, text, x, y, size, colour).
A note cued by the teacher is pointed at automatically; a note cued by the robot sends him to the board with chalk."""
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, props as PR, data as D
GRN = (.5, 1, .6); GREY = (.62, .68, .66); ORG = RIPE
SH = T = at = None
def bind(show): global SH, T, at; SH, T, at = show, show.T, show.at
def ap(i, w=None, d=.45): return appear(E.TNOW, at(i, w) if w else T[i][0] + .15, d)
def big(v, n=2): return ('%.' + str(n) + 'f') % (0 if abs(v) < 1e-9 else v)
# ------------------------------------------------------------------ drawing tools
def axes(c, P, a=1.0, xl='', yl=''):
    if a <= 0: return
    x0, y0, x1, y1 = P.b; line(c, x0, y1, lerp(x0, x1, a), y1, 4, CH); line(c, x0, y1, x0, lerp(y1, y0, a), 4, CH)
    if xl: chalk(c, xl, (x0 + x1) / 2, y1 + 70, 32, a, GREY)
    if yl: chalk(c, yl, x0 - 6, y0 - 12, 34, a, GREY, 'l')
def curve(c, P, f, x0, x1, col, k=1.0, lw=7, a=1.0, n=160):
    if k <= 0: return
    c.save(); c.rectangle(P.b[0], P.b[1], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.clip(); X = np.linspace(x0, x0 + (x1 - x0) * clamp(k), n); Y = np.broadcast_to(np.asarray(f(X), float), X.shape)
    for i, (u, v) in enumerate(zip(X, Y)): (c.line_to if i else c.move_to)(P.X(u), P.Y(max(min(v, 1e4), -1e4)))
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()
def pts(c, P, X, Y, col=YEL, r=12, a=1.0, t0=None, hollow=False):
    for k, (u, v) in enumerate(zip(X, Y)):
        q = a if t0 is None else a * M.spring(E.TNOW - t0 - k * .12, 2.2, 7)
        if q <= .02: continue
        c.new_path(); c.arc(P.X(u), P.Y(v), r * min(q, 1.3), 0, 2 * math.pi)
        if hollow: c.set_source_rgba(*col, a); c.set_line_width(4); c.stroke()
        else: fs(c, col, 3, min(1, a))
def gaps(c, P, X, Y, f, k, col=RED, lw=7):
    for u, v in zip(X, Y):
        if k > 0: line(c, P.X(u), P.Y(v), P.X(u), lerp(P.Y(v), P.Y(float(f(u))), clamp(k)), lw, col)
def ticks(c, P, xs=(), ys=(), a=1.0):
    for v in xs: chalk(c, '%g' % v, P.X(v), P.b[3] + 34, 28, a)
    for v in ys: chalk(c, '%g' % v, P.b[0] - 12, P.Y(v) + 10, 28, a, CH, 'r')
def frac(c, x, y, top, bot, a=1.0, size=92, res=None, ra=0.0, tc=CH, bc=CH):
    """a big fraction; res = result shown to the right with alpha ra"""
    if a <= 0: return
    chalk(c, top, x, y - 22, size, a, tc, maxw=430); line(c, x - 190, y, x + 190, y, 7, CH, a); chalk(c, bot, x, y + size * .95, size, a, bc, maxw=370)
    if res: chalk(c, '= ' + res, x + 375, y + size * .3, size, ra, YEL)
def bell(c, x, y, v, name, a=1.0, scale=15, col='#4f7fb5', ly=None):
    """a weight with a face. Its size is the real weight. Huge = panicking, small = calm"""
    if a <= .02: return
    r = 26 + scale * min(abs(v), 8); mad = clamp((abs(v) - 1.6) / 3); neg = v < -.02; c.save(); c.translate(x + math.sin(E.TNOW * 43) * 4 * mad, y - r); c.scale(a, a)
    c.new_path(); c.arc(0, -r * 1.02, r * .48, math.pi * .9, math.pi * 2.1); c.set_source_rgb(*INK); c.set_line_width(r * .36); c.stroke(); c.arc(0, -r * 1.02, r * .48, math.pi * .9, math.pi * 2.1); c.set_source_rgb(*rgb('#8d99a6')); c.set_line_width(r * .2); c.stroke()
    bc = '#c8463c' if neg else col; c.arc(0, 0, r, 0, 2 * math.pi); fs(c, rgb(bc), 5); M.shade(c, 0, 0, r); M.face(c, 0, 0, r * .72, brow=-.2 + mad, smile=.6 - 1.2 * mad, mouth=.6 * mad, blink=blinking(E.TNOW, x * .01), skin=bc); c.restore()
    chalk(c, '%s = %s' % (name, big(v, 1 if abs(v) >= 1.05 else 2)), x, ly or y + 44, 40, min(1, a), RED if neg else CH)
def bars(c, x0, base, vals, names, a=1.0, scale=60, w=62, step=108, cols=None, size=24, grow=None):
    line(c, x0 - 30, base, x0 + step * len(vals) - 20, base, 4, CH, a)
    for k, v in enumerate(vals):
        g = 1 if grow is None else M.spring(E.TNOW - grow - k * .08, 2, 7); h = v * scale * g; col = (cols[k] if cols else (ORG if v >= 0 else UNRIPE))
        if abs(h) > 1: c.rectangle(x0 + k * step, base - max(h, 0), w, abs(h)); fs(c, col, 3, a)
        if abs(v) < 1e-9: chalk(c, '0', x0 + k * step + w / 2, base - 12, 44, a * min(1, g), GRN)
        chalk(c, names[k], x0 + k * step + w / 2, base + (34 if v >= 0 else 34 + abs(h)), size, a, CH, maxw=step - 8)
def code(c, i, src, out, w_out=None, hl=(), size=32):
    tg = E.TNOW; code_board(c, tg, src, T[i][0], T[i][0] + min(5.0, .6 * (T[i][1] - T[i][0])), out, (at(i, w_out) if w_out else T[i][1] - 1.2), [(r, at(i, a), at(i, b) if b else T[i][1] + .3) for r, a, b in hl], size=size)
# ------------------------------------------------------------------ plots
P1 = Plot(200, 180, 690, 600, (0, 4), (0, 7)); PC = Plot(190, 180, 760, 600, (0, 4.3), (-.5, 7)); PH = Plot(200, 160, 860, 630, (0, 4.4), (-11, 10.5))
best = lambda u: D.W1 * u + D.B1; guess = lambda u: u + 1.0; para = lambda u: 1 + 4 * u - u * u
def rent_plot(c, a=1.0): axes(c, P1, a, 'rooms', 'rent (hundreds)'); ticks(c, P1, (1, 2, 3), (2, 4, 6), a)
def people_plot(c, P=PC, a=1.0, ys=(0, 2, 4, 6)): axes(c, P, a, 'cups', 'focus'); ticks(c, P, (1, 2, 3, 4), ys, a)
def p_hook(c, tg):
    people_plot(c, PH, 1, (-10, -5, 0, 5, 10)); line(c, PH.b[0], PH.Y(0), PH.b[2], PH.Y(0), 3, GREY); k = clamp((tg - T['h1'][0] - .6) / max(.5, T['h1'][1] - T['h1'][0] - 1)); far = clamp((tg - T['h3'][0] + .35) / .5)
    curve(c, PH, D.PM[9], D.px[0], D.px[-1], CYAN, k); curve(c, PH, D.PM[9], D.px[-1], 4.0, RED, far, 9); pts(c, PH, D.px, D.py, YEL, 12, 1, T['h1'][0])
    if far >= 1: c.new_path(); c.arc(PH.X(4), PH.Y(D.AT4), 18 + 4 * math.sin(tg * 8), 0, 2 * math.pi); fs(c, RED, 5)
    if tg > T['h4'][0]: c.rectangle(PH.b[0], PH.Y(5), PH.b[2] - PH.b[0], PH.Y(0) - PH.Y(5)); fill(c, GRN, .16 * ap('h4'))
def p_family(c, tg):
    for k, (nm, w, col) in enumerate((('SIMPLE', 'simple', YEL), ('MULTIPLE', 'multiple', YEL), ('POLYNOMIAL', 'polynomial', YEL), ('RIDGE', 'ridge', CYAN), ('LASSO', 'lasso', CYAN), ('ELASTIC NET', 'elastic', CYAN))):
        PR.plate(c, 330 + (k % 3) * 370, 290 + (k // 3) * 200, nm, tg - at('h6', w), 60, '#f4d35e' if k < 3 else '#9ad1d4')
def p_rent(c, tg):
    rent_plot(c, ap('a1')); pts(c, P1, D.x, D.y, YEL, 14, 1, at('a1', 'one room')); curve(c, P1, best, .2, 3.9, CYAN, (tg - T['a3'][0] - .4) / 1.0)
    if tg > at('a4', 'the weight'): u = ap('a4', 'the weight'); line(c, P1.X(1), P1.Y(best(1)), P1.X(1 + u), P1.Y(best(1)), 5, ORG); line(c, P1.X(2), P1.Y(best(1)), P1.X(2), P1.Y(best(1) + D.W1 * u), 5, ORG)
    if tg > at('a4', 'the bias'): c.new_path(); c.arc(P1.X(0), P1.Y(D.B1), 16, 0, 2 * math.pi); fs(c, RED, 4)
def p_guess(c, tg):
    rent_plot(c); curve(c, P1, guess, .05, 3.9, ORG, (tg - at('a6', 'w equals')) / .8); k = ap('a9'); gaps(c, P1, D.x, D.y, guess, k)
    s = ap('a13') * (tg > T['a13'][0])
    if s > 0:
        for u, v in zip(D.x, D.y):
            g = v - guess(u); px = (P1.Y(0) - P1.Y(1)) * g * s
            if g: c.rectangle(P1.X(u), P1.Y(v), px, px); fs(c, RED, 3, .45)
    pts(c, P1, D.x, D.y, YEL, 14)
def p_hand(c, tg):
    for j in range(3):
        for i, w, row, v, col in (('b1', 'averages', 260, D.x[j], CH), ('b1', 'averages', 330, D.y[j], CH), ('b4', 'rooms', 410, D.DXs[j], CYAN), ('b4', 'rent', 480, D.DYs[j], CYAN), ('b6', None, 560, D.DXs[j] * D.DYs[j], YEL), ('b8', None, 630, D.DXs[j] ** 2, GRN)):
            chalk(c, ('%+.2f' % v if row in (410, 480) and v else '%.3g' % v), 560 + j * 130, row, 44, ap(i, w), col)
def p_frac1(c, tg): frac(c, 430, 380, '3', '2', ap('b9'), 120, '1.5', ap('b10'))
def p_grade(c, tg):
    rent_plot(c); my = float(D.y.mean()); curve(c, P1, lambda u: u * 0 + my, 0, 3.9, RED, ap('c3'), 6); curve(c, P1, best, .1, 3.9, CYAN, ap('c5', 'our line'))
    gaps(c, P1, D.x, D.y, lambda u: my, ap('c5') * (1 - ap('c5', 'our line'))); gaps(c, P1, D.x, D.y, best, ap('c5', 'our line'), GRN, 10); pts(c, P1, D.x, D.y, YEL, 14)
def p_resid(c, tg):
    r = np.random.default_rng(4); Pa, Pb = Plot(190, 250, 660, 560, (0, 10), (-3, 3)), Plot(760, 250, 1230, 560, (0, 10), (-3, 3)); X = np.linspace(.6, 9.6, 18)
    for P, Y, w, nm, col in ((Pa, r.normal(0, .8, 18), 'random', 'dust: the line is fine', GRN), (Pb, ((X - 5) ** 2 / 5 - 2) + r.normal(0, .25, 18), 'make a shape', 'a smile: wrong shape', RED)):
        a = ap('c10', w); line(c, P.b[0], P.Y(0), P.b[2], P.Y(0), 4, CH, a); pts(c, P, X, Y, col, 9, a); chalk(c, nm, (P.b[0] + P.b[2]) / 2, 630, 44, a, col)
XO, YO = np.array([1, 2, 3, 3.]), np.array([2, 4, 5, 20.]); WO, BO = np.polyfit(XO, YO, 1); PO = Plot(200, 170, 740, 610, (0, 4), (0, 22))
def p_palace(c, tg):
    k = M.inout(clamp((tg - at('c12', 'watch')) / 1.2)); w, b = lerp(D.W1, WO, k), lerp(D.B1, BO, k); axes(c, PO, 1, 'rooms', 'rent (hundreds)'); ticks(c, PO, (1, 2, 3), (5, 10, 15, 20)); curve(c, PO, lambda u: w * u + b, 0, 4, CYAN)
    pts(c, PO, D.x, D.y, YEL, 12); u = tg - at('c12', 'palace')
    if u > 0: PR.pop(c, u, PO.X(3), PO.Y(20) + 26, PR.ICON['crown'] if 'crown' in PR.ICON else PR.i_crown, .6)
def p_multi(c, tg):
    mat(c, 220, 260, np.c_[D.XM, D.YM], 92, ap('d1', 'distance')); [chalk(c, s, 262 + j * 92, 235, 32, ap('d1', 'distance'), CYAN) for j, s in enumerate(('rooms', 'km', 'rent'))]
def p_dot(c, tg):
    a = ap('d7'); mat(c, 250, 250, [[4, 8]], 130, a, hl_col=0 if during('d8', 'minus', None) is False else 1, label='the flat: rooms, km'); mat(c, 700, 250, [[2, -.5]], 130, a, label='the weights')
def during(i, w0=None, w1=None): return (at(i, w0) if w0 else T[i][0]) <= E.TNOW <= (at(i, w1) if w1 else T[i][1])
def p_same(c, tg):
    for j, n in enumerate((2, 3)):
        a = ap('d11' if j else 'd10'); x = 330 + j * 330
        for k in range(n): PR.R(c, x - 70, 460 - k * 70, 140, 62, 6, '#f3dcae', 5) if a > .5 else None
        if a > .5: PR.PG(c, [(x - 90, 460 - (n - 1) * 70), (x, 390 - (n - 1) * 70), (x + 90, 460 - (n - 1) * 70)], '#b5452f', 5)
        chalk(c, '%d rooms, 3 km' % n, x, 575, 42, a)
    if tg > T['d12'][0]: pass
def p_more(c, tg):
    P = Plot(220, 200, 700, 590, (0, 6), (0, 1.05)); axes(c, P, 1, 'number of clues', 'R squared'); X = np.arange(1, 6); tr, te = np.array([.62, .80, .86, .91, .95]), np.array([.60, .77, .74, .66, .52])
    for Y, i, w, col in ((tr, 'd15', 'training', YEL), (te, 'd17', None, CYAN)): curve(c, P, lambda u: np.interp(u, X, Y), 1, 5, col, ap(i, w, 1.2)); pts(c, P, X, Y, col, 9, ap(i, w))
def p_coffee(c, tg):
    people_plot(c, PC); curve(c, PC, lambda u: u * 0 + 3.0, 0, 4.1, RED, ap('g2'), 7, 1 - .6 * ap('g5')); curve(c, PC, para, 0, 4.1, GRN, ap('g5', 'the best', 1.2)); pts(c, PC, D.cx, D.cy, YEL, 14, 1, T['g1'][0] + .4)
def p_people(c, tg):
    people_plot(c, PC); curve(c, PC, D.PM[1], 0, 4.2, RED, ap('i2', 'degree one', .8)); curve(c, PC, D.PM[2], 0, 4.2, GRN, ap('i2', 'degree two', .8)); curve(c, PC, D.PM[9], D.px[0], 4.0, CYAN, ap('i3', None, 1.2)); pts(c, PC, D.px, D.py, YEL, 12, 1, at('i2', 'ten of them'))
    pts(c, PC, D.qx, D.qy, (1, 1, 1), 9, ap('i5'), None, True)
PE = Plot(220, 180, 790, 600, (.5, 9.6), (0, 2.6))
def p_errors(c, tg):
    axes(c, PE, 1, 'degree', 'mistake'); ticks(c, PE, range(1, 10), (0, 1, 2)); X = np.array(D.DEG); k = ap('i7', None, 3.2); curve(c, PE, lambda u: np.interp(u, X, [v[0] for v in D.CURVE]), 1, 9, YEL, k); curve(c, PE, lambda u: np.interp(u, X, [v[1] for v in D.CURVE]), 1, 9, CYAN, k)
    if ap('i7', 'explodes') > 0: c.new_path(); c.arc(PE.X(2), PE.Y(D.CURVE[1][1]), 26, 0, 7); c.set_source_rgba(1, 1, 1, ap('i7', 'explodes')); c.set_line_width(5); c.stroke()
def p_weights(c, tg):
    v = D.PW9[1:]; bars(c, 190, 420, v, ['x^%d' % k for k in range(1, 10)], 1, .155, 60, 112, size=26, grow=at('i8', 'look at its'))
def p_table(c, tg):
    a = ap('j1'); rows = [[round(D.s1[k], 1), round(D.s2[k])] for k in range(4)]; [chalk(c, s, 330 + j * 260, 220, 38, ap('j1', w), CYAN) for j, (s, w) in enumerate((('square metres', 'square metres'), ('square feet', 'square feet')))]
    for r, (u, v) in enumerate(rows): chalk(c, '%.1f' % u, 330, 300 + r * 70, 50, ap('j1', 'square metres')); chalk(c, '%d' % v, 590, 300 + r * 70, 50, ap('j1', 'square feet'))
TWS = [(1., 1.), (10 / 1.6, -8 / 1.6), tuple(D.TW[1]), tuple(D.TW[4]), tuple(D.TW[5]), tuple(D.TW[1])]
def twins(c, v1, v2, a=1.0, y=500, x=520):
    """two weights on a seesaw"""
    t = clamp((v1 - v2) / 24 + .5) - .5; c.save(); c.translate(x, y + 60); PR.PG(c, [(-40, 60), (40, 60), (0, 0)], '#8a6a3a', 5); c.rotate(-t * -.5); PR.R(c, -280, -12, 560, 20, 8, '#c9a26a', 5); c.restore(); dy = math.sin(t * .5) * 200
    bell(c, x - 200, y + 40 - dy, v1, 'm2', a, ly=655); bell(c, x + 200, y + 40 + dy, v2, 'ft2', a, col='#3f8f6a', ly=655)
def p_panic(c, tg):
    if tg < T['j5'][0]: v = (1., 1.) if tg < at('j4', 'ten, minus') else ((10., -8.) if tg < at('j4', 'or minus four') else (-4., 6.)); twins(c, *v)
    else:
        k = M.keys(tg, [(T['j5'][0], 0), (at('j5', 'now seven'), 0), (at('j5', 'now seven') + .4, 1)]); a, b = D.TW[1], D.TW[5]; twins(c, lerp(a[0], b[0], k), lerp(a[1], b[1], k))
def p_ridge(c, tg):
    k = [('b', 'l3', '3', '2 + lambda', None, None), ('b', 'l3', '3', '2 + 1', 'lambda equals', '1'), ('b', 'l5', '3', '2 + 4', None, '0.5'), ('b', 'l7', '3', '2 + 1000', None, '0.003')]; cur = None; ans = {'1': ('l4', 'one!'), '0.5': ('l6', 'zero'), '0.003': ('l8', 'zero point')}
    if tg < T['l3'][0]: frac(c, 640, 480, '3', '2', ap('l2'), 100, '1.5', ap('l2')); return
    for _, i, tp, bt, w, rs in k:
        if tg >= (at(i, w) if w else T[i][0]): cur = (tp, bt, rs)
    frac(c, 480, 430, cur[0], cur[1], 1, 110, cur[2], ap(*ans[cur[2]]) if cur[2] else 0, bc=ORG); D.ridge(1)
def p_share(c, tg):
    k = int((tg - T['l10'][0]) * 1.2) % 8; v = D.TR[k] if tg > at('l10', 'with ridge') else D.TW[k]; twins(c, float(v[0]), float(v[1]))
def p_leash(c, tg, i='l12', w='degree nine'):
    people_plot(c, PC); a = ap(i, w); curve(c, PC, D.PM[9], D.px[0], 4, RED, 1, 5, .45 if a else 1); curve(c, PC, D.PR9, 0, 4.2, GRN, ap(i, w, 1.5), 9); pts(c, PC, D.px, D.py, YEL, 12); pts(c, PC, D.qx, D.qy, (1, 1, 1), 8, .5, None, True)
def p_clues(c, tg):
    for k, nm in enumerate(D.NAMES):
        u = tg - (at('m1', 'rooms') + k * .25 if k < 3 else at('m1', 'the other') + (k - 3) * .25); x, y = 270 + (k % 4) * 285, 270 + (k // 4) * 120; PR.plate(c, x, y, nm, u, 42, '#8fe0a0' if k < 3 else '#d9d4c4')
def p_lasso(c, tg):
    if tg < T['o3'][0]:
        for P, f, i, w, nm, col in ((Plot(180, 250, 580, 560, (-3, 3), (0, 9)), lambda u: u * u, 'o1', None, 'Ridge: w^2', CYAN), (Plot(740, 250, 1140, 560, (-3, 3), (0, 9)), np.abs, 'o1', 'lasso', 'Lasso: |w|', ORG)): a = ap(i, w); axes(c, P, a); ticks(c, P, (-3, 0, 3), (), a); curve(c, P, f, -3, 3, col, ap(i, w, 1.2)); chalk(c, nm, (P.b[0] + P.b[2]) / 2, 215, 52, a, col)
        return
    cur = None; ans = {'1': ('o4', 'one.'), '0.5': ('o6', 'zero'), '0': ('o8', 'zero!')}
    for i, w, tp, rs in (('o3', None, '3 - lambda', None), ('o3', 'lambda equals one', '3 - 1', '1'), ('o5', 'lambda equals', '3 - 2', '0.5'), ('o7', None, '3 - 3', '0')):
        if tg >= (at(i, w) if w else T[i][0]): cur = (tp, rs)
    frac(c, 480, 430, cur[0], '2', 1, 110, cur[1], ap(*ans[cur[1]]) if cur[1] else 0, tc=ORG)
def p_ten(c, tg):
    two = tg > T['o13'][0]; v = D.M10['lasso' if two else 'plain'].coef_; col = [GRN if k < 3 else RED for k in range(10)]; bars(c, 180, 480, v, D.NAMES, 1, 68, 60, 108, col, 21, T['o13'][0] if two else at('o11', "here's plain"))
PL = Plot(230, 170, 860, 600, (-2, .6), (-1.6, 3.7))
def p_path(c, tg):
    axes(c, PL, 1, 'lambda ->', 'weights'); line(c, PL.b[0], PL.Y(0), PL.b[2], PL.Y(0), 3, GREY); k = ap('o17', 'each line', .1) * clamp((tg - at('o17', 'watch')) / max(1, at('o18', 'the last') - at('o17', 'watch'))); X = np.log10(D.ALPH)
    for j in range(10): curve(c, PL, lambda u, j=j: np.interp(u, X, D.PATHL[:, j]), X[0], X[-1], (GRN, CYAN, ORG)[j] if j < 3 else GREY, k, 7 if j < 3 else 3)
PG_ = Plot(200, 150, 740, 660, (-1.6, 3.6), (-1.95, 2.95)); CEN = np.array([2.4, .8]); RC = 1.2; HITR = CEN / np.linalg.norm(CEN) * RC; U_ = PG_.X(1) - PG_.X(0)
def p_geo(c, tg, i=None):
    lasso = tg > T['q5'][0]; X0, Y0 = PG_.X(0), PG_.Y(0); line(c, PG_.b[0], Y0, PG_.b[2], Y0, 4, CH); line(c, X0, PG_.b[1], X0, PG_.b[3], 4, CH); chalk(c, 'w1', PG_.b[2] - 20, Y0 + 40, 36); chalk(c, 'w2', X0 + 34, PG_.b[1] + 26, 36)
    uy = PG_.Y(0) - PG_.Y(1); a = ap('q2', 'budget')
    if not lasso and a > 0: c.new_path(); c.arc(X0, Y0, RC * U_, 0, 7); c.set_source_rgba(*CYAN, .35 * a); c.fill_preserve(); c.set_source_rgba(*CYAN, a); c.set_line_width(6); c.stroke()
    if lasso: PR.PG(c, [(X0 + RC * U_, Y0), (X0, Y0 - RC * uy), (X0 - RC * U_, Y0), (X0, Y0 + RC * uy)], '#b5803a', 6)
    hit = float(np.linalg.norm(CEN - (np.array([RC, 0]) if lasso else HITR))); s = at('q5', 'grow') if lasso else at('q3', 'grow'); e = T['q6' if lasso else 'q4'][0] + .3; g = hit * clamp((tg - s) / max(.4, e - s)) if tg > s else (.9 if not lasso and tg < T['q3'][0] else 0)
    for q in np.arange(.3, max(g, .31), .3): c.new_path(); c.arc(PG_.X(CEN[0]), PG_.Y(CEN[1]), q * U_, 0, 7); c.set_source_rgba(*YEL, .5); c.set_line_width(3); c.stroke()
    if g > 0: c.new_path(); c.arc(PG_.X(CEN[0]), PG_.Y(CEN[1]), g * U_, 0, 7); c.set_source_rgb(*YEL); c.set_line_width(6); c.stroke()
    c.new_path(); c.arc(PG_.X(CEN[0]), PG_.Y(CEN[1]), 12, 0, 7); fs(c, YEL, 3, ap('q2'))
    if tg > e: p = (RC, 0) if lasso else HITR; c.new_path(); c.arc(PG_.X(p[0]), PG_.Y(p[1]), 18 + 4 * math.sin(tg * 8), 0, 7); fs(c, RED, 4)
def p_drop(c, tg): k = ap('r2', 'throws'); bell(c, 330, 520, lerp(D.ER[0], D.EL[0], k), 'twin 1', 1, 34); bell(c, 640, 520, D.ER[1] * (1 - k), 'twin 2', 1, 34, '#3f8f6a')
def p_enet(c, tg): frac(c, 470, 400, '3 - 1', '2 + 1', ap('s1', 'use one'), 120, '0.67', ap('s2', 'zero point'), ORG, CYAN)
def p_three(c, tg): frac(c, 400, 330, '3 - L1', '2 + L2', 1, 92, tc=ORG, bc=CYAN)
def p_back(c, tg):
    k = ap('s5', 'elastic net', .8); bell(c, 360, 560, lerp(D.EL[0], D.EE[0], k), 'twin 1', 1, 40); bell(c, 700, 560, lerp(D.EL[1], D.EE[1], k), 'twin 2', 1, 40, '#3f8f6a')
def p_dial(c, tg):
    P = Plot(220, 200, 800, 590, (0, 10), (0, 10)); axes(c, P, 1, 'lambda', 'mistake on new data'); curve(c, P, lambda u: .28 * (u - 4.2) ** 2 + 1.4, 0, 9.4, CYAN, ap('t2', None, 4))
FC = ('#9ad1d4', '#f2a03a')
def p_fold(c, tg):
    s = at('t3', 'train on four'); e = at('t3', 'average'); n = int(clamp((tg - s) / max(1, e - s)) * 5)
    for r in range(5):
        for k in range(5):
            a = ap('t3', 'five pieces') if r == 0 else (1 if r <= n and tg > s else 0)
            if a > 0: hi = k == r and tg > s; PR.R(c, 200 + k * 130, 190 + r * 84, 120, 68, 8, FC[1] if hi else FC[0], 4); chalk(c, 'check' if hi else 'train', 260 + k * 130, 235 + r * 84, 32, 1, INK)
PV = Plot(220, 180, 780, 590, (-2.2, .5), (1.2, 3.3))
def p_cv(c, tg):
    axes(c, PV, 1, 'lambda', 'average mistake'); X = np.log10(D.CVA); cue = {0: 'one point eight', 2: 'one point five', 3: 'one point four', 4: 'two point two'}; on = [k for k in cue if tg > at('t5', cue[k])]
    for k, v in enumerate(D.CVA): chalk(c, '%g' % v, PV.X(X[k]), PV.b[3] + 36, 28) if k in cue else None
    pts(c, PV, [X[k] for k in on], [D.CVE[k] for k in on], YEL, 14); curve(c, PV, lambda u: np.interp(u, X, D.CVE), X[0], X[-1], CYAN, ap('t5', 'it goes', 1.0))
    if tg > T['t6'][0]: c.new_path(); c.arc(PV.X(X[3]), PV.Y(D.CVE[3]), 32, 0, 7); c.set_source_rgb(*GRN); c.set_line_width(6); c.stroke()
def p_exam(c, tg):
    for k, (q, w, t, ans, col) in enumerate((('u1', 'u2', 'one clue, straight', 'SIMPLE', '#f4d35e'), ('u3', 'u4', 'many clues, calm', 'MULTIPLE', '#f4d35e'), ('u5', 'u6', 'the gaps smile', 'POLYNOMIAL', '#f4d35e'), ('u7', 'u8', 'clues overlap', 'RIDGE', '#9ad1d4'), ('u9', 'u10', 'mostly junk', 'LASSO', '#9ad1d4'), ('u11', 'u12', 'junk and twins', 'ELASTIC NET', '#9ad1d4'))):
        y = 205 + k * 82; chalk(c, t, 180, y + 14, 50, ap(q), CH, 'l'); PR.plate(c, 960, y, ans, tg - T[w][0] - .15, 40, col)
def p_other(c, tg):
    people_plot(c, PC); g = np.linspace(0, 4.1, 300); curve(c, PC, lambda u: D.TREE.predict(u[:, None]), 0, 4.1, ORG, ap('v1', 'a decision', 1.5), 8, 1, 400); curve(c, PC, lambda u: D.KNN.predict(u[:, None]), 0, 4.1, CYAN, ap('v1', 'nearest', 1.5), 6, 1, 400); pts(c, PC, D.px, D.py, YEL, 12)
def p_final(c, tg):
    for k, (nm, w, tp, bt, r, tc, bc) in enumerate((('PLAIN', 'plain', '3', '2', '1.5', CH, CH), ('RIDGE', 'ridge', '3', '2 + 1', '1', CH, CYAN), ('LASSO', 'lasso', '3 - 1', '2', '1', ORG, CH), ('ELASTIC', 'elastic', '3 - 1', '2 + 1', '0.67', ORG, CYAN))):
        a = ap('w1', w); x = 270 + k * 285; chalk(c, nm, x, 215, 46, a, YEL); chalk(c, tp, x, 330, 76, a, tc); line(c, x - 95, 352, x + 95, 352, 6, CH, a); chalk(c, bt, x, 432, 76, a, bc); chalk(c, '= ' + r, x, 530, 60, a, GRN)
def p_back4(c, tg):
    p_leash(c, tg, 'w3', 'this time')
    if tg > T['w5'][0]: c.new_path(); c.arc(PC.X(4), PC.Y(D.PR9(4.)[0]), 17 + 4 * math.sin(tg * 8), 0, 7); fs(c, RED, 5)
def p_home(c, tg): frac(c, 420, 380, '3', '2 + 2', ap('w7', 'ridge with'), 110, '?', ap('w7', 'ridge with'), bc=CYAN)
# ------------------------------------------------------------------ code pages (outputs are computed)
f2 = lambda v: '[' + ' '.join('%.2f' % (q if abs(q) > 1e-9 else 0) for q in np.ravel(v)) + ']'
def k1(c, tg): code(c, 'b13', "import numpy as np\nfrom sklearn.linear_model import LinearRegression\nX = np.array([[1], [2], [3]])      # rooms\ny = np.array([2, 4, 5])            # rent in hundreds\nmodel = LinearRegression()\nmodel.fit(X, y)                    # finds w and b\nprint(model.coef_, model.intercept_)", ['%s %.2f' % (f2([D.W1]), D.B1)], 'one point five', [(4, 'create', 'fit it'), (5, 'fit it', 'and print'), (6, 'and print', None)])
def k2(c, tg): code(c, 'd13', "X = np.array([[1, 2], [2, 6], [3, 2], [4, 8]])   # rooms, km\ny = np.array([4, 4, 8, 7])\nmodel = LinearRegression().fit(X, y)\nprint(model.coef_, model.intercept_)\nprint(model.predict([[4, 8]]))", ['%s %.2f' % (f2(D.MM.coef_), D.MM.intercept_), f2(D.MM.predict([[4, 8]]))], 'the output', [(0, 'two columns', 'the output')])
def k3(c, tg): code(c, 'g10', "from sklearn.preprocessing import PolynomialFeatures\nfrom sklearn.pipeline import make_pipeline\ncups = np.array([[0], [1], [2], [3], [4]])\nfocus = np.array([1, 4, 5, 4, 1])\nmodel = make_pipeline(PolynomialFeatures(2), LinearRegression())\nmodel.fit(cups, focus)\nprint(model.predict([[3]]))", [f2([1 + 12 - 9])], 'so they always', [(4, 'builds', None)])
def k4(c, tg): code(c, 'l14', "from sklearn.linear_model import Ridge\nx = np.array([[-1], [0], [1]])     # rooms, minus the average\ny = np.array([2, 4, 5])\nmodel = Ridge(alpha=1)             # alpha is our lambda\nmodel.fit(x, y)\nprint(model.coef_)", [f2([D.ridge(1)])], 'gives our', [(3, 'becomes ridge', 'gives our')])
def k5(c, tg): code(c, 'o16', "from sklearn.linear_model import Lasso\nmodel = Lasso(alpha=0.4)\nmodel.fit(clues, rent)             # 24 flats, 10 scaled clues\nprint(model.coef_.round(1))\nprint(np.sum(model.coef_ != 0), 'clues kept')", ['[' + ' '.join('%.1f' % (q + 0.) for q in np.round(D.M10['lasso'].coef_, 1) + 0.) + ']', '%d clues kept' % int(np.sum(D.M10['lasso'].coef_ != 0))], 'then count', [(1, 'change the', 'then count'), (4, 'then count', None)])
def k6(c, tg): code(c, 's6', "from sklearn.linear_model import ElasticNet\nmodel = ElasticNet(alpha=0.5,      # total strength\n                   l1_ratio=0.5)   # 1 = Lasso, 0 = Ridge\nmodel.fit(twins, rent)\nprint(model.coef_)", [f2(D.EE)], 'half and half', [(1, 'alpha is', 'the l one'), (2, 'the l one', None)])
def k7(c, tg): code(c, 't10', "from sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import LassoCV\nmodel = make_pipeline(StandardScaler(), LassoCV(cv=5))\nmodel.fit(X_train, y_train)        # scales, tries lambdas, keeps the best\nprint(model.score(X_test, y_test)) # R squared on hidden data", [], None, [(2, 'a pipeline', 'it tries'), (3, 'it tries', None)], 30)
PAGES = [('h1', p_hook), ('h6', p_family), ('a1', p_rent), ('a6', p_guess), ('b1', p_hand), ('b9', p_frac1), ('b12', None), ('b13', k1), ('c1', p_grade), ('c10', p_resid), ('c11', p_palace), ('d1', p_multi), ('d7', p_dot), ('d10', p_same), ('d14', p_more), ('d13', k2),
         ('g1', p_coffee), ('g10', k3), ('i1', p_people), ('i7', p_errors), ('i8', p_weights), ('j1', p_table), ('j4', p_panic), ('j7', None), ('l1', p_ridge), ('l9', p_ridge), ('l10', p_share), ('l12', p_leash), ('l14', k4), ('m1', p_clues), ('o1', p_lasso), ('o10', p_lasso), ('o11', p_ten), ('o17', p_path), ('o16', k5),
         ('q1', p_geo), ('r1', p_drop), ('s1', p_enet), ('s3', p_three), ('s5', p_back), ('s6', k6), ('t1', p_dial), ('t3', p_fold), ('t4', p_cv), ('t7', None), ('t10', k7), ('u1', p_exam), ('v1', p_other), ('v2', None), ('w1', p_final), ('w3', p_back4), ('w7', p_home)]
R = 985    # centre of the right-hand column
NOTES = [
 ('h1', 'perfect', '10 dots out of 10', 1070, 240, 46, YEL), ('h3', None, '4 cups -> %.0f' % D.AT4, 1070, 340, 56, RED), ('h4', 'zero to five', 'real scale: 0 to 5', 1070, 440, 44, GRN),
 ('h6', 'learn the', 'learn the pattern', 700, 390, 42, CH), ('h6', 'stop this', 'keep it calm', 700, 590, 42, CH), ('h7', 'by hand', 'by hand, then in Python', 700, 650, 44, GRN),
 ('a1', 'one room', '1 room -> 200', R, 230, 48, CH), ('a1', 'two rooms', '2 rooms -> 400', R, 295, 48, CH), ('a1', 'three rooms', '3 rooms -> 500', R, 360, 48, CH), ('a4', 'prediction', 'prediction = w x + b', R, 460, 54, YEL), ('a4', 'the weight', 'w: up 1 room, how much?', R, 540, 42, ORG), ('a4', 'the bias', 'b: where it starts', R, 610, 42, RED),
 ('a6', 'w equals', 'guess: w = 1, b = 1', R, 215, 50, ORG), ('a7', None, 'predicted:  2   3   4', R, 290, 48, CH), ('a8', None, 'real:  2   4   5', R, 355, 48, YEL), ('a9', None, 'gaps:  0   1   1', R, 420, 48, RED), ('a13', None, '0^2 + 1^2 + 1^2 = 2', R, 505, 46, CH), ('a14', None, '2 / 3 = %.2f' % D.GMSE, R, 575, 54, GRN), ('a15', 'mean squared', 'mean squared error', R, 645, 44, CYAN),
 ('b1', 'the fun', 'BEST w, BY HAND', 660, 185, 48, YEL), ('b1', 'averages', 'rooms', 330, 260, 42, CH), ('b1', 'averages', 'rent', 330, 330, 42, CH), ('b2', None, 'avg 2', 1080, 260, 42, YEL), ('b2', 'the average of two', 'avg 3.67', 1080, 330, 42, YEL), ('b3', 'in rooms', 'rooms - avg', 330, 410, 40, CYAN), ('b3', 'in rent', 'rent - avg', 330, 480, 40, CYAN), ('b5', 'multiply', 'multiply', 330, 560, 40, YEL), ('b6', 'together', 'add: 3', 1080, 560, 50, YEL), ('b7', 'square', 'rooms squared', 330, 630, 40, GRN), ('b8', 'two.', 'add: 2', 1080, 630, 50, GRN),
 ('b9', None, 'w = move together / spread', 660, 215, 50, YEL), ('b11', 'every extra', '1 more room = +150', 900, 590, 52, GRN), ('b11', 'remember', 'remember this fraction', 420, 590, 46, CYAN),
 ('b12', None, 'b = avg rent - w x avg rooms', 700, 260, 54, CH), ('b12', 'three point', 'b = 3.67 - 1.5 x 2', 700, 370, 60, CH), ('b12', 'zero point', 'b = %.2f' % D.B1, 700, 480, 76, YEL), ('b12', 'best line', 'rent = 1.5 x rooms + 0.67', 700, 610, 56, GRN),
 ('c1', 'grade', 'R^2', R, 220, 70, YEL), ('c3', 'laziest', 'lazy model: always 3.67', R, 300, 42, RED), ('c5', None, 'lazy mistake: %.2f' % D.SST, R, 380, 46, RED), ('c5', 'our line', 'our mistake: %.2f' % D.SSE, R, 445, 46, GRN), ('c6', 'one, minus', '1 - ours / lazy', R, 525, 48, CH), ('c7', None, '1 - 0.04 = %.2f' % D.R2, R, 600, 60, YEL), ('c8', 'zero means', '1 perfect, 0 lazy', R, 662, 38, CYAN),
 ('c10', None, 'ALWAYS PLOT THE GAPS', 700, 190, 52, YEL), ('c12', 'palace', 'a palace: 2000', R, 260, 54, RED), ('c14', None, 'w: 1.5 -> %.1f' % WO, R, 370, 64, YEL), ('c14', 'outliers', 'OUTLIER', R, 480, 64, RED), ('c14', 'typing', 'typo? fix it', R, 560, 42, CH), ('c14', "if it's real", 'real? think first', R, 620, 42, CH),
 ('d1', 'two features', 'MULTIPLE REGRESSION', 720, 185, 50, YEL), ('d4', None, 'rent = w1 x rooms', R - 30, 300, 48, CH), ('d4', 'plus weight two', '+ w2 x distance', R - 30, 370, 48, CH), ('d4', 'plus the bias', '+ b', R - 30, 440, 48, CH), ('d5', 'a weight of', 'w1 = 2', 800, 540, 52, GRN), ('d5', 'minus zero', 'w2 = -0.5', 985, 540, 52, RED), ('d5', 'a bias', 'b = 3', 1170, 540, 52, YEL), ('d6', None, '1 km further = -50', R - 30, 620, 46, RED),
 ('d8', None, '2 x 4 = 8', 330, 490, 52, CH), ('d8', 'minus zero', '-0.5 x 8 = -4', 640, 490, 52, RED), ('d8', 'plus three', '+ 3', 890, 490, 52, YEL), ('d8', 'seven!', '= 7', 1060, 490, 76, GRN), ('d9', 'dot product', 'DOT PRODUCT', 700, 620, 64, CYAN),
 ('d10', 'the effect', 'one more room,', R + 30, 260, 48, CH), ('d10', 'while', 'everything else the same', R + 30, 325, 44, YEL), ('d11', 'plus two', '+200', R + 30, 420, 76, GRN), ('d12', 'compare', 'do not compare raw weights:', R + 30, 530, 38, RED), ('d12', 'metres', 'km or metres changes them', R + 30, 585, 38, CH),
 ('d15', 'training', 'training: always up', R, 260, 46, YEL), ('d15', 'excuse', 'even for junk clues', R, 330, 42, CH), ('d17', None, 'new data: the truth', R, 430, 46, CYAN), ('d17', 'grade on', '(sketch of the idea)', R, 620, 32, GREY),
 ('g2', None, 'slope = %.0f' % abs(D.CL.coef_[0]), R + 20, 215, 52, RED), ('g3', 'exactly', 'R^2 = 0', R + 20, 280, 52, RED), ('g3', 'square them', 'new column: cups^2', R + 20, 365, 44, YEL), ('g4', None, '0  1  4  9  16', R + 20, 425, 48, YEL), ('g5', 'the best', '1 + 4 x cups - cups^2', R + 20, 510, 46, GRN), ('g6', None, '1 + 12 - 9 = 4', R + 20, 580, 52, CH), ('g9', 'linear describes', 'linear = in the weights', R + 20, 650, 42, CYAN),
 ('i2', 'underfitting', 'degree 1: underfits', R + 20, 230, 44, RED), ('i2', 'catches', 'degree 2: good', R + 20, 295, 44, GRN), ('i3', None, 'degree 9: 10 / 10', R + 20, 360, 44, CYAN), ('i4', 'overfitting', 'OVERFITTING', R + 20, 440, 56, RED), ('i5', None, '30 new people', R + 20, 520, 42, CH), ('i5', 'about half', 'degree 2 is off by %.2f' % D.CURVE[1][1], R + 20, 580, 40, GRN), ('i5', 'two point', 'degree 9 is off by %.1f' % D.CURVE[8][1], R + 20, 640, 40, RED),
 ('i7', 'practice', 'practice people', R + 40, 280, 46, YEL), ('i7', 'new people', 'new people', R + 40, 350, 46, CYAN), ('i7', 'explodes', 'stop here: degree 2', R + 40, 450, 44, CH),
 ('i8', 'weights', 'the weights of degree 9', 700, 170, 46, CH), ('i9', 'plus one', 'biggest: %s' % format(round(D.BIG9), ','), 1060, 250, 50, RED), ('i10', 'good model', 'good model: 4 and -1', 950, 650, 44, GRN), ('i11', 'huge', 'wild model = huge weights', 420, 650, 42, YEL),
 ('j2', None, 'same clue, twice', R + 10, 280, 48, YEL), ('j3', 'correlated', 'CORRELATED: %.4f' % D.TCORR, R + 10, 380, 44, CYAN), ('j3', 'panic', 'plain regression panics', R + 10, 470, 42, RED), ('j4', 'true effect', 'true effect: about 2', 700, 180, 48, YEL), ('j4', 'one plus', '1 + 1', 1080, 300, 52, CH), ('j4', 'ten, minus', '10 - 8', 1080, 370, 52, CH), ('j4', 'or minus four', '-4 + 6', 1080, 440, 52, CH), ('j6', 'nonsense', 'predictions ok,  weights nonsense', 1040, 540, 34, RED),
 ('j7', 'wiggle', 'curves that wiggle', 420, 260, 54, CYAN), ('j7', 'panic', 'weights that panic', 960, 260, 54, CYAN), ('j7', 'far too big', 'same symptom: weights far too big', 700, 400, 58, RED), ('j7', 'regularisation', 'REGULARISATION', 700, 560, 88, YEL),
 ('l1', 'squared mistakes', 'score = mistakes^2  +  lambda x w^2', 700, 190, 52, YEL), ('l1', 'we choose', 'we choose lambda', 1040, 255, 38, CYAN), ('l3', 'bottom', 'Ridge adds to the BOTTOM', 700, 640, 50, CYAN), ('l9', None, 'shrinks every weight', 1040, 280, 40, GRN), ('l9', 'never quite', 'never exactly 0', 1040, 345, 44, YEL),
 ('l10', None, 'the twins, with Ridge', 520, 185, 48, YEL), ('l11', None, '1 and 1: they share', 1060, 320, 46, GRN), ('l12', 'splitting', '1^2 + 1^2 = 2', 1030, 230, 48, GRN), ('l12', 'fifty', '4^2 + 6^2 = 52', 1030, 300, 48, RED), ('l12', 'the mistake', 'off by %.1f -> %.1f' % (D.CURVE[8][1], D.RERR), 1030, 420, 56, YEL), ('l15', 'slightly worse', 'practice: a bit worse', 1030, 520, 42, CH), ('l15', 'in return', 'new people: much better', 1030, 585, 42, GRN),
 ('m1', 'ten clues', 'ten clues about a flat', 700, 185, 50, YEL), ('m3', 'worth', 'worth = 0', 1000, 620, 64, RED),
 ('o1', 'minus three', '-3 costs 3,  +3 costs 3', 940, 640, 44, ORG), ('o3', 'takes', 'Lasso takes from the TOP', 700, 640, 50, ORG), ('o3', 'three minus', '(charging half the squared mistakes)', 700, 180, 32, GREY), ('o9', 'stays', 'then it stays at 0', 1000, 560, 46, GRN), ('o10', None, 'dividing: never 0', 1010, 260, 46, CYAN), ('o10', 'subtracting', 'subtracting: 0', 1010, 330, 52, GRN),
 ('o11', 'plain', 'PLAIN', 900, 180, 54, YEL), ('o12', 'weekday', 'weekday: %.1f ?!' % D.M10['plain'].coef_[8], 1030, 330, 46, RED), ('o13', None, 'LASSO', 900, 180, 54, ORG), ('o14', 'seven', '7 perfect zeros', 1000, 260, 52, GRN), ('o15', 'one point seven', 'on 400 new flats:  plain %.1f   Lasso %.1f' % (D.ERR10['plain'], D.ERR10['lasso']), 700, 650, 42, YEL),
 ('o18', None, 'junk: out first', 1080, 520, 40, GREY), ('o18', 'floor', 'then floor', 1080, 450, 44, ORG), ('o18', 'distance', 'then distance', 1080, 380, 44, CYAN), ('o18', 'rooms', 'rooms: last', 1080, 310, 48, GRN),
 ('q1', 'two weights', 'two weights, one map', 1010, 190, 44, CH), ('q2', None, 'what plain regression wants', 1010, 250, 38, YEL), ('q3', 'round', 'Ridge: a circle', 1010, 340, 52, CYAN), ('q4', 'one point', 'touch: %.1f and %.1f' % tuple(HITR), 1010, 405, 44, CH), ('q5', 'diamond', 'Lasso: a diamond', 1010, 490, 52, ORG), ('q6', None, 'touch: %.1f and 0' % RC, 1010, 555, 44, GRN), ('q7', 'whole secret', 'corners make zeros', 1010, 635, 46, YEL),
 ('r1', None, 'Lasso meets the twins', 480, 190, 50, YEL), ('r2', 'keeps', 'keeps one', 1030, 300, 50, GRN), ('r2', 'throws', 'drops the other', 1030, 370, 50, RED), ('r4', 'a rope', 'rope: remove junk', 1030, 480, 44, ORG), ('r4', 'a leash', 'leash: keep twins', 1030, 540, 44, CYAN), ('r4', 'elastic', 'ELASTIC NET', 1030, 630, 64, YEL),
 ('s1', 'from the top', 'rope on top', 1020, 230, 46, ORG), ('s1', 'to the bottom', 'leash below', 1020, 300, 46, CYAN), ('s3', 'lasso.', 'L2 = 0 -> Lasso', 960, 270, 52, ORG), ('s3', 'ridge.', 'L1 = 0 -> Ridge', 960, 350, 52, CYAN), ('s3', 'plain', 'both 0 -> plain', 960, 430, 52, CH), ('s4', None, 'one model, different hats', 700, 600, 56, YEL),
 ('s5', 'lasso gave', 'Lasso: %.1f and 0' % D.EL[0], 530, 200, 48, ORG), ('s5', 'elastic net', 'Elastic Net: %.2f and %.2f' % tuple(D.EE), 530, 270, 48, GRN),
 ('t2', 'can go wild', 'zero: wild', 1020, 230, 46, RED), ('t2', 'crushed', 'huge: lazy', 1020, 330, 46, RED), ('t2', 'in between', 'somewhere here', 1020, 430, 46, GRN), ('t3', 'average', 'average the 5', 1060, 360, 46, YEL), ('t3', 'kay fold', 'K-FOLD', 1060, 440, 60, CYAN), ('t3', 'cross', 'cross validation', 1060, 500, 42, CYAN),
 ('t5', 'one point eight', '0.01 -> %.2f' % D.CVE[0], R + 40, 250, 46, CH), ('t5', 'one point five', '0.1 -> %.2f' % D.CVE[2], R + 40, 315, 46, CH), ('t5', 'one point four', '0.3 -> %.2f' % D.CVE[3], R + 40, 380, 46, GRN), ('t5', 'two point two', '1 -> %.2f' % D.CVE[4], R + 40, 445, 46, CH), ('t6', None, 'lambda = 0.3', R + 40, 560, 60, YEL),
 ('t7', 'scale your', 'RULE 1: scale the features', 700, 250, 62, YEL), ('t7', 'metres or', 'km or metres must not matter', 700, 335, 44, CH), ('t8', None, 'RULE 2: never punish b', 700, 470, 62, YEL), ('t8', 'starting', 'b is only the starting height', 700, 555, 44, CH),
 ('v1', 'staircase', 'tree: a staircase', R + 20, 260, 46, ORG), ('v1', 'averages', 'neighbours: an average', R + 20, 330, 44, CYAN), ('v1', 'forests', 'forests, neural networks', R + 20, 420, 42, CH), ('v1', 'reasons', 'start simple', R + 20, 540, 56, GRN),
 ('v2', None, 'LOGISTIC REGRESSION', 700, 270, 72, YEL), ('v2', 'between groups', 'picks a group, not a number', 700, 390, 52, CH), ('v2', 'spam', 'spam / not spam', 700, 490, 52, CYAN),
 ('w1', 'only decide', 'simple, multiple, polynomial = which columns go in', 700, 630, 44, CH), ('w3', 'degree nine', 'degree 9 again', R + 20, 250, 48, RED), ('w3', 'leash', '+ Ridge', R + 20, 320, 56, CYAN), ('w5', None, '4 cups -> %.1f' % D.PR9(4.)[0], R + 20, 440, 60, GRN),
 ('w7', 'work out', 'YOUR TURN', 420, 220, 60, YEL), ('w7', 'comments', 'answer in the comments', 420, 610, 44, CH), ('w7', 'leash', 'A: the leash', 1000, 300, 60, CYAN), ('w7', 'rope', 'B: the rope', 1000, 400, 60, ORG), ('w7', 'keep one', 'keep only one:', 1000, 215, 44, CH),
]
GONE = {('o1', 'minus three'): 'o3', ('o11', 'plain'): 'o13', ('o12', 'weekday'): 'o13', ('l1', 'we choose'): 'l9'}     # notes wiped before the page ends
def board(c, tg):
    ids = [p[0] for p in PAGES]; k = max([0] + [j for j, p in enumerate(ids) if tg >= T[p][0] - .3]); fn = PAGES[k][1]; merged = {'l9': 'l1', 'o10': 'o1'}; a = T[merged.get(ids[k], ids[k])][0] - .31; b = T[ids[k + 1]][0] - .3 if k + 1 < len(ids) else 1e9
    c.save(); c.rectangle(IX0, IY0, IX1 - IX0, IY1 - IY0); c.clip()
    if fn: fn(c, tg)
    for i, w, s, x, y, z, col in NOTES:
        t = at(i, w) if w else T[i][0] + .1
        if a <= t < b and tg > t and not ((i, w) in GONE and tg > T[GONE[i, w]][0] - .1): chalk(c, s, x, y, z, appear(tg, t, .35), col, maxw=2 * min(x - IX0, IX1 - x) - 16)
    c.restore()
