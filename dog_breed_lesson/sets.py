"""sets.py - the places outside the classroom, and the thumbnail"""
import os, numpy as np, engine as E
from engine import *
from toolkit import *
import motion as M, props as PR, data as D, dogs as DG
SH = LS = T = at = None
def bind(show, ls): global SH, LS, T, at; SH, LS, T, at = show, ls, show.T, show.at
# ------------------------------------------------------------------ chapter cards: a dog looks in
BG = ('#2f6f8f', '#8a4a6a', '#3f7a52', '#b5652f', '#5a4f8f')
def card(cid, n):
    num = int(cid[2:]); kind = D.ORDER[(num * 3) % 10]; top = BG[num % 5]
    def draw(c, t, tg):
        screen(c); vgrad(c, 0, 0, W, H, rgb(top), mix(rgb(top), (0, 0, 0), .55)); c.new_path(); c.arc(W / 2, 1180, 620, 0, 7); fill(c, (1, 1, 1), .08); u = tg - T[cid][0]; up = M.spring(u - .1, 1.5, 5) if u > .1 else .001
        DG.head(c, W / 2, 1150 - 260 * up, 1.75, kind, blink=.95 < u < 1.08, gaze=(0, -.5), mouth=.5 * (u > .7)); k = ease(u / .4); text(c, SH.part_label, W / 2, 300, 50, YEL, a=k); text(c, SH.DISP[cid], W / 2, 440, 132, (1, 1, 1), a=k, maxw=1700)
    return draw
# ------------------------------------------------------------------ cold open: the calm Chihuahua
def gallery(c, t, tg):
    PR.room(c, '#f0c9a0', '#8a5a3b', 800, '#e0b184'); PR.window(c, 80, 170, 300, 320); cam(c, 1)
    PR.R(c, 700, 110, 520, 560, 14, '#c98f2e', 8); PR.R(c, 735, 145, 450, 490, 6, '#bfe3f2', 6); DG.flower(c, 960, 330, 1.45); PR.plate(c, 960, 735, 'CHIHUAHUA 74%', tg - at('h1', 'chihuahua'), 72, '#f4d35e')
    LS.model(c, 450, 1010, 1.3, mood='happy', armR=1.9 if tg < T['h1'][1] else .3, armL=.3); LS.teacher(c, 1480, 1030, 1.3, flip=True, mood='worried' if tg > T['h3'][0] else 'neutral'); SH.fin(c, tg, .4)
def gallery_cam(a, b): return [(a, 960, 540, 1.0), (T['h2'][0] - .08, 1400, 660, 1.5), (T['h3'][0] - .08, 560, 640, 1.45)]
# ------------------------------------------------------------------ the dog show: ten breeds
def show(c, t, tg):
    cam(c, .7); vgrad(c, -400, -300, W + 800, H + 700, rgb('#7a3b5e'), rgb('#e8907a')); [PR.PG(c, [(k * 130 - 200, 60), (k * 130 - 80, 60), (k * 130 - 140, 160)], ('#f4d35e', '#9ad1d4', '#ff9d8f')[k % 3], 5) for k in range(18)]; line(c, -400, 60, W + 400, 60, 6)
    cam(c, 1); c.rectangle(-500, 800, W + 1000, 700); fs(c, rgb('#c8463c'), 7); PR.R(c, 100, 470, 1720, 60, 10, '#a56a3e', 7); u = tg - T['d2'][0]
    if tg < T['d3'][0]:
        M.odometer(c, 960, 320, int(20580 * ease((tg - at('d2', 'twenty thousand')) / 2.2)) if tg > at('d2', 'twenty thousand') else 0, 5, 120, ''); PR.plate(c, 960, 180, 'STANFORD DOGS', tg - at('d2', 'stanford'), 84); PR.plate(c, 620, 440, 'photos', tg - at('d2', 'photos'), 56, '#fffdf4'); PR.plate(c, 1300, 440, '120 breeds', tg - at('d2', 'one hundred'), 56, '#fffdf4'); [DG.sit(c, 300 + k * 330, 905, .95, n, mouth=.5 * (k % 2)) for k, n in enumerate(('pug', 'beagle', 'Samoyed', 'German shepherd', 'golden retriever'))]
    else:
        hot = tg > T['d4'][0]; words = ('chihuahua', 'pug', 'beagle', 'golden', 'labrador', 'german', 'husky', 'malamute', 'rottweiler', 'samoyed')
        for k, (n, w) in enumerate(zip(D.ORDER, words)):
            q = tg - at('d3', w); x = 250 + (k % 5) * 355; y = 482 if k < 5 else 858
            if q < 0: continue
            hop = -60 * max(0, math.sin(min(q * 7, math.pi))) - (26 * abs(math.sin(tg * 5 + k)) if hot and n in ('husky', 'malamute') else 0); hot and n in ('husky', 'malamute') and glow(c, x, y - 150, 260, rgb('#fff2a8'), .9)
            DG.sit(c, x, y + hop, .92 * min(1.15, PR.sp(q) or .001) * .92, n, mouth=.6 if q < .8 else 0); PR.plate(c, x, y + 32, n, q, 34, '#fffdf4', pad=16)
    SH.fin(c, tg, .4)
