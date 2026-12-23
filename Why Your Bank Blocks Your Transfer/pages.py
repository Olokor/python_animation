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
# ------------------------------------------------------------------ pictures
NAIRA = 'N'
def hook(c, A, tg):
    cx, cy = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2 - 20; a = ap('R00-01', 'ninety')
    if a > 0:
        PR.R(c, cx - 200, cy - 150, 400, 260, 26, '#24433a', 6); chalk(c, '%.1f%%' % D.LAZY, cx, cy + 30, 130, a, YEL); chalk(c, 'accurate', cx, cy + 95, 40, a, CH)
    u = cue('R00-02')
    if u > 0:
        k = clamp(u / .35); line(c, cx - 210, cy - 160, lerp(cx - 210, cx + 210, k), lerp(cy - 160, cy + 120, k), 14, RED)
        k2 = clamp((u - .25) / .35); k2 > 0 and line(c, cx + 210, cy - 160, lerp(cx + 210, cx - 210, k2), lerp(cy - 160, cy + 120, k2), 14, RED)
        PR.plate(c, cx, cy + 200, '0 THIEVES CAUGHT', u - .4, 44, '#ff8a7a')
def phone(c, A, tg):
    cx, cy = (A[0] + A[2]) / 2, (A[1] + A[3]) / 2; d = cue('T01-02', 'declined'); sh = 10 * math.sin(tg * 60) * clamp(1 - d / .6) if 0 < d < .6 else 0; x = cx + sh
    PR.R(c, x - 130, cy - 240, 260, 470, 36, '#2b2f3a', 7); PR.R(c, x - 108, cy - 200, 216, 380, 14, '#eef4ff', 4)
    text(c, 'Transfer', x, cy - 150, 34, INK); text(c, 'to: New Landlord', x, cy - 100, 26, (.3, .35, .4))
    q = ap('T01-01', '350'); q > 0 and text(c, NAIRA + '350,000', x, cy - 30, 46 * (.7 + .3 * q), (.1, .45, .25), bold=True)
    if d > 0:
        PR.R(c, x - 100, cy + 20, 200, 90, 12, '#d9473a', 4); text(c, 'DECLINED', x, cy + 78, 40, (1, 1, 1), bold=True)
        text(c, 'suspicious activity', x, cy + 150, 24, (.75, .2, .2))
    else:
        PR.R(c, x - 80, cy + 40, 160, 64, 30, '#3a8f5a', 4); text(c, 'SEND', x, cy + 84, 34, (1, 1, 1), bold=True)
def boxes(c, A, tg):
    by = A[3] - 60; cx = (A[0] + A[2]) / 2; xs = (A[0] + 140, A[2] - 140); cnt = [0, 0]
    t0 = at('T01-05', 'two boxes') if 'T01-05' in HAS else 9e9; n = int(max(0, tg - t0) / .7) + 1 if tg > t0 else 0
    for j in range(n):
        u = tg - t0 - j * .7; fraud = j % 4 == 3; k = clamp(u / 1.0); tx = xs[fraud]
        if k >= 1: cnt[fraud] += 1; continue
        x = lerp(cx, tx, M.inout(k)); y = lerp(A[1] + 70, by - 150, M.inout(k)) - 120 * math.sin(math.pi * k)
        PR.R(c, x - 62, y - 30, 124, 60, 8, '#ffe2dc' if fraud else '#fffdf4', 4); text(c, ('N20k', 'N5k', 'N80k', 'N900k')[j % 4], x, y + 10, 28, (.7, .15, .1) if fraud else INK)
    if 'T01-05' in HAS and tg > t0 - .2: chalk(c, '?', cx, A[1] + 70, 70, appear(tg, t0 - .2), YEL)
    for k, (nm, col, w) in enumerate((('HONEST', '#3f8f5a', 'honest'), ('FRAUD', '#c8463c', 'or fraud'))):
        x = xs[k]; a = ap('T01-05', w)
        if a > .05:
            PR.R(c, x - 120, by - 150, 240, 150, 10, col, 6); chalk(c, nm, x, by - 82, 46, a, (1, 1, 1))
            cnt[k] and chalk(c, '%d' % cnt[k], x, by - 30, 40, 1, (1, 1, 1))
    lab = cue('T01-06', 'allow')
    if lab > 0: chalk(c, 'ALLOW', xs[0], by - 175, 36, appear(tg, at('T01-06', 'allow')), GRN); chalk(c, 'BLOCK', xs[1], by - 175, 36, appear(tg, at('T01-06', 'block it')), RED)
