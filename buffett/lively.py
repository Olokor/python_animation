"""
lively.py - bright sets and one-shot action scenes for MindScope cartoon documentaries.
Every scene is f(c, k, tg, **kw): k = 0..1 progress through the spoken line, tg = global time.
Scenes draw their own background, characters and props; the camera is applied by the caller via cam().
Rule: each sentence gets its own scene with something MOVING that acts out the words.
"""
import math
import numpy as np
import engine as E
from engine import *

GREEN = rgb('#76b900')
CASH = rgb('#7fc46a')
GOLD = rgb('#e3b341')
RED = rgb('#d62f2f')
SKINS = ['#f2d2b6', '#e8c09a', '#c98e62', '#8d5a3b', '#f0cfb0', '#d9a77f', '#6b4430']
SHIRTS = ['#4f7cac', '#c8312c', '#2e7d5b', '#e1a33a', '#6b5b95', '#8a3b4c', '#3a7ac8', '#9a6b3f']
HAIRS = ['#2a1d16', '#6b3a1e', '#c8a060', '#1b120d', '#8a8a8a', '#3a2a1a']

JENSEN = dict(skin='#e6c29c', shirt='#151515', jacket='#26262b', hair='#8f8f8f', style='short', pants='#1b1b1e')
KRESS = dict(skin='#f2d2b6', shirt='#ece6da', jacket='#34436a', hair='#e0b866', style='bob', pants='#2b2f3a')
JONES = dict(skin='#f0cfb0', shirt='#f2f2f2', jacket='#2b2f3a', tie='#7a1f2b', hair='#e8e8e8', style='bald')
HAAS = dict(skin='#e8c6a2', shirt='#dfe6ee', jacket='#3a3f4a', hair='#7a6a5a', style='bald', glasses=True)
SUIT = dict(shirt='#f2f2f2', jacket='#2b2f3a', tie='#2f5e8a')


def gen(i, **kw):
    d = dict(skin=SKINS[i % len(SKINS)], shirt=SHIRTS[(i * 3) % len(SHIRTS)], hair=HAIRS[(i * 5) % len(HAIRS)],
             style=('short', 'bob', 'curly', 'bald', 'long', 'bun')[i % 6])
    d.update(kw); return d


def P(c, look, x, y, s=1.0, seed=0.0, **kw):
    d = dict(look); d.update(kw); d.setdefault('blink', blinking(E.TNOW, seed))
    person(c, x, y, s, **d)


# ------------------------------------------------------------------ backgrounds (bright, busy)
def bg(c, top, bot, floor, fy=800):
    cam(c, 0.7); vgrad(c, -500, -400, W + 1000, H + 800, rgb(top), rgb(bot)); cam(c, 1.0)
    c.rectangle(-500, fy, W + 1000, 900); fill(c, rgb(floor))
    line(c, -500, fy, W + 500, fy, 5, INK, 0.6)


def window(c, x, y, w, h, night=False, city=True):
    rr(c, x - 12, y - 12, w + 24, h + 24, 8); fs(c, rgb('#ffffff') if not night else rgb('#3a3346'), 5)
    vgrad(c, x, y, w, h, rgb('#7ec0ee') if not night else rgb('#0f1a33'), rgb('#d9f0ff') if not night else rgb('#2a3a6a'))
    if city:
        r = np.random.default_rng(int(x))
        for i in range(int(w / 50)):
            hh = r.uniform(0.3, 0.8) * h; c.rectangle(x + i * 50 + 4, y + h - hh, 42, hh); fill(c, rgb('#9fb3c8') if not night else rgb('#1d2840'))
            if night: city_windows(c, x + i * 50 + 4, y + h - hh, 42, hh, seed=i)
    line(c, x + w / 2, y, x + w / 2, y + h, 6, rgb('#ffffff') if not night else rgb('#3a3346'))
    if night: c.arc(x + w * 0.8, y + h * 0.2, 18, 0, 2 * math.pi); fill(c, (1, 1, 0.85))


def plant(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-30, 0), (30, 0), (22, -60), (-22, -60)]); fs(c, rgb('#c2612e'), 4)
    for a in (-0.9, -0.4, 0.1, 0.6, 1.0):
        c.save(); c.translate(0, -60); c.rotate(a); c.scale(0.35, 1); c.arc(0, -60, 40, 0, 2 * math.pi); c.restore(); fs(c, rgb('#3d8a3a'), 3)
    c.restore()


def cabinet(c, x, y):
    rr(c, x, y - 220, 120, 220, 6); fs(c, rgb('#8a95a3'), 5)
    for j in range(3): rr(c, x + 12, y - 205 + j * 70, 96, 56, 4); fs(c, rgb('#a8b3c1'), 3); line(c, x + 45, y - 178 + j * 70, x + 75, y - 178 + j * 70, 5)


def poster(c, x, y, w, h, s, col='#f4d35e'):
    rr(c, x, y, w, h, 6); fs(c, rgb(col), 4); text(c, s, x + w / 2, y + h / 2 + 14, min(40, h * 0.5), INK, maxw=w - 16)


def office(c, wall='#f3e6cc', floor='#c9a27a', night=False, fy=800, clock_h=9.2):
    bg(c, wall, wall, floor, fy)
    cam(c, 0.85)
    window(c, 1220, 120, 520, 360, night)
    wall_clock(c, 260, 200, 60, clock_h)
    poster(c, 420, 150, 180, 120, 'Q3', '#9fd3c7')
    cam(c, 1.0)
    cabinet(c, 1780, fy)
    plant(c, 140, fy, 1.2)


def sunset(c, fy=900):
    cam(c, 0.6)
    vgrad(c, -500, -400, W + 1000, H + 800, rgb('#4a3a8a'), rgb('#f6a96a'))
    glow(c, 1450, 700, 420, rgb('#ffe9a8'), 0.7); c.arc(1450, 760, 120, 0, 2 * math.pi); fill(c, rgb('#ffd27a'))
    r = np.random.default_rng(3)
    for i in range(30):
        x = -300 + i * 90; h = r.uniform(140, 420); c.rectangle(x, 900 - h, 80, h); fill(c, rgb('#3a3060'))
        city_windows(c, x, 900 - h, 80, h, seed=i)
    cam(c, 1.0)
    c.rectangle(-500, fy, W + 1000, 600); fill(c, rgb('#2a2448'))


def ceo_chair(c, x, y, s=1.0, a=1.0, plate='CEO', rot=0.0, glowk=0.0, crack=0.0):
    if a <= 0: return
    if glowk > 0: glow(c, x, y - 200 * s, 320 * s, rgb('#ffe9a8'), 0.5 * glowk)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for dx in (-60, -25, 25, 60): line(c, 0, -60, dx, -8, 8, INK, a); c.arc(dx, -8, 9, 0, 2 * math.pi); fs(c, rgb('#3a3a3a'), 3, a)
    rr(c, -10, -120, 20, 64, 4); fs(c, rgb('#5a5a5a'), 3, a)
    rr(c, -95, -175, 190, 60, 22); fs(c, rgb('#2b2b30'), 6, a)
    rr(c, -80, -420, 160, 260, 50); fs(c, rgb('#2b2b30'), 6, a)
    for j in range(3): line(c, -55, -380 + j * 60, 55, -380 + j * 60, 3, rgb('#46464d'), a)
    rr(c, -105, -260, 26, 90, 10); fs(c, rgb('#2b2b30'), 5, a); rr(c, 79, -260, 26, 90, 10); fs(c, rgb('#2b2b30'), 5, a)
    if plate:
        rr(c, -60, -150, 120, 40, 6); fs(c, GOLD, 3, a); text(c, plate, 0, -120, 30, INK, a=a, maxw=110)
    if crack > 0:
        c.move_to(-40, -400); c.line_to(-10, -330); c.line_to(-40, -260); c.line_to(0, -190)
        c.set_source_rgba(1, 1, 1, crack); c.set_line_width(5); c.stroke()
    c.restore()


def money_stack(c, x, y, w=90, n=6, a=1.0):
    for j in range(n):
        rr(c, x - w / 2, y - 22 * (j + 1), w, 20, 4); fs(c, CASH, 3, a)
        c.rectangle(x - 10, y - 22 * (j + 1), 20, 20); fill(c, rgb('#4a8a3a'), a)


def pallet(c, x, y, a=1.0):
    c.rectangle(x - 110, y - 20, 220, 20); fs(c, rgb('#9a6b3f'), 4, a)
    for i in range(3):
        for j in range(4): money_stack(c, x - 70 + i * 70, y - 20 - j * 0, 64, 5, a) if j == 0 else None


def poof(c, x, y, k, r=120):
    if not 0 < k < 1: return
    for j in range(10):
        a = j / 10 * 2 * math.pi; rr_ = r * ease(k)
        c.arc(x + math.cos(a) * rr_, y + math.sin(a) * rr_ * 0.7, 40 * (1 - k) + 6, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.8 * (1 - k))


def arrow(c, x0, y0, x1, y1, col=INK, lw=8, a=1.0):
    line(c, x0, y0, x1, y1, lw, col, a); ang = math.atan2(y1 - y0, x1 - x0)
    poly(c, [(x1, y1), (x1 - 30 * math.cos(ang - 0.4), y1 - 30 * math.sin(ang - 0.4)), (x1 - 30 * math.cos(ang + 0.4), y1 - 30 * math.sin(ang + 0.4))]); fill(c, col, a)


def big(c, s, x, y, size=90, col=INK, a=1.0, rot=0.0, maxw=None):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); text(c, s, 0, 0, size, col, a=a, maxw=maxw); c.restore()


def tag(c, x, y, s, k, col='#f4d35e', size=70, rot=-0.06):
    label_tag(c, x, y, s, back(k), rot=rot, col=col, size=size)


# ------------------------------------------------------------------ SCENES
def calendar_scene(c, k, tg, month='NOV', day='12', year='2026', flips=0, wall='#f1e2c4', label=None):
    bg(c, wall, wall, '#c9a27a', 860)
    cam(c, 0.85); window(c, 1320, 140, 420, 300)
    plant(c, 1600, 860, 1.3)
    cam(c, 1.0)
    x, y = 760, 520
    calendar(c, x, y, month, day, 2.3)
    for j in range(flips):
        kk = clamp(k * flips * 1.3 - j)
        if 0 < kk < 1:
            c.save(); c.translate(x + 300 * kk + j * 20, y - 200 + 500 * kk * kk); c.rotate(kk * 2.5)
            rr(c, -150, -100, 300, 200, 8); fs(c, (0.98, 0.97, 0.94), 4, 1 - kk); c.restore()
    if year: big(c, year, x, 900, 80, INK, 1.0)
    if label: tag(c, 1300, 620, label, (k - 0.3) / 0.25, size=60)


def filing(c, k, tg, stage=0):
    office(c, '#f6e7c8', '#b8865a', clock_h=6.5)
    cam(c, 1.0)
    c.rectangle(260, 640, 1400, 50); fs(c, rgb('#7a5236'), 6)
    rr(c, 300, 690, 40, 190, 4); fs(c, rgb('#5a3d2b'), 4); rr(c, 1580, 690, 40, 190, 4); fs(c, rgb('#5a3d2b'), 4)
    rr(c, 1260, 420, 280, 220, 10); fs(c, rgb('#2a2d34'), 6); c.rectangle(1276, 436, 248, 160); fill(c, rgb('#cfe8ff'))
    big(c, 'SEC.GOV', 1400, 530, 44, rgb('#2f5e8a'))
    kk = ease(k * 1.6)
    if stage == 0:
        ex = lerp(-300, 760, kk)
        rr(c, ex - 180, 470, 360, 220, 10); fs(c, rgb('#e8d6b0'), 6)
        poly(c, [(ex - 180, 470), (ex, 590), (ex + 180, 470)]); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        big(c, 'FILING', ex, 660, 44)
    else:
        document(c, 760, 400 + 200 * (1 - kk), 520, 420, 'FORM 8-K', ['CEO resigns', 'CFO: interim CEO', 'first board chair'][:stage + 0],
                 highlight=0, hk=clamp(k * 2 - 0.4))
        if stage >= 3: stamp(c, 760, 420, 'ONE PAGE', (k - 0.3) / 0.25, size=80, rot=-0.1)
    steam(c, tg, 520, 600); rr(c, 480, 600, 80, 50, 8); fs(c, rgb('#ffffff'), 4)


def stack_scene(c, k, tg, y0=1993, y1=2026, gone=False):
    sunset(c, 900)
    cam(c, 1.0)
    yr = int(lerp(y0, y1, clamp(k * 1.4)))
    n = int(3 + 22 * (yr - y0) / max(1, (y1 - y0)))
    for j in range(n):
        rr(c, 860, 900 - (j + 1) * 26, 200, 24, 4); fs(c, GREEN, 3)
        for q in range(5): c.rectangle(872 + q * 38, 904 - (j + 1) * 26, 14, 6); fill(c, GOLD)
    top = 900 - n * 26
    if not gone or k < 0.55:
        P(c, JENSEN, 960, top, 0.75, armL=2.4, armR=-2.4 if k > 0.3 else -0.2, mood='happy')
    else:
        poof(c, 960, top - 120, (k - 0.55) / 0.4)
        ceo_chair(c, 960, top, 0.6, glowk=0.6)
    rr(c, 120, 120, 260, 110, 14); fs(c, rgb('#1d1b3a'), 5); big(c, str(yr), 250, 205, 80, (1, 1, 1))
    if k > 0.7: tag(c, 1400, 300, '33 YEARS', (k - 0.7) / 0.2, size=56)


