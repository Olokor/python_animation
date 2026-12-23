"""kit.py - joins words, pages, people and sound. Used by video.py (the lesson) and by short1.py ... short8.py."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, props as PR, script, pages as PG
VOICES = {'NAR': ('en-US-GuyNeural', '-4%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'), 'TEACHER': ('en-US-EmmaNeural', '-6%', '+2Hz')}       # a little slower than before
MOOD = dict(happy='q2 s3 a9 b8 c2 e7 e9 g2 g9 g14 j2 l2 m10 m12 m15 n2 o9 o11 o13 o19 r2 r18 t1 t3 t7 u4 u7 u10 u15 v1 v3 v9 xx7 xx11 xx13 y9 y14 y16 bb4 cc4 dd6 dd9 dd12 hh2 hh4 hh6 hh8 hh10 hh12 gg3 ff1 kk4 z1', worried='i4 a3 c6 f4 j4 j7 k1 m6 m7 m8 m19 r4 r10 t9 t11 t13 t18 u2 v11 v13 v19 aa5 aa9 bb8 cc7 dd1 ee5 ee9 ff6 x1', shocked='l5 v5 v16 xx2 e3 ee3 gg9 f6 o1', angry='aa11 y7')
MOOD = {i: m for m, q in MOOD.items() for i in q.split()}
def wire(SH, LS, BK):
    """the teacher points at what she says, the robot goes to the board to write what he says"""
    T, sfx = SH.T, SH.sfx; by = {}; order = [l[0] for l in SH.L]; run = []
    for p in BK.P:
        for it in p[2]: by.setdefault(it[7], []).append(it)
    for i in order + [None]:
        if i in by and SH.SPK[i] == 'MODEL': run.append(i)
        elif run: n = by[run[-1]][-1]; LS.robot_board(T[run[0]][0] - .4, T[run[-1]][1] + .25, (n[2], n[3] - 15)); run = []
        if i in by and SH.SPK[i] == 'TEACHER': [LS.points.append((t, T[i][1] + .2, (x, y - 15))) for t, _, x, y, _, col, _, _ in sorted(by[i], key=lambda q: q[0]) if col != PG.GREY]
    last = -9
    for t in sorted(it[0] for q in by.values() for it in q):
        if t - last > .35: sfx(t, 'chalk', .45); last = t
    for i, k, g in (('b3', 'ding', .7), ('c6', 'plink_lo', .5), ('e3', 'boing', .5), ('e7', 'chime', .7), ('e9', 'ding', .7), ('f2', 'buzz', .5), ('f4', 'riser', .4), ('j2', 'chime', .5), ('k6', 'ding', .5), ('k8', 'ding', .5), ('l5', 'boom', .4), ('m6', 'buzz', .3), ('m7', 'buzz', .3), ('m8', 'buzz', .4), ('m12', 'ding', .7), ('m15', 'chime', .8), ('n1', 'down', .5), ('n2', 'chime', .7), ('o9', 'ding', .7),
                    ('o11', 'cash', .6), ('o19', 'ding', .6), ('r4', 'trombone', .4), ('r8', 'pop2', .7), ('r10', 'pop2', .7), ('r18', 'chime', .8), ('t1', 'applause', .4), ('t9', 'trombone', .6), ('t13', 'buzz', .4), ('u9', 'plink', .6), ('u10', 'plink_hi', .7), ('u11', 'plink_lo', .7), ('u15', 'applause', .5), ('v9', 'chime', .6), ('v11', 'trombone', .6), ('v16', 'burst', .5), ('v19', 'boom', .5), ('xx11', 'ding', .6),
                    ('xx13', 'chime', .8), ('y7', 'cash', .6), ('y9', 'whistle', .6), ('y14', 'burst', .4), ('y16', 'applause', .5), ('aa5', 'boing', .5), ('aa9', 'trombone', .5), ('aa11', 'buzz', .5), ('bb4', 'ding', .7), ('cc4', 'applause', .6), ('dd6', 'applause', .6), ('dd12', 'chime', .7), ('ee3', 'boing', .6), ('ff6', 'down', .5), ('gg9', 'trombone', .6)):
        if i in T: sfx(T[i][0] + .55 * (T[i][1] - T[i][0]), k, g)
    for i in ('i4', 's3', 'f6', 'g14', 'j4', 'l2', 'u4', 'w5', 't3', 'y9', 'gg5', 'gg9', 'v16', 'dd12', 'mm5', 'z1'):
        if i in T: sfx(T[i][1] + .08, 'rimshot', .5)
    for i in ('e9', 'm15', 'r18', 'u15', 'xx13', 'y16', 'cc4', 'dd6', 'hh12'):
        if i in T: LS.high_five(T[i][1] + .05); sfx(T[i][1] + .05, 'clap', .9)
def mood(T, tg):
    k = {}
    for i, m in MOOD.items():
        if i in T and T[i][0] - .2 <= tg <= T[i][1] + .4: k['mood'] = m; k['squash'] = M.wobble(tg - T[i][0], .1) if m == 'shocked' else 0
    return k
# ------------------------------------------------------------------ one short = a few words here, everything else from script.py and pages.py
def make_short(n, file, hook, cover, seed, bg):
    from vlesson import VLesson, classroom_v, hook_banner
    s = script.SHORTS[n]; L = script.short(n); d = os.path.join(HERE, 'out', 'short%d' % n); os.makedirs(d, exist_ok=True)
    SH = Show(d, L, VOICES, s['title'] + '.mp4'); T = SH.T; VL = VLesson(SH); PG.bind(SH); BK = PG.Book([l[0] for l in L], n); wire(SH, VL, BK)
    h1, h2 = T['x1'], T['x2']; b1, b2 = min(h1[0] + 2.4, h1[1]), min(h2[0] + 2.0, h2[1]); SH.sfx(.2, 'whoosh', .7); SH.sfx(h2[0], 'pop2', .8)
    def scene(c, t, tg):
        hk = lambda c_: (hook_banner(c_, tg, hook[0], .1, b1, 980), hook_banner(c_, tg, hook[1], h2[0], b2, 980)); classroom_v(c, tg, BK.draw, VL.people(tg, mood(T, tg), {}), theme='day'); VL.fin(c, tg, s['head'], hook=hk)
    far = {i for i in T if SH.SPK[i] == 'MODEL'} & set('e7 m6 l2 o3 r4 u7 v9 v11 y12 y14 l5 n2 t7 ff6 f2 k6 k8 c6'.split())                         # robot lines where the picture matters more than his face
    keys = lambda a, b: [((k[0], 540, 960, 1.0) if any(abs(k[0] - T[i][0] + .08) < .01 for i in far) else k) for k in VL.camera(a, b) if k[0] > h2[1]] + [(a, 540, 960, 1.0)]
    SC = build_scenes(SH, [('x1', scene, 'short', 'room', keys)])
    def thumb():
        f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(f); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; vgrad(c, 0, 0, W, H, rgb(bg[0]), rgb(bg[1]))
        for i in range(22): a = i / 22 * 2 * math.pi; poly(c, [(540, 1150), (540 + math.cos(a) * 2200, 1150 + math.sin(a) * 2200), (540 + math.cos(a + .14) * 2200, 1150 + math.sin(a + .14) * 2200)]); fill(c, (1, 1, 1), .16)
        robot(c, 540, 1960, 2.5, mood=cover[2], armL=2.5, armR=2.5)
        for q, y, z, col in ((cover[0], 360, 200, '#fff275'), (cover[1], 580, 160, '#ffffff')): z = min(z, z * 940 / max(1, text_width(c, q, z))); PR.bigtext(c, q, 540, y, z, col, 1, 18)
        f.write_to_png(os.path.join(d, s['title'] + ' - thumbnail.png')); print('thumbnail saved')
    def stills_times(): return [T[i][1] - .05 for i, *_ in L] + [1.2]
    def main():
        cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'; sys.argv = [sys.argv[0], cmd] + sys.argv[2:]
        if cmd in ('thumb', 'all'): thumb()
        if cmd != 'thumb': SH.main(os.path.abspath(file), SC, stills_times, dict(mood='warm', seed=seed, bpm=92))
    return dict(SH=SH, SC=SC, main=main, stills=stills_times, BK=BK)
