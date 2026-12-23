"""kit.py - one engine for all six shorts (9:16). Each short file gives its words, its notes and its drawings."""
import os, sys
os.environ['CA_VERTICAL'] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, engine as E
from engine import *
from toolkit import *
from vlesson import *
from vlesson import IX0, IY0, IX1, IY1
import motion as M, props as PR, data as D, boards as B
from lesson import mat
from boards import curve, pts, gaps, ticks, frac, bell, bars, twins, axes, GRN, GREY, ORG, big
VOICES = {'NAR': ('en-US-GuyNeural', '+2%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-4%', '+0Hz'), 'TEACHER': ('en-US-EmmaNeural', '+0%', '+2Hz')}
SAY = {'NumPy': 'num pie', 'scikit-learn': 'sigh kit learn', 'A I': 'A.I.'}; WHO = dict(N='NAR', T='TEACHER', R='MODEL')
def spoken(t):
    for a, b in SAY.items(): t = t.replace(a, b)
    return t
class Short:
    """title = file name; head = words on the header; text = script rows 'id SPEAKER words'; notes as in boards.py; pages [(line id, draw)]"""
    def __init__(s, file, n, title, head, text, cover, seed, mood='warm', bpm=100):
        L = []
        for raw in text.strip().split('\n'):
            i, w, t = raw.strip().split(' ', 2); gap = .2
            while t.endswith('~'): t = t[:-1]; gap += .45
            L.append((i, WHO[w], t, spoken(t) if spoken(t) != t else None, gap))
        L[-1] = L[-1][:4] + (1.0,)                              # the last word is heard before the picture fades
        s.dir = os.path.join(HERE, 'out', 'short%d' % n); os.makedirs(s.dir, exist_ok=True); s.file, s.title, s.head, s.cover, s.ak = os.path.abspath(file), title, head, cover, dict(mood=mood, seed=seed, bpm=bpm)
        s.SH = Show(s.dir, L, VOICES, title + '.mp4'); s.at, s.T = s.SH.at, s.SH.T; s.VL = VLesson(s.SH); B.bind(s.SH); s.L = L
    def go(s, pages, notes, hook, happy='', shocked='', worried='', board=(), sounds=(), gone={}):
        SH, T, at, VL = s.SH, s.T, s.at, s.VL; s.pages, s.notes, s.hook, s.gone = pages, notes, hook, gone; by = {}; mood = {i: m for m, q in (('happy', happy), ('shocked', shocked), ('worried', worried)) for i in q.split()}; run = []
        for n in notes: by.setdefault(n[0], []).append(n); SH.sfx(at(n[0], n[1]) if n[1] else T[n[0]][0] + .1, 'chalk', .5)
        for i in [l[0] for l in s.L] + [None]:
            if i in by and SH.SPK[i] == 'MODEL': run.append(i)
            elif run: n = by[run[-1]][-1]; VL.robot_board(T[run[0]][0] - .4, T[run[-1]][1] + .2, (n[3], n[4] - 15)); run = []
            if i in by and SH.SPK[i] == 'TEACHER': [VL.point(i, n[1], (n[3], n[4] - 15)) for n in by[i] if n[6] != GREY]
        for a, b, xy in board: VL.robot_board(T[a][0] - .4, T[b][1] + .2, xy)
        for i, w, k, g in sounds: SH.sfx(at(i, w) if w else T[i][0], k, g)
        h_end = T[s.L[1][0]][1]; SH.sfx(.2, 'whoosh', .7); SH.sfx(T[s.L[1][0]][0], 'pop2', .8); SH.sfx(T[s.L[-2][0]][1] + .05, 'rimshot', .6)
        def board_(c, tg):
            ids = [p[0] for p in pages]; k = max([0] + [j for j, p in enumerate(ids) if tg >= T[p][0] - .2]); a = T[ids[k]][0] - .21; b = T[ids[k + 1]][0] - .2 if k + 1 < len(ids) else 1e9
            c.save(); c.rectangle(IX0, IY0, IX1 - IX0, IY1 - IY0); c.clip()
            if pages[k][1]: pages[k][1](c, tg)
            for i, w, q, x, y, z, col in notes:
                t = at(i, w) if w else T[i][0] + .1
                if a <= t < b and tg > t and not ((i, w) in gone and tg > T[gone[i, w]][0] - .1): chalk(c, q, x, y, z, appear(tg, t, .3), col, maxw=2 * min(x - IX0, IX1 - x) - 20)
            c.restore()
        def scene(c, t, tg):
            rk = {}
            for i, m in mood.items():
                if T[i][0] - .2 <= tg <= T[i][1] + .3: rk['mood'] = m; rk['squash'] = M.wobble(tg - T[i][0], .1) if m == 'shocked' else 0
            h1, h2 = s.L[0][0], s.L[1][0]
            def hk(c): hook_banner(c, tg, hook[0], .1, T[h1][1] + .1); hook_banner(c, tg, hook[1], T[h2][0], T[h2][1] + .1)
            classroom_v(c, tg, board_, VL.people(tg, rk, {}), theme='day'); VL.fin(c, tg, s.head, hook=hk)
        keys = lambda a, b: [k for k in VL.camera(a, b) if k[0] > h_end] + [(a, 540, 960, 1.0)]
        s.SC = build_scenes(SH, [(s.L[0][0], scene, 'short', 'room', keys)])
    def thumb(s):
        f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(f); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; a_, b_, l1, l2, art = s.cover; vgrad(c, 0, 0, W, H, rgb(a_), rgb(b_))
        for i in range(22): a = i / 22 * 2 * math.pi; poly(c, [(540, 1150), (540 + math.cos(a) * 2200, 1150 + math.sin(a) * 2200), (540 + math.cos(a + .14) * 2200, 1150 + math.sin(a + .14) * 2200)]); fill(c, (1, 1, 1), .16)
        robot(c, 540, 1960, 2.5, mood='shocked', armL=2.5, armR=2.5); art(c); PR.bigtext(c, l1, 540, 330, 190, '#fff275', 1, 18); PR.bigtext(c, l2, 540, 530, 150, '#ffffff', 1, 16); f.write_to_png(os.path.join(s.dir, s.title + ' - thumbnail.png')); print('thumbnail saved')
    def stills_times(s): return [s.T[i][1] - .05 for i, *_ in s.L]
    def main(s):
        cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'; sys.argv = [sys.argv[0], cmd] + sys.argv[2:]
        if cmd in ('thumb', 'all'): s.thumb()
        if cmd != 'thumb': s.SH.main(s.file, s.SC, s.stills_times, s.ak)
P = Plot(170, 340, 930, 730, (0, 4), (0, 7)); PC = Plot(170, 340, 930, 730, (0, 4.3), (-.5, 7))
def code(tg, t0, t1, src, out, t_out, c, size=27, h=430): code_panel(c, IX0 + 12, IY0 + 30, IX1 - IX0 - 24, h, src, t0, t1, tg, size=size, out_lines=out, t_out=t_out)
END = 'Follow for more, and watch the full lesson on The Code Artist!'
