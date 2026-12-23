"""
pages.py - the chalkboard, one page per idea.  page = (first line id, picture or None, table or None, notes)
note = (line id, cue word or None, text, colour): it is written when that word is spoken; the teacher points at it or the robot writes it.
"""
import numpy as np, engine as E
from engine import *
from toolkit import *
from tools import axes, curve, pts, ticks, GRN, GREY, ORG
import tools, motion as M, props as PR, data as D, dogs as DG
BOARD = (132, 122, 1268, 678); FULLA = (155, 140, 1245, 664); PICA = (145, 138, 700, 668); WORDA = (722, 142, 1252, 664)
SH = T = None; HAS = set(); pc = D.pc
def bind(show): global SH, T; SH, T = show, show.T; HAS.update(T); tools.bind(show)
import script
def at(i, w=None): return SH.at(i, script.cue(w.lower())) if w else T[i][0]
def ap(i, w=None, d=.45): return appear(E.TNOW, at(i, w) + (0 if w else .1), d)
def cue(i, w=None): return E.TNOW - at(i, w)
def P_(A, xr, yr, l=85, t=50, r=20, b=85): return Plot(A[0] + l, A[1] + t, A[2] - r, A[3] - b, xr, yr)
def ring(c, x, y, col=RED, r=16): c.new_path(); c.arc(x, y, r + 4 * math.sin(E.TNOW * 7), 0, 7); fs(c, col, 4)
def mid(A): return (A[0] + A[2]) / 2, (A[1] + A[3]) / 2
def arrow(c, x0, y0, x1, y1, a=1.0, col=CH, lw=7):
    if a <= .02: return
    x, y = lerp(x0, x1, a), lerp(y0, y1, a); g = math.atan2(y1 - y0, x1 - x0); line(c, x0, y0, x, y, lw, col)
    for s in (-.5, .5): line(c, x, y, x - 22 * math.cos(g + s), y - 22 * math.sin(g + s), lw, col)
def cell(c, x, y, w, s, col='#2c4a3a', ink=CH, a=1.0, h=None, size=None):
    if a > .02: c.new_path(); c.rectangle(x, y, w, h or w); c.set_source_rgba(*(rgb(col) if isinstance(col, str) else col), a); c.fill_preserve(); c.set_source_rgba(*CH, .6 * a); c.set_line_width(3); c.stroke(); s != '' and chalk(c, s, x + w / 2, y + (h or w) * .5 + (size or w * .4) * .34, size or w * .4, a, ink, maxw=w - 8)
def hbars(c, A, rows, top=100., lab=330, unit='%', y0=None, rh=None):
    """rows: (label, value, t or None, colour)"""
    n = len(rows); rh = rh or (A[3] - A[1] - 20) / n; x0 = A[0] + lab; w = A[2] - x0 - 130; y0 = y0 or A[1] + 10
    for k, (nm, v, t, col) in enumerate(rows):
        u = 9 if t is None else E.TNOW - t
        if u <= 0: continue
        y = y0 + k * rh; g = ease(u / .9); z = min(52, rh * .5); chalk(c, nm, x0 - 18, y + rh * .5 + z * .33, z, 1, CH, 'r', maxw=lab - 24); c.new_path(); c.rectangle(x0, y + rh * .16, max(3, w * v / top * g), rh * .66); fs(c, col, 4); chalk(c, '%.0f%s' % (v * g, unit), x0 + w * v / top * g + 16, y + rh * .5 + z * .33, z, 1, YEL, 'l')
def head_(c, A, s, a=1.0, col=YEL): chalk(c, s, (A[0] + A[2]) / 2, A[1] + 52, 58, a, col, maxw=A[2] - A[0])
# ------------------------------------------------------------------ intro
def proof(c, A, tg):
    x, y = mid(A); PR.plate(c, x, A[1] + 95, '90% on the exam', cue('h4', 'ninety percent'), 62, '#8fe0a0'); DG.flower(c, x, A[1] + 270, .95); PR.plate(c, x, A[3] - 60, 'Chihuahua, 66%', cue('h4', 'called a flower'), 58, '#ff9d8f')
def timeline_(c, A, tg):
    A = FULLA; x0, x1, y = A[0] + 40, A[2] - 40, A[1] + 250; a = ap('h7', None, .8); n = 8; W_ = (x1 - x0) / n; k = M.keys(tg, [(at('h7'), 0), (at('h7', 'jump'), 1.2), (at('h7', 'jump') + .7, 4.4), (T['h7'][1], 4.9)])
    chalk(c, 'the video timeline', 700, A[1] + 110, 72, a, YEL); [(c.new_path(), c.rectangle(x0 + q * W_, y, (W_ - 8) * a, 26), fill(c, rgb('#e8503a') if q + 1 <= k else CH, .95)) for q in range(n)]; PR.C(c, x0 + k * W_, y + 13, 22, '#e8503a', 5); chalk(c, 'jump to any chapter', 700, y + 115, 56, ap('h7', 'jump'), CH)
    q = ap('h7', 'the link'); chalk(c, 'photos: link in the description', 700, y + 225, 62, q, GRN)
# ------------------------------------------------------------------ what is deep learning
def is_dog(c, A, tg):
    x, y = mid(A); b = A[3] - 40
    if tg < at('a3', 'table'): DG.sit(c, x, b, 1.15, 'beagle', mouth=.5)
    elif tg < at('a5', "it's a"):
        PR.R(c, x - 190, b - 250, 380, 34, 6, '#a56a3e', 6); [PR.R(c, x + q - 14, b - 216, 28, 210, 4, '#a56a3e', 6) for q in (-160, 160)]; PR.R(c, x + 60, b - 258, 92, 150 + 8 * math.sin(tg * 3), 6, '#e0709a', 5); [line(c, x + 64, b - 180 + q, x + 148, b - 180 + q, 5, rgb('#ffffff')) for q in (0, 22)]
    else: PR.R(c, x - 220, b - 250, 440, 210, 10, '#b9733a', 6); [line(c, x - 216 + q * 18, b - 40, x - 216 + q * 18, b - 14, 6, rgb('#b9733a')) for q in range(25)]; PR.R(c, x - 180, b - 215, 360, 140, 8, '#8a4d22', 4); [line(c, x - 200 + (q * 53) % 400, b - 240 + (q * 37) % 190, x - 194 + (q * 53) % 400, b - 224 + (q * 37) % 190, 4, rgb('#5a3014')) for q in range(46)]
def flows(c, A, tg):
    A = FULLA
    for r, (i, nm, q) in enumerate((('a6', 'the old way', (('a person', 'RULES', '#ff9d8f'), ('the machine', 'COMPUTER', '#d9d4c4'), ('adding up', 'ANSWER', '#8fe0a0'))), ('a7', 'machine learning', (('we give examples', 'EXAMPLES|+ ANSWERS', '#f4d35e'), ('and the machine', 'COMPUTER', '#d9d4c4'), ('finds the', 'RULES', '#8fe0a0'))))):
        y = A[1] + 165 + r * 270; chalk(c, nm, A[0] + 20, y - 92, 46, ap(i), CYAN, 'l')
        for k, (w, s, col) in enumerate(q): x = A[0] + 190 + k * 365; PR.plate(c, x, y, s, cue(i, w), 50, col); k and arrow(c, x - 218, y, x - 145, y, ap(i, w))
def sunny(c, x, y, r=40): [line(c, x + math.cos(q) * r * 1.3, y + math.sin(q) * r * 1.3, x + math.cos(q) * r * 1.75, y + math.sin(q) * r * 1.75, 7, YEL) for q in np.arange(8) * math.pi / 4 + E.TNOW * .3]; PR.C(c, x, y, r, '#f4d35e', 5)
def rainy(c, x, y): PR.cloud(c, x, y - 12, .75, 1, '#cfd8e0'); [line(c, x - 34 + q * 22, y + 30 + (E.TNOW * 60 + q * 9) % 26, x - 38 + q * 22, y + 44 + (E.TNOW * 60 + q * 9) % 26, 5, CYAN) for q in range(4)]
def neuron(c, A, tg):
    nx, ny, r = A[0] + 340, A[1] + 265, 78; late = tg > at('b9') - .1; rain = at('b5', 'now a rainy') < tg and not late; go = tg > at('b4') and not late; v = D.walk(0, 1) if rain else D.walk(1, 0)
    for k, (w, y, wt, cw, col) in enumerate((('sun', A[1] + 110, '+3', 'plus three', GRN), ('raining', A[1] + 420, '-4', 'minus four', RED))):
        a = ap('b1', w); a > .3 and (sunny(c, A[0] + 75, y) if k == 0 else rainy(c, A[0] + 75, y)); line(c, A[0] + 135, y, lerp(A[0] + 135, nx - r * .8, a), lerp(y, ny + (y - ny) * .3, a), 8, CH, a); chalk(c, wt, A[0] + 205, y + (16 if k == 0 else 4), 64, ap('b2', cw), col)
    PR.C(c, nx, ny, r, '#f4d35e', 7); chalk(c, '+1', nx, ny + r + 62, 52, ap('b2', 'plus one'), YEL); out = D.relu(v); blink = go and (tg > at('b6', 'minus three') if rain else tg > at('b4', 'that makes'))
    M.face(c, nx, ny, r * .7, smile=.6 if not blink or out else -.3, mouth=.7 if blink and out else 0, blink=blinking(tg, .4), lid=.5 if blink and not out else 0, skin='#f4d35e')
    arrow(c, nx + r + 8, ny, nx + r + 72, ny, 1); blink and chalk(c, '%d' % (out if tg > at('b7', "it says") or not rain else v), nx + r + 106, ny + 30, 92, 1, GRN if out else RED)
    if late: chalk(c, 'weights', A[0] + 150, ny + 16, 46, ap('b9', 'weights'), YEL)
