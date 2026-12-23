"""
megamusk_scenes.py - action scenes for "Elon Can't Be in the Room for His Own $3.5 Trillion Merger" (MindScope).
Each scene is f(c, k, tg, **kw); k = 0..1 progress through the spoken line.
Layout rule: feet at y ~1000-1040, faces ~ y 560-760; labels/tags above y 430 or in an empty side column.
Motifs: the CAR-ROCKET (a red car body bolted to a white rocket) and the COMMITTEE DOOR he must wait outside.
"""
import math
import engine as E
from engine import *
from lively import *

ELON = dict(skin='#f2d2b6', shirt='#1d1d22', jacket='#1d1d22', hair='#3a2a20', style='short', pants='#1d1d22')
DENHOLM = dict(skin='#f2d2b6', shirt='#f2f2f2', jacket='#2f5e8a', hair='#d8b060', style='bob')
YEL = rgb('#f4d35e'); RED_ = rgb('#d62f2f'); GREEN = rgb('#2e7d5b'); SKY = rgb('#7ec0ee')


def room(c, wall='#f3e6cc', floor='#c9a27a', night=False, fy=800, clock_h=9.2):
    """office set without any wall poster text (the shared office() has a leftover 'Q3' poster)."""
    bg(c, wall, wall, floor, fy)
    cam(c, 0.85)
    window(c, 1220, 120, 520, 360, night)
    wall_clock(c, 260, 200, 60, clock_h)
    cam(c, 1.0)
    cabinet(c, 1780, fy)
    plant(c, 140, fy, 1.2)


def news(c, k, tg, head=('HEADLINE',), sub='REPORTS'):
    """one newspaper, headline on up to two lines, nothing stacked on top of anything else."""
    bg(c, '#2b2f3a', '#1a1d24', '#2b2f3a', 1100)
    cam(c, 1.0)
    kk = ease(clamp(k * 4.5))
    c.save(); c.translate(960, 540); c.rotate((1 - kk) * 3); c.scale(max(kk, 1e-3), max(kk, 1e-3))
    rr(c, -480, -330, 960, 660, 6); fs(c, rgb('#f3ead2'), 6)
    text(c, 'THE DAILY LEDGER', 0, -250, 52, INK); line(c, -440, -220, 440, -220, 4)
    for j, h in enumerate(head): text(c, h, 0, -130 + j * 90, 76, INK, maxw=880)
    text(c, sub, 0, -130 + len(head) * 90 + 10, 40, rgb('#c8312c'), maxw=880)
    for q in range(4): c.rectangle(-420, 120 + q * 44, 840 - (q % 2) * 260, 16); fill(c, rgb('#b8ad94'))
    c.restore()


def money(v):
    if v >= 1e12: return '$%.1fT' % (v / 1e12)
    if v >= 1e9: return '$%.0fB' % (v / 1e9)
    if v >= 1e6: return '$%.0fM' % (v / 1e6)
    return '$' + '{:,.0f}'.format(v)


def name_label(c, s, k):
    lower_label(c, s, clamp(k * 3) * (1 - smooth((k - 0.85) / 0.15)))


