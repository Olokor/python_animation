"""place.py - the story scenes (bike shop, storm, desert, airport, prairie) and the thumbnail"""
import os, numpy as np, engine as E
from engine import *
from toolkit import *
import motion as M, props as PR
TALL = H > W; LOOK = dict(skin='#c98d63', shirt='#f4d35e', jacket='#2f6f8f', hair='#8d8d8d', style='short', tie='#e8503a', beard='stubble', glasses=True)        # the boss
def bike(c, x, y, s=1.0, col='#e8503a', spin=0.0, rider=None):
    with PR.at(c, x, y, s):
        for dx in (-52, 52): c.new_path(); c.arc(dx, -38, 36, 0, 7); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); [PR.LN(c, dx, -38, dx + 33 * math.cos(a), -38 + 33 * math.sin(a), lw=2) for a in np.arange(5) * 1.2566 + spin]
        for p in ((-52, -38, -18, -92), (-18, -92, 36, -92), (36, -92, 0, -38), (0, -38, -52, -38), (-18, -92, 0, -38), (36, -92, 52, -38), (30, -116, 36, -92)): PR.LN(c, *p, lw=13); PR.LN(c, *p, lw=7, col=col)
        PR.LN(c, 18, -120, 44, -120, lw=8); PR.LN(c, -34, -104, -2, -104, lw=11)
        if rider: k = math.sin(spin) * 9; PR.LN(c, -16, -112, 4 + k, -66, lw=17); PR.LN(c, 4 + k, -66, 2, -36 - k, lw=13); PR.PG(c, [(-34, -112), (6, -112), (20, -176), (-10, -180)], rider[0], 5); PR.LN(c, 8, -166, 32, -122, lw=12); PR.C(c, 10, -206, 27, rider[1], 5); c.new_path(); c.arc(10, -210, 28, math.pi, 0); fs(c, rgb(rider[2]), 4)
SK = ('#8d5a3b', '#f2c9a0', '#d8a074', '#5f3a26'); SHI = ('#3b6ea5', '#e0a63a', '#4b8b5a', '#d8487a'); HEL = ('#f4d35e', '#ffffff', '#e8503a', '#5aa9e6')
def cloud_(c, x, y, s=1.0, col='#8d99a6'): [PR.C(c, x + dx * s, y + dy * s, r * s, col, 5) for dx, dy, r in ((-120, 10, 66), (115, 12, 70), (0, -30, 92))]; c.new_path(); c.rectangle(x - 130 * s, y - 20 * s, 265 * s, 94 * s); fill(c, rgb(col))
def street(c, tg, storm=0.0, riders=0, hot=False):
    PR.sky(c, '#46525f' if storm else '#ffb347' if hot else '#7fc4ee', '#8a97a3' if storm else '#ffe3a0' if hot else '#e4f5f2', None if storm else (1560 if not TALL else 900, 170 if not TALL else 560), tg, 5 if storm else 0 if hot else 3); cam(c, .75)
    for k in range(9): hh = 230 + (k * 83) % 190; x = -260 + k * 265; c.new_path(); c.rectangle(x, 730 - hh, 215, hh + 20); fs(c, rgb(('#6b7684', '#5c6774')[k % 2] if storm else ('#e8b48a', '#c9d7b0', '#e6cf98')[k % 3]), 5); city_windows(c, x, 730 - hh, 215, hh, k, '#ffd27a' if storm else '#eef5f8', .8)
    cam(c, 1); c.rectangle(-600, 740, W + 1500, 400); fs(c, rgb('#6d7480' if storm else '#b9bfc6'), 6); c.rectangle(-600, 1060, W + 1500, 1400); fs(c, rgb('#4b515c' if storm else '#70777f'), 5); [PR.FB(c, -300 + k * 260, 1250 if TALL else 1072, 130, 10, '#f4f1e6', .8) for k in range(10)]
    bend = .16 * math.sin(tg * 5) + .45 if storm else .03 * math.sin(tg); sx = 320 if TALL else 60; ys = 130 if TALL else 0
    for x in (60, 1840): c.save(); c.translate(x, 760); c.rotate(bend * .4); PR.R(c, -13, -190, 26, 200, 4, '#8a5a3b', 5); c.rotate(bend * .4); PR.C(c, 0, -240, 92, '#3f7a4c' if storm else '#5bb06a', 6); c.restore()
    PR.R(c, 230 + sx, 330, 620, 420, 10, '#f2e2c0', 7); PR.R(c, 210 + sx, 300 + ys, 660, 92, 12, '#e8503a', 7); text(c, 'ROBOT BIKES', 540 + sx, 368 + ys, 78, (1, 1, 1)); PR.window(c, 620 + sx, 470 + ys / 2, 180, 150, seed=3); PR.R(c, 300 + sx, 450 + ys / 2, 190, 296 - ys / 2, 6, '#8a5a3b', 6)
    for k in range(6): bike(c, 1030 + k * 130, 815, .78, ('#e8503a', '#3b82c4', '#f0b23a')[k % 3])
    for k in range(riders): x = (tg * 250 + k * 430) % (W + 1400) - 350; bike(c, x, 900 + (k % 2) * 45, .95, ('#3b82c4', '#57b36a', '#f0b23a', '#d8487a')[k % 4], tg * 7, (SHI[k % 4], SK[k % 4], HEL[k % 4]))
