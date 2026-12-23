"""kit.py - joins words, story scenes, notebook, chalkboard and sound. video.py makes the lesson, short1.py ... the shorts."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, props as PR, script, pages as PG, stage as ST, place, play
VOICES = {'NAR': ('en-US-GuyNeural', '-4%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'), 'TEACHER': ('en-US-EmmaNeural', '-6%', '+2Hz'), 'SELLER': ('en-US-RogerNeural', '-2%', '+0Hz')}
VOICES['SELLER'] = getattr(play, 'VOICE', VOICES['SELLER'])
MOOD = {i: m for m, q in play.MOOD.items() for i in q.split()}
def mood(T, tg):
    k = {}
    for i, m in MOOD.items():
        if i in T and T[i][0] - .2 <= tg <= T[i][1] + .4: k['mood'] = m; k['squash'] = M.wobble(tg - T[i][0], .1) if m == 'shocked' else 0
    return k
def wire(SH, LS, BK, lesson=True):
    """the teacher points at what she says, the robot writes what he says, and every action has its sound"""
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
    for q in play.SOUND.split():                                       # line:sound:loudness[:cue word with _ for space]   no cue = in the middle of the line
        i, k, g, *w = q.split(':')
        if i in T: w = w[0].replace('_', ' ') if w else None; sfx((SH.at(i, w) if w and w in SH.TTS[i].lower() else T[i][0] + .55 * (T[i][1] - T[i][0])), k, float(g))
    for i in play.RIM.split():
        if i in T: sfx(T[i][1] + .08, 'rimshot', .5)
    for i in play.FIVE.split():
        if i in T and i in BK.ids: LS.high_five(T[i][1] + .05); sfx(T[i][1] + .05, 'clap', .9)
def stage_sound(SH, data, ids):
    for i in ids:
        for k, (txt, w, col) in enumerate(data.get(i, {}).get('pl', [])): SH.sfx(SH.at(i, w) if w and w.lower() in SH.TTS[i].lower() else SH.T[i][0], 'pop2', .7)
def book(order, n=None): b = PG.Book(order, n); b.ids = set(order); return b
# ------------------------------------------------------------------ the lesson
def make_video(file, title, label, nbname, seed):
    import cells, notebook as NBK
    OUT = os.path.join(HERE, 'out', 'lesson'); os.makedirs(OUT, exist_ok=True); L = script.lines(); SH = Show(OUT, L, VOICES, title + '.mp4', part_label=label); T = SH.T; LS = Lesson(SH); PG.bind(SH); order = [l[0] for l in L]
    parts = dict(script.PARTS); kd_ = 'board'
    for a_, b_ in zip([None] + order, order):                          # a part that runs through a chapter card starts again after the card
        if SH.SPK[b_] == 'CARD': continue
        kd_ = parts.get(b_, kd_)
        if a_ and SH.SPK[a_] == 'CARD': parts[b_] = kd_
    segs = ST.segments([i for i in order if SH.SPK[i] != 'CARD'], parts); board = [i for k, ids in segs if k == 'board' for i in ids]; BK = book(board); wire(SH, LS, BK)
    nb = NBK.Notebook(SH, LS, cells.CELLS, play.CELLPLAN, nbname, play.START); NBK.FACE.update(play.FACES.split()); NBK.HOT.update({k: [(v, SH.at(i, w) if w else T[i][0]) for v, i, w in q] for k, q in play.HOT.items()})
    m = lambda tg: mood(T, tg); note = NBK.scene(nb, m, SH, LS); _cam = LS.camera; far = set(play.CLOSE.split())
    def board_cam(a, b):
        K = []
        for k in _cam(a, b): i = next((i for i in order if abs(k[0] - T[i][0] + .08) < .01), None); K.append(k if i in far or SH.SPK.get(i) == 'NAR' else (k[0], 900, 480, .98))
        return K
    def lesson(c, t, tg): classroom2(c, tg, BK.draw, LS.people(tg, m(tg), {}), theme='day'); SH.fin(c, tg, .3)
    PLAN = []; first = {ids[0]: (k, ids) for k, ids in segs}
    for i in order:
        if SH.SPK[i] == 'CARD': PLAN.append((i, SH.card(i), 'card', None, None))
        elif i in first:
            k, ids = first[i]
            if k == 'stage': st = ST.Stage(SH, LS, place.world, play.STAGE, ids, getattr(place, 'LOOK', None), getattr(place, 'over', None)); stage_sound(SH, play.STAGE, ids); PLAN.append((i, (lambda c, t, tg, st=st: (st.draw(c, t, tg), SH.fin(c, tg, .3))), 'S' + i, play.AMB, st.camera))
            elif k == 'note': PLAN.append((i, note, 'N' + i, 'room', NBK.camera(SH)))
            else: PLAN.append((i, lesson, 'B' + i, 'room', board_cam))
    SC = build_scenes(SH, PLAN); names = [p[2] for p in PLAN]; last = None
    for j in range(1, len(PLAN)):                                      # a move between places; hard cuts after chapter cards
        a, b = names[j - 1], names[j]
        if 'card' in (a, b): continue
        kd = ('portal_in' if a[0] == 'B' and b[0] == 'S' else 'portal_out' if a[0] == 'S' and b[0] == 'B' else 'push' if b[0] == 'N' else 'whip' if a[0] == 'S' else 'push'); kw = dict(board=True, dur=.8) if kd[:3] == 'por' else dict(dir={'N': 'left', 'B': 'right'}.get(b[0], 'up')); last == kd == 'whip' or SH.trans(b, kd, **kw); last = kd
    E.SHAKES[:] = [(SH.at(i, w) if w else T[i][0], g) for i, w, g in play.SHAKE]
    def stills(): return [T[i][1] - .05 if sp != 'CARD' else T[i][0] + 1.2 for i, sp, *_ in L]
    def main():
        cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
        if cmd in ('thumb', 'all', 'render'): place.thumb(os.path.join(OUT, title + ' - thumbnail.png'))
        if cmd != 'thumb': sys.argv = [sys.argv[0], cmd] + sys.argv[2:]; SH.main(os.path.abspath(file), SC, stills, dict(mood='warm', seed=seed, bpm=96))
    return dict(SH=SH, SC=SC, main=main, stills=stills, BK=BK, NB=nb)
# ------------------------------------------------------------------ one short = a small story: the place, the board, the place again
def make_short(n, file, hook, cover, seed, bg):
    from vlesson import VLesson, classroom_v, hook_banner
    s = script.SHORTS[n]; L = script.short(n); d = os.path.join(HERE, 'out', 'short%d' % n); os.makedirs(d, exist_ok=True); SH = Show(d, L, VOICES, s['title'] + '.mp4'); T = SH.T; VL = VLesson(SH); PG.bind(SH); order = [l[0] for l in L]
    head = [i for i in order if i[0] == 'x' and i[1:].isdigit()]; tail = [i for i in order if i[0] == 'z' and i[1:].isdigit()]; mid = [i for i in order if i not in head + tail]; BK = book(mid, n); wire(SH, VL, BK); data = play.SHORT[n]
    h1 = T['x1']; b1 = min(h1[0] + 2.6, h1[1]); SH.sfx(.2, 'whoosh', .7); far = set(play.CLOSE.split())
    def story(ids, banner):
        st = ST.Stage(SH, VL, place.world, data, ids, getattr(place, 'LOOK', None), getattr(place, 'over', None)); stage_sound(SH, data, ids)
        return (lambda c, t, tg: (st.draw(c, t, tg), VL.fin(c, tg, s['head'], hook=(lambda c_: hook_banner(c_, tg, hook, .05, b1, 1560)) if banner else None, story=True))), st.camera
    def lesson(c, t, tg): classroom_v(c, tg, BK.draw, VL.people(tg, mood(T, tg), {}), theme='day'); VL.fin(c, tg, s['head'])
    keys = lambda a, b: [(k if any(i in far and abs(k[0] - T[i][0] + .08) < .01 for i in T) else (k[0], 540, 960, 1.0)) for k in VL.camera(a, b)]
    f1, c1 = story(head, True); f2, c2 = story(tail, False); PLAN = [(head[0], f1, 'open', play.AMB, c1), (mid[0], lesson, 'board', 'room', keys), (tail[0], f2, 'close', play.AMB, c2)]; SC = build_scenes(SH, PLAN); SH.trans('board', 'whip', dir='left'); SH.trans('close', 'portal_in', board=True, dur=.8)
    def thumb():
        f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(f); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; vgrad(c, 0, 0, W, H, rgb(bg[0]), rgb(bg[1]))
        for i in range(22): a = i / 22 * 2 * math.pi; poly(c, [(540, 1150), (540 + math.cos(a) * 2200, 1150 + math.sin(a) * 2200), (540 + math.cos(a + .14) * 2200, 1150 + math.sin(a + .14) * 2200)]); fill(c, (1, 1, 1), .16)
        place.cover(c, n); robot(c, 540, 1960, 2.1, mood=cover[2], armL=2.5, armR=2.5)
        for q, y, z, col in ((cover[0], 330, 200, '#fff275'), (cover[1], 540, 160, '#ffffff')): z = min(z, z * 940 / max(1, text_width(c, q, z))); PR.bigtext(c, q, 540, y, z, col, 1, 18)
        f.write_to_png(os.path.join(d, s['title'] + ' - thumbnail.png')); print('thumbnail saved')
    def stills(): return [T[i][1] - .05 for i, *_ in L] + [1.2]
    def main():
        cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'; sys.argv = [sys.argv[0], cmd] + sys.argv[2:]
        if cmd in ('thumb', 'all'): thumb()
        if cmd != 'thumb': SH.main(os.path.abspath(file), SC, stills, dict(mood='warm', seed=seed, bpm=100))
    return dict(SH=SH, SC=SC, main=main, stills=stills, BK=BK)