WALK = ((1.15, 1.1, 1.1), [[('b3', None, '', GREY), ('b3', 'sunny', 'sunny day', YEL), ('b5', 'a rainy', 'rainy day', CYAN)], [('b4', None, 'sun x 3', CH), ('b4', 'three.', '1 x 3 = 3', GRN), ('b6', 'zero', '0', CH)], [('b4', 'rain', 'rain x -4', CH), ('b4', 'zero.', '0', CH), ('b6', 'minus four.', '1 x -4 = -4', RED)], [('b4', 'plus my', 'start', CH), ('b4', 'plus my', '+1', CH), ('b6', 'plus my', '+1', CH)],
  [('b4', 'that makes', 'total', YEL), ('b4', 'that makes', '4', GRN), ('b6', 'minus three', '-3', RED)], [('b7', 'it says', 'it says', YEL), ('b8', 'shout', '4!', GRN), ('b8', 'nothing', '0', RED)]], [])
NET = (4, 6, 6, 4)
def network(c, A, tg):
    A = FULLA; xs = [A[0] + 130 + k * 270 for k in range(4)]; ys = [[A[1] + 200 + (j - (n - 1) / 2) * 66 for j in range(n)] for n in NET]; cu = [ap('b10', 'put several'), ap('b10', 'put several'), ap('b10', 'then a second'), ap('b10', 'and a third')]; beat = (tg * 1.1) % 4
    for k in range(3):
        a = cu[k + 1]
        if a > 0: [line(c, xs[k], y0, lerp(xs[k], xs[k + 1], a), lerp(y0, y1, a), 2.5, YEL if 0 < beat - k < 1 and (i * 7 + j * 3 + int(tg * 1.1)) % 5 < 2 else CH, .75 if 0 < beat - k < 1 and (i * 7 + j * 3 + int(tg * 1.1)) % 5 < 2 else .28) for i, y0 in enumerate(ys[k]) for j, y1 in enumerate(ys[k + 1])]
    for k in range(4):
        for j, y in enumerate(ys[k]): cu[k] > .2 and PR.C(c, xs[k], y, 24, ('#9ad1d4', '#f4d35e', '#f2a03a', '#8fe0a0')[k], 5)
    for k, (w, s) in enumerate(((None, 'photo'), ('small edges', 'edges'), ('an ear', 'ears, eyes'), ('a pug', '"a pug!"'))): chalk(c, s, xs[k], A[1] + 432, 48, ap('b12', w), CH if k == 0 else YEL)
    chalk(c, 'DEEP = many layers', 700, A[3] - 6, 52, ap('b13', 'many layers'), GRN)