def desert(c, tg):
    PR.sky(c, '#f7b25a', '#ffeab8', (1500, 200), tg, 0); cam(c, .7)
    for x, h, w in ((300, 170, 900), (1250, 230, 1100), (1900, 150, 800)): c.new_path(); c.move_to(x - w / 2, 780); c.curve_to(x - w * .2, 780 - h * 1.3, x + w * .15, 780 - h * 1.2, x + w / 2, 780); fs(c, rgb('#e6a94f'), 6)
    cam(c, 1); c.rectangle(-600, 760, W + 1500, 1500); fs(c, rgb('#efc06a'), 6)
    for x, y, s in ((300, 900, 1.0), (1600, 880, .85)): PR.R(c, x - 26 * s, y - 260 * s, 52 * s, 260 * s, 24 * s, '#57a05f', 6); PR.R(c, x - 100 * s, y - 190 * s, 38 * s, 90 * s, 18 * s, '#57a05f', 6); PR.R(c, x - 90 * s, y - 122 * s, 70 * s, 34 * s, 14 * s, '#57a05f', 6); PR.R(c, x + 62 * s, y - 220 * s, 38 * s, 100 * s, 18 * s, '#57a05f', 6); PR.R(c, x + 20 * s, y - 140 * s, 70 * s, 34 * s, 14 * s, '#57a05f', 6)
def suitcase(c, x, y, w, h, col, face=None):
    PR.R(c, x - w * .14, y - h - 26, w * .28, 40, 12, '#5a3d25', 6); PR.R(c, x - w / 2, y - h, w, h, 18, col, 7); [PR.R(c, x + k * w * .3 - 9, y - h, 18, h, 2, '#5a3d25', 3) for k in (-1, 1)]
    if face: M.face(c, x, y - h * .5, min(w, h) * .22, skin=col, **face)
def airport(c, tg, ev, u):
    cam(c, .8); PR.FB(c, -600, -600, W + 1500, 1600, '#cfe3ee'); PR.R(c, 120, 90 if not TALL else 330, 1680, 380 if not TALL else 260, 10, '#8fc4ef', 8); y0 = 250 if not TALL else 450; x = (tg * 70) % 2300 - 250
    PR.EL(c, x, y0, 150, 28, '#ffffff', 5); PR.PG(c, [(x - 20, y0), (x - 80, y0 + 70), (x - 30, y0 + 70), (x + 45, y0)], '#dfe6ea', 5); PR.PG(c, [(x - 140, y0 - 5), (x - 170, y0 - 60), (x - 130, y0 - 60), (x - 95, y0 - 15)], '#e8503a', 5); [PR.LN(c, 120 + k * 336, 90 if not TALL else 330, 120 + k * 336, 470 if not TALL else 590, lw=7) for k in range(6)]
    cam(c, 1); c.rectangle(-600, 780, W + 1500, 1500); fs(c, rgb('#d9d4c4'), 6); PR.R(c, 1400, 760, 420, 270, 14, '#3b6ea5', 7); PR.R(c, 1380, 735, 460, 44, 10, '#fffdf4', 6); PR.R(c, 985, 985, 200, 40, 10, '#8d99a6', 6)
    if ev == 'bag1': q = M.spring(u, 2, 6); suitcase(c, 1085, 984 - 200 * (1 - min(1, q)), 110, 90, '#8fe0a0', dict(smile=.7))
    if ev == 'bag2': q = M.spring(u, 2, 6); suitcase(c, 1085, 984 - 300 * (1 - min(1, q)), 190, 310, '#e0503c', dict(smile=-.5, brow=.7, mouth=.3))
    if ev == 'airport': [suitcase(c, 560 + k * 150 if not TALL else 640 + k * 100, 1000 - 20 * k, 150, 190 - 40 * k, col) for k, col in enumerate(('#e0503c', '#8fe0a0'))]
