"""kit.py - joins words, pages, people and sound. Used by video.py (the lesson) and by short1.py ... short8.py."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, props as PR, script, pages as PG
VOICES = {'NAR': ('en-US-GuyNeural', '-4%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'), 'TEACHER': ('en-US-EmmaNeural', '-6%', '+2Hz')}       # a little slower than before
MOOD = dict(happy='h1 a4 a6 a12 b3 b11 b13 b18 c3 c6 d11 d13 f4 g10 i1 i3 i5 o6 u2 u4 u6 u8 u10 u12 w4 x1 z1 l10 l12 s4 m2', worried='a2 b4 b5 b7 c1 d1 i9 i11 r8 l7 f2 h3', shocked='c8 g4 g7 i7 j3 l5 m4 o11 r4 f6', angry='j5 o8')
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
    for i, k, g in (('b7', 'buzz', .4), ('b11', 'ding', .7), ('b13', 'chime', .8), ('a12', 'chime', .7), ('c8', 'boing', .7), ('d11', 'chime', .8), ('d13', 'ding', .7), ('g4', 'trombone', .4), ('g9', 'plink', .6), ('g10', 'plink_hi', .7), ('g12', 'plink_lo', .7), ('i3', 'chime', .6), ('i7', 'trombone', .6), ('j3', 'burst', .5), ('l5', 'burst', .5), ('l7', 'trombone', .5), ('m4', 'buzz', .5), ('o4', 'plink', .6), ('o6', 'cash', .6), ('o8', 'buzz', .6), ('o11', 'applause', .4), ('r4', 'ding', .6)):
        if i in T: sfx(T[i][0] + .55 * (T[i][1] - T[i][0]), k, g)
    for i in ('h3', 'c6', 'i9', 'i11', 'm2', 'r2', 'f6', 'l7', 's4', 'u10', 'w4', 'z1'):
        if i in T: sfx(T[i][1] + .08, 'rimshot', .5)
    for i in ('b11', 'd11', 'g12', 'o11', 'u12'):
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
    far = {i for i in T if SH.SPK[i] == 'MODEL'} & set('a4 g7 i3 i5 c8 d6'.split())                         # robot lines where the picture matters more than his face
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