def show_cam(a, b): return [(a, 960, 540, 1.0), (T['d4'][0] - .08, 780, 720, 1.55), (T['d5'][0] - .08, 780, 690, 1.35)]
# ------------------------------------------------------------------ the park: rules by hand
def park(c, t, tg):
    PR.sky(c, '#7fc4ee', '#e4f5f2', (1560, 170), tg, 3); cam(c, .8); c.rectangle(-500, 690, W + 1000, 900); fs(c, rgb('#8ccb72'), 6)
    for x in (-40, 900, 1840): PR.R(c, x - 14, 540, 28, 180, 4, '#8a5a3b', 5); PR.C(c, x, 500, 95, '#4b9b5a', 6)
    cam(c, 1); c.rectangle(-500, 860, W + 1000, 700); fs(c, rgb('#d9c08a'), 6); sad = tg > T['k2'][0]
    PR.R(c, 110, 130, 600, 380, 12, '#fffdf4', 7); text(c, 'MY RULES', 410, 205, 70, INK)
    for j, (i, w, s) in enumerate((('k1', 'pointy', '1. pointy ears = husky'), ('k3', 'pointy', '2. ...and not a cat'), ('k5', None, '3. what is a cat?'))):
        tg > (at(i, w) if w else T[i][0]) and text(c, s, 145, 295 + j * 85, 56, INK if j < 2 else rgb('#c8302a'), font='Patrick Hand', bold=False, align='l')
    LS.model(c, 560, 1010, 1.2, mood='happy' if not sad else 'worried', armR=1.5 if tg < T['k2'][0] or T['k3'][0] < tg < T['k4'][0] else .3); cat(c, 1010, 1010, 1.0); tg < at('k2', 'cat') and PR.plate(c, 1010, 620, 'HUSKY!', tg - at('k1', 'husky!'), 64);
    if tg > at('k2', 'cat'): stamp(c, 1010, 625, 'CAT', clamp((tg - at('k2', 'cat')) / .25), -.15, size=120)
    LS.teacher(c, 1560, 1030, 1.3, flip=True); SH.fin(c, tg, .35)
def cat(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); PR.shadow(c, 0, 0, 110); g = rgb('#f2a03a'); c.new_path(); c.move_to(70, -30); c.curve_to(190, -30, 150, -190 + 14 * math.sin(E.TNOW * 2), 190, -220); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*g); c.set_line_width(24); c.stroke(); PR.EL(c, 0, -80, 78, 86, '#f2a03a', 6); PR.EL(c, 0, -70, 40, 56, '#fff3dc', .1)
    for sd in (-1, 1): PR.PG(c, [(sd * 22, -262), (sd * 72, -330), (sd * 84, -226)], '#f2a03a', 6); PR.PG(c, [(sd * 40, -266), (sd * 66, -304), (sd * 72, -248)], '#f2b8b0', .1); PR.EL(c, sd * 28, -10, 24, 13, '#fff3dc', 5)
    PR.EL(c, 0, -205, 86, 74, '#f2a03a', 6); [line(c, q, -276, q * .7, -246, 7, rgb('#b5651d')) for q in (-18, 0, 18)]
    for sd in (-1, 1): PR.EL(c, sd * 34, -214, 17, 14, '#d9f2a0', 4); PR.EL(c, sd * 34, -214, 5, 12, '#171515', .1); [line(c, sd * 34, -184 + q * 9, sd * 112, -196 + q * 18, 3) for q in range(3)]
    PR.PG(c, [(-9, -190), (9, -190), (0, -179)], '#e0709a', 3); line(c, -14, -168, 0, -176, 4); line(c, 14, -168, 0, -176, 4); c.restore(); c.new_path()
