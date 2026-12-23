"""place.py - the places outside class: the office, the night with the photocopier, the exam table, the kitchen. And the thumbnail."""
import os, engine as E
from engine import *
from toolkit import *
import motion as M, props as PR, data as D
from pages import head, envelope
TALL = H > W; LOOK = None
def desk(c, x, y, k=0, empty=False, packing=False):
    if not empty: head(c, x, y - 235, 50, k, .5 if not packing else -.1)
    PR.R(c, x - 120, y - 120, 240, 26, 6, '#c98d4e', 5); PR.R(c, x - 105, y - 96, 24, 96, 3, '#a5713f', 5); PR.R(c, x + 81, y - 96, 24, 96, 3, '#a5713f', 5)
    if packing: PR.R(c, x - 62, y - 196, 124, 78, 5, '#d9a35c', 5); PR.LN(c, x, y - 196, x, y - 118, lw=5, col='#b5803c'); c.save(); c.translate(x + 30, y - 205); c.scale(.5, .5); PR.i_photo(c); c.restore()
    elif not empty: PR.R(c, x + 20, y - 190, 84, 62, 6, '#39414f', 5)
def cake(c, x, y): PR.R(c, x - 62, y - 52, 124, 52, 10, '#ff9fb5', 5); PR.R(c, x - 62, y - 66, 124, 24, 10, '#fff6ea', 5); PR.LN(c, x, y - 66, x, y - 98, lw=6, col='#3b82c4'); PR.C(c, x, y - 106 + 2 * math.sin(E.TNOW * 9), 8, '#ffb03a', 3)
def world(c, tg, ev='', u=9.0):
    if ev == 'night': return night(c, tg, u)
    if ev == 'kitchen': return kitchen(c, tg, u)
    if ev == 'exam': return exam(c, tg, u)
    PR.room(c, '#cfe3e6', '#a9835f', stripe='#bcd4d8'); PR.window(c, 120, 170, 330, 270, seed=2); PR.window(c, 1480, 170, 330, 270, seed=5); PR.R(c, 780, 222, 360, 96, 12, '#2e5d8c', 6); text(c, 'HR OFFICE', 960, 291, 68, (1, 1, 1)); PR.plant(c, 90, 830, 1.1)
    gone = ev == 'end'; desk(c, 330, 860, 0, packing=not gone); desk(c, 1330 if False else 1610, 860, 2)
    if not gone: cake(c, 1660, 742)
    if gone: [PR.pop(c, u - .3 * k, 230 + k * 150, 520 + 14 * math.sin(tg * 3 + k), PR.i_chat, .6) for k in range(2)]
def over(c, tg, ev, u):
    if ev in ('', 'end'): PR.R(c, 862, 850, 76, 46, 6, '#ffffff', 4); text(c, 'HR', 900, 886, 40, rgb('#c8463c'))                        # his badge
    if ev == 'stamp': PR.R(c, 862, 850, 76, 46, 6, '#ffffff', 4); text(c, 'HR', 900, 886, 40, rgb('#c8463c')); PR.plate(c, 1330, 560, 'STAYS', u - .3, 110, '#ff8a7a', rot=-.12)
def night(c, tg, u):
    PR.room(c, '#3a4568', '#4d4152', stripe='#434f76'); PR.window(c, 160, 170, 380, 290, night=True, seed=3); x, y = 1450, 860; PR.R(c, x - 190, y - 330, 380, 330, 16, '#dfe4ea', 7); PR.R(c, x - 210, y - 372, 420, 52, 12, '#b9c2cc', 6); PR.R(c, x - 150, y - 250, 300, 60, 8, '#39414f', 5); k = (tg * .8) % 1
    glow(c, x, y - 380, 260, rgb('#bfffd0'), .35 + .25 * math.sin(tg * 5)); PR.R(c, x + 170, y - 215 + 6 * math.sin(tg * 9), 130, 14, 3, '#ffffff', 4)
    n = min(16, int(max(0, u) * 2.2))
    for j in range(n): r = np.random.default_rng(j); px, py = 180 + r.uniform(0, 1) * 1560, 890 + r.uniform(0, 1) * 130; c.save(); c.translate(px, py); c.rotate(r.uniform(-.5, .5)); PR.R(c, -38, -48, 76, 96, 4, '#fffdf4', 3); head(c, 0, -10, 20, 1); c.restore()
    PR.pop(c, u - .5 + k * 0, x + 235, y - 270, lambda q: (PR.R(q, -44, -56, 88, 112, 4, '#fffdf4', 4), head(q, 0, -12, 24, 1)), 1.0, .1)