RED_SQ = (23, 77, 131, 168)
def grid(c, A, tg):
    cols, rows = 20, 10; cw = (A[2] - A[0] - 30) / cols; x0 = A[0] + 15; y0 = A[1] + 70; t0 = at('T02-01', '5,000') if 'T02-01' in HAS else -9
    red = cue('T02-03', '104') > 0; ok = cue('T02-06', 'honest') > 0; bad = cue('T02-06', 'wrong') > 0
    for r in range(rows):
        for k in range(cols):
            n = r * cols + k; a = appear(tg, t0 + n * .006, .25)
            if a <= 0: continue
            isred = red and n in RED_SQ; col = '#e8503a' if isred else ('#7fd18f' if ok else '#eae6da')
            PR.R(c, x0 + k * cw + 3, y0 + r * cw + 3, cw - 6, cw - 6, 4, col, 2)
            if bad and isred: line(c, x0 + k * cw - 4, y0 + r * cw - 4, x0 + (k + 1) * cw + 4, y0 + (r + 1) * cw + 4, 6, (.1, .1, .1)); line(c, x0 + (k + 1) * cw + 4, y0 + r * cw - 4, x0 + k * cw - 4, y0 + (r + 1) * cw + 4, 6, (.1, .1, .1))
    chalk(c, '1 square = 25 transfers', (A[0] + A[2]) / 2, y0 + rows * cw + 55, 32, appear(tg, t0 + 1.2), GREY)
    chalk(c, '5,000 transfers in one day', (A[0] + A[2]) / 2, A[1] + 40, 38, appear(tg, t0), CH)
def X12(A): return lambda v: lerp(A[0] + 45, A[2] - 35, v / 12)
def thresh(tg):
    if 'T04-02' not in HAS: return 5.
    tr = [(at('T04-02', '5 points'), 5.), (at('T04-05', 'up to 7'), 5.), (at('T04-05', 'up to 7') + .8, 7.), (at('T04-06', 'like 12'), 7.), (at('T04-06', 'like 12') + .8, 12.)]
    if 'T04-08' in HAS: tr += [(at('T04-08', 'down'), 12.), (at('T04-08', 'down') + 1.0, 3.), (at('T04-08', 'turn it up'), 3.), (at('T04-08', 'turn it up') + 1.2, 10.), (T['T04-08'][1], 10.), (T['T04-08'][1] + 1.2, 5.)]
    return M.keys(tg, tr)
def nline(c, A, tg):
    X = X12(A); y = (A[1] + A[3]) / 2 + 60; on = 'T04-02' in HAS and tg >= at('T04-02', '5 points')
    th = thresh(tg)
    if on:
        c.rectangle(X(th) - 12, A[1] + 30, A[2] - X(th) + 12, A[3] - A[1] - 40); fill(c, (.85, .25, .2), .18)
        line(c, X(th) - 12, A[1] + 50, X(th) - 12, A[3] - 20, 8, RED); chalk(c, 'LINE: %g' % round(th), X(th) - 12, A[1] + 40, 44, 1, RED)
        chalk(c, 'BLOCK', min(A[2] - 60, X(th) + 60), A[3] - 30, 40, 1, RED)
    line(c, X(0), y, X(12), y, 5, CH)
    for v in range(13): line(c, X(v), y - 8, X(v), y + 8, 3, CH); chalk(c, '%d' % v, X(v), y + 50, 34, 1, GREY)
    chalk(c, 'suspicion score', (A[0] + A[2]) / 2, y + 105, 40, 1, GREY)
    for nm, v, dy in (('Tunde', D.EXP['tunde'], -1), ('You', D.EXP['you'], -1), ('Amaka', D.EXP['amaka'], -1)):
        blocked = on and v >= th - 1e-6; col = '#e8503a' if blocked else '#7fd18f'
        c.new_path(); c.arc(X(v), y, 24, 0, 7); fs(c, rgb(col), 4); chalk(c, nm, X(v), y - 50, 44, 1, YEL if nm == 'You' else CH)
        on and chalk(c, 'BLOCKED' if blocked else 'OK', X(v), y - 100, 34, 1, RED if blocked else GRN)