def park_cam(a, b): return [(a, 960, 560, 1.0), (T['k2'][0] - .08, 1260, 720, 1.35), (T['k3'][0] - .08, 800, 640, 1.2), (T['k4'][0] - .08, 1260, 720, 1.35), (T['k5'][0] - .08, 620, 680, 1.4)]
# ------------------------------------------------------------------ the hill: the trained circle network as a landscape
def hill(c, t, tg):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#1d2b54'), rgb('#e8a08a')); a, z = T['l1'][0] - .5, T['l3'][1] + .8; k = clamp((tg - a) / (z - a)); ang = lerp(-.75, .55, smooth(k)); r = 5.4; hh = 1.15 * ease((tg - T['l1'][0]) / 2.6)
    p = M.P3((-math.sin(ang) * r, 3.5, -math.cos(ang) * r), yaw=ang, pitch=-.53, f=1.25); p.surface(lambda x, q: D.hill(x, q), (-1.6, 1.6), (-1.6, 1.6), n=30, height=hh, cols=('#3d86c6', '#5aa9e6', '#f2c46a', '#f2a03a'))
    for j in range(0, 300, 3): x, q = D.X[j]; p.ball(x, D.hill(x, q) * hh + .04, q, .035, '#ffb347' if D.Y[j] else '#2f78c4')
    p.sprite(0, D.hill(0, 0) * hh, 0, lambda c_: LS.model(c_, 0, 0, 1, mood='happy', armL=2.4 if T['l2'][0] < tg < T['l2'][1] + .5 else .3, armR=2.4 if T['l2'][0] < tg < T['l2'][1] + .5 else .3), size=.62, bias=-1.2); u = tg - at('l3', 'flat cut')
    if u > 0: e = 1.75 * ease(u / .8); p.quad([(-e, .5 * hh, -e), (e, .5 * hh, -e), (e, .5 * hh, e), (-e, .5 * hh, e)], '#8fe0a0', 3, a=.45, bias=-.4)
    p.flush(c); screen(c); PR.plate(c, 400, 150, 'high = sure it is orange', tg - at('l1', 'height'), 54, '#ffcf8a'); PR.plate(c, 400, 250, 'low = sure it is blue', tg - at('l3', 'kept the'), 54, '#a9d3f2'); PR.plate(c, 1480, 150, 'one flat cut', tg - at('l3', 'flat cut'), 54, '#8fe0a0'); SH.fin(c, tg, .35)
