"""nbview.py - the notebook on the screen. Cells come from cells.py, their real outputs from outputs.json, the timing from the script."""
import json, os, re, numpy as np, engine as E
from engine import *
from toolkit import *
import motion as M, props as PR, dogs as DG, cells as CE, script
_d = os.path.dirname(os.path.abspath(__file__)); OUT = json.load(open(os.path.join(_d, 'outputs.json')))
SRC = {n: s.replace(' #norun', '') for n, s in CE.WARM + CE.DOG}; TAG = {n: t for t, q in ((0, CE.WARM), (1, CE.DOG)) for n, _ in q}; NUM = {n: k + 1 for q in (CE.WARM, CE.DOG) for k, (n, _) in enumerate(q)}
FILE = ('1_circles.ipynb', '2_dog_breeds.ipynb'); X0, Y0, NW, NH = 40, 34, 1290, 872; TOP = Y0 + 62; VIEW = NH - 70; GUT = 112; CW = NW - GUT - 24; LH = 37; FS = 27; BOXW = CW
KIND = dict(CLASS='#ffd27a', METHOD='#9fe0b0', FUNCTION='#9ad1f4', PARAMETER='#ffb3a7', ATTRIBUTE='#d9c2f5', OBJECT='#ffe0f0'); BUILT = set('print len sorted int range iter next enumerate isinstance round float'.split())
SH = LS = T = None; CELLS, SEG = {}, []
def bind(show, ls):
    """turn the script's notebook events into times"""
    global SH, LS, T; SH, LS, T = show, ls, show.T; CELLS.clear(); SEG.clear(); last = None
    for e in script.parse()[1]:
        t = T[e[1]][0] - .25 if e[0] in ('cell', 'board') else SH.at(e[1], e[2])
        if e[0] == 'cell':
            last = e[2]; n = SRC[last].count('\n') + 1; CELLS[last] = dict(t=t, types=[(t + .35, e[3] or n)], runs=[], cards=[], lines=n); SEG.append((t, last)); SH.sfx(t + .4, 'typing', .55)
        elif e[0] == 'board': SEG.append((t, None))
        elif e[0] == 'type': CELLS[last]['types'].append((t, e[3])); SH.sfx(t, 'typing', .5)
        elif e[0] == 'run': CELLS[last]['runs'].append((t, e[3])); SH.sfx(t, 'tick' if len(CELLS[last]['runs']) > 1 else 'buttons', .5); (e[3] is None and out_lines(last)) and SH.sfx(t + .5, 'ding', .35)
        else:
            src = OUT[last]['text'] if e[3].startswith('out:') else SRC[last]; q = e[3][4:] if e[3].startswith('out:') else e[3]
            if q not in src: raise ValueError('cell %s: %r is not there' % (last, e[3]))
            CELLS[last]['cards'].append((t, e[3], e[4], e[5], e[1])); SH.sfx(t, 'pop', .35)
    for n, q in CELLS.items(): assert max(k for _, k in q['types']) == q['lines'], n + ': not every line is typed'; assert q['runs'], n + ' never runs'
    for q in CELLS.values(): q['types'].sort(); q['cards'].sort(key=lambda z: z[0]); q['runs'].sort(key=lambda z: z[0])
    plan_scroll()
def out_lines(n): t = OUT[n]['text']; return t.split('\n') if t else []
def out_size(n): L = out_lines(n); m = max([len(l) for l in L] or [1]); return min(25, (CW - 20) / (m * .605))
def pic_size(n):
    if n == 'look': return 690, 430
    p = OUT[n]['png']
    if not p: return 0, 0
    s = png(p); k = min(560 / s.get_height(), 1000 / s.get_width()) if n == 'conf' else min(430 / s.get_height(), 1000 / s.get_width()); return s.get_width() * k, s.get_height() * k
_png = {}
def png(p):
    if p not in _png: _png[p] = cairo.ImageSurface.create_from_png(os.path.join(_d, p))
    return _png[p]
def typed(n, tg): return max([k for t, k in CELLS[n]['types'] if tg >= t] or [0])
def shown(n, tg):
    """lines of output on the screen, and has the picture arrived?"""
    L = len(out_lines(n)); r = [(t, k) for t, k in CELLS[n]['runs'] if tg >= t + .45]
    if not r: return 0, False
    return max(L if k is None else min(k, L) for _, k in r), any(k is None for _, k in r)
