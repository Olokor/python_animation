"""
buffett_scenes.py - action scenes for "Warren Buffett's worst investment" (MindScope).
Each scene is f(c, k, tg, **kw); k = 0..1 progress through the spoken line.
Layout zones (keep them so nothing covers anything else):
  faces live at y 560-760 when feet are at y 1000 (s 1.0-1.2); tags/labels go ABOVE y 420 or in an empty side column.
"""
import math
import numpy as np
import engine as E
from engine import *
from lively import *

WARREN = dict(skin='#f2d2b6', shirt='#f2f2f2', jacket='#2f3542', tie='#c8312c', hair='#eeeeee', style='slick', glasses=True)
KIDW = dict(skin='#f2d2b6', shirt='#4f7cac', hair='#8a5a3a', style='short', pants='#3a3a46')
YOUNGW = dict(skin='#f2d2b6', shirt='#f2f2f2', jacket='#3a3f4a', tie='#2f5e8a', hair='#7a5a3a', style='slick', glasses=True)
MUNGER = dict(skin='#f0cfb0', shirt='#f2f2f2', jacket='#3a3a40', tie='#5a3a2a', hair='#d8d8d8', style='bald', glasses=True)
ABEL = dict(skin='#f2d2b6', shirt='#dfe6ee', jacket='#2b2f3a', tie='#2f5e8a', hair='#8a7a6a', style='bald', glasses=True)
STANTON = dict(skin='#f0cfb0', shirt='#f2f2f2', jacket='#1d1d22', tie='#1d1d22', hair='#9a9a9a', style='slick', hat='tophat')
SNOW = (0.97, 0.98, 1.0)


def money(v):
    if v >= 1e12: return '$%.2f trillion' % (v / 1e12)
    if v >= 1e9: return '$%.1f billion' % (v / 1e9)
    if v >= 1e6: return '$%.1f million' % (v / 1e6)
    return '$' + '{:,.0f}'.format(v)


def snowball(c, x, y, r, a=1.0, spin=0.0, label=None):
    c.arc(x, y - r, r, 0, 2 * math.pi); fs(c, SNOW, 6, a)
    for j in range(7):
        ang = spin + j * 0.9
        c.arc(x + math.cos(ang) * r * 0.6, y - r + math.sin(ang) * r * 0.55, r * 0.12, 0, 2 * math.pi); fill(c, rgb('#d9e4f0'), a)
    if label: text(c, label, x, y - r + r * 0.15, max(28, r * 0.32), rgb('#2f5e8a'), a=a, maxw=r * 1.6)


def snow_hill(c, tg, dusk=True):
    cam(c, 0.6)
    vgrad(c, -500, -400, W + 1000, H + 800, rgb('#3a3a7a') if dusk else rgb('#7ec0ee'), rgb('#f6a96a') if dusk else rgb('#e6f4ff'))
    if dusk: glow(c, 1500, 640, 420, rgb('#ffe9a8'), 0.7); c.arc(1500, 700, 110, 0, 2 * math.pi); fill(c, rgb('#ffd27a'))
    for i in range(3):
        x = (tg * 60 + i * 600) % 2600 - 300
        c.move_to(x, 220 + i * 40); c.curve_to(x + 15, 205 + i * 40, x + 25, 205 + i * 40, x + 35, 220 + i * 40)
        c.curve_to(x + 45, 205 + i * 40, x + 55, 205 + i * 40, x + 70, 220 + i * 40); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    cam(c, 0.8)
    for i in range(6): poly(c, [(-300 + i * 420, 860), (-100 + i * 420, 560 - (i % 3) * 60), (100 + i * 420, 860)]); fs(c, rgb('#b8c8e8'), 4)
    cam(c, 1.0)
    poly(c, [(-500, 980), (900, 700), (2400, 1250), (-500, 1250)]); fs(c, SNOW, 6)
    snow(c, tg, 60)


def hero(c, k, tg):
    """the hook hero shot: Warren standing proud on a giant snowball at sunset"""
    snow_hill(c, tg)
    snowball(c, 960, 900, 230, spin=0.0)
    P(c, WARREN, 960, 450, 1.0, armL=2.3, armR=2.3, mood='happy')
    lower_label(c, 'WARREN BUFFETT, 1930 - 2026', clamp(k * 3))


def snow_roll(c, k, tg, y0=1965, y1=2025, v0=1000, v1=61e6, label='$'):
    snow_hill(c, tg, dusk=False)
    t = ease(clamp(k * 1.2))
    x = lerp(160, 1500, t); y = lerp(760, 1130, t) - 60
    r = lerp(40, 300, t ** 1.6)
    snowball(c, x, y + r * 0.2, r, spin=t * 12)
    yr = int(lerp(y0, y1, t)); v = v0 * (v1 / v0) ** t
    rr(c, 120, 120, 300, 110, 14); fs(c, rgb('#1d1b3a'), 5); text(c, str(yr), 270, 200, 80, (1, 1, 1))
    s = money(v)
    rr(c, 1260, 120, 560, 110, 14); fs(c, (1, 1, 1), 5); text(c, s, 1540, 200, 70, rgb('#2e7d5b'), maxw=520)


