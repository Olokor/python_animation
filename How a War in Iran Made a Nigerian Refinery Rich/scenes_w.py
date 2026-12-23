"""scenes_w.py - shots that happen inside the three.js worlds (web/worlds.js). The 3D frame is painted first,
then the 2D characters are stood at the anchors the 3D camera reports, then the small Paper-Billions-style text.
A scene named w_<world> is rendered by render3d.mjs; the mode in script.py picks the camera move. ASCII only."""
import os, json, functools
from kit import *
from scenes_d1 import tank, bill, lab, U_
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work', 'bg3d')

@functools.lru_cache(maxsize=6)
def _frame(f):
    p = os.path.join(BG, f'{f:06d}')
    if not os.path.exists(p + '.jpg'): return None, {}, None
    im = cv2.imread(p + '.jpg'); a = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy()
    s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
    an = json.load(open(p + '.json')) if os.path.exists(p + '.json') else {}
    return s, an, a
def bg3d(c, q):
    """paint the 3D frame for this moment; returns the anchors {name: (x, y, pixels per metre)}"""
    f = int(round(q.tg * 30)); s, an, _ = _frame(f)
    for d in range(1, 16):
        if s is not None: break
        s, an, _ = _frame(max(0, f - d))
        if s is None: s, an, _ = _frame(f + d)
    screen(c)
    if s is None: FB(c, 0, 0, W, H, '#202030'); text(c, '3D frame missing: run  node render3d.mjs', 960, 540, 60, (1, 1, 1)); return {}
    c.set_source_surface(s, 0, 0); c.paint(); return {k: v for k, v in an.items()}
def stand(an, name, h_m=1.75, px_at_1=345):
    """screen position and actor scale for a person h_m metres tall standing at anchor name"""
    if name not in an: return None
    x, y, ppm = an[name][:3]; return x, y, h_m * ppm / px_at_1

def stamp(c, q, l1, l2=None, t0=.25):
    """the small top-left date/place stamp, typed in"""
    u = q.t - t0
    if u <= 0: return
    screen(c)
    for i, (s, col, size) in enumerate(((l1, (1, 1, 1), 56), (l2, rgb('#f4d35e'), 44))):
        if not s: continue
        n = int(len(s) * clamp((u - i * .5) / .6) + .99)
        if n > 0: bigtext(c, s[:n], 70 + text_width(c, s[:n], size) / 2, 110 + i * 62, size, '#ffffff' if i == 0 else '#f4d35e', out=6)
def corner(c, q, s, u, sub=None):
    """the big corner number, top right"""
    if u <= 0: return
    screen(c); n = int(len(s) * clamp(u / .4) + .99); w = text_width(c, s, 92)
    bigtext(c, s[:n], W - 80 - w / 2, 140, 92, '#ffffff', out=8)
    if sub and u > .4: w2 = text_width(c, sub, 46); bigtext(c, sub, W - 80 - w2 / 2, 205, 46, '#f4d35e', out=6)