def learned(c, A, tg):
    sc = (A[2] - A[0] - 150) / 4.2; k = M.spring(cue('T06-07', 'learned'), 2, 7) if cue('T06-07', 'learned') > 0 else 0
    chalk(c, 'grey: our guess', A[0] + 130, A[1] + 34, 34, 1, GREY); chalk(c, 'orange: learned', A[0] + 400, A[1] + 34, 34, 1, ORG)
    for j, nm in enumerate(D.CLUES):
        y = A[1] + 70 + j * 100; chalk(c, nm, A[0] + 10, y + 8, 40, 1, CH, 'l')
        PR.R(c, A[0] + 10, y + 18, D.PTS[j] * sc, 22, 4, '#a9b3b0', 3); chalk(c, '%d' % D.PTS[j], A[0] + 22 + D.PTS[j] * sc, y + 40, 32, 1, GREY, 'l')
        if k > .02: w = D.COEF[j] * sc * min(k, 1.15); PR.R(c, A[0] + 10, y + 46, w, 24, 4, '#f2a03a', 3); chalk(c, '%.2f' % D.COEF[j], A[0] + 22 + w, y + 70, 32, min(1, k), ORG, 'l')
def recap_pic(c, A, tg):
    nline(c, A, tg)
# ------------------------------------------------------------------ tables (column widths, header row + rows, extra rows)
CLUE_TAB = ((2.2, 1), [[('T03-03', 'five clues', 'clue', GREY), ('T03-04', 'points', 'points', GREY)],
  [('R03-02', 'new phone', 'new phone', CH), ('T03-05', 'new phone', '3', YEL)], [('T03-02', 'late at night', 'late night', CH), ('T03-05', 'late night', '2', YEL)],
  [('T03-03', 'five clues', 'amount much bigger than usual', CH), ('T03-05', 'bigger amount', '4', YEL)], [('T03-03', 'five clues', 'new recipient', CH), ('T03-05', 'new recipient', '2', YEL)],
  [('T03-03', 'five clues', 'different state', CH), ('T03-05', 'different state', '1', YEL)]], [[('R03-03', 'scariest', 'biggest: big amount', ORG)]])
EX_TAB = ((1.5, 2.1, .8), [[('T03-06', None, 'transfer', GREY), ('T03-06', None, 'clues', GREY), ('T03-06', None, 'points', GREY)],
  [('T03-06', 'tunde', 'Tunde, ' + NAIRA + '5k to mum', CH), ('R03-04', 'no clues', 'none', GREY), ('R03-04', 'zero', '%d' % D.EXP['tunde'], GRN)],
  [('T03-07', "amaka", 'Amaka, ' + NAIRA + '500k', CH), ('R03-05', 'new phone', 'phone + night + big + new', CH), ('R03-05', 'eleven', '%d' % D.EXP['amaka'], RED)],
  [('T03-08', 'your rent', 'You, ' + NAIRA + '350k rent', YEL), ('R03-06', 'big amount', 'big + new', CH), ('R03-06', 'six', '%d' % D.EXP['you'], ORG)]],
  [[('T03-10', 'suspicion score', '= SUSPICION SCORE', YEL)]])