# ------------------------------------------------------------------ learning
def bowl(c, A, tg):
    n = 0 if tg < T['c4'][0] else 3 if tg < T['c6'][0] else 9 if tg < T['c8'][0] else 6; b = A[3] - 40; DG.sit(c, A[0] + 160, b, .95, 'beagle' if n != 9 else 'pug', mouth=.7 if n in (6, 9) else 0, gaze=(.8, .5)); x = A[0] + 405; PR.PG(c, [(x - 105, b - 66), (x + 105, b - 66), (x + 80, b), (x - 80, b)], '#c8463c', 6); t0 = {0: 0, 3: T['c4'][0], 9: T['c6'][0], 6: T['c8'][0]}[n]
    for k in range(n): u = tg - t0 - k * .1; u > 0 and (PR.R(c, x - 88 + (k % 3) * 60, b - 118 - (k // 3) * 54 - 200 * max(0, .3 - u), 54, 48, 8, '#e0a850' if k < 6 else '#ff9d8f', 4))
    chalk(c, 'needs 6 cups', (A[0] + A[2]) / 2, A[1] + 48, 56, ap('c3', 'six'), YEL)
TRY = ((1.1, 1.3, 1, 1.3), [[('c3', 'the guess', 'weight', GREY), ('c3', 'the guess', 'x size 3', GREY), ('c3', 'six', 'needs', GREY), ('c4', "i'm three", 'miss', GREY)], [('c3', 'starts at', '1', CYAN), ('c4', 'i guess', '3', CH), ('c4', 'needs', '6', YEL), ('c4', "i'm three", '3 short', RED)], [('c5', 'try', '3', CYAN), ('c6', 'nine', '9', CH), ('c6', 'nine', '6', YEL), ('c6', "it's three", '3 over', RED)], [('c7', 'try', '2', CYAN), ('c8', 'six', '6', CH), ('c8', 'six', '6', YEL), ('c8', 'nothing', '0', GRN)]], [])
def loop(c, A, tg):
    cx, cy = mid(A); cy += 15; R = 185
    for k, (s, w, col) in enumerate((('GUESS', 'guess.', '#f4d35e'), ('MEASURE', 'measure', '#ff8a7a'), ('NUDGE', 'nudge the', '#9ad1d4'))):
        a = -math.pi / 2 + k * 2 * math.pi / 3; b = a + 2 * math.pi / 3
        if ap('c9', w) > .5: c.new_path(); c.arc(cx, cy, R, a + .35, b - .35); c.set_source_rgb(*CH); c.set_line_width(7); c.stroke(); PR.C(c, cx + R * math.cos(b - .35), cy + R * math.sin(b - .35), 12, '#ffffff', 3)
        PR.plate(c, cx + R * .9 * math.cos(a), cy + R * math.sin(a), s, cue('c9', w), 46, col)
# ------------------------------------------------------------------ the project
def ask(c, A, tg): DG.card(c, mid(A)[0], mid(A)[1] - 20, 330, 'husky', cue('d1', 'a photo'), label=' '); chalk(c, 'husky!' if tg > at('d1', 'it tells') else '?', mid(A)[0], mid(A)[1] + 148, 56, 1, INK)
PX = DG.pixels('beagle'); G12 = np.array([[PX[int((r + .5) * 160 / 10), int((q + .5) * 160 / 10)].mean() for q in range(10)] for r in range(10)]).astype(int)
def zoom(c, A, tg):
    k = ap('d9', 'grid', .8); w = 500; x0, y0 = A[0] + 28, A[1] + 12; DG.picture(c, 'px', PX, x0, y0, w, True); s = w / 10
    if k > 0:
        for r in range(10):
            for q in range(10):
                if (r + q) / 18 > k * 1.2: continue
                v = G12[r, q]; c.new_path(); c.rectangle(x0 + q * s, y0 + r * s, s, s); fill(c, (v / 255,) * 3); c.rectangle(x0 + q * s, y0 + r * s, s, s); c.set_source_rgb(.3, .4, .36); c.set_line_width(1.5); c.stroke(); ap('d9', 'is a number') > .4 and chalk(c, '%d' % v, x0 + (q + .5) * s, y0 + r * s + 33, 24, 1, INK if v > 120 else CH)
def rgb3(c, A, tg):
    for k, (w, nm) in enumerate((('for blue', 'blue'), ('for green', 'green'), ('for red', 'red'))):
        a = ap('d10', w); x, y = A[0] + 190 - k * 75, A[1] + 30 + k * 80
        if a > .1: z = np.zeros_like(PX); z[:, :, 2 - k] = PX[:, :, 2 - k]; PR.R(c, x - 8, y - 8, 306, 306, 4, '#fffdf6', 4); DG.picture(c, 'ch%d' % k, z, x, y, 290, True); chalk(c, nm, x + 278, y + 36, 40, a, (1, 1, 1), 'r')
def nose(c, A, tg, i5='e5', i6='e6'):
    A = FULLA; w = 150; x0 = 700 - 3 * w
    for r, (row, a, lab) in enumerate(((D.NOSE, ap('e5', 'row of') if i5 == 'e5' else 1, 'photo 1'), (D.NOSE2, ap('e5', 'moves one') if i5 == 'e5' else 1, 'the dog moved 1 step'))):
        y = A[1] + 78 + r * 235; chalk(c, lab, x0, y - 18, 44, a, GREY, 'l')
        for k, v in enumerate(row): cell(c, x0 + k * w, y, w - 8, '%d' % v, (v / 255,) * 3, INK if v > 120 else YEL, a, 110, 54); r == 0 and chalk(c, 'box %d' % (k + 1), x0 + k * w + 70, y + 150, 34, a, GREY)
    if i5 == 'e5' and tg > at('e6'): arrow(c, x0 + 2.5 * w, A[1] + 240, x0 + 3.45 * w, A[1] + 302, ap('e6'), RED)
    chalk(c, 'same nose, different box', 700, A[3] - 8, 52, ap('e6', 'same') if i5 == 'e5' else 1, RED)
def classic(c, A, tg): hbars(c, (FULLA[0], FULLA[1] + 70, FULLA[2], FULLA[3] - 10), [(nm, 100 * v, at('e8', w), col) for (nm, v), w, col in zip(D.BASE, ('twelve', 'seventeen', 'twenty five', 'twenty eight'), (GREY, CYAN, CYAN, ORG))], 100, 390); chalk(c, 'photos named correctly', 700, FULLA[1] + 46, 50, ap('e8', 'same ten'), YEL)
# ------------------------------------------------------------------ circles
OR, BL = RIPE, UNRIPE
def cp(A): s = min(A[2] - A[0] - 20, A[3] - A[1] - 20); x, y = mid(A); return Plot(x - s / 2, y - s / 2, x + s / 2, y + s / 2, (-1.6, 1.6), (-1.6, 1.6))
def cdots(c, P, t0=None, a=1.0, r=7):
    for k, (p, l) in enumerate(zip(D.X, D.Y)):
        u = 9 if t0 is None else E.TNOW - t0 - k * .006
        if u > 0: c.new_path(); c.arc(P.X(p[0]), P.Y(p[1]), r * min(1, u * 5), 0, 7); fs(c, OR if l else BL, 2, a)
def cmap(name, t=None):
    def pic(c, A, tg):
        P = cp(A); k = 1 if t is None else clamp((tg - at(*t)) / 1.0); g = D.grid(name); DG_ = np.zeros(g.shape + (3,), np.uint8); col = np.array([[int(255 * q) for q in (OR if v else BL)] for v in (0, 1)])
        q = np.clip(g, 0, 1)[..., None]; s = np.abs(q - .5) * 2; base = np.array([int(255 * z) for z in GREENB]); m = np.where(q >= .5, col[1], col[0]); DG_[:] = base * (1 - .25 - .45 * s) + m * (.25 + .45 * s)
        c.save(); c.rectangle(P.b[0], P.b[1], (P.b[2] - P.b[0]) * k, P.b[3] - P.b[1]); c.clip(); DG.picture(c, 'map' + name, DG_, P.b[0], P.b[1], P.b[2] - P.b[0], True); c.restore(); cdots(c, P)
    return pic
def circ0(c, A, tg): P = cp(A); cdots(c, P, at('f2'))
def tryline(c, A, tg):
    P = cp(A); cdots(c, P); u = max(0, tg - at('f4', 'one straight')); on = ap('f4', 'one straight')
    if on <= 0: return
    th = .5 + 1.1 * math.sin(u * .9); off = .75 * math.sin(u * 1.4); dx, dy = math.cos(th), math.sin(th); c.save(); c.rectangle(P.b[0], P.b[1], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.clip(); f = lambda s, n: (P.X(dx * s - dy * n), P.Y(dy * s + dx * n))
    for n, col in ((3, BL), (-3, OR)): PR.PG; c.new_path(); poly(c, [f(-4, off), f(4, off), f(4, off + n), f(-4, off + n)]); fill(c, col, .22)
    line(c, *f(-4, off), *f(4, off), 9, CH); c.restore()
TIMES = ((1.2, 1.2, 1.2), [[('f11', 'i put', 'put in', GREY), ('f11', 'multiplies by two', 'layer 1: x 2', CYAN), ('f11', 'multiplies by three', 'layer 2: x 3', ORG)], [('f11', 'a one', '1', CH), ('f12', 'is two', '2', CYAN), ('f12', 'is six', '6', ORG)], [('f13', 'a five', '5', CH), ('f14', None, '10', CYAN), ('f14', 'thirty', '30', ORG)]], [[('f14', 'times six', 'just x 6', RED)], [('f15', 'two straight', 'straight + straight = straight', YEL)]])
def reluf(c, A, tg):
    P = P_(A, (-3, 3), (-.6, 3), 40, 40, 30, 70); line(c, P.b[0], P.Y(0), P.b[2], P.Y(0), 3, GREY); line(c, P.X(0), P.b[1], P.X(0), P.b[3], 3, GREY); [chalk(c, '%d' % v, P.X(v), P.Y(0) + 44, 34, 1, GREY) for v in (-2, 2)]; k1, k2 = ap('f17', 'below', 1.0), ap('f17', 'above', 1.0); line(c, P.X(-3), P.Y(0), lerp(P.X(-3), P.X(0), k1), P.Y(0), 12, RED, k1); k2 > 0 and line(c, P.X(0), P.Y(0), lerp(P.X(0), P.X(3), k2), lerp(P.Y(0), P.Y(3), k2), 12, GRN); ap('f17', 'one bend') > .3 and ring(c, P.X(0), P.Y(0), YEL, 18)
# ------------------------------------------------------------------ bending by hand
def three(c, A, tg):
    A = FULLA; y = A[1] + 250; X = lambda v: 700 + v * 190; line(c, X(-2.7), y, X(2.7), y, 6, CH, ap('g1'))
    for v, w, col in ((-2, 'blue at minus', BL), (0, 'orange at zero', OR), (2, 'and blue at', BL)): u = cue('g1', w); u > 0 and (c.new_path(), c.arc(X(v), y, 38 * PR.sp(u), 0, 7), fs(c, col, 5), chalk(c, '%d' % v, X(v), y + 100, 60, 1))
    x = M.keys(tg, [(at('g1', 'find one'), -1), (at('g2'), -1), (at('g2', 'here? the'), 1), (at('g2', "it can't"), 1), (T['g2'][1], .4)]); cue('g1', 'find one') > 0 and line(c, X(x), y - 150, X(x), y + 130, 10, RED)
    chalk(c, 'one cut?', 700, A[1] + 70, 62, ap('g1', 'find one'), YEL); chalk(c, "can't be done", 700, A[3] - 30, 62, ap('g2', "it can't"), RED)
TWO = ((1.7, 1, 1, 1), [[('g3', None, 'the dot', GREY), ('g3', None, '-2', BL), ('g3', None, '0', OR), ('g3', None, '+2', BL)], [('g3', 'the first', 'neuron 1', CYAN), ('g4', 'so zero', '0', CH), ('g4', 'stays', '0', CH), ('g4', 'gives two', '2', CH)], [('g5', None, 'neuron 2 (flip)', ORG), ('g6', 'becomes two', '2', CH), ('g6', 'zero is', '0', CH), ('g6', 'silent', '0', CH)], [('g7', 'add', 'added up', YEL), ('g8', None, '2', BL), ('g8', 'orange', '0', OR), ('g8', 'and blue', '2', BL)]], [])
def folded(c, A, tg):
    P = P_(A, (-2.8, 2.8), (-.4, 2.8), 60, 30, 20, 60); k = clamp(cue('g11', 'folded') / 1.4) if tg > at('g11') else 1; k = M.inout(k) if tg > at('g11', 'folded') else (0 if tg > at('g11') + .1 else 1); f = lambda v: abs(v) * k; line(c, P.b[0], P.Y(0), P.b[2], P.Y(0), 3, GREY)
    [line(c, P.X(s * 2.6), P.Y(f(2.6)), P.X(0), P.Y(0), 9, CH) for s in (-1, 1)]; [(c.new_path(), c.arc(P.X(v), P.Y(f(v)), 30, 0, 7), fs(c, col, 5)) for v, col in ((-2, BL), (0, OR), (2, BL))]; a = ap('g10'); line(c, P.b[0], P.Y(1), lerp(P.b[0], P.b[2], a), P.Y(1), 9, GRN, a * (k > .7)); a > .5 and k > .7 and chalk(c, '1', P.b[0] - 24, P.Y(1) + 16, 48, 1, GRN)
def tangled(c, A, tg):
    r = np.random.default_rng(4); k = M.inout(clamp(cue('j15', 'keep bending') / 2.2)); x, y = mid(A)
    for j in range(26): kd = ('husky', 'pug')[j % 2]; q = r.uniform(-1, 1, 2); a0 = (x + q[0] * 230, y + q[1] * 210); tgt = (x + (-1 if j % 2 else 1) * (125 + 45 * q[0]) , y + q[1] * 210); DG.head(c, lerp(a0[0], tgt[0], k) + 4 * math.sin(tg * 2 + j), lerp(a0[1], tgt[1], k), .3, kd)
    cue('j15', 'simple cuts') > 0 and line(c, x, A[1] + 10, x, lerp(A[1] + 10, A[3] - 10, ap('j15', 'simple cuts', .8)), 10, GRN)
# ------------------------------------------------------------------ windows
def slide(c, A, tg):
    A = FULLA; w = 150; x0 = 700 - 3 * w; y = A[1] + 120; chalk(c, 'pixels', x0, y - 20, 40, ap('m4', 'row of'), GREY, 'l')
    for k, v in enumerate(D.ROW): cell(c, x0 + k * w, y, w - 8, '%d' % v, (.12, .12, .14) if v == 0 else (.93, .93, .86), CH if v == 0 else INK, ap('m4', 'three dark' if k < 3 else 'three bright'), 100, 62)
    p = M.keys(tg, [(at('m4'), 0), (at('m7'), 0), (at('m7') + .6, 1), (at('m9'), 1), (at('m9') + .6, 2), (at('m11'), 2), (at('m11') + .6, 3), (at('m13', 'zero in the dark'), 3), (at('m13', 'zero in the bright'), 0), (at('m13', 'nine exactly'), 3), (at('m13', 'nine exactly') + .5, 1)]); a = ap('m4', 'my window')
    if a > 0: X = x0 + p * w; [cell(c, X + q * w, y + 130, w - 8, '%+d' % v if v else '0', '#a8702a', CH, a, 84, 54) for q, v in enumerate(D.WIN)]; c.new_path(); rr(c, X - 12, y - 12, 3 * w + 14, 238, 16); c.set_source_rgba(*YEL, a); c.set_line_width(8); c.stroke()
    chalk(c, 'answers', x0, y + 300, 40, ap('m6'), GREY, 'l')
    for k, (i, wd) in enumerate((('m6', 'i get'), ('m8', 'nine!'), ('m10', "it's nine"), ('m12', "that's"))): cell(c, x0 + (k + 1) * w, y + 315, w - 8, '%d' % D.SLIDE[k], '#2c4a3a' if D.SLIDE[k] == 0 else '#2f8f55', CH if D.SLIDE[k] == 0 else YEL, ap(i, wd), 84, 62)
    chalk(c, '<- EDGE!', x0 + 5 * w + 100, y + 378, 60, ap('m14'), GRN)
EDGE = DG.edges(PX); PX2 = DG.pixels('beagle', shift=26); EDGE2 = DG.edges(PX2)
def conv(c, A, tg):
    A = FULLA; moved = tg > at('m16', 'moves') ; w = 400; y = A[1] + 30; a = ap('m15', 'a cartoon'); b = ap('m15', 'only the', 1.2)
    if a > .2: DG.picture(c, 'cv1' if moved else 'px', PX2 if moved else PX, A[0] + 80, y, w, True); arrow(c, A[0] + 500, y + 200, A[0] + 590, y + 200, a); c.save(); c.rectangle(A[0] + 610, y, w * b, w); c.clip(); DG.picture(c, 'cv3' if moved else 'cv2', EDGE2 if moved else EDGE, A[0] + 610, y, w, True); c.restore(); u = (tg * .35) % 1; b >= 1 or (c.new_path(), c.rectangle(A[0] + 80 + w * b - 20, y, 26, w), c.set_source_rgb(*YEL), c.set_line_width(6), c.stroke())
    elif tg > at('m15'): [cell(c, 545 + q * 105, A[1] + 95 + r * 105, 98, '%+d' % v if v else '0', '#a8702a', CH, ap('m15', 'three by three')) for r in range(3) for q, v in enumerate(D.WIN)]
    chalk(c, 'CONVOLUTION' if not moved else 'the dog moved, the window still finds it', 700, A[3] - 22, 60, ap('m15', 'convolution'), YEL)
def pool(c, A, tg):
    A = FULLA; s = 150; x, y = A[0] + 160, A[1] + 100
    for k, (v, w) in enumerate(((1, 'one'), (9, 'nine'), (3, 'three'), (2, 'two.'))): cell(c, x + (k % 2) * s, y + (k // 2) * s, s - 8, '%d' % v, '#2f8f55' if v == 9 and tg > at('m19') else '#2c4a3a', YEL if v == 9 else CH, ap('m18', w), None, 84)
    arrow(c, x + 350, y + 145, x + 480, y + 145, ap('m19')); cell(c, x + 530, y + 70, s, '9', '#2f8f55', YEL, ap('m19'), None, 92); chalk(c, 'POOLING: keep the biggest', 700, A[3] - 20, 60, ap('m20', 'pooling'), YEL); chalk(c, 'half as wide, half as high', x + 605, y + 290, 42, ap('m20', 'half'), CH, maxw=420)
def parts(c, A, tg):
    A = FULLA; w = 235
    for k, (wd, s) in enumerate((('first windows', 'edges'), ('corners', 'corners, fur'), ('an eye', 'eye, snout, ear'), ('nobody', 'a dog!'))):
        u = cue('m21', wd); x = A[0] + 140 + k * 271; y = A[1] + 205
        if u <= 0: continue
        with PR.at(c, x, y, PR.sp(u) or .001):
            PR.R(c, -w / 2, -w / 2, w, w, 10, '#24433a', 5); c.rectangle(-w / 2 + 4, -w / 2 + 4, w - 8, w - 8); c.clip()
            if k == 0: [line(c, *q, 10, CH) for q in ((-80, -70, -80, 70), (-40, 60, 20, -60), (30, 50, 100, 50), (60, -70, 95, -20))]
            elif k == 1: line(c, -85, 30, -50, -50, 9, CH); line(c, -50, -50, -10, 30, 9, CH); [line(c, 20 + q * 15, -60 + (q % 2) * 12, 10 + q * 15, 60 + (q % 3) * 10, 5, ORG) for q in range(6)]
            elif k == 2: PR.C(c, -55, -45, 26, '#ffffff', 4); PR.C(c, -55, -45, 13, '#231a16', 1); PR.EL(c, 45, 45, 50, 36, '#f6e3c8', 4); PR.EL(c, 45, 25, 18, 13, '#0f0c0b', 2); PR.PG(c, [(20, -20), (60, -95), (85, -15)], '#8a4d22', 5); PR.EL(c, -60, 55, 22, 38, '#8a4d22', 4)
            else: DG.head(c, 0, 8, .95, 'beagle', mouth=.5)
        chalk(c, s, x, y + 180, 44, 1, YEL if k < 3 else GRN); k and arrow(c, x - 150, y, x - 124, y, 1, GREY)
    chalk(c, 'C N N  =  convolutional neural network', 700, A[3] - 24, 56, ap('m22', 'convolutional'), CYAN)
# ------------------------------------------------------------------ the photos and the piles
def folder(c, x, y, s, col='#f4d35e', a=1.0, size=44, k=1.0): a > .1 and (PR.R(c, x, y - 30, 26, 12, 3, col, 3), PR.R(c, x, y - 22, 58, 38, 5, col, 4), chalk(c, s, x + 76, y + 13, size, a, CH, 'l'))
def piles(c, A, tg):
    A = FULLA; b = A[3] - 120
    for k, (n, w, s, p, col, nw) in enumerate(((1043, 'the big one', 'TRAIN', '70%', '#8fe0a0', 'one thousand'), (223, 'the second', 'VALIDATION', '15%', '#f4d35e', 'two hundred and twenty'), (230, 'the third', 'TEST', '15%', '#ff9d8f', 'two hundred and thirty'))):
        i = ('o4', 'o5', 'o6')[k]; u = tg - at(i, w); x = A[0] + 190 + k * 355; m = int(n / 40)
        if u > 0: [PR.R(c, x - 95 + 7 * math.sin(j * 2.3), b - 13 * (j + 1), 190, 16, 3, col, 3) for j in range(int(m * clamp(u / .8)))]; chalk(c, s, x, b + 48, 52, ap(i, w), CH); chalk(c, p, x, b - 13 * m - 22, 52, ap(i, w), CH); k == 2 and tg > at('o6', 'safe') and PR.pop(c, cue('o6', 'safe'), x, b - 150 - 40, PR.i_lock, .7)
        chalk(c, format(n, ','), x, b + 106, 60, ap('o7', nw), YEL)
# ------------------------------------------------------------------ the first network
def shapes(c, A, tg):
    A = FULLA; y = A[1] + 235
    for k, (i, w, z, d, s, n, col) in enumerate((('p2', None, 200, 3, '160 x 160', '3 colours', '#9fd0e8'), ('p3', 'sixteen', 140, 5, '79 x 79', '16 windows', '#f4d35e'), ('p3', 'thirty two', 98, 8, '38 x 38', '32 windows', '#f2a03a'), ('p3', 'sixty four', 66, 12, '18 x 18', '64 windows', '#ff8a7a'))):
        a = ap(i, w); x = A[0] + 125 + (0, 245, 440, 605)[k]
        if a > .1:
            for j in range(d): o = (d - 1 - j) * 8; PR.R(c, x - z / 2 + o - d * 4, y - z / 2 - o + d * 4, z * a, z, 4, col, 3)
            k == 0 and DG.picture(c, 'px', PX, x - z / 2 - 12, y - z / 2 + 12, z, True); chalk(c, s, x, y + 170, 42, a, CH); chalk(c, n, x, y + 220, 40, a, YEL)
    a = ap('p6', 'one long row'); X = A[0] + 900; a > .1 and [c.rectangle(X - 12, y - 170 + j * 14, 24, 11) or fill(c, CYAN, a) for j in range(24)]; chalk(c, 'one row', X, y + 220, 38, a, CYAN); a = ap('p6', 'the last layer'); a > .1 and [PR.C(c, X + 130, y - 160 + j * 36, 14, '#8fe0a0', 3) for j in range(10)]; chalk(c, '10 breeds', X + 128, y + 260, 40, a, GRN); chalk(c, 'ReLU' , X + 64, y - 190, 36, ap('p6', 'ray loo'), GREY)
    chalk(c, 'less WHERE, more WHAT', 560, A[3] - 8, 50, ap('p5', 'less and'), YEL)
def soft(c, A, tg): hbars(c, (A[0], A[1] + 10, A[2], A[3] - 70), [(n, 100 * v, at('p7', 'percentages'), GRN if k == 0 else GREY) for k, (n, v) in enumerate([(D.NICE[n], v) for n, v in D.AF['app'][:2]] + [('8 others', 1 - sum(v for _, v in D.AF['app'][:2]))])], 100, 190); chalk(c, 'always 100% together', mid(A)[0], A[3] - 12, 50, ap('p7', 'always add'), YEL)
LOSS = ((1.4, 1), [[('q2', 'how sure', 'sure of the right breed', GREY), ('q2', 'the loss is tiny', 'loss', GREY)], [('q2', 'ninety', '90%', GRN), ('q2', 'zero point', '%.1f' % D.loss(.9), GRN)], [('q2', 'ten percent', '10%', ORG), ('q2', 'two point', '%.1f' % D.loss(.1), ORG)], [('q2', 'one percent', '1%', RED), ('q2', 'four point', '%.1f' % D.loss(.01), RED)]], [[('q4', None, '10 breeds, no idea = 10% = 2.3', YEL)]])
def eax(c, P, n, ys, yl, a=1): axes(c, P, a, 'epoch', yl); ticks(c, P, range(2, n + 1, 2), ys, a)
def walkline(c, P, V, k, col):
    n = len(V); k = min(k, n - 1)
    if k < 0: return
    c.new_path(); c.move_to(P.X(1), P.Y(V[0])); [c.line_to(P.X(1 + j), P.Y(V[j])) for j in range(1, int(k) + 1)]; f = k - int(k)
    if f > 0: c.line_to(P.X(1 + k), P.Y(lerp(V[int(k)], V[int(k) + 1], f)))
    c.set_source_rgb(*col); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); [(c.new_path(), c.arc(P.X(1 + j), P.Y(V[j]), 8, 0, 7), fs(c, col, 2)) for j in range(int(k) + 1)]
def train2(c, A, tg): P = P_(A, (.5, 12.5), (0, 6), 70); eax(c, P, 12, (1, 2, 3, 4, 5), 'loss, practice exam'); k = M.keys(tg, [(at('q16', 'first it'), 0), (at('q16', 'two point zero') + .5, 1), (at('q16', 'climbs'), 2), (at('q16', 'five point') + .4, 11)]); walkline(c, P, D.SH['val_loss'], k, RED); a = ap('q16', 'remember'); [line(c, P.X(.5 + q), P.Y(2.303), P.X(.5 + q + .55), P.Y(2.303), 5, YEL, a) for q in range(12)]; chalk(c, 'no idea: 2.3', P.X(9.4), P.Y(2.303) + 44, 40, a, YEL)
# ------------------------------------------------------------------ borrowed eyes
def frozen(c, A, tg):
    x, y = mid(A); PR.R(c, x - 215, A[1] + 150, 430, 340, 18, '#9fd8ee', 7); a = ap('r4', 'freeze'); [PR.PG(c, [(x - 190 + k * 48, A[1] + 490), (x - 150 + k * 48, A[1] + 490), (x - 170 + k * 48, A[1] + 490 + (18 + (k * 13) % 26) * a)], '#dff4fb', 3) for k in range(8)]; M.face(c, x, A[1] + 305, 100, gaze=(math.sin(tg), 0), skin='#9fd8ee', blink=blinking(tg, .9)); chalk(c, 'borrowed eyes', x, A[1] + 455, 48, 1, INK)
    PR.R(c, x - 215, A[1] + 42, 430, 84, 14, '#8fe0a0', 7); chalk(c, 'new layer: 10 breeds', x, A[1] + 100, 48, 1, INK); a > .6 and PR.pop(c, cue('r4', 'freeze'), x + 170, A[1] + 200, PR.i_lock, .55)
def augm(c, A, tg):
    A = FULLA
    for k, (i, w, s) in enumerate((('r8', None, 'photo'), ('r8', 'we flip', 'flip'), ('r8', 'we turn', 'turn'), ('r8', 'we zoom', 'zoom'))):
        u = cue(i, w); x = A[0] + 145 + k * 267; y = A[1] + 215
        if u <= 0: continue
        with PR.at(c, x, y, PR.sp(u) or .001):
            PR.R(c, -118, -118, 236, 236, 6, '#fffdf6', 5); c.rectangle(-106, -106, 212, 212); c.clip(); PR.FB(c, -120, -120, 240, 240, '#a8d48f'); PR.FB(c, 40, -120, 80, 240, '#7fb0d8')
            if k == 1: c.scale(-1, 1); PR.FB(c, -120, -120, 240, 240, '#a8d48f'); PR.FB(c, 40, -120, 80, 240, '#7fb0d8')
            if k == 2: c.rotate(.3)
            if k == 3: c.scale(1.45, 1.45)
            DG.head(c, -14, 8, .78, 'pug', tilt=-.12)
        chalk(c, s, x, y + 185, 54, 1, YEL if k else CH)
    chalk(c, 'DATA AUGMENTATION', 700, A[3] - 14, 62, ap('r10', 'data'), CYAN)
def compare(c, A, tg): A = (FULLA[0], FULLA[1] + 60, FULLA[2], FULLA[3] - 80); hbars(c, A, [('our own network', 100 * D.SMALL, None, RED), ('borrowed eyes', 100 * D.BIG, None, GRN)], 100, 360); chalk(c, 'the real exam', 700, FULLA[1] + 50, 54, 1, YEL); chalk(c, '207 of 230 right', 700, FULLA[3] - 16, 60, ap('r19'), CH)
def honest(c, A, tg): x, y = mid(A); PR.R(c, x - 230, y - 190, 460, 330, 20, '#4f7fb5', 7); chalk(c, 'ImageNet', x, y - 125, 60, 1, (1, 1, 1)); PR.plate(c, x - 95, y + 20, 'Stanford|Dogs', cue('r20', 'the stanford'), 44, '#f4d35e'); PR.plate(c, x + 120, y + 20, 'MobileNet|saw this', cue('r20', 'mobile'), 40, '#9ad1d4')
# ------------------------------------------------------------------ mistakes
SHORT = {'German shepherd': 'shepherd', 'golden retriever': 'golden'}
def confusion(c, A, tg):
    A = FULLA; n = 10; s = 43; x0, y0 = A[0] + 190, A[1] + 78; k = ap('t3', 'a row', 1.0); M_ = D.CM; chalk(c, 'guess ->', x0 - 80, y0 - 24, 32, k, GREY)
    for r in range(n):
        chalk(c, SHORT.get(D.NAMES[r], D.NAMES[r]), x0 - 12, y0 + r * s + 31, 30, k, ORG if r == D.HU and tg > at('t6') else CH, 'r', maxw=172); c.save(); c.translate(x0 + r * s + 26, y0 - 8); c.rotate(-.75); chalk(c, SHORT.get(D.NAMES[r], D.NAMES[r]), 0, 0, 27, k, CH, 'l', maxw=96); c.restore()
        for q in range(n):
            if (r + q) / 18 > k: continue
            v = M_[r, q]; hot = r != q and v > 2; lit = r == q and ap('t3', 'the diagonal') > .3; col = '#d9432f' if hot else '#2f8f55' if lit else '#3f5f50' if v else '#24433a'; cell(c, x0 + q * s, y0 + r * s, s - 3, '%d' % v if v else '', col, CH, 1, None, 28)
    if tg > at('t5', 'red'): ring_ = 1; c.new_path(); c.rectangle(x0 + D.MA * s - 5, y0 + D.HU * s - 5, s + 7, s + 7); c.set_source_rgba(*YEL, .6 + .4 * math.sin(tg * 6)); c.set_line_width(7); c.stroke()
    X = x0 + n * s + 235
    if 't8' not in HAS or tg < at('t8') - .3:
        for j, (i, w, t, col) in enumerate((('t4', 'german', 'shepherd: 19 of 19', GRN), ('t4', 'labradors', 'Labrador: 25 of 25', GRN), ('t6', 'twenty seven', '27 huskies', ORG), ('t6', 'twelve', '12 called husky', GRN), ('t6', 'and fourteen', '14 called malamute', RED))): chalk(c, t, X, y0 + 60 + j * 84, 48, ap(i, w), col, maxw=410)
    else:
        for j, (i, w, t, col) in enumerate((('t8', 'fourteen', '14 of 23 mistakes', RED), ('t8', 'very good', '9 breeds: very good', GRN), ('t8', 'wrong more', 'husky: mostly wrong', ORG), ('t9', 'confusion', 'CONFUSION MATRIX', YEL))): chalk(c, t, X, y0 + 90 + j * 95, 48, ap(i, w), col, maxw=410)
def tuned(c, A, tg): A = (FULLA[0], FULLA[1] + 10, FULLA[2], FULLA[3] - 110); hbars(c, A, [('today, before', 90, None, GREY), ('today, after', 90, None, ORG), ('earlier, before', 91, at('t14', 'ninety one'), GREY), ('earlier, after', 93, at('t14', 'ninety three'), GRN)], 100, 350); chalk(c, 'worth a try, but not magic', 700, FULLA[3] - 44, 56, ap('t14', 'worth a'), YEL)
def real(c, A, tg): A = (FULLA[0], FULLA[1] + 20, FULLA[2], FULLA[3] - 130); hbars(c, A, [('our exam', 100 * D.AF['test'], at('v2', 'i got'), GRN), ('real world', 100 * D.AF['life_right'] / 152, at('v3'), ORG), ('real huskies', 100 * 5 / 17, at('v5', 'only five'), RED)], 100, 290); chalk(c, 'test your own photos, too', 700, FULLA[3] - 40, 56, ap('v6', 'always collect'), YEL)
def softflower(c, A, tg):
    tp = tg > at('v11'); Q = D.AF['china' if tp else 'flower']; rest = 1 - sum(v for _, v in Q); x = A[0] + 130; y = A[1] + 150
    if tp: PR.R(c, x - 100, y - 40, 200, 150, 4, '#c8463c', 5); [PR.PG(c, [(x - 130 + q * 18, y - 40 - q * 62), (x - 92 + q * 18, y - 92 - q * 62), (x + 92 - q * 18, y - 92 - q * 62), (x + 130 - q * 18, y - 40 - q * 62)], '#e0a63a', 5) for q in (0, 1)][0:0]; PR.PG(c, [(x - 135, y - 36), (x - 90, y - 92), (x + 90, y - 92), (x + 135, y - 36)], '#e0a63a', 5); [PR.R(c, x - 80 + q * 60, y - 30, 22, 136, 3, '#f4d35e', 4) for q in range(3)]
    else: DG.flower(c, x, y - 10, .85)
    t0 = at('v11', 'chihuahua') if tp else at('v9', 'the network has'); hbars(c, (A[0] + 10, A[1] + 290, A[2] + 50, A[3]), [(NICE2.get(n, n), 100 * v, t0, RED if k == 0 else GREY) for k, (n, v) in enumerate(list(Q[:2]) + [['others', rest + Q[2][1]]])], 100, 170)
    if tg > at('v13', 'below'): X = A[0] + 180 + (A[2] + 50 - A[0] - 10 - 170 - 130) * .8; line(c, X, A[1] + 285, X, A[3], 7, GRN); chalk(c, '80%', X, A[1] + 270, 42, 1, GRN)
NICE2 = D.NICE
def sure(c, A, tg): hbars(c, (FULLA[0], FULLA[1] + 90, FULLA[2], FULLA[3] - 120), [('always answer', 100 * D.AF['life_right'] / 152, at('v14'), ORG), ('only when sure', 100 * D.AF['life_0.8'][1] / 108, at('v14', 'eighty'), GRN)], 100, 330); chalk(c, 'real world photos', 700, FULLA[1] + 56, 54, 1, YEL); chalk(c, '108 answers, 44 times "not sure"', 700, FULLA[3] - 36, 52, ap('v14', 'for the others'), CYAN)
def elev(c, A, tg): [folder(c, A[0] + 60 + (k % 2) * 245, A[1] + 70 + (k // 2) * 78, SHORT.get(n, n), '#9ad1d4', 1, 36) for k, n in enumerate(D.ORDER)]; u = cue('v16', 'called not'); u > 0 and folder(c, A[0] + 60, A[1] + 478, 'not a dog', '#ff9d8f', 1, 58)
def broke(c, A, tg):
    two = tg > at('y7') - .1; i, w, v, s = ('y8', 'forty', D.R['bignudge'], 'big nudges') if two else ('y4', 'thirty one', D.R['norescale'], 'no rescaling')
    hbars(c, (A[0], A[1] + 80, A[2] + 30, A[3] - 60), [('before', 100 * D.BIG, None if not two else None, GRN), (s, 100 * v, at(i, w), RED)], 100, 200)
def nameerr(c, A, tg): x, y = mid(A); PR.R(c, A[0] + 20, y - 110, A[2] - A[0] - 40, 220, 12, '#fdecea', 6); chalk(c, 'NameError:', x, y - 34, 60, 1, rgb('#c8302a')); chalk(c, "name 'train' is not defined", x, y + 46, 44, 1, INK, maxw=A[2] - A[0] - 80)
def opener(c, A, tg): x, y = mid(A); PR.R(c, x - 200, y - 130, 400, 260, 16, '#141821', 7); chalk(c, '> python dog.py', x - 170, y - 70, 40, 1, GRN, 'l'); chalk(c, '???', x, y + 50, 110, .6 + .4 * math.sin(tg * 5), RED)
def browser(c, A, tg):
    A = FULLA; x0, y0, w, h = A[0] + 130, A[1] + 6, 830, 506; fl = tg > at('z8'); PR.R(c, x0, y0, w, h, 16, '#f4f1ea', 7); PR.R(c, x0, y0, w, 50, 16, '#d9d4c4', 5); [PR.C(c, x0 + 28 + k * 28, y0 + 25, 9, q, 2) for k, q in enumerate(('#ff5f56', '#ffbd2e', '#27c93f'))]; chalk(c, 'which dog is this?', x0 + w / 2, y0 + 38, 36, 1, INK)
    PR.R(c, x0 + 36, y0 + 80, 350, 390, 12, '#ffffff', 4); u = cue('z8' if fl else 'z6', 'the flower' if fl else 'a beagle')
    if u > 0: (DG.flower(c, x0 + 210, y0 + 190 - 200 * max(0, .4 - u), 1.0) if fl else DG.head(c, x0 + 210, y0 + 290 - 300 * max(0, .4 - u), 1.35, 'beagle', mouth=.6))
    else: chalk(c, 'drop a photo', x0 + 210, y0 + 285, 48, 1, GREY)
    if fl and tg > at('z9'): PR.plate(c, x0 + 605, y0 + 270, 'I am not sure', cue('z9'), 56, '#f4d35e')
    elif not fl and tg > at('z7'): [(chalk(c, n, x0 + 425, y0 + 140 + k * 115, 44, 1, INK, 'l'), PR.R(c, x0 + 425, y0 + 156 + k * 115, 370 * max(.02, v * ease(cue('z7') / .6)), 34, 5, '#57b36a' if k == 0 else '#b8b2a4', 4), chalk(c, '%.0f%%' % (100 * v), x0 + 795, y0 + 140 + k * 115, 44, 1, INK, 'r')) for k, (n, v) in enumerate([(D.NICE[n], v) for n, v in D.AF['app']])]
def all120(c, A, tg): hbars(c, (FULLA[0], FULLA[1] + 80, FULLA[2], FULLA[3] - 20), [('blind guess', 100 / 120, at('w3', 'with a blind'), GREY), ('first answer right', 100 * D.R['all']['test'][1], at('w3', 'seventy'), GRN), ('in the top five', 100 * D.R['all']['test'][2], at('w4', 'ninety'), CYAN)], 100, 360); chalk(c, '120 breeds, 17,473 photos', 700, FULLA[1] + 50, 54, ap('w3', 'one hundred'), YEL)
def yours(c, A, tg): [(folder(c, A[0] + 50, A[1] + 110 + k * 130, s, col, ap('x4', w), 54), chalk(c, '50 photos', A[0] + 400, A[1] + 126 + k * 130, 44, ap('x4', 'fifty'), YEL)) for k, (s, w, col) in enumerate((('shoes', 'shoes', '#f4d35e'), ('fruits', 'fruits', '#8fe0a0'), ('leaves', 'leaves', '#9ad1d4')))]; chalk(c, 'change the list, press run', mid(A)[0], A[3] - 34, 48, ap('x4', 'change the'), CH)
def lastflower(c, A, tg): DG.flower(c, 700, A[1] + 190, 1.6); chalk(c, 'sure? 66%', 1010, A[1] + 250, 60, ap('x8'), GREY)
# ------------------------------------------------------------------ the order
PAGES = [
 ('h1', None, None, []), ('h4', proof, None, [('h4', 'how to build', 'how to build it', YEL), ('h4', 'exactly why', 'and why it did THAT', RED)]), ('h5', None, None, [('h5', 'we start', 'start from zero', YEL), ('h5', 'jupyter', 'code along in a notebook', GRN), ('h5', 'every class', 'every class', CH), ('h5', 'every method', 'every method', CH), ('h5', 'every parameter', 'every parameter', CH)]), ('h7', timeline_, None, []),
 ('a1', is_dog, None, [('a2', None, '4 legs', CH), ('a2', 'something', 'something hanging down', CH), ('a4', 'fur', 'fur!', CH), ('a5', 'you know a', 'you KNOW it', GRN), ('a5', "can't write", "but can't write the rules", RED)]), ('a6', flows, None, []), ('a9', None, None, [('a9', 'deep', 'DEEP LEARNING', YEL), ('a9', 'many tiny', 'many tiny workers', CH), ('a9', 'neurons', '= NEURONS', GRN)]),
 ('b1', neuron, WALK, []), ('b9', neuron, None, [('b9', 'multiply', '1. multiply', CH), ('b9', 'add every', '2. add up', CH), ('b9', 'stay silent', '3. below 0? silent', CH), ('b9', 'importances', 'importance = WEIGHT', YEL)]), ('b10', network, None, []),
 ('c1', bowl, TRY, []), ('c9', loop, None, [('c9', 'a million', '1,000,000 weights', CH), ('c9', 'every one', 'all nudged at once', YEL), ('c10', 'the loss', 'miss = LOSS', RED), ('c10', 'small loss', 'small loss = nearly right', GRN)]),
 ('d1', ask, None, [('d1', 'a photo', 'photo in', YEL), ('d1', 'it tells', 'breed out', GRN)]), ('d6', None, None, [('d6', 'one,', '1  get the photos', CH), ('d6', 'two,', '2  three piles', CH), ('d6', 'three, build', '3  a network from zero', CH), ('d6', 'four', '4  borrow trained eyes', GRN), ('d6', 'five', '5  look at the mistakes', ORG), ('d6', 'six', '6  the real world', RED), ('d6', 'an app', '7  an app', YEL)]),
 ('d7', zoom, None, [('d9', 'numbers', 'it sees NUMBERS', YEL), ('d9', 'pixels', 'squares = PIXELS', CH), ('d9', 'zero for', '0 = black', CH), ('d9', 'two hundred', '255 = brightest', CH)]), ('d10', rgb3, None, [('d10', 'one hundred', '160 wide, 160 high', CH), ('d11', None, '160 x 160 x 3', YEL), ('d11', "that's", '= 76,800 numbers', GRN), ('d12', 'one word', '-> one word?', RED)]),
 ('e1', None, None, [('e1', 'pause', 'PAUSE', YEL), ('e1', 'many ways', 'why deep learning?', CH), ('e1', 'wrong choice', "it's not always right", RED)]), ('e3', None, None, [('e3', None, '1. rules by hand', CH), ('e3', 'is out', 'endless. OUT.', RED), ('e4', 'second', '2. classic model', CH), ('e4', 'all the pixel', 'gets all the pixel numbers', YEL)]), ('e5', nose, None, []), ('e8', classic, None, []),
 ('e10', None, None, [('e10', 'nobody', 'nobody told them what to look for', RED), ('e10', 'edges', 'edges, ears, a nose', CH), ('e11', 'learn what', 'deep learning finds it by itself', GRN), ('e11', 'can be used', 'and we can use it AGAIN', YEL)]), ('e12', None, None, [('e12', 'a table', 'a table? try a forest', ORG), ('e12', 'a few', 'few examples? it memorises', ORG), ('e12', 'explain', 'must explain? go simple', ORG), ('e13', 'pictures', 'pictures, sound, language: YES', GRN)]),
 ('na1', None, None, [('na1', 'jupyter', 'Jupyter notebook', YEL), ('na1', 'type along', 'type along with us', GRN), ('na2', 'pip', 'pip install notebook', CH), ('na2', 'jupyter notebook. it', 'jupyter notebook', CH), ('na2', 'google', 'or: Google Colab', ORG)]),
 ('nb1', None, None, [('nb1', 'class.', 'CLASS', YEL), ('nb1', 'object.', 'OBJECT', ORG), ('nb1', 'method.', 'METHOD', GRN), ('nb1', 'parameter.', 'PARAMETER', RED)]),
 ('f1', None, None, [('f1', 'draw', 'a warm-up we can draw', YEL), ('f1', 'make circles', 'make_circles', GRN)]), ('f2', circ0, None, [('f2', 'orange', 'orange: the middle', OR), ('f2', 'blue', 'blue: around it', BL), ('f2', 'tell me', 'which colour here?', CH)]), ('f4', tryline, None, [('f4', 'one thing', 'no hidden layers', CH), ('f4', 'one straight', '= one straight line', YEL), ('f5', 'wherever', 'blue on both sides!', RED)]), 
 ('f8', cmap('fold0', ('f9', 'the result')), None, [('f8', 'two layers', '2 layers of 16', CH), ('f8', 'never', 'never silent', ORG), ('f9', 'three hundred', '337 weights', CH), ('f9', 'forty', '48% right', RED)]), ('f11', None, TIMES, []), ('f16', reluf, None, [('f16', "isn't", 'not straight!', YEL), ('f17', 'ray loo', 'ReLU', GRN), ('f17', 'below', 'below 0: zero', RED), ('f17', 'above', 'above 0: unchanged', GRN), ('f17', 'one bend', 'one bend', YEL)]),
 ('g1', three, None, []), ('g3', None, TWO, []), ('g9', folded, None, [('g10', None, 'cut at 1', GRN), ('g10', 'above', 'above: blue', BL), ('g10', 'below', 'below: orange', OR), ('g11', 'folded', 'the layer FOLDED it', YEL), ('g11', 'they bend', 'layers bend the space', YEL)]),
 ('j1', cmap('r1', ('j2',)), None, [('j1', 'one ray', '1 ReLU neuron', CYAN), ('j2', None, '66%', ORG)]), ('j3', cmap('r2', ('j4',)), None, [('j3', None, '2 ReLU neurons', CYAN), ('j4', None, '72%', ORG)]), ('j5', cmap('r3', ('j6',)), None, [('j5', None, '3 ReLU neurons', CYAN), ('j6', 'ninety', '99%', GRN), ('j7', 'thirteen', '13 weights', CH)]), ('j8', cmap('deep', ('j8', 'the corners')), None, [('j8', 'two layers', '2 layers of 16, ReLU', CYAN), ('j8', 'round', '99%, and round', GRN), ('j9', 'forty eight', 'without ReLU: 48%', RED), ('j10', 'the bend', 'the only difference: the BEND', YEL)]),
 ('nc1', None, None, [('nc1', None, 'now we build it', YEL), ('nc1', 'our notebook', 'open 1_circles again', GRN)]), ('j15', tangled, None, [('j15', 'huskies', 'photos are dots too', CH), ('j15', 'seventy six', '76,800 directions', YEL), ('j15', 'keep bending', 'bend, bend, bend', ORG), ('j15', 'simple cuts', 'then cut', GRN)]),
 ('m1', lambda c, A, tg: nose(c, A, tg, 'm1', 'm1'), None, []), ('m3', None, None, [('m3', 'small window', 'one small window', YEL), ('m3', 'slide', 'slide it over the photo', CH), ('m3', 'the same', 'the same window everywhere', GRN)]), ('m4', slide, None, []), ('m15', conv, None, []), ('m18', pool, None, []), ('m21', parts, None, []),
 
 ('n1', None, None, [('n1', None, 'the real project!', YEL), ('n1', 'new notebook', 'a new notebook', CH), ('n1', 'dog breeds', '2_dog_breeds', GRN)]), ('o1', None, None, [('o2', 'the exam questions', 'questions today, exam tomorrow?', RED), ('o3', 'good memory', 'that only tests memory', ORG)]), ('o4', piles, None, []), 
 ('p1', None, None, [('p1', None, 'our own C N N', YEL), ('p1', 'already', 'you know all the pieces', GRN)]), ('p2', shapes, None, []), ('p7', soft, None, [('p7', 'a score', '10 scores', CH), ('p7', 'soft max', 'SOFTMAX', YEL), ('p7', 'percentages', '-> percentages', CH), ('p9', 'still', 'not a dog? still 100%', RED)]), 
 ('q2', None, LOSS, []), ('q15', None, None, [('q15', 'one thousand', '1,043 photos', CH), ('q15', 'more than', '1,351,402 weights', CH), ('q15', 'every single', 'room for every sofa', ORG), ('q15', 'overfitting', 'OVERFITTING', RED)]), ('q16', train2, None, [('q16', 'two point zero', 'down to 2.0', GRN), ('q16', 'five point', 'up to 5.3', RED), ('q16', 'worse', 'worse than no idea', ORG), ('q17', None, 'wrong and proud', RED)]), ('q18', None, None, [('q18', 'hungry', 'deep learning is hungry', ORG), ('q18', 'find a million', 'a million photos?', CH), ('q18', 'or find', 'or someone who saw them', GRN)]),
 ('r1', None, None, [('r1', 'guitar', 'guitar', CH), ('r1', 'ukulele', '-> ukulele', CH), ('r2', 'already', 'strings: known', GRN), ('r3', 'mobile', 'MobileNet', YEL), ('r3', 'more than a million', '1,000,000+ photos', CH)]), ('r4', frozen, None, [('r4', 'freeze', 'FREEZE the eyes', CYAN), ('r4', 'only our', 'train the new layer', GRN), ('r5', 'more than', '2,270,794 weights', CH), ('r5', 'twelve', 'only 12,810 learn', YEL), ('r7', 'transfer', 'TRANSFER LEARNING', ORG)]), ('r8', augm, None, []), 
 ('r18', compare, None, []), ('r20', honest, None, [('r20', 'the same big', 'the same collection', CH), ('r20', 'probably', 'it has seen these dogs', ORG), ('r20', 'too easy', 'our exam is too easy', RED)]),
 ('t1', None, None, [('t1', None, '90%', GRN), ('t1', 'finished', 'finished?', ORG)]), ('t3', confusion, None, []), ('t10', frozen, None, [('t10', 'everything', 'the eyes know everything', CH), ('t10', 'wake up', 'wake up the last layers', YEL)]), ('t14', tuned, None, []),
 ('v1', None, None, [('v1', 'one hundred', '152 new photos', YEL), ('v1', 'not in', 'from outside', CH), ('v1', 'their own', 'real people, real dogs', CH)]), ('v2', real, None, []), ('v7', softflower, None, [('v9', 'ten percentages', '10 boxes, 100% together', CH), ('v9', "no box", 'no box for "not a dog"', RED), ('v9', 'sixty', 'flower: 66%', ORG), ('v11', 'fifty', 'temple: 59%', ORG), ('v13', 'below', 'below 80%: "not sure"', GRN)]), ('v14', sure, None, []), ('v16', elev, None, [('v16', 'eleventh', 'an 11th folder', YEL), ('v16', 'flowers', 'flowers, temples, cats', CH), ('v16', 'a high', "sure doesn't mean right", RED)]), 
 ('y1', opener, None, [('y1', 'go wrong', 'it WILL go wrong', RED), ('y1', 'five', '5 classic mistakes', YEL)]), ('ny1', nameerr, None, [('ny1', 'never heard', 'unknown name', RED), ('ny1', 'skipped', 'a cell was skipped', ORG), ('ny1', 'run all', 'run all from the top', GRN)]),
 ('y3', None, None, [('y3', 'no error', 'no error, bad score', RED), ('y3', 'between minus', 'input must be -1 to 1', CH), ('y3', 'we removed', 'what if we forget that?', ORG)]), ('y4', broke, None, [('y4', 'no red', 'no error message', CH), ('y4', 'thirty one', '90% -> 31%', RED), ('y6', 'print', 'print smallest, biggest', GRN)]), ('y7', broke, None, [('y7', 'too big', 'nudges too big', YEL), ('y8', 'forty', '90% -> 40%', RED), ('y8', 'ruin', 'the good eyes are ruined', ORG)]),
 ('y10', None, None, [('y10', 'out of', 'out of memory?', RED), ('y10', 'sixteen', 'batch_size=16', GRN), ('y10', 'photos smaller', 'or smaller photos', GRN)]), ('y11', None, None, [('y11', 'too good', 'too good?', RED), ('y13', 'slipped', 'training photos in the exam?', ORG), ('y13', 'check your', 'check your piles', GRN)]),
 ('z1', None, None, [('z2', 'web page', 'a small web page', YEL), ('z2', 'gradio', 'Gradio', GRN)]), ('z6', browser, None, []),
 ('w1', None, None, [('w2', 'the list', 'change the list of folders', YEL), ('w2', 'stays', 'the rest stays the same', GRN)]), ('w3', all120, None, []),
 ('x1', None, None, [('x1', 'multiplies', 'multiply, add, silent below 0', CH), ('x1', 'a bend', 'silence = a bend', YEL), ('x1', 'layers stack', 'layers stack the bends', GRN)]), ('x2', None, None, [('x2', 'small windows', 'windows: edges, ears, dogs', CH), ('x2', 'thirty', 'from zero: 30%', RED), ('x2', 'ninety', 'borrowed eyes: 90%', GRN), ('x2', 'seventy', 'real world: 74%', ORG)]), ('nx1', None, None, [('nx1', 'a class', 'layer = class', YEL), ('nx1', 'questions', 'parameter = question', RED), ('nx1', 'summary', 'summary, compile, fit,', GRN), ('nx1', 'evaluate', 'evaluate, predict', GRN)]),
 ('x3', None, None, [('x3', 'make three', '1. three piles', YEL), ('x3', 'look at', '2. look at the mistakes', YEL), ('x3', 'and test', '3. test the real world', YEL)]), ('x4', yours, None, [('x4', 'your turn', 'YOUR TURN', YEL), ('x4', 'three things', 'choose 3 things', CH), ('x4', 'tell us', 'tell us your score', GRN)]), ('x6', lambda c, A, tg: DG.sit(c, mid(A)[0], A[3] - 40, 1.35, 'malamute', mouth=.5), None, [('x6', 'the timeline', 'missed something?', CH), ('x6', 'straight', 'use the timeline', YEL), ('x6', 'thank', 'thank you!', GRN)]), ('x7', lambda c, A, tg: tg > at('x8') and lastflower(c, FULLA, tg), None, [])]
# ------------------------------------------------------------------ layout: rows become handwriting with a place on the board
MISSING = []
class Book:
    """every page with its notes placed. items: (cue time, text, x, y, size, colour, maxw, line id)"""
    def __init__(s, order):
        s.P = []
        for k, (i, pic, tab, notes) in enumerate(PAGES): s.P.append((T[i][0] - .15 if k else 0, pic, *s.place(pic, tab, notes), i, PICA))
        assert all(a[0] < b[0] for a, b in zip(s.P, s.P[1:])), 'pages are not in the order of the script'
    def place(s, pic, tab, notes):
        items, lines_ = [], []; A = WORDA if pic else FULLA; ok = lambda q: q[0] in HAS and (not q[1] or script.cue(q[1].lower()) in SH.TTS[q[0]].lower() or MISSING.append(q[:2])); notes = [q for q in notes if ok(q)]
        rows = list(tab[1]) + list(tab[2]) if tab else []; nt = len(tab[1]) if tab else 0; n = len(rows) + len(notes)
        if not n: return items, lines_
        rh = min((A[3] - A[1]) / max(n, 3 if pic else 4), 170 if not pic else 100); y0 = A[1] + ((A[3] - A[1]) - rh * n) / 2
        for r, row in enumerate(rows):
            y = y0 + rh * r; ws = tab[0] if r < nt else (1,) * len(row); x = A[0]
            for w, q in zip(ws, row):
                cw = (A[2] - A[0]) * w / sum(ws)
                if q and ok(q): items.append((at(q[0], q[1]) + (0 if q[1] else .1), q[2], x + cw / 2, y + rh * .72, min(60, rh * .66), q[3], cw - 14, q[0]))
                x += cw
            if r < nt: t0 = min([at(q[0], q[1]) for q in row if q and ok(q)] + [1e9]); lines_.append((t0, A[0], y + rh - 2, A[2]))
        left = len(notes) > 5
        for k, (i, w, txt, col) in enumerate(notes): items.append((at(i, w) + (0 if w else .1), txt, (A[0] + A[2]) / 2, y0 + rh * (len(rows) + k) + rh * .68, min(64 if pic else (110 if n < 3 else 84), rh * .68), col, A[2] - A[0] - 16, i))
        return items, lines_
    def draw(s, c, tg):
        p = [q for q in s.P if tg >= q[0]] or s.P[:1]; _, pic, items, lns, _, area = p[-1]; B = BOARD; c.save(); c.rectangle(B[0], B[1], B[2] - B[0], B[3] - B[1]); c.clip()
        if pic: pic(c, area, tg)
        for t0, x0, y, x1 in lns: a = appear(tg, t0, .5); a > 0 and line(c, x0, y, lerp(x0, x1, a), y, 2, GREY, .6)
        for t, txt, x, y, z, col, mw, _ in items:
            if tg > t and txt: chalk(c, txt, x, y, z, appear(tg, t, .3), col, maxw=mw)
        c.restore()
