"""sets.py - the worlds outside the classroom, and the thumbnail"""
import os, numpy as np, engine as E
from engine import *
from toolkit import *
import motion as M, props as PR, data as D
SH = LS = T = at = None
def bind(show, ls): global SH, LS, T, at; SH, LS, T, at = show, ls, show.T, show.at
# ------------------------------------------------------------------ the bike shop in the street
def bike(c, x, y, s=1.0, col='#e8503a', spin=0.0, rider=None):
    with PR.at(c, x, y, s):
        for dx in (-52, 52): c.new_path(); c.arc(dx, -38, 36, 0, 7); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); [PR.LN(c, dx, -38, dx + 33 * math.cos(a), -38 + 33 * math.sin(a), lw=2) for a in np.arange(5) * 1.2566 + spin]
        for p in ((-52, -38, -18, -92), (-18, -92, 36, -92), (36, -92, 0, -38), (0, -38, -52, -38), (-18, -92, 0, -38), (36, -92, 52, -38), (30, -116, 36, -92)): PR.LN(c, *p, lw=13); PR.LN(c, *p, lw=7, col=col)
        PR.LN(c, 18, -120, 44, -120, lw=8); PR.LN(c, -34, -104, -2, -104, lw=11)
        if rider: k = math.sin(spin) * 9; PR.LN(c, -16, -112, 4 + k, -66, lw=17); PR.LN(c, 4 + k, -66, 2, -36 - k, lw=13); PR.PG(c, [(-34, -112), (6, -112), (20, -176), (-10, -180)], rider[0], 5); PR.LN(c, 8, -166, 32, -122, lw=12); PR.C(c, 10, -206, 27, rider[1], 5); c.new_path(); c.arc(10, -210, 28, math.pi, 0); fs(c, rgb(rider[2]), 4)
SK = ('#8d5a3b', '#f2c9a0', '#d8a074', '#5f3a26'); SHI = ('#3b6ea5', '#e0a63a', '#4b8b5a', '#d8487a'); HEL = ('#f4d35e', '#ffffff', '#e8503a', '#5aa9e6')
def street(c, tg, storm=0.0, riders=0):
    PR.sky(c, '#46525f' if storm else '#7fc4ee', '#8a97a3' if storm else '#e4f5f2', None if storm else (1560, 170), tg, 5 if storm else 3); cam(c, .75)
    for k in range(9): hh = 230 + (k * 83) % 190; x = -260 + k * 265; c.new_path(); c.rectangle(x, 730 - hh, 215, hh + 20); fs(c, rgb(('#6b7684', '#5c6774')[k % 2] if storm else ('#e8b48a', '#c9d7b0', '#e6cf98')[k % 3]), 5); city_windows(c, x, 730 - hh, 215, hh, k, '#ffd27a' if storm else '#eef5f8', .8)
    cam(c, 1); c.rectangle(-500, 740, W + 1000, 900); fs(c, rgb('#6d7480' if storm else '#b9bfc6'), 6); c.rectangle(-500, 900, W + 1000, 900); fs(c, rgb('#4b515c' if storm else '#70777f'), 5); [PR.FB(c, -300 + k * 260, 965, 130, 10, '#f4f1e6', .8) for k in range(10)]
    bend = .16 * math.sin(tg * 5) + .45 if storm else .03 * math.sin(tg)
    for x in (60, 1840): c.save(); c.translate(x, 760); c.rotate(bend * .4); PR.R(c, -13, -190, 26, 200, 4, '#8a5a3b', 5); c.rotate(bend * .4); PR.C(c, 0, -240, 92, '#3f7a4c' if storm else '#5bb06a', 6); c.restore()
    PR.R(c, 230, 330, 620, 420, 10, '#f2e2c0', 7); PR.R(c, 210, 300, 660, 92, 12, '#e8503a', 7); text(c, 'ROBOT BIKES', 540, 368, 78, (1, 1, 1)); PR.window(c, 620, 450, 180, 170, seed=3); PR.R(c, 300, 450, 190, 296, 6, '#8a5a3b', 6); PR.C(c, 465, 605, 9, '#f4d35e', 3)
    for k in range(6): bike(c, 980 + k * 118, 800, .78, ('#e8503a', '#3b82c4', '#f0b23a')[k % 3], rider=None)
    for k in range(riders): x = (tg * 250 + k * 430) % (W + 700) - 350; bike(c, x, 955 + (k % 2) * 60, .95, ('#3b82c4', '#57b36a', '#f0b23a', '#d8487a')[k % 4], tg * 7, (SHI[k % 4], SK[k % 4], HEL[k % 4]))