def _row(th, i, wl, wc, wm, wb):
    L_ = D.LINES[th]; return [(i, wl, '%d+' % th, YEL), (i, wc, '%d' % L_['caught'], GRN), (i, wm, '%d' % L_['missed'], RED), (wb[0], wb[1], '%d' % L_['blocked'], ORG)]
MIS_TAB = ((1, 1.2, 1.2, 1.6), [[('T05-01', 'different places', 'line', GREY), ('T05-01', 'different places', 'caught', GREY), ('T05-01', 'different places', 'missed', GREY), ('T05-01', 'different places', 'honest blocked', GREY)],
  _row(3, 'T05-02', 'threshold of 3', '101', 'only 3', ('T05-03', '804')), _row(5, 'T05-04', 'use 5', '93', 'only 11', ('T05-04', '179')),
  _row(7, 'T05-05', 'threshold of 7', '80', 'missed 24', ('T05-05', 'only 32')), _row(10, 'T05-06', 'use 10', 'only 33', '71', ('T05-06', 'one honest'))],
  [[('T05-07', 'false alarm', 'honest person blocked = FALSE ALARM', ORG)], [('T05-07', 'a miss', 'thief gets through = MISS', RED)]])
CHANCE_TAB = ((1.3, 1.2, 1.1, 1.5), [[('T06-10', 'threshold', 'block at', GREY), ('T06-10', 'threshold', 'caught /%d' % D.TEST_F, GREY), ('T06-10', 'threshold', 'missed', GREY), ('T06-10', 'threshold', 'honest blocked', GREY)],
  [('T06-10', '50 percent', '50%', YEL), ('T06-10', 'only 15', '%d' % D.C50['caught'], GRN), ('T06-10', 'only 15', '%d' % D.C50['missed'], RED), ('T06-10', 'only 15', '%d' % D.C50['blocked'], ORG)],
  [('T06-11', '10 percent', '10%', YEL), ('T06-11', '26', '%d' % D.C10['caught'], GRN), ('T06-11', '26', '%d' % D.C10['missed'], RED), ('T06-11', '31 honest', '%d' % D.C10['blocked'], ORG)]],
  [[('T06-11', 'one line', 'blocked = chance >= 0.10', CYAN)], [('R06-07', 'blocked again', 'your rent: 10.5% -> blocked', RED)]])
# ------------------------------------------------------------------ code
SRC = """from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# X: 5 clue columns (1 = yes)   y: 1 = fraud, 0 = honest
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=1, stratify=y)

model = LogisticRegression()
model.fit(X_train, y_train)          # go and learn
print(model.coef_.round(2))          # the points it learned"""
def code(c, A, tg):
    B = BOARD; i = 'T06-04'; t0 = T[i][0]; out = ['[[' + ' '.join('%.2f' % v for v in D.COEF) + ']]']
    hl = [(3, at('T06-04', 'five clue'), T['T06-04'][1]), (4, T['T06-05'][0], T['T06-05'][1]), (5, T['T06-05'][0], T['T06-05'][1]), (8, T['T06-06'][0], T['R06-FIT'][1] + .3), (9, T['T06-07'][0], T['T06-07'][1] + .3)]
    code_panel(c, B[0] + 12, B[1] + 8, B[2] - B[0] - 24, B[3] - B[1] - 18, SRC, t0, t0 + 2.0, tg, size=30, out_lines=out, t_out=T['T06-07'][0], hl=hl)
