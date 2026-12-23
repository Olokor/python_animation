"""
EP01 - Dangote Refinery lists on the NGX (LinkedIn news, 9:16)
FINGERPRINT 338982852: entry = a document (the allotment SMS) | lens = the money | chronological |
comparisons = post office, farming | skit = time-travel tourist | ending = quiet human detail
Figures as of 9 Dec 2026 (NGX, Nairametrics, Reuters, BusinessDay, Legit.ng, BusinessPost, Blueprint).

Run:  python ep01_dangote.py all      (see lib.py for the other commands)
"""
import math
import lib as L
from lib import *

NAME = 'ep01_dangote'
VOICES = {'N': 'en-NG-AbeoNeural',          # narrator (Nigerian English, calm)
          'TOURIST': 'en-GB-ThomasNeural',  # time traveller
          'CLERK': 'en-NG-EzinneNeural'}    # IPO desk clerk

CAST = {
    'ada':     dict(skin='#8d5a3b', shirt='#e07a5f', pants='#3d405b', hair='#1b1209', style='bun'),
    'tourist': dict(skin='#f2c9a0', jacket='#6b4f2b', shirt='#efe6d2', pants='#4a3b2a', hair='#8a8a8a',
                    style='short', hat='tophat', beard='full', glasses=True),
    'clerk':   dict(skin='#6e4630', shirt='#2e7d6b', pants='#24343a', hair='#120c08', style='bob', glasses=True),
    'trader':  dict(skin='#7a4b33', jacket='#1f2433', shirt='#f2f2f2', tie='#c8312c', hair='#120c08', style='short'),
    'whale':   dict(skin='#c99a74', jacket='#22252e', shirt='#dfe3ea', tie='#e3b341', hair='#1b1209',
                    style='slick', sunglasses=True),
    'small':   dict(skin='#7a4b33', shirt='#5b8bd0', pants='#2b2b33', hair='#120c08', style='short'),
    'farmer':  dict(skin='#6e4630', shirt='#d9a441', pants='#4a3b2a', hair='#120c08', style='short', hat='cowboy'),
}

# =====================================================================================
#  Scenes  f(c, k, tg, b)
# =====================================================================================
def s_hero(c, k, tg, b):
    sky(c, '#ffb36b', '#ff6f59', 0.6)
    sun(c, 820, 700, 120)
    skyline(c, 1150, seed=4, col='#3a2f52')
    E.cam(c, 0.8); refinery(c, 900, 1150, 0.45, tg, glowon=False)
    ground(c, 1150, '#3c3550')
    E.cam(c, 1.0)
    # extra phones lighting up across the city
    n = int(18 * smooth(k / 0.8))
    for i in range(n):
        px = 80 + (i * 389) % 920; py = 420 + ((i * 211) % 330)
        if 380 < px < 880: continue
        if px < 380 and py > 650: continue
        phone(c, px, py, 0.32, lines_=(), lit=1, buzz=1, tg=tg + i)
    phone(c, 620, 880, 1.9, lines_=('DANGREF', 'Shares', 'allotted'), lit=1, buzz=0.4, tg=tg)
    P(c, 250, 1240, 1.25, **CAST['ada'], armL=2.5, armR=2.5, mood='happy', blink=blinking(tg, 0.3))
    tag(c, 800, 430, '3.7M phones', back((k - 0.5) / 0.15), size=64)
    top_label(c, 'NIGERIA, 30 NOV 2026', lab_alpha(k, b.dur))

def s_refinery(c, k, tg, b):
    sky(c, '#ffc58a', '#ff8a5c', 0.6); sun(c, 250, 600, 110)
    E.cam(c, 0.75); water(c, 1020, tg, '#3a7fb0', '#2a6390')
    E.cam(c, 1.0)
    c.rectangle(-600, 1150, W + 1200, 900); fill(c, rgb('#4a4a55'))
    refinery(c, 560, 1150, 1.05, tg)
    if b.kw.get('barrels'):
        for i in range(6):
            x = (-120 + (tg * 160 + i * 190) % 1300)
            c.save(); c.translate(x, 1215); c.rotate(tg * 3 + i)
            rr(c, -34, -44, 68, 88, 10); fs(c, rgb('#2f5d8a'), 5)
            line(c, -34, -10, 34, -10, 4); c.restore()
    if b.kw.get('tag'): tag(c, 560, 430, b.kw['tag'], back((k - 0.25) / 0.15), size=70)
    if b.kw.get('label'): top_label(c, b.kw['label'], lab_alpha(k, b.dur))