def storm(c, t, tg):
    u = tg - T['h2'][0]; s = u > 0; street(c, tg, 1. if s else 0., 0 if s else 2); md = 'happy' if not s else ('shocked' if tg < T['h4'][0] else 'worried'); fl = s and (tg * .63) % 1 < .05
    LS.model(c, 900, 1035, 1.35, mood=md, lean=.10 * math.sin(tg * 6) - .12 if s else 0, armL=.4 + (1.6 if not s else .6), armR=-.4 - (.6 if not s else .9), squash=M.wobble(tg - T['h3'][0], .1) if tg > T['h3'][0] else 0)
    if tg > T['h4'][0] - .3: LS.teacher(c, 1330, 1035, 1.35, flip=True)
    if s:
        for k in range(5): q = (tg * .9 + k * .2) % 1; PR.R(c, lerp(-100, 2000, q), 420 + 90 * math.sin(q * 9 + k) + k * 60, 44, 30, 3, '#fffdf4', 3)
        c.save(); screen(c); rain(c, tg, 260, 4, .5); c.restore()
        if fl: c.save(); screen(c); c.rectangle(0, 0, W, H); fill(c, (1, 1, 1), .5); c.restore()
    c.save(); screen(c); PR.plate(c, 330, 990, 'ready for: 3,763', tg - at('h1', 'three thousand'), 72, '#9ad1d4'); PR.plate(c, 1620, 990, 'real rides: 22', tg - T['h3'][0], 84, '#ff8a7a', rot=.03); c.restore(); SH.fin(c, tg, .4)
def storm_cam(a, b): return [(a, 1000, 560, 1.0), (T['h2'][0] - .05, 960, 540, 1.0), (T['h3'][0] - .05, 930, 650, 1.3), (T['h4'][0] - .05, 1120, 640, 1.2), (T['h5'][0] - .05, 900, 640, 1.55)]
def sunny(c, t, tg):
    """p1..p8 the manager's problem, and mm1..mm6 the end"""
    end = tg > T['p8'][1] + 5; q = lambda i: i in T and T[i][0] - .1 <= tg <= T[i][1] + .4; quiet, busy = q('p5'), q('p7'); n = 0 if quiet else (6 if busy else 3); street(c, tg, 0, n)
    if quiet or q('p4'): [person(c, 1180 + k * 125, 985, .78, skin=SK[k % 4], shirt='#e8503a', hair='#2a1d16', style=('short', 'curly')[k % 2], mood='neutral') for k in range(5)]
    if busy: [person(c, 1380 + k * 150, 985, .85, skin=SK[k % 4], shirt=SHI[k], hair='#2a1d16', style=('short', 'curly')[k % 2], mood='angry') for k in range(3)]; bike(c, 1150, 985, 1.0, '#8d99a6'); PR.plate(c, 1150, 800, 'BROKEN', tg - at('p7', 'broken'), 48, '#ff8a7a')
    md = 'happy' if q('p2') or q('p4') or q('mm1') or q('mm3') else ('worried' if quiet or busy else 'neutral'); LS.model(c, 900, 1035, 1.3, mood=md, armL=1.9 if q('p2') or q('mm3') else .3, armR=-1.9 if q('mm3') else -.3); LS.teacher(c, 560, 1035, 1.3)
    c.save(); screen(c)
    if quiet: PR.plate(c, 1440, 170, 'quiet day: you pay for nothing', tg - T['p5'][0], 56, '#f4d35e')
    if busy: PR.plate(c, 1440, 170, 'busy day: angry customers', tg - T['p7'][0], 56, '#ff8a7a')
    if tg > T['p8'][0] and not end: PR.plate(c, W / 2, 190, 'how many rides today?', tg - at('p8', 'how many'), 92, '#f4d35e')
    if end: PR.plate(c, 1530, 190, '22 degrees, sunny', tg - at('mm3', 'twenty two'), 66, '#f4d35e'); PR.plate(c, 1530, 310, 'ready for: 7,581 rides', tg - at('mm3', 'seven thousand'), 72, '#8fe0a0')
    c.restore(); SH.fin(c, tg, .35)
