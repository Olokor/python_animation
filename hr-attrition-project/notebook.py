"""notebook.py - the coding notebook on screen: cells are typed, run, and show their REAL output (nb.json). It scrolls and keeps its history like a real one."""
import os, re, json, math, cairo, engine as E
from engine import *
from toolkit import *
import motion as M, props as PR
HERE = os.path.dirname(os.path.abspath(__file__)); X0, Y0, X1, Y1 = 50, 30, 1300, 890; TOP = Y0 + 108; Z = 29; LH = 40; PX = X0 + 118
KW = 'import from as def return for in print if None True False and or not'.split(); _IM = {}
def code_line(c, s, x, y, z):
    c.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(z); w = c.text_extents('a').x_advance
    for m in re.finditer(r'#.*|"[^"]*"?|\'[^\']*\'?|\d[\d_.]*|\w+|\s+|.', s):
        q = m.group(); col = '#6a8f6a' if q[0] == '#' else '#b5412f' if q[0] in '"\'' else '#1a7f4b' if q[0].isdigit() else '#7a35b8' if q in KW else '#16253a'
        c.move_to(x + m.start() * w, y); c.set_source_rgb(*rgb(col)); c.show_text(q)
    c.new_path(); return w
def plain(c, s, x, y, z=27, col='#16253a', font=MONO, align='l', bold=False, maxw=None):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(z); w = c.text_extents(s).x_advance
    if maxw and w > maxw: c.set_font_size(z * maxw / w); w = maxw
    c.move_to(x - (w if align == 'r' else w / 2 if align == 'c' else 0), y); c.set_source_rgb(*rgb(col)); c.show_text(s); c.new_path()
