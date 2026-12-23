"""newsets.py - new acted sets for the December 2026 batch: desert valve, maps, tankers, 3D pipeline, market desk, scale, pools, LNG yard"""
import math, numpy as np, cairo, engine as E
from engine import *
import lib as L
from lib import T, P, tag, stamp, top_label, lab_alpha, blinking, WHITE, YEL, board, calendar, coin
import vivid as V, acts as A, motion as M, props as PR
AMBER, RED, GREEN, BLUE = A.AMBER, '#e63946', '#2a9d8f', '#4cc9f0'
TAU = 2 * math.pi
def bk(tg, s=.4): return blinking(tg, s)
def pop(t, f=2.1, d=6.5): return M.spring(t, f, d)
# ------------------------------------------------------------------ desert and the valve
def desert(c, tg, dusk=False):
    V.sky(c, *(('#1b1040', '#9d3c72', '#ffb36b') if dusk else ('#2a8fd0', '#9bd8f0', '#ffe9c2')), .55); E.cam(c, .55); sx, sy = (760, 800) if dusk else (820, 440); glow(c, sx, sy, 420, rgb('#fff0b8'), .55); c.arc(sx, sy, 85, 0, TAU); fill(c, rgb('#fff6d0'))
    for d, y, col, a in ((.65, 900, '#e0a15c', 60), (.8, 970, '#d08a45', 45), (1.0, 1060, '#bd7536', 22)):
        E.cam(c, d); c.move_to(-700, y)
        for x in range(-700, W + 760, 40): c.line_to(x, y + a * math.sin(x * .006 + y) - a * .4 * math.sin(x * .013))
        c.line_to(W + 700, 2700); c.line_to(-700, 2700); c.close_path(); V.gfill(c, col if not dusk else V.darken(rgb(col), .35), y - 60, y + 500, .2, outline=False)
def hpipe(c, y, tg, flow=1.0, x0=-300, x1=W + 300, r=46, cut=None, col='#c7ced6'):
    """horizontal steel pipe with a window that shows the oil. cut = x where the flow stops"""
    V.shadow(c, (x0 + x1) / 2, y + 120, (x1 - x0) / 2, 26, .3)
    for x in range(int(x0) + 60, int(x1), 260): rr(c, x - 16, y + r - 4, 32, 90, 4); V.hfill(c, '#7d8791', x - 16, x + 16)
    g = cairo.LinearGradient(0, y - r, 0, y + r); [g.add_color_stop_rgb(o, *q) for o, q in ((0, V.darken(rgb(col), .25)), (.3, V.lighten(rgb(col), .5)), (1, V.darken(rgb(col), .5)))]
    c.rectangle(x0, y - r, x1 - x0, 2 * r); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    rr(c, x0 + 20, y - r * .42, x1 - x0 - 40, r * .84, r * .4); c.set_source_rgb(.10, .08, .09); c.fill()
    for i in range(int((x1 - x0) / 60)):
        x = x0 + 30 + (i * 60 + tg * 260 * flow) % (x1 - x0 - 60)
        if cut and x > cut - 70: continue
        c.save(); c.translate(x, y); c.scale(1.7, 1); c.arc(0, 0, r * .2, 0, TAU); c.restore(); c.set_source_rgba(.95, .62, .15, .95); c.fill()