def s_litres(c, k, tg, b):
    office_bg(c, '#e8dcc6', '#7b5a3c', win=False)
    E.cam(c, 1.0)
    # one barrel -> 159 litres board
    board(c, 300, 560, 440, 300, '#2b4a3f')
    rr(c, 150, 470, 80, 110, 10); fs(c, rgb('#2f5d8a'), 5)
    T(c, '= 159 L', 340, 550, 70, WHITE)
    T(c, '1 barrel', 300, 660, 54, YEL)
    # giant bottle filling
    bx, by, bw, bh = 760, 1180, 280, 640
    lvl = smooth(k / 0.8)
    c.save(); rr(c, bx - bw / 2, by - bh, bw, bh, 50); c.clip()
    c.rectangle(bx - bw / 2, by - bh * lvl, bw, bh * lvl); fill(c, rgb('#6fb7e6'))
    for q in range(5):
        yy = by - bh * lvl + 10 + 6 * math.sin(tg * 4 + q)
        line(c, bx - bw / 2 + q * 60, yy, bx - bw / 2 + q * 60 + 40, yy, 4, WHITE, 0.6)
    c.restore()
    rr(c, bx - bw / 2, by - bh, bw, bh, 50); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    rr(c, bx - 50, by - bh - 70, 100, 80, 12); fs(c, rgb('#3f6fb5'), 6)
    tag(c, 330, 900, '111M litres', back((k - 0.35) / 0.15), size=68)
    T(c, 'EVERY DAY', 330, 1020, 60, INK, a=ease((k - 0.55) / 0.15))

def s_skit(c, k, tg, b):
    office_bg(c, '#d8e6f0', '#6d5a4a', win=True, tg=tg, seed=7)
    E.cam(c, 1.0)
    # portal
    pk = clamp((tg - L.SKIT_T0) / 0.6)
    if pk > 0:
        for i in range(5):
            c.save(); c.translate(300, 780); c.rotate(tg * (2 + i * 0.4))
            c.scale(1, 1.4); c.arc(0, 0, (200 - i * 30) * ease(pk), 0, 1.7 * math.pi)
            c.set_source_rgba(*rgb(['#7b2cbf', '#9d4edd', '#c77dff', '#5a189a', '#e0aaff'][i]), 0.8)
            c.set_line_width(16); c.stroke(); c.restore()
    P(c, 300, 1240, 1.2, **CAST['tourist'], flip=False, mouth=b.talk(tg, 'TOURIST'), blink=blinking(tg, 1.1),
      armR=-1.2 if b.spk == 'TOURIST' else -0.2, mood=b.kw.get('tmood', 'neutral'),
      walk=1.0 if tg - L.SKIT_T0 < 1.0 else 0.0)
    # booth
    P(c, 790, 1120, 1.05, **CAST['clerk'], flip=True, mouth=b.talk(tg, 'CLERK'), blink=blinking(tg, 2.0),
      mood=b.kw.get('cmood', 'neutral'))
    rr(c, 600, 940, 400, 300, 10); fs(c, rgb('#b5835a'), 6)
    rr(c, 640, 980, 320, 80, 10); fs(c, rgb('#f4d35e'), 5)
    text(c, 'IPO DESK', 800, 1037, 58, INK)

def s_calendar(c, k, tg, b):
    office_bg(c, '#f0e1c8', '#8a6a4a', win=False)
    E.cam(c, 1.0)
    flip_ = k > 0.25
    calendar(c, 300, 640, 'SEP', '14' if flip_ else '13', 2.0)
    if 0.2 < k < 0.35:                                  # page tearing away
        a = (k - 0.2) / 0.15
        c.save(); c.translate(300 + a * 300, 640 - a * 200); c.rotate(a * 1.5)
        rr(c, -160, -190, 320, 380, 10); fs(c, (0.98, 0.97, 0.94), 5, 1 - a); c.restore()
    tag(c, 770, 560, 'N525 / share', back((k - 0.45) / 0.15), size=64)
    P(c, 780, 1250, 1.15, **CAST['clerk'], armR=2.3, mood='happy', blink=blinking(tg, 0.4))
    plant(c, 120, 1180)

def s_crates(c, k, tg, b):
    office_bg(c, '#d9d2c3', '#5c5048', win=False)
    E.cam(c, 1.0)
    n = int(15 * smooth(k / 0.7))
    rows = [5, 4, 3, 2, 1]; i = 0
    for r, cnt in enumerate(rows):
        for j in range(cnt):
            if i >= n: break
            x = 540 + (j - (cnt - 1) / 2) * 140; y = 1230 - r * 100
            crate(c, x, y, 130, 96, '')
            i += 1
    flipboard(c, 540, 520, '4.1 BILLION', 'NEW SHARES')