# ------------------------------------------------------------------ the veteran with the trained eyes
def veteran(c, t, tg):
    cam(c, .75); PR.FB(c, -600, -500, W + 1200, 2000, '#5b4a6b'); r = np.random.default_rng(5); ic = [PR.i_bus, PR.i_truck, PR.i_house, PR.i_boot, PR.i_tv, PR.i_crown, PR.i_torch, PR.i_bag]
    for k in range(40):
        x, y = -150 + (k % 10) * 235, 60 + (k // 10) * 205; s = .9 + .2 * r.uniform(); q = int(r.integers(0, 18)); PR.R(c, x - 82, y - 72, 164, 148, 5, ('#e9d7b4', '#cfe0d4', '#e8c9c0', '#c9d6e8')[k % 4], 5)
        DG.head(c, x, y + 4, .5, D.ORDER[q], blink=False) if q < 10 else (c.save(), c.translate(x, y), c.scale(.52, .52), ic[q - 10](c), c.restore())
    cam(c, 1); c.rectangle(-500, 820, W + 1000, 700); fs(c, rgb('#8a5a3b'), 7); vx, vy, s = 1190, 1020, 1.6; off = tg - at('s3', 'we take'); new = tg - at('s3', 'a new')
    robot(c, vx, vy, s, body='#c9b98f', mood='happy', armL=.3, armR=.3, gaze=(-.8, .2), blink=blinking(tg, 1.1)); hy = vy - 300 * s - 6
    for sd in (-1, 1): c.new_path(); c.arc(vx + sd * 45, hy - 8, 38, 0, 7); c.set_source_rgb(*rgb('#f4d35e')); c.set_line_width(9); c.stroke()
    line(c, vx - 8, hy - 8, vx + 8, hy - 8, 9, rgb('#f4d35e')); [PR.EL(c, vx + sd * 26, hy + 34, 34, 13, '#f2efe6', 4) for sd in (-1, 1)]
    x2 = vx + 900 * max(0, off) ** 2 * 1.2; x2 < 2400 and PR.plate(c, x2, vy - 560 * 1.12 - 60, '1000 kinds of things', tg - T['s1'][0] - .4, 50, '#d9d4c4', rot=.5 * clamp(off)); PR.plate(c, vx, vy - 690, 'our 10 breeds', new, 58, '#8fe0a0'); PR.plate(c, vx, vy - 225, 'MobileNet', tg - T['s1'][0] - .2, 46)
    LS.model(c, 560, 1010, 1.2, mood='happy', lean=.22 * smooth((tg - T['s2'][0]) / .5) * (1 - smooth((tg - T['s3'][0]) / .5)), gaze=(.8, -.2)); SH.fin(c, tg, .5)
def veteran_cam(a, b): return [(a, 960, 560, 1.0), (T['s2'][0] - .08, 760, 600, 1.3), (T['s3'][0] - .08, 1060, 540, 1.1)]
# ------------------------------------------------------------------ the snow: husky and malamute
def snowy(c, t, tg):
    PR.sky(c, '#a9cfe8', '#f2f7fb', None, tg, 3); cam(c, .7); [PR.PG(c, [(x - 420, 760), (x, 760 - h), (x + 420, 760)], '#c3d6e4', 6) or PR.PG(c, [(x - 95, 760 - h * .77), (x, 760 - h), (x + 95, 760 - h * .77), (x + 40, 760 - h * .72), (x - 20, 760 - h * .79)], '#ffffff', 4) for x, h in ((260, 420), (980, 540), (1650, 400))]
    cam(c, 1); c.rectangle(-500, 740, W + 1000, 900); fs(c, rgb('#ffffff'), 6); DG.sit(c, 640, 960, 1.75, 'husky', mouth=.4 * (int(tg) % 2)); DG.sit(c, 1290, 980, 2.05, 'malamute', mouth=.4 * (int(tg + 1) % 2))
    PR.plate(c, 640, 395 - 60, 'HUSKY', tg - T['u1'][0] - .2, 62, '#9ad1d4'); PR.plate(c, 1290, 250 - 20, 'MALAMUTE', tg - T['u1'][0] - .2, 62, '#f4d35e')
    if tg < T['u2'][0]: PR.plate(c, 1680, 330, 'bigger, heavier', tg - at('u1', 'bigger'), 46, '#fffdf4'); PR.plate(c, 1700, 420, 'brown eyes', tg - at('u1', 'brown'), 46, '#fffdf4'); PR.plate(c, 285, 480, 'lighter', tg - at('u1', 'lighter'), 46, '#fffdf4'); PR.plate(c, 285, 570, 'often blue eyes', tg - at('u1', 'blue'), 46, '#fffdf4')
    elif tg > T['u3'][0]: [PR.plate(c, 285 if k % 2 == 0 else 1690, 360 + 100 * (k // 2), s, tg - at('u3', w), 46, '#fffdf4') for k, (s, w) in enumerate((('snow dogs', 'snow'), ('face mask', 'a mask'), ('pointy ears', 'pointy'), ('bushy tail', 'bushy')))]
    snow(c, tg, 70); SH.fin(c, tg, .3)
def snowy_cam(a, b): return [(a, 960, 540, 1.0), (T['u2'][0] - .08, 960, 560, 1.06), (T['u3'][0] - .08, 960, 540, 1.0)]
# ------------------------------------------------------------------ thumbnail
def thumb(path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; vgrad(c, 0, 0, W, H, rgb('#2b6cb0'), rgb('#7fd0f0'))
    for i in range(22): a = i / 22 * 2 * math.pi; poly(c, [(620, 640), (620 + math.cos(a) * 2400, 640 + math.sin(a) * 2400), (620 + math.cos(a + .14) * 2400, 640 + math.sin(a + .14) * 2400)]); fill(c, (1, 1, 1), .13)
    robot(c, 1560, 1330, 2.35, mood='shocked', armL=2.5, armR=2.5); DG.head(c, 400, 680, 2.35, 'husky', blink=False, gaze=(.6, 0)); DG.head(c, 985, 680, 2.2, 'malamute', blink=False, gaze=(-.6, 0))
    PR.bigtext(c, 'SAME DOG?', 700, 205, 230, '#fff275', 1, 20); PR.bigtext(c, 'THE AI FAILED', 690, 1035, 165, '#ffffff', 1, 18)
    s.write_to_png(path + '.tmp.png'); from PIL import Image; Image.open(path + '.tmp.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(path); os.remove(path + '.tmp.png'); print('thumbnail:', path)
