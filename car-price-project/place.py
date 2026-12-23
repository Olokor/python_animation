"""place.py - the used car lot (the story scenes) and the thumbnail"""
import os, engine as E
from engine import *
from toolkit import *
import motion as M, props as PR
from pages import car, MONEY
TALL = H > W; LINES = ['#e8503a', '#f4d35e', '#3b82c4', '#57b36a']
def world(c, tg, ev='', u=9.0):
    PR.sky(c, '#7fc4ee', '#e4f5f2', None if TALL else (1700, 130), tg, 3); cam(c, .75)
    for k in range(9): hh = 200 + (k * 83) % 170; x = -260 + k * 265; c.new_path(); c.rectangle(x, 720 - hh, 215, hh + 20); fs(c, rgb(('#e8b48a', '#c9d7b0', '#e6cf98')[k % 3]), 5); city_windows(c, x, 720 - hh, 215, hh, k, '#eef5f8', .8)
    cam(c, 1); c.rectangle(-600, 730, W + 1400, 1400); fs(c, rgb('#b9bfc6'), 6); [PR.LN(c, -200 + k * 330, 742, -300 + k * 330, 1500, lw=7, col='#ffffff', a=.6) for k in range(8)]
    PR.R(c, 690, 330, 470, 400, 10, '#fff4dc', 7); ys = 130 if TALL else 0; PR.R(c, 660, 290 + ys, 530, 92, 12, '#7a3b8f', 7); text(c, 'HONEST CARS', 925, 356 + ys, 72, (1, 1, 1)); PR.R(c, 850, 480, 150, 250, 6, '#8a5a3b', 6); PR.window(c, 1025, 480, 110, 120, seed=3); PR.window(c, 715, 480, 110, 120, seed=5)
    for k in range(19): x = -80 + k * 112; y = 190 + 20 * math.sin(k * 1.05); PR.PG(c, [(x, y), (x + 62, y + 5), (x + 31, y + 60 + 5 * math.sin(tg * 5 + k))], LINES[k % 4], 4)
    xr, xb, yc, sc = (730, 1085, 985, .66) if TALL else (300, 1625, 900, 1.12); two = ev in ('', 'deal', 'judge')
    if two: car(c, xr, yc, sc, '#e0503c', MONEY + '16,995'); car(c, xb, yc, sc, '#3b82c4', MONEY + '10,295')
    if ev == 'one': car(c, xb, yc, sc, '#3b82c4', MONEY + '?')
    if ev == 'fly': y = yc - (190 if not TALL else 420) - 45 * math.sin(tg * 1.7) if u > .5 else yc; x = xb - (40 if not TALL else 0) + 40 * math.sin(tg); [PR.PG(c, [(x - 90 + s * 180, y - 40), (x - 170 + s * 340, y - 130 - 30 * math.sin(tg * 14)), (x - 30 + s * 60, y - 80)], '#ffffff', 5) for s in (0, 1)]; car(c, x, y, sc, '#9b7fe0', '2060', roll=tg * 4); [PR.C(c, x - 170 - k * 34, y - 30 + 8 * math.sin(tg * 9 + k), 15 - 3 * k, '#ffd27a', 3) for k in range(4)]
    if ev == 'pay': car(c, xb, yc, sc, '#a5713f', '-' + MONEY + '1,000'); [PR.C(c, *p, '#8a5a3b', 3) for p in ((xb - 60, yc - 60, 14), (xb + 50, yc - 70, 18), (xb + 120, yc - 50, 11))]; [PR.pop(c, 9, xb - (260 if not TALL else 60) + k * 60, 660 + 40 * math.sin(tg * 3 + k) if not TALL else 740 + 30 * math.sin(tg * 3 + k), PR.i_cash, .4) for k in range(3)]
    if ev == 'lazy': car(c, xr, yc, sc, '#a5713f', MONEY + '12,000' if u > 1 else None); car(c, xb, yc, sc, '#f2c12e', MONEY + '12,000' if tg and u > 4.5 else None)
    if ev == 'types': car(c, xr, yc, sc * .8, '#8fd0a0', 'family'); car(c, xb, yc + 6, sc * 1.06, '#f2c12e', 'sports', low=True); [PR.LN(c, xb - 240 - 20 * k, yc - 40 - k * 26, xb - 330 - 20 * k + 12 * math.sin(tg * 20), yc - 40 - k * 26, lw=6, col='#ffffff') for k in range(3)]
    if ev == 'notes':
        car(c, xr, yc, sc, '#e0503c'); car(c, xb, yc, sc, '#3b82c4')
        for k in range(26 if not TALL else 18): a = k * 2.4; PR.R(c, 900 + (230 + 7 * k) * math.cos(a) - 24, 600 + (90 + 3 * k) * math.sin(a) * .9 - 30 + 8 * math.sin(tg * 3 + k), 48, 60, 4, '#fffdf4', 3)
        PR.plate(c, 900, 455 if not TALL else 520, '200 cars', u - .4, 70, '#f4d35e')
    if ev == 'judge': PR.R(c, 1010, 900, 150, 130, 6, '#a5713f', 6); PR.R(c, 1018, 802, 134, 88, 8, '#39414f', 5); PR.R(c, 1028, 812, 114, 66, 4, '#7df9ff', 2); text(c, 'JUDGE', 1085, 856, 34, INK); PR.R(c, 1002, 888, 166, 14, 5, '#8d99a6', 4)
    if ev == 'smell': car(c, xb, yc, sc, '#3b82c4', MONEY + '10,295'); [([(c.line_to if j else c.move_to)(xb - 70 + k * 70 + 14 * math.sin(j * .6 + tg * 4 + k), yc - 190 - j * 11) for j in range(15)], c.set_source_rgba(*rgb('#7fae3c'), .85), c.set_line_width(9), c.stroke()) for k in range(3)]
def thumb(path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); E.TNOW = 1.3; vgrad(c, 0, 0, W, H, rgb('#ffcf5a'), rgb('#ff8a3c'))
    for i in range(24): a = i / 24 * 2 * math.pi; poly(c, [(960, 620), (960 + math.cos(a) * 2400, 620 + math.sin(a) * 2400), (960 + math.cos(a + .13) * 2400, 620 + math.sin(a + .13) * 2400)]); fill(c, (1, 1, 1), .18)
    E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; car(c, 430, 850, 1.75, '#e0503c'); car(c, 1490, 850, 1.75, '#3b82c4'); robot(c, 960, 1330, 2.0, mood='shocked', armL=2.4, armR=2.4)
    PR.bigtext(c, 'SAME CAR?!', 960, 215, 250, '#ffffff', 1, 20); PR.bigtext(c, MONEY + '16,995', 430, 1010, 165, '#ff5a4a', 1, 16); PR.bigtext(c, MONEY + '10,295', 1490, 1010, 165, '#4fb0ff', 1, 16)
    s.write_to_png(path + '.tmp.png'); from PIL import Image; Image.open(path + '.tmp.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(path); os.remove(path + '.tmp.png'); print('thumbnail:', path)
def cover(c, n):
    k = {1: ('#e0503c', MONEY + '16,995'), 2: ('#a5713f', '-' + MONEY + '1,000'), 3: ('#57b36a', '+' + MONEY + '11'), 4: ('#8d99a6', MONEY + '???'), 5: ('#9b7fe0', '2060'), 6: ('#3b82c4', MONEY + '10,295')}[n]; car(c, 540, 1010, 2.2, k[0]); PR.plate(c, 540, 880, k[1], 9, 150, '#fffdf4', rot=-.05)