def s_queue(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#a7d3f2'), rgb('#e8f4fb'))
    E.cam(c, 0.8)
    rr(c, 640, 560, 500, 640, 8); fs(c, rgb('#d6a46a'), 6)
    rr(c, 700, 600, 380, 90, 8); fs(c, rgb('#c8312c'), 5); text(c, 'POST OFFICE', 890, 665, 64, WHITE)
    rr(c, 760, 820, 220, 200, 8); fs(c, rgb('#3b2f2f'), 5)
    E.cam(c, 1.0)
    c.rectangle(-600, 1180, W + 1200, 900); fill(c, rgb('#9a9a9a'))
    n = int(16 * smooth(k / 0.6)) + 2
    for i in range(n):
        row = i // 8; j = i % 8
        x = 700 - j * 105 if row == 0 else -40 + j * 105
        y = 1230 if row == 0 else 1110
        s = 0.62 if row == 0 else 0.5
        P(c, x, y, s, **(CAST['small'] if i % 3 else CAST['ada']), flip=row == 1, blink=blinking(tg, i),
          mood='worried' if i % 4 == 0 else 'neutral')
    tag(c, 330, 440, b.kw.get('t1', '11.15B asked'), back((k - 0.2) / 0.15), size=62)
    tag(c, 330, 590, b.kw.get('t2', '4.1B offered'), back((k - 0.45) / 0.15), size=62, col='#f2f2f2')

def s_heap(c, k, tg, b):
    office_bg(c, '#e3e8ef', '#5e6672', win=False)
    E.cam(c, 1.0)
    # demand heap
    m = int(40 * smooth(k / 0.6))
    for i in range(m):
        r_, q = divmod(i, 8)
        cash(c, 130 + q * 50 + (r_ % 2) * 25, 1190 - r_ * 52, 140, 60)
    tag(c, 300, 560, 'N5.85T asked', back((k - 0.2) / 0.15), size=60)
    # offer box
    crate(c, 830, 1200, 200, 150, 'OFFER', '#c98f4e')
    tag(c, 830, 900, 'x 2.7', back((k - 0.5) / 0.15), size=90, col='#ff8fa3')

def s_stretch(c, k, tg, b):
    office_bg(c, '#e8e0f0', '#5d5470', win=False)
    E.cam(c, 1.0)
    st = 1 + 0.3 * smooth((k - 0.1) / 0.3)
    c.save(); c.translate(540, 1110); c.scale(st, 1)
    crate(c, 0, 0, 300, 180, '', '#c98f4e'); c.restore()
    text(c, 'OFFER', 540, 1035, 64, INK)
    stamp(c, 830, 900, '+30%', (k - 0.3) / 0.08, size=80)
    if k > 0.45: flipboard(c, 540, 450, '5.33B', 'SHARES SOLD')
    if k > 0.65: flipboard(c, 540, 720, 'N2.8T', 'RAISED')

def s_small(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#fff1d6'), rgb('#ffd9a8'))
    E.cam(c, 1.0)
    c.rectangle(-600, 1180, W + 1200, 900); fill(c, rgb('#b08b5e'))
    for i in range(6):
        x = 110 + i * 172
        P(c, x, 1240, 0.62, **(CAST['small'] if i % 2 else CAST['ada']), mood='happy', armR=-1.0,
          blink=blinking(tg, i * 0.7))
        kk = ease((k - 0.15 - i * 0.06) / 0.12)
        if kk > 0:
            crate(c, x + 48, 1090 - 30 * (1 - kk), 70, 54, '')
            line(c, x + 30, 1060, x + 45, 1075, 6, rgb('#2e9e4f')); line(c, x + 45, 1075, x + 70, 1045, 6, rgb('#2e9e4f'))
    board(c, 540, 600, 760, 320, '#1f3b2e')
    T(c, '100 shares or fewer?', 540, 570, 64, WHITE)
    T(c, 'You get them all.', 540, 670, 70, YEL)
    tag(c, 540, 860, '3.2M people', back((k - 0.4) / 0.15), size=64)

def s_whales(c, k, tg, b):
    office_bg(c, '#26324a', '#1a1f2c', win=False)
    E.cam(c, 1.0)
    glow(c, 540, 700, 600, rgb('#ffcf87'), 0.2)
    got = b.kw.get('phase') == 'got'
    for i in range(4):
        x = 120 + i * 260
        P(c, x, 1250, 0.78, **CAST['whale'], mood='shocked' if got and k > 0.45 else 'neutral',
          blink=blinking(tg, i))
        if not got:
            kk = ease((k - 0.1 - i * 0.08) / 0.15)
            if kk > 0:
                c.save(); c.translate(x + 85, 1200); c.scale(kk, kk)
                c.arc(0, 0, 52, 0, 2 * math.pi); fs(c, rgb('#c2a878'), 5)
                text(c, '$', 0, 18, 50, INK); c.restore()
    if not got:
        tag(c, 540, 470, '5.98B shares asked', back((k - 0.45) / 0.15), size=60)
    else:
        rr(c, 470, 520, 140, 90, 8); fs(c, rgb('#f3ead2'), 5)
        line(c, 470, 520, 540, 570, 4); line(c, 610, 520, 540, 570, 4)
        tag(c, 540, 440, '443M received', back((k - 0.15) / 0.15), size=60)
        stamp(c, 540, 750, 'ABOUT 7%', (k - 0.5) / 0.08, size=90)

def s_gong(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#1c2b44'), rgb('#0e1626'))
    E.cam(c, 0.8)
    rr(c, 40, 420, 1000, 150, 10); fs(c, rgb('#0b0f17'), 6)
    tick = 'DANGREF  NEW LISTING   NGX   ' * 4
    c.save(); rr(c, 60, 440, 960, 110, 8); c.clip()
    text(c, tick, 60 - (tg * 220) % 900, 520, 64, rgb('#3fb950'), align='l'); c.restore()
    E.cam(c, 1.0)
    c.rectangle(-600, 1180, W + 1200, 900); fill(c, rgb('#3a2c28'))
    line(c, 340, 1180, 340, 640, 14); line(c, 740, 1180, 740, 640, 14); line(c, 320, 650, 760, 650, 14)
    sw = math.sin(tg * 18) * 10 * math.exp(-max(0, k - 0.35) * 4) if k > 0.35 else 0
    c.save(); c.translate(540 + sw, 900)
    glow(c, 0, 0, 300, rgb('#ffcf87'), 0.3)
    c.arc(0, 0, 190, 0, 2 * math.pi); fs(c, rgb('#d9a441'), 7)
    c.arc(0, 0, 70, 0, 2 * math.pi); fs(c, rgb('#e8bd5c'), 4); c.restore()
    line(c, 540, 650, 540, 710, 6)
    arm = 2.4 if k < 0.33 else 0.9
    P(c, 870, 1250, 1.05, **CAST['trader'], flip=True, armR=arm, mood='happy', blink=blinking(tg, 1))
    top_label(c, 'LAGOS, 1 DEC 2026', lab_alpha(k, b.dur))

def s_price(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#15283a'), rgb('#0b1520'))
    E.cam(c, 0.85)
    for i in range(8):
        line(c, -100 + i * 170, 1000, -100 + i * 170 + 120, 1000 - 140 * math.sin(i * 1.3 + 1), 6,
             rgb('#2d4b66'))
    E.cam(c, 1.0)
    c.rectangle(-600, 1180, W + 1200, 900); fill(c, rgb('#24303d'))
    flipboard(c, 540, 560, b.kw['price'], b.kw.get('label', 'DANGREF'))
    if b.kw.get('pct'):
        tag(c, 540, 820, b.kw['pct'], back((k - 0.35) / 0.15), size=72,
            col='#7ee08a' if b.kw['pct'].startswith('+') else '#ff8fa3')
    for i, x in enumerate((180, 900)):
        P(c, x, 1250, 0.95, **(CAST['trader'] if i == 0 else CAST['ada']), flip=i == 1,
          armL=2.5 if b.kw.get('cheer') else 0.2, armR=2.5 if b.kw.get('cheer') else -0.2,
          mood='happy' if b.kw.get('cheer') else 'shocked', blink=blinking(tg, i * 1.3))

def s_vault(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#3b3f46'), rgb('#22252a'))
    E.cam(c, 1.0)
    c.rectangle(-600, 1180, W + 1200, 900); fill(c, rgb('#2a2d33'))
    rot = smooth(k / 0.5) * 2.5
    c.arc(540, 860, 300, 0, 2 * math.pi); fs(c, rgb('#9aa3ad'), 8)
    c.arc(540, 860, 230, 0, 2 * math.pi); fs(c, rgb('#b8c0c8'), 6)
    for i in range(6):
        a = rot + i * math.pi / 3
        line(c, 540, 860, 540 + math.cos(a) * 200, 860 + math.sin(a) * 200, 14)
    c.arc(540, 860, 50, 0, 2 * math.pi); fs(c, rgb('#d9a441'), 6)
    flipboard(c, 540, 450, 'N65.87T', 'COMPANY VALUE AT N525') if k > 0.3 else None
    P(c, 140, 1250, 0.7, **CAST['small'], mood='shocked', blink=blinking(tg, 2))

def s_pie(c, k, tg, b):
    office_bg(c, '#e9eef2', '#6b7480', win=False)
    E.cam(c, 1.0)
    board(c, 540, 760, 900, 860, '#f7f4ec')
    hi = b.kw.get('hi')
    kk = smooth(k / 0.4) if b.kw.get('grow') else 1.0
    pr = 260
    parts = [(0.84, '#2d5aa0' if hi in (None, 'dan') else '#8fa6c8', None, 0),
             (0.12, '#b9bec6', None, 0),
             (0.04, '#f4b400', None, 0)]
    off = 40 * smooth((k - 0.2) / 0.3) if hi == 'pub' else 0
    a = -math.pi / 2
    for frac, col, _, _ in parts:
        a2 = a + 2 * math.pi * frac * kk
        ox = oy = 0
        if col == '#f4b400' and off:
            m = (a + a2) / 2; ox, oy = math.cos(m) * off, math.sin(m) * off
        c.move_to(540 + ox, 700 + oy); c.arc(540 + ox, 700 + oy, pr, a, a2); c.close_path(); fs(c, rgb(col), 6)
        a = a2
    for i, (col, s) in enumerate((('#2d5aa0', 'Dangote + his companies ~84%'),
                                  ('#b9bec6', 'Other holders ~12%'),
                                  ('#f4b400', 'IPO investors ~4%'))):
        y = 1040 + i * 62
        rr(c, 140, y - 36, 44, 44, 8); fs(c, rgb(col), 4)
        T(c, s, 210, y, 50, INK, align='l')
    if hi == 'pub': stamp(c, 820, 470, '4%', (k - 0.35) / 0.08, size=100)

def s_farm(c, k, tg, b):
    sky(c, '#9fd3ff', '#e6f5ff', 0.6); sun(c, 880, 500, 90, '#fff2a8')
    E.cam(c, 0.8)
    rr(c, 60, 640, 300, 260, 6); fs(c, rgb('#c0392b'), 6)
    poly(c, [(40, 650), (210, 520), (380, 650)]); fs(c, rgb('#7b2d26'), 6)
    rr(c, 170, 780, 80, 120, 4); fs(c, rgb('#4a2c20'), 5)
    E.cam(c, 1.0)
    c.rectangle(-600, 900, W + 1200, 1200); fill(c, rgb('#8bbf5a'))
    for r_ in range(5):
        y = 960 + r_ * 70
        line(c, -100, y, W + 100, y, 10, rgb('#6c4a2b'), 0.6)
        for q in range(9):
            x = 40 + q * 125 + (r_ % 2) * 60
            line(c, x, y, x, y - 34, 5, rgb('#2f6b2f'))
            c.arc(x, y - 40, 12, 0, 2 * math.pi); fs(c, rgb('#4f9a3f'), 3)
    for i in range(4):
        P(c, 220 + i * 210, 1250, 0.55, **(CAST['small'] if i % 2 else CAST['ada']), mood='happy',
          blink=blinking(tg, i))
    P(c, 760, 900, 0.75, **CAST['farmer'], flip=True, blink=blinking(tg, 3.3))
    T(c, 'THE LAND', 760, 560, 64, INK, kind='label')

def s_tap(c, k, tg, b):
    office_bg(c, '#dfe8e4', '#6b5b4b', win=False)
    E.cam(c, 1.0)
    rr(c, 300, 520, 360, 70, 20); fs(c, rgb('#9aa3ad'), 6)
    rr(c, 600, 520, 70, 200, 20); fs(c, rgb('#9aa3ad'), 6)
    c.arc(480, 500, 40, 0, 2 * math.pi); fs(c, rgb('#c8312c'), 5)
    for i in range(6):
        ph = (tg * 1.4 + i / 6) % 1
        c.arc(635, 740 + ph * 380, 9, 0, 2 * math.pi); fill(c, rgb('#4ea3e0'), 1 - ph * 0.5)
    rr(c, 540, 1080, 190, 150, 16); fs(c, rgb('#c9ced6'), 6)
    c.rectangle(548, 1190, 174, 32); fill(c, rgb('#4ea3e0'))
    tag(c, 300, 880, '28M traded', back((k - 0.3) / 0.15), size=62)
    T(c, 'day one', 300, 1000, 56, INK, a=ease((k - 0.45) / 0.15))

def s_seesaw(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#ffe3c2'), rgb('#ffc9a3'))
    E.cam(c, 1.0)
    c.rectangle(-600, 1180, W + 1200, 900); fill(c, rgb('#7fb069'))
    ang = 0.28 * math.sin(tg * 2.4)
    poly(c, [(540, 1060), (470, 1185), (610, 1185)]); fs(c, rgb('#8a5a2b'), 6)
    c.save(); c.translate(540, 1060); c.rotate(ang)
    rr(c, -420, -18, 840, 36, 14); fs(c, rgb('#d9a441'), 6)
    rr(c, -400, -150, 150, 132, 10); fs(c, rgb('#7ee08a'), 5); text(c, 'UP', -325, -60, 70, INK)
    rr(c, 250, -150, 150, 132, 10); fs(c, rgb('#ff8fa3'), 5); text(c, 'DOWN', 325, -60, 62, INK)
    c.restore()
    board(c, 540, 600, 760, 260, '#1f3b2e')
    T(c, 'Fewer shares to trade', 540, 580, 64, WHITE)
    T(c, '= bigger swings', 540, 670, 66, YEL)

def s_people(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#cfe8ff'), rgb('#f4fbff'))
    E.cam(c, 0.8); skyline(c, 1150, seed=11, col='#9bb7d4', win=False)
    E.cam(c, 1.0)
    c.rectangle(-600, 1150, W + 1200, 900); fill(c, rgb('#b9a88e'))
    for i in range(7):
        x = 90 + i * 150
        P(c, x, 1250 - (i % 2) * 40, 0.6, **(CAST['small'] if i % 2 else CAST['ada']), mood='happy',
          armR=2.4 if i % 3 == 0 else -0.2, blink=blinking(tg, i))
    rr(c, 190, 450, 700, 200, 16); fs(c, rgb('#f4d35e'), 6)
    T(c, '"the people\'s IPO"', 540, 540, 78, INK)
    T(c, 'Dangote\'s description', 540, 610, 46, INK)

def s_window(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#e8e2d6'), rgb('#cfc6b6'))
    E.cam(c, 1.0)
    for r_ in range(14):
        for q in range(8):
            x = q * 150 - (r_ % 2) * 75; y = 300 + r_ * 70
            rr(c, x, y, 146, 66, 4); fs(c, rgb('#b5654a'), 3)
    rr(c, 160, 560, 190, 160, 8); fs(c, rgb('#9fd0f0'), 7)
    line(c, 255, 560, 255, 720, 5); line(c, 160, 640, 350, 640, 5)
    T(c, 'WINDOW', 255, 800, 56, INK, outline=(WHITE, 8))
    rr(c, 600, 640, 320, 540, 10); fs(c, rgb('#5a3b28'), 7)
    c.arc(870, 920, 14, 0, 2 * math.pi); fs(c, rgb('#d9a441'), 4)
    stamp(c, 760, 910, 'DOOR?', (k - 0.45) / 0.08, size=84, col='#2d5aa0')
    c.rectangle(-600, 1180, W + 1200, 900); fill(c, rgb('#8a8277'))

def s_expand(c, k, tg, b):
    sky(c, '#8fc6ff', '#dff0ff', 0.6); sun(c, 900, 520, 90, '#fff2a8')
    E.cam(c, 1.0)
    c.rectangle(-600, 1150, W + 1200, 900); fill(c, rgb('#5a5a64'))
    ex = smooth((k - 0.2) / 0.6) if b.kw.get('build') else (1.0 if b.kw.get('built') else 0.0)
    refinery(c, 640, 1150, 0.9, tg, extra=ex)
    # crane
    line(c, 90, 1150, 90, 560, 16); line(c, 90, 1150, 90, 560, 8, rgb('#f2b632'))
    line(c, 60, 570, 420, 570, 14); line(c, 60, 570, 420, 570, 7, rgb('#f2b632'))
    hy = 700 + 80 * math.sin(tg * 1.5)
    line(c, 380, 570, 380, hy, 3); crate(c, 380, hy + 60, 80, 60, '')
    flipboard(c, 600, 430, b.kw['board'], b.kw.get('blabel', ''))

def s_ending(c, k, tg, b):
    E.cam(c, 0.7)
    vgrad(c, -600, -600, W + 1200, 1800, rgb('#2b2340'), rgb('#141022'))
    rr(c, 620, 420, 360, 420, 10); fs(c, rgb('#1d2c4a'), 7)
    c.save(); rr(c, 620, 420, 360, 420, 10); c.clip()
    skyline(c, 840, seed=21, col='#0f1626', h0=120, h1=360); c.restore()
    E.cam(c, 1.0)
    c.rectangle(-600, 1150, W + 1200, 900); fill(c, rgb('#3a2c28'))
    glow(c, 260, 760, 420, rgb('#ffcf87'), 0.35 * flicker(tg))
    line(c, 260, 1150, 260, 760, 8); poly(c, [(190, 760), (330, 760), (300, 680), (220, 680)])
    fs(c, rgb('#f2c46d'), 5)
    rr(c, 380, 960, 520, 60, 14); fs(c, rgb('#7a4b33'), 6)
    P(c, 740, 1250, 1.25, **CAST['ada'], mood='happy', armR=-1.4, blink=blinking(tg, 0.9))
    phone(c, 560, 1010, 0.42, lines_=(), lit=1, tg=tg)
    rr(c, 330, 440, 340, 190, 18); fs(c, WHITE, 5)
    poly(c, [(560, 625), (600, 625), (590, 700)]); fs(c, WHITE, 5)
    T(c, 'DANGREF', 500, 515, 60, INK)
    T(c, b.kw.get('shares', '10 shares'), 500, 595, 58, rgb('#2d5aa0'))

# =====================================================================================
#  Beats
# =====================================================================================
L.SKIT_T0 = 0.0
def skit(spk, cap, say=None, **kw):
    cams = {'TOURIST': ((320, 860, 1.25), (320, 860, 1.31)), 'CLERK': ((760, 860, 1.25), (760, 860, 1.31)),
            'N': ((540, 900, 1.0), (540, 900, 1.05))}
    return B(spk, cap, s_skit, say, kw=kw, cam=cams[spk], fx=kw.pop('fx', ()))

BEATS = [
    # ---- cold open
    B('N', 'One text message. 3.7 million phones.', s_hero,
      'One text message. Three point seven million phones.', fx=[(0.05, 'buzz', 1), (0.55, 'pop', 1)],
      cam=((540, 900, 1.0), (560, 880, 1.06))),
    B('N', "Africa's biggest IPO. The public got about 4%.", card_scene,
      "Africa's biggest share sale. The public got about four percent.",
      kw={'lines': [("Africa's biggest IPO.", WHITE), ('The public got 4%.', YEL)]}, card=True),
    B('N', 'The Dangote Refinery, Lekki, Lagos.', s_refinery,
      'The Dangote Refinery. Lekki, Lagos.', kw={'label': 'LEKKI, LAGOS'},
      cam=((540, 860, 1.0), (540, 840, 1.06))),
    B('N', '700,000 barrels of crude a day.', s_refinery,
      'Seven hundred thousand barrels of crude, a day.',
      kw={'tag': '700,000 bbl/day', 'barrels': True}, fx=[(0.3, 'pop', 1)], shake=(0.3, 7)),
    # ---- skit: time traveller
    skit('TOURIST', 'Good heavens. What year is this?', fx=[(0.0, 'whoosh', 1.2)]),
    skit('CLERK', '2026. The refinery is selling shares.', 'Twenty twenty-six. The refinery is selling shares.'),
    skit('TOURIST', "Splendid. I'll take the whole thing.", tmood='happy'),
    skit('CLERK', 'Sir. There is a queue.', cmood='worried', fx=[(0.9, 'rimshot', 1)]),
    # ---- the offer
    B('N', 'September 14: the offer opens at N525 a share.', s_calendar,
      'September fourteenth. The offer opens, at five hundred and twenty-five naira a share.',
      fx=[(0.22, 'swish', 1), (0.45, 'pop', 1)]),
    B('N', '4.1 billion new shares on the table.', s_crates,
      'Four point one billion new shares, on the table.', fx=[(0.2, 'thud', 0.6), (0.5, 'thud', 0.6)]),
    B('N', 'Nigerians asked for 11.15 billion. One post office, one very long queue.', s_queue,
      'Nigerians asked for eleven point one five billion. One post office. One very long queue.',
      fx=[(0.2, 'pop', 1), (0.45, 'pop', 0.8)], focus=(400, 1000)),
    B('N', 'So the offer grew 30%. 5.33 billion shares. N2.8 trillion raised.', s_stretch,
      'So the offer grew thirty percent. Five point three three billion shares. Two point eight trillion naira raised.',
      fx=[(0.3, 'thud', 1), (0.45, 'tick', 1), (0.65, 'cash', 1)], shake=(0.3, 18), focus=(540, 900)),
    B('N', 'Asked for 100 shares or fewer? You got them all.', s_small,
      'Asked for a hundred shares or fewer? You got them all.', fx=[(0.2, 'ding', 1), (0.4, 'pop', 1)]),
    B('N', 'Four giant applicants asked for 5.98 billion.', s_whales,
      'Four giant applicants asked for five point nine eight billion.',
      kw={'phase': 'ask'}, fx=[(0.45, 'pop', 1)]),
    B('N', 'They got about 7% of that.', s_whales, 'They got about seven percent of that.',
      kw={'phase': 'got'}, fx=[(0.15, 'pop', 1), (0.5, 'thud', 1)], shake=(0.5, 22)),
    B('N', 'Small orders first. Whales waited.', card_scene, 'Small orders first. Whales waited.',
      kw={'lines': [('Small orders first.', WHITE), ('Whales waited.', YEL)]}, card=True),
    # ---- listing day
    B('N', 'December 1. The gong at the Nigerian Exchange.', s_gong,
      'December first. The gong, at the Nigerian Exchange.', fx=[(0.35, 'gong', 1)], shake=(0.35, 10)),
    B('N', 'First trade: N650.', s_price, 'First trade: six hundred and fifty naira.',
      kw={'price': 'N650', 'pct': '+23.8%', 'cheer': True}, fx=[(0.1, 'tick', 1), (0.35, 'ding', 1)]),
    B('N', 'Close: N629. Up almost 20% on day one.', s_price,
      'Close: six hundred and twenty-nine. Up almost twenty percent on day one.',
      kw={'price': 'N629', 'pct': '+19.8%', 'label': 'CLOSE, DAY ONE'}, fx=[(0.35, 'thud', 1)],
      shake=(0.35, 12)),
    # ---- the turn: follow the money
    B('N', 'Now follow the money.', s_pie, kw={'grow': True}, fx=[(0.1, 'swish', 1)]),
    B('N', 'Aliko Dangote and his companies: about 84%.', s_pie,
      'Aliko Dangote and his companies: about eighty-four percent.', kw={'hi': 'dan'}),
    B('N', 'The new public slice: about 4%.', s_pie, 'The new public slice: about four percent.',
      kw={'hi': 'pub'}, fx=[(0.35, 'thud', 1)], shake=(0.35, 20)),
    B('N', 'Millions each own a row of cassava. One family owns the farm.', s_farm, focus=(700, 800)),
    B('N', 'Small float, thin trading: about 28 million shares on day one.', s_tap,
      'Small float, thin trading. About twenty-eight million shares, on day one.', fx=[(0.3, 'pop', 1)]),
    B('N', 'Dangote calls it "the people\'s IPO".', s_people, "Dangote calls it the people's I P O.",
      fx=[(0.1, 'ding', 1)]),
    B('N', 'Skeptics call 4% a window, not a door.', s_window,
      'Skeptics call four percent a window, not a door.', fx=[(0.5, 'thud', 1)], shake=(0.5, 14)),
    B('N', "People's IPO, or token slice? A or B, in the comments.", comment_war_scene,
      "People's I P O, or token slice? A or B, in the comments.",
      kw={'q': ['Was it...'], 'opts': [('A', "A people's IPO", '#7ee08a'), ('B', 'A token slice', '#ffb3c1')]},
      fx=[(0.0, 'thud', 1), (0.3, 'pop', 1), (0.45, 'pop', 1)]),
    # ---- what the money is for
    B('N', 'The cash helps fund a $14.3 billion expansion.', s_expand,
      'The cash helps fund a fourteen point three billion dollar expansion.',
      kw={'board': '$14.3B', 'blabel': 'EXPANSION PLAN', 'build': True}, fx=[(0.4, 'cash', 1)]),
    B('N', 'Target: 1.4 million barrels a day. Double today.', s_expand,
      'Target: one point four million barrels a day. Double today.',
      kw={'board': '1.4M bbl/day', 'blabel': 'TARGET', 'built': True}, fx=[(0.3, 'ding', 1)]),
    # ---- ending: quiet human detail
    B('N', 'For most buyers, that text said between 10 and 100 shares.', s_ending,
      'For most buyers, that text said between ten and a hundred shares.', kw={'shares': '10 shares'}),
    B('N', 'Small. For some, a first piece of an oil company.', s_ending,
      kw={'shares': '10 shares'}, cam=((620, 860, 1.08), (630, 850, 1.14))),
    B('N', 'Next: 40 oil blocks, and one deadline.', end_card_scene, 'Next: forty oil blocks, and one deadline.',
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ('40 oil blocks.', WHITE, 100),
                    ('One deadline.', YEL, 100)],
          'src': 'Figures as of 9 Dec 2026: NGX, Nairametrics, Reuters, BusinessDay'}, hold=1.2),
]

# skit portal opens when the first skit line starts
def _skit_t0(ep):
    for b in ep.beats:
        if b.scene is s_skit: return b.start
    return 0

# =====================================================================================
#  Cover (thumbnail) - one face, one prop, a number contrast, 4 words max
# =====================================================================================
def cover(c):
    c.identity_matrix()
    vgrad(c, 0, 0, W, H, rgb('#ff7a18'), rgb('#ffb347'))
    for i in range(24):                                   # burst
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 980), (540 + math.cos(a) * 1500, 980 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 980 + math.sin(a + 0.12) * 1500)])
        fill(c, rgb('#ffd166'), 0.35)
    # prop: a giant pie with a thin slice pulled out
    c.move_to(260, 1130); c.arc(260, 1130, 210, -math.pi / 2 + 0.25, 1.5 * math.pi); c.close_path()
    fs(c, rgb('#2d5aa0'), 8)
    c.move_to(300, 1090); c.arc(300, 1090, 210, -math.pi / 2, -math.pi / 2 + 0.25); c.close_path()
    fs(c, rgb('#f4d35e'), 8)
    T(c, '4%', 330, 860, 120, WHITE, outline=(INK, 14), kind=None)
    # face
    person(c, 760, 2080, 3.1, **CAST['ada'], mood='shocked')
    T(c, 'N2.8 TRILLION', 540, 520, 150, rgb('#fff275'), outline=(INK, 18), kind=None)
    T(c, 'ONLY 4%?', 540, 700, 170, WHITE, outline=(INK, 20), kind=None)

EP = Episode(NAME, 'Africa\'s biggest IPO. The public got 4%.', BEATS, VOICES, rate='+6%', mood='warm',
             seed=338982852 % 1000, bpm=88, thumb=cover)

_orig_build = L.build_timeline
def _build(ep, allow_net=True):
    end = _orig_build(ep, allow_net)
    L.SKIT_T0 = _skit_t0(ep)
    return end
L.build_timeline = _build

if __name__ == '__main__':
    L.main(EP, __file__)
