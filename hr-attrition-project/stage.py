"""stage.py - the story scenes. One line of STAGE data per spoken line: what happens, which signs appear, how the robot feels. Same scenes for 16:9 and 9:16."""
import engine as E
from engine import *
from toolkit import *
import motion as M, props as PR
TALL = H > W; POS = dict(TEACHER=560, MODEL=900, SELLER=1270); FEET = 1035
class Stage:
    """world(c, tg, event, seconds since the event began, stage) draws the place. STAGE[id] = dict(ev=, pl=[(text, cue word, colour)], rm= robot mood, sm= seller mood, who='TRS')"""
    def __init__(s, SH, LS, world, data, ids, look=None, over=None): s.look = {**dict(skin='#e0ac7c', shirt='#ffffff', jacket='#7a3b8f', pants='#2b2b33', hair='#3a2416', style='short', tie='#f4d35e', beard='stubble'), **(look or {})}; s.over = over; s.SH, s.LS, s.world, s.D, s.ids = SH, LS, world, data, ids
    def cur(s, tg):
        i = s.ids[0]
        for j in s.ids:
            if tg >= s.SH.T[j][0] - .12: i = j
        return i
    def get(s, i, k, d=None):
        """the last value set at or before line i (things stay as they are until the script changes them)"""
        j = s.ids.index(i)
        while j >= 0:
            q = s.D.get(s.ids[j], {})
            if k in q: return q[k], s.ids[j]
            if q.get('cut') and k != 'who': break
            j -= 1
        return d, s.ids[0]
    def block(s, i): b = s.SH; j = s.ids.index(i); return j
    def draw(s, c, t, tg):
        SH, T = s.SH, s.SH.T; i = s.cur(tg); ev, e0 = s.get(i, 'ev', ''); who = s.get(i, 'who', 'TR')[0]; u = tg - T[e0][0]; s.world(c, tg, ev, u); rm = s.D.get(i, {}).get('rm', 'neutral'); sp = SH.SPK[i]; x = POS
        if 'T' in who: s.LS.teacher(c, x['TEACHER'], FEET, 1.3, armL=.15 + (.5 * abs(math.sin(tg * 3)) if sp == 'TEACHER' else 0), flip=False)
        if 'S' in who: k = False; person(c, x['SELLER'], FEET, 1.28, **s.look, mouth=SH.talk('SELLER', tg), armL=.3 + (1.2 * abs(math.sin(tg * 2.6)) if k else 0), armR=-.3 - (.9 * abs(math.sin(tg * 2.1 + 1)) if k else 0), flip=True, blink=blinking(tg, 1.7), mood=(lambda m: {'angry': 'worried', 'worried': 'angry'}.get(m, m))(s.D.get(i, {}).get('sm', 'happy')))          # the engine draws these two the other way round
        if 'R' in who: s.LS.model(c, x['MODEL'], FEET, 1.3, mood=rm, squash=M.wobble(tg - T[i][0], .1) if rm == 'shocked' else 0, armL=2.2 + .3 * math.sin(tg * 9) if rm == 'happy' else .3, armR=-2.2 + .3 * math.sin(tg * 9) if rm == 'happy' else -1.2 if rm == 'shocked' else -.3)
        if s.over: s.over(c, tg, ev, u)                                      # things in front of the people: rain, smoke ...
        c.save(); screen(c); n = 0; pl, p0 = s.get(i, 'pl', []) if i in s.D and 'pl' in s.D[i] else ([], i)
        for k, (txt, w, col) in enumerate(pl):
            q = tg - (SH.at(i, w) if w and w.lower() in SH.TTS[i].lower() else T[i][0])
            if TALL: PR.plate(c, 540, 1480 + k * 135, txt, q, min(100, 1750 / max(8, len(txt))), col, rot=(-.03, .03)[k % 2])
            else: m = len(pl); PR.plate(c, W * (k + .5) / m if m > 1 else W / 2, 120, txt, q, min(84, 1500 / m / max(7, len(txt)) * 1.9), col, rot=(-.02, .02)[k % 2])
        c.restore()
    def camera(s, a, b):
        K = []; T = s.SH.T; last = None
        for n, i in enumerate([i for i in s.ids if a - .4 <= T[i][0] < b]):
            q = s.D.get(i, {}); sp = s.SH.SPK[i]; t = T[i][0] - .06 if n else a; wide = q.get('wide') or n == 0 or sp == 'NAR' or 'pl' in q or 'ev' in q; x = POS.get(sp, 900)
            if TALL:
                who = s.get(i, 'who', 'TR')[0]; duo = 1085 if sp == 'SELLER' or (sp == 'MODEL' and 'S' in who) else 730; z = 1.55 if wide or n % 2 == 0 else 2.0; K.append((t, duo if z < 2 else (x + duo) / 2 * .35 + x * .65, 1035 - 230 / z, z))
            elif wide: K.append((t, 960, 560, 1.0))
            else: K.append((t, x + (60 if sp == 'TEACHER' else 0), 655, 1.5))
        return K
def segments(order, kinds):
    """kinds: {first line of a part: 'stage' | 'note' | 'board'} -> [(kind, [line ids])]"""
    out = []
    for i in order:
        if i in kinds or not out: out.append((kinds.get(i, 'board'), [i]))
        else: out[-1][1].append(i)
    return out
