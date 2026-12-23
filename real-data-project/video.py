"""
BUILD YOUR FIRST MACHINE LEARNING PROJECT WITH REAL DATA - The Code Artist. 16:9, about 47 minutes.
    python video.py all       voices -> render (keeps finished parts) -> sound -> mp4 + srt + thumbnail
    python video.py stills | thumb | voice | render | mix | chapters
script.py = the words    pages.py = the chalkboard    sets.py = the places outside    steps.py = the real project code    numbers.json = its results
"""
from kit import *
import sets as S
TITLE = 'Build Your First Machine Learning Project With Real Data'
OUT = os.path.join(HERE, 'out', 'lesson'); os.makedirs(OUT, exist_ok=True)
L = script.lines(); SH = Show(OUT, L, VOICES, TITLE + '.mp4', part_label='REAL DATA PROJECT'); at, T = SH.at, SH.T; LS = Lesson(SH); PG.bind(SH); S.bind(SH, LS); sfx = SH.sfx
OUTSIDE = {'h1': ('h5', S.storm, 'storm', 'party', S.storm_cam), 'p1': ('p8', S.sunny, 'street', 'crowd', S.sunny_cam), 'd1': ('d4', S.desert, 'desert', 'winter', S.desert_cam), 'w1': ('w5', S.airport, 'airport', 'hall', S.airport_cam), 'z11': ('z13', S.prairie, 'prairie', 'winter', S.prairie_cam), 'mm1': ('mm6', S.sunny, 'street2', 'crowd', S.sunny_cam)}
order = [l[0] for l in L]; out_ = set()
for a, v in OUTSIDE.items(): out_.update(order[order.index(a):order.index(v[0]) + 1])
BK = PG.Book([i for i in order if SH.SPK[i] != 'CARD' and i not in out_]); wire(SH, LS, BK)
WIDE = set('t1 t3 q6 a9 c6 e3 e7 e9 f2 g2 g4 g6 g9 g11 k6 k8 l2 l5 m3 m6 m7 m8 m10 m12 m15 m19 n2 o3 o8 o9 o11 o13 o16 o19 r4 r8 r10 r16 r18 t7 t9 u2 u4 u7 u9 u10 u11 u15 v3 v9 v11 v13 v16 v19 xx2 xx7 xx11 xx13 y2 y7 y9 y12 y14 y16 aa2 aa5 aa9 aa11 bb4 cc4 dd6 dd9 dd12 ee3 ee5 ff3 ff6 gg5 gg9 hh2 hh4 hh6 hh8 hh10 hh12 kk4'.split())          # robot lines where the board must stay in the picture
FACE = set('i1 i3 j1 j3 q3 t2 t12 v2 y3 cc9 dd2 gg1 gg8 ee1'.split())                                                   # teacher lines where her face matters more than the board
_cam = LS.camera
def camera(a, b, extra=None):
    K = []
    for k in _cam(a, b, extra):
        i = next((i for i in order if abs(k[0] - T[i][0] + .08) < .01), None); w = i in WIDE or (SH.SPK.get(i) == 'TEACHER' and i not in FACE); K.append((k[0], 900, 480, .98) if w else k)
    return K
LS.camera = camera
def lesson(c, t, tg): classroom2(c, tg, BK.draw, LS.people(tg, mood(T, tg), {}), theme='day'); SH.fin(c, tg, .4)
PLAN = []; inside = False; n = 0
for k, i in enumerate(order):
    if SH.SPK[i] == 'CARD': PLAN.append((i, SH.card(i), 'card', None, None)); inside = False
    elif i in OUTSIDE: _, fn, nm, amb, keys = OUTSIDE[i]; PLAN.append((i, fn, nm, amb, keys)); inside = False
    elif i not in out_ and not inside: PLAN.append((i, lesson, 'L' + i, 'room', LS.camera)); inside = True
SCENES = build_scenes(SH, PLAN)
SH.trans('Li1', 'whip', dir='left'); SH.trans('Lq1', 'push', dir='up'); SH.trans('desert', 'portal_in', board=True, dur=.9); SH.trans('Le1', 'portal_out', board=True, dur=.9); SH.trans('Lxx1', 'push', dir='left'); SH.trans('prairie', 'portal_in', board=True, dur=.9); SH.trans('Ly4', 'tear'); SH.trans('street2', 'iris')
E.SHAKES[:] = [(at('h3', 'twenty two'), 14), (at('v16', 'minus'), 14), (at('v16', 'and plus'), 14), (T['l5'][0], 9), (at('gg9', 'minus'), 13), (at('w4', 'ten thousand'), 10), (T['v19'][0] + .3, 9)]
for i in ('s5', 'a2', 'b7', 'c4', 'e1b', 'e10', 'j9', 'l3', 'm17', 'o18', 'r13', 't19', 'u14', 'v18', 'xx12', 'y11', 'bb6', 'bb7', 'dd5', 'ff5', 'gg2'): [sfx(T[i][0] + k, 'typing', .7) for k in range(2)]; sfx(T[i][1] - .6, 'ding', .5)
for i, w in (('i2', 'raw'), ('i2', 'repair'), ('i2', 'train'), ('i2', 'test'), ('i2', 'honestly'), ('q4', 'warm'), ('q4', 'raining'), ('q4', 'holiday'), ('r7', 'for mist'), ('r7', 'for rain'), ('h1', 'three thousand'), ('p8', 'how many'), ('w2', 'the fee'), ('d2', 'zero')): sfx(at(i, w), 'pop2', .8)
for i in ('hh2', 'hh4', 'hh6', 'hh8', 'hh10', 'hh12'): sfx(T[i][0] + .15, 'bell', .4)
[sfx(T['h2'][0] + k * 1.7, 'swoosh', .6) for k in range(7)]; sfx(T['h2'][0] + .2, 'boom', .7); sfx(T['h3'][0], 'trombone', .6); [sfx(at('d2', 'it was raining') + k * .5, 'rustle', .4) for k in range(8)]; sfx(at('d4', 'broken'), 'thunk', .8); sfx(at('w3', 'and my big'), 'thunk', .9); sfx(at('w4', 'ten thousand'), 'register', .8); sfx(T['j5'][0] + 3, 'paper', .8)
sfx(at('dd4', 'open it'), 'tear', .9); sfx(at('dd5', 'and the average'), 'riser', .6); sfx(at('dd5', 'four hundred'), 'bell', .6); sfx(T['z11'][0] + .2, 'whistle', .7); [sfx(at('z12', w), 'whip', .8) for w in ('useless', 'not small', 'and a clue')]; sfx(T['z13'][0], 'pop2'); sfx(T['mm1'][0] + .2, 'chime', .6); sfx(at('mm6', 'closer'), 'applause', .5)
def stills_times(): return [T[i][1] - .05 if sp != 'CARD' else T[i][0] + 1.2 for i, sp, *_ in L]
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('thumb', 'all', 'render'): S.thumb(os.path.join(OUT, TITLE + ' - thumbnail.png'))
    if cmd != 'thumb': sys.argv = [sys.argv[0], cmd] + sys.argv[2:]; SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=731, bpm=90))