# ------------------------------------------------------------------ the Lagos street, the pump, the gate, the refinery yard
@sc(flat=True, snd='ding')
def w_street(c, q):
    an = bg3d(c, q); md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); cam(c, 1)
    if md in ('station', 'skit'):
        P = q.kw.get('p', [774]); up = len(P) > 1 and P[-1] > P[0]; moved = len(P) > 1 and q.e(q.kw.get('ro', 0)) > .2
        k = stand(an, 'kunle')
        if k: man(c, q, k[0], k[1], k[2], 'kunle', 'D' if md == 'skit' else None, 'up' if moved and up else 'rest', turn=-.4, gaze=(-.8, -.2), brow=-1 if moved and up else 0, smile=-.6 if moved and up else .1, sweat=1 if moved and up else 0)
        if md == 'skit':
            a = stand(an, 'att')
            if a: man(c, q, a[0], a[1], a[2], 'att', 'A', 'rest', turn=.4, gaze=(.8, 0))
    if md in ('wake', 'cashrain', 'plaster'):
        t_ = stand(an, 'tank', 4.2, 410)
        if t_:
            x, y, s = t_
            if md == 'wake':
                lid = 1 - .55 * smooth(e0 / .4) if e0 > 0 else 1; tank(c, q, x, y, s, lid=lid, smile=0, gaze=(.4, -.2) if e0 > 0 else (0, 0), night=1, plaster=0)
            elif md == 'cashrain':
                tank(c, q, x, y, s, smile=.9 if e0 > 0 else .2, gaze=(0, -.6), hands='lift' if e0 > 0 else 'tankrest', night=1, plaster=0)
                for k_ in range(46):
                    u = e0 - k_ * .05
                    if u > 0:
                        with at(c, x - 600 + (k_ * 197) % 1200, min(-80 + u * 800, y + 20 - (k_ % 6) * 14), .9 * s / .9 if s < 1.4 else 1.2, math.sin(k_ + u * 3) * .6): bill(c)
            else:
                tank(c, q, x, y, s, plaster=1 if e0 > 0 else 0, smile=-.6, brow=-1, night=1)
    if md == 'station': stamp(c, q, 'LAGOS, 2 MARCH 2026', 'JUST AFTER MIDNIGHT') if q.kw.get('label') else None
    if md == 'station' and len(q.kw.get('p', [])) > 1 and q.kw['p'][-1] == 1275: corner(c, q, '+65%', q.e(1), 'IN THREE WEEKS')
    if md == 'wait' and e1 > 0: stamp(c, q, "AFRICA'S BIGGEST REFINERY", 'LEKKI, LAGOS', t0=q.ts(1) - q.tg + q.t)
    if md == 'shut' and 0 < e0 < 1.3:
        d = stand(an, 'driver')
        if d: bigtext(c, 'HONK!', d[0] - 260, d[1] - 120 - 40 * e0, 120, '#f4d35e', out=10)
    if md == 'cashrain': corner(c, q, '$4.73 BILLION', e0, 'IN 9 MONTHS' if e1 > 0 else None)
    if md == 'plaster': corner(c, q, '2025: A LOSS', e0)
    finish(c, .35)

# ------------------------------------------------------------------ the war room table
@sc(flat=True, snd='boom')
def w_table(c, q):
    an = bg3d(c, q); md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); cam(c, 1)
    if md == 'strike': stamp(c, q, q.kw.get('stamp', '28 FEBRUARY 2026'), q.kw.get('stamp2'))
    if md == 'shut': corner(c, q, 'CLOSED', e0, 'THE STRAIT OF HORMUZ')
    if md == 'zoom': corner(c, q, '1 IN 5', e1, "OF THE WORLD'S OIL")
    if md == 'zero':
        v = 20e6 * (1 - smooth(e1 / 1.5)) if e1 > 0 else 20e6; screen(c)
        R(c, W - 700, 80, 620, 170, 16, '#17181c', 6); text(c, '{:,}'.format(int(v)), W - 390, 190, 96, rgb('#7dffb0'), font='Patrick Hand'); text(c, 'BARRELS A DAY THROUGH HORMUZ', W - 390, 235, 30, (1, 1, 1))
    if md == 'freeze' and e1 > 0 and 'strait' in an: bigtext(c, '...', an['strait'][0], an['strait'][1] - 80, 120, '#ffffff')
    finish(c, .4)

@sc(flat=True, snd='pop2')
def w_bridge(c, q):
    an = bg3d(c, q); md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); cam(c, 1)
    if md == 'rush': stamp(c, q, 'THIRD MAINLAND BRIDGE', 'LAGOS, RUSH HOUR')
    if md == 'tankers': corner(c, q, '1/5', e0, "OF THE WORLD'S OIL")
    if md == 'counter':
        v = 20e6 * smooth(e1 / 1.4) if e1 > 0 else 0; screen(c)
        R(c, W - 700, 80, 620, 170, 16, '#17181c', 6); text(c, '{:,}'.format(int(v)), W - 390, 190, 96, rgb('#7dffb0'), font='Patrick Hand'); text(c, 'BARRELS A DAY, BEFORE THE WAR', W - 390, 235, 30, (1, 1, 1))
    finish(c, .35)

@sc(flat=True, snd='whip')
def w_space(c, q):
    an = bg3d(c, q); md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); cam(c, 1)
    if md == 'globe': corner(c, q, 'WHERE?', e1, 'FUEL FROM SOMEWHERE ELSE')
    if md == 'africa': corner(c, q, 'OUTSIDE THE GULF', e0)
    if md == 'east': corner(c, q, '3 IN 4', e0 + .3 if e0 > -1 else -1, 'FUEL IMPORTS FROM THE MIDDLE EAST')
    if md == 'lekki':
        t_ = stand(an, 'lekki', 1.6, 410)
        if t_: tank(c, q, t_[0], t_[1], t_[2], lid=0 if e0 > 0 else .8, gaze=(-.4, -.4), smile=.4, plaster=1, crown=0)
        corner(c, q, 'NO HORMUZ NEEDED', e1)
    finish(c, .4)