def height(n, tg):
    c = CELLS[n]; k = max(typed(n, tg), 1); h = k * LH + 28; l, p = shown(n, tg)
    if l: h += l * out_size(n) * 1.36 + 22
    if p: h += pic_size(n)[1] + (16 if pic_size(n)[1] else 0)
    return h + 22
def before(n, tg): return [q for _, q in SEG if q and TAG[q] == TAG[n] and CELLS[q]['t'] < CELLS[n]['t']]
SCROLL = []
def zoom(n):
    """short cells are shown bigger; a cell must still fit with its output"""
    w = max(max(len(l) for l in SRC[n].split('\n')) * FS * .605 + 30, max([len(l) for l in out_lines(n)] or [0]) * out_size(n) * .605 + 24, pic_size(n)[0] + 30); return max(1.0, min(1.42, (NW - 24) / (w + GUT), (VIEW - 60) / height(n, 1e9)))
def plan_scroll():
    SCROLL.clear()
    for n, c in CELLS.items():
        for t in sorted({c['t']} | {q[0] + .02 for q in c['types']} | {q[0] + .47 for q in c['runs']}):
            top = sum(height(q, 1e9) for q in before(n, t)); h = height(n, t + .02); ran = shown(n, t + .02)[0] or shown(n, t + .02)[1]; V = VIEW / zoom(n); SCROLL.append((t, max(top - 70 / zoom(n), top + h - V + 12) if ran else max(top - 70 / zoom(n), top + max(h, CELLS[n]['lines'] * LH + 50) - V), zoom(n)))
    SCROLL.sort()
def scroll(tg):
    """-> scroll, zoom"""
    i = max([k for k, q in enumerate(SCROLL) if q[0] <= tg] or [0]); t, v, z = SCROLL[i]; u, y = SCROLL[i - 1][1:] if i else (v, z)
    if i and TAG[cell_at(SCROLL[i - 1][0])] != TAG[cell_at(t)]: u, y = v, z
    k = M.inout((tg - t) / .55); return lerp(u, v, k), lerp(y, z, k)
def cell_at(tg): r = [n for t, n in SEG if t <= tg + .001 and n]; return r[-1] if r else None
# ------------------------------------------------------------------ drawing
def mono(c, size, bold=False): c.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def adv(c, size): mono(c, size); return c.text_extents('0' * 20).x_advance / 20
def fit(c, n): w = adv(c, FS); m = max(len(l) for l in SRC[n].split('\n')); return min(FS, FS * (CW - 26) / (w * m))
TOK = re.compile(r"#.*|'[^']*'?|\d+\.?\d*|\w+|\s+|.")
def codeline(c, s, x, y, size, w):
    k = 0
    if s[:1] == '!': mono(c, size); c.set_source_rgb(.45, .2, .6); c.move_to(x, y); c.show_text(s); return
    for q in TOK.findall(s):
        b = q in PY_KW or q in ('for', 'class')
        col = '#3f7f7f' if q[0] == '#' else '#ba2121' if q[0] == "'" else '#1c7a1c' if b or q in BUILT else '#8a5a00' if re.fullmatch(r'\d+\.?\d*', q) else '#1f4fb0' if re.fullmatch(r'[A-Z][a-z]\w+', q) else '#202124'
        if q.strip(): mono(c, size, b); c.set_source_rgb(*rgb(col)); c.move_to(x + k * w, y); c.show_text(q)
        k += len(q)
def ocard(tg, n):
    q = [z for z in CELLS[n]['cards'] if z[0] <= tg]; return q[-1] if q and tg < T[q[-1][4]][1] + .5 else None
def locate(text, tok):
    i = text.index(tok); lead = len(tok) - len(tok.lstrip()); i += lead; tok = tok.strip(); r = text[:i].count('\n'); k = i - (text.rfind('\n', 0, i) + 1); return r, k, len(tok.split('\n')[0])
