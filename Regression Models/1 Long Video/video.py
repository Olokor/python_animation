"""
EVERY LINEAR REGRESSION MODEL EXPLAINED - The Code Artist. 16:9, about 28 minutes.
    python video.py all       voices -> render (keeps finished parts) -> sound -> mp4 + srt + thumbnail
    python video.py stills    pictures of every moment into ./stills      python video.py thumb | voice | render | mix | qa | chapters
script.py = the words.  boards.py = the chalkboard.  sets.py = the worlds outside the classroom.  data.py = all the numbers.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, script, boards as B, sets as S
TITLE = 'Every Linear Regression Model Explained - Simple to Elastic Net'
VOICES = {'NAR': ('en-US-GuyNeural', '+0%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'), 'TEACHER': ('en-US-EmmaNeural', '-2%', '+2Hz')}
L = script.lines(); SH = Show(HERE, L, VOICES, TITLE + '.mp4', part_label='REGRESSION MODELS'); at, T = SH.at, SH.T; LS = Lesson(SH); B.bind(SH); S.bind(SH, LS); sfx = SH.sfx
BOARD_IDS = {i for i, s, *_ in L if s != 'CARD' and i[0] not in 'efkn'}
# ---- pointing and walking to the board come straight from the notes
by = {}
for n in B.NOTES: by.setdefault(n[0], []).append(n)
order = [l[0] for l in L]; run = []
for i in order + [None]:
    hit = i in by and SH.SPK.get(i) == 'MODEL'
    if hit: run.append(i)
    elif run: n = by[run[-1]][-1]; LS.robot_board(T[run[0]][0] - .5, T[run[-1]][1] + .25, (n[3], n[4] - 15)); run = []
    if i in by and SH.SPK[i] == 'TEACHER':
        for n in by[i]:
            if n[6] != B.GREY: LS.point(i, n[1], (n[3], n[4] - 15))
for i, xy in (('i8', (640, 420)), ('j6', (520, 480)), ('l7', (480, 520)), ('u1', (400, 210)), ('u3', (400, 290)), ('u5', (400, 370)), ('u7', (400, 455)), ('u9', (400, 535)), ('u11', (400, 620)), ('o5', (480, 400)), ('o7', (480, 400)), ('l5', (480, 520)), ('t4', (480, 420)), ('w2', (640, 400)), ('s1', (470, 400)), ('o13', (350, 420)), ('c12', (B.PO.X(3), B.PO.Y(20)))): LS.point(i, None, xy)
for a, b, xy in (('l2', 'l8', (480, 500)), ('o4', 'o8', (480, 380)), ('s2', 's2', (470, 400)), ('b4', 'b4', (690, 440)), ('b10', 'b10', (780, 400)), ('j5', 'j5', (520, 500))): LS.robot_board(T[a][0] - .5, T[b][1] + .25, xy)
WIDE = 'a3 c13 d3 d7 j1 o17 u2 u4 u6 u8 u10 u12 w4'.split()             # lines where the board must stay in the picture
_cam = LS.camera
def camera(a, b, extra=None): return [((k[0], 900, 480, .98) if any(abs(k[0] - T[i][0] + .08) < .01 for i in WIDE) else k) for k in _cam(a, b, extra)]
LS.camera = camera
for i in ('b10', 'c7', 'd8', 'g6', 's2', 'l8', 'u12', 'w9'): LS.high_five(T[i][1] + .1)
MOOD = dict(happy='h1 a12 a14 b6 b10 c7 d8 d11 g6 i1 i3 l4 l11 o14 s2 s4 t9 u2 u4 u8 u10 u12 w5 w8', worried='h5 a9 c15 d16 i9 m2 r3 t1 l16', shocked='h3 c13 g2 i6 j5 l13 o8 o12 q6 v3', angry='j2')
MOOD = {i: m for m, s in MOOD.items() for i in s.split()}
def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in MOOD.items():
        if T[i][0] - .2 <= tg <= T[i][1] + .4:
            rk['mood'] = m
            if m == 'shocked': rk['squash'] = M.wobble(tg - T[i][0], .11)
    if T['h2'][0] < tg < T['h3'][0]: rk['gaze'] = (.8, 0)
    if T['v4'][0] < tg < T['v4'][1] + .5: tk.update(lid=.45)
    classroom2(c, tg, B.board, LS.people(tg, rk, tk), theme='day'); SH.fin(c, tg, .4)
PLAN = []; names = []
def add(i, fn, name, amb='room', keys=LS.camera): PLAN.append((i, fn, name, amb, keys))
add('h1', lesson, 'cold', keys=lambda a, b: [k for k in LS.camera(a, b) if k[0] > T['h1'][1]] + [(a, 900, 470, 1.0)])
inner = dict(d1=[('e1', S.plane, 'plane', 'winter', None), ('d10', lesson, 'after_plane', 'room', LS.camera)], f1=[], k1=[], m1=[('n1', S.prairie, 'prairie', 'winter', S.prairie_cam), ('o1', lesson, 'after_prairie', 'room', LS.camera)])
for k, i in enumerate(order):
    if SH.SPK[i] != 'CARD': continue
    f = order[k + 1]; add(i, SH.card(i), 'card', None, None)
    if f == 'f1': add('f1', S.cafe, 'cafe', 'party', S.cafe_cam); add('g1', lesson, 'after_cafe')
    elif f == 'k1': add('k1', S.park, 'park', 'forest', S.park_cam); add('l1', lesson, 'after_park')
    else:
        add(f, lesson, 'L' + f)
        for p in inner.get(f, []): PLAN.append(p)
SCENES = build_scenes(SH, PLAN)
SH.trans('plane', 'portal_in', board=True, dur=.9); SH.trans('after_plane', 'portal_out', board=True, dur=.9); SH.trans('after_cafe', 'whip', dir='left'); SH.trans('after_park', 'portal_out', board=True, dur=.9)
SH.trans('prairie', 'push', dir='left'); SH.trans('after_prairie', 'tear')
E.SHAKES[:] = [(T['h3'][0] + .1, 14), (at('c13', 'jumped'), 10), (at('i9', 'plus one'), 14), (at('o8', 'zero!'), 10), (at('f6', 'who is'), 9)]
def plan_sfx():
    s = sfx
    for n in B.NOTES: s(at(n[0], n[1]) if n[1] else T[n[0]][0] + .1, 'chalk', .45)
    for h in LS.fives: s(h, 'clap', .9)
    for i in ('b13', 'd13', 'g10', 'l14', 'o16', 's6', 't10'): [s(T[i][0] + k, 'typing', .8) for k in range(4)]; s(T[i][1] - .6, 'ding', .7)
    for i in ('h3', 'c13', 'i6', 'g2', 'o12'): s(T[i][0], 'trombone' if i in ('h3', 'g2') else 'buzz', .6)
    for i in ('c4', 'c9', 'f6', 'h5', 'l16', 'm2', 's4', 'u10', 'v4', 'w8', 'b14', 'a14', 'o19'): s(T[i][1] + .08, 'rimshot', .5)
    for i, w in (('h6', 'simple'), ('h6', 'multiple'), ('h6', 'polynomial'), ('h6', 'ridge'), ('h6', 'lasso'), ('h6', 'elastic')): s(at(i, w), 'pop2', .8)
    for i in ('u2', 'u4', 'u6', 'u8', 'u10', 'u12'): s(T[i][0] + .15, 'bell', .4)
    for i in ('b10', 'c7', 'd8', 'l4', 'o8', 's2', 'w5'): s(T[i][0] + .5, 'chime', .6)
    for k in range(9): s(T['i9'][0] - .3 + k * .08, 'thunk', .35)
    for k in range(5): s(T['h1'][0] + .3 + k * .4, 'plink', .4)
    for w in ('ten, minus', 'or minus four'): s(at('j4', w), 'boing', .6)
    s(at('j5', 'now seven'), 'boing', .8); s(at('c12', 'palace'), 'register', .7); s(at('f2', 'what is'), 'slide', .4); s(at('f4', 'i can'), 'riser', .6); [s(T['f6'][0] + k * .3, 'ratchet', .5) for k in range(8)]
    s(T['n1'][0] + .2, 'whistle', .7); [s(at('n2', w), 'whip', .8) for w in ('ropes', 'pulls', 'zero. the')]; s(T['n3'][0], 'pop2'); s(at('k2', 'run towards'), 'boing', .5); s(at('k2', 'harder'), 'ratchet', .7)
    for k in range(5): s(lerp(at('t3', 'train on four'), at('t3', 'average'), k / 5), 'slide', .4)
    s(at('w9', 'close'), 'applause', .5)
plan_sfx()
def stills_times():
    out = []
    for i, sp, *_ in L: out.append(T[i][1] - .05 if sp != 'CARD' else T[i][0] + 1.2)
    return out + [lerp(tr.t0, tr.t1, q) for tr in SH.TR for q in (.25, .5, .8)]
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('thumb', 'all', 'render'): S.thumb(os.path.join(HERE, TITLE + ' - thumbnail.png'))
    if cmd != 'thumb': sys.argv = [sys.argv[0], cmd] + sys.argv[2:]; SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=417, bpm=92), audition_args=('TEACHER', [VOICES['TEACHER']]))