def valve(c, x, y, s=1.0, turn=0.0, locked=False):
    """a big gate valve on the pipe. turn in full turns of the wheel"""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-110, -62), (0, -34), (110, -62), (110, 62), (0, 34), (-110, 62)]); V.hfill(c, '#3f8f86', -110, 110, .3, lw=6)
    for sd in (-1, 1): rr(c, sd * 118 - 16, -78, 32, 156, 6); V.hfill(c, '#8d99a6', sd * 118 - 16, sd * 118 + 16, lw=5)
    rr(c, -30, -190, 60, 160, 10); V.hfill(c, '#3f8f86', -30, 30, lw=5); rr(c, -9, -262, 18, 90, 5); V.hfill(c, '#c9d1d8', -9, 9, lw=4)
    c.translate(0, -262); c.scale(1, .42); c.rotate(turn * TAU)
    for lw, col in ((36, INK), (24, rgb('#d62828'))):
        c.new_path(); c.arc(0, 0, 130, 0, TAU); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
        for q in range(4): a = q * math.pi / 2; line(c, 0, 0, math.cos(a) * 126, math.sin(a) * 126, lw * .8, col)
    c.restore()
    if locked:
        rr(c, x - 44 * s, y - 250 * s, 88 * s, 78 * s, 12); V.gfill(c, '#ffb703', y - 250 * s, y - 172 * s, .25, lw=5); c.new_path(); c.arc(x, y - 250 * s, 28 * s, math.pi, TAU); c.set_source_rgb(*rgb('#495057')); c.set_line_width(11 * s); c.stroke()
def meter(c, x, y, v, label, size=96, digits=5, prefix='$', dec=0): M.odometer(c, x, y, v, digits, size, prefix, decimals=dec); w = size * .72 * (digits + dec + len(prefix)) + 60; L.plate(c, x, y, w, size * 1.5); T(c, label, x, y - size * .95, 54, WHITE, outline=(INK, 9))
def notes_fall(c, tg, x, y, n=14, spread=420, seed=2):
    for i in range(n):
        r = np.random.default_rng(seed + i); ph = (tg * r.uniform(.25, .5) + r.uniform()) % 1; px = x + r.uniform(-spread, spread) + 40 * math.sin(tg * 2 + i); py = y - 560 + 640 * ph
        c.save(); c.translate(px, py); c.rotate(math.sin(tg * 2.4 + i) * .8); c.scale(1, .55 + .4 * abs(math.sin(tg * 3 + i))); rr(c, -52, -26, 104, 52, 6); V.gfill(c, '#7cc48a', -26, 26, .2, a=1 - max(0, ph - .85) / .15, lw=3); c.new_path(); c.arc(0, 0, 13, 0, TAU); fs(c, rgb('#d9f2dc'), 2); c.restore()
# ------------------------------------------------------------------ maps (rough outlines from longitude / latitude)
LIBYA = [(11.5, 33.1), (13.2, 32.9), (15.2, 32.3), (15.7, 31.4), (18, 30.6), (19, 30.3), (20, 31), (20.1, 32.2), (21.6, 32.9), (23.2, 32.3), (25, 31.6), (25, 20), (24, 20), (24, 19.5), (16, 23.5), (14.1, 22.5), (12, 23.5), (10, 24.3), (9.4, 26.2), (9.9, 27), (9.5, 30.2), (10.3, 30.9), (10.3, 31.7)]
MOZ = [(40.4, -10.5), (40.6, -14.5), (39.8, -16.3), (36.9, -17.9), (34.9, -19.8), (35.5, -22), (35.5, -24), (32.9, -25.5), (32.8, -26.8), (32.1, -26.8), (31.9, -25.8), (31.3, -22.4), (32.5, -20.5), (33, -19), (32.9, -16.7), (30.4, -15.6), (30.2, -14.9), (33.2, -14), (34.5, -14.5), (35.3, -16.1), (35.8, -16), (35.3, -14.4), (34.6, -12.5), (34.9, -11.6), (36.5, -11.7), (38.5, -11.3)]
SAUDI = [(34.9, 29.4), (36, 29.2), (37.5, 30), (37, 31.5), (39, 32), (42, 31.1), (44.7, 29.2), (46.5, 29.1), (47.7, 28.5), (48.4, 28.5), (50, 26.7), (50.2, 25.5), (50.8, 24.8), (51.6, 24.2), (52.6, 22.9), (55.2, 22.7), (55.6, 22), (55, 20), (52, 19), (49, 18.6), (47, 17), (44, 17.4), (42.8, 16.4), (41, 19), (39, 21.3), (38.5, 23.7), (37.2, 25), (35.2, 28)]
IRAN = [(48.4, 30), (49.5, 30), (50.8, 28.8), (52.6, 27.4), (54.7, 26.5), (56.4, 27.1), (57.1, 26.6), (57.4, 25.7), (59, 25.4), (64, 25.2), (64, 40), (45, 40), (47.9, 31)]
OMAN = [(56.1, 26.1), (56.5, 26.3), (56.4, 25.4), (56.8, 24.2), (58.6, 23.6), (59.8, 22.5), (58, 20), (55, 20), (55.6, 22), (55.2, 22.7), (51.6, 24.2), (54, 24.1), (55, 25.2)]
def geo(x, y, sc, lon0, lat0):
    """(lon, lat) -> stage. (lon0, lat0) sits at (x, y)"""
    return lambda lo, la: (x + (lo - lon0) * sc, y - (la - lat0) * sc * 1.1)