class Notebook:
    """plan: [(cell key, (line, word) typing starts, (line, word) the cell runs, [(part of a code line, (line, word), (line, word) or None)])]"""
    def __init__(s, SH, LS, cells, plan, name, start=()):
        s.SH, s.LS, s.name, s.start = SH, LS, name, start; out = json.load(open(os.path.join(HERE, 'nb.json'))); src = {k: q.strip('\n') for k, _, q, _ in cells}; s.C = []; at = lambda p: SH.at(p[0], p[1]) if p[1] else SH.T[p[0]][0]
        for n, (k, ty, ru, hl) in enumerate(plan, 1):
            t0, t1 = at(ty), at(ru); typ = min(t1 - .5, t0 + max(1.2, len(src[k]) / 26.)); assert t1 > t0 + .6, ('too little time to type', k, t1 - t0)
            o = out[k]; rows = src[k].split('\n'); s.C.append(dict(k=k, n=n, t0=t0, ty=typ, t1=t1, src=src[k], rows=rows, o=o, hl=[(next(j for j, l in enumerate(rows) if p in l), at(a), at(b) if b else SH.T[a[0]][1] + .2) for p, a, b in hl], h0=len(rows) * LH + 26, h1=s.outh(o)))
            for q in range(max(1, int((typ - t0) / .9))): SH.sfx(t0 + q * .9, 'typing', .55)
            SH.sfx(t1, 'pop2', .7); SH.sfx(t1 + .3, 'buzz' if o['error'] else 'ding', .45)
    def outh(s, o): return (len(o['text']) * 36 + 24 if o['text'] else 0) + (len(o['table']) * 42 + 26 if o['table'] else 0) + (470 if o['img'] else 0) + (112 if o['error'] else 0)
    def draw(s, c, tg):
        PR.R(c, X0, Y0, X1 - X0, Y1 - Y0, 16, '#ffffff', 7); c.new_path(); rr(c, X0 + 4, Y0 + 4, X1 - X0 - 8, 48, 12); fill(c, rgb('#dfe6ee')); PR.R(c, X0 + 24, Y0 + 12, 330, 46, 8, '#ffffff', .1); plain(c, s.name, X0 + 44, Y0 + 42, 25, font='Patrick Hand'); run = [q for q in s.C if -.35 < tg - q['t1'] < .35]
        c.new_path(); c.rectangle(X0 + 4, Y0 + 52, X1 - X0 - 8, 50); fill(c, rgb('#f6f8fa')); PR.R(c, X0 + 24, Y0 + 58, 104, 38, 8, '#57b36a' if run else '#e4efe6', 3); PR.PG(c, [(X0 + 38, Y0 + 66), (X0 + 38, Y0 + 88), (X0 + 56, Y0 + 77)], '#16253a', .1); plain(c, 'Run', X0 + 66, Y0 + 86, 25, font='Patrick Hand'); done = sum(tg >= q['t1'] for q in s.C)
        plain(c, 'step %d of %d' % (max(1, min(len(s.C), sum(tg >= q['t0'] for q in s.C))), len(s.C)), X1 - 30, Y0 + 86, 25, '#5a6878', 'Patrick Hand', 'r'); PR.R(c, X1 - 420, Y0 + 70, 250, 14, 7, '#dfe6ee', .1); done and PR.R(c, X1 - 420, Y0 + 70, 250 * done / len(s.C), 14, 7, '#57b36a', .1)
        V = [q for q in s.C if tg >= q['t0'] - .3]
        if not V:                                                                                         # before the first cell: how to start
            for k, (txt, i, w, col) in enumerate(s.start): PR.plate(c, (X0 + X1) / 2, TOP + 150 + k * 180, txt, tg - (s.SH.at(i, w) if w else s.SH.T[i][0]), 66, col, rot=(-.015, .015)[k % 2])
            return
        pos = s.layout(tg)[0]; last = V[-1]; off = sum(s.scroll(tg - k * .06) for k in range(10)) / 10                  # a soft scroll
        c.save(); c.rectangle(X0 + 5, TOP - 4, X1 - X0 - 10, Y1 - TOP - 4); c.clip()
        for q, (yy, h) in zip(V, pos):
            Y = TOP + 8 + yy + off
            if Y + h > TOP - 30: s.cell(c, q, Y, tg, q is last)
        c.restore()
        for q in run:                                                                                      # the mouse presses Run
            u = clamp((tg - q['t1'] + .35) / .35); mx, my = lerp(X0 + 420, X0 + 92, M.inout(u)), lerp(Y0 + 320, Y0 + 82, M.inout(u)); PR.PG(c, [(mx, my), (mx, my + 36), (mx + 9, my + 28), (mx + 17, my + 44), (mx + 24, my + 40), (mx + 16, my + 25), (mx + 28, my + 25)], '#ffffff', 4)
        q = last; w = min(q['t1'] + 60, 1e9)
        if q['ty'] + .05 < tg < q['t1'] - .4 and q['t1'] - q['ty'] > 1.2 and not q['o']['error']: PR.plate(c, X0 + 330, Y0 + 80, 'pause and type it', tg - q['ty'], 34, '#f4d35e', pad=20)
    def layout(s, tg):
        y = 0; pos = []
        for q in [q for q in s.C if tg >= q['t0'] - .3]: g = M.inout(clamp((tg - q['t0'] + .3) / .4)); h = q['h0'] * g + q['h1'] * M.inout(clamp((tg - q['t1'] - .25) / .45)); pos.append((y, h)); y += h + 24 * g
        return pos, y
    def scroll(s, tg):
        """where the page stands: the end of the page, but in a cell that is taller than the screen it follows the typing and the yellow marker"""
        pos, y = s.layout(tg); room = Y1 - TOP - 26
        if not pos: return 0
        q = [q for q in s.C if tg >= q['t0'] - .3][-1]; p = pos[-1][0]; end = min(0, room - y)
        if q['h0'] <= room - 40 or tg > q['t1'] + .1: return end
        row = len(q['src'][:int(len(q['src']) * clamp((tg - q['t0']) / (q['ty'] - q['t0'])))].split('\n')) + 1
        for r, a, b in q['hl']:
            if a <= tg < b and tg > q['ty']: row = r + 9
        return min(0, room - (p + min(row, len(q['rows'])) * LH + 26))
    def cell(s, c, q, Y, tg, live):
        if tg < q['t0'] - .25: return
        hot = live and tg < q['t1'] + .2; c.new_path(); rr(c, PX - 12, Y, X1 - PX - 14, q['h0'] - 8, 8); c.set_source_rgb(*rgb('#f3f6f9')); c.fill_preserve(); c.set_source_rgb(*rgb('#3b82c4' if hot else '#cfd8e1')); c.set_line_width(5 if hot else 2.5); c.stroke(); c.new_path()
        plain(c, 'In [%s]:' % (q['n'] if tg > q['t1'] + .25 else '*' if tg > q['t1'] else ' '), PX - 22, Y + 34, 20, '#3b6ea5', align='r')
        for r, a, b in q['hl']:
            k = min(appear(tg, a, .2), 1 - appear(tg, b, .2)); k > 0 and (c.new_path(), c.rectangle(PX - 8, Y + 8 + r * LH, X1 - PX - 24, LH - 2), fill(c, rgb('#ffe27a'), .75 * k))
        n = int(len(q['src']) * clamp((tg - q['t0']) / (q['ty'] - q['t0']))); z = Z; mx = max(len(r) for r in q['rows']); z = min(Z, (X1 - PX - 40) / (mx * .603)); sh = q['src'][:n].split('\n')
        for r, l in enumerate(sh): w = code_line(c, l, PX, Y + 37 + r * LH, z)
        if hot and int(E.TNOW * 2.5) % 2 == 0: c.new_path(); c.rectangle(PX + len(sh[-1]) * w + 2, Y + 11 + (len(sh) - 1) * LH, 4, 32); fill(c, rgb('#16253a'))
        a = appear(tg, q['t1'] + .3, .3)
        if a <= 0: return
        o = q['o']; y = Y + q['h0'] + 2; c.push_group()
        if o['error']: c.new_path(); c.rectangle(PX - 12, y, X1 - PX - 14, 100); fill(c, rgb('#ffe1de')); plain(c, '-' * 58, PX, y + 34, 24, '#c0392b'); plain(c, o['error'], PX, y + 76, 27, '#c0392b', bold=True, maxw=X1 - PX - 40)
        for l in o['text']: plain(c, l, PX, y + 30, 27, maxw=X1 - PX - 40); y += 36
        if o['table']:
            t = o['table']; m = max(len(r) for r in t); t = [[''] * (m - len(r)) + r for r in t]; c.select_font_face('Patrick Hand', 0, 0); c.set_font_size(27); ws = [max(c.text_extents(r[j]).x_advance for r in t) + 26 for j in range(m)]; f = min(1, (X1 - PX - 34) / sum(ws)); u = cells_hot(q, tg)
            for r, row in enumerate(t):
                yy = y + 6 + r * 42; c.new_path(); c.rectangle(PX, yy, sum(ws) * f, 42); fill(c, rgb('#e8eef4' if r == 0 else '#ffffff' if r % 2 else '#f5f8fa')); x = PX
                for j, v in enumerate(row):
                    x += ws[j] * f; hit = v in u
                    if hit: c.new_path(); rr(c, x - ws[j] * f + 2, yy + 2, ws[j] * f - 4, 38, 8); fill(c, rgb('#ffd84d'))
                    plain(c, v, x - 12 * f, yy + 31, 27 * f, '#16253a' if j and r else '#4a5868', 'Patrick Hand', 'r', bold=r == 0 or j == 0 or hit)
        if o['img']:
            p = o['img']
            if p not in _IM: _IM[p] = cairo.ImageSurface.create_from_png(os.path.join(HERE, p))
            im = _IM[p]; k = min((X1 - PX - 30) / im.get_width(), 455. / im.get_height()); c.save(); c.translate(PX, y + 4); c.scale(k, k); c.set_source_surface(im, 0, 0); c.paint(); c.restore()
        c.pop_group_to_source(); c.paint_with_alpha(a)
