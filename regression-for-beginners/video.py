"""
EVERY LINEAR REGRESSION MODEL EXPLAINED FOR BEGINNERS - The Code Artist. 16:9, about 23 minutes.
    python video.py all       voices -> render (keeps finished parts) -> sound -> mp4 + srt + thumbnail
    python video.py stills | thumb | voice | render | mix | chapters
script.py = the words    pages.py = the chalkboard    sets.py = cafe, park, prairie    data.py = all the numbers
"""
from kit import *
import sets as S
TITLE = 'Every Linear Regression Model Explained for Beginners'
OUT = os.path.join(HERE, 'out', 'lesson'); os.makedirs(OUT, exist_ok=True)
L = script.lines(); SH = Show(OUT, L, VOICES, TITLE + '.mp4', part_label='REGRESSION FROM ZERO'); at, T = SH.at, SH.T; LS = Lesson(SH); PG.bind(SH); S.bind(SH, LS); sfx = SH.sfx
order = [l[0] for l in L]; BK = PG.Book([i for i in order if SH.SPK[i] != 'CARD']); wire(SH, LS, BK)
WIDE = 'h1 h3 a4 i3 i5 g7 u2 u4 u6 u8 u10 u12 c8 l10 m4 m6 b6 b10 c3 d2 d6 g1 g3 j1 l4 r8 r9 o5 u1 u3 u5 u7 u9 u11'.split()                                  # robot lines where the board must stay in the picture
_cam = LS.camera
LS.camera = lambda a, b, extra=None: [((k[0], 900, 480, .98) if any(abs(k[0] - T[i][0] + .08) < .01 for i in WIDE) else k) for k in _cam(a, b, extra)]
def lesson(c, t, tg): classroom2(c, tg, BK.draw, LS.people(tg, mood(T, tg), {}), theme='day'); SH.fin(c, tg, .4)
PLAN = []
def add(i, fn, name, amb='room', keys=None): PLAN.append((i, fn, name, amb, keys or LS.camera))
add('h1', lesson, 'cold')
for k, i in enumerate(order):
    if SH.SPK[i] != 'CARD': continue
    f = order[k + 1]; PLAN.append((i, SH.card(i), 'card', None, None))
    if f == 'f1': add('f1', S.cafe, 'cafe', 'party', S.cafe_cam); add('g1', lesson, 'after_cafe')
    else:
        add(f, lesson, 'L' + f)
        if f == 'j1': add('k1', S.park, 'park', 'forest', S.park_cam); add('l1', lesson, 'after_park')
        if f == 'm1': add('n1', S.prairie, 'prairie', 'winter', S.prairie_cam); add('o1', lesson, 'after_prairie')
SCENES = build_scenes(SH, PLAN)
SH.trans('after_cafe', 'whip', dir='left'); SH.trans('park', 'portal_in', board=True, dur=.9); SH.trans('after_park', 'portal_out', board=True, dur=.9); SH.trans('prairie', 'push', dir='left'); SH.trans('after_prairie', 'tear')
E.SHAKES[:] = [(at('i7', 'minus'), 14), (at('c8', 'jumped'), 10), (at('j3', 'one thousand'), 12), (at('l5', 'five'), 10), (at('f6', 'who is'), 9)]
for i in ('b17', 'd16', 'g15', 'l11', 'o13', 's3', 't8'): [sfx(T[i][0] + k, 'typing', .7) for k in range(2)]; sfx(T[i][1] - .6, 'ding', .6)
for i, w in (('h5', 'simple'), ('h5', 'multiple'), ('h5', 'polynomial'), ('h5', 'ridge'), ('h5', 'lasso'), ('h5', 'elastic')): sfx(at(i, w), 'pop2', .8)
for i in ('u2', 'u4', 'u6', 'u8', 'u10', 'u12'): sfx(T[i][0] + .15, 'bell', .4)
sfx(at('h3', 'press'), 'buttons', .8); sfx(at('f2', 'what is'), 'slide', .4); sfx(at('f4', 'i can'), 'riser', .6); [sfx(T['f6'][0] + k * .3, 'ratchet', .5) for k in range(8)]
sfx(T['n1'][0] + .2, 'whistle', .7); [sfx(at('n2', w), 'whip', .8) for w in ('ropes', 'pulls', 'not small')]; sfx(T['n3'][0], 'pop2'); sfx(at('k2', 'run towards'), 'boing', .5); sfx(at('k2', 'harder'), 'ratchet', .7); sfx(at('w5', 'close'), 'applause', .5)
def stills_times(): return [T[i][1] - .05 if sp != 'CARD' else T[i][0] + 1.2 for i, sp, *_ in L]
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('thumb', 'all', 'render'): S.thumb(os.path.join(OUT, TITLE + ' - thumbnail.png'))
    if cmd != 'thumb': sys.argv = [sys.argv[0], cmd] + sys.argv[2:]; SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=417, bpm=88))