def sunny_cam(a, b):
    K = [(a, 960, 560, 1.0)]
    for i, k in (('p2', (900, 660, 1.5)), ('p3', (800, 600, 1.12)), ('p4', (1120, 620, 1.1)), ('p5', (1010, 570, 1.02)), ('p6', (900, 660, 1.5)), ('p7', (1010, 570, 1.02)), ('p8', (960, 560, 1.0)), ('mm2', (720, 640, 1.35)), ('mm3', (960, 560, 1.0)), ('mm4', (720, 640, 1.35)), ('mm5', (890, 650, 1.55)), ('mm6', (720, 620, 1.3))): K.append((T[i][0] - .06, *k))
    return [k for k in K if a - .01 <= k[0] < b]
# ------------------------------------------------------------------ the desert: zero percent humidity, and rain
def desert(c, t, tg):
    PR.sky(c, '#f7b25a', '#ffeab8', (1500, 200), tg, 0); cam(c, .7)
    for x, h, w in ((300, 170, 900), (1250, 230, 1100), (1900, 150, 800)): c.new_path(); c.move_to(x - w / 2, 780); c.curve_to(x - w * .2, 780 - h * 1.3, x + w * .15, 780 - h * 1.2, x + w / 2, 780); fs(c, rgb('#e6a94f'), 6)
    cam(c, 1); c.rectangle(-500, 760, W + 1000, 900); fs(c, rgb('#efc06a'), 6)
    for x, y, s in ((330, 900, 1.0), (1560, 880, .85)): PR.R(c, x - 26 * s, y - 260 * s, 52 * s, 260 * s, 24 * s, '#57a05f', 6); PR.R(c, x - 100 * s, y - 190 * s, 38 * s, 90 * s, 18 * s, '#57a05f', 6); PR.R(c, x - 90 * s, y - 122 * s, 70 * s, 34 * s, 14 * s, '#57a05f', 6); PR.R(c, x + 62 * s, y - 220 * s, 38 * s, 100 * s, 18 * s, '#57a05f', 6); PR.R(c, x + 20 * s, y - 140 * s, 70 * s, 34 * s, 14 * s, '#57a05f', 6)
    wet = tg > at('d2', 'it was raining'); LS.model(c, 900, 1010, 1.5, mood='shocked' if wet and tg < T['d4'][0] else 'worried', lid=.5 if not wet else 0, gaze=(0, -1) if wet else (0, 0), armL=1.2 if wet else .3, armR=-1.2 if wet else -.3)
    if tg > T['d4'][0] - .3: LS.teacher(c, 1290, 1010, 1.4, flip=True)
    if wet:
        u = M.spring(tg - at('d2', 'it was raining'), 1.6, 5); y = lerp(-200, 300, u); [PR.C(c, 900 + dx, y + dy, r, '#8d99a6', 5) for dx, dy, r in ((-120, 10, 66), (115, 12, 70), (0, -30, 92))]; c.new_path(); c.rectangle(770, y - 20, 265, 94); fill(c, rgb('#8d99a6'))
        for k in range(26): q = (tg * 2.2 + k * .137) % 1; x = 780 + (k * 47) % 250; yy = lerp(y + 80, 960, q); PR.LN(c, x, yy, x - 5, yy + 30, lw=6, col='#4a90d9')
    c.save(); screen(c); PR.plate(c, 400, 190, 'the file says:', tg - T['d2'][0], 56, '#fffdf4'); PR.plate(c, 400, 300, 'humidity: 0 %', tg - at('d2', 'zero'), 72, '#f4d35e'); PR.plate(c, 400, 420, 'weather: rain', tg - at('d2', 'it was raining'), 72, '#9ad1d4'); PR.plate(c, 1400, 260, 'BROKEN', tg - at('d4', 'broken'), 110, '#ff8a7a', rot=-.1); c.restore(); SH.fin(c, tg, .35)