JUNK = [('year x wind', .4), ('wind x spring', 4.2), ('rain x wind', 6.6), ('mist x wind', 8.6), ('wind x autumn', 999)]
def prairie(c, tg, u, bye=False):
    if bye: u = 999.1 + max(0, u)                                         # the last one goes when he says goodbye
    PR.sky(c, '#f2a65a', '#ffe2b0', (420, 330), tg, 2); cam(c, .7)
    for x, h, w in ((200, 260, 300), (900, 340, 220), (1500, 230, 420)): PR.PG(c, [(x - w / 2, 760), (x - w * .4, 760 - h), (x + w * .4, 760 - h), (x + w / 2, 760)], '#c9683f', 6)
    cam(c, 1); c.rectangle(-600, 740, W + 1500, 1400); fs(c, rgb('#e0b06a'), 6); y0 = 880; line(c, 1090, y0, 2300, y0, 8); text(c, 'zero', 1820, y0 + 70, 64, INK); tgt = None; hx, hy = 985, 640
    for k, (nm, t0) in enumerate(JUNK):
        q = (u - t0) / .9; x = 1230 + (k % 2) * 330 + (k // 4) * 160; y = 300 + (k // 2) * 170 + 12 * math.sin(tg * 2 + k); d = M.inout(clamp((q - .45) / .55))
        if q > 1.4: PR.plate(c, 1150 + k * 130, y0, '0', 9, 60, '#8fe0a0'); continue
        PR.plate(c, x, lerp(y, y0 - 20, d), nm, 9, 50 * (1 - .4 * d), '#fffdf4')
        if 0 < q < 1.1: tgt = (x, lerp(y, y0 - 20, d), clamp(q / .45))
    if tgt: e = ease(tgt[2]); ex, ey = lerp(hx, tgt[0], e), lerp(hy, tgt[1], e)
    else: ex, ey = hx + 60 * math.cos(tg * 9), hy - 190
    for lw, col in ((13, INK), (7, rgb('#e8c27a'))): c.new_path(); c.move_to(hx, hy); c.curve_to(lerp(hx, ex, .4), min(hy, ey) - 90, lerp(hx, ex, .7), min(hy, ey) - 60, ex, ey - 30); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke(); c.save(); c.translate(ex, ey); c.scale(1, .42); c.new_path(); c.arc(0, 0, 120, 0, 7); c.restore(); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
def world(c, tg, ev='', u=9.0):
    if ev in ('desert', 'wet'): desert(c, tg); return
    if ev in ('airport', 'bag1', 'bag2'): airport(c, tg, ev, u); return
    if ev in ('prairie', 'bye'): prairie(c, tg, u, ev == 'bye'); return
    if ev == 'sock': airport(c, tg, '', u); PR.pop(c, u, 1085, 900, lambda c, *a, **k: None, 1) if 0 else suitcase(c, 1085, 984, 120, 84, '#8fe0a0', dict(smile=.8)); return
    street(c, tg, 1. if ev in ('storm', 'rain') else 0., dict(quiet=0, busy=5, storm=0, rain=0, hot=0, closed=0).get(ev, 2), ev == 'hot')
    if ev == 'quiet': [person(c, 1440 + k * 95, 1000, .75, skin=SK[k % 4], shirt='#e8503a', hair='#2a1d16', style=('short', 'curly')[k % 2], mood='neutral', blink=blinking(tg, k)) for k in range(5)]
    if ev == 'busy': [person(c, 1480 + k * 150, 1010, .85, skin=SK[k % 4], shirt=SHI[k], hair='#2a1d16', style=('short', 'curly')[k % 2], mood='worried') for k in range(3)]; bike(c, 1085, 1000, .9, '#8d99a6')
    if ev == 'hot': [PR.PG(c, [(x - 60, 1050), (x - 20, 1030 + 5 * math.sin(tg * 3 + x)), (x + 70, 1052)], '#e8503a', 4) for x in (1085, 700)]
def over(c, tg, ev, u):
    if ev in ('storm', 'rain'):
        if ev == 'storm':
            for k in range(5): q = (tg * .9 + k * .2) % 1; PR.R(c, lerp(-100, 2000, q), 420 + 90 * math.sin(q * 9 + k) + k * 60, 44, 30, 3, '#fffdf4', 3)
        c.save(); screen(c); rain(c, tg, 260 if ev == 'storm' else 120, 4, .5 if ev == 'storm' else .4)
        if ev == 'storm' and (tg * .63) % 1 < .05: c.rectangle(0, 0, W, H); fill(c, (1, 1, 1), .5)
        c.restore()
    if ev == 'wet':
        y = lerp(-200, 330, min(1.05, M.spring(u, 1.6, 5))); cloud_(c, 900, y)
        for k in range(26): q = (tg * 2.2 + k * .137) % 1; x = 780 + (k * 47) % 250; yy = lerp(y + 80, 1000, q); PR.LN(c, x, yy, x - 5, yy + 30, lw=6, col='#4a90d9')
    if ev in ('prairie', 'bye'): bx = 1035 - 366 * 1.3; PR.EL(c, 900, bx + 8, 165, 30, '#8a5a2b', 6); PR.R(c, 829, bx - 88, 142, 98, 30, '#8a5a2b', 6); PR.R(c, 829, bx - 20, 142, 20, 4, '#c8312c', 4)
def thumb(path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; street(c, 1.3, 1., 0); screen(c); c.rectangle(0, 0, W, H); fill(c, rgb('#16304a'), .5); rain(c, 1.3, 260, 4, .55)
    c.identity_matrix(); robot(c, 1480, 1480, 2.9, mood='shocked', armL=2.5, armR=2.5); PR.R(c, 60, 90, 1010, 400, 34, '#fffdf4', 12); PR.bigtext(c, 'AI SAID', 560, 245, 130, '#4fb0ff', 1, 12); PR.bigtext(c, '3,763', 560, 450, 210, '#4fb0ff', 1, 15); PR.R(c, 60, 560, 1010, 430, 34, '#fffdf4', 12); PR.bigtext(c, 'REALITY', 560, 715, 130, '#ff5a4a', 1, 12); PR.bigtext(c, '22', 560, 950, 260, '#ff5a4a', 1, 18)
    s.write_to_png(path + '.tmp.png'); from PIL import Image; Image.open(path + '.tmp.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(path); os.remove(path + '.tmp.png'); print('thumbnail:', path)
def cover(c, n):
    if n == 1: cloud_(c, 540, 830, 1.6); [PR.LN(c, 330 + k * 60, 960 + (k % 2) * 40, 315 + k * 60, 1050 + (k % 2) * 40, lw=10, col='#4a90d9') for k in range(8)]
    elif n == 5: PR.plate(c, 540, 980, '100 %', 9, 190, '#8fe0a0', rot=-.05)
    elif n == 7: suitcase(c, 540, 1180, 420, 400, '#e0503c', dict(smile=-.5, brow=.7, mouth=.3))
    elif n == 8: [PR.plate(c, 540, 760 + k * 190, t, 9, 120, col, rot=(-.04, .04)[k]) for k, (t, col) in enumerate((('test: 455', '#8fe0a0'), ('life: 767', '#ff8a7a')))]
    elif n == 2: person(c, 540, 1330, 2.0, **LOOK, mood='happy')
    else: bike(c, 540, 1130, 3.0, {3: '#e8503a', 4: '#3b82c4', 6: '#f0b23a'}[n])
