"""
DEEP LEARNING PROJECT FOR BEGINNERS: BUILD A DOG BREED PREDICTOR - The Code Artist. 16:9.
    python video.py all       voices -> render (keeps finished parts) -> sound -> mp4 + srt + timeline + description + thumbnail
    python video.py stills | thumb | voice | render | mix | chapters | qa
script.py = the words   pages.py = the chalkboard   sets.py = the other places   dogs.py = the breeds   data.py = all the numbers
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, props as PR, script, pages as PG, sets as S
VOICES = {'NAR': ('en-US-GuyNeural', '-4%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'), 'TEACHER': ('en-US-EmmaNeural', '-6%', '+2Hz')}
TITLE = 'Deep Learning Project for Beginners - Build a Dog Breed Predictor'
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
L = script.lines(); SH = Show(OUT, L, VOICES, TITLE + '.mp4', part_label='DEEP LEARNING PROJECT'); at, T, sfx = SH.at, SH.T, SH.sfx; LS = Lesson(SH); PG.bind(SH); S.bind(SH, LS)
SH.captions = True                                      # subtitles inside the picture. False = only the .srt file
SH.description = open(os.path.join(HERE, 'description.txt'), encoding='ascii').read()
order = [l[0] for l in L]; BK = PG.Book([i for i in order if SH.SPK[i] != 'CARD'])
MOOD = dict(happy='h1 h3 a8 b4 b8 c8 d11 e2 f3 f15 g10 j2 j4 j6 j9 l2 m8 m14 m17 n3 q6 q7 q9 r6 r15 r18 t2 t5 t13 v2 v8 v15 w1 z1 z7 x5 x7 x9 k1 k3'.split(), worried='a4 c1 c4 d4 e9 f7 f10 g2 k5 m2 o3 p8 p15 q11 q14 q17 u2 v4 y2 y12 t15 z9'.split(), shocked='e6 f5 f14 c6 p13 y5 w5'.split(), angry='t7 v12'.split()); MOOD = {i: m for m, q in MOOD.items() for i in q}
def mood(tg):
    k = {}
    for i, m in MOOD.items():
        if T[i][0] - .2 <= tg <= T[i][1] + .4: k['mood'] = m; k['squash'] = M.wobble(tg - T[i][0], .1) if m == 'shocked' else 0
    return k
def wire():
    """the teacher points at what she says, the robot goes to the board to write what he says"""
    by, run, last = {}, [], -9
    for p in BK.P:
        for it in p[2]: by.setdefault(it[7], []).append(it)
    for i in order + [None]:
        if i in by and SH.SPK[i] == 'MODEL': run.append(i)
        elif run: n = by[run[-1]][-1]; LS.robot_board(T[run[0]][0] - .4, T[run[-1]][1] + .25, (n[2], n[3] - 15)); run = []
        if i in by and SH.SPK[i] == 'TEACHER': [LS.points.append((t, T[i][1] + .2, (x, y - 15))) for t, _, x, y, _, col, _, _ in sorted(by[i], key=lambda q: q[0]) if col != PG.GREY]
    for t in sorted(it[0] for q in by.values() for it in q):
        if t - last > .35: sfx(t, 'chalk', .42); last = t
wire()
# teacher lines that explain a picture: she points at it
for i, w, xy in (('b2', 'sun is', (350, 250)), ('b2', 'rain is', (350, 560)), ('b10', 'put several', (285, 365)), ('b10', 'then a second', (555, 365)), ('b10', 'and a third', (825, 365)), ('b12', 'the first', (285, 600)), ('b12', 'the next', (825, 600)), ('b12', 'and the last', (1095, 600)), ('a7', 'examples', (345, 575)), ('a7', 'finds', (1075, 575)), ('e5', 'one dark', (625, 270)), ('e5', 'moves', (775, 505)), ('f4', 'one straight', (430, 400)), ('g1', 'blue at', (320, 390)), ('g1', 'orange at', (700, 390)), ('g1', 'and blue at', (1080, 390)), ('j8', 'the corners', (520, 290)),
                 ('m4', 'three dark', (500, 310)), ('m4', 'my window', (400, 440)), ('m11', None, (920, 440)), ('m13', 'nine exactly', (770, 610)), ('m16', None, (390, 370)), ('m18', 'one', (400, 390)), ('o4', 'the big', (345, 440)), ('o5', 'the second', (700, 490)), ('o6', 'the third', (1055, 490)), ('q10', "here's", (560, 500)), ('r8', 'we flip', (567, 360)), ('r8', 'we turn', (834, 360)), ('r8', 'or we zoom', (1100, 360)), ('r20', 'the stanford', (330, 420)), ('t3', 'this table', (560, 430)), ('t6', None, (780, 455)), ('t6', 'thirteen', (560, 455)), ('t6', 'and twelve', (690, 455)), ('t14', 'a little', (1050, 270)), ('v9', None, (330, 560)), ('w2', None, (700, 330)), ('z6', None, (510, 420)), ('z8', None, (510, 420)), ('c2', None, (550, 560)), ('c3', None, (305, 480)), ('d9', 'a photo is', (420, 400)), ('d10', None, (400, 420))): LS.point(i, w, xy)
for a, z, xy in (('b4', 'b4', (900, 250)), ('b6', 'b6', (1150, 320)), ('f5', 'f5', (430, 400)), ('g2', 'g2', (600, 420)), ('m6', 'm6', (470, 580)), ('m8', 'm8', (620, 580)), ('m10', 'm10', (770, 580)), ('m12', 'm14', (920, 580)), ('m19', 'm19', (900, 390)), ('o7', 'o7', (900, 660)), ('q6', 'q7', (640, 400)), ('e6', 'e6', (700, 420))):
    if not any(t0 < T[z][1] and t1 > T[a][0] for t0, t1, _ in LS.board): LS.robot_board(T[a][0] - .4, T[z][1] + .25, xy)
LS.board.sort(); LS.points.sort(key=lambda q: q[0])
# robot lines where the board must stay in the picture
WIDE = 'h6 a2 a4 b11 c4 c6 c8 d8 e6 e9 f3 f7 f10 g10 j2 j4 j6 j9 j14 m2 m17 n3 n8 p4 p13 q3 q9 q11 q14 q17 r9 r15 r18 t5 v2 v4 v12 y5 y9 z7 z9 w5 x9'.split(); CLOSE = 'a8 c11 m19 o1 e2 t2 t15 v15 q9 r2 y2 y12 x7'.split(); _cam = LS.camera
CLOSE_T = 'c12 e14 x5 z10 y11 t9 n4'.split()             # teacher lines shown from close up; in all others the board stays visible
def camera(a, b, extra=None):
    out = []
    for k in _cam(a, b, extra):
        i = next((j for j in T if abs(k[0] - T[j][0] + .08) < .01), None); sp = SH.SPK.get(i)
        out.append((k[0], 900, 470, 1.0) if sp == 'MODEL' and i in WIDE and i not in CLOSE else (k[0], 900, 480, .98) if sp == 'TEACHER' and i not in CLOSE_T else k)
    return out
LS.camera = camera
def lesson(c, t, tg): classroom2(c, tg, BK.draw, LS.people(tg, mood(tg), {}), theme='day'); SH.fin(c, tg, .4)
PLAN = [('h1', S.gallery, 'cold', 'room', S.gallery_cam), ('h4', lesson, 'intro', 'room', camera)]
CUT = {'d1': [('d2', S.show, 'show', 'crowd', S.show_cam), ('d6', 'after_show')], 'e1': [('k1', S.park, 'park', 'forest', S.park_cam), ('e3', 'after_park')], 'g1': [('l1', S.hill, 'hill', 'winter', None), ('j11', 'after_hill')], 'r1': [('s1', S.veteran, 'veteran', 'hall', S.veteran_cam), ('r4', 'after_veteran')], 't1': [('u1', S.snowy, 'snowy', 'winter', S.snowy_cam), ('t8', 'after_snow')]}
for k, i in enumerate(order):
    if SH.SPK[i] != 'CARD': continue
    f = order[k + 1]; PLAN += [(i, S.card(i, len(PLAN)), 'card', None, None), (f, lesson, 'L' + f, 'room', camera)]
    if f in CUT: (a, n2) = CUT[f]; PLAN += [a, (n2[0], lesson, n2[1], 'room', camera)]
SCENES = build_scenes(SH, PLAN)
SH.trans('intro', 'whip', dir='left'); SH.trans('show', 'portal_in', board=True, dur=.9); SH.trans('after_show', 'push', dir='left'); SH.trans('park', 'portal_in', board=True, dur=.9); SH.trans('after_park', 'tear'); SH.trans('hill', 'portal_in', board=True, dur=.9); SH.trans('after_hill', 'portal_out', board=True, dur=.9); SH.trans('veteran', 'push', dir='up'); SH.trans('after_veteran', 'portal_out', board=True, dur=.9); SH.trans('snowy', 'portal_in', board=True, dur=.9); SH.trans('after_snow', 'whip', dir='right')
E.SHAKES[:] = [(at('q8', 'ninety'), 9), (at('y4', 'thirty'), 12), (at('y8', 'fifty'), 12), (at('t6', 'and twelve'), 8), (at('v3'), 12), (at('p14'), 7), (at('r17', 'ninety'), 9)]
for i in ('j11', 'j12', 'n5', 'o8', 'o10', 'p10', 'p11', 'q1', 'r11', 'r12', 't11', 'v17', 'y3', 'z3', 'z4', 'z5'): [sfx(T[i][0] + k, 'typing', .6) for k in range(2)]
for i, w, k, g in (('h1', 'chihuahua', 'pop2', .8), ('h4', 'ninety three', 'ding', .6), ('h4', 'called a flower', 'trombone', .4), ('b4', 'that makes', 'chime', .7), ('b6', 'minus three', 'plink_lo', .6), ('b7', 'it says', 'down', .4), ('c4', "i'm three", 'buzz', .35), ('c6', "it's three", 'boing', .6), ('c8', 'six', 'chime', .8), ('d2', 'twenty thousand', 'riser', .4), ('d11', "that's", 'ding', .6), ('k1', 'husky!', 'pop2', .8), ('k2', 'cat', 'thunk', .8), ('e8', 'twelve', 'plink_lo', .5), ('e8', 'seventeen', 'plink', .5), ('e8', 'twenty five', 'plink', .5), ('e8', 'twenty eight', 'plink_hi', .6), ('f5', 'no. like', 'buzz', .35), ('f5', 'no! wherever', 'buzz', .35), ('f6', 'forty', 'trombone', .5), ('f9', 'forty', 'trombone', .5), ('f14', 'times six', 'ding', .6), ('g2', "it can't", 'buzz', .4), ('g10', 'it works', 'applause', .4), ('j2', None, 'ding', .6), ('j4', None, 'ding', .7), ('j6', 'ninety', 'applause', .5), ('j12', 'ninety nine', 'ding', .6), ('j13', 'forty', 'trombone', .4), ('m6', 'i get', 'plink_lo', .5), ('m8', 'nine!', 'plink_hi', .6), ('m10', "it's nine", 'plink_hi', .6), ('m12', "that's", 'plink_lo', .5), ('m14', None, 'chime', .8), ('m19', None, 'ding', .6), ('m20', None, 'slide', .4),
    ('o6', 'safe', 'thunk', .7), ('p14', None, 'ratchet', .6), ('p14', 'four hundred', 'bell', .5), ('q6', None, 'plink', .5), ('q6', 'thirty', 'plink', .5), ('q6', 'forty', 'plink', .6), ('q6', 'fifty', 'plink_hi', .6), ('q7', None, 'plink_hi', .6), ('q7', 'eighty', 'plink_hi', .6), ('q7', 'ninety', 'ding', .7), ('q8', 'ninety', 'applause', .6), ('q10', "here's", 'down', .6), ('q13', 'twenty', 'trombone', .6), ('r14', 'eighty', 'riser', .4), ('r17', 'ninety', 'applause', .7), ('r4', 'freeze', 'freeze', .6), ('t6', 'and twelve', 'buzz', .5), ('t12', 'ninety three', 'ding', .7), ('v3', None, 'trombone', .6), ('v13', "i'm not", 'ding', .6), ('y4', 'thirty', 'burst', .5), ('y8', 'fifty', 'burst', .5), ('z7', None, 'applause', .5), ('z9', None, 'bell', .6), ('w3', 'seventy', 'ding', .6), ('w4', 'ninety', 'chime', .7), ('x8', None, 'pop2', .6)): sfx(at(i, w) if w else T[i][0] + .15, k, g)
for i in 'h3 a3 a5 b11 c11 d8 k5 f7 m19 o3 p15 q9 q17 r18 t2 t7 u2 v12 v15 y2 y9 x5 x7 x9'.split(): sfx(T[i][1] + .08, 'rimshot', .42)
for w in ('chihuahua', 'pug', 'beagle', 'golden', 'labrador', 'german', 'husky', 'malamute', 'rottweiler', 'samoyed'): sfx(at('d3', w), 'pop2', .6)
for i in ('c8', 'g10', 'j6', 'm14', 'd11', 'z9'): LS.high_five(T[i][1] + .05); sfx(T[i][1] + .05, 'clap', .8)
def stills_times(): return [T[i][1] - .05 if sp != 'CARD' else T[i][0] + 1.2 for i, sp, *_ in L] + [q for tr in SH.TR for q in (tr.t0 + .05, (tr.t0 + tr.t1) / 2, tr.t1 - .05)]
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('thumb', 'all', 'render'): S.thumb(os.path.join(OUT, TITLE + ' - thumbnail.png'))
    if cmd != 'thumb': sys.argv = [sys.argv[0], cmd] + sys.argv[2:]; SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=523, bpm=86))
