"""sets.py - the worlds outside the classroom, and the thumbnail"""
import numpy as np, engine as E
from engine import *
from toolkit import *
import motion as M, props as PR, data as D
SH = LS = T = at = None
def bind(show, ls): global SH, LS, T, at; SH, LS, T, at = show, ls, show.T, show.at
# ------------------------------------------------------------------ the plane: rent = 2 rooms - 0.5 km + 3, in real 3D
HS, ZS = .22, .55
def rent(x, z): return 2 * x - .5 * (z / ZS) + 3
def plane(c, t, tg):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#1d2b54'), rgb('#e8a08a')); a, z = T['e1'][0] - .5, T['e3'][1] + .6; k = clamp((tg - a) / (z - a)); ang = lerp(-.45, -.05, smooth(k)); r = 7.4; cx, cz = 2.5, 2.4
    p = M.P3((cx - math.sin(ang) * r, 6.6, cz - math.cos(ang) * r), yaw=ang, pitch=-.56, f=1.15); p.surface(rent, (0, 5), (0, 5), n=16, height=HS, cols=('#2b6cb0', '#4fb3a5', '#f4d35e', '#e8623a')); u = tg - at('e3', 'each ball')
    for j, (rm, km) in enumerate(D.XM):
        q = M.spring(u - j * .2, 1.6, 4)
        if u - j * .2 > 0: p.ball(rm, rent(rm, km * ZS) * HS + .16 + 2.5 * max(0, 1 - q), km * ZS, .17, '#ffffff')
    wx = M.keys(tg, [(at('e1', 'walk right'), 1.2), (at('e1', 'walk away'), 3.6), (T['e1'][1], 3.6)]); wz = M.keys(tg, [(at('e1', 'walk away'), .5), (T['e1'][1], 2.6)])
    p.sprite(wx, rent(wx, wz) * HS, wz, lambda c_: LS.model(c_, 0, 0, 1, walk=1. if at('e1', 'walk right') < tg < T['e1'][1] else 0, mood='happy' if T['e2'][0] < tg < T['e2'][1] + .5 else 'neutral'), size=1.15, bias=-1.4); p.flush(c); screen(c)
    for s, w, y in (('left to right: rooms', 'left to right', 200), ('near to far: km', 'near to far', 290), ('height: rent', 'height', 380)):
        if tg < T['e2'][0]: PR.plate(c, 330, y, s, tg - at('e1', w), 50, '#fffdf4')
    SH.fin(c, tg, .35)
# ------------------------------------------------------------------ the cafe: zero, two, four cups
def cafe(c, t, tg):
    PR.room(c, '#f0c9a0', '#8a5a3b', 800, '#e0b184'); PR.window(c, 1330, 150, 380, 330); cam(c, 1.0); n = 0 if tg < T['f3'][0] else (2 if tg < T['f5'][0] else 4); foc = {0: 1, 2: 5, 4: 1}[n]; jit = math.sin(tg * 70) * 9 * (n == 4)
    PR.R(c, 160, 150, 560, 130, 16, '#24433a', 8); text(c, 'COFFEE AND FOCUS', 440, 238, 64, YEL)
    PR.R(c, 420, 760, 620, 60, 12, '#c98f5a', 7); PR.R(c, 470, 820, 520, 230, 8, '#a56a3e', 7)
    for k in range(n): u = tg - (T['f3'][0] if k < 2 else T['f5'][0]) - (k % 2) * .25; PR.pop(c, u, 520 + k * 130, 725, cup, 1.0)
    md = 'shocked' if n == 4 else ('happy' if n == 2 else 'worried'); LS.model(c, 760 + jit, 1010, 1.35, mood=md, lid=.7 if n == 0 else 0, armL=.3 + .9 * (n == 2) + abs(jit) * .05, armR=-.3 - .9 * (n == 2) - abs(jit) * .05, squash=M.wobble(tg - T['f4'][0], .1) if n == 2 else 0)
    LS.teacher(c, 1430, 1030, 1.35, flip=True); PR.R(c, 1090, 330, 190, 350, 14, '#fffdf4', 7); u = M.spring(tg - T[{0: 'f2', 2: 'f4', 4: 'f6'}[n]][0], 2, 6) if tg > T[{0: 'f2', 2: 'f4', 4: 'f6'}[n]][0] else .001
    for k in range(5): PR.R(c, 1115, 612 - k * 58, 140, 48, 6, '#57b36a' if k < round(foc * min(u, 1)) else '#ddd6c6', 4)
    text(c, 'focus', 1185, 385 - 70, 50, INK); SH.fin(c, tg, .4)
def cup(c):
    PR.R(c, -38, -38, 76, 74, 12, '#ffffff', 5); c.new_path(); c.arc(44, -4, 20, -1.5, 1.5); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); PR.EL(c, 0, -36, 36, 9, '#5a3320', 4); steam(c, E.TNOW, 0, -50, .8)
