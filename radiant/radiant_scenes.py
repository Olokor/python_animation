"""
radiant_scenes.py - action scenes for "The $9.6 Billion Trader With $10,000 in the Bank" (MindScope).
Each scene is f(c, k, tg, **kw); k = 0..1 progress through the spoken line.
Motif: the PAPER SHIP - a cargo ship loaded with iron ore whose hull turns out to be an invoice.
Legal care: everything is ALLEGED. Radiant World denies wrongdoing. No charges announced. The founder never appears as a character.
"""
import math
import engine as E
from engine import *
from lively import *
from megamusk_scenes import room, news, cheque, quote_card, filing, money, YEL, RED_, GREEN

ORE = rgb('#7a4a3a'); ORE2 = rgb('#a0604a'); SEA = rgb('#2f6fae'); PAPER = rgb('#f6f1e4')


# ------------------------------------------------------------------ motif: the ship
def sea(c, tg, dusk=True):
    cam(c, 0.6)
    vgrad(c, -500, -400, W + 1000, H + 800, rgb('#3a3a7a') if dusk else rgb('#8fd0f0'), rgb('#f6a96a') if dusk else rgb('#eaf6ff'))
    if dusk: glow(c, 1500, 560, 420, rgb('#ffe9a8'), 0.7); c.arc(1500, 600, 110, 0, 2 * math.pi); fill(c, rgb('#ffd27a'))
    cam(c, 0.8)
    for i in range(7): rr(c, -300 + i * 330, 560 - (i % 3) * 60, 90, 120 + (i % 3) * 60, 4); fill(c, rgb('#4a4a6a'), 0.5)
    cam(c, 1.0)
    c.rectangle(-500, 700, W + 1000, 700); fill(c, SEA)
    for j in range(8):
        x = (j * 300 + tg * 60) % 2400 - 300
        c.move_to(x, 760 + (j % 3) * 70); c.curve_to(x + 30, 745 + (j % 3) * 70, x + 60, 745 + (j % 3) * 70, x + 90, 760 + (j % 3) * 70)
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4); c.stroke()


def ship_obj(c, x, y, s=1.0, paper=0.0, tilt=0.0, ore=1.0, name='RADIANT WORLD'):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    hull = [(-420, -120), (420, -120), (360, 40), (-380, 40)]
    poly(c, hull); fs(c, rgb('#2b2f3a'), 6)
    if paper > 0:
        poly(c, hull); c.set_source_rgba(*PAPER, paper); c.fill()
        for j in range(4): line(c, -330, -80 + j * 30, 290 - (j % 2) * 120, -80 + j * 30, 4, rgb('#9aa8b8'), paper)
        text(c, 'INVOICE', -250, -20, 40, RED_, a=paper)
    text(c, name, 40, 30, 36, (1, 1, 1) if paper < 0.5 else INK)
    rr(c, 260, -230, 120, 110, 8); fs(c, (0.95, 0.95, 0.95), 5)
    for i in range(3): c.rectangle(275 + i * 35, -210, 22, 20); fill(c, rgb('#9fd3ff'))
    if ore > 0:
        for i in range(3):
            cx = -280 + i * 190
            poly(c, [(cx - 90, -120), (cx, -120 - 120 * ore), (cx + 90, -120)]); fs(c, ORE, 5)
            for q in range(4): c.arc(cx - 40 + q * 26, -150 - (q % 2) * 20, 8, 0, 2 * math.pi); fill(c, ORE2)
    c.restore()