def land(c, G, pts, col): c.new_path(); poly(c, [G(*p) for p in pts]); V.gfill(c, col, 300, 1300, .16, lw=6)
def near(c, G, pts, col='#c9b48c'): c.new_path(); poly(c, [G(*p) for p in pts]); V.gfill(c, col, 300, 1500, .10, lw=3)        # neighbouring land, so a country never looks like an island
def pin(c, x, y, s, u, dy=-46, size=50, col=AMBER):
    if u <= 0: return
    q = pop(u); glow(c, x, y, 70, rgb(col), .6); c.new_path(); c.arc(x, y, 17 * min(q, 1.2), 0, TAU); fs(c, rgb(col), 5); T(c, s, x, y + dy, size, WHITE, outline=(INK, 10), a=clamp(u * 3))
def trail(c, pts, k, col=AMBER, lw=14):
    if k <= 0: return None
    segs = list(zip(pts, pts[1:])); tot = sum(math.dist(a, b) for a, b in segs); d = tot * clamp(k); P_ = [pts[0]]
    for a, b in segs:
        n = math.dist(a, b)
        if d >= n: P_.append(b); d -= n
        else: P_.append((lerp(a[0], b[0], d / n), lerp(a[1], b[1], d / n))); break
    for w, q in ((lw + 10, INK), (lw, rgb(col))):
        c.new_path(); [(c.line_to if i else c.move_to)(*p) for i, p in enumerate(P_)]; c.set_source_rgb(*q); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    glow(c, *P_[-1], 60, rgb(col), .7); return P_[-1]
# ------------------------------------------------------------------ ships
def tanker(c, x, y, s=1.0, tg=0.0, flip=False, smoke=0.0, dark=False, col='#8a2b2b'):
    """crude tanker seen from the side. smoke = glow and smoke only, nothing graphic"""
    c.save(); c.translate(x, y + 7 * math.sin(tg * 1.3 + x)); c.rotate(.008 * math.sin(tg * 1.1)); c.scale(-s if flip else s, s); V.shadow(c, 0, 40, 460, 34, .3)
    poly(c, [(-450, -70), (430, -70), (500, -120), (470, 20), (-425, 20)]); V.gfill(c, '#2b3440' if not dark else '#151a22', -120, 20, .22, lw=5); poly(c, [(-425, 20), (470, 20), (440, 58), (-400, 58)]); V.gfill(c, col, 20, 58, .15, lw=5)
    rr(c, -430, -270, 130, 200, 8); V.gfill(c, '#f4f5f7' if not dark else '#555c68', -270, -70, .12, lw=5)
    for q in range(3): rr(c, -416, -252 + q * 46, 102, 22, 4); c.set_source_rgb(*(rgb('#5bc0eb') if not dark else (.1, .12, .16))); c.fill()
    rr(c, -392, -330, 44, 62, 5); V.gfill(c, '#e0a33a', -330, -268, .2, lw=5); line(c, -270, -92, 400, -92, 16); line(c, -270, -92, 400, -92, 8, rgb('#b9c2cc'))
    for q in range(5): rr(c, -220 + q * 130, -128, 34, 50, 4); V.hfill(c, '#b9c2cc', -220 + q * 130, -186 + q * 130, lw=4)
    if smoke > 0:
        glow(c, 120, -110, 240, rgb('#ff8c3a'), .55 * smoke * flicker(tg))
        for q in range(12): ph = (tg * .22 + q / 12) % 1; c.new_path(); c.arc(120 + ph * 230 + 26 * math.sin(q * 2 + tg), -120 - ph * 560, 34 + ph * 120, 0, TAU); c.set_source_rgba(.16, .15, .18, .55 * (1 - ph) * smoke); c.fill()
    c.restore()