def boardroom(c, k, tg, mode='empty', label=None):
    bg(c, '#e9dcc3', '#e9dcc3', '#8a5a3a', 760)
    cam(c, 0.85)
    for i in range(3): window(c, 200 + i * 560, 110, 420, 300)
    for i in range(4): rr(c, 160 + i * 460, 440, 120, 150, 6); fs(c, rgb('#c9b38a'), 4); c.arc(220 + i * 460, 500, 30, 0, 2 * math.pi); fs(c, rgb(SKINS[i]), 3)
    cam(c, 1.0)
    # members behind the table
    nm = 6
    for i in range(nm):
        x = 280 + i * 280
        if abs(x - 960) < 150: continue
        kw = dict(mood='neutral')
        if mode == 'hands': kw['armL'] = 2.6 * clamp(k * 3 - i * 0.2)
        if mode == 'shrug': kw.update(armL=1.4, armR=-1.4, mood='worried')
        if mode == 'stare': kw['mood'] = 'shocked'
        P(c, gen(i, **SUIT), x, 880, 0.85, seed=i * 0.7, **kw)
    # the chair (motif)
    if mode in ('empty', 'stare', 'gavel', 'shrug', 'spotlight', 'hands', 'stamp'):
        ceo_chair(c, 960, 860, 1.0, glowk=0.8 if mode in ('spotlight', 'empty') else 0.3)
    elif mode == 'rollin':
        x = lerp(2200, 960, ease(k * 1.3)); ceo_chair(c, x, 860, 1.0, rot=0.05 * math.sin(tg * 20) * (1 - ease(k * 1.3)), glowk=ease(k * 1.3))
    elif mode == 'rollout':
        x = lerp(960, -400, ease_in(k * 1.2)); ceo_chair(c, x, 860, 1.0, rot=-0.05 * math.sin(tg * 20))
    elif mode == 'filled':
        ceo_chair(c, 1120, 860, 0.9); P(c, JENSEN, 960, 900, 1.0, seed=0.3, mood='neutral')
    elif mode == 'two_chairs':
        ceo_chair(c, 860, 860, 0.9, plate='CEO'); P(c, JENSEN, 860, 900, 0.9); ceo_chair(c, 1180, 860, 0.9, plate='CHAIR')
        P(c, JONES, 1180, 900, 0.9, seed=1.2, flip=True)
    elif mode == 'chairsign':
        ceo_chair(c, 960, 860, 1.0, plate='CHAIR', a=clamp(k * 3))
        P(c, JONES, lerp(2100, 1180, ease(k * 1.5)), 1000, 1.0, walk=1 if k < 0.6 else 0, flip=True, seed=1.6)
    elif mode == 'kress':
        ceo_chair(c, 1200, 860, 0.95)
        P(c, KRESS, lerp(-200, 960, ease(k * 1.4)), 1000, 1.05, walk=1 if k < 0.65 else 0, seed=0.9)
    elif mode == 'table_chair':
        ceo_chair(c, 960, lerp(860, 690, ease(k * 1.5)), 0.9, glowk=0.4)
        for i, x in enumerate((640, 1280)): P(c, gen(i + 2, **SUIT), x, 1000, 1.0, armR=1.8 if i == 0 else 0, armL=1.8 if i else 0, flip=bool(i))
    elif mode == 'telescope':
        ceo_chair(c, 700, 860, 0.9)
        P(c, gen(3, **SUIT), 1260, 1000, 1.0, armR=1.6)
        c.save(); c.translate(1330, 740); c.rotate(-0.5); rr(c, 0, -18, 220, 36, 10); fs(c, GOLD, 4); c.restore()
    # table front
    poly(c, [(200, 760), (1720, 760), (1820, 880), (100, 880)]); fs(c, rgb('#6b4128'), 6)
    if mode == 'gavel':
        a = -1.2 + 1.2 * ease(clamp(k * 3 - 0.3))
        c.save(); c.translate(1300, 740); c.rotate(a); rr(c, -10, -160, 20, 160, 6); fs(c, rgb('#8a5a3a'), 4); rr(c, -50, -200, 100, 50, 10); fs(c, rgb('#5a3d2b'), 4); c.restore()
    if mode == 'stamp': stamp(c, 960, 380, 'RESIGNED', (k - 0.35) / 0.25, size=110, rot=-0.08)
    if mode == 'shrug': big(c, '?', 960, 330, 200, rgb('#c8312c'), clamp(k * 3))
    if mode == 'two_chairs':
        for j, s in enumerate(('investigations: open', 'successor: none named')):
            a = clamp(k * 3 - j); rr(c, 1340, 200 + j * 110, 440, 80, 12); fs(c, rgb('#f4d35e'), 4, a); text(c, s, 1560, 254 + j * 110, 40, INK, a=a, maxw=420)
    if label: tag(c, 960, 260, label, (k - 0.2) / 0.25, size=64)


def kress_desks(c, k, tg, both=True):
    office(c, '#e7efe6', '#9a7a5a')
    cam(c, 1.0)
    for i, (x, pl) in enumerate(((620, 'CFO'), (1300, 'CEO'))):
        rr(c, x - 220, 700, 440, 70, 8); fs(c, rgb('#8a5a3a'), 5)
        rr(c, x - 80, 650, 160, 50, 6); fs(c, GOLD, 4); big(c, pl, x, 690, 40)
        if not both and pl == 'CEO': stamp(c, x, 560, 'BACK TO CFO', (k - 0.2) / 0.25, size=60, rot=-0.08)
    x = 620 + 680 * (0.5 + 0.5 * math.sin(tg * 3.2)) if both else 620
    P(c, KRESS, x, 1000, 1.05, walk=1 if both else 0, seed=0.9, armR=1.2)
    if both: tag(c, 960, 300, 'CFO + CEO', (k - 0.2) / 0.25, size=70)


def cash_vanish(c, k, tg, label='-$855B', sub=None):
    bg(c, '#d7e3ec', '#d7e3ec', '#9aa3ad', 820)
    cam(c, 0.85)
    for i in range(4): rr(c, 150 + i * 440, 140, 360, 440, 8); fs(c, rgb('#c3cdd6'), 4)
    cam(c, 1.0)
    for i in range(3):
        for j in range(2):
            a = 1 - clamp((k - 0.35 - 0.06 * (i + j)) / 0.15)
            x, y = 560 + i * 380, 820 - j * 150
            pallet(c, x, y, a)
            poof(c, x, y - 60, (k - 0.35 - 0.06 * (i + j)) / 0.5)
    tag(c, 960, 300, label, (k - 0.5) / 0.25, col='#ff8a7a', size=110)
    if sub: big(c, sub, 960, 440, 50, INK, clamp(k * 2 - 1.2))


def door_return(c, k, tg):
    bg(c, '#efe3c9', '#efe3c9', '#8a5a3a', 860)
    cam(c, 1.0)
    rr(c, 760, 260, 400, 600, 8); fs(c, rgb('#5a3d2b'), 6)
    op = ease(clamp(k * 2))
    c.save(); c.translate(760, 260); c.scale(1 - 0.8 * op, 1); rr(c, 0, 0, 400, 600, 8); fs(c, rgb('#9a6b3f'), 6); c.restore()
    glow(c, 960, 560, 400, (1, 0.95, 0.8), 0.8 * op)
    x = lerp(960, 960, 1); ceo_chair(c, 960, lerp(700, 860, ease(clamp(k * 2 - 0.6))), lerp(0.4, 1.0, ease(clamp(k * 2 - 0.6))), a=op)
    stamp(c, 1450, 360, 'DAY 11', (k - 0.55) / 0.25, size=100, col='#2e9d4b', rot=-0.1)


def trading(c, k, tg, spkA='TRADER_A', spkB='TRADER_B', talk=None, mood=None, green=False, tick_text=None):
    bg(c, '#dfe8ef', '#dfe8ef', '#a3acb5', 780)
    cam(c, 0.85)
    for i in range(4):
        rr(c, 120 + i * 440, 120, 380, 240, 10); fs(c, rgb('#2a2d34'), 6); c.rectangle(134 + i * 440, 134, 352, 212); fill(c, rgb('#0f1520'))
        pts = [(math.sin(j * 0.6 + i) * 18 + (j * (2.5 if green else -2.5))) for j in range(20)]
        c.move_to(150 + i * 440, 240 - pts[0])
        for j in range(1, 20): c.line_to(150 + i * 440 + j * 17, 240 - pts[j])
        c.set_source_rgb(*(rgb('#5ad17a') if green else RED)); c.set_line_width(5); c.stroke()
    c.rectangle(-500, 380, W + 1000, 40); fill(c, rgb('#101318'))
    tick = ('NVDA -11.8%   SPX -1.2%   NASDAQ -1.9%   ' if not green else 'NVDA +4.1% AFTER HOURS   ') * 6
    if tick_text: tick = (tick_text + '   ') * 6
    text(c, tick, -((tg * 180) % 900), 410, 28, rgb('#ff8a7a') if not green else rgb('#7fe08a'), font='Patrick Hand', bold=False, align='l')
    cam(c, 1.0)
    c.rectangle(160, 680, 1600, 70); fs(c, rgb('#5a6470'), 6)
    rr(c, 900, 590, 120, 90, 8); fs(c, rgb('#2a2d34'), 4)
    steam(c, tg, 560, 640); rr(c, 520, 640, 80, 50, 8); fs(c, (1, 1, 1), 4)
    ta = talk(spkA) if talk else 0.0; tb = talk(spkB) if talk else 0.0
    P(c, gen(2, shirt='#5b7fa8', tie='#f2b632', style='short'), 620, 1010, 1.15, seed=0.7, mouth=ta, mood=(mood or {}).get('A', 'neutral'),
      armR=0.9 + 0.3 * math.sin(tg * 5) if ta > 0.05 else -0.2)
    P(c, gen(1, shirt='#8a3b4c', style='long', hair='#6b3a1e'), 1300, 1010, 1.15, seed=1.4, flip=True, mouth=tb,
      mood=(mood or {}).get('B', 'neutral'), armR=0.9 + 0.3 * math.sin(tg * 5) if tb > 0.05 else -0.2)


def museum(c, k, tg, price='?', sub=None, item='chair'):
    bg(c, '#f2efe8', '#f2efe8', '#d9cfbf', 820)
    cam(c, 0.85)
    for i in range(3): rr(c, 160 + i * 620, 160, 300, 220, 6); fs(c, rgb('#c9b38a'), 6); c.rectangle(180 + i * 620, 180, 260, 180); fill(c, rgb(('#9fd3c7', '#f4d35e', '#e8a0a0')[i]))
    cam(c, 1.0)
    for i in range(6): glow(c, 300 + i * 260, 120, 160, (1, 1, 0.9), 0.4)
    rr(c, 760, 720, 400, 120, 8); fs(c, rgb('#e9e4da'), 5)
    if item == 'chair': ceo_chair(c, 960, 720, 0.9, glowk=0.7)
    c.rectangle(740, 260, 440, 460); c.set_source_rgba(0.8, 0.95, 1, 0.18); c.fill(); c.rectangle(740, 260, 440, 460); c.set_source_rgba(*INK, 0.7); c.set_line_width(4); c.stroke()
    for x in (520, 1400):
        rr(c, x - 10, 760, 20, 160, 6); fs(c, GOLD, 3); c.arc(x, 755, 18, 0, 2 * math.pi); fs(c, GOLD, 3)
    c.move_to(520, 790); c.curve_to(700, 880, 1220, 880, 1400, 790); c.set_source_rgb(*RED); c.set_line_width(12); c.stroke()
    c.save(); c.translate(1290, 650); c.rotate(0.08 * math.sin(tg * 2)); line(c, 0, -80, 0, 0, 3)
    rr(c, -110, 0, 220, 110, 10); fs(c, (1, 1, 1), 4); text(c, price, 0, 76, 60 if len(price) < 7 else 44, INK, maxw=200); c.restore()
    for i in range(3): P(c, gen(i + 3), 200 + i * 160 if i < 2 else 1700, 1020, 0.95, seed=i, flip=(i == 2), mood='shocked' if k > 0.5 else 'neutral')
    if sub: big(c, sub, 960, 200, 60, INK, clamp(k * 2.5 - 0.3))


def typed(text_rows):
    def f(c, k, tg, **kw):
        c.save(); screen(c); c.set_source_rgb(0, 0, 0); c.paint(); c.restore()
        n = len(text_rows); tot = sum(len(r[0]) for r in text_rows); done = 0
        for j, (s, col) in enumerate(text_rows):
            a0 = done / tot; a1 = (done + len(s)) / tot; done += len(s)
            kk = clamp((k * 1.25 - a0) / max(0.01, a1 - a0)); m = int(len(s) * kk + 0.999)
            size = 96 if max(len(r[0]) for r in text_rows) < 26 else 74
            full = text_width(c, s, size); y = 540 + (j - (n - 1) / 2) * size * 1.3
            if m > 0: text(c, s[:m], W / 2 - full / 2, y, size, col, align='l')
    return f


def newspapers(c, k, tg, heads=('NVIDIA CEO RESIGNS',), sub='REPORTS'):
    bg(c, '#2b2f3a', '#1a1d24', '#2b2f3a', 1100)
    cam(c, 1.0)
    for j, h in enumerate(heads):
        kk = ease(clamp(k * 2.2 - j * 0.5))
        if kk <= 0: continue
        c.save(); c.translate(960 + (j - (len(heads) - 1) / 2) * 260, 540 + j * 30); c.rotate((1 - kk) * 6 + (j - 1) * 0.08); c.scale(kk, kk)
        rr(c, -380, -260, 760, 520, 6); fs(c, rgb('#f3ead2'), 6)
        text(c, 'THE DAILY LEDGER', 0, -190, 48, INK); line(c, -340, -165, 340, -165, 4)
        text(c, h, 0, -80, 64, INK, maxw=700); text(c, sub, 0, -10, 36, rgb('#c8312c'), maxw=700)
        for q in range(5): c.rectangle(-330, 40 + q * 40, 660 - (q % 2) * 200, 14); fill(c, rgb('#b8ad94'))
        c.restore()


def map_pin(c, k, tg, place='SINGAPORE', who='MEGASPEED', note='REPORTED'):
    bg(c, '#8fc4ef', '#8fc4ef', '#8fc4ef', 1080)
    cam(c, 1.0)
    for (x, y, rx, ry) in ((420, 420, 300, 200), (900, 520, 260, 300), (1400, 380, 380, 240), (1500, 760, 200, 120)):
        c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, rgb('#9fd17a'), 5)
    px, py = 1480, 720
    yb = lerp(-100, py, ease(clamp(k * 2)))
    c.arc(px, yb - 60, 34, 0, 2 * math.pi); fs(c, RED, 5); poly(c, [(px - 28, yb - 44), (px + 28, yb - 44), (px, yb)]); fs(c, RED, 4)
    tag(c, px - 300, py - 220, place, (k - 0.3) / 0.25, size=50)
    rr(c, 300, 760, 520, 150, 14); fs(c, (1, 1, 1), 5, clamp(k * 2 - 0.8))
    text(c, who, 560, 830, 54, INK, a=clamp(k * 2 - 0.8)); text(c, note, 560, 885, 34, RED, a=clamp(k * 2 - 1.0))
    big(c, '?', 1480 + 120, 520, 160, RED, clamp(k * 2 - 1.2), rot=0.2)


def namecards(c, k, tg):
    office(c, '#efe8f3', '#a38a9a')
    cam(c, 1.0)
    for i, (s, sub) in enumerate((('HUANG', 'Nvidia founder'), ('HUANG', 'Megaspeed executive'))):
        kk = back(clamp(k * 2.5 - i * 0.6))
        c.save(); c.translate(620 + i * 680, 520); c.scale(max(kk, 1e-3), max(kk, 1e-3))
        rr(c, -240, -120, 480, 240, 16); fs(c, (1, 1, 1), 6); text(c, s, 0, 10, 90, INK); text(c, sub, 0, 80, 34, rgb('#5a5f6a'))
        c.restore()
    a = clamp(k * 2.5 - 1.3)
    line(c, 880, 520, 1040, 520, 8, RED, a); big(c, '=', 960, 545, 90, RED, a); line(c, 920, 470, 1000, 580, 10, RED, a)
    big(c, 'NO RELATION', 960, 820, 80, RED, a)


def doc_stamp(c, k, tg, title='STATEMENT', lines_=('the claims',), mark='DENIED', col='#d62f2f', wall='#e9eef3'):
    office(c, wall, '#9aa3ad')
    cam(c, 1.0)
    document(c, 960, 500, 640, 560, title, list(lines_), highlight=0, hk=clamp(k * 2))
    stamp(c, 960, 520, mark, (k - 0.35) / 0.25, size=120 if len(mark) < 8 else 80, col=col, rot=-0.12)