def desert_cam(a, b): return [(a, 960, 560, 1.0), (T['d2'][0] - .06, 820, 560, 1.06), (T['d3'][0] - .06, 900, 600, 1.4), (T['d4'][0] - .06, 1060, 560, 1.05)]
# ------------------------------------------------------------------ the airport: the fee is the weight times itself
def suitcase(c, x, y, w, h, col, face=None):
    PR.R(c, x - w * .14, y - h - 26, w * .28, 40, 12, '#5a3d25', 6); PR.R(c, x - w / 2, y - h, w, h, 18, col, 7); [PR.R(c, x + k * w * .3 - 9, y - h, 18, h, 2, '#5a3d25', 3) for k in (-1, 1)]
    if face: M.face(c, x, y - h * .5, min(w, h) * .22, skin=col, **face)
def airport(c, t, tg):
    cam(c, .8); PR.FB(c, -500, -400, W + 1000, 1400, '#cfe3ee'); PR.R(c, 120, 90, 1680, 380, 10, '#8fc4ef', 8); [PR.LN(c, 120 + k * 336, 90, 120 + k * 336, 470, lw=7) for k in range(1, 5)]; x = (tg * 70) % 2300 - 250
    c.save(); c.rectangle(124, 94, 1672, 372); c.clip(); PR.EL(c, x, 250, 150, 28, '#ffffff', 5); PR.PG(c, [(x - 20, 250), (x - 80, 320), (x - 30, 320), (x + 45, 250)], '#dfe6ea', 5); PR.PG(c, [(x - 140, 245), (x - 170, 190), (x - 130, 190), (x - 95, 235)], '#e8503a', 5); c.restore()
    cam(c, 1); c.rectangle(-500, 780, W + 1000, 900); fs(c, rgb('#d9d4c4'), 6); LS.teacher(c, 1560, 940, 1.3, flip=True); PR.R(c, 1330, 760, 480, 270, 14, '#3b6ea5', 7); PR.R(c, 1310, 735, 520, 44, 10, '#fffdf4', 6); PR.R(c, 830, 900, 440, 50, 12, '#8d99a6', 6); PR.R(c, 800, 945, 500, 80, 10, '#5c6774', 6)
    w3, w4 = T['w3'][0], at('w3', 'and my big'); small = w3 <= tg < w4; big = tg >= w4
    if small: u = M.spring(tg - w3, 2, 6); suitcase(c, 1040, 902 - 200 * (1 - min(1, u)), 130, 110, '#8fe0a0', dict(smile=.7))
    if big: u = M.spring(tg - w4, 2, 6); suitcase(c, 1040, 902 - 300 * (1 - min(1, u)), 400, 400, '#e0503c', dict(smile=-.5, brow=.7, mouth=.3))
    else: suitcase(c, 330, 1020, 380, 400, '#e0503c'); tg < w3 and suitcase(c, 130, 1030, 130, 110, '#8fe0a0')
    md = 'happy' if tg < T['w2'][0] or small else ('shocked' if tg > T['w5'][0] else 'worried' if tg > T['w4'][0] else 'neutral'); LS.model(c, 620, 1030, 1.4, mood=md, shades=tg < T['w2'][0], armL=.5, armR=-.5 - .8 * (md == 'shocked'), squash=M.wobble(tg - T['w5'][0], .1) if tg > T['w5'][0] else 0)
    c.save(); screen(c); PR.plate(c, 1400, 165, 'fee = weight x weight', tg - at('w2', 'the fee'), 70, '#f4d35e'); small and PR.plate(c, 1040, 600, '2 x 2 = $4', tg - at('w3', 'two times'), 72, '#8fe0a0'); PR.plate(c, 640, 190, '100 x 100 = $10,000', tg - at('w4', 'one hundred times'), 84, '#ff8a7a'); c.restore(); SH.fin(c, tg, .35)