def snow_two(c, k, tg):
    snow_hill(c, tg, dusk=False)
    t = ease(clamp(k * 1.3))
    for j, (rate, col, lab, val) in enumerate(((0.197, '#2e7d5b', 'BERKSHIRE 19.7%', 61e6), (0.105, '#c8312c', 'S&P 500 10.5%', 461610))):
        g = (1 + rate) ** (61 * t)
        r = 30 + 14 * math.log(g + 1)
        x = lerp(200, 1450, t) - j * 40; y = lerp(760, 1110, t) - 40 + j * 40
        snowball(c, x - j * 380 * t, y, r, spin=t * 10)
        text(c, lab, 160, 170 + j * 80, 64, rgb(col), align='l')
        text(c, '$%s' % ('{:,.0f}'.format(1000 * g) if 1000 * g < 1e6 else '%.0fM' % (1000 * g / 1e6)), 1760, 170 + j * 80, 70, rgb(col), align='r')
    text(c, 'same $1,000, invested in 1965', 960, 360, 46, INK)


def snow_bottom(c, k, tg, who='abel'):
    snow_hill(c, tg)
    snowball(c, 1300, 1060, 360)
    text(c, '$1.2 TRILLION', 1300, 780, 80, rgb('#2f5e8a'))
    if who == 'abel':
        P(c, ABEL, lerp(300, 640, ease(clamp(k * 2))), 1060, 1.0, walk=1 if k < 0.5 else 0, armR=1.6, armL=1.4)
        tag(c, 480, 200, 'GREG ABEL - CEO SINCE JAN 1, 2026', (k - 0.05) / 0.25, size=44)
    else:
        for j, x in enumerate((360, 560)):
            P(c, gen(j + 1, **SUIT), x, 1060, 0.95, armR=1.6, armL=1.4, seed=j)


def broker(c, k, tg, mode='buy'):
    bg(c, '#e9dcc3', '#e9dcc3', '#8a6a4a', 860)
    cam(c, 0.85)
    rr(c, 260, 120, 1400, 260, 14); fs(c, rgb('#1d1b3a'), 6)
    text(c, 'CITIES SERVICE PREFERRED', 960, 200, 56, rgb('#f4d35e'))
    path = {'buy': (38, 38), 'drop': (38, 27), 'sell': (27, 40), 'regret': (40, 202)}[mode]
    v = lerp(path[0], path[1], ease(clamp(k * 1.5)))
    text(c, '$%.0f' % v, 960, 330, 110, rgb('#7fe08a') if path[1] >= path[0] else rgb('#ff6b5a'))
    cam(c, 1.0)
    rr(c, 1080, 560, 600, 300, 12); fs(c, rgb('#8a5a3a'), 6); c.rectangle(1120, 600, 520, 120); fill(c, rgb('#cfe8ff'))
    P(c, gen(5, **SUIT), 1380, 860, 0.8, flip=True, seed=1)
    kidmood = {'buy': 'happy', 'drop': 'worried', 'sell': 'happy', 'regret': 'shocked'}[mode]
    P(c, KIDW, 640, 1000, 0.72, mood=kidmood, armR=1.6 if mode in ('buy', 'sell') else 0.2, armL=2.4 if mode == 'regret' else 0.2)
    P(c, dict(KIDW, hair='#5a3a2a', style='bob', shirt='#c8312c'), 420, 1000, 0.68, mood='angry' if mode == 'drop' else 'neutral', seed=2)
    lab = {'buy': ('AGE 11', '3 shares x $38'), 'drop': ('-29%', 'sister not happy'), 'sell': ('SOLD AT $40', '+$5 profit'),
           'regret': ('THEN: $202', 'lesson: patience')}[mode]
    tag(c, 330, 470, lab[0], (k - 0.2) / 0.25, size=60, col='#f4d35e' if mode != 'drop' else '#ff8a7a')
    text(c, lab[1], 760, 520, 46, INK, a=clamp(k * 3 - 1))


