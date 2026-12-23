"""thumb_war.py - the thumbnail: python thumb_war.py"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
from kit import *
import scenes_u, scenes_d1 as D1
from scenes_u import pump_box
class Q:
    tg = 1.0; t = 1.0; lines = []; st = {}; kw = {}
    def m(s, w): return 0
q = Q(); E.TNOW = .2; E.CAM[:] = [W / 2, H / 2, 1, 0, 0]
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); FB(c, 0, 0, W, H, '#c8312c')
for i in range(0, 30, 2): t = i / 30 * TAU; c.new_path(); poly(c, [(620, 640), (620 + 3000 * math.cos(t), 640 + 3000 * math.sin(t)), (620 + 3000 * math.cos(t + .2), 640 + 3000 * math.sin(t + .2))]); fill(c, rgb('#e8622a'), .7)
glow(c, 620, 640, 900, rgb('#ffd27a'), .5)
D1.tank(c, q, 600, 1260, 1.75, smile=.85, lid=.45, gaze=(.5, -.1), crown=1, plaster=0, hands='lift', brow=.4)
with at(c, 1700, 560, 1.5, 2.6): R(c, -60, -40, 260, 80, 16, '#30343c', 6); R(c, 180, -26, 120, 52, 10, '#9aa3ad', 5)
for k in range(6):
    with at(c, 1440 + (k % 2) * 70, 760 + k * 62, 1.05, (k - 2) * .3): D1.bill(c, '$')
pump_box(c, 1150, 1070, .5, '1,275')
bigtext(c, 'WAR PAYDAY?', 1260, 230, 190, '#ffd84d', out=20)
s.flush(); os.makedirs('output', exist_ok=True)
import numpy as np, cv2
cv2.imwrite('output/How a War in Iran Made a Nigerian Refinery Rich - thumbnail.png', cv2.resize(np.array(M._arr(s))[:, :, :3], (1280, 720), interpolation=cv2.INTER_AREA)); print('thumbnail saved')