def capitol(c, k, tg, sub=None, tiny=True):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#7ec0ee'), rgb('#e6f4ff')); cam(c, 1.0)
    c.rectangle(-500, 860, W + 1000, 400); fill(c, rgb('#7cbf4a'))
    rr(c, 360, 560, 1200, 300, 6); fs(c, (0.96, 0.96, 0.94), 6)
    for i in range(11): c.rectangle(400 + i * 106, 600, 30, 240); fill(c, rgb('#d8d6cf'))
    c.rectangle(700, 450, 520, 110); fs(c, (0.96, 0.96, 0.94), 5)
    c.arc(960, 450, 200, math.pi, 2 * math.pi); fs(c, (0.97, 0.97, 0.95), 6)
    rr(c, 940, 190, 40, 70, 8); fs(c, (0.97, 0.97, 0.95), 4)
    for x in (300, 1620): line(c, x, 860, x, 520, 6); poly(c, [(x, 520), (x + 120, 550), (x, 580)]); fs(c, rgb('#c8312c'), 3)
    if tiny: P(c, JENSEN, lerp(1700, 960, ease(k)), 980, 0.45, walk=1 if k < 0.9 else 0)
    if sub: tag(c, 960, 150, sub, (k - 0.25) / 0.25, size=56)


def cubicle(c, k, tg, top='CFO', loop=False, talk=None, pencil=False):
    office(c, '#e1ecf4', '#9aa7b3')
    cam(c, 0.9)
    rr(c, 640, 150, 640, 380, 10); fs(c, (1, 1, 1), 5)
    big(c, 'ORG CHART', 960, 210, 52)
    rr(c, 880, 240, 160, 60, 10); fs(c, rgb('#f4d35e'), 4); big(c, top, 960, 285, 40)
    for i in range(5): line(c, 960, 300, 720 + i * 120, 380, 3); rr(c, 670 + i * 120, 380, 100, 50, 8); fs(c, rgb('#cfe3f0'), 3)
    if loop:
        c.move_to(1040, 260); c.curve_to(1200, 160, 1200, 330, 1040, 285); c.set_source_rgb(*RED); c.set_line_width(5); c.stroke()
    if pencil:
        c.save(); c.translate(1180, 470); c.rotate(-0.6); rr(c, -8, -80, 16, 140, 3); fs(c, rgb('#f2b632'), 3); c.restore()
    cam(c, 1.0)
    c.rectangle(220, 690, 1480, 70); fs(c, rgb('#8a95a3'), 6)
    ti = talk('INTERN') if talk else 0; ta = talk('ANALYST') if talk else 0
    P(c, gen(3, shirt='#e1a33a', style='curly', hair='#1b120d', skin='#8d5a3b'), 700, 1010, 1.15, seed=0.4, mouth=ti,
      mood='worried' if ti > 0.05 else 'neutral', armR=1.0 if ti > 0.05 else -0.1)
    P(c, gen(0, shirt='#2e7d5b', style='bun', glasses=True), 1240, 1010, 1.15, seed=1.1, flip=True, mouth=ta, armR=0.9 if ta > 0.05 else -0.1)


def diner(c, k, tg, mode='sketch'):
    cam(c, 0.7); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#1a2240'), rgb('#3a2a4a'))
    rain(c, tg, 120, a=0.3)
    cam(c, 1.0)
    c.rectangle(-500, 880, W + 1000, 400); fill(c, rgb('#2a2630'))
    rr(c, 200, 240, 1520, 560, 20); fs(c, rgb('#f2e2c0'), 8)
    for i in range(3): window(c, 280 + i * 480, 300, 400, 220, night=True, city=False)
    big(c, 'DINER', 960, 200, 110, rgb('#ff6b8a'), flicker(tg, 1))
    rr(c, 260, 640, 1400, 50, 8); fs(c, rgb('#c8312c'), 6)
    young = dict(JENSEN, jacket=None, shirt='#2f5e8a', hair='#1b1b1b')
    P(c, young, 960, 880, 0.9, seed=0.2, armR=1.0)
    P(c, gen(4, beard='full', shirt='#6a8a4a'), 640, 880, 0.85, seed=1.2)
    P(c, gen(5, glasses=True, shirt='#8a5a7a', style='curly'), 1280, 880, 0.85, seed=2.1, flip=True)
    c.rectangle(-500, 880, W + 1000, 40); fill(c, rgb('#555066'))
    if mode == 'sketch':
        kk = clamp(k * 2)
        c.save(); c.translate(960, 600); c.rotate(-0.05); rr(c, -170, -60, 340, 110, 6); fs(c, rgb('#f3ead2'), 4)
        s = 'graphics chips!'; text(c, s[:int(len(s) * kk)], -140, 10, 44, INK, align='l'); c.restore()
        tag(c, 1500, 160, 'APRIL 1993', (k - 0.2) / 0.25, size=50)
    else:
        kk = back(clamp(k * 2 - 0.3))
        c.save(); c.translate(960, 600); c.scale(max(kk, 0.01), max(kk, 0.01)); rr(c, -90, -40, 180, 70, 10); fs(c, GOLD, 4); text(c, 'BOSS', 0, 14, 44, INK); c.restore()
        tag(c, 1450, 340, 'AGE 30', (k - 0.4) / 0.25, size=56)


def lab(c, k, tg, mode='curves'):
    office(c, '#e8f0ea', '#a3b0a6')
    cam(c, 1.0)
    rr(c, 560, 260, 800, 460, 14); fs(c, rgb('#2a2d34'), 8); c.rectangle(580, 280, 760, 420); fill(c, rgb('#0f1a2e'))
    kk = clamp(k * 1.6)
    if mode == 'curves':
        for j in range(8):
            c.move_to(620, 320 + j * 45); c.curve_to(800, 240 + j * 45 + 60 * math.sin(tg * 2 + j), 1100, 400 + j * 45, 1300 * 0.5 + 650 * kk, 320 + j * 45)
            c.set_source_rgba(*rgb('#7fd6e8'), 0.9); c.set_line_width(4); c.stroke()
        big(c, 'CURVES', 960, 790, 70, rgb('#2f5e8a'), clamp(k * 2))
    else:
        for j in range(6):
            for i in range(10):
                if i + j * 10 < kk * 60:
                    x0, y0 = 620 + i * 70, 300 + j * 66
                    poly(c, [(x0, y0), (x0 + 70, y0), (x0, y0 + 66)]); c.set_source_rgb(*rgb('#ff8a7a')); c.set_line_width(3); c.stroke()
        big(c, 'THE NEW STANDARD: TRIANGLES', 960, 790, 64, RED, clamp(k * 2), maxw=1300)
    for i, x in enumerate((360, 1560)): P(c, gen(i + 1, shirt='#f2f2f2', glasses=True), x, 1000, 1.0, seed=i, flip=bool(i),
                                         mood='happy' if mode == 'curves' else 'shocked')


def quiz(c, k, tg):
    bg(c, '#3a1a5a', '#1a0a2a', '#2a1a3a', 860)
    cam(c, 1.0)
    for i in range(12): glow(c, 160 * i, 80, 120, rgb(('#ff6b8a', '#7fd6e8', '#f4d35e')[i % 3]), 0.5 * (0.5 + 0.5 * math.sin(tg * 6 + i)))
    rr(c, 520, 160, 880, 180, 20); fs(c, rgb('#2f5e8a'), 6); text(c, 'Q: what shape do PC games use?', 960, 270, 50, (1, 1, 1), maxw=840)
    rr(c, 680, 640, 560, 200, 14); fs(c, rgb('#5a3d8a'), 6)
    P(c, dict(JENSEN, jacket=None, shirt='#2f5e8a', hair='#1b1b1b'), 960, 1000, 0.9, armR=2.2 if k > 0.2 else 0)
    rr(c, 760, 420, 400, 140, 16); fs(c, (1, 1, 1), 5, clamp(k * 3 - 0.3)); text(c, 'CURVES', 960, 515, 80, rgb('#2f5e8a'), a=clamp(k * 3 - 0.3))
    a = clamp(k * 3 - 1.3)
    if a > 0:
        line(c, 760, 420, 1160, 560, 16, RED, a); line(c, 1160, 420, 760, 560, 16, RED, a)
        tag(c, 1500, 470, 'TRIANGLES', (k - 0.5) / 0.25, col='#ff8a7a', size=60)


def sega_office(c, k, tg, mode='doomed'):
    office(c, '#f2e7d6', '#a3846a')
    cam(c, 0.85); poster(c, 760, 120, 400, 110, 'SEGA', '#2f6fd0')
    cam(c, 1.0)
    rr(c, 1080, 640, 600, 80, 8); fs(c, rgb('#6b4128'), 6)
    P(c, gen(6, **SUIT, style='short'), 1380, 1000, 1.05, seed=1.3, flip=True,
      mood='shocked' if mode == 'ask' and k > 0.5 else 'neutral')
    young = dict(JENSEN, jacket=None, shirt='#f2f2f2', tie='#c8312c', hair='#1b1b1b')
    if mode == 'doomed':
        rr(c, 380, 480, 420, 260, 16); fs(c, rgb('#2a2d34'), 6); big(c, 'CONSOLE', 590, 590, 54, (1, 1, 1))
        rr(c, 520, 630, 140, 80, 8); fs(c, GREEN, 4)
        stamp(c, 590, 600, 'SAME WRONG WAY', (k - 0.4) / 0.25, size=50, rot=-0.1)
    elif mode == 'wontwork':
        P(c, young, lerp(-100, 760, ease(k * 1.5)), 1000, 1.0, walk=1 if k < 0.6 else 0, armR=1.4)
        c.save(); c.translate(1160, 620); c.rotate(-0.05); rr(c, -150, -70, 300, 100, 6); fs(c, (1, 1, 1), 4, clamp(k * 2 - 0.8))
        text(c, "WON'T WORK", 0, -5, 54, RED, a=clamp(k * 2 - 0.8)); c.restore()
    else:
        P(c, young, 760, 1000, 1.0, armR=1.6, armL=1.6, mood='happy')
        c.save(); c.translate(860, 640); c.rotate(0.3); c.arc(0, 0, 70, 0, math.pi); fs(c, rgb('#3a3a3a'), 5); c.restore()
        big(c, '$?', 860, 560, 80, rgb('#2e7d5b'), clamp(k * 2 - 0.4))


def hospital(c, k, tg):
    bg(c, '#dff1ee', '#dff1ee', '#b7c9c6', 840)
    cam(c, 1.0)
    rr(c, 360, 640, 960, 110, 20); fs(c, (1, 1, 1), 6); rr(c, 360, 560, 120, 200, 10); fs(c, rgb('#9fb8c4'), 5)
    big(c, 'NVIDIA', 840, 715, 60, rgb('#4a7a00'))
    c.arc(470, 610, 56, 0, 2 * math.pi); fs(c, rgb('#e6c29c'), 5)
    rr(c, 1380, 300, 300, 220, 14); fs(c, rgb('#2a2d34'), 6); c.rectangle(1396, 316, 268, 188); fill(c, rgb('#0b1016'))
    on = k > 0.45
    c.move_to(1400, 410)
    for i in range(1, 60):
        x = 1400 + i * 4.4; y = 410
        if on and (i + int(tg * 20)) % 20 < 3: y = 410 - 60 * (1 if (i + int(tg * 20)) % 20 == 1 else -0.4)
        c.line_to(x, y)
    c.set_source_rgb(*(rgb('#5ad17a') if on else RED)); c.set_line_width(4); c.stroke()
    line(c, 1240, 180, 1240, 640, 6); line(c, 1200, 180, 1280, 180, 6)
    kk = ease(clamp(k * 2))
    rr(c, 1180, 200 + 300 * (1 - kk) - 300 * (1 - kk), 120, 180, 20); fs(c, rgb('#cfe8ff'), 5, kk)
    text(c, '$5M', 1240, 310, 50, rgb('#2e7d5b'), a=kk)
    c.move_to(1240, 380); c.curve_to(1200, 500, 700, 560, 520, 640); c.set_source_rgba(*rgb('#9fd3ff'), kk); c.set_line_width(5); c.stroke()
    P(c, gen(4, shirt='#f2f2f2', style='bun'), 1600, 1000, 1.0, flip=True, mood='happy' if on else 'worried')
    if on: tag(c, 900, 300, 'SEGA INVESTS $5M', (k - 0.5) / 0.25, size=56)


def bulb(c, k, tg):
    bg(c, '#2a2a30', '#141418', '#1d1d22', 900)
    cam(c, 1.0)
    on = k > 0.35 and (k > 0.55 or math.sin(tg * 40) > 0)
    if on: glow(c, 960, 380, 900, rgb('#ffe9a8'), 0.8)
    line(c, 960, -100, 960, 260, 5)
    c.arc(960, 380, 120, 0, 2 * math.pi); fs(c, rgb('#fff3b0') if on else rgb('#5a5a50'), 6)
    rr(c, 900, 250, 120, 60, 8); fs(c, rgb('#9a9a9a'), 5)
    if on:
        for j in range(8):
            a = j / 8 * 2 * math.pi; line(c, 960 + math.cos(a) * 160, 380 + math.sin(a) * 160, 960 + math.cos(a) * 220, 380 + math.sin(a) * 220, 8, rgb('#f4d35e'))
        P(c, gen(1, shirt='#4f7cac'), 560, 1040, 1.0, mood='happy', armL=2.4); P(c, gen(2, shirt='#c8312c'), 1360, 1040, 1.0, flip=True, mood='happy', armL=2.4)


def hourglass(c, k, tg):
    office(c, '#f0e6d2', '#a08060', clock_h=11.9)
    cam(c, 1.0)
    rot = math.pi * (1 if (k > 0.5) else 0) * ease(clamp((k - 0.45) * 8))
    c.save(); c.translate(960, 500); c.rotate(rot)
    rr(c, -160, -300, 320, 30, 8); fs(c, rgb('#8a5a3a'), 5); rr(c, -160, 270, 320, 30, 8); fs(c, rgb('#8a5a3a'), 5)
    poly(c, [(-130, -270), (130, -270), (12, 0), (130, 270), (-130, 270), (-12, 0)]); fs(c, rgb('#e6f4ff'), 6)
    s = (k * 2) % 1
    poly(c, [(-110 * (1 - s), -250 + 230 * s), (110 * (1 - s), -250 + 230 * s), (0, -10)]); fill(c, GOLD)
    poly(c, [(-120, 260), (120, 260), (0, 260 - 200 * s)]); fill(c, GOLD)
    c.restore()
    tag(c, 1400, 300, '30 DAYS', (k - 0.15) / 0.25, col='#ff8a7a', size=70)
    big(c, 'flip. again. and again.', 1400, 800, 50, INK, clamp(k * 2 - 0.8))