def airport_cam(a, b): return [(a, 620, 620, 1.3), (T['w2'][0] - .06, 1300, 560, 1.12), (T['w3'][0] - .06, 900, 600, 1.1), (T['w4'][0] - .06, 960, 560, 1.0), (T['w5'][0] - .06, 800, 620, 1.2)]
# ------------------------------------------------------------------ the prairie: the rope pulls junk down to exactly zero
JUNK = [('year x wind', 'z11', 'come'), ('wind x spring', 'z12', 'useless'), ('rain x wind', 'z12', 'not small'), ('mist x wind', 'z12', 'and a clue'), ('wind x autumn', 'z13', None)]
def prairie(c, t, tg):
    PR.sky(c, '#f2a65a', '#ffe2b0', (420, 330), tg, 2); cam(c, .7)
    for x, h, w in ((200, 260, 300), (900, 340, 220), (1500, 230, 420)): PR.PG(c, [(x - w / 2, 760), (x - w * .4, 760 - h), (x + w * .4, 760 - h), (x + w / 2, 760)], '#c9683f', 6)
    cam(c, 1); c.rectangle(-500, 740, W + 1000, 900); fs(c, rgb('#e0b06a'), 6); hx, hy = 560, 520; y0 = 830; line(c, 850, y0, 2300, y0, 8); text(c, 'zero', 1780, y0 + 70, 64, INK); tgt = None
    for k, (nm, i, w) in enumerate(JUNK):
        t0 = at(i, w) if w else T[i][0]; u = (tg - t0) / .9; x = 940 + (k % 3) * 310 + (k // 3) * 150; y = 330 + (k // 3) * 190 + 12 * math.sin(tg * 2 + k); d = M.inout(clamp((u - .45) / .55))
        if u > 1.4: PR.plate(c, x, y0, '0', 9, 60, '#8fe0a0'); continue
        PR.plate(c, x, lerp(y, y0 - 20, d), nm, 9, 46 * (1 - .5 * d), '#fffdf4')
        if 0 < u < 1.1: tgt = (x, lerp(y, y0 - 20, d), clamp(u / .45))
    if tgt: e = ease(tgt[2]); ex, ey = lerp(hx, tgt[0], e), lerp(hy, tgt[1], e)
    else: ex, ey = hx + 60 * math.cos(tg * 9), hy - 150
    c.new_path(); c.move_to(hx, hy); c.curve_to(lerp(hx, ex, .4), min(hy, ey) - 90, lerp(hx, ex, .7), min(hy, ey) - 60, ex, ey - 30); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke_preserve(); c.set_source_rgb(*rgb('#e8c27a')); c.set_line_width(7); c.stroke()
    c.save(); c.translate(ex, ey); c.scale(1, .42); c.new_path(); c.arc(0, 0, 110 if tgt else 130, 0, 7); c.restore(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke_preserve(); c.set_source_rgb(*rgb('#e8c27a')); c.set_line_width(7); c.stroke()
    rx, ry, s = 440, 1020, 1.5; LS.model(c, rx, ry, s, mood='happy', armR=2.45, armL=.4); bx = ry - 366 * s
    PR.EL(c, rx, bx + 6, 190, 34, '#8a5a2b', 6); PR.R(c, rx - 82, bx - 104, 164, 112, 34, '#8a5a2b', 6); PR.R(c, rx - 82, bx - 24, 164, 22, 4, '#c8312c', 4)
    SH.fin(c, tg, .4)
def prairie_cam(a, b): return [(a, 960, 560, 1.0), (T['z12'][0] - .08, 1000, 560, 1.06), (T['z13'][0] - .08, 1010, 600, 1.12)]
# ------------------------------------------------------------------ thumbnail
def thumb(path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; street(c, 1.3, 1., 0); screen(c); c.rectangle(0, 0, W, H); fill(c, rgb('#16304a'), .45); rain(c, 1.3, 260, 4, .55)
    c.identity_matrix(); PR.R(c, 70, 560, 950, 430, 30, '#fffdf4', 12); PR.bigtext(c, 'AI SAID: 3,763', 545, 715, 150, '#4fb0ff', 1, 13); PR.bigtext(c, 'REALITY: 22', 545, 915, 185, '#ff5a4a', 1, 15); robot(c, 1460, 1500, 2.75, mood='shocked', armL=2.5, armR=2.5); PR.bigtext(c, 'REAL DATA PROJECT', 800, 215, 190, '#fff275', 1, 18)
    s.write_to_png(path + '.tmp.png'); from PIL import Image; Image.open(path + '.tmp.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(path); os.remove(path + '.tmp.png'); print('thumbnail:', path)