def ship(c, k, tg, mode='hero', label=None):
    sea(c, tg, dusk=mode in ('hero', 'paper', 'sink'))
    cam(c, 1.0)
    bob = 6 * math.sin(tg * 1.4)
    if mode == 'hero':
        ship_obj(c, 960, 760 + bob, 1.2)
        tag(c, 960, 180, label or 'RADIANT WORLD - IRON ORE TRADER', (k - 0.05) / 0.25, size=50)
    elif mode == 'paper':
        ship_obj(c, 960, 760 + bob, 1.2, paper=ease(clamp(k * 1.6)))
        if label: tag(c, 960, 180, label, (k - 0.4) / 0.25, size=56)
    elif mode == 'sink':
        t = ease(clamp(k * 1.2))
        ship_obj(c, 960 + 60 * t, 760 + 260 * t + bob, 1.2, paper=1, tilt=0.25 * t)
        for j in range(6):
            q = (tg * 0.8 + j / 6) % 1; c.arc(800 + j * 60, 760 - 200 * q, 10 + 6 * q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.6 * (1 - q)); c.set_line_width(3); c.stroke()
        c.rectangle(-500, 700, W + 1000, 40); fill(c, SEA, 0.0)
        if label: tag(c, 960, 180, label, (k - 0.3) / 0.25, size=56, col='#ff8a7a')
    elif mode == 'grow':
        n = 1 + int(9 * ease(clamp(k * 1.3)))
        for j in range(n):
            ship_obj(c, 200 + (j % 5) * 380, 520 + (j // 5) * 260 + bob, 0.38)
        tag(c, 960, 160, 'VOLUMES: ~10x IN A DECADE', (k - 0.4) / 0.25, size=50)


# ------------------------------------------------------------------ how invoice finance works
def flow(c, k, tg, mode='sell'):
    bg(c, '#eef2f6', '#eef2f6', '#a8b4c0', 900)
    cam(c, 1.0)
    boxes = {'TRADER': (330, '#2b2f3a'), 'BANK': (960, '#2e7d5b'), 'BUYER': (1590, '#4f7cac')}
    for lab, (x, col) in boxes.items():
        hidden = mode == 'silent' and lab == 'BUYER'
        rr(c, x - 190, 330, 380, 300, 16); fs(c, rgb(col), 6, 0.35 if hidden else 1)
        text(c, lab, x, 500, 70, (1, 1, 1), a=0.5 if hidden else 1)
    t = ease(clamp(k * 1.4))
    if mode == 'sell':
        ship_obj(c, lerp(330, 1590, t), 860, 0.32)
        text(c, 'ore ships now', 960, 760, 50, INK)
        c.save(); c.translate(1590, 280); rr(c, -110, -40, 220, 70, 10); fs(c, PAPER, 4); text(c, 'PAY IN 90 DAYS', 0, 10, 34, INK); c.restore()
    elif mode == 'cash':
        x = lerp(330, 960, t)
        c.save(); c.translate(x, 260); rr(c, -100, -40, 200, 80, 8); fs(c, PAPER, 4); text(c, 'INVOICE', 0, 14, 38, RED_); c.restore()
        x2 = lerp(960, 330, t)
        c.save(); c.translate(x2, 720); rr(c, -100, -40, 200, 80, 8); fs(c, CASH, 4); text(c, 'CASH NOW', 0, 14, 36, INK); c.restore()
    elif mode == 'pay':
        x = lerp(1590, 960, t)
        c.save(); c.translate(x, 720); rr(c, -100, -40, 200, 80, 8); fs(c, CASH, 4); text(c, 'DAY 90', 0, 14, 40, INK); c.restore()
        tag(c, 960, 200, 'BANK GETS PAID BY THE BUYER', (k - 0.5) / 0.25, size=46)
    elif mode == 'silent':
        rr(c, 1360, 300, 30, 360, 6); fs(c, rgb('#8a8f9a'), 4)
        text(c, 'NOT TOLD', 1590, 720, 60, RED_)
        tag(c, 960, 200, '"SILENT" FINANCING', (k - 0.2) / 0.25, size=56)
    elif mode == 'trust':
        for j in range(6):
            q = (tg * 0.6 + j / 6) % 1
            c.save(); c.translate(lerp(330, 960, q), 250 + 30 * math.sin(q * 6)); rr(c, -60, -30, 120, 60, 6); fs(c, PAPER, 3); c.restore()
        tag(c, 960, 760, 'THE PAPER IS THE PROOF', (k - 0.4) / 0.25, size=56)


def calc(c, k, tg):
    bg(c, '#f2ece2', '#f2ece2', '#b8a890', 900)
    cam(c, 1.0)
    rr(c, 260, 150, 1400, 620, 16); fs(c, rgb('#2a4a3a'), 8)
    rows = [('invoice: $10,000,000 due in 90 days', (1, 1, 1)), ('bank pays you now: $9,800,000', (1, 1, 1)),
            ('bank keeps the gap: $200,000', YEL), ('= about 8% a year (example)', rgb('#9fe8a0'))]
    for j, (s, col) in enumerate(rows):
        text(c, s, 960, 270 + j * 120, 64, col, font='Patrick Hand', bold=False, a=clamp(k * 4 - j * 0.8), maxw=1300)


# ------------------------------------------------------------------ the checks
def phone_check(c, k, tg, mode='calls'):
    bg(c, '#eef0e6', '#eef0e6', '#9a9a8a', 820)
    cam(c, 0.85); wall_clock(c, 200, 200, 60, 10)
    cam(c, 1.0)
    P(c, gen(3, **SUIT), 520, 1000, 1.05, armR=2.3, mood='worried' if k > 0.5 else 'neutral', seed=0.3)
    c.save(); c.translate(610, 610); rr(c, -14, -40, 28, 80, 8); fs(c, INK, 3); c.restore()
    rr(c, 240, 880, 700, 60, 8); fs(c, rgb('#6b4128'), 6)
    for j in range(5):
        a = clamp(k * 4 - j * 0.6)
        rr(c, 1140, 140 + j * 120, 520, 96, 40); fs(c, (1, 1, 1), 5, a)
        text(c, 'BUYER %d: "no record"' % (j + 1), 1400, 205 + j * 120, 44, RED_ if a > 0.9 else INK, a=a)
    if mode == 'calls': tag(c, 560, 330, 'INTESA CALLS THE BUYERS', (k - 0.05) / 0.25, size=46)


def two_dates(c, k, tg):
    bg(c, '#f1e2c4', '#f1e2c4', '#b8a890', 880)
    cam(c, 1.0)
    for j, (mo, d, lab) in enumerate((('MAY', '7', 'POLICE REPORT'), ('JUN', '~', 'NEW $100M LOAN'))):
        a = clamp(k * 3 - j * 1.1)
        if a <= 0: continue
        x = 520 + j * 880
        calendar(c, x, 470, mo, d if d != '~' else '2026', 1.8 * a + 1e-3)
        text(c, lab, x, 780, 60, RED_ if j == 0 else GREEN, a=a)
        text(c, 'INTESA' if j == 0 else 'MIZUHO', x, 860, 52, INK, a=a)
    if k > 0.4:
        c.move_to(760, 470); c.line_to(1180, 470); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); poly(c, [(1200, 470), (1160, 440), (1160, 500)]); fill(c, INK)
        text(c, 'about a month later', 970, 420, 46, INK)


def cargoes(c, k, tg, mode='five'):
    sea(c, tg, dusk=False)
    cam(c, 1.0)
    for j in range(5):
        a = clamp(k * 3.5 - j * 0.5)
        x = 230 + j * 365
        poly(c, [(x - 130, 1000), (x, 1000 - 220 * a), (x + 130, 1000)]); fs(c, ORE, 5, max(a, 0.01))
        c.save(); c.translate(x, 560); rr(c, -120, -60, 240, 120, 10); fs(c, PAPER, 4, a)
        text(c, 'CARGO %d' % (j + 1), 0, -8, 40, INK, a=a); text(c, 'to: GLENCORE?', 0, 40, 32, INK, a=a); c.restore()
    if mode == 'none':
        for j in range(5):
            if k > 0.35 + j * 0.1: text(c, 'NO RECORD', 230 + j * 365, 450, 44, RED_)
        tag(c, 960, 180, 'AUG 11: "DID NOT EXIST", SAYS GLENCORE', (k - 0.1) / 0.25, size=44, col='#ff8a7a')
    else:
        tag(c, 960, 180, 'MIZUHO: ~$100M, JUNE', (k - 0.1) / 0.25, size=52)


def email(c, k, tg):
    room(c, '#eef2f6', '#a8b4c0', clock_h=14)
    cam(c, 1.0)
    rr(c, 460, 180, 1000, 600, 20); fs(c, rgb('#1d1b2a'), 8); rr(c, 490, 210, 940, 540, 8); fill(c, (1, 1, 1))
    text(c, 'From: "Glencore operations"', 520, 290, 44, INK, align='l'); line(c, 510, 310, 1410, 310, 3, rgb('#c0c4cc'))
    text(c, '"We confirm payment will be made."', 520, 400, 46, INK, align='l', maxw=860)
    a = clamp(k * 3 - 1.2)
    rr(c, 540, 520, 840, 160, 14); fs(c, rgb('#ffe0dc'), 5, a)
    text(c, 'Glencore: "generated fraudulently"', 960, 590, 46, RED_, a=a, maxw=780); text(c, '(Radiant denies wrongdoing)', 960, 650, 36, INK, a=a)


def exits(c, k, tg):
    bg(c, '#e8e1d4', '#e8e1d4', '#9a8a74', 860)
    cam(c, 1.0)
    for j, lab in enumerate(('VITOL', 'CARGILL', 'GLENCORE')):
        x = 400 + j * 560; shut = ease(clamp(k * 3 - j * 0.7))
        rr(c, x - 170, 400, 340, 460, 8); fs(c, rgb('#3a2a20'), 8)
        c.rectangle(x - 160, 410, 320, 440); fill(c, rgb('#fff3c4'))
        rr(c, x - 160, 410, max(2, 320 * shut), 440, 4); fs(c, rgb('#6b4128'), 5)
        rr(c, x - 150, 300, 300, 80, 10); fs(c, (1, 1, 1), 5); text(c, lab, x, 360, 50, INK)
    tag(c, 960, 190, 'JULY 31: STOPPED DEALING', (k - 0.6) / 0.25, size=50)


def raid(c, k, tg):
    bg(c, '#20263a', '#141a2a', '#3a3a46', 880)
    cam(c, 1.0)
    rr(c, 560, 200, 800, 660, 8); fs(c, rgb('#3a4050'), 6)
    for i in range(3):
        for j in range(3): rr(c, 620 + i * 250, 260 + j * 150, 180, 100, 6); fs(c, rgb('#ffd27a') if (i + j) % 2 else rgb('#2a2d34'), 3)
    on = (tg * 3) % 1 < 0.5
    glow(c, 400, 600, 360, rgb('#4f7cff') if on else rgb('#ff4a4a'), 0.45)
    for j in range(3):
        x = 1420 + j * 120; t = ((tg * 0.4 + j / 3) % 1)
        rr(c, x - 50, 900 - 100, 100, 80, 6); fs(c, rgb('#c9a46a'), 4)
    P(c, gen(0, shirt='#2b3a66', hat='cap'), 330, 1000, 0.9, seed=1)
    P(c, gen(5, shirt='#2b3a66', hat='cap'), 1680, 1000, 0.9, flip=True, seed=2, armR=1.4)
    tag(c, 960, 140, 'SINGAPORE POLICE: OFFICE RAIDED', (k - 0.1) / 0.25, size=48)
    text(c, 'no charges announced', 960, 980, 44, (1, 1, 1), a=clamp(k * 3 - 1.2))


# ------------------------------------------------------------------ the money
def lenders(c, k, tg):
    bg(c, '#e8f0e0', '#e8f0e0', '#a8b8a0', 900)
    cam(c, 1.0)
    rows = [('JEFFERIES FUND', 352.64), ('INTESA', 238.26), ('DEUTSCHE BANK', 102.59), ('MIZUHO', 97.28), ('MARINER', 48.57), ('INCOMLEND', 30.72)]
    for j, (lab, v) in enumerate(rows):
        x = 230 + j * 290; h = 560 * v / 352.64 * ease(clamp(k * 2.4 - j * 0.25))
        n = int(h / 30)
        for q in range(n): rr(c, x - 90, 860 - q * 30 - 26, 180, 26, 4); fs(c, CASH, 3)
        text(c, lab, x, 930, 34, INK, maxw=270)
        if h > 20: text(c, '$%.0fM' % v, x, 840 - n * 30, 46, INK)
    tag(c, 1500, 160, 'TOTAL OWED: $870M', (k - 0.7) / 0.2, size=56, col='#ff8a7a')


def freeze(c, k, tg):
    bg(c, '#e6f2fb', '#e6f2fb', '#a8c0d8', 900)
    cam(c, 1.0)
    for i in range(6):
        for j in range(3): money_stack(c, 620 + i * 120 + j * 30, 820 - j * 100, 100, 4)
    a = ease(clamp(k * 2))
    rr(c, 560, 380, 860, 520, 30); c.set_source_rgba(0.75, 0.9, 1, 0.55 * a); c.fill()
    rr(c, 560, 380, 860, 520, 30); c.set_source_rgba(1, 1, 1, a); c.set_line_width(8); c.stroke()
    tag(c, 990, 280, 'UP TO $499.2M FROZEN', (k - 0.2) / 0.25, size=56)
    tag(c, 990, 970, 'FOUNDER: GBP 4,000 / WEEK', (k - 0.6) / 0.25, size=44, col='#ffffff')


def bank_balance(c, k, tg, mode='drop'):
    bg(c, '#eef4fb', '#eef4fb', '#a8b8c8', 880)
    cam(c, 1.0)
    rr(c, 560, 140, 800, 700, 50); fs(c, rgb('#1d1b2a'), 8); rr(c, 600, 220, 720, 560, 16); fill(c, (1, 1, 1))
    text(c, 'CASH BALANCE', 960, 320, 56, INK)
    if mode == 'drop':
        v = 200e6 * (10e3 / 200e6) ** ease(clamp(k * 1.3))
        text(c, '$' + '{:,.0f}'.format(v), 960, 500, 90, RED_ if v < 1e6 else GREEN, maxw=680)
        text(c, 'SEPT 2025  ->  SEPT 2026', 960, 620, 40, INK)
        text(c, '(its own court statement)', 960, 690, 36, INK, a=clamp(k * 3 - 1.5))
    elif mode == 'promise':
        text(c, 'a buyer is slow to pay', 960, 440, 58, INK)
        text(c, 'so Radiant will pay', 960, 560, 62, GREEN, a=clamp(k * 3 - 0.8)); text(c, 'the invoices itself', 960, 640, 62, GREEN, a=clamp(k * 3 - 0.8))
        tag(c, 1650, 200, 'APRIL 2026', (k - 0.1) / 0.25, size=50)
    else:
        text(c, '$96,000 salary', 960, 450, 66, INK); text(c, 'with 10 cents', 960, 560, 80, RED_, a=clamp(k * 3 - 0.8)); text(c, 'in the bank', 960, 650, 60, INK, a=clamp(k * 3 - 0.8))
        tag(c, 1650, 200, 'SAME RATIO', (k - 0.4) / 0.25, size=50)


def owed_loop(c, k, tg):
    bg(c, '#f4eee2', '#f4eee2', '#b8a890', 900)
    cam(c, 1.0)
    rr(c, 160, 360, 420, 260, 16); fs(c, rgb('#2b2f3a'), 6); text(c, 'RADIANT', 370, 480, 60, (1, 1, 1)); text(c, 'says: owed $1B', 370, 560, 40, (1, 1, 1))
    labs = ('ASPIRA', 'SAPPHIRE MINMETALS', 'QUANTERRA')
    for j, lab in enumerate(labs):
        y = 220 + j * 250; a = clamp(k * 3 - j * 0.6)
        rr(c, 1180, y, 520, 160, 14); fs(c, rgb('#c8b8e8'), 5, a); text(c, lab, 1440, y + 95, 40, INK, a=a, maxw=480)
        if a > 0.5:
            c.move_to(580, 490); c.curve_to(860, 490, 900, y + 80, 1180, y + 80); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    tag(c, 870, 140, '$210M+ "OWED" BY RELATED FIRMS', (k - 0.6) / 0.25, size=44, col='#ff8a7a')


def tug(c, k, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#9fd0f0'), rgb('#f0f8ff')); cam(c, 1.0)
    c.rectangle(-500, 860, W + 1000, 400); fill(c, rgb('#7cbf4a'))
    sh = 30 * math.sin(tg * 2)
    line(c, 300 + sh, 720, 1620 + sh, 720, 14, rgb('#c9a46a'))
    rr(c, 900 + sh, 640, 160, 160, 16); fs(c, YEL, 5); text(c, '$2B', 980 + sh, 740, 60, INK)
    for j in range(2):
        P(c, gen(j, **SUIT), 240 + j * 190 + sh, 1000, 0.9, armR=1.6, armL=1.6, seed=j)
        P(c, gen(j + 4, **SUIT), 1680 - j * 190 + sh, 1000, 0.9, flip=True, armR=1.6, armL=1.6, seed=j + 2)
    rr(c, 160, 220, 460, 150, 14); fs(c, rgb('#2b2f3a'), 5); text(c, 'RADIANT', 390, 290, 56, (1, 1, 1)); text(c, '"commercial dispute"', 390, 345, 34, (1, 1, 1))
    rr(c, 1300, 220, 460, 150, 14); fs(c, rgb('#4f7cac'), 5); text(c, 'GLENCORE', 1530, 290, 56, (1, 1, 1)); text(c, '"meritless"', 1530, 345, 36, (1, 1, 1))


def world_map(c, k, tg):
    bg(c, '#8fc4ef', '#8fc4ef', '#8fc4ef', 1080)
    cam(c, 1.0)
    for (x, y, rx, ry) in ((420, 420, 300, 200), (900, 480, 220, 240), (1400, 400, 380, 240), (1500, 780, 200, 120)):
        c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, rgb('#9fd17a'), 5)
    pins = [(1480, 720, 'SINGAPORE: POLICE + COURT'), (880, 330, 'LONDON: FREEZING ORDER'), (960, 420, 'SWITZERLAND: CRIMINAL COMPLAINT'), (380, 400, 'US: PROBES')]
    for j, (px, py, lab) in enumerate(pins):
        a = clamp(k * 4 - j * 0.8)
        if a <= 0: continue
        yb = lerp(py - 200, py, ease(a))
        c.arc(px, yb - 50, 28, 0, 2 * math.pi); fs(c, RED_, 5); poly(c, [(px - 22, yb - 36), (px + 22, yb - 36), (px, yb)]); fs(c, RED_, 4)
    for j, (px, py, lab) in enumerate(pins):
        a = clamp(k * 4 - j * 0.8)
        rr(c, 160, 900 - j * 70 - 46, 760, 60, 10); fs(c, (1, 1, 1), 4, a); text(c, lab, 180, 900 - j * 70, 40, INK, align='l', a=a, maxw=720)


def pause_sign(c, k, tg):
    room(c, '#eef0e6', '#9a9a8a', clock_h=9)
    cam(c, 1.0)
    rr(c, 460, 240, 1000, 420, 20); fs(c, (1, 1, 1), 7)
    text(c, 'SILENT INVOICE FINANCE', 960, 360, 62, INK, maxw=920)
    text(c, 'PAUSED', 960, 500, 110, RED_, a=clamp(k * 3 - 0.3))
    text(c, 'Asia-Pacific, 2 months', 960, 600, 46, INK, a=clamp(k * 3 - 1))
    P(c, gen(2, **SUIT), 300, 1000, 1.0, armR=1.6, mood='worried')


def debate(c, k, tg, q='WHO IS MORE TO BLAME?', a_='THE ACCUSED TRADER', b_='THE BANKS THAT LENT'):
    """the comment-war card: a question and two sides. No answer given."""
    bg(c, '#1d1b3a', '#120a1a', '#1d1b3a', 1100)
    cam(c, 1.0)
    text(c, 'COMMENT WAR', 960, 240, 56, rgb('#ff8a7a'))
    text(c, q, 960, 360, 84, (1, 1, 1), maxw=1600)
    for j, (s, col) in enumerate(((a_, '#4f7cac'), (b_, '#d62f2f'))):
        aa = back(clamp(k * 3 - 0.6 - j * 0.4))
        if aa <= 0: continue
        x = 560 + j * 800
        c.save(); c.translate(x, 650); c.scale(aa, aa)
        rr(c, -330, -140, 660, 280, 24); fs(c, rgb(col), 6)
        text(c, ('A' if j == 0 else 'B'), 0, -40, 90, (1, 1, 1)); text(c, s, 0, 70, 46, (1, 1, 1), maxw=600)
        c.restore()
    text(c, 'pick a side in the comments', 960, 920, 46, YEL, a=clamp(k * 3 - 1.8))


def bank_desk(c, k, tg, talk=None):
    room(c, '#eef0e6', '#9a9a8a', clock_h=16)
    cam(c, 1.0)
    ta = talk('BANKER_A') if talk else 0; tb = talk('BANKER_B') if talk else 0
    P(c, gen(2, **SUIT), 680, 1040, 1.1, mouth=ta, armR=1.0 if ta > 0.05 else -0.1, seed=0.3)
    P(c, gen(6, **SUIT), 1240, 1040, 1.1, flip=True, mouth=tb, armR=1.0 if tb > 0.05 else -0.1, seed=1.2)
    rr(c, 300, 880, 1320, 70, 8); fs(c, rgb('#6b4128'), 6)


def pawn(c, k, tg, talk=None):
    bg(c, '#efe3c9', '#efe3c9', '#8a5a3a', 860)
    cam(c, 0.85)
    for i in range(6): rr(c, 120 + i * 300, 160, 220, 160, 10); fs(c, rgb(('#c9a46a', '#9fd3c7', '#e8a0a0')[i % 3]), 4)
    cam(c, 1.0)
    ta = talk('CUSTOMER') if talk else 0; tb = talk('PAWNBROKER') if talk else 0
    P(c, gen(4, shirt='#e1a33a'), 560, 1040, 1.1, mouth=ta, armR=1.0 if ta > 0.05 else -0.1, seed=0.3)
    P(c, gen(0, shirt='#6b5b95', style='bald', hair='#9a9a9a'), 1360, 1040, 1.1, flip=True, mouth=tb, armR=1.0 if tb > 0.05 else -0.1, seed=1.2)
    rr(c, 200, 880, 1520, 80, 8); fs(c, rgb('#6b4128'), 6)
    rr(c, 860, 800, 200, 80, 8); fs(c, PAPER, 4); text(c, 'IOU', 960, 855, 50, RED_)


def job_cuts(c, k, tg):
    """staff leaving with boxes (no police, no faces covered)"""
    bg(c, '#e8e1d4', '#e8e1d4', '#9a8a74', 860)
    cam(c, 1.0)
    rr(c, 1380, 260, 360, 600, 8); fs(c, rgb('#3a2a20'), 8); c.rectangle(1390, 270, 340, 580); fill(c, rgb('#fff3c4'))
    rr(c, 1420, 160, 300, 80, 10); fs(c, (1, 1, 1), 5); text(c, 'RADIANT OFFICE', 1570, 215, 38, INK)
    for j in range(4):
        q = clamp(k * 1.3 - j * 0.18); x = lerp(1500, 200 + j * 260, ease(q))
        if q <= 0: continue
        P(c, gen(j + 1), x, 1000, 0.9, walk=1 if q < 1 else 0, armR=1.4, armL=1.4, mood='worried', seed=j)
        rr(c, x - 60, 850, 120, 70, 6); fs(c, rgb('#c9a46a'), 4)
    tag(c, 700, 200, 'MORE JOB CUTS', (k - 0.2) / 0.25, size=56)