def garage(c, k, tg, talk=None):
    bg(c, '#e6d8b8', '#e6d8b8', '#8a6a4a', 780)
    cam(c, 0.85)
    rr(c, 760, 160, 400, 300, 10); fs(c, (1, 1, 1), 5); big(c, 'CASH LEFT', 960, 230, 50)
    c.rectangle(800, 270, 320 * (0.25 + 0.05 * math.sin(tg)), 60); fill(c, RED); c.rectangle(800, 270, 320, 60); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    calendar(c, 1400, 320, '1995', '30', 0.8)
    for i in range(4): rr(c, 160 + i * 90, 360 - i * 30, 80, 60, 4); fs(c, rgb('#c9a46a'), 3)
    cam(c, 1.0)
    c.rectangle(300, 690, 1320, 70); fs(c, rgb('#6a4a32'), 6)
    rr(c, 860, 590, 200, 100, 8); fs(c, rgb('#cfc6b4'), 5); c.rectangle(880, 605, 160, 70); fill(c, rgb('#2a5a3a'))
    te = talk('ENGINEER') if talk else 0; ta = talk('ACCOUNTANT') if talk else 0
    P(c, gen(4, style='wild', shirt='#4f7cac'), 640, 1010, 1.15, seed=0.5, mouth=te, armR=1.0 if te > 0.05 else -0.1)
    P(c, gen(5, style='bob', glasses=True, shirt='#6b5b95'), 1280, 1010, 1.15, seed=1.3, flip=True, mouth=ta, armR=1.0 if ta > 0.05 else -0.1)


def store_rush(c, k, tg):
    bg(c, '#f6efe2', '#f6efe2', '#c9b38a', 820)
    cam(c, 0.85)
    for j in range(3):
        c.rectangle(260, 200 + j * 170, 1400, 20); fill(c, rgb('#8a5a3a'))
        for i in range(10):
            if (i + j * 10) / 30 > k * 1.3: rr(c, 290 + i * 135, 90 + j * 170, 110, 110, 6); fs(c, GREEN, 4); text(c, 'GPU', 345 + i * 135, 160 + j * 170, 34, INK)
    cam(c, 1.0)
    for i in range(7):
        x = 160 + i * 260 + 30 * math.sin(tg * 6 + i)
        P(c, gen(i), x, 1040, 0.85, seed=i, walk=1, armL=2.2, mood='happy')
        rr(c, x - 40, 600, 80, 70, 6); fs(c, GREEN, 3)
    rr(c, 640, 120, 640, 110, 14); fs(c, rgb('#1d1b3a'), 5)
    big(c, '{:,}'.format(int(1e6 * clamp(k * 1.2))), 960, 200, 80, rgb('#7fe08a'))
    tag(c, 1550, 320, 'IN 4 MONTHS', (k - 0.5) / 0.25, size=50)


def arcade(c, k, tg):
    bg(c, '#2a1a4a', '#120a24', '#1a1030', 860)
    cam(c, 1.0)
    for i in range(5):
        rr(c, 140 + i * 340, 260, 260, 480, 16); fs(c, rgb(('#c8312c', '#2f5e8a', '#2e7d5b', '#e1a33a', '#6b5b95')[i]), 6)
        c.rectangle(170 + i * 340, 300, 200, 160); fill(c, rgb('#0b1016'))
        for j in range(6): c.arc(190 + i * 340 + j * 30, 330 + ((tg * 120 + j * 40 + i * 30) % 120), 6, 0, 2 * math.pi); fill(c, rgb('#7fd6e8'))
    rr(c, 760, 120, 400, 110, 14); fs(c, GOLD, 5); big(c, 'KING OF GAMING', 960, 195, 54, INK)
    for i in range(6): P(c, gen(i + 2), 220 + i * 300, 1060, 0.75, armL=2.6 * (0.5 + 0.5 * math.sin(tg * 8 + i)), mood='happy')


def seed_scene(c, k, tg, mode='plant'):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#8fd0f0'), rgb('#e9f6ff')); cam(c, 1.0)
    c.rectangle(-500, 800, W + 1000, 500); fill(c, rgb('#8a6a3a'))
    for i in range(14): c.arc(-200 + i * 170, 800, 60, math.pi, 2 * math.pi); fill(c, rgb('#7a5a2e'))
    if mode == 'plant':
        P(c, JENSEN, 760, 1000, 1.0, armR=1.4 + 0.3 * math.sin(tg * 6))
        y = lerp(560, 790, ease(clamp(k * 2)))
        c.arc(900, y, 22, 0, 2 * math.pi); fs(c, rgb('#5a3d2b'), 4)
        tag(c, 1300, 360, '2006', (k - 0.1) / 0.25, size=70)
        rr(c, 1200, 600, 300, 190, 10); fs(c, rgb('#f4d35e'), 5, clamp(k * 2 - 0.5)); text(c, 'BIG BET', 1350, 710, 50, INK, a=clamp(k * 2 - 0.5))
    elif mode == 'packet':
        c.save(); c.translate(960, 480); c.rotate(-0.06 + 0.04 * math.sin(tg * 2)); s = back(clamp(k * 3))
        c.scale(max(s, 0.01), max(s, 0.01)); rr(c, -230, -260, 460, 520, 20); fs(c, rgb('#2e7d5b'), 8)
        text(c, 'CUDA', 0, -120, 130, (1, 1, 1)); text(c, 'any maths,', 0, 0, 54, rgb('#e9ffd0')); text(c, 'on a graphics chip', 0, 70, 46, rgb('#e9ffd0'))
        rr(c, -120, 120, 240, 100, 12); fs(c, GREEN, 4); text(c, 'GPU', 0, 190, 60, INK); c.restore()
    elif mode == 'nothing':
        c.save(); c.translate(960, 800); poly(c, [(-120, 0), (120, 0), (90, -160), (-90, -160)]); fs(c, rgb('#c2612e'), 6); c.restore()
        x = lerp(2200, -300, k); c.save(); c.translate(x, 760); c.rotate(k * 20)
        for j in range(8): c.arc(math.cos(j) * 40, math.sin(j * 1.7) * 40, 30, 0, 2 * math.pi); c.set_source_rgb(*rgb('#a88a5a')); c.set_line_width(5); c.stroke()
        c.restore()
        for j in range(4): calendar(c, 300 + j * 140 + 900 * ((k + j * 0.25) % 1), 200 + 60 * math.sin(tg * 3 + j), str(2007 + j), '$0', 0.5)
    elif mode == 'tree':
        g = ease(clamp(k * 1.5))
        c.rectangle(930, 800 - 500 * g, 60, 500 * g); fs(c, rgb('#6b4a2e'), 5)
        c.arc(960, 800 - 500 * g, 320 * g + 1, 0, 2 * math.pi); fs(c, rgb('#3d8a3a'), 6)
        for j in range(14):
            if g > 0.5:
                x = 960 + math.cos(j * 2.1) * 220 * g; y = 800 - 500 * g + math.sin(j * 1.3) * 200 * g
                rr(c, x - 26, y - 16, 52, 32, 4); fs(c, GREEN, 3)
        tag(c, 1500, 300, 'A I', (k - 0.4) / 0.25, size=80)
    elif mode == 'approve':
        c.save(); c.translate(960, 800); poly(c, [(-120, 0), (120, 0), (90, -160), (-90, -160)]); fs(c, rgb('#c2612e'), 6); c.restore()
        c.arc(960, 600, 24, 0, 2 * math.pi); fs(c, rgb('#5a3d2b'), 4)
        document(c, 1400, 420, 520, 420, 'NEXT BIG BET', ['returns: unknown', 'payoff: 6+ years', 'approve?'], highlight=2, hk=clamp(k * 2))
        c.save(); c.translate(1500, 560 - 40 * math.sin(tg * 3)); c.rotate(0.8); rr(c, -8, -90, 16, 140, 4); fs(c, rgb('#1b1b1e'), 3); c.restore()
        big(c, '?', 600, 400, 260, RED, clamp(k * 2 - 0.6))


def professor(c, k, tg):
    bg(c, '#e8e0d0', '#e8e0d0', '#9a7a5a', 840)
    cam(c, 1.0)
    rr(c, 300, 150, 1000, 520, 10); fs(c, rgb('#6b4a2e'), 8); c.rectangle(320, 170, 960, 480); fill(c, rgb('#2a4a3a'))
    for j, s in enumerate(('x = 3,  y = 7', 'x * y = 21', 'next problem...')):
        if k * 3.3 > j: text(c, s, 360, 260 + j * 110, 70, (1, 1, 1), font='Patrick Hand', bold=False, align='l')
    P(c, gen(0, style='bald', hair='#e0e0e0', glasses=True, shirt='#5a4a6a', beard='full'), 1500, 1000, 1.2, armR=1.6 + 0.3 * math.sin(tg * 7), mood='neutral')
    tag(c, 1500, 260, 'CPU', (k - 0.1) / 0.25, size=80)
    big(c, 'one at a time', 800, 780, 60, INK, clamp(k * 2 - 0.5))


def stadium(c, k, tg, mode='sums'):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#1a2a4a'), rgb('#4a6aa8')); cam(c, 1.0)
    for j in range(9):
        c.rectangle(-500, 260 + j * 80, W + 1000, 80); fill(c, rgb(('#5a6a8a', '#4a5a7a')[j % 2]))
        for i in range(30):
            if mode == 'sums' and (i + j * 30) > k * 400: continue
            x = -100 + i * 72 + (j % 2) * 36; y = 300 + j * 80
            c.arc(x, y, 20, 0, 2 * math.pi); fill(c, rgb(SKINS[(i + j) % 7]))
            if math.sin(tg * 5 + i * 1.7 + j) > 0.3:
                rr(c, x - 22, y - 70, 44, 34, 4); fs(c, (1, 1, 1), 2); text(c, '+' if (i + j) % 2 else 'x', x, y - 44, 26, INK)
    if mode == 'banner':
        rr(c, 560, 120, 800, 120, 14); fs(c, GREEN, 6); big(c, 'NVIDIA STADIUM', 960, 205, 70, INK)
        for i in range(40): text(c, str((i * 7) % 10), (i * 97 + tg * 300) % 1920, (i * 53 + tg * 500) % 1080, 40, rgb('#7fe08a'), font='Patrick Hand', bold=False)
    else:
        tag(c, 960, 150, 'GPU', (k - 0.05) / 0.25, size=90)
        big(c, 'thousands of easy sums, all at once', 960, 1030, 56, (1, 1, 1), clamp(k * 2 - 0.4), maxw=1600)