def cafe_cam(a, b): return [(a, 960, 540, 1.0), (T['f2'][0] - .08, 800, 600, 1.45), (T['f3'][0] - .08, 1000, 560, 1.05), (T['f4'][0] - .08, 800, 600, 1.4), (T['f5'][0] - .08, 1000, 560, 1.05), (T['f6'][0] - .08, 800, 600, 1.5)]
# ------------------------------------------------------------------ the park: the weight is a dog on a stretchy leash
def park(c, t, tg):
    PR.sky(c, '#7fc4ee', '#e4f5f2', (1500, 180), tg, 3); cam(c, .8); c.rectangle(-500, 700, W + 1000, 900); fs(c, rgb('#8ccb72'), 6)
    for x in (-60, 420, 1180, 1720): PR.R(c, x - 14, 560, 28, 170, 4, '#8a5a3b', 5); PR.C(c, x, 520, 90, '#4b9b5a', 6)
    cam(c, 1); c.rectangle(-500, 860, W + 1000, 700); fs(c, rgb('#d9c08a'), 6); goal, px_ = 1650, 560
    x = M.keys(tg, [(T['k1'][0], 760), (at('k2', 'run towards'), 800), (at('k2', 'but the'), 1420, M.inout), (at('k2', 'harder'), 1480), (at('k2', 'harder') + .7, 980, M.inout), (at('k4', 'a little'), 900), (at('k4', 'a long'), 900), (at('k4', 'a long') + 1.0, 1400, M.inout), (at('k4', 'and lambda'), 1400), (at('k4', 'and lambda') + .9, 860, M.inout)])
    s = (x - px_) / 900; hx, hy = px_ + 70, 800; n = 260; c.new_path()
    for i in range(n + 1): u = i / n; xx = lerp(hx, x - 40, u); yy = lerp(hy, 880, u) + 26 * math.sin(u * math.pi * 14) * (1.1 - clamp(s)); (c.line_to if i else c.move_to)(xx, yy)
    c.set_source_rgb(*INK); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(*mix(rgb('#57b36a'), rgb('#e8503a'), clamp(s))); c.set_line_width(9); c.stroke()
    LS.teacher(c, px_, 1000, 1.45, armR=.75, lean=-.10 * clamp(s)); animal(c, x + 120, 985, 1.0, 'dog', walk=1 if int(tg * 2) % 2 else .6); PR.plate(c, x + 110, 690, 'the weight, w', tg - T['k3'][0], 52)
    PR.plate(c, goal, 470, 'THE|DATA', tg - T['k2'][0], 66, '#9ad1d4'); LS.model(c, 250, 1010, 1.2, gaze=(.9, 0));
    PR.plate(c, 960, 200, 'leash cost = lambda x w^2', tg - at('k4', 'because ridge'), 62); SH.fin(c, tg, .35)
def park_cam(a, b): return [(a, 960, 560, 1.0), (T['k2'][0] - .08, 1010, 600, 1.08), (T['k3'][0] - .08, 330, 700, 1.6), (T['k4'][0] - .08, 1000, 580, 1.05)]
# ------------------------------------------------------------------ the prairie: the rope pulls junk down to exactly zero
JUNK = [('lucky number', 'n1', 'come'), ('shoe size', 'n2', 'ropes'), ('doorbell', 'n2', 'pulls'), ('weekday', 'n2', 'not small'), ('pigeons', 'n3', None)]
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
def prairie_cam(a, b): return [(a, 960, 560, 1.0), (T['n2'][0] - .08, 1000, 560, 1.06), (T['n3'][0] - .08, 1010, 600, 1.12)]
# ------------------------------------------------------------------ thumbnail
def thumb(path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; vgrad(c, 0, 0, W, H, rgb('#ff8a3c'), rgb('#ffd166'))
    for i in range(22): a = i / 22 * 2 * math.pi; poly(c, [(1430, 620), (1430 + math.cos(a) * 2400, 620 + math.sin(a) * 2400), (1430 + math.cos(a + .14) * 2400, 620 + math.sin(a + .14) * 2400)]); fill(c, (1, 1, 1), .16)
    PR.R(c, 70, 400, 960, 600, 24, '#1f3a2c', 12); P = Plot(120, 440, 980, 960, (0, 4.15), (-11, 10.5)); c.save(); c.rectangle(82, 412, 936, 576); c.clip(); X = np.linspace(D.px[0], 4, 300); Y = D.PM[9](X)
    for col, lw in (((0, 0, 0), 26), (rgb('#ff5a4a'), 16)):
        c.new_path(); [(c.line_to if i else c.move_to)(P.X(u), P.Y(v)) for i, (u, v) in enumerate(zip(X, Y))]; c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for u, v in zip(D.px, D.py): c.new_path(); c.arc(P.X(u), P.Y(v), 19, 0, 7); fs(c, rgb('#ffe14a'), 6)
    c.restore(); robot(c, 1440, 1490, 2.75, mood='shocked', armL=2.5, armR=2.5); PR.bigtext(c, '10/10... THEN THIS', 900, 190, 190, '#fff275', 1, 18); PR.bigtext(c, '-10?', 560, 930, 170, '#ffffff', 1, 16)
    s.write_to_png(path + '.tmp.png'); from PIL import Image; Image.open(path + '.tmp.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(path); os.remove(path + '.tmp.png'); print('thumbnail:', path)
import os