# ------------------------------------------------------------------ the order: (first line, picture, table, notes)
PAGES = [
 ('R00-01', hook, None, [('R00-01', 'accurate', 'accuracy: %.1f%%' % D.LAZY, GRN), ('R00-02', None, 'thieves caught: 0', RED), ('T00-03', 'useless', '98% and useless?', YEL), ('T00-03', 'blocked', 'why banks block you', CH), ('T00-03', 'python', 'train one in Python', CYAN)]),
 ('T01-01', phone, None, [('T01-01', 'new apartment', 'new apartment', CH), ('T01-01', '350', 'rent: ' + NAIRA + '350,000', YEL), ('T01-02', 'declined', 'DECLINED', RED), ('T01-03', 'your money', 'it was your money', GRN), ('T01-04', 'millions', 'learned from millions of transfers', CH)]),
 ('T01-05', boxes, None, [('T01-05', 'classification', 'CLASSIFICATION', YEL), ('T01-05', 'box it belongs', '= put it in its box', CH), ('T01-06', 'allow', 'allow or block', CH)]),
 ('T02-01', grid, None, [('T02-01', '5,000', '5,000 transfers', CH), ('T02-03', '104', 'fraud: %d' % D.NF, RED), ('T02-03', '2 out of', 'about 2 in 100', RED), ('R02-03', 'allow', 'lazy: always ALLOW', YEL), ('R02-04', None, '%s / 5,000 = %.1f%%' % ('{:,}'.format(D.NH), D.LAZY), GRN), ('T02-06', 'zero', 'caught: 0 / %d' % D.NF, RED), ('T02-08', 'how many', 'count the catches', YEL)]),
 ('T03-01', None, CLUE_TAB, []),
 ('T03-06', None, EX_TAB, []),
 ('T04-01', nline, None, [('T04-01', 'threshold', 'THRESHOLD', YEL), ('T04-01', 'or above', 'score >= line: BLOCK', RED), ('R04-04', 'blocked', 'you: blocked!', RED), ('T04-05', 'up to 7', 'line at 7: you pass', GRN), ('T04-06', 'like 12', 'line at 12: thieves pass', RED), ('T04-08', 'down', 'down: catch more, block more', CH), ('T04-08', 'turn it up', 'up: block less, miss more', CH)]),
 ('T05-01', None, MIS_TAB, []),
 ('T05-10', None, None, [('T05-10', 'recall', 'RECALL = share of thieves caught', CYAN), ('T05-10', 'precision', 'PRECISION = blocks that were right', YEL), ('T05-10', 'same two', 'catches, and false alarms', CH)]),
 ('T06-01', None, None, [('T06-01', 'made up', 'our points: made up', CH), ('T06-02', 'past transfers', 'show it past transfers + answers', CH), ('T06-02', 'tries', '1. try some points', YEL), ('T06-02', 'checks', '2. check the mistakes', RED), ('T06-02', 'adjusts', '3. adjust', CYAN), ('T06-03', 'logistic regression', 'LOGISTIC REGRESSION', YEL), ('T06-03', 'chance', 'points -> chance of fraud', GRN)]),
 ('T06-04', code, None, []),
 ('T06-07', learned, None, [('T06-07', 'learned', 'points it learned', ORG), ('R06-03', 'big amount', 'big amount: still the biggest', GRN), ('R06-04', None, 'Amaka: %d%% fraud' % round(D.PROB['amaka'] * 100), RED), ('R06-05', None, 'your rent: %.1f%%' % (D.PROB['you'] * 100), ORG)]),
 ('T06-10', None, CHANCE_TAB, []),
 ('T07-01', recap_pic, None, [('R07-01', 'above the line', 'score above the line', RED), ('T07-02', 'hundreds', 'real banks: hundreds of clues', CH), ('T07-03', 'false alarm', 'you = a false alarm', ORG)]),
 ('T07-04', None, None, [('T07-04', 'accuracy lies', '1. accuracy lies when it is rare', YEL), ('T07-04', 'a model gives', '2. score + threshold = decision', YEL), ('T07-04', 'every threshold', '3. false alarms vs misses', YEL), ('R07-02', 'four', '4. never trust a model that trusts everybody', GRN)]),
 ('T07-05', hook, None, [('T07-05', 'comments', 'has your bank blocked you?', YEL), ('T07-06', 'real dataset', 'next: a real bank dataset', CYAN)]),
]
OPEN, NAMES, TAKE = {}, {}, {}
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