def race(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#7ec0ee'), rgb('#e6f4ff')); cam(c, 1.0)
    c.rectangle(-500, 640, W + 1000, 500); fill(c, rgb('#c8784a'))
    for j in range(4): line(c, -500, 700 + j * 90, W + 500, 700 + j * 90, 4, (1, 1, 1))
    for i in range(10): c.rectangle(1600, 640 + i * 40, 40, 40); fill(c, (0, 0, 0) if i % 2 else (1, 1, 1))
    xs = [lerp(100, 1700, ease(k * 1.2)), lerp(100, 900, k), lerp(100, 820, k * 0.9), lerp(100, 760, k * 0.8)]
    for j, x in enumerate(xs):
        P(c, gen(j + 1, shirt='#2f5e8a' if j == 0 else SHIRTS[j + 3]), x, 760 + j * 90, 0.6, walk=1)
    tag(c, 1400, 300, 'TORONTO 2012', (k - 0.2) / 0.25, size=60)
    if k > 0.7: big(c, 'WON BY A MILE', 960, 160, 80, rgb('#c8312c'), clamp(k * 4 - 2.8))


def podium(c, k, tg):
    bg(c, '#f2e7d6', '#f2e7d6', '#b8865a', 860)
    cam(c, 1.0)
    for i in range(8): glow(c, 200 + i * 220, 80, 140, (1, 1, 0.8), 0.4)
    rr(c, 660, 620, 600, 240, 10); fs(c, GOLD, 6); big(c, '1', 960, 790, 120, INK)
    for i in range(2):
        kk = back(clamp(k * 2.5 - i * 0.4))
        c.save(); c.translate(820 + i * 280, 540); c.scale(max(kk, 0.01), max(kk, 0.01))
        rr(c, -120, -60, 240, 120, 12); fs(c, rgb('#2a2d34'), 6)
        for j in range(2): c.arc(-50 + j * 100, 0, 38, 0, 2 * math.pi); fs(c, rgb('#5a5f6a'), 4)
        c.arc(0, -110, 40, 0, 2 * math.pi); fs(c, GOLD, 4); line(c, -30, -150, 0, -60, 4, RED); line(c, 30, -150, 0, -60, 4, RED)
        c.restore()
    big(c, 'two gaming cards', 960, 300, 80, INK, clamp(k * 2 - 0.6))


def reject(c, k, tg):
    office(c, '#ecebe4', '#a3a39a')
    cam(c, 1.0)
    rr(c, 360, 660, 1200, 80, 8); fs(c, rgb('#6b4128'), 6)
    for j in range(5):
        kk = clamp(k * 5 - j)
        if kk <= 0: continue
        c.save(); c.translate(760 + j * 30, 560 - j * 12); c.rotate(-0.05 + j * 0.03)
        rr(c, -170, -110, 340, 200, 6); fs(c, (1, 1, 1), 4); text(c, ('CUDA', 'NEW CHIP', 'BIG BET', 'MOONSHOT', 'CRAZY IDEA')[j], 0, 0, 56, INK)
        if kk > 0.4: stamp(c, 0, 10, 'REJECT', (kk - 0.4) / 0.3, size=60, rot=-0.15)
        c.restore()
    P(c, gen(5, style='bob', glasses=True, shirt='#6b5b95'), 1400, 1000, 1.15, armR=1.6 + 0.8 * math.sin(tg * 9), mood='angry')
    tag(c, 1450, 300, 'THE SPREADSHEET', (k - 0.1) / 0.25, size=56)


def pyramid(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#f6d58a'), rgb('#f6a96a')); cam(c, 1.0)
    c.rectangle(-500, 900, W + 1000, 300); fill(c, rgb('#e2b56a'))
    rows = 5
    for r in range(rows):
        n = r + 1
        for i in range(n):
            if r * 3 + i > k * 22: continue
            x = 960 + (i - (n - 1) / 2) * 150; y = 260 + r * 140
            P(c, gen(r * 5 + i, **(SUIT if r < 2 else {})), x, y + 120, 0.36, seed=i)
    labs = [('CEO', 260), ('No. 2', 400), ('successor in training', 540)]
    for j, (s, y) in enumerate(labs):
        a = clamp(k * 3 - j * 0.6)
        rr(c, 1260, y - 40, 420, 70, 12); fs(c, rgb('#f4d35e'), 4, a); text(c, s, 1470, y + 10, 40, INK, a=a, maxw=400)


def tent(c, k, tg, mode='one'):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#4a6ab8'), rgb('#c8d8f8')); cam(c, 1.0)
    c.rectangle(-500, 880, W + 1000, 300); fill(c, rgb('#6aa84a'))
    sag = ease(clamp((k - 0.3) * 2)) if mode == 'pull' else 0.0
    top = 140 + 520 * sag
    for i in range(10):
        col = rgb('#c8312c') if i % 2 else rgb('#f2f2f2')
        poly(c, [(960, top), (360 + i * 120, 880), (480 + i * 120, 880)]); fs(c, col, 4)
    if mode == 'pull':
        x = lerp(960, 1500, ease(clamp((k - 0.2) * 2)))
        rr(c, x - 14, top if x == 960 else 300, 28, 600, 6); fs(c, rgb('#8a5a3a'), 4)
        P(c, gen(2, **SUIT), x + 80, 1020, 1.0, armR=1.4, mood='shocked')
        for j in range(4):
            if sag > 0.3: P(c, gen(j + 4), 500 + j * 300 + 40 * math.sin(tg * 9 + j), 980, 0.6, armL=2.6, armR=-2.6, mood='shocked')
    else:
        rr(c, 946, 140, 28, 740, 6); fs(c, rgb('#8a5a3a'), 4)
        P(c, JENSEN, 960, 1060, 0.7)
        if mode == 'ropes':
            n = int(60 * clamp(k * 1.4))
            for i in range(n):
                a = math.pi * (0.1 + 0.8 * i / 60); line(c, 960, 160, 960 - math.cos(a) * 900, 160 + math.sin(a) * 760, 2, INK, 0.6)
            rr(c, 1460, 140, 300, 120, 14); fs(c, rgb('#1d1b3a'), 5); big(c, str(n), 1610, 225, 90, (1, 1, 1))
            big(c, 'direct reports', 1610, 310, 44, INK)
        if mode == 'one': tag(c, 1400, 280, 'ONE POLE', (k - 0.3) / 0.25, size=70)
        if mode == 'risk': stamp(c, 960, 520, 'KEY PERSON RISK', (k - 0.2) / 0.25, size=80, rot=-0.08)


def nameboards(c, k, tg):
    office(c, '#f2ece2', '#a08a70')
    cam(c, 1.0)
    for j, (role, t) in enumerate((('CHIEF OPERATING OFFICER', 0.0), ('NAMED SUCCESSOR', 0.45))):
        a = clamp(k * 2.5 - j * 1.1)
        rr(c, 400, 260 + j * 280, 1120, 200, 16); fs(c, rgb('#2b2f3a'), 6, a)
        text(c, role, 960, 330 + j * 280, 52, rgb('#f4d35e'), a=a); text(c, '- vacant -', 960, 420 + j * 280, 70, (0.85, 0.85, 0.85), a=a)
        if a > 0.5:
            sx, sy = 1400 + 20 * math.sin(tg * 2 + j), 300 + j * 280
            line(c, sx - 20, sy, sx + 20, sy + 40, 3); line(c, sx + 20, sy, sx - 20, sy + 40, 3); c.arc(sx, sy + 20, 12, 0, 2 * math.pi); fill(c, INK)


def phone_chat(c, k, tg, msgs=(), talk=None):
    bg(c, '#e8e1f4', '#e8e1f4', '#b8a8d0', 900)
    cam(c, 1.0)
    rr(c, 660, 80, 600, 920, 60); fs(c, rgb('#1a1c22'), 8); c.rectangle(690, 150, 540, 790); fill(c, rgb('#eef1f4'))
    c.rectangle(690, 150, 540, 90); fill(c, rgb('#2e7d5b'))
    text(c, 'ONE BIG COMPANY', 960, 195, 44, (1, 1, 1)); text(c, '50,000 members, 1 admin', 960, 228, 26, (1, 1, 1), font='Patrick Hand', bold=False)
    y = 300
    for s, side, t0 in msgs:
        if E.TNOW < t0: continue
        w = 60 + len(s) * 15; x = 720 if side == 0 else 1200 - w
        rr(c, x, y, w, 64, 20); fs(c, rgb('#dcf5d0') if side else (1, 1, 1), 3); text(c, s, x + w / 2, y + 42, 30, INK, font='Patrick Hand', bold=False)
        y += 90
    rr(c, 720, 860, 480, 60, 14); fs(c, rgb('#f4d35e'), 3); text(c, 'ADMIN: offline', 960, 900, 32, INK, font='Patrick Hand', bold=False)
    ta = talk('TRADER_A') if talk else 0; tb = talk('TRADER_B') if talk else 0
    P(c, gen(2, shirt='#5b7fa8', tie='#f2b632', style='short'), 330, 1060, 1.0, mouth=ta, armR=1.0 if ta > 0.05 else -0.1)
    P(c, gen(1, shirt='#8a3b4c', style='long', hair='#6b3a1e'), 1590, 1060, 1.0, flip=True, mouth=tb, armR=1.0 if tb > 0.05 else -0.1)


def juicer(c, k, tg, less=False, glass_drop=False):
    bg(c, '#fbe9d0', '#fbe9d0', '#d9b08a', 840)
    cam(c, 1.0)
    rr(c, 260, 640, 1400, 60, 8); fs(c, rgb('#8a5a3a'), 6)
    nf = 7 if not less else 6
    for i in range(10):
        x = 300 + i * 90; on = i < nf
        if not on: continue
        y = 600 - 40 * abs(math.sin(tg * 3 + i)) * (1 - k)
        c.arc(x, y, 34, 0, 2 * math.pi); fs(c, rgb('#f2a03a'), 4); text(c, str(2027 + i), x, y + 10, 24, INK)
    rr(c, 1180, 300, 240, 340, 20); fs(c, rgb('#c8312c'), 6); poly(c, [(1220, 300), (1380, 300), (1340, 220), (1260, 220)]); fs(c, rgb('#d9d9d9'), 5)
    line(c, 1300, 640, 1300, 680, 10, rgb('#f2a03a'))
    lvl = (0.85 if glass_drop or less else 1.0) if k > 0.4 else 1.0
    gh = 200 * lvl
    rr(c, 1460, 440, 160, 200, 10); fs(c, rgb('#e6f4ff'), 5); c.rectangle(1466, 640 - gh + 6, 148, gh - 12); fill(c, rgb('#f2a03a'))
    text(c, 'TODAY', 1540, 720, 44, INK)
    big(c, 'future profits', 700, 430, 60, INK, clamp(k * 3))
    if less: tag(c, 760, 250, '-15% FUTURE', (k - 0.2) / 0.25, col='#ff8a7a', size=60)
    if glass_drop: tag(c, 1540, 300, '-15% TODAY', (k - 0.3) / 0.25, col='#ff8a7a', size=60); big(c, 'same chips this week', 700, 820, 50, rgb('#2e7d5b'), clamp(k * 2 - 0.8))


def elevator(c, k, tg, start=0, end=-19, label=None, up=False):
    bg(c, '#d9dfe6', '#d9dfe6', '#9aa3ad', 900)
    cam(c, 1.0)
    rr(c, 560, 160, 800, 740, 10); fs(c, rgb('#b8c0c8'), 8)
    op = 1 - ease(clamp(k * 6))
    c.rectangle(600, 200, 720, 700); fill(c, rgb('#e6ebf0'))
    shake = (8 * math.sin(tg * 60) if 0.15 < k < 0.85 else 0)
    for i in range(3): P(c, gen(i), 720 + i * 180 + shake, 900, 0.9, seed=i, mood='shocked' if not up else 'happy', armL=2.6 if not up else 2.4)
    for sd in (0, 1):
        w = 360 * (1 - 0.88 * ease(clamp(k * 4)))
        c.rectangle(600 if sd == 0 else 1320 - w, 200, w, 700); fs(c, rgb('#9aa3ad'), 5)
    rr(c, 820, 60, 280, 90, 10); fs(c, rgb('#111111'), 5)
    v = lerp(start, end, ease(clamp((k - 0.15) / 0.7)))
    text(c, ('%+.1f%%' % v), 960, 125, 60, rgb('#ff6b5a') if not up else rgb('#7fe08a'))
    a = rgb('#ff6b5a') if not up else rgb('#7fe08a')
    for j in range(3):
        y = (tg * 900 * (1 if not up else -1) + j * 360) % 1080
        line(c, 400, y, 400, y + 120, 6, a, 0.5); line(c, 1520, y, 1520, y + 120, 6, a, 0.5)
    if label: tag(c, 1600, 500, label, (k - 0.6) / 0.25, col='#ff8a7a' if not up else '#9be29b', size=70)


def workers(c, k, tg, each='-$20M'):
    bg(c, '#e9f0f6', '#e9f0f6', '#a3b0bd', 860)
    cam(c, 1.0)
    for j in range(3):
        for i in range(12):
            x = 120 + i * 150 + (j % 2) * 75; y = 640 + j * 150
            P(c, gen(i + j * 12), x, y, 0.42, seed=i + j, mood='shocked' if k > 0.5 else 'neutral')
            if k > 0.3:
                bx = x + 30; by = y - 120 - 300 * ease(clamp((k - 0.3 - 0.01 * i) * 2.5))
                rr(c, bx - 18, by - 18, 36, 36, 6); fs(c, CASH, 2, 1 - clamp((k - 0.7) * 3))
    rr(c, 560, 140, 800, 160, 16); fs(c, rgb('#1d1b3a'), 6)
    text(c, '42,000 staff', 960, 210, 60, (1, 1, 1)); text(c, each + ' each', 960, 280, 60, rgb('#ff8a7a'), a=clamp(k * 3 - 0.8))


def weather(c, k, tg, a0=45, a1=18.5):
    bg(c, '#1d3a6a', '#1d3a6a', '#12284a', 900)
    cam(c, 1.0)
    rr(c, 160, 120, 1100, 700, 16); fs(c, rgb('#2f6fd0'), 6)
    text(c, 'CHANCE OF A NEW CEO BY NEW YEAR', 710, 200, 46, (1, 1, 1), maxw=1040)
    v = lerp(a0, a1, ease(clamp((k - 0.3) / 0.5)))
    c.arc(560, 480, 160, 0, 2 * math.pi); fs(c, rgb('#ffd27a') if v > 30 else rgb('#a8b8c8'), 6)
    for j in range(3):
        cx = 760 + j * 90; c.arc(cx, 420 + 10 * math.sin(tg * 2 + j), 80 * (1 - v / 60), 0, 2 * math.pi); fs(c, rgb('#d8e0ea'), 4)
    if v < 30:
        for j in range(12): line(c, 560 + j * 40, 560 + ((tg * 300 + j * 50) % 200), 550 + j * 40, 590 + ((tg * 300 + j * 50) % 200), 4, rgb('#9fd3ff'))
    text(c, '%g%%' % round(v, 1), 1000, 640, 140, (1, 1, 1))
    P(c, gen(3, **SUIT), 1520, 1000, 1.2, armR=1.8, mood='worried' if v < 30 else 'happy')


def cake(c, k, tg, mode='slice'):
    bg(c, '#fdf0e0', '#fdf0e0', '#d9b896', 860)
    cam(c, 1.0)
    rr(c, 360, 760, 760, 40, 10); fs(c, (1, 1, 1), 5)
    cx, cy = 740, 600
    c.save(); c.translate(cx, cy); c.scale(1, 0.45)
    for i in range(12):
        a0 = -math.pi / 2 + i * 2 * math.pi / 12; a1 = a0 + 2 * math.pi / 12
        if i == 0 and mode in ('price', 'bite'):
            continue
        c.move_to(0, 0); c.arc(0, 0, 330, a0, a1); c.close_path(); fs(c, rgb('#f5d6a8') if i else GREEN, 4)
    c.restore()
    c.rectangle(cx - 330, cy, 660, 120); fs(c, rgb('#e8b27a'), 5)
    big(c, 'S&P 500 FUND', cx, cy + 90, 50, INK)
    if mode in ('price', 'bite'):
        sx = lerp(cx + 120, 1380, ease(clamp(k * 2)))
        c.save(); c.translate(sx, 560); poly(c, [(0, 0), (160, -40), (160, 60)]); fs(c, GREEN, 5)
        if mode == 'bite' and k > 0.45:
            c.arc(150, 0, 40 * ease(clamp((k - 0.45) * 4)), 0, 2 * math.pi); fill(c, rgb('#fdf0e0'))
        c.restore()
        c.save(); c.translate(sx + 220, 420); c.rotate(0.06); rr(c, -120, -50, 240, 100, 10); fs(c, (1, 1, 1), 4)
        text(c, '$850' if mode == 'price' else '-$162', 0, 22, 60, INK if mode == 'price' else RED); c.restore()
        if mode == 'price': big(c, '$10,000 cake, 1 slice Nvidia', 960, 180, 60, INK, clamp(k * 3), maxw=1500)
        else: big(c, '19% bite', 1460, 760, 60, RED, clamp(k * 3 - 1.2))
    else:
        tag(c, 1400, 360, '8.5% = 1 SLICE', (k - 0.3) / 0.25, size=60)
        big(c, 'about 1 slice in 12', 1400, 520, 54, INK, clamp(k * 2 - 0.8))


def living(c, k, tg, talk=None):
    bg(c, '#f2dcc0', '#f2dcc0', '#9a6b48', 780)
    cam(c, 0.85)
    window(c, 1300, 160, 360, 260)
    rr(c, 300, 200, 220, 160, 8); fs(c, rgb('#c9b38a'), 5); text(c, 'HOME', 410, 300, 44, INK)
    cam(c, 1.0)
    rr(c, 300, 600, 640, 210, 40); fs(c, rgb('#2f6f8a'), 6)
    glow(c, 960, 400, 700, rgb('#ffcf87'), 0.15)
    ts = talk('SAVER') if talk else 0; ta = talk('ANALYST') if talk else 0
    P(c, gen(5, style='bald', glasses=True, shirt='#9a6b3f', hair='#8a8a8a'), 640, 1010, 1.15, mouth=ts, mood='worried' if ts > 0.05 else 'neutral', armL=0.9)
    rr(c, 500, 760, 70, 110, 10); fs(c, rgb('#1a1c22'), 4); c.rectangle(508, 770, 54, 80); fill(c, RED if math.sin(tg * 4) > 0 else rgb('#7a2020'))
    P(c, gen(0, shirt='#2e7d5b', style='bun', glasses=True), 1260, 1010, 1.15, flip=True, mouth=ta, armR=0.9 if ta > 0.05 else -0.1)


def export_gate(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#7ec0ee'), rgb('#e6f4ff')); cam(c, 1.0)
    c.rectangle(-500, 700, W + 1000, 500); fill(c, rgb('#3a7ac8'))
    for j in range(5): line(c, -500 + j * 600 + (tg * 40) % 600, 760 + j * 40, -300 + j * 600 + (tg * 40) % 600, 760 + j * 40, 4, (1, 1, 1), 0.5)
    x = lerp(-200, 700, ease(clamp(k * 1.5)))
    poly(c, [(x - 300, 640), (x + 300, 640), (x + 240, 760), (x - 240, 760)]); fs(c, rgb('#c8312c'), 6)
    for i in range(4): rr(c, x - 260 + i * 130, 540, 120, 100, 6); fs(c, GREEN, 4); text(c, 'GPU', x - 200 + i * 130, 605, 34, INK)
    rr(c, 1180, 300, 60, 460, 6); fs(c, rgb('#9a9a9a'), 5); rr(c, 1660, 300, 60, 460, 6); fs(c, rgb('#9a9a9a'), 5)
    ang = -1.2 * (1 - ease(clamp(k * 2 - 0.6)))
    c.save(); c.translate(1210, 400); c.rotate(ang); rr(c, 0, -20, 500, 40, 10); fs(c, rgb('#f4d35e'), 5); c.restore()
    rr(c, 1260, 160, 420, 100, 12); fs(c, (1, 1, 1), 5); text(c, 'EXPORT RULES', 1470, 230, 54, RED)
    tag(c, 500, 200, '+ SECURITY QUESTIONS', (k - 0.4) / 0.25, size=50)


def stage(c, k, tg, who='kress', note=None):
    bg(c, '#5a1a2a', '#2a0a14', '#3a1a1a', 860)
    cam(c, 1.0)
    for i in range(7):
        c.rectangle(80 + i * 260, 60, 160, 760); fill(c, rgb('#8a1f2b')); line(c, 80 + i * 260 + 40, 60, 80 + i * 260 + 40, 820, 4, rgb('#6a1420'))
    glow(c, 960, 600, 500, (1, 0.95, 0.8), 0.5)
    rr(c, 820, 660, 280, 220, 12); fs(c, rgb('#2b2f3a'), 6); text(c, 'Q3 RESULTS', 960, 760, 40, (1, 1, 1))
    if who == 'empty':
        ceo_chair(c, 1400, 900, 0.9, glowk=0.6); big(c, 'first time without him', 960, 200, 64, (1, 1, 1), clamp(k * 2))
    else:
        P(c, KRESS, 960, 700, 0.95, armR=0.9 + 0.3 * math.sin(tg * 4))
        line(c, 920, 640, 940, 560, 6); c.arc(940, 552, 12, 0, 2 * math.pi); fill(c, INK)
        tag(c, 1450, 300, 'CEO (INTERIM)', (k - 0.2) / 0.25, size=56)
    if note: big(c, note, 960, 200, 60, (1, 1, 1), clamp(k * 2.5))


def scoreboard(c, k, tg, rows=(('REVENUE', 115.8),), unit='B', sub=None):
    bg(c, '#1a1d24', '#0f1116', '#1a1d24', 900)
    cam(c, 1.0)
    rr(c, 260, 160, 1400, 600, 20); fs(c, rgb('#2b2f3a'), 8)
    for j, (lab, v) in enumerate(rows):
        a = clamp(k * 2.5 - j * 0.9)
        if a <= 0: continue
        cur = v if k > 0.6 + j * 0.15 else v * (0.2 + 0.8 * ((tg * 7) % 1))
        y = 330 + j * 220
        text(c, lab, 340, y, 60, (0.8, 0.85, 0.9), align='l', a=a)
        for q, ch in enumerate(('$%.1f%s' % (cur, unit))):
            rr(c, 1000 + q * 80, y - 70, 70, 100, 8); fs(c, rgb('#0b0d12'), 3, a); text(c, ch, 1035 + q * 80, y + 10, 70, rgb('#ffd27a'), a=a)
    if sub: big(c, sub, 960, 870, 60, (1, 1, 1), clamp(k * 2 - 1.0))


def towers(c, k, tg):
    sunset(c, 900)
    cam(c, 1.0)
    for i, (lab, h) in enumerate((('a year ago', 260), ('this quarter', 520))):
        hh = h * ease(clamp(k * 2 - i * 0.6))
        for j in range(int(hh / 26)): money_stack(c, 700 + i * 520, 900 - j * 26 * 1.0, 220, 1)
        text(c, lab, 700 + i * 520, 960, 50, (1, 1, 1))
    tag(c, 1500, 260, 'x2 (+103%)', (k - 0.5) / 0.25, size=70)


def vending(c, k, tg, night=False, label='$1.27B / DAY'):
    bg(c, '#2a2e3a' if night else '#e8eef2', '#2a2e3a' if night else '#e8eef2', '#555a66' if night else '#a3acb5', 880)
    cam(c, 1.0)
    rr(c, 700, 160, 520, 720, 20); fs(c, GREEN, 8); c.rectangle(740, 200, 300, 480); fill(c, rgb('#0f1a12'))
    for j in range(5):
        for i in range(3): rr(c, 760 + i * 92, 220 + j * 90, 76, 60, 6); fs(c, CASH, 3)
    rr(c, 760, 740, 260, 80, 8); fs(c, rgb('#1a1c22'), 4)
    for j in range(8):
        t = (tg * 1.2 + j / 8) % 1
        x = 890 + t * 600 * (1 if j % 2 else 0.7); y = 780 - 300 * t + 900 * t * t
        if y < 1080: rr(c, x - 30, y - 15, 60, 30, 4); fs(c, CASH, 3)
    wall_clock(c, 1480, 260, 90, (tg * 3) % 12)
    tag(c, 420, 300, label, (k - 0.1) / 0.25, size=60)
    if night:
        P(c, gen(4, **SUIT), 1480, 1000, 1.0, blink=True, headrot=0.35); big(c, 'z z z', 1560, 640, 60, (1, 1, 1), 0.8)
        c.arc(1700, 140, 50, 0, 2 * math.pi); fill(c, (1, 1, 0.85))


def coin_bite(c, k, tg):
    bg(c, '#e8f0e0', '#e8f0e0', '#a8b8a0', 880)
    cam(c, 1.0)
    for i in range(6):
        rr(c, 1260 + (i % 3) * 160, 280 + (i // 3) * 300, 130, 260, 8); fs(c, rgb('#2a2d34'), 5)
        for j in range(6): c.arc(1290 + (i % 3) * 160 + 70, 310 + (i // 3) * 300 + j * 40, 6, 0, 2 * math.pi); fill(c, GREEN if math.sin(tg * 9 + i + j) > 0 else rgb('#2a5a2a'))
    cx, cy, r = 640, 540, 280
    c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.93); c.close_path(); fs(c, GOLD, 6)
    c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2 + 2 * math.pi * 0.93, 1.5 * math.pi); c.close_path(); fs(c, rgb('#d8d0b0'), 4, 1 - clamp(k * 2 - 0.6))
    text(c, '$1', cx, cy + 40, 160, INK)
    tag(c, 640, 950, '93c = DATA CENTRES', (k - 0.3) / 0.25, size=56)


def gauge(c, k, tg, mode='forecast'):
    bg(c, '#f2ece2', '#f2ece2', '#b8a890', 880)
    cam(c, 1.0)
    if mode == 'forecast':
        c.arc(960, 700, 360, math.pi, 2 * math.pi); fs(c, (1, 1, 1), 8)
        for i in range(7): a = math.pi + i * math.pi / 6; line(c, 960 + math.cos(a) * 300, 700 + math.sin(a) * 300, 960 + math.cos(a) * 350, 700 + math.sin(a) * 350, 6)
        v = 0.85 * ease(clamp(k * 1.6)); a = math.pi + v * math.pi
        arrow(c, 960, 700, 960 + math.cos(a) * 300, 700 + math.sin(a) * 300, RED, 12)
        text(c, '~$130B next quarter', 960, 820, 70, INK)
    else:
        rr(c, 900, 160, 120, 620, 60); fs(c, (1, 1, 1), 6); c.arc(960, 820, 100, 0, 2 * math.pi); fs(c, RED, 6)
        v = lerp(0.70, 0.75, ease(clamp((k - 0.2) * 2)))
        h = 560 * v; c.rectangle(930, 780 - h, 60, h); fill(c, RED)
        text(c, '%d%%' % round(v * 100), 1250, 780 - h + 20, 110, RED)
        text(c, 'growth forecast', 1250, 780 - h + 90, 46, INK)


def speakerphone(c, k, tg, quote=('"does not intend to', 'reinstate Jensen as CEO"'), who='HARVEY JONES, CHAIR, NOV 17'):
    boardroom(c, 0, tg, mode='none')
    cam(c, 1.0)
    c.save(); c.translate(960, 720); c.scale(1, 0.5); c.arc(0, 0, 140, 0, 2 * math.pi); c.restore(); fs(c, rgb('#2a2d34'), 6)
    for j in range(3): c.arc(960, 690, 160 + j * 60 + (tg * 120) % 60, math.pi * 1.2, math.pi * 1.8); c.set_source_rgba(*INK, 0.5); c.set_line_width(5); c.stroke()
    kk = back(clamp(k * 3))
    c.save(); c.translate(960, 330); c.scale(max(kk, 0.01), max(kk, 0.01))
    rr(c, -560, -150, 1120, 250, 40); fs(c, (1, 1, 1), 6); poly(c, [(-40, 100), (40, 100), (0, 180)]); fs(c, (1, 1, 1), 0.1)
    for j, s in enumerate(quote): text(c, s, 0, -60 + j * 80, 64, INK, font='Patrick Hand', bold=False, maxw=1060)
    c.restore()
    lower_label(c, who, clamp(k * 3))


def reporters(c, k, tg):
    bg(c, '#dfe6ee', '#dfe6ee', '#9aa3ad', 860)
    cam(c, 1.0)
    for i in range(5):
        x = 260 + i * 350
        P(c, gen(i + 1), x, 1020, 0.95, armR=1.5, mood='shocked' if k > 0.5 else 'neutral', seed=i)
        rr(c, x + 40, 690, 80, 100, 6); fs(c, (1, 1, 1), 3)
    rr(c, 560, 160, 800, 220, 16); fs(c, rgb('#1d1b3a'), 6)
    text(c, 'times she said "Jensen"', 960, 240, 54, (1, 1, 1))
    text(c, '0', 960, 350, 110, rgb('#ffd27a'), a=clamp(k * 2.5 - 0.5))


def orchard(c, k, tg, mode='harvest'):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#f2b36b'), rgb('#7a4a6a')); glow(c, 1500, 300, 400, rgb('#ffe9a8'), 0.6)
    cam(c, 1.0)
    c.rectangle(-500, 760, W + 1000, 800); fill(c, rgb('#5a8a3a'))
    for i in range(5):
        x = 260 + i * 350
        c.rectangle(x - 18, 520, 36, 240); fs(c, rgb('#6b4a2e'), 5); c.arc(x, 470, 130, 0, 2 * math.pi); fs(c, rgb('#3d7a3a'), 6)
        for j in range(6):
            fx, fy = x + math.cos(j * 1.1 + i) * 80, 470 + math.sin(j * 1.7 + i) * 70
            c.arc(fx, fy, 16, 0, 2 * math.pi); fs(c, rgb('#e8492c'), 3)
    if mode == 'harvest':
        P(c, KRESS, 1100, 1030, 1.0, armR=2.2 + 0.3 * math.sin(tg * 6))
        rr(c, 860, 840, 200, 110, 12); fs(c, rgb('#9a6b3f'), 5)
        for j in range(5): c.arc(890 + j * 36, 840, 16, 0, 2 * math.pi); fs(c, rgb('#e8492c'), 3)
        rr(c, 260, 860, 360, 90, 10); fs(c, (1, 1, 1), 4); text(c, 'PLANTED: years ago', 440, 920, 40, INK, maxw=340)
    else:
        for i in range(4):
            x = 400 + i * 360
            c.save(); c.translate(x, 900); poly(c, [(-60, 0), (60, 0), (45, -80), (-45, -80)]); fs(c, rgb('#c2612e'), 4); c.restore()
            big(c, '?', x, 790, 90, (1, 1, 1), clamp(k * 3 - i * 0.4))
    if mode == 'next': big(c, 'what gets planted next?', 960, 200, 80, (1, 1, 1), clamp(k * 2))


def sticky(c, k, tg, n=1600, msg='COME BACK'):
    office(c, '#eef2f6', '#a3acb5')
    cam(c, 1.0)
    m = int(120 * clamp(k * 1.3))
    r = np.random.default_rng(5)
    xs, ys, cs = r.uniform(200, 1700, 120), r.uniform(150, 760, 120), r.integers(0, 4, 120)
    for i in range(m):
        c.save(); c.translate(xs[i], ys[i]); c.rotate((i % 7 - 3) * 0.05)
        rr(c, -60, -45, 120, 90, 4); fs(c, rgb(('#f4d35e', '#9fd3c7', '#f2a0b0', '#b8e08a')[cs[i]]), 2)
        if i % 4 == 0: text(c, msg, 0, 10, 20, INK, maxw=110)
        c.restore()
    rr(c, 640, 860, 640, 120, 16); fs(c, rgb('#1d1b3a'), 6)
    text(c, '{:,} comments'.format(int(n * clamp(k * 1.3))), 960, 940, 64, (1, 1, 1))


def white_house(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#7ec0ee'), rgb('#e6f4ff')); cam(c, 1.0)
    c.rectangle(-500, 820, W + 1000, 400); fill(c, rgb('#7cbf4a'))
    rr(c, 460, 420, 1000, 400, 6); fs(c, (0.97, 0.97, 0.95), 6)
    poly(c, [(760, 420), (960, 300), (1160, 420)]); fs(c, (0.97, 0.97, 0.95), 6)
    for i in range(6): c.rectangle(800 + i * 64, 440, 26, 380); fill(c, rgb('#d8d6cf'))
    for i in range(8): rr(c, 500 + (i % 4) * 70 + (i // 4) * 700, 500, 46, 80, 4); fs(c, rgb('#9fb8d0'), 3)
    rr(c, 1500, 560, 180, 100, 10); fs(c, rgb('#c8312c'), 5)
    poly(c, [(1680, 560), (1800, 500), (1800, 720), (1680, 660)]); fs(c, rgb('#c8312c'), 5)
    for j in range(4):
        r_ = 80 + ((tg * 200 + j * 70) % 280)
        c.arc(1800, 610, r_, -0.6, 0.6); c.set_source_rgba(*INK, 0.6 * (1 - r_ / 360)); c.set_line_width(6); c.stroke()
    big(c, 'BRING HIM BACK!', 1180, 180, 90, RED, clamp(k * 2.5) * (0.7 + 0.3 * abs(math.sin(tg * 6))))
    lower_label(c, 'WASHINGTON - PUBLIC CALLS TO REINSTATE HUANG', clamp(k * 3))


def haas_call(c, k, tg):
    office(c, '#e6eef6', '#9aa7b3')
    cam(c, 1.0)
    rr(c, 300, 660, 900, 70, 8); fs(c, rgb('#6b4128'), 6)
    P(c, HAAS, 760, 1000, 1.1, armR=2.6, mood='shocked' if k > 0.4 else 'neutral')
    rr(c, 640, 600 + 10 * math.sin(tg * 30) * (k < 0.4), 120, 60, 10); fs(c, rgb('#1a1c22'), 4)
    if k < 0.4:
        for j in range(3): c.arc(700, 620, 50 + j * 30, -1.2, -0.3); c.set_source_rgba(*RED, 0.7); c.set_line_width(5); c.stroke()
    rr(c, 1300, 200, 460, 200, 16); fs(c, (1, 1, 1), 5); text(c, 'NVIDIA calling...', 1530, 290, 50, INK); text(c, '(FT report)', 1530, 350, 36, rgb('#5a5f6a'))
    lower_label(c, 'RENE HAAS - CEO OF ARM, 7 YEARS AT NVIDIA', clamp(k * 3))


def handcuffs(c, k, tg):
    office(c, '#f2ece2', '#a08a70')
    cam(c, 1.0)
    ceo_chair(c, 960, 900, 1.1, plate='ARM CEO')
    P(c, HAAS, 960, 960, 1.0, mood='happy')
    kk = ease(clamp(k * 2))
    for sd in (-1, 1):
        c.arc(960 + sd * 120, 700, 40, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kk); c.set_line_width(16); c.stroke()
    c.move_to(840, 700); c.curve_to(900, 760, 1020, 760, 1080, 700); c.set_source_rgba(*GOLD, kk); c.set_line_width(10); c.stroke()
    for j in range(6): glow(c, 760 + j * 90, 640 + 40 * math.sin(tg * 5 + j), 30, (1, 0.95, 0.6), 0.8 * kk)
    tag(c, 1450, 300, 'GOLDEN HANDCUFFS', (k - 0.3) / 0.25, size=56)
    big(c, 'pay worth hundreds of millions (reported)', 960, 200, 50, INK, clamp(k * 2 - 0.6), maxw=1500)


def seesaw(c, k, tg):
    bg(c, '#f6ead6', '#f6ead6', '#c9a27a', 900)
    cam(c, 1.0)
    poly(c, [(900, 900), (1020, 900), (960, 760)]); fs(c, rgb('#8a5a3a'), 5)
    ang = lerp(0.18, -0.18, ease(clamp((k - 0.3) * 2)))
    c.save(); c.translate(960, 760); c.rotate(ang)
    rr(c, -620, -20, 1240, 40, 10); fs(c, rgb('#c9a46a'), 5)
    c.save(); c.translate(-480, -20); P(c, JENSEN, 0, 0, 0.6, flip=True); c.restore()
    for j in range(3): money_stack(c, 420 + j * 70, -20, 64, 6)
    c.restore()
    tag(c, 500, 260, 'LEAVES: -$855B', (k - 0.05) / 0.25, col='#ff8a7a', size=56)
    tag(c, 1420, 260, 'RETURNS: +~$1T', (k - 0.45) / 0.25, col='#9be29b', size=56)


def pendulum(c, k, tg):
    bg(c, '#2b2f3a', '#1a1d24', '#2b2f3a', 1000)
    cam(c, 1.0)
    a = 0.7 * math.sin(tg * 2.2)
    x, y = 960 + math.sin(a) * 600, 120 + math.cos(a) * 600
    line(c, 960, 120, x, y, 6, (0.9, 0.9, 0.9)); c.arc(x, y, 80, 0, 2 * math.pi); fs(c, GOLD, 6); text(c, '$', x, y + 26, 90, INK)
    text(c, '-$855B', 360, 820, 80, rgb('#ff8a7a')); text(c, '+~$1T', 1560, 820, 80, rgb('#7fe08a'))
    big(c, 'other news moved it too', 960, 980, 50, (0.85, 0.85, 0.85), clamp(k * 2))


def scale_gold(c, k, tg):
    sunset(c, 900)
    cam(c, 1.0)
    rr(c, 940, 300, 40, 600, 6); fs(c, rgb('#8a5a3a'), 4)
    tilt = 0.12 * math.sin(tg * 1.5) * 0.3
    c.save(); c.translate(960, 320); c.rotate(tilt)
    line(c, -500, 0, 500, 0, 12, GOLD)
    for sd in (-1, 1): line(c, sd * 480, 0, sd * 480 - 100, 260, 4); line(c, sd * 480, 0, sd * 480 + 100, 260, 4); rr(c, sd * 480 - 140, 260, 280, 30, 8); fs(c, GOLD, 4)
    P(c, JENSEN, -480, 260, 0.6)
    for j in range(4):
        for i in range(4 - j): rr(c, 380 + i * 60 + j * 30, 230 - j * 34, 56, 32, 4); fs(c, GOLD, 3)
    c.restore()
    big(c, 'one person = trillions?', 960, 1000, 70, (1, 1, 1), clamp(k * 2))


def suitcases(c, k, tg, open_=False):
    office(c, '#eef0e6', '#9a9a8a')
    cam(c, 1.0)
    x = lerp(-200, 1000, ease(clamp(k * 1.6))) if not open_ else 1000
    P(c, JENSEN, x, 1000, 1.0, walk=1 if (k < 0.6 and not open_) else 0, armR=0.6)
    for j, lab in enumerate(('HEARINGS', 'INQUIRY', 'FILINGS')):
        bx = x - 220 - j * 200
        rr(c, bx - 80, 820, 160, 140, 12); fs(c, rgb(('#8a3b4c', '#4f7cac', '#6b5b95')[j]), 5); text(c, lab, bx, 900, 30, (1, 1, 1))
    line(c, x - 60, 860, x - 140, 860, 4)
    if open_:
        for j in range(10):
            t = (k * 1.3 + j / 10) % 1
            big(c, '?', 600 + math.sin(j * 2.3) * 400 * t, 820 - 700 * t, 90, rgb(('#c8312c', '#2f5e8a', '#e1a33a')[j % 3]), 1 - t)


def closed_door(c, k, tg):
    bg(c, '#d8cfc0', '#d8cfc0', '#8a7a6a', 880)
    cam(c, 1.0)
    rr(c, 700, 200, 520, 680, 8); fs(c, rgb('#6b4128'), 8)
    rr(c, 780, 260, 360, 120, 8); fs(c, (1, 1, 1), 4); text(c, 'HOUSE COMMITTEES', 960, 330, 40, INK, maxw=340)
    rr(c, 780, 450, 360, 70, 8); fs(c, rgb('#c8312c'), 4); text(c, 'CLOSED DOOR', 960, 498, 40, (1, 1, 1))
    c.arc(1150, 600, 16, 0, 2 * math.pi); fs(c, GOLD, 4)
    wall_clock(c, 1550, 360, 140, 12 * clamp(k * 1.2) + 9)
    tag(c, 1550, 620, '~12 HOURS', (k - 0.3) / 0.25, size=60)
    calendar(c, 360, 420, 'DEC', '1', 1.2)


def hearing(c, k, tg, mode='testify'):
    bg(c, '#efe6d4', '#efe6d4', '#8a5a3a', 740)
    cam(c, 0.85)
    for i in range(7): c.rectangle(200 + i * 240, 100, 60, 440); fs(c, rgb('#f8f4ea'), 5)
    rr(c, 760, 110, 400, 110, 14); fs(c, rgb('#2e3a5c'), 5); text(c, 'SENATE BANKING', 960, 180, 44, (1, 1, 1))
    cam(c, 1.0)
    rr(c, 160, 500, 1600, 160, 10); fs(c, rgb('#6b4128'), 6)
    angry = mode == 'angry'
    for i in range(6):
        P(c, gen(i, **SUIT), 300 + i * 260, 560, 0.55, seed=i * 0.6, mood='angry' if angry else 'neutral',
          armR=1.6 + 0.4 * math.sin(tg * 8 + i) if angry else -0.1)
    rr(c, 760, 820, 400, 80, 8); fs(c, rgb('#4a3428'), 5)
    P(c, JENSEN, 960, 1060, 1.0, armR=0.5, mood='worried')
    if mode == 'questions':
        for j, s in enumerate(('EXPORT CONTROLS?', 'CHIPS TO CHINA?', 'MEGASPEED?')):
            kk = back(clamp(k * 3 - j * 0.8))
            c.save(); c.translate(400 + j * 560, 360 + 30 * j); c.rotate(0.06 * (j - 1)); c.scale(max(kk, 0.01), max(kk, 0.01))
            rr(c, -220, -60, 440, 110, 14); fs(c, rgb('#f4d35e'), 5); text(c, s, 0, 16, 44, INK, maxw=420); c.restore()
    elif mode == 'complied':
        c.save(); c.translate(1340, 760); c.rotate(-0.05); rr(c, -200, -120, 400, 200, 10); fs(c, (1, 1, 1), 5)
        text(c, '"complied with', 0, -40, 40, INK); text(c, 'all US export laws"', 0, 20, 40, INK); c.restore()
    elif mode == 'angry':
        for j in range(3): calendar(c, 1500 + j * 110, 300, 'MORE', 'HRG', 0.5)
    else:
        lower_label(c, 'DECEMBER 3 - PUBLIC HEARING', clamp(k * 3))


def train(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#b8d8f0'), rgb('#eef6ff')); cam(c, 1.0)
    c.rectangle(-500, 760, W + 1000, 400); fill(c, rgb('#9a9a9a')); line(c, -500, 840, W + 500, 840, 8, rgb('#5a5a5a'))
    tx = lerp(700, 2600, ease_in(clamp((k - 0.2) * 1.5)))
    for i in range(3):
        rr(c, tx + i * 420 - 400, 520, 400, 260, 20); fs(c, rgb('#c8312c'), 6)
        for j in range(3): rr(c, tx + i * 420 - 370 + j * 120, 560, 90, 70, 8); fs(c, rgb('#cfe8ff'), 3)
    text(c, 'DEADLINE EXPRESS', tx - 200, 720, 40, (1, 1, 1))
    x = lerp(-100, 500, ease(clamp(k * 1.4)))
    P(c, gen(2, **SUIT), x, 1000, 1.0, walk=1, armR=1.8, mood='shocked' if k > 0.5 else 'worried')
    rr(c, x + 40, 640, 150, 100, 8); fs(c, rgb('#e8d6b0'), 4); text(c, '10-Q', x + 115, 705, 40, INK)
    calendar(c, 1600, 260, 'DEC', '4', 0.9)


def envelope_note(c, k, tg):
    office(c, '#f0e8f2', '#a08a9a', night=True)
    cam(c, 1.0)
    rr(c, 600, 380, 720, 420, 10); fs(c, rgb('#e8d6b0'), 6)
    poly(c, [(600, 380), (960, 620), (1320, 380)]); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    text(c, 'FORM 10-Q', 960, 720, 64, INK)
    kk = back(clamp(k * 3 - 0.5))
    c.save(); c.translate(1260, 420); c.rotate(0.12); c.scale(max(kk, 0.01), max(kk, 0.01)); rr(c, -150, -80, 300, 160, 6); fs(c, rgb('#f4d35e'), 4)
    text(c, 'expected', 0, -20, 40, INK); text(c, 'by Dec 9', 0, 40, 54, RED); c.restore()


def mountain(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#f0f8ff')); cam(c, 1.0)
    poly(c, [(-200, 1100), (960, 120), (2100, 1100)]); fs(c, rgb('#8a9aaa'), 6)
    poly(c, [(760, 300), (960, 120), (1160, 300), (1060, 260), (960, 320), (860, 260)]); fs(c, (1, 1, 1), 4)
    line(c, 960, 120, 960, 30, 5); poly(c, [(960, 30), (1060, 55), (960, 80)]); fs(c, RED, 3)
    text(c, 'OCT RECORD', 1110, 60, 40, INK)
    y = lerp(160, 820, ease(clamp((k - 0.1) * 1.4))); x = 960 + (y - 120) * 0.95
    c.save(); c.translate(x, y); c.rotate(k * 12); P(c, gen(3, **SUIT), 0, 60, 0.5, mood='shocked'); c.restore()
    tag(c, 500, 500, '-42%', (k - 0.5) / 0.25, col='#ff8a7a', size=100)


def ice(c, k, tg):
    bg(c, '#e8f4ff', '#e8f4ff', '#b8c8d8', 880)
    cam(c, 1.0)
    rr(c, 660, 820, 600, 60, 10); fs(c, rgb('#8a95a3'), 5)
    melt = ease(clamp(k * 1.2))
    h = lerp(560, 320, melt); w = lerp(380, 300, melt)
    rr(c, 960 - w / 2, 820 - h, w, h, 30 + 60 * melt); fs(c, rgb('#cfe8ff'), 6)
    text(c, '$%.2fT' % lerp(5.88, 3.35, melt), 960, 820 - h / 2 + 30, 90, rgb('#2f5e8a'))
    c.save(); c.translate(960, 900); c.scale(1, 0.18); c.arc(0, 0, 200 + 300 * melt, 0, 2 * math.pi); c.restore(); fill(c, rgb('#9fd3ff'), 0.8)
    for j in range(6):
        t = (tg * 0.8 + j / 6) % 1; c.arc(780 + j * 70, 820 - h + 60 + 300 * t, 8, 0, 2 * math.pi); fill(c, rgb('#9fd3ff'), 1 - t)
    sun = glow(c, 1600, 200, 300, rgb('#ffd27a'), 0.8)
    if k > 0.6: tag(c, 1500, 600, '-$2.5T', (k - 0.6) / 0.25, col='#ff8a7a', size=90)


def globe_people(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#0b1030'), rgb('#1a2a5a'))
    for i in range(60): c.arc((i * 137) % 1920, (i * 71) % 1080, 2, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.7)
    cam(c, 1.0)
    rot = tg * 0.3
    c.arc(960, 560, 360, 0, 2 * math.pi); fs(c, rgb('#3a7ac8'), 6)
    for (dx, dy, r) in ((-120, -100, 120), (140, 60, 140), (-60, 180, 90)):
        x = 960 + dx * math.cos(rot) ; c.arc(x, 560 + dy, r * abs(math.cos(rot * 0.5)) + 20, 0, 2 * math.pi); fs(c, rgb('#7cbf4a'), 4)
    for i in range(16):
        a = i / 16 * 2 * math.pi + rot
        x, y = 960 + math.cos(a) * 430, 560 + math.sin(a) * 430
        P(c, gen(i), x, y + 40, 0.22, armL=2.4)
        if k > 0.3: rr(c, x + 10, y - 60, 60, 30, 4); fs(c, CASH, 2)
    tag(c, 960, 120, '~$300 PER PERSON ON EARTH', (k - 0.3) / 0.25, size=56)


def snowstorm(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#5a6a8a'), rgb('#a8b8d0')); cam(c, 1.0)
    for i in range(6):
        x = 100 + i * 320; h = 300 + (i % 3) * 120
        rr(c, x, 860 - h, 260, h, 8); fs(c, rgb('#d8dfe8'), 5)
        text(c, ('AI LAB', 'CHIPS', 'CLOUD', 'TECH', 'SERVERS', 'APPS')[i], x + 130, 860 - h + 60, 40, INK)
    c.rectangle(-500, 860, W + 1000, 400); fill(c, (0.96, 0.97, 1))
    snow(c, tg, 200)
    big(c, 'a chill over AI spending', 960, 160, 80, (1, 1, 1), clamp(k * 2))


def skiers(c, k, tg, a_=13.7, b_=37.0):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#8fd0f0'), rgb('#f0f8ff')); cam(c, 1.0)
    poly(c, [(-300, 200), (2200, 1080), (-300, 1080)]); fs(c, (0.96, 0.97, 1), 6)
    for j, (lab, v, col) in enumerate((('TECH FUND', a_, '#4f7cac'), ('NVIDIA', b_, '#c8312c'))):
        d = v / 40 * ease(clamp(k * 1.3 - j * 0.1))
        x = lerp(80, 1700, d); y = 200 + (x + 300) * 0.35 + j * 120
        c.save(); c.translate(x, y); c.rotate(0.33); P(c, gen(j + 1, shirt=col), 0, 0, 0.6, armL=1.2, armR=-1.2, mood='shocked' if j else 'worried'); c.restore()
        text(c, '%s  -%g%%' % (lab, v), x, y - 260, 44, rgb(col))
    big(c, 'Aug 31 -> Dec 4', 1500, 160, 60, INK)


def cracked_chair(c, k, tg, mode='load'):
    office(c, '#f2e8de', '#a08a7a')
    cam(c, 1.0)
    cr = clamp((k - 0.4) * 2) if mode == 'load' else 0
    ceo_chair(c, 960, 900, 1.15, crack=cr, rot=0.02 * math.sin(tg * 30) * cr)
    P(c, JENSEN, 960, 960, 0.95, mood='worried' if mode == 'load' else 'neutral')
    if mode == 'load':
        for j, lab in enumerate(('HEARINGS', 'INQUIRY', 'FILINGS', 'HEADLINES')):
            y = lerp(-200, 640 - j * 90, ease(clamp(k * 2.5 - j * 0.4)))
            rr(c, 1260, y, 300, 80, 8); fs(c, rgb(('#8a3b4c', '#4f7cac', '#6b5b95', '#e1a33a')[j]), 5); text(c, lab, 1410, y + 54, 36, (1, 1, 1))
        tag(c, 560, 300, 'THE ASSET = THE RISK', (k - 0.2) / 0.25, size=56)
    else:
        tag(c, 960, 260, 'KEY PERSON RISK', (k - 0.1) / 0.25, size=70)


def chairs_hall(c, k, tg):
    bg(c, '#f2efe8', '#f2efe8', '#d9cfbf', 860)
    cam(c, 1.0)
    for i, (lab, yr) in enumerate((('HP', '2010'), ('INTEL', '2018'), ('APPLE', '1985'), ('NVIDIA', '2026'))):
        x = 300 + i * 440; a = clamp(k * 3 - i * 0.5)
        glow(c, x, 300, 260, (1, 1, 0.9), 0.5 * a)
        rr(c, x - 150, 760, 300, 100, 8); fs(c, rgb('#e9e4da'), 5, a)
        ceo_chair(c, x, 760, 0.7, a=a, plate=lab)
        text(c, yr, x, 820, 44, INK, a=a)
    big(c, 'the hall of empty chairs', 960, 150, 70, INK, clamp(k * 2))


def company_room(c, k, tg, sign='HP', month='AUG', year='2010', mode='receipts'):
    office(c, '#efe6d6', '#9a7a5a')
    cam(c, 0.85); rr(c, 760, 110, 400, 120, 10); fs(c, (1, 1, 1), 5); text(c, sign, 960, 195, 80, rgb('#2f5e8a'))
    calendar(c, 1500, 330, month, year[2:], 0.8)
    cam(c, 1.0)
    rr(c, 260, 680, 1400, 70, 8); fs(c, rgb('#6b4128'), 6)
    if mode == 'receipts':
        ceo_chair(c, 960, 880, 1.0, glowk=0.5)
        for j in range(8):
            t = (k * 1.2 + j / 8) % 1
            c.save(); c.translate(500 + j * 120, 200 + 500 * t); c.rotate(t * 4 + j)
            rr(c, -40, -60, 80, 120, 4); fs(c, (1, 1, 1), 3, 1 - t * 0.5); c.restore()
        stamp(c, 960, 440, 'INACCURATE EXPENSES', (k - 0.4) / 0.25, size=50, rot=-0.08)
    elif mode == 'empty':
        ceo_chair(c, 960, 880, 1.0, glowk=0.7, rot=0.0)
        stamp(c, 960, 440, 'RESIGNED', (k - 0.4) / 0.25, size=90, rot=-0.08)
    elif mode == 'cfo':
        ceo_chair(c, 960, 880, 1.0)
        x = lerp(-100, 960, ease(k * 1.4))
        P(c, gen(2, **SUIT, glasses=True), x, 960, 1.0, walk=1 if k < 0.65 else 0, armR=1.2)
        rr(c, x + 40, 760, 90, 110, 8); fs(c, rgb('#2a2d34'), 3); text(c, '123', x + 85, 830, 30, rgb('#7fe08a'))
        tag(c, 1400, 360, 'FINANCE CHIEF -> CEO', (k - 0.4) / 0.25, size=50)
    elif mode == 'engineer':
        x = lerp(-100, 960, ease(k * 1.4))
        ceo_chair(c, 960, 880, 1.0)
        P(c, gen(4, shirt='#f2f2f2', hat='hardhat'), x, 960, 1.0, walk=1 if k < 0.65 else 0)
        tag(c, 1400, 360, 'AN ENGINEER, 2021', (k - 0.4) / 0.25, size=50)


def conveyor(c, k, tg, slip=True, label=None):
    bg(c, '#e6eee6', '#e6eee6', '#8a9a8a', 860)
    cam(c, 0.85)
    for i in range(4): rr(c, 160 + i * 440, 160, 300, 200, 8); fs(c, rgb('#cfdccf'), 4)
    cam(c, 1.0)
    rr(c, 160, 640, 1600, 50, 25); fs(c, rgb('#3a3a40'), 6)
    for i in range(16): c.arc(200 + i * 100, 665, 18, 0, 2 * math.pi); fs(c, rgb('#9a9a9a'), 3)
    for i in range(8):
        x = (tg * 220 + i * 240) % 1900
        if slip and x > 1500:
            y = 560 + (x - 1500) ** 1.4 * 0.08; c.save(); c.translate(x, y); c.rotate((x - 1500) * 0.01); rr(c, -60, -40, 120, 80, 8); fs(c, GREEN, 4); c.restore()
        else:
            rr(c, x - 60, 560, 120, 80, 8); fs(c, GREEN, 4); text(c, 'NEXT' if slip else 'GPU', x, 612, 30, INK)
    if slip: tag(c, 1550, 300, 'SLIPPING', (k - 0.2) / 0.25, col='#ff8a7a', size=60)
    else:
        for i in range(3): P(c, gen(i + 2, hat='hardhat'), 400 + i * 500, 1000, 0.9, armR=1.0 + 0.3 * math.sin(tg * 6 + i), mood='happy')
    if label: big(c, label, 960, 900, 60, INK, clamp(k * 2))


def apple_scene(c, k, tg, mode='twice'):
    bg(c, '#f6eee2', '#f6eee2', '#c9b38a', 860)
    cam(c, 1.0)
    if mode == 'twice':
        rr(c, 810, 640, 300, 220, 8); fs(c, rgb('#e9e4da'), 5)
        c.arc(960, 520, 110, 0, 2 * math.pi); fs(c, rgb('#c8312c'), 6); line(c, 960, 410, 980, 360, 8, rgb('#5a3d2b'))
        for j, x in enumerate((460, 1460)): ceo_chair(c, x, 860, 0.8, a=clamp(k * 3 - j), plate=('1985', '2011')[j])
        big(c, 'x2', 1240, 360, 110, RED, clamp(k * 3 - 1.2))
    elif mode == 'out':
        rr(c, 1300, 260, 360, 600, 8); fs(c, rgb('#5a3d2b'), 6)
        x = lerp(700, 1480, ease(clamp(k * 1.3)))
        P(c, gen(4, shirt='#1b1b1e', glasses=True, style='bald', hair='#3a3a3a'), x, 1000, 1.0, walk=1, mood='worried')
        rr(c, x + 30, 820, 140, 90, 6); fs(c, rgb('#c9a46a'), 4)
        lower_label(c, 'STEVE JOBS - 1985', clamp(k * 3))
    elif mode == 'rot':
        c.arc(700, 560, 180, 0, 2 * math.pi); fs(c, rgb('#8a5a3a') if k < 0.5 else rgb('#c8312c'), 6)
        if k < 0.5:
            c.arc(640, 520, 40, 0, 2 * math.pi); fill(c, rgb('#5a3a2a'))
            line(c, 760, 500, 820, 470 + 10 * math.sin(tg * 9), 14, rgb('#f2a0b0'))
            big(c, 'close to broke', 700, 860, 60, RED)
        else:
            ceo_chair(c, 1300, 860, 0.9, glowk=0.8, plate='JOBS')
            big(c, '1997: back', 1300, 300, 80, rgb('#2e7d5b'))
    elif mode == 'baton':
        c.rectangle(-500, 860, W + 1000, 300); fill(c, rgb('#c8784a'))
        x1 = lerp(200, 900, ease(clamp(k * 1.4))); x2 = lerp(1100, 1700, ease(clamp(k * 1.4 - 0.4)))
        P(c, gen(4, shirt='#1b1b1e', glasses=True, style='bald', hair='#3a3a3a'), x1, 1000, 1.0, walk=1, armR=1.6)
        P(c, gen(0, shirt='#2f5e8a', style='short', hair='#9a9a9a', glasses=True), x2, 1000, 1.0, walk=1 if k > 0.4 else 0, armL=1.6, flip=False)
        bx = x1 + 80 if k < 0.45 else x2 - 70
        rr(c, bx - 10, 800, 20, 80, 6); fs(c, GOLD, 3)
        lower_label(c, 'STEVE JOBS -> TIM COOK, 2011', clamp(k * 3))
        tag(c, 1500, 260, 'PLANNED HANDOVER', (k - 0.4) / 0.25, size=56)
    elif mode == 'grow':
        g = 0.2 + 0.8 * ease(clamp(k * 1.4))
        c.rectangle(940, 860 - 520 * g, 40, 520 * g); fs(c, rgb('#6b4a2e'), 5)
        c.arc(960, 860 - 520 * g, 360 * g, 0, 2 * math.pi); fs(c, rgb('#3d8a3a'), 6)
        for j in range(int(30 * g)):
            x = 960 + math.cos(j * 2.1) * 260 * g; y = 860 - 520 * g + math.sin(j * 1.3) * 240 * g
            c.arc(x, y, 18, 0, 2 * math.pi); fs(c, rgb('#c8312c'), 3)
        v = lerp(350, 5000, ease(clamp(k * 1.4)))
        text(c, ('$%dB' % v) if v < 1000 else ('$%.1fT' % (v / 1000)), 1560, 300, 90, rgb('#2e7d5b'))
        text(c, '2011 -> 2026', 1560, 380, 46, INK)


def football(c, k, tg, mode='star'):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#1a2a4a'), rgb('#3a5a8a'))
    for i in range(4): glow(c, 200 + i * 520, 80, 300, (1, 1, 0.9), 0.4)
    cam(c, 1.0)
    c.rectangle(-500, 520, W + 1000, 800); fill(c, rgb('#2f8a3a'))
    for i in range(8): c.rectangle(-300 + i * 340, 520, 170, 800); fill(c, rgb('#2a7e34'))
    if mode == 'star':
        P(c, gen(3, shirt='#c8312c', pants='#f2f2f2'), 760, 1000, 1.05, armL=2.4, mood='happy')
        for j, s in enumerate(('CAPTAIN', 'COACH', 'PENALTIES')):
            a = clamp(k * 3.5 - j * 0.8)
            rr(c, 900, 600 + j * 80, 260, 64, 10); fs(c, rgb('#f4d35e'), 3, a); text(c, s, 1030, 645 + j * 80, 36, INK, a=a)
    else:
        rr(c, 1200, 840, 600, 90, 12); fs(c, rgb('#5a3d2b'), 5); text(c, 'BENCH', 1500, 900, 44, (1, 1, 1))
        bx = lerp(300, 1100, ease(k)); c.arc(bx, 980, 30, 0, 2 * math.pi); fs(c, (1, 1, 1), 4)
        for i in range(4): P(c, gen(i, shirt='#2f5e8a'), 300 + i * 200, 1000, 0.8, mood='worried')
        big(c, 'nobody on the bench', 960, 300, 80, (1, 1, 1), clamp(k * 2.5 - 0.8))


def factory(c, k, tg, trucks=False):
    conveyor(c, k, tg, slip=False)
    if trucks:
        cam(c, 1.0)
        for i in range(3):
            x = (tg * 250 + i * 700) % 2400 - 300
            rr(c, x - 160, 860, 320, 140, 10); fs(c, rgb('#f2f2f2'), 5); rr(c, x + 160, 900, 100, 100, 10); fs(c, rgb('#2f5e8a'), 5)
            text(c, 'CHIPS', x, 945, 40, rgb('#4a7a00'))
            for dx in (-100, 100, 200): c.arc(x + dx, 1010, 26, 0, 2 * math.pi); fs(c, rgb('#2a2a2a'), 4)
        for j, s in enumerate(('record quarter', 'bigger forecast', '42,000 people')):
            a = clamp(k * 3.5 - j * 0.8); rr(c, 160 + j * 560, 120, 480, 80, 12); fs(c, rgb('#7fe08a'), 4, a); text(c, s, 400 + j * 560, 175, 40, INK, a=a)


def price_cross(c, k, tg):
    bg(c, '#f2efe8', '#f2efe8', '#d9cfbf', 860)
    cam(c, 1.0)
    rr(c, 560, 400, 360, 260, 16); fs(c, GREEN, 6); text(c, "THIS QUARTER'S CHIPS", 740, 540, 36, INK, maxw=340)
    a = clamp(k * 3 - 0.6); line(c, 540, 380, 940, 680, 14, RED, a); line(c, 940, 380, 540, 680, 14, RED, a)
    kk = back(clamp(k * 2.5 - 1.2))
    c.save(); c.translate(1340, 520); c.scale(max(kk, 0.01), max(kk, 0.01)); rr(c, -230, -150, 460, 300, 20); fs(c, rgb('#f4d35e'), 6)
    text(c, 'THE NEXT', 0, -30, 70, INK); text(c, 'BIG DECISION', 0, 60, 60, INK); c.restore()


def fork_road(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#f0f8ff')); cam(c, 1.0)
    c.rectangle(-500, 640, W + 1000, 500); fill(c, rgb('#7cbf4a'))
    poly(c, [(860, 1100), (1060, 1100), (980, 640), (940, 640)]); fill(c, rgb('#c9b38a'))
    poly(c, [(940, 700), (980, 700), (500, 640), (440, 640)]); fill(c, rgb('#c9b38a'))
    poly(c, [(940, 700), (980, 700), (1480, 640), (1420, 640)]); fill(c, rgb('#c9b38a'))
    rr(c, 950, 360, 20, 420, 4); fs(c, rgb('#8a5a3a'), 4)
    for j, (s, sd) in enumerate((('?', -1), ('?', 1))):
        c.save(); c.translate(960, 420 + j * 90); poly(c, [(0, -30), (sd * 240, -30), (sd * 280, 0), (sd * 240, 30), (0, 30)]); fs(c, (1, 1, 1), 4)
        text(c, s, sd * 140, 20, 60, RED); c.restore()
    ceo_chair(c, 960, 1000, 0.6, glowk=0.6 * clamp(k * 2))