HOT = {}                                                              # {cell key: [(value in the table, show time)]} filled by the video
def cells_hot(q, tg): return [v for v, t in HOT.get(q['k'], []) if tg > t]
def scene(nb, mood, SH, LS):
    def f(c, t, tg):
        cam(c, .7); vgrad(c, -400, -300, W + 800, H + 600, rgb('#bfe0ea'), rgb('#8fc1d4')); [PR.FB(c, k * 170, -300, 3, 1200, '#a6d0dd') for k in range(-2, 14)]; cam(c, 1); c.rectangle(-400, 850, W + 800, 600); fs(c, rgb('#9b6b48'), 6); nb.draw(c, tg); keep = LS.board, LS.points; LS.board, LS.points = [], []; LS.people(tg, mood(tg), {})(c); LS.board, LS.points = keep; SH.fin(c, tg, .25)                  # nobody walks in front of the code
    return f
def camera(SH):
    """calm: the code must stay readable. A small push in on a face when somebody reacts with a short line."""
    def f(a, b):
        K = [(a, 935, 532, .965)]
        for i, sp, d, *_ in SH.L:
            t = SH.T[i]
            if a < t[0] < b and sp in ('MODEL', 'TEACHER') and i in FACE: K += [(t[0] - .06, 1560, 700, 1.75), (t[1] + .12, 935, 532, .965)]
        return K
    return f
FACE = set()