def sea_set(c, tg, dusk=False, y=930):
    V.sky(c, *(('#14213d', '#7b2d55', '#ff9b54') if dusk else ('#2a8fd0', '#a8def0', '#fff1d0')), .55); E.cam(c, .6)
    for i in range(7): x = -260 + i * 260; h = 120 + (i * 67) % 130; poly(c, [(x - 190, y), (x - 40, y - h), (x + 60, y - h * .7), (x + 220, y)]); V.gfill(c, '#8d6b52' if not dusk else '#3d2740', y - h, y, .2, outline=False)
    V.sea(c, y, tg, '#1d6fa5' if not dusk else '#22335e', '#0b2545', glint='#ffe0a3'); E.cam(c, 1.0)
def radar(c, x, y, r, tg, dots, off=0.0):
    c.new_path(); c.arc(x, y, r + 24, 0, TAU); V.gfill(c, '#3b4350', y - r, y + r, .2, lw=7); c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source_rgb(.02, .13, .10); c.fill()
    for q in (1, .66, .33): c.new_path(); c.arc(x, y, r * q, 0, TAU); c.set_source_rgba(.3, .95, .6, .45); c.set_line_width(3); c.stroke()
    a = tg * 1.8
    for q in range(22): c.new_path(); c.move_to(x, y); c.arc(x, y, r, a - q * .045 - .05, a - q * .045); c.close_path(); c.set_source_rgba(.3, 1, .6, .30 * (1 - q / 22)); c.fill()
    for i, (dx, dy) in enumerate(dots):
        al = 1 - clamp(off * len(dots) - i)
        if al > 0: glow(c, x + dx * r, y + dy * r, 34, (.4, 1, .65), .7 * al); c.new_path(); c.arc(x + dx * r, y + dy * r, 11, 0, TAU); c.set_source_rgba(.8, 1, .85, al); c.fill()
# ------------------------------------------------------------------ interiors
def desk_room(c, tg, wall='#d8e7f0', floor='#80604a', night=False):
    E.cam(c, .7); c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#1b2a4a' if night else wall, 200, 1300, .12, outline=False); V.box(c, 600, 360, 400, 400, '#14213d' if night else '#9bd0ec', 10)
    c.save(); rr(c, 600, 360, 400, 400, 10); c.clip(); V.far_city(c, 770, tg, seed=9, col='#0b132b' if night else '#5f8fae', h0=90, h1=310, lights='#ffd27a' if night else '#f1faee'); c.restore(); line(c, 800, 360, 800, 760, 8, rgb('#f4f1ea')); E.cam(c, 1.0); c.rectangle(-700, 1150, W + 1400, 1500); V.gfill(c, floor, 1150, 1700, .18, outline=False); line(c, -700, 1150, W + 700, 1150, 6)
def podium(c, x, y, name, col, **kw):
    P(c, x, y, 1.35, **kw); rr(c, x - 130, y - 215, 260, 230, 12); V.gfill(c, col, y - 215, y + 15, .25, lw=6); T(c, name, x, y - 110, 44, WHITE, kind='label'); line(c, x - 30, y - 215, x - 44, y - 262, 8); c.new_path(); c.arc(x - 44, y - 268, 13, 0, TAU); fs(c, (.2, .2, .24), 4)