def paper_route(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#f0f8ff')); cam(c, 1.0)
    c.rectangle(-500, 780, W + 1000, 500); fill(c, rgb('#8a8a8a')); c.rectangle(-500, 740, W + 1000, 40); fill(c, rgb('#cfcfcf'))
    for i in range(5):
        x = 80 + i * 400 - (tg * 120) % 400
        rr(c, x, 420, 300, 320, 6); fs(c, rgb(('#e9c46a', '#f4a261', '#9fd3c7', '#e8a0a0', '#cdb4db')[i]), 5)
        poly(c, [(x - 20, 430), (x + 150, 320), (x + 320, 430)]); fs(c, rgb('#8a3b2c'), 5)
        rr(c, x + 120, 600, 70, 140, 4); fs(c, rgb('#6b4128'), 4)
    bx = 700 + 30 * math.sin(tg * 3)
    for wx in (bx - 90, bx + 90): c.arc(wx, 940, 60, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    line(c, bx - 90, 940, bx + 90, 940, 8); line(c, bx, 940, bx - 10, 860, 8)
    P(c, KIDW, bx, 940, 0.62, armR=1.8 + 0.6 * math.sin(tg * 6))
    for j in range(4):
        t = (tg * 0.9 + j / 4) % 1
        c.save(); c.translate(bx + 40 + t * 600, 760 - 300 * t + 500 * t * t); c.rotate(t * 8)
        rr(c, -30, -12, 60, 24, 6); fs(c, (1, 1, 1), 3); c.restore()
    rr(c, 1280, 120, 520, 120, 14); fs(c, rgb('#1d1b3a'), 5); text(c, '$175 a month', 1540, 205, 66, rgb('#7fe08a'))
    tag(c, 300, 200, 'TEENAGER', (k - 0.1) / 0.25, size=56)


def farm_pinball(c, k, tg, mode='farm'):
    if mode == 'farm':
        cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#fff4d8')); cam(c, 1.0)
        c.rectangle(-500, 640, W + 1000, 600); fill(c, rgb('#d8b84a'))
        for j in range(10): line(c, -500, 680 + j * 50, W + 500, 680 + j * 50, 4, rgb('#b8983a'))
        rr(c, 1300, 380, 300, 260, 6); fs(c, rgb('#c8312c'), 6); poly(c, [(1280, 390), (1450, 260), (1620, 390)]); fs(c, rgb('#8a3b2c'), 5)
        P(c, dict(KIDW, hat='cowboy'), 700, 1000, 0.75, armL=2.2, mood='happy')
        rr(c, 820, 560, 300, 140, 10); fs(c, (1, 1, 1), 5); text(c, '40 ACRES', 970, 620, 50, INK); text(c, '$1,200', 970, 680, 54, rgb('#2e7d5b'))
        tag(c, 300, 200, 'AGE 14', (k - 0.1) / 0.25, size=56)
    else:
        bg(c, '#f2e2c0', '#f2e2c0', '#8a6a4a', 860)
        cam(c, 1.0)
        rr(c, 200, 300, 160, 460, 10); fs(c, rgb('#c8312c'), 5)
        for j in range(8): line(c, 210, 320 + j * 55, 350, 345 + j * 55, 10, (1, 1, 1))
        rr(c, 760, 360, 420, 480, 20); fs(c, rgb('#2f5e8a'), 6); c.rectangle(800, 400, 340, 240); fill(c, rgb('#0b1016'))
        for j in range(5): c.arc(840 + ((tg * 200 + j * 70) % 260), 440 + j * 40, 10, 0, 2 * math.pi); fill(c, rgb('#f4d35e'))
        text(c, 'PINBALL', 970, 720, 56, (1, 1, 1))
        n = 1 + int(2.99 * clamp(k * 1.5))
        for j in range(n - 1): rr(c, 1300 + j * 180, 520, 140, 320, 16); fs(c, rgb('#2f5e8a'), 5)
        P(c, KIDW, 560, 1000, 0.78, mood='happy', armR=1.4)
        tag(c, 1480, 260, 'SOLD FOR $1,200', (k - 0.5) / 0.25, size=56)


def partnership(c, k, tg):
    office(c, '#efe6d6', '#9a7a5a', clock_h=10)
    cam(c, 1.0)
    rr(c, 300, 660, 1000, 70, 8); fs(c, rgb('#6b4128'), 6)
    P(c, YOUNGW, 800, 1000, 1.05, armR=1.2, mood='happy')
    for j in range(6):
        x = 1280 + (j % 3) * 170; y = 1000 - (j // 3) * 70
        if k * 3 > j * 0.4: P(c, gen(j + 2), x, y, 0.62, seed=j, armR=1.4)
    rr(c, 460, 200, 680, 170, 14); fs(c, (1, 1, 1), 5)
    text(c, 'BUFFETT PARTNERSHIP, 1956', 800, 270, 46, INK, maxw=640); text(c, 'money from family and friends', 800, 335, 44, rgb('#2e7d5b'), a=clamp(k * 2 - 0.4))
    tag(c, 1560, 260, 'AGE 25', (k - 0.1) / 0.25, size=56)


def mill(c, k, tg, mode='buy'):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#8a9aaa'), rgb('#d8dfe6')); cam(c, 1.0)
    c.rectangle(-500, 860, W + 1000, 400); fill(c, rgb('#6a6a6a'))
    rr(c, 360, 300, 1200, 560, 6); fs(c, rgb('#a84a3a'), 6)
    for i in range(6):
        for j in range(3): rr(c, 410 + i * 190, 360 + j * 150, 120, 100, 4); fs(c, rgb('#2a2d34') if (i + j) % 3 else rgb('#5a6070'), 3)
    rr(c, 1440, 60, 90, 260, 4); fs(c, rgb('#7a3a2a'), 5)
    for j in range(4):
        t = (tg * 0.4 + j / 4) % 1; c.arc(1485 + 80 * t, 40 - 200 * t, 30 + 40 * t, 0, 2 * math.pi); fill(c, rgb('#9a9a9a'), 0.6 * (1 - t))
    rr(c, 560, 230, 800, 90, 10); fs(c, (1, 1, 1), 5); text(c, 'BERKSHIRE HATHAWAY TEXTILES', 960, 292, 48, INK, maxw=760)
    if mode == 'buy':
        P(c, YOUNGW, 300, 1040, 1.0, armR=1.6, mood='angry')
        for j in range(int(12 * clamp(k * 1.3))):
            rr(c, 420 + (j % 6) * 40, 900 - (j // 6) * 30 - j * 4, 120, 26, 4); fs(c, rgb('#e8d6b0'), 3)
        tag(c, 1300, 140, 'BUYING CONTROL', (k - 0.3) / 0.25, size=56)
    elif mode == 'fire':
        P(c, STANTON, lerp(960, 2100, ease(clamp(k * 1.2))), 1040, 1.0, walk=1, mood='angry', flip=False)
        P(c, YOUNGW, 520, 1040, 1.0, armR=2.4, mood='happy')
        lower_label(c, 'SEABURY STANTON, MILL BOSS - OUT, 1965', clamp(k * 3))
    elif mode == 'dying':
        for j in range(3):
            t = (tg * 0.5 + j / 3) % 1
            c.save(); c.translate(600 + j * 360, 860 - 400 * t); c.rotate(t * 3); rr(c, -60, -30, 120, 60, 8); fs(c, CASH, 3, 1 - t); c.restore()
        tag(c, 960, 140, 'LOSING MONEY FOR 20 YEARS', (k - 0.2) / 0.25, col='#ff8a7a', size=50)
    elif mode == 'blunder':
        c.rectangle(-500, -400, W + 1000, H + 800); c.set_source_rgba(0.05, 0.05, 0.08, 0.55 * clamp(k * 3)); c.fill()
        rr(c, 460, 440, 1000, 220, 20); fs(c, (1, 1, 1), 6, clamp(k * 3 - 0.6))
        stamp(c, 960, 560, '$200 BILLION BLUNDER', (k - 0.3) / 0.25, size=80, rot=-0.08)
        lower_label(c, 'HIS OWN ESTIMATE, CNBC, 2010', clamp(k * 3 - 0.6))


def letters(c, k, tg):
    office(c, '#f2ece2', '#a08a70')
    cam(c, 1.0)
    rr(c, 200, 620, 760, 70, 8); fs(c, rgb('#6b4128'), 6)
    c.save(); c.translate(520, 400); c.rotate(-0.04); rr(c, -230, -150, 460, 280, 8); fs(c, (1, 1, 1), 5)
    text(c, 'HANDSHAKE DEAL', 0, -80, 44, INK); text(c, '$11.50', 0, 40, 110, rgb('#2e7d5b')); c.restore()
    kk = ease(clamp(k * 2 - 0.4))
    c.save(); c.translate(lerp(2200, 1380, kk), 400); c.rotate(0.05); rr(c, -230, -150, 460, 280, 8); fs(c, rgb('#f3ead2'), 5)
    text(c, 'OFFICIAL LETTER', 0, -80, 44, INK); text(c, '$11 3/8', 0, 40, 110, RED); c.restore()
    if k > 0.6: tag(c, 960, 130, '12.5 CENTS LESS', (k - 0.6) / 0.25, col='#ff8a7a', size=60)
    P(c, YOUNGW, 1500, 1000, 1.05, flip=True, mood='angry' if k > 0.6 else 'neutral')
    if k > 0.7:
        for j in range(5):
            t = (tg * 1.5 + j / 5) % 1; c.arc(1500 + math.sin(j * 2) * 50, 560 - 200 * t, 18 + 20 * t, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.7 * (1 - t))


def umbrella(c, k, tg, mode='pay'):
    rainy = mode == 'rain'
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#5a6a8a') if rainy else rgb('#8fd0f0'), rgb('#a8b8d0') if rainy else rgb('#f0f8ff')); cam(c, 1.0)
    if not rainy: glow(c, 1600, 180, 260, rgb('#ffe9a8'), 0.8); c.arc(1600, 180, 90, 0, 2 * math.pi); fill(c, rgb('#ffd27a'))
    c.rectangle(-500, 820, W + 1000, 400); fill(c, rgb('#9aa3ad'))
    rr(c, 260, 360, 640, 460, 10); fs(c, rgb('#f2e2c0'), 6); poly(c, [(230, 380), (580, 240), (930, 380)]); fs(c, rgb('#2f5e8a'), 6)
    text(c, 'INSURANCE', 580, 340, 50, (1, 1, 1))
    lvl = clamp(k * 1.3) if mode == 'pay' else (1.0 if mode in ('invest', 'rain') else 0.3)
    rr(c, 640, 560, 200, 240, 10); fs(c, rgb('#e6f4ff'), 5); c.rectangle(646, 800 - 230 * lvl, 188, 230 * lvl - 6); fill(c, CASH)
    text(c, 'FLOAT', 740, 540, 44, INK)
    if mode == 'pay':
        for j in range(4):
            x = 1100 + j * 200 - 400 * ((k * 1.5 + j * 0.25) % 1)
            P(c, gen(j + 1), x, 1020, 0.8, walk=1, armR=1.5, seed=j)
        tag(c, 1450, 260, 'PAY NOW', (k - 0.15) / 0.25, size=60)
    elif mode == 'invest':
        P(c, YOUNGW, 400, 1020, 1.0, armR=1.4, mood='happy')
        for j in range(4):
            t = (tg * 0.8 + j / 4) % 1
            rr(c, lerp(840, 1500, t), 640 - 200 * math.sin(math.pi * t), 80, 40, 6); fs(c, CASH, 3)
        rr(c, 1440, 480, 320, 320, 10); fs(c, rgb('#c9a46a'), 5); text(c, 'STOCKS', 1600, 660, 56, INK)
        tag(c, 1450, 260, 'INVEST IT MEANWHILE', (k - 0.15) / 0.25, size=50)
    elif mode == 'rain':
        rain(c, tg, 200, a=0.5)
        for j in range(3): P(c, gen(j + 4), 1200 + j * 200, 1020, 0.8, armR=1.5, mood='worried', seed=j)
        tag(c, 1450, 260, 'CLAIMS: LATER', (k - 0.15) / 0.25, size=60)


def float_growth(c, k, tg, grow=True):
    bg(c, '#e6f0e6', '#e6f0e6', '#9ab09a', 900)
    cam(c, 1.0)
    t = ease(clamp(k * 1.2)) if grow else 0.0
    v = 20e6 * (178.5e9 / 20e6) ** t
    h = 40 + 640 * t
    rr(c, 820, 880 - h, 280, h, 12); fs(c, CASH, 6)
    text(c, '$%s' % ('%.0fM' % (v / 1e6) if v < 1e9 else '%.1fB' % (v / 1e9)), 960, 860 - h - 20, 80, rgb('#2e7d5b'))
    text(c, '%d' % int(lerp(1967, 2026, t)), 960, 960, 60, INK)
    rr(c, 160, 160, 520, 200, 14); fs(c, (1, 1, 1), 5)
    text(c, '1967: bought an insurer', 420, 240, 44, INK, maxw=480); text(c, 'for $8.6 million', 420, 310, 52, rgb('#2e7d5b'))
    if grow: tag(c, 1500, 260, 'FLOAT, SEPT 2026', (k - 0.6) / 0.25, size=50)


def candy(c, k, tg):
    bg(c, '#fbe0e6', '#fbe0e6', '#c98a96', 860)
    cam(c, 0.85)
    for j in range(3):
        c.rectangle(240, 180 + j * 150, 1440, 18); fill(c, rgb('#8a5a3a'))
        for i in range(9): rr(c, 270 + i * 155, 90 + j * 150, 120, 90, 10); fs(c, rgb(('#e8a0b0', '#f2f2f2', '#8a5a3a')[(i + j) % 3]), 3)
    cam(c, 1.0)
    rr(c, 260, 520, 1400, 170, 10); fs(c, (1, 1, 1), 6)
    yr = int(lerp(1972, 2025, ease(clamp(k * 1.3))))
    price = 1.95 * (1.065 ** (yr - 1972))
    text(c, 'CANDY SHOP, %d' % yr, 960, 590, 56, INK)
    for j in range(4): P(c, gen(j + 2), 380 + j * 220, 1020, 0.85, armR=1.8, mood='happy', seed=j)
    P(c, WARREN, 1500, 1020, 1.0, flip=True, mood='happy')
    tag(c, 1500, 440, 'BOUGHT: $25M, 1972', (k - 0.1) / 0.25, size=46)
    text(c, 'price up every year...', 960, 660, 44, INK, a=clamp(k * 3 - 1))


def cheque(c, k, tg, amount='$2 BILLION+', title='PRETAX PROFIT, SO FAR', payee='BERKSHIRE'):
    bg(c, '#e8f0e0', '#e8f0e0', '#a8b8a0', 880)
    cam(c, 1.0)
    kk = back(clamp(k * 2))
    c.save(); c.translate(960, 480); c.rotate(-0.04); c.scale(max(kk, 1e-3), max(kk, 1e-3))
    rr(c, -520, -220, 1040, 440, 16); fs(c, rgb('#e6f4e6'), 6)
    text(c, 'PAY TO: ' + payee, -470, -130, 44, INK, align='l'); text(c, amount, 0, 40, 130, rgb('#2e7d5b'), maxw=940)
    text(c, title, 0, 150, 42, INK, maxw=940); line(c, 120, 180, 460, 180, 3); c.restore()


def soda(c, k, tg):
    bg(c, '#fde8e0', '#fde8e0', '#c98a7a', 880)
    cam(c, 1.0)
    for i in range(5):
        x = 380 + i * 160
        rr(c, x - 50, 400, 100, 240, 20); fs(c, rgb('#c8312c'), 5); c.rectangle(x - 50, 470, 100, 40); fill(c, (1, 1, 1))
    text(c, 'COLA, BOUGHT 1988: $1.3B', 700, 320, 50, INK)
    v = lerp(75, 816, ease(clamp(k * 1.4)))
    rr(c, 1160, 380, 560, 300, 14); fs(c, rgb('#1d1b3a'), 6)
    text(c, 'YEARLY DIVIDEND', 1440, 450, 40, (1, 1, 1)); text(c, '$%dM' % v, 1440, 580, 110, rgb('#7fe08a'))
    text(c, int(lerp(1994, 2025, ease(clamp(k * 1.4)))).__str__(), 1440, 650, 40, (0.8, 0.8, 0.8))
    tag(c, 1440, 820, '~$93,000 AN HOUR', (k - 0.6) / 0.25, size=50)


def doubling(c, k, tg):
    bg(c, '#f2ece2', '#f2ece2', '#b8a890', 900)
    cam(c, 1.0)
    rr(c, 200, 120, 1520, 200, 16); fs(c, rgb('#2a4a3a'), 8)
    text(c, '72 / 19.7 = about 3.7 years to double', 960, 240, 64, (1, 1, 1), font='Patrick Hand', bold=False, maxw=1440)
    n = int(1 + 16 * clamp(k * 1.25))
    for j in range(n):
        x = 160 + j * 100; h = 30 + 10 * j * j * 0.9
        h = min(h, 520)
        c.rectangle(x, 880 - h, 70, h); fs(c, GOLD, 4)
    text(c, '%d doublings' % (n - 1), 1500, 420, 60, INK)
    text(c, '= x %s' % '{:,}'.format(2 ** (n - 1)), 1500, 500, 60, rgb('#2e7d5b'))


def age_road(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#fff4d8')); cam(c, 1.0)
    c.rectangle(-500, 820, W + 1000, 400); fill(c, rgb('#7cbf4a'))
    poly(c, [(-500, 900), (2400, 820), (2400, 880), (-500, 980)]); fill(c, rgb('#c9b38a'))
    stops = [(21, '$20K'), (30, '$1M'), (56, '$1B'), (96, '$100B+')]
    for j, (age, v) in enumerate(stops):
        a = clamp(k * 4 - j * 0.8); x = 260 + j * 460
        rr(c, x - 110, 160, 220, 150, 12); fs(c, (1, 1, 1), 5, a)
        text(c, 'AGE %d' % age, x, 220, 44, INK, a=a); text(c, v, x, 285, 52, rgb('#2e7d5b'), a=a)
        h = [20, 50, 160, 420][j] * a
        if h > 1: rr(c, x - 50, 860 - h, 100, h, 8); fs(c, CASH, 4, a)
    xw = lerp(200, 1640, ease(clamp(k * 1.1)))
    P(c, dict(WARREN, hair=('#7a5a3a' if k < 0.4 else '#eeeeee')), xw, 960, 0.8, walk=1)
    tag(c, 960, 420, '99% AFTER AGE 50', (k - 0.75) / 0.2, size=60)


def house(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#f0f8ff')); cam(c, 1.0)
    c.rectangle(-500, 820, W + 1000, 400); fill(c, rgb('#7cbf4a'))
    rr(c, 560, 420, 800, 400, 6); fs(c, rgb('#f2e2c0'), 6); poly(c, [(520, 440), (960, 200), (1400, 440)]); fs(c, rgb('#8a3b2c'), 6)
    for i in range(3): rr(c, 620 + i * 250, 520, 150, 120, 6); fs(c, rgb('#9fd3ff'), 4)
    rr(c, 900, 660, 120, 160, 6); fs(c, rgb('#6b4128'), 4)
    plant(c, 480, 820, 1.4); plant(c, 1440, 820, 1.4)
    c.save(); c.translate(1560, 480); c.rotate(0.06 * math.sin(tg * 2)); line(c, 0, -60, 0, 0, 3)
    rr(c, -150, 0, 300, 140, 10); fs(c, (1, 1, 1), 5); text(c, 'BOUGHT 1958', 0, 55, 40, INK); text(c, '$31,500', 0, 115, 60, rgb('#2e7d5b')); c.restore()
    lower_label(c, 'OMAHA, NEBRASKA - HIS HOME FOR 68 YEARS', clamp(k * 3))


def giving(c, k, tg):
    bg(c, '#eef4fb', '#eef4fb', '#a8b8c8', 880)
    cam(c, 1.0)
    P(c, WARREN, 260, 1020, 1.0, armR=1.6, mood='happy')
    for j in range(5):
        x = 600 + j * 260
        rr(c, x - 90, 560, 180, 260, 10); fs(c, rgb(('#2e7d5b', '#4f7cac', '#6b5b95', '#c8312c', '#e1a33a')[j]), 5)
        text(c, 'FOUNDATION', x, 660, 26, (1, 1, 1)); text(c, str(j + 1), x, 760, 70, (1, 1, 1))
    for j in range(8):
        t = (k * 2 + j / 8) % 1
        x = lerp(330, 600 + (j % 5) * 260, t); y = 600 - 260 * math.sin(math.pi * t)
        rr(c, x - 34, y - 20, 68, 40, 6); fs(c, CASH, 3)
    v = lerp(0, 60, ease(clamp(k * 1.2)))
    rr(c, 620, 150, 680, 140, 14); fs(c, rgb('#1d1b3a'), 5); text(c, 'given since 2006: $%dB+' % v, 960, 240, 64, rgb('#7fe08a'), maxw=640)


def bench(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#4a4a8a'), rgb('#f6b98a'))
    glow(c, 1450, 700, 420, rgb('#ffe9a8'), 0.6); c.arc(1450, 760, 110, 0, 2 * math.pi); fill(c, rgb('#ffd27a'))
    cam(c, 1.0)
    c.rectangle(-500, 860, W + 1000, 400); fill(c, rgb('#5a7a4a'))
    rr(c, 660, 700, 600, 40, 8); fs(c, rgb('#8a5a3a'), 5); rr(c, 660, 620, 600, 30, 8); fs(c, rgb('#8a5a3a'), 5)
    for x in (700, 1220): line(c, x, 740, x, 860, 10)
    rr(c, 1100, 650, 120, 60, 20); fs(c, rgb('#c8312c'), 4)
    for j in range(6):
        t = (tg * 0.15 + j / 6) % 1
        c.save(); c.translate(400 + j * 260 + 80 * math.sin(tg + j), 200 + 700 * t); c.rotate(t * 6)
        c.arc(0, 0, 14, 0, 2 * math.pi); fill(c, rgb('#e8a040'), 0.8); c.restore()
    big(c, 'December 1, 2026', 960, 200, 80, (1, 1, 1), clamp(k * 2))


def ticker_calm(c, k, tg):
    bg(c, '#e8eef2', '#e8eef2', '#a3acb5', 880)
    cam(c, 1.0)
    rr(c, 260, 180, 1400, 560, 18); fs(c, rgb('#121418'), 8)
    vals = [573.7, 573.9, 572.5, 568.2, 567.1, 569.0, 571.4, 574.3]
    n = 2 + int(6 * clamp(k * 1.3))
    c.move_to(320, 460)
    for j in range(1, n): c.line_to(320 + j * 180, 460 - (vals[j] - 573.7) * 30)
    c.set_source_rgb(*rgb('#7fe08a')); c.set_line_width(7); c.stroke()
    text(c, 'BERKSHIRE B SHARES', 960, 250, 48, (1, 1, 1))
    tag(c, 1400, 800, 'DIP ~1%, THEN BACK', (k - 0.5) / 0.25, size=50)


def quote_card(c, k, tg, lines_=('"If I died tonight,', 'the stock would go up tomorrow."'), who='WARREN BUFFETT, 2017'):
    bg(c, '#2b2f3a', '#1a1d24', '#2b2f3a', 1100)
    cam(c, 1.0)
    for j, s in enumerate(lines_):
        text(c, s[:int(len(s) * clamp(k * 2.2 - j * 0.6))], 960, 470 + j * 110, 76, (1, 1, 1) if j == 0 else rgb('#f4d35e'), maxw=1600)
    text(c, '- ' + who, 960, 760, 44, (0.75, 0.75, 0.8), a=clamp(k * 3 - 1.6))


def cash_mountain(c, k, tg, label='$352 BILLION CASH'):
    office(c, '#eef0e6', '#9a9a8a')
    cam(c, 1.0)
    for j in range(7):
        for i in range(7 - j):
            money_stack(c, 760 + i * 110 + j * 55, 860 - j * 110, 100, 4)
    P(c, ABEL, 360, 1000, 1.05, armR=1.4, mood='worried')
    tag(c, 560, 400, label, (k - 0.1) / 0.25, size=56)


def knocking(c, k, tg):
    bg(c, '#efe3c9', '#efe3c9', '#8a5a3a', 860)
    cam(c, 1.0)
    rr(c, 820, 240, 360, 620, 8); fs(c, rgb('#6b4128'), 8); rr(c, 860, 290, 280, 90, 8); fs(c, GOLD, 4); text(c, 'CEO', 1000, 350, 52, INK)
    for j in range(4):
        x = 280 + j * 140
        P(c, gen(j + 1, **SUIT), x, 1000, 0.85, armR=1.8 + 0.4 * math.sin(tg * 8 + j), mood='angry', seed=j)
    rr(c, 160, 200, 520, 170, 14); fs(c, (1, 1, 1), 5)
    text(c, '"pay a dividend!"', 420, 270, 50, INK); text(c, '"spend the cash!"', 420, 340, 50, INK, a=clamp(k * 3 - 0.6))
    P(c, ABEL, 1500, 1000, 1.0, flip=True, mood='worried')


def index_letter(c, k, tg):
    office(c, '#f6efe2', '#a08a70')
    cam(c, 1.0)
    document(c, 960, 480, 1000, 520, '1996 & 2013 LETTERS', ['for most people:', 'a very low-cost', 'S&P 500 index fund'], highlight=2, hk=clamp(k * 2 - 0.3))
    P(c, WARREN, 1660, 1020, 1.0, flip=True, armR=1.2, mood='happy')


def munger(c, k, tg):
    office(c, '#efe6d6', '#9a7a5a')
    cam(c, 1.0)
    rr(c, 260, 660, 1400, 70, 8); fs(c, rgb('#6b4128'), 6)
    P(c, WARREN, 760, 1000, 1.05, armR=1.0, mood='happy')
    P(c, MUNGER, 1160, 1000, 1.05, flip=True, armR=1.2)
    lower_label(c, 'CHARLIE MUNGER (1924-2023), PARTNER', clamp(k * 3))
    tag(c, 960, 200, 'BUY WONDERFUL, NOT CHEAP', (k - 0.4) / 0.25, size=50)


def omaha_meeting(c, k, tg):
    bg(c, '#2a1a3a', '#120a1a', '#2a2030', 900)
    cam(c, 1.0)
    rr(c, 560, 140, 800, 380, 16); fs(c, rgb('#1d1b3a'), 6)
    P(c, WARREN, 860, 500, 0.7, mood='happy'); P(c, MUNGER, 1060, 500, 0.7, flip=True)
    rr(c, 640, 410, 640, 60, 8); fs(c, rgb('#6b4128'), 4)
    for j in range(5):
        for i in range(20):
            x = -40 + i * 102 + (j % 2) * 50; y = 700 + j * 80
            c.arc(x, y, 26, 0, 2 * math.pi); fill(c, rgb(SKINS[(i + j) % 7]))
    tag(c, 960, 620, 'THOUSANDS, EVERY MAY', (k - 0.2) / 0.25, size=44)


def porch(c, k, tg, talk=None):
    house(c, 0.0, tg)
    cam(c, 1.0)
    ta = talk('NEIGHBOUR_A') if talk else 0; tb = talk('NEIGHBOUR_B') if talk else 0
    P(c, gen(4, style='bald', hair='#9a9a9a', shirt='#9a6b3f'), 300, 1040, 1.1, mouth=ta, armR=1.0 if ta > 0.05 else -0.1, seed=0.3)
    P(c, gen(1, style='bob', hair='#c8a060', shirt='#6b5b95'), 1640, 1040, 1.1, flip=True, mouth=tb, armR=1.0 if tb > 0.05 else -0.1, seed=1.2)


def mill_workers(c, k, tg, talk=None):
    mill(c, 0.0, tg, mode='none')
    cam(c, 1.0)
    ta = talk('WORKER_A') if talk else 0; tb = talk('WORKER_B') if talk else 0
    P(c, gen(2, shirt='#4f7cac', hat='cap'), 640, 1040, 1.1, mouth=ta, armR=1.0 if ta > 0.05 else -0.1, seed=0.3)
    P(c, gen(5, shirt='#8a5a3a', style='bun'), 1280, 1040, 1.1, flip=True, mouth=tb, armR=1.0 if tb > 0.05 else -0.1, seed=1.2)


def counter(c, k, tg, talk=None):
    umbrella(c, 0.0, tg, mode='none')
    cam(c, 1.0)
    ta = talk('CUSTOMER') if talk else 0; tb = talk('CLERK') if talk else 0
    P(c, gen(3, shirt='#e1a33a'), 1160, 1020, 1.1, mouth=ta, armR=1.0 if ta > 0.05 else -0.1, seed=0.3, flip=True)
    P(c, gen(0, **SUIT), 440, 1020, 1.1, mouth=tb, armR=1.0 if tb > 0.05 else -0.1, seed=1.2)


def fair_race(c, k, tg):
    """fairness beat: 2003-2025 the two lines run close together"""
    bg(c, '#eef2f6', '#eef2f6', '#a8b4c0', 900)
    cam(c, 1.0)
    rr(c, 220, 160, 1480, 620, 16); fs(c, rgb('#121418'), 8)
    text(c, '2003 - 2025: BERKSHIRE vs S&P 500', 960, 230, 50, (1, 1, 1), maxw=1400)
    n = 2 + int(22 * clamp(k * 1.2))
    for j, (col, wob) in enumerate((('#7fe08a', 0.0), ('#ff8a7a', 1.3))):
        c.move_to(300, 720)
        for i in range(1, n):
            x = 300 + i * 60; y = 720 - i * 17 - 14 * math.sin(i * 0.7 + wob)
            c.line_to(x, y)
        c.set_source_rgb(*rgb(col)); c.set_line_width(7); c.stroke()
    text(c, 'BERKSHIRE', 1560, 330, 40, rgb('#7fe08a'), align='r'); text(c, 'S&P 500', 1560, 380, 40, rgb('#ff8a7a'), align='r')
    P(c, WARREN, 1820, 1040, 0.8, flip=True, mood='neutral')
    tag(c, 700, 880, 'ABOUT EVEN (-0.7 PTS / YEAR)', (k - 0.6) / 0.25, size=46)


def museum_snow(c, k, tg, price='$1.2T', sub=None):
    museum(c, k, tg, price=price, sub=None, item='none')
    cam(c, 1.0)
    if sub: text(c, sub, 960, 800, 40, INK, maxw=380)
    snowball(c, 960, 700, 170, spin=tg * 0.3)


def waiting(c, k, tg):
    """patience beat: hourglass flips while a small snowball grows beside it"""
    office(c, '#f0e6d2', '#a08060', clock_h=11.9)
    cam(c, 1.0)
    rot = math.pi * ease(clamp((k - 0.45) * 8))
    c.save(); c.translate(700, 500); c.rotate(rot)
    rr(c, -160, -300, 320, 30, 8); fs(c, rgb('#8a5a3a'), 5); rr(c, -160, 270, 320, 30, 8); fs(c, rgb('#8a5a3a'), 5)
    poly(c, [(-130, -270), (130, -270), (12, 0), (130, 270), (-130, 270), (-12, 0)]); fs(c, rgb('#e6f4ff'), 6)
    s = (k * 2) % 1
    poly(c, [(-110 * (1 - s), -250 + 230 * s), (110 * (1 - s), -250 + 230 * s), (0, -10)]); fill(c, GOLD)
    poly(c, [(-120, 260), (120, 260), (0, 260 - 200 * s)]); fill(c, GOLD)
    c.restore()
    snowball(c, 1350, 860, 60 + 160 * ease(clamp(k * 1.2)), spin=k * 6)
    tag(c, 1350, 200, 'WAIT', (k - 0.15) / 0.25, size=80)


def empire(c, k, tg):
    """railways, energy, a fruit-logo tech giant pop in as boxes on a shelf"""
    bg(c, '#eef2f6', '#eef2f6', '#a8b4c0', 880)
    cam(c, 1.0)
    items = (('RAILWAY', '#c8312c'), ('ENERGY', '#e1a33a'), ('APPLE', '#2e7d5b'))
    for j, (lab, col) in enumerate(items):
        a = back(clamp(k * 3 - j * 0.7)); x = 400 + j * 560
        if a <= 0.01: continue
        c.save(); c.translate(x, 560); c.scale(a, a)
        rr(c, -200, -200, 400, 380, 20); fs(c, (1, 1, 1), 6)
        if j == 0:
            rr(c, -150, -90, 260, 110, 10); fs(c, rgb(col), 5); rr(c, 60, -150, 60, 70, 6); fs(c, rgb('#2a2a2a'), 4)
            for dx in (-110, -10, 90): c.arc(dx, 30, 28, 0, 2 * math.pi); fs(c, rgb('#2a2a2a'), 4)
        elif j == 1:
            poly(c, [(-20, -150), (-90, 0), (0, 0), (-30, 120), (90, -40), (10, -40), (50, -150)]); fs(c, rgb(col), 5)
        else:
            c.arc(0, -20, 100, 0, 2 * math.pi); fs(c, rgb(col), 5); line(c, 0, -120, 20, -160, 8)
        text(c, lab, 0, 150, 50, INK)
        c.restore()
    P(c, WARREN, 1780, 1040, 0.8, flip=True, mood='happy')


def phone_omaha(c, k, tg):
    """the phone calls: a ringing desk phone in Omaha and the callers"""
    bg(c, '#efe6d6', '#efe6d6', '#9a7a5a', 860)
    cam(c, 0.85); window(c, 1500, 380, 300, 220)
    cam(c, 1.0)
    rr(c, 560, 700, 800, 70, 8); fs(c, rgb('#6b4128'), 6)
    sh = 8 * math.sin(tg * 50) if (tg * 2) % 1 < 0.5 else 0
    c.save(); c.translate(960 + sh, 640)
    rr(c, -150, -40, 300, 100, 20); fs(c, RED, 6); rr(c, -170, -90, 340, 60, 30); fs(c, RED, 6); c.restore()
    if (tg * 2) % 1 < 0.5:
        for r in (180, 230): c.arc(960, 640, r, -2.6, -0.5); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for j, s in enumerate(('FAMILY FIRM FOR SALE', 'BANK NEEDS RESCUE', 'CRISIS, 2008')):
        a = clamp(k * 3.5 - j * 0.8)
        rr(c, 120 + j * 580, 130, 520, 110, 14); fs(c, (1, 1, 1), 5, a); text(c, s, 380 + j * 580, 205, 42, INK, a=a, maxw=480)
    lower_label(c, 'OMAHA, NEBRASKA', clamp(k * 3))