# ------------------------------------------------------------------ motif 1: the car-rocket
def carrocket_obj(c, x, y, s=1.0, gap=0.0, tape=0.0, flame=0.0, tg=0.0):
    """car body (left) bolted to a rocket (right). gap pulls them apart; tape 0..1 wraps them."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # rocket (right half)
    c.save(); c.translate(gap / 2, 0)
    rr(c, 0, -170, 360, 150, 30); fs(c, (0.96, 0.96, 0.98), 6)
    poly(c, [(360, -170), (470, -95), (360, -20)]); fs(c, (0.96, 0.96, 0.98), 6)
    for j in range(3): c.arc(110 + j * 80, -95, 22, 0, 2 * math.pi); fs(c, rgb('#9fd3ff'), 4)
    poly(c, [(60, -170), (20, -240), (140, -170)]); fs(c, RED_, 5); poly(c, [(60, -20), (20, 50), (140, -20)]); fs(c, RED_, 5)
    text(c, 'SPACEX', 190, -30, 34, INK)
    c.restore()
    # car (left half)
    c.save(); c.translate(-gap / 2, 0)
    rr(c, -380, -150, 390, 120, 26); fs(c, RED_, 6)
    poly(c, [(-300, -150), (-240, -225), (-80, -225), (-30, -150)]); fs(c, RED_, 6)
    poly(c, [(-280, -155), (-235, -210), (-165, -210), (-165, -155)]); fill(c, rgb('#cfe8ff'))
    poly(c, [(-150, -155), (-150, -210), (-90, -210), (-50, -155)]); fill(c, rgb('#cfe8ff'))
    for wx in (-300, -90):
        c.arc(wx, -25, 48, 0, 2 * math.pi); fs(c, rgb('#2a2a2a'), 5); c.arc(wx, -25, 20, 0, 2 * math.pi); fs(c, (0.8, 0.8, 0.8), 3)
    text(c, 'TESLA', -200, -60, 34, (1, 1, 1))
    c.restore()
    if tape > 0 and gap < 5:
        for j in range(3):
            a = clamp(tape * 3 - j)
            if a > 0: rr(c, -30, -175 + j * 55, 60 * a, 34, 6); fs(c, rgb('#c9b38a'), 3)
    if flame > 0:
        for j in range(3):
            fl = 1 + 0.2 * math.sin(tg * 20 + j)
            poly(c, [(-380, -120 + j * 30), (-380 - 160 * flame * fl, -105 + j * 30), (-380, -90 + j * 30)]); fill(c, rgb(('#ff9a3c', '#ffd27a', '#e8492c')[j]))
    c.restore()


def launchpad(c, tg, dusk=True):
    cam(c, 0.6)
    vgrad(c, -500, -400, W + 1000, H + 800, rgb('#3a3a7a') if dusk else rgb('#8fd0f0'), rgb('#f6a96a') if dusk else rgb('#f0f8ff'))
    if dusk: glow(c, 1500, 640, 420, rgb('#ffe9a8'), 0.7); c.arc(1500, 700, 110, 0, 2 * math.pi); fill(c, rgb('#ffd27a'))
    cam(c, 0.8)
    for i in range(4): rr(c, -200 + i * 650, 520, 60, 360, 4); fs(c, rgb('#8a8f9a'), 4)
    c.rectangle(-500, 860, W + 1000, 500); fill(c, rgb('#c9b38a'))
    cam(c, 1.0)
    c.rectangle(-500, 960, W + 1000, 400); fill(c, rgb('#9a9a9a'))
    for j in range(4):
        t = (tg * 0.1 + j / 4) % 1
        c.arc(-100 + t * 2200, 180 + j * 30, 30, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.5)


def carrocket(c, k, tg, mode='hero', label=None):
    launchpad(c, tg, dusk=mode in ('hero', 'end'))
    cam(c, 1.0)
    if mode == 'hero':
        carrocket_obj(c, 960, 960, 1.25, tape=1, flame=0.3, tg=tg)
        P(c, ELON, 1000, 700, 0.75, armL=2.3, armR=2.3, mood='happy')
        tag(c, 960, 170, 'ELON MUSK - CEO OF TESLA AND SPACEX', (k - 0.05) / 0.25, size=48)
    elif mode == 'build':
        g = 600 * (1 - ease(clamp(k * 1.6)))
        carrocket_obj(c, 960, 960, 1.2, gap=g, tape=clamp(k * 2 - 1))
        if label: tag(c, 960, 200, label, (k - 0.3) / 0.25, size=56)
    elif mode == 'split':
        g = 500 * ease(clamp(k * 1.4))
        carrocket_obj(c, 960, 960, 1.2, gap=g)
        for j, x in enumerate((560, 960, 1360)):
            if k * 3 > j * 0.6: text(c, '?', x, 330, 140, YEL)
    elif mode == 'end':
        carrocket_obj(c, 960, 960, 1.2, gap=180, tape=0)
        rr(c, 900, 480, 120, 70, 10); fs(c, (1, 1, 1), 5); text(c, 'GLUE?', 960, 530, 40, INK)
    if label and mode != 'build': tag(c, 960, 200, label, (k - 0.3) / 0.25, size=56)


# ------------------------------------------------------------------ motif 2: the committee door
def hallway(c, tg):
    bg(c, '#e8e1d4', '#e8e1d4', '#9a8a74', 860)
    cam(c, 1.0)
    c.rectangle(-500, 300, W + 1000, 14); fill(c, rgb('#c9bca6'))
    for x in (200, 1720): rr(c, x - 40, 150, 80, 120, 8); fs(c, rgb('#fff3c4'), 4); glow(c, x, 210, 160, rgb('#fff3c4'), 0.3)


def door(c, k, tg, mode='outside', label=None):
    if mode in ('inside', 'tesla', 'spacex', 'twochairs', 'no'):
        room(c, '#efe6d6', '#9a7a5a', clock_h=10 + k)
        cam(c, 1.0)
        rr(c, 260, 600, 1400, 60, 10); fs(c, rgb('#6b4128'), 6)
        if mode == 'twochairs':
            for x, side in ((560, 'TESLA SIDE'), (1360, 'SPACEX SIDE')):
                rr(c, x - 90, 470, 180, 230, 20); fs(c, rgb('#3a3a46'), 5)
                rr(c, x - 110, 600, 220, 70, 8); fs(c, (1, 1, 1), 4); text(c, 'E. MUSK', x, 648, 40, INK)
                text(c, side, x, 430, 44, INK)
            tag(c, 960, 160, 'SAME MAN, BOTH SIDES', (k - 0.4) / 0.25, size=56)
        else:
            for j in range(3):
                P(c, gen(j + 1, **SUIT), 440 + j * 170, 1000, 0.82, seed=j, armR=1.4 if (tg * 1.3 + j) % 2 < 1 else 0.3)
                P(c, gen(j + 5, **SUIT), 1180 + j * 170, 1000, 0.82, flip=True, seed=j + 3, armR=1.4 if (tg * 1.1 + j) % 2 > 1 else 0.3)
            n = int(1 + 8 * clamp(k * 1.2))
            for j in range(n): rr(c, 900 - j * 3, 590 - j * 8, 120, 14, 3); fs(c, (1, 1, 1), 2)
            c.arc(1700, 200, 70, 0, 2 * math.pi); fs(c, (1, 1, 1), 5)
            line(c, 1700, 200, 1700 + 50 * math.sin(tg * 2), 200 - 50 * math.cos(tg * 2), 5)
            lab = {'inside': 'SPECIAL COMMITTEES', 'tesla': "TESLA'S COMMITTEE", 'spacex': "SPACEX'S COMMITTEE: 6 DIRECTORS", 'no': 'THEY CAN SAY NO'}[mode]
            tag(c, 760, 170, lab, (k - 0.1) / 0.25, size=52)
            if mode == 'no': stamp(c, 960, 470, 'NO', (k - 0.5) / 0.25, size=110, rot=-0.1)
            if mode == 'tesla': name_label(c, 'ROBYN DENHOLM, TESLA CHAIR - LEADS TESLA COMMITTEE', k)
        return
    hallway(c, tg)
    cam(c, 1.0)
    op = ease(clamp(k * 1.5)) if mode == 'open' else 0.0
    rr(c, 760, 330, 420, 600, 8); fs(c, rgb('#3a2a20'), 8)
    if op > 0:
        c.rectangle(770, 340, 400 * op, 580); fill(c, rgb('#fff3c4')); glow(c, 960, 640, 400 * op, rgb('#fff3c4'), 0.6 * op)
    rr(c, 780 + 380 * op, 350, max(1, 380 * (1 - op)), 570, 6); fs(c, rgb('#6b4128'), 6)
    if op < 0.5:
        rr(c, 800, 420, 340, 150, 10); fs(c, (1, 1, 1), 5)
        text(c, 'SPECIAL COMMITTEE', 970, 480, 40, INK, maxw=320); text(c, 'IN SESSION', 970, 540, 48, RED_)
        c.arc(1130, 660, 14, 0, 2 * math.pi); fs(c, GOLD, 3)
    rr(c, 160, 840, 460, 40, 8); fs(c, rgb('#8a5a3a'), 5)
    for x in (190, 590): line(c, x, 880, x, 1000, 10)
    P(c, ELON, 400, 1000, 1.05, mood='neutral' if mode != 'key' else 'happy', armR=0.3, seed=0.4)
    if mode == 'key':
        c.save(); c.translate(500, 760); c.rotate(-0.4); c.arc(0, 0, 26, 0, 2 * math.pi); fs(c, GOLD, 5); rr(c, 20, -8, 80, 16, 4); fs(c, GOLD, 4); c.restore()
    if label: tag(c, 1500, 240, label, (k - 0.25) / 0.25, size=52)


def committee_talk(c, k, tg, talk=None):
    room(c, '#efe6d6', '#9a7a5a', clock_h=11)
    cam(c, 1.0)
    rr(c, 260, 760, 1400, 70, 10); fs(c, rgb('#6b4128'), 6)
    ta = talk('DIRECTOR_A') if talk else 0; tb = talk('DIRECTOR_B') if talk else 0
    P(c, gen(2, **SUIT), 680, 1040, 1.1, mouth=ta, armR=1.0 if ta > 0.05 else -0.1, seed=0.3)
    P(c, gen(6, **SUIT), 1240, 1040, 1.1, flip=True, mouth=tb, armR=1.0 if tb > 0.05 else -0.1, seed=1.2)


# ------------------------------------------------------------------ the IPO day
def ipo_bell(c, k, tg, mode='price'):
    bg(c, '#1d2a4a', '#2b3a66', '#3a3a46', 880)
    cam(c, 0.85)
    for i in range(12): rr(c, -300 + i * 210, 120, 180, 110, 6); fs(c, rgb('#0b1016'), 3)
    rr(c, 260, 120, 1400, 120, 10); fs(c, rgb('#0b1016'), 5)
    p = {'price': (135, 135), 'climb': (135, 161), 'trillion': (161, 161)}[mode]
    v = lerp(p[0], p[1], ease(clamp(k * 1.4)))
    text(c, 'SPCX  $%.2f' % v, 960, 205, 80, rgb('#7fe08a'))
    cam(c, 1.0)
    rr(c, 640, 320, 640, 150, 12); fs(c, rgb('#2f5e8a'), 6); text(c, 'NEW LISTING', 960, 415, 60, (1, 1, 1))
    c.arc(330, 640, 70, math.pi, 2 * math.pi); c.close_path(); fs(c, GOLD, 5); line(c, 330, 570, 330, 540, 6)
    for j in range(3): P(c, gen(j + 2, **SUIT), 760 + j * 200, 1040, 0.85, armL=2.4 if k > 0.3 else 0.3, armR=2.4 if k > 0.3 else 0.3, mood='happy', seed=j)
    for j in range(30):
        t = (tg * 0.5 + j / 30) % 1
        c.save(); c.translate((j * 137) % 1920, -50 + 1100 * t); c.rotate(t * 9 + j)
        c.rectangle(-8, -14, 16, 28); fill(c, rgb(('#e8492c', '#f4d35e', '#4fa3ff', '#7fe08a')[j % 4])); c.restore()
    if mode == 'price': tag(c, 1550, 420, 'PRICED: $135', (k - 0.3) / 0.25, size=56)
    if mode == 'climb': tag(c, 1550, 420, '+19% DAY ONE', (k - 0.5) / 0.25, size=56)
    if mode == 'trillion': tag(c, 1550, 420, 'FIRST TRILLIONAIRE', (k - 0.2) / 0.25, size=52)


def flipboard(c, k, tg, label='SPACEX VALUE', v0=0, v1=2.1e12, sub='JUNE 12, 2026'):
    bg(c, '#eef2f6', '#eef2f6', '#a8b4c0', 900)
    cam(c, 1.0)
    rr(c, 260, 260, 1400, 420, 20); fs(c, rgb('#1d1b3a'), 8)
    text(c, label, 960, 350, 60, (1, 1, 1))
    v = lerp(v0, v1, ease(clamp(k * 1.3)))
    s = '$%.2f TRILLION' % (v / 1e12) if v >= 1e11 else money(v)
    text(c, s, 960, 540, 140, YEL, maxw=1300)
    text(c, sub, 960, 760, 50, INK)


def cheque(c, k, tg, amount='$75 BILLION', title='RAISED IN THE IPO', payee='SPACEX'):
    bg(c, '#e8f0e0', '#e8f0e0', '#a8b8a0', 880)
    cam(c, 1.0)
    kk = back(clamp(k * 2))
    c.save(); c.translate(960, 480); c.rotate(-0.04); c.scale(max(kk, 1e-3), max(kk, 1e-3))
    rr(c, -520, -220, 1040, 440, 16); fs(c, rgb('#e6f4e6'), 6)
    text(c, 'PAY TO: ' + payee, -470, -130, 44, INK, align='l'); text(c, amount, 0, 40, 130, GREEN, maxw=940)
    text(c, title, 0, 150, 42, INK, maxw=940); c.restore()


def lemonade(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#fff4d8')); cam(c, 1.0)
    c.rectangle(-500, 820, W + 1000, 400); fill(c, rgb('#7cbf4a'))
    rr(c, 300, 560, 560, 300, 10); fs(c, rgb('#f2e2c0'), 6); rr(c, 280, 380, 600, 80, 10); fs(c, YEL, 6)
    text(c, 'LEMONADE', 580, 440, 60, INK)
    for j in range(3): rr(c, 380 + j * 140, 500, 70, 60, 8); fs(c, rgb('#fff6a8'), 4)
    P(c, gen(3, style='bob', shirt='#e1a33a'), 580, 1000, 0.75, mood='happy')
    rr(c, 1080, 200, 640, 180, 14); fs(c, (1, 1, 1), 5)
    text(c, 'SALES: $100 a year', 1400, 275, 52, INK); text(c, 'PRICE: $9,000', 1400, 350, 62, RED_, a=clamp(k * 2.5 - 0.8))
    P(c, gen(1, **SUIT), 1400, 1000, 1.0, flip=True, mood='shocked' if k > 0.5 else 'neutral', armR=1.6)
    tag(c, 1400, 520, '90 x SALES', (k - 0.55) / 0.25, size=60)


def ledger(c, k, tg):
    bg(c, '#f2ece2', '#f2ece2', '#b8a890', 900)
    cam(c, 1.0)
    document(c, 960, 480, 1100, 560, 'SPACEX, 2025', ['revenue: $18.7 billion', 'profit: none (a loss)', 'price: ~90x yearly sales'],
             highlight=1, hk=clamp(k * 2 - 0.5))


def xai_merge(c, k, tg, mode='buy'):
    bg(c, '#e6eef8', '#e6eef8', '#9aa8b8', 880)
    cam(c, 1.0)
    t = ease(clamp(k * 1.4))
    rr(c, 260, 260, 640, 560, 14); fs(c, (0.96, 0.96, 0.98), 6); text(c, 'SPACEX', 580, 340, 70, INK)
    bx = lerp(1300, 620, t) if mode == 'buy' else 620
    rr(c, bx - 160, 480, 320, 280, 14); fs(c, rgb('#2b2f3a'), 6); text(c, 'xAI', bx, 590, 80, (1, 1, 1))
    rr(c, bx - 90, 650, 180, 80, 10); fs(c, (1, 1, 1), 4); text(c, '+ X', bx, 705, 50, INK)
    if mode == 'buy':
        tag(c, 1450, 220, 'FEBRUARY 2026', (k - 0.05) / 0.25, size=56)
        tag(c, 1450, 360, 'TOGETHER: ~$1.25T', (k - 0.55) / 0.25, size=50, col='#7fe08a')
    elif mode == 'stack':
        for j, s in enumerate(('ROCKETS', 'AI', 'SOCIAL MEDIA')):
            a = clamp(k * 3.5 - j * 0.8)
            rr(c, 1120, 240 + j * 180, 520, 130, 14); fs(c, rgb(('#4f7cac', '#6b5b95', '#e1a33a')[j]), 5, a); text(c, s, 1380, 325 + j * 180, 60, (1, 1, 1), a=a)
    elif mode in ('tesla2b', 'convert'):
        rr(c, 1200, 500, 420, 260, 14); fs(c, RED_, 6); text(c, 'TESLA', 1410, 600, 70, (1, 1, 1))
        t2 = ease(clamp(k * 1.5 - 0.2))
        x = lerp(1200, 800, t2)
        c.save(); c.translate(x, 440 - 120 * math.sin(math.pi * t2)); rr(c, -100, -40, 200, 80, 10); fs(c, CASH, 4); text(c, '$2B', 0, 18, 50, INK); c.restore()
        if mode == 'convert':
            stamp(c, 1410, 880, 'NOW SPACEX SHARES', (k - 0.5) / 0.25, size=56, rot=-0.03)
        else:
            tag(c, 1410, 240, 'JANUARY 2026', (k - 0.05) / 0.25, size=56)


# ------------------------------------------------------------------ ownership & the two pockets
def pizza(c, x, y, r, parts, a=1.0, knife=None):
    """parts: [(fraction, colour, label)]"""
    a0 = -math.pi / 2
    c.arc(x, y, r + 22, 0, 2 * math.pi); fs(c, rgb('#d9a05a'), 6, a)
    for f, col, lab in parts:
        a1 = a0 + 2 * math.pi * f
        c.move_to(x, y); c.arc(x, y, r, a0, a1); c.close_path(); fs(c, rgb(col), 5, a)
        for j in range(3):
            am = a0 + (a1 - a0) * (0.25 + 0.25 * j)
            if (a1 - a0) > 0.5: c.arc(x + math.cos(am) * r * 0.84, y + math.sin(am) * r * 0.84, r * 0.06, 0, 2 * math.pi); fill(c, rgb('#b8312c'), a)
        if lab:
            am = (a0 + a1) / 2; text(c, lab, x + math.cos(am) * r * 0.45, y + math.sin(am) * r * 0.45 + 18, r * 0.15, (1, 1, 1), a=a, maxw=r * 0.8)
        a0 = a1
    if knife is not None:
        c.save(); c.translate(x, y); c.rotate(knife); rr(c, -8, -r - 80, 16, r + 40, 6); fs(c, (0.85, 0.87, 0.9), 4); rr(c, -14, -r - 160, 28, 90, 8); fs(c, rgb('#3a2a20'), 4); c.restore()


def ownership(c, k, tg, mode='spacex'):
    bg(c, '#fdf2e0', '#fdf2e0', '#c9a27a', 880)
    cam(c, 1.0)
    if mode == 'float':
        pizza(c, 760, 520, 300, [(0.04, '#e8492c', '4%'), (0.96, '#f2c14e', 'NOT FOR SALE')])
        tag(c, 1450, 260, 'ONLY ~4% TRADED', (k - 0.3) / 0.25, size=56)
        return
    own = {'spacex': 0.42, 'tesla': 0.20}[mode]
    f = own * ease(clamp(k * 1.5))
    pizza(c, 640, 520, 300, [(f, '#1d1d22', '%d%%' % round(f * 100) if f > 0.08 else ''), (1 - f, '#f2c14e', '')])
    text(c, 'SPACEX: OWNS' if mode == 'spacex' else 'TESLA: OWNS', 640, 160, 60, INK)
    P(c, ELON, 1500, 1020, 1.0, flip=True, mood='happy')
    if mode == 'spacex':
        rr(c, 1080, 200, 160, 560, 14); fs(c, (1, 1, 1), 5)
        h = 540 * 0.84 * ease(clamp(k * 1.5 - 0.6)); c.rectangle(1090, 750 - h, 140, h); fill(c, RED_)
        text(c, 'VOTES', 1160, 800, 44, INK); text(c, '84%', 1160, 740 - h, 50, INK, a=clamp(k * 3 - 2))
    else:
        tag(c, 1180, 300, '+304M OPTIONS, JUNE', (k - 0.5) / 0.25, size=44)


def both_sides(c, k, tg, mode='intro'):
    bg(c, '#eef4fb', '#eef4fb', '#a8b8c8', 880)
    cam(c, 1.0)
    for x, lab, pct, col in ((360, 'SPACEX', '42%', '#2b2f3a'), (1560, 'TESLA', '20%', '#d62f2f')):
        rr(c, x - 170, 520, 340, 320, 16); fs(c, rgb(col), 6); text(c, lab, x, 600, 60, (1, 1, 1)); text(c, 'his share: ' + pct, x, 680, 44, (1, 1, 1))
    P(c, ELON, 960, 1020, 1.05, armL=1.6, armR=1.6, mood='worried' if mode in ('lose', 'net') else 'neutral')
    if mode in ('pay', 'gain', 'lose'):
        for j in range(5):
            t = (tg * 0.7 + j / 5) % 1
            x = lerp(500, 1400, t); y = 470 - 220 * math.sin(math.pi * t)
            rr(c, x - 45, y - 26, 90, 52, 8); fs(c, CASH, 4); text(c, '$1', x, y + 14, 36, INK)
        text(c, 'SpaceX pays more for Tesla...', 960, 180, 54, INK)
    if mode == 'net': text(c, 'SpaceX pays more for Tesla...', 960, 180, 54, INK)
    if mode in ('gain', 'net'): tag(c, 1560, 400, '+20 cents', (k - 0.2) / 0.25, size=60, col='#7fe08a')
    if mode in ('lose', 'net'): tag(c, 360, 400, '-42 cents', (k - 0.2) / 0.25 if mode == 'lose' else 1, size=60, col='#ff8a7a')
    if mode == 'net':
        stamp(c, 960, 300, 'NET: -22 cents', (k - 0.35) / 0.25, size=80, rot=-0.05)


def pizza_split(c, k, tg, mode='whole'):
    bg(c, '#fdf2e0', '#fdf2e0', '#c9a27a', 880)
    cam(c, 1.0)
    if mode == 'whole':
        s = ease(clamp(k * 1.5))
        pizza(c, 960, 560, 120 + 260 * s, [(1.0, '#f2c14e', '')])
        rr(c, 960 - 330 * s, 500 - 10, 660 * s + 1, 130, 20); fs(c, (1, 1, 1), 5, s)
        text(c, '$3.5 TRILLION', 960, 590, 100 * s + 1, RED_, maxw=600 * s + 1)
        text(c, 'SPACEX + TESLA', 960, 140, 64, INK)
        return
    if mode == 'split':
        f = 0.57
        pizza(c, 760, 540, 340, [(f * ease(clamp(k * 1.5)) + 1e-3, '#2b2f3a', 'SPACEX 57%'), (1 - f * ease(clamp(k * 1.5)) - 1e-3, '#d62f2f', 'TESLA 43%')])
        rr(c, 1260, 300, 520, 300, 14); fs(c, (1, 1, 1), 5)
        text(c, '$2.0T / $3.5T = 57%', 1520, 400, 48, INK); text(c, '$1.5T / $3.5T = 43%', 1520, 500, 48, INK, a=clamp(k * 3 - 1))
        return
    if mode in ('wobble', 'ratio'):
        f = 0.57 + 0.06 * math.sin(tg * 2.2)
        pizza(c, 760, 540, 340, [(f, '#2b2f3a', 'SPACEX'), (1 - f, '#d62f2f', 'TESLA')], knife=2 * math.pi * f - math.pi / 2 + math.pi / 2)
        tag(c, 1500, 260, 'THE EXCHANGE RATIO' if mode == 'ratio' else 'PRICES MOVE DAILY', (k - 0.15) / 0.25, size=50)
        return
    if mode == 'onepct':
        pizza(c, 760, 540, 340, [(0.57, '#2b2f3a', ''), (0.01, '#f4d35e', ''), (0.42, '#d62f2f', '')])
        tag(c, 1450, 260, '1% OF THE PIE', (k - 0.1) / 0.25, size=56)
        tag(c, 1450, 420, '= $35 BILLION', (k - 0.4) / 0.25, size=70, col='#7fe08a')
        text(c, '= about $100 per American', 1450, 600, 50, INK, a=clamp(k * 3 - 0.9))


def swap(c, k, tg, mode='spacex_buys'):
    bg(c, '#eef0e6', '#eef0e6', '#9a9a8a', 820)
    cam(c, 1.0)
    if mode == 'spacex_buys':
        t = ease(clamp(k * 1.4))
        for j in range(4):
            x = lerp(420, 1500, t) if j % 2 == 0 else lerp(1500, 420, t)
            col = '#d62f2f' if j % 2 == 0 else '#2b2f3a'
            c.save(); c.translate(x, 330 + j * 60); rr(c, -110, -40, 220, 80, 10); fs(c, rgb(col), 5)
            text(c, 'TESLA SHARE' if j % 2 == 0 else 'SPACEX SHARE', 0, 14, 34, (1, 1, 1), maxw=200); c.restore()
        P(c, gen(4), 300, 1000, 1.0, armR=1.6, seed=1); P(c, gen(0, **SUIT), 1620, 1000, 1.0, flip=True, armR=1.6, seed=2)
        tag(c, 960, 230, 'OPTION 1: ALL-STOCK SWAP', (k - 0.1) / 0.25, size=50)
    else:
        a = ease(clamp(k * 1.5))
        rr(c, 460, 220, 1000, 600, 20); fs(c, rgb('#f6efe2'), 6, a); text(c, 'NEW PARENT CO.', 960, 300, 64, INK, a=a)
        rr(c, 560, 420, 360, 300, 14); fs(c, rgb('#2b2f3a'), 5); text(c, 'SPACEX', 740, 590, 56, (1, 1, 1))
        rr(c, 1000, 420, 360, 300, 14); fs(c, RED_, 5); text(c, 'TESLA', 1180, 590, 56, (1, 1, 1))
        tag(c, 1650, 150, 'OPTION 2', (k - 0.1) / 0.25, size=50)


def forecast(c, k, tg):
    bg(c, '#eef2f6', '#eef2f6', '#a8b4c0', 900)
    cam(c, 1.0)
    for j, (yr, v) in enumerate(((2026, 49.1), (2027, 0), (2028, 336))):
        if v == 0: continue
        x = 560 + j * 400; h = 560 * v / 336 * ease(clamp(k * 1.4 - j * 0.3))
        rr(c, x - 110, 860 - h, 220, max(h, 1), 10); fs(c, rgb('#4f7cac'), 5)
        text(c, str(yr), x, 920, 54, INK)
        if h > 40: text(c, '$%gB' % v, x, 840 - h, 60, INK)
    text(c, 'SPACEX REVENUE: ANALYST FORECAST', 960, 240, 56, INK)
    tag(c, 900, 420, 'x7 IN TWO YEARS?', (k - 0.6) / 0.25, size=50)


def cars(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#f0f8ff')); cam(c, 1.0)
    c.rectangle(-500, 800, W + 1000, 500); fill(c, rgb('#8a8a8a'))
    for j in range(20): c.rectangle(-500 + j * 140 - (tg * 200) % 140, 880, 70, 12); fill(c, (1, 1, 1))
    rr(c, 260, 560, 1200, 30, 8); fs(c, rgb('#5a6070'), 5)
    n = 6 - int(2 * clamp(k * 1.5))
    for j in range(n):
        x = 340 + j * 190; rr(c, x, 500, 160, 60, 14); fs(c, RED_, 4); c.arc(x + 35, 562, 16, 0, 2 * math.pi); fs(c, INK, 3); c.arc(x + 125, 562, 16, 0, 2 * math.pi); fs(c, INK, 3)
    for j in range(6 - n): c.save(); c.translate(1300 + j * 120, 520 + 200 * clamp(k * 2 - 1)); c.rotate(0.5); text(c, '?', 0, 0, 80, RED_); c.restore()
    rr(c, 1460, 520, 220, 230, 14); fs(c, (0.96, 0.96, 0.98), 5)
    tag(c, 960, 200, '1.63M CARS IN 2025: 2ND DROP', (k - 0.1) / 0.25, size=50)
    text(c, 'PROFIT: -46%', 960, 360, 70, RED_, a=clamp(k * 3 - 1.2))


def robots(c, k, tg):
    bg(c, '#e6f0f6', '#e6f0f6', '#9aa8b8', 880)
    cam(c, 1.0)
    for j in range(3):
        x = 320 + j * 240; a = clamp(k * 3 - j * 0.5)
        if a <= 0: continue
        c.save(); c.translate(x, 1000); c.scale(a, a)
        rr(c, -50, -330, 100, 110, 30); fs(c, (0.92, 0.93, 0.95), 5); rr(c, -36, -300, 72, 30, 12); fill(c, INK)
        rr(c, -60, -210, 120, 150, 20); fs(c, (0.92, 0.93, 0.95), 5)
        for dx in (-30, 30): line(c, dx, -60, dx, 0, 14)
        c.restore()
    rr(c, 1080, 760, 640, 160, 40); fs(c, rgb('#f4d35e'), 6); text(c, 'NO DRIVER', 1400, 860, 56, INK)
    for wx in (1180, 1620): c.arc(wx, 920, 50, 0, 2 * math.pi); fs(c, INK, 4)
    tag(c, 960, 200, 'ROBOTAXIS + ROBOTS', (k - 0.1) / 0.25, size=56)


def votes_meter(c, k, tg, mode='classes'):
    bg(c, '#f4eee2', '#f4eee2', '#b8a890', 900)
    cam(c, 1.0)
    if mode == 'classes':
        for j, (lab, n, col) in enumerate((('MUSK CLASS: 10 VOTES / SHARE', 10, '#2b2f3a'), ('PUBLIC CLASS: 1 VOTE / SHARE', 1, '#4f7cac'))):
            y = 300 + j * 300
            text(c, lab, 960, y - 70, 54, INK)
            m = int(n * clamp(k * 1.6 - j * 0.3))
            for i in range(m): rr(c, 520 + i * 90, y, 70, 110, 10); fs(c, rgb(col), 4)
            if j == 1 and m: text(c, '1', 555, y + 75, 50, (1, 1, 1))
        return
    bx = (520, 1400)
    for x, lab, col in ((bx[0], 'TESLA', '#d62f2f'), (bx[1], 'SPACEX', '#2b2f3a')):
        rr(c, x - 220, 260, 440, 520, 12); fs(c, rgb(col), 6); text(c, lab, x, 350, 70, (1, 1, 1))
    text(c, '1 share = 1 vote', bx[0], 450, 40, (1, 1, 1)); text(c, 'Musk: 80%+ of votes', bx[1], 450, 40, (1, 1, 1))
    for j in range(5):
        t = clamp(k * 1.4 - j * 0.12)
        P(c, gen(j + 1), lerp(bx[0] + 40, bx[1] - 40, ease(t)), 1000, 0.6, walk=1 if 0 < t < 1 else 0, seed=j)


# ------------------------------------------------------------------ the vote
def vote_hall(c, k, tg, mode='line'):
    bg(c, '#eef0f4', '#eef0f4', '#a8b0bc', 900)
    cam(c, 1.0)
    jx, jy, jw, jh = 760, 200, 400, 640
    lvl = {'line': 0, 'grey': 0, 'musk': 0.2 * ease(clamp(k * 1.5)), 'crowd': 0.2 + 0.3 * ease(clamp(k * 1.3)), 'all': 0.5}[mode]
    c.rectangle(jx + 8, jy + jh - jh * lvl, jw - 16, jh * lvl); fill(c, rgb('#7fc46a'))
    if mode in ('musk', 'crowd', 'all'):
        h20 = jh * 0.2; c.rectangle(jx + 8, jy + jh - h20, jw - 16, h20); fill(c, rgb('#2b2f3a'))
        text(c, 'MUSK ~20%', jx + jw / 2, jy + jh - 40, 44, (1, 1, 1))
    rr(c, jx, jy, jw, jh, 30); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    y50 = jy + jh / 2; c.set_dash([20, 14]); line(c, jx - 60, y50, jx + jw + 60, y50, 6, RED_); c.set_dash([])
    text(c, '50% OF ALL SHARES', jx + jw + 80, y50 + 16, 46, RED_, align='l')
    if mode == 'grey':
        for j in range(8):
            t = (tg * 0.6 + j / 8) % 1
            c.save(); c.translate(260 + (j % 4) * 90, 420 + (j // 4) * 200 + 30 * math.sin(t * 6)); rr(c, -36, -46, 72, 92, 6); fs(c, rgb('#b8bcc4'), 4)
            text(c, 'NO', 0, 14, 36, INK); c.restore()
        tag(c, 400, 230, 'NOT VOTED = NO', (k - 0.2) / 0.25, size=50)
    if mode == 'crowd':
        for j in range(6): P(c, gen(j), 160 + j * 95, 1000, 0.45, seed=j)
    if mode == 'line': tag(c, 1500, 220, 'NOT "MOST VOTES CAST"', (k - 0.5) / 0.25, size=44)


def school_vote(c, k, tg):
    room(c, '#e8f0e0', '#a8b8a0', clock_h=8.5)
    cam(c, 1.0)
    rr(c, 300, 150, 900, 360, 10); fs(c, rgb('#2a4a3a'), 8)
    text(c, 'CLASS VOTE', 750, 240, 60, (1, 1, 1)); text(c, 'absent = NO', 750, 330, 64, rgb('#ffb0a0'), a=clamp(k * 2.5 - 0.5))
    for i in range(10):
        x = 280 + i * 140
        rr(c, x - 50, 820, 100, 60, 6); fs(c, rgb('#b8864a'), 4)
        if i % 3 != 1: P(c, gen(i), x, 900, 0.5, seed=i, armR=2.4 if i % 2 else 0.2)
        else: text(c, 'NO', x, 790, 40, RED_, a=clamp(k * 2.5 - 0.8))


def autovote(c, k, tg):
    bg(c, '#eef4fb', '#eef4fb', '#a8b8c8', 880)
    cam(c, 1.0)
    rr(c, 700, 120, 520, 860, 60); fs(c, rgb('#1d1b2a'), 8); rr(c, 730, 190, 460, 720, 20); fill(c, (1, 1, 1))
    text(c, 'VOTING', 960, 260, 56, INK)
    on = k > 0.45
    rr(c, 780, 360, 360, 110, 55); fs(c, rgb('#7fe08a') if on else rgb('#c0c4cc'), 5)
    c.arc(1085 if on else 835, 415, 45, 0, 2 * math.pi); fs(c, (1, 1, 1), 4)
    text(c, 'vote with the board', 960, 540, 40, INK); text(c, 'automatically', 960, 590, 40, INK)
    rr(c, 780, 660, 360, 160, 14); fs(c, rgb('#fff3c4'), 4); text(c, 'includes mergers?', 960, 720, 36, INK); text(c, 'you choose', 960, 780, 40, GREEN)
    tag(c, 1550, 260, 'SEC APPROVED', (k - 0.15) / 0.25, size=56)
    P(c, gen(4), 360, 1020, 1.0, armR=1.4, mood='happy' if on else 'neutral')


def two_signs(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#f0f8ff')); cam(c, 1.0)
    c.rectangle(-500, 820, W + 1000, 400); fill(c, rgb('#9aa3ad'))
    for x, s, col, fl in ((500, 'MORE SMALL VOICES', '#7fe08a', False), (1420, 'EASIER BOARD WINS', '#ff8a7a', True)):
        line(c, x + (60 if not fl else -60), 760, x + (60 if not fl else -60), 420, 10)
        rr(c, x - 220, 300, 440, 140, 14); fs(c, rgb(col), 6); text(c, s, x, 390, 46, INK, maxw=400)
        P(c, gen(2 if fl else 5), x, 1020, 1.0, flip=fl, armR=2.2, mood='happy' if not fl else 'worried')
    text(c, 'SUPPORTERS', 500, 180, 54, INK); text(c, 'CRITICS', 1420, 180, 54, INK)


def moving_vans(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#fff4d8')); cam(c, 1.0)
    c.rectangle(-500, 820, W + 1000, 400); fill(c, rgb('#8a8a8a'))
    rr(c, 120, 300, 300, 140, 10); fs(c, (1, 1, 1), 5); text(c, 'DELAWARE', 270, 390, 50, INK)
    rr(c, 1500, 300, 300, 140, 10); fs(c, (1, 1, 1), 5); text(c, 'TEXAS', 1650, 390, 60, INK)
    for j, (lab, col) in enumerate((('TESLA', '#d62f2f'), ('SPACEX', '#2b2f3a'))):
        x = lerp(300, 1450, ease(clamp(k * 1.3 - j * 0.15))) - j * 420
        rr(c, x - 200, 600 + j * 30, 300, 200, 12); fs(c, rgb(col), 5); rr(c, x + 100, 680 + j * 30, 120, 120, 12); fs(c, rgb('#e6eef8'), 5)
        text(c, lab, x - 50, 720 + j * 30, 50, (1, 1, 1))
        for wx in (x - 140, x + 150): c.arc(wx, 810 + j * 30, 34, 0, 2 * math.pi); fs(c, INK, 4)


def courtroom(c, k, tg, mode='solarcity'):
    bg(c, '#efe3c9', '#efe3c9', '#8a5a3a', 800)
    cam(c, 1.0)
    rr(c, 660, 420, 600, 300, 10); fs(c, rgb('#6b4128'), 6)
    P(c, gen(0, shirt='#1d1d22', style='bald', hair='#9a9a9a'), 960, 520, 0.7, seed=0.5)
    rr(c, 640, 400, 640, 60, 8); fs(c, rgb('#5a3a22'), 5)
    ang = -0.8 + 0.8 * (1 if (tg * 2) % 1 < 0.15 else 0)
    c.save(); c.translate(1160, 380); c.rotate(ang); rr(c, -10, -100, 20, 100, 6); fs(c, rgb('#8a5a3a'), 4); rr(c, -45, -130, 90, 50, 10); fs(c, rgb('#8a5a3a'), 4); c.restore()
    if mode == 'solarcity':
        y = int(lerp(2016, 2023, ease(clamp(k * 1.3))))
        rr(c, 180, 200, 300, 200, 12); fs(c, (1, 1, 1), 5); text(c, str(y), 330, 320, 90, INK)
        tag(c, 1560, 220, 'SOLARCITY CASE', (k - 0.05) / 0.25, size=50)
        tag(c, 1560, 380, '7 YEARS', (k - 0.6) / 0.25, size=60)
    elif mode == 'won':
        rr(c, 600, 820, 720, 160, 16); fs(c, (1, 1, 1), 5, clamp(k * 4 - 1))
        stamp(c, 960, 900, 'UPHELD, 2023', (k - 0.3) / 0.25, size=70, rot=-0.03)
    else:
        rr(c, 140, 160, 600, 200, 12); fs(c, (1, 1, 1), 5)
        text(c, 'TEXAS LAW:', 440, 230, 50, INK); text(c, 'harder to sue directors', 440, 300, 44, INK)
        rr(c, 1180, 160, 600, 200, 12); fs(c, (1, 1, 1), 5, clamp(k * 3 - 1))
        text(c, 'all-stock deal:', 1480, 230, 46, INK, a=clamp(k * 3 - 1)); text(c, 'no appraisal right', 1480, 300, 46, RED_, a=clamp(k * 3 - 1))


# ------------------------------------------------------------------ why merge
def terafab(c, k, tg, mode='build'):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#1d2a4a'), rgb('#4a6a9a')); cam(c, 1.0)
    c.rectangle(-500, 840, W + 1000, 400); fill(c, rgb('#5a6070'))
    h = 420 * (ease(clamp(k * 1.5)) if mode == 'build' else 1)
    rr(c, 360, 840 - h, 900, h, 6); fs(c, rgb('#d8dfe6'), 6)
    if h > 200: text(c, 'TERAFAB', 810, 840 - h + 90, 80, INK)
    for i in range(6):
        if h > 300: rr(c, 400 + i * 145, 840 - h + 140, 110, 70, 6); fs(c, rgb('#9fd3ff'), 3)
    if mode == 'build': tag(c, 1560, 240, 'AUSTIN, MARCH 2026', (k - 0.1) / 0.25, size=50)
    if mode in ('tw', 'split', 'cars'):
        for j in range(8):
            t = (tg * 0.6 + j / 8) % 1
            up = mode != 'cars' and j % 5 != 0
            x = 810 + (j - 4) * 30; y = 420 - 380 * t if up else 420 + 0 * t
            if mode == 'cars' or not up: x = 1260 + 500 * t; y = 700
            rr(c, x - 22, y - 22, 44, 44, 6); fs(c, YEL, 3)
        if mode == 'tw': tag(c, 1560, 240, '1 TERAWATT / YEAR (GOAL)', (k - 0.1) / 0.25, size=46)
        if mode == 'split':
            tag(c, 1450, 150, '80% TO SPACE', (k - 0.2) / 0.25, size=56); tag(c, 1650, 560, '20% EARTH', (k - 0.5) / 0.25, size=46)
        if mode == 'cars':
            rr(c, 1500, 770, 300, 70, 16); fs(c, RED_, 4); tag(c, 1600, 300, 'CARS + ROBOTS', (k - 0.1) / 0.25, size=50)


def satellites(c, k, tg, mode='many'):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#05070f'), rgb('#1d2a4a'))
    for i in range(80): c.arc((i * 271) % 2400 - 200, (i * 157) % 1000, 2, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.6)
    cam(c, 1.0)
    c.arc(960, 1700, 900, 0, 2 * math.pi); fs(c, rgb('#2f6fae'), 6)
    n = int(6 + 60 * clamp(k * 1.4))
    for j in range(n):
        a = j * 0.37 + tg * 0.08; r = 1000 + (j % 5) * 30
        x = 960 + math.cos(a) * r; y = 1700 - abs(math.sin(a)) * r
        if 0 < x < 1920 and y < 900:
            rr(c, x - 10, y - 6, 20, 12, 2); fs(c, (0.9, 0.9, 0.95), 2); c.rectangle(x - 30, y - 3, 18, 6); fill(c, rgb('#4f7cac')); c.rectangle(x + 12, y - 3, 18, 6); fill(c, rgb('#4f7cac'))
    if mode == 'sun':
        glow(c, 1700, 150, 300, rgb('#ffe9a8'), 0.8); c.arc(1700, 150, 80, 0, 2 * math.pi); fill(c, rgb('#ffd27a'))
        tag(c, 500, 150, 'AI IN ORBIT, SUN-POWERED', (k - 0.2) / 0.25, size=50)
    else:
        tag(c, 960, 140, 'UP TO 1,000,000 SATELLITES', (k - 0.3) / 0.25, size=56)


def scales(c, k, tg):
    bg(c, '#f4eee2', '#f4eee2', '#b8a890', 900)
    cam(c, 1.0)
    tilt = 0.12 * ease(clamp(k * 1.5))
    rr(c, 940, 300, 40, 560, 6); fs(c, GOLD, 5)
    c.save(); c.translate(960, 300); c.rotate(-tilt); rr(c, -560, -14, 1120, 28, 8); fs(c, GOLD, 5)
    for sx, lab, sub, col in ((-520, 'TESLA', 'profit $3.8B (2025)', '#d62f2f'), (520, 'SPACEX', 'still loses money', '#2b2f3a')):
        line(c, sx, 0, sx, 220, 4); rr(c, sx - 200, 220, 400, 160, 12); fs(c, rgb(col), 5)
        text(c, lab, sx, 290, 54, (1, 1, 1)); text(c, sub, sx, 350, 36, (1, 1, 1))
    c.restore()
    tag(c, 960, 150, 'THE CRITICS', (k - 0.05) / 0.25, size=56)


# ------------------------------------------------------------------ December 3
def meeting_stage(c, k, tg, mode='crowd'):
    bg(c, '#2a1a3a', '#120a1a', '#2a2030', 900)
    cam(c, 1.0)
    rr(c, 460, 140, 1000, 300, 16); fs(c, rgb('#1d1b3a'), 6)
    text(c, 'ANNUAL MEETING 2026', 960, 230, 60, (1, 1, 1))
    if mode == 'sign':
        text(c, 'MERGER: NOT ON AGENDA', 960, 330, 56, YEL, a=clamp(k * 3 - 0.3))
        text(c, 'NO QUESTIONS ON IT', 960, 400, 46, rgb('#ff8a7a'), a=clamp(k * 3 - 1.2))
    rr(c, 860, 600, 200, 140, 10); fs(c, rgb('#6b4128'), 5)
    P(c, DENHOLM if mode == 'sign' else ELON, 960, 660, 0.55, armR=1.2, seed=0.2)
    for j in range(5):
        for i in range(20):
            x = -40 + i * 102 + (j % 2) * 50; y = 760 + j * 75
            c.arc(x, y, 26, 0, 2 * math.pi); fill(c, rgb(SKINS[(i + j) % 7]))
    if mode == 'sign': name_label(c, 'ROBYN DENHOLM, TESLA CHAIR', k)
    else: tag(c, 1600, 560, 'AUSTIN, DEC 3', (k - 0.1) / 0.25, size=50)


def odds_board(c, k, tg, mode='2026'):
    bg(c, '#e6eef8', '#e6eef8', '#9aa8b8', 900)
    cam(c, 1.0)
    rr(c, 260, 180, 1400, 560, 20); fs(c, rgb('#1d2a4a'), 8)
    text(c, 'DEAL FORECAST (PREDICTION MARKET, EARLY DEC)', 960, 260, 46, (1, 1, 1), maxw=1300)
    for j, (lab, v, ic) in enumerate((('BY END OF 2026', 36, 'cloud'), ('BY END OF 2027', 90, 'sun'))):
        if mode == '2026' and j == 1: continue
        x = 620 + j * 680
        if ic == 'sun': glow(c, x, 450, 120, rgb('#ffe9a8'), 0.8); c.arc(x, 450, 70, 0, 2 * math.pi); fs(c, rgb('#ffd27a'), 5)
        else:
            for dx, r in ((-50, 50), (0, 70), (50, 50)): c.arc(x + dx, 460, r, 0, 2 * math.pi); fs(c, (0.85, 0.87, 0.9), 4)
        text(c, lab, x, 600, 44, (1, 1, 1)); text(c, '%d%%' % int(v * ease(clamp(k * 1.5))), x, 700, 90, YEL)


def lockbox(c, k, tg):
    bg(c, '#e8eef2', '#e8eef2', '#a3acb5', 880)
    cam(c, 1.0)
    rr(c, 660, 300, 600, 520, 20); fs(c, rgb('#5a6070'), 8)
    c.arc(960, 560, 110, 0, 2 * math.pi); fs(c, rgb('#8a8f9a'), 6)
    for j in range(6):
        a = j * math.pi / 3 + k * 4; line(c, 960, 560, 960 + 90 * math.cos(a), 560 + 90 * math.sin(a), 6)
    text(c, "MUSK'S SPACEX SHARES", 960, 260, 50, INK)
    tag(c, 1600, 420, 'LOCKED UNTIL', (k - 0.2) / 0.25, size=50)
    tag(c, 1600, 560, 'JUNE 12, 2027', (k - 0.35) / 0.25, size=56, col='#ff8a7a')


def quote_card(c, k, tg, lines_=('"",',), who=''):
    bg(c, '#2b2f3a', '#1a1d24', '#2b2f3a', 1100)
    cam(c, 1.0)
    for j, s in enumerate(lines_):
        text(c, s[:int(len(s) * clamp(k * 2.2 - j * 0.6))], 960, 470 + j * 110, 76, (1, 1, 1) if j == 0 else YEL, maxw=1600)
    text(c, '- ' + who, 960, 470 + len(lines_) * 110 + 60, 44, (0.75, 0.75, 0.8), a=clamp(k * 3 - 1.6))


def wedding(c, k, tg, talk=None):
    bg(c, '#fbe8ee', '#fbe8ee', '#c9a2aa', 880)
    cam(c, 1.0)
    c.arc(960, 600, 380, math.pi, 2 * math.pi); c.set_source_rgb(*rgb('#e8a0b0')); c.set_line_width(30); c.stroke()
    for j in range(9): c.arc(960 + 380 * math.cos(math.pi + j * math.pi / 8), 600 + 380 * math.sin(math.pi + j * math.pi / 8), 26, 0, 2 * math.pi); fs(c, (1, 1, 1), 3)
    rr(c, 860, 560, 200, 220, 10); fs(c, (1, 1, 1), 5)
    for j in range(3): rr(c, 880 + j * 0, 590 + j * 60, 160 - j * 30 + 0, 50, 10); fs(c, rgb('#fbe8ee'), 3)
    ta = talk('GUEST_A') if talk else 0; tb = talk('GUEST_B') if talk else 0
    P(c, gen(3, shirt='#6b5b95', style='bob', hair='#c8a060'), 520, 1040, 1.1, mouth=ta, armR=1.0 if ta > 0.05 else -0.1, seed=0.3)
    P(c, gen(1, **SUIT), 1400, 1040, 1.1, flip=True, mouth=tb, armR=1.0 if tb > 0.05 else -0.1, seed=1.2)


def filing(c, k, tg, title='SPACEX 10-Q, OCT 22', lines_=('any deal also needs:', 'its special committee', 'its board of directors', 'its controlling shareholder'),
           hl=3, note='= MUSK', col='#ff8a7a'):
    """a document with one highlighted line and a note beside it (no stamp on top of the text)."""
    bg(c, '#e9eef3', '#e9eef3', '#a3acb5', 900)
    cam(c, 1.0)
    document(c, 760, 500, 1000, 560, title, list(lines_), highlight=hl, hk=clamp(k * 2 - 0.3))
    if note and hl is not None: tag(c, 1560, 362 + hl * 75, note, (k - 0.55) / 0.25, size=60, col=col)