def screen_wall(c, tg, col='#ff4d6d', trend=-1, k=1.0, x=90, y=380, w=900, h=430, lab=None):
    rr(c, x, y, w, h, 18); V.gfill(c, '#0b132b', y, y + h, .15, lw=8)
    for q in range(1, 5): line(c, x + 20, y + q * h / 5, x + w - 20, y + q * h / 5, 2, (1, 1, 1), .12)
    n = 46; pts = []
    for i in range(int(n * clamp(k)) + 1): u = i / n; pts.append((x + 40 + u * (w - 80), y + h * (.36 - trend * .34 * u ** 1.6) + 22 * math.sin(i * 1.7) * (1 - .4 * u) + 8 * math.sin(i * 4.1)))
    for wd, a in ((20, .2), (8, 1)): c.new_path(); [(c.line_to if i else c.move_to)(*p) for i, p in enumerate(pts)]; c.set_source_rgba(*rgb(col), a); c.set_line_width(wd); c.stroke()
    glow(c, *pts[-1], 70, rgb(col), .8); T(c, lab, x + w / 2, y + h - 34, 56, WHITE, outline=(INK, 8)) if lab else None
def balance(c, x, y, t, left, right, s=1.0):
    """a scale. t -1..1: which side goes down. left / right = draw functions at the pan"""
    a = t * .22; c.save(); c.translate(x, y); c.scale(s, s); rr(c, -120, 250, 240, 40, 10); V.gfill(c, '#b5832a', 250, 290, .25, lw=6); rr(c, -14, -230, 28, 490, 8); V.hfill(c, '#e0a93a', -14, 14, lw=6); c.save(); c.translate(0, -230); c.rotate(a); rr(c, -330, -12, 660, 24, 10); V.gfill(c, '#e0a93a', -12, 12, .25, lw=6); c.restore(); c.new_path(); c.arc(0, -230, 26, 0, TAU); fs(c, rgb('#ffd166'), 6)
    for sd, fn in ((-1, left), (1, right)):
        px, py = sd * 310 * math.cos(a), -230 + sd * 310 * math.sin(a); [line(c, px, py, px + q * 120, py + 220, 5, rgb('#6b4b14')) for q in (-1, 1)]; c.save(); c.translate(px, py + 218); fn(c); c.restore(); c.new_path(); c.arc(px, py + 190, 140, .18 * math.pi, .82 * math.pi); c.close_path(); V.gfill(c, '#e0a93a', py + 190, py + 340, .25, lw=6)
    c.restore()