def exam(c, tg, u):
    PR.room(c, '#e9d7b4', '#9b6b48'); PR.window(c, 160, 170, 360, 280, seed=4); PR.R(c, 1180, 820, 560, 34, 6, '#c98d4e', 6); [PR.R(c, x, 854, 30, 160, 3, '#a5713f', 5) for x in (1220, 1670)]; glow(c, 1460, 690, 330, rgb('#fff2b0'), .5 + .15 * math.sin(tg * 3)); envelope(c, 1460, 740 + 4 * math.sin(tg * 2), 1.15, 1)
def kitchen(c, tg, u):
    PR.room(c, '#f4d9c0', '#b98a5e', stripe='#ecc9a8'); PR.window(c, 160, 170, 330, 260, seed=6); PR.R(c, 1080, 330, 740, 22, 5, '#a5713f', 5)
    for k, (q, col) in enumerate((('OVERTIME', '#ff9f5a'), ('JOB', '#8fd0ff'), ('INCOME', '#8fe0a0'), ('AGE', '#f4d35e'))): x = 1165 + k * 186; PR.R(c, x - 66, 205, 132, 124, 14, col, 5); PR.R(c, x - 52, 184, 104, 26, 6, '#8d99a6', 4); z = min(38, 118 / max(1, text_width(c, q, 100)) * 100); text(c, q, x, 282, z, INK)
    PR.R(c, 1130, 850, 640, 200, 10, '#e4e8ec', 6); x, y = 1440, 850; PR.R(c, x - 170, y - 210, 340, 205, 24, '#5d7f8c', 7); PR.EL(c, x, y - 208, 170, 34, '#e8803a', 6); [PR.C(c, x - 90 + k * 60, y - 210 + 7 * math.sin(tg * 5 + k * 2), 11, '#ffb36a', 3) for k in range(4)]; PR.LN(c, x - 205, y - 140, x - 170, y - 140, lw=16); PR.LN(c, x + 170, y - 140, x + 205, y - 140, lw=16)
    for k in range(3): [(c.line_to if j else c.move_to)(x - 70 + k * 70 + 14 * math.sin(j * .6 + tg * 3 + k), y - 260 - j * 11) for j in range(12)]; c.set_source_rgba(1, 1, 1, .6); c.set_line_width(9); c.stroke()
def thumb(path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); E.TNOW = 1.3; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]; vgrad(c, 0, 0, W, H, rgb('#1f6f8b'), rgb('#57c4a8'))
    for i in range(24): a = i / 24 * 2 * math.pi; poly(c, [(960, 620), (960 + math.cos(a) * 2400, 620 + math.sin(a) * 2400), (960 + math.cos(a + .13) * 2400, 620 + math.sin(a + .13) * 2400)]); fill(c, (1, 1, 1), .13)
    desk(c, 1560, 1050, 0, empty=True); PR.plate(c, 1560, 800, 'HE STAYS!', 9, 92, '#ff8a7a', rot=-.08); robot(c, 960, 1240, 2.0, mood='happy', armL=2.3, armR=-1.4)
    person(c, 370, 1240, 2.0, skin='#6b4430', shirt='#2e7d5b', pants='#2b2b33', hair='#1b120d', style='short', beard='stubble', mood='worried', armR=1.0)
    PR.bigtext(c, '%d%% RIGHT' % D.ACC_LAZY, 960, 215, 230, '#fff275', 1, 20); PR.bigtext(c, 'CAUGHT: 0', 960, 410, 170, '#ffffff', 1, 18)
    s.write_to_png(path + '.tmp.png'); from PIL import Image; Image.open(path + '.tmp.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(path); os.remove(path + '.tmp.png'); print('thumbnail:', path)