def cartoon(c, x, y, w, h):
    from cells import DOG
    for k, (n, b) in enumerate((('Chihuahua', '#a8d48f'), ('pug', '#e8c9a0'), ('beagle', '#9fd0e8'), ('golden retriever', '#b8dca0'), ('Labrador', '#e8c9f0'), ('German shepherd', '#f0dca0'))):
        X, Y = x + (k % 3) * w / 3, y + (k // 3) * h / 2; s = h / 2 - 44; c.save(); c.rectangle(X + 12, Y + 34, w / 3 - 24, s); fill(c, rgb(b)); c.rectangle(X + 12, Y + 34, w / 3 - 24, s); c.clip(); DG.head(c, X + w / 6, Y + 48 + s / 2, s / 265, n, crown=n == 'Labrador'); c.restore()
        text(c, ('Chihuahua', 'pug', 'beagle', 'golden_retriever', 'Labrador_retriever', 'German_shepherd')[k], X + w / 6, Y + 26, 24, INK, font='Patrick Hand', bold=False)
def draw_cell(c, n, y, tg, active):
    """one cell with its output, top at y. -> place of the marked code (x, y, w, h) or None"""
    q = CELLS[n]; x = X0 + GUT; k = typed(n, tg); size = fit(c, n); w = adv(c, size); hh = max(k, 1) * LH + 28; mark = None; runs = [t for t, _ in q['runs']]; t1 = runs[0] if runs else 1e9; L = out_lines(n); nl, pic = shown(n, tg); busy = t1 <= tg and (tg < t1 + .45 or (nl < len(L))); num = '[%s]:' % ('*' if busy else NUM[n] if tg >= t1 else ' ')
    if active: c.new_path(); c.rectangle(X0 + 8, y, 7, hh); fill(c, rgb('#3b82c4'))
    mono(c, 24); c.set_source_rgb(*rgb('#3f51b5')); e = c.text_extents(num).x_advance; c.move_to(x - 14 - e, y + 40); c.show_text(num)
    flash = clamp(1 - (tg - t1) / .5) if tg >= t1 else 0; c.new_path(); c.rectangle(x, y, BOXW, hh); c.set_source_rgb(*mix(rgb('#f5f6f8'), rgb('#c9f0d0'), flash)); c.fill_preserve(); c.set_source_rgb(*(rgb('#3b82c4') if active else rgb('#d5d8de'))); c.set_line_width(3 if active else 2); c.stroke()
    lines_ = SRC[n].split('\n'); cd = ocard(tg, n) if active else None
    if cd and not cd[1].startswith('out:'):
        r, i, m = locate(SRC[n], cd[1])
        if r < k: a = ease((tg - cd[0]) / .25); mark = (x + 13 + i * w - 4, y + 14 + r * LH + 1, m * w + 8, LH - 2); c.new_path(); rr(c, *mark, 6); c.set_source_rgba(*rgb('#ffe066'), .85 * a); c.fill_preserve(); c.set_source_rgba(*rgb('#e0a000'), a); c.set_line_width(3); c.stroke()
    prev = 0                                                                  # typing: each step types its own new lines
    for j, (t, m) in enumerate(q['types']):
        if tg < t: break
        part = '\n'.join(lines_[prev:m]); dur = min(4.2, max(.6, len(part) / 34)); left = int(len(part) * clamp((tg - t) / dur)); 
        for r in range(prev, m):
            s = lines_[r][:max(0, left)]; left -= len(lines_[r]) + 1
            if s: codeline(c, s, x + 13, y + 14 + r * LH + LH * .72, size, w)
            if left < 0 and active and tg < t + dur: c.new_path(); c.rectangle(x + 14 + len(s) * w, y + 18 + r * LH, 3, LH - 8); fill(c, INK); break
        prev = m
    yy = y + hh + 10
    if nl:
        z = out_size(n); lw = adv(c, z); h = z * 1.36
        if cd and cd[1].startswith('out:'):
            s = OUT[n]['text']; tok = cd[1][4:]; r, i, m = locate(s, tok)
            if tok in ('48', '272', '337', '448'): b = re.search(r'(?<![\d,])' + re.escape(tok) + r'(?![\d,])', s).start(); r = s[:b].count('\n'); i = b - (s.rfind('\n', 0, b) + 1)
            if r < nl: mark = (x + 9 + i * lw - 4, yy + r * h - 1, m * lw + 8, h + 1); c.new_path(); rr(c, *mark, 5); c.set_source_rgb(*rgb('#ffe066')); c.fill_preserve(); c.set_source_rgb(*rgb('#e0a000')); c.set_line_width(3); c.stroke()
        mono(c, z)
        for r in range(nl):
            if yy + r * h > Y0 + NH + 40: break
            c.set_source_rgb(*INK); c.move_to(x + 9, yy + (r + .76) * h); c.show_text(L[r])
        yy += nl * h + 12
    if pic and pic_size(n)[1]:
        pw, ph = pic_size(n)
        if n == 'look': cartoon(c, x + 14, yy, pw, ph)
        else: s = png(OUT[n]['png']); c.save(); c.translate(x + 14, yy); c.scale(pw / s.get_width(), ph / s.get_height()); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    c.new_path(); return mark
def card(c, tg, n):
    """what it means: one row for each class, method and parameter of this cell"""
    x, y, w = 1356, 34, 534; Q = [z for z in CELLS[n]['cards'] if z[0] <= tg]; V = Q[-5:]; PR.R(c, x, y, w, 628, 16, '#24433a', 6); text(c, 'WHAT IT MEANS', x + w / 2, y + 52, 46, YEL)
    if not V:
        a = .6 + .4 * math.sin(tg * 3); text(c, 'your turn: type it, too', x + w / 2, y + 190, 50, CH, font='Patrick Hand', bold=False, a=a); text(c, 'pause whenever you like', x + w / 2, y + 262, 40, (.7, .78, .74), font='Patrick Hand', bold=False); PR.R(c, x + w / 2 - 80, y + 340, 160, 110, 12, '#f5f6f8', 5); text(c, 'Shift + Enter', x + w / 2, y + 380, 28, INK, font='Patrick Hand', bold=False); text(c, 'runs it', x + w / 2, y + 428, 34, INK, font='Patrick Hand', bold=False); return
    shift = M.inout(clamp((tg - V[-1][0]) / .35)) if len(Q) > 5 else 1
    for k, (t, _, name, what, _) in enumerate(V):
        yy = y + 78 + (k + (1 - shift) * (len(Q) > 5)) * 108; u = PR.sp(tg - t) if tg - t > 0 else .001; now = k == len(V) - 1 and tg < T[V[-1][4]][1] + .5; kind = name.split(' ')[0]; kd = kind if kind in KIND else None; nm = name[len(kind) + 1:] if kd else name
        with PR.at(c, x + w / 2, yy + 48, max(.001, min(1.06, u))):
            c.new_path(); rr(c, -w / 2 + 14, -48, w - 28, 98, 12); fill(c, rgb('#fffdf4' if now else '#dfe6dc')); mono(c, 28, True); e = c.text_extents(nm).x_advance; lim = w - 60 - (112 if kd else 0); mono(c, 28 * min(1, lim / e), True); c.set_source_rgb(*rgb('#1f4fb0')); c.move_to(-w / 2 + 28, -10); c.show_text(nm)
            if kd: c.new_path(); rr(c, w / 2 - 132, -39, 106, 30, 8); fill(c, rgb(KIND[kd])); text(c, kd.lower(), w / 2 - 79, -17, 23, INK, font='Patrick Hand', bold=False)
            text(c, what, -w / 2 + 28, 32, 35, INK, font='Patrick Hand', bold=False, align='l', maxw=w - 60)
def scene(c, t, tg, people=None):
    n = cell_at(tg) or SEG[0][1]; E.CAM[2] = 1.0; screen(c); vgrad(c, 0, 0, W, H, rgb('#f2c98a'), rgb('#e0a878')); [line(c, k * 170, 0, k * 170, H, 3, rgb('#d9a868')) for k in range(12)]; c.new_path(); c.rectangle(0, 985, W, 100); fs(c, rgb('#9b6b48'), 5)
    c.new_path(); rr(c, X0 + 7, Y0 + 10, NW, NH, 14); fill(c, (0, 0, 0), .25); PR.R(c, X0, Y0, NW, NH, 14, '#ffffff', 6)
    c.save(); c.new_path(); c.rectangle(X0 + 3, TOP, NW - 6, NH - 65); c.clip(); s, z = scroll(tg); c.translate(X0, TOP); c.scale(z, z); c.translate(-X0, -TOP); global BOXW; BOXW = (NW - 24) / z - GUT; y = TOP + 14 / z - s; mark = None
    for q in before(n, tg):
        h = height(q, 1e9)
        if y + h > TOP: draw_cell(c, q, y, 1e9, False)
        y += h
    mark = draw_cell(c, n, y, tg, True); c.restore(); mark = mark and (X0 + (mark[0] - X0) * z, TOP + (mark[1] - TOP) * z, mark[2] * z, mark[3] * z)
    c.new_path(); rr(c, X0 + 3, Y0 + 3, NW - 6, 56, 12); fill(c, rgb('#eceff3')); line(c, X0, Y0 + 60, X0 + NW, Y0 + 60, 3, rgb('#c3c8d0')); text(c, FILE[TAG[n]], X0 + 28, Y0 + 42, 34, INK, font='Patrick Hand', bold=False, align='l')
    runs = [r[0] for r in CELLS[n]['runs']]; press = runs and 0 <= tg - runs[0] < .9; bx = X0 + 420; PR.R(c, bx, Y0 + 10, 132, 40, 8, '#57b36a' if press else '#ffffff', 3); PR.PG(c, [(bx + 16, Y0 + 18), (bx + 38, Y0 + 30), (bx + 16, Y0 + 42)], '#ffffff' if press else '#57b36a', 2); text(c, 'Run', bx + 82, Y0 + 41, 32, (1, 1, 1) if press else INK, font='Patrick Hand', bold=False); text(c, 'Python 3', X0 + NW - 60, Y0 + 41, 30, (.4, .42, .46), font='Patrick Hand', bold=False, align='r')
    nl = len(out_lines(n)); busy = bool(runs) and tg >= runs[0] and (tg < runs[0] + .45 or shown(n, tg)[0] < nl); PR.C(c, X0 + NW - 34, Y0 + 30, 10, '#e8503a' if busy else '#ffffff', 3); press and PR.plate(c, X0 + 800, Y0 + 30, 'Shift + Enter', tg - runs[0], 34, '#f4d35e', pad=18)
    if any(k is not None for _, k in CELLS[n]['runs']) and shown(n, tg)[0] >= 2:                                                   # training: the two numbers that matter, big
        l = out_lines(n)[:shown(n, tg)[0]]; q = [x for x in l if 'val_accuracy' in x]; f = lambda key: 100 * float(re.search(r'(?<!_)' + key + r': ([\d.]+)', q[-1])[1]); bx, by = X0 + NW - 306, TOP + 14; PR.R(c, bx, by, 292, 158, 12, '#24433a', 5); text(c, 'epoch %d' % len(q), bx + 146, by + 36, 34, YEL)
        for k, (nm, key, col) in enumerate((('training', 'accuracy', (.5, 1, .6)), ('practice', 'val_accuracy', RED))): text(c, nm, bx + 18, by + 84 + 50 * k, 38, col, font='Patrick Hand', bold=False, align='l'); text(c, '%.0f%%' % f(key), bx + 274, by + 88 + 50 * k, 52, col, font='Patrick Hand', bold=False, align='r')
    card(c, tg, n); tx, rx, fy, z = 1500, 1762, 1012, .84; tk, rk = {}, people or {}; sp = SH.speaking('TEACHER', tg)
    if mark and sp:
        sx, sy = tx - 40 * z, fy - 178 * z; gx, gy = mark[0] + mark[2], mark[1] + mark[3] / 2; a = math.atan2(-(gx - sx), gy - sy); tk['armR'] = a; hx, hy = sx - math.sin(a) * 86 * z, sy + math.cos(a) * 86 * z; d = math.hypot(gx - hx, gy - hy); l = min(d - 6, 300); line(c, hx, hy, hx + (gx - hx) / d * l, hy + (gy - hy) / d * l, 9, rgb('#6b4a2e')); PR.C(c, hx + (gx - hx) / d * l, hy + (gy - hy) / d * l, 7, '#ffffff', 3)
    typing = any(tt <= tg < tt + 2 for tt, _ in CELLS[n]['types']); typing and rk.update(armL=.9 + .2 * math.sin(tg * 25), armR=-.9 + .2 * math.sin(tg * 27)); LS.teacher(c, tx, fy, z, flip=True, **tk); LS.model(c, rx, fy, z * .95, **{'flip': True, **rk}); SH.fin(c, tg, .06)