# ------------------------------------------------------------------ 3D
def pipe3d(c, t, stations=(), hot=None, speed=6.0, dusk=False, y0=3.2, rows=1, fog='#f3d9ae', side=2.6, rise=0.0, tg=0.0):
    """fly along a desert pipeline. hot = index of a station with smoke"""
    c.identity_matrix(); vgrad(c, 0, 0, W, H * .62, rgb('#3a1f55' if dusk else '#2a8fd0'), rgb('#ffb36b' if dusk else '#ffe9c2')); z = -6 + t * speed; p = M.P3((side, y0 + rise * t, z), yaw=-.16, pitch=-.10 - .03 * rise * t, f=.95, fog=fog if not dusk else '#c97a5a', fog_far=110); p.floor('#d9a262' if not dusk else '#8a5a48')
    for i in range(int(z // 6) - 1, int(z // 6) + 18):
        zz = i * 6.0; p.box(0, .9, zz, .9, .9, 6.0, '#cfd6dc', lw=2); p.box(0, 0, zz, .5, .9, .4, '#7d8791', lw=2)
        if i % 3 == 0: r = np.random.default_rng(i + 50); p.box(-9 - r.uniform(0, 22), 0, zz, r.uniform(3, 9), r.uniform(.8, 3), r.uniform(3, 7), '#c98d4e', lw=2)
    for i, zz in enumerate(stations):
        p.box(-5.2, 0, zz, 5, 3.4, 6, '#e8edf0', windows=(3, 1, '#3c5268')); p.cyl(-9.8, 0, zz, 1.7, 3.6, '#f4f6f7')
        if hot == i:
            def sm(c_, tg=tg):
                glow(c_, 0, -60, 190, rgb('#ff8c3a'), .7 * flicker(tg))
                for q in range(9): ph = (tg * .3 + q / 9) % 1; c_.new_path(); c_.arc(ph * 120 + 14 * math.sin(q + tg), -40 - ph * 380, 26 + ph * 84, 0, TAU); c_.set_source_rgba(.17, .15, .17, .6 * (1 - ph)); c_.fill()
            p.sprite(-5.2, 3.2, zz - 1, sm, 2.6, -6)
    return p
def pools3d(c, t, n, D):
    """n swimming pools of oil, the camera rises to show them all"""
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#2a8fd0'), rgb('#dff3f7')); k = smooth(t / max(.1, D)); p = M.P3((0, lerp(4, 34, k), lerp(-10, -22, k)), pitch=lerp(-.22, -.66, k), f=.95, fog='#e8e2c8', fog_far=160); p.floor('#e6c48e')
    for i in range(n):
        col, row = i % 5, i // 5; x, z = (col - 2) * 6.6, row * 7.4; q = clamp((t - .15 - i * .03) / .4)
        if q <= .05: continue
        p.box(x, 0, z, 5.2, .28, 6.0, '#f4f7f8', lw=2); p.quad([(x - 2.2 * q, .34, z - 2.6 * q), (x + 2.2 * q, .34, z - 2.6 * q), (x + 2.2 * q, .34, z + 2.6 * q), (x - 2.2 * q, .34, z + 2.6 * q)], '#1d1a20', 2, bias=-1); p.quad([(x - 1.6 * q, .36, z - 1.8 * q), (x + .2 * q, .36, z - 1.8 * q), (x + .9 * q, .36, z - .9 * q), (x - .9 * q, .36, z - .9 * q)], '#4a4450', 0, bias=-1.2)
    p.flush(c); c.identity_matrix()
def stack3d(c, t, D, per=7, layers=6):
    """barrels pile up: too much oil"""
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#f4a261'), rgb('#ffe9c9')); p = M.P3((-3 + .8 * t, 4.2, -13), yaw=.12 - .03 * t, pitch=-.06, f=.95, fog='#f7d9ae', fog_far=90); p.floor('#c99a5c'); n = int(per * 3 * layers * clamp(t / (D * .85)))
    for i in range(n): lv, j = divmod(i, per * 3); row, q = divmod(j, per); x = (q - per / 2 + .5) * 1.5; p.cyl(x, lv * 1.35, row * 1.6, .68, 1.28, ('#1d5f8a', '#e0563a', '#2a9d8f', '#e0a33a')[(i * 7) % 4], n=16, lw=1.6, top='#e7ecef')
    p.flush(c); c.identity_matrix()
def lng3d(c, t, D, n=12):
    """twelve identical modules drop into place by the sea"""
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#1f7fc4'), rgb('#e6f6f2')); k = t / max(.1, D); p = M.P3((lerp(-15, -2, smooth(k)), lerp(7, 15, k), lerp(-22, -25, k)), yaw=lerp(.42, .06, smooth(k)), pitch=lerp(-.16, -.36, k), f=.95, fog='#d8eef0', fog_far=170); p.floor('#3f9c78'); p.quad([(-200, .03, 34), (200, .03, 34), (200, .03, 190), (-200, .03, 190)], '#1f78b4', 0, bias=700)
    for i in range(n):
        u = t - .25 - i * (D * .6 / n)
        if u <= 0: continue
        h = 16 * max(0, 1 - M.snap(u / .5)); x, z = (i % 4 - 1.5) * 8.2, (i // 4) * 9.5; p.box(x, h, z, 6, 3.2, 6.6, ('#f2b84b', '#e9eef1', '#4cb3c4')[i // 4 % 3], windows=(3, 1, '#35506a')); p.box(x - 1.6, h + 3.2, z, 1.1, 2.4, 1.1, '#cfd6dc', lw=2); p.box(x + 1.5, h + 3.2, z, 2, 1.1, 3, '#8fa0ad', lw=2)
    for sd in (-1, 1): p.cyl(sd * 9, 0, 31, 4.6, 5.2, '#f4f7f8')
    p.flush(c); c.identity_matrix()
