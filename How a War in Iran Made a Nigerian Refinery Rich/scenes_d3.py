"""scenes_d3.py - sets for chapters 5 to 8. ASCII only."""
from kit import *
from scenes_u import car, danfo, skyline, naira, pump_box
from scenes_d1 import tank, tanker, drum, jerry, bill, ship, phone_icon, lab, U_, roll, lekki
from scenes_d2 import ground, plane

@sc(pos=[(960, 420), (960, 420), (960, 520)], z=1.12, snd='thunk')
def street(c, q):
    md = q.kw.get('mode'); e0, e1, e2 = q.e(0), q.e(1), q.e(2)
    if md == 'bars':
        room(c, '#e9e4d8', '#7a6a5a', 900, '#dcd5c4'); cam(c, 1); LN(c, 300, 860, 1700, 860, lw=6)
        for k, (nm, v, col) in enumerate((('NIGERIA', 65, '#c8463c'), ('NEIGHBOUR A', 0, '#8a8f98'), ('NEIGHBOUR B', 0, '#8a8f98'))):
            if k: continue
            x = 960; h = 560 * smooth(e1 / 1.2) if e1 > 0 else 0; R(c, x - 140, 860 - max(1, h), 280, max(1, h), 6, col, 6); text(c, nm, x, 920, 50, INK)
            if e1 > .8: plate(c, x, 860 - h - 70, '+65%', e1 - .8, 90, '#ff8a7a')
        if e0 > 0: plate(c, 960, 140, 'REUTERS: PUMP PRICES', U_(q, 0), 60, '#ffffff')
        text(c, 'more than elsewhere in the region (Reuters)', 960, 1010, 38, INK)
    elif md in ('n1300', 'busstop', 'items'):
        sky(c, '#f3b35a', '#fbe3b8', (1650, 220), q.t, 2); skyline(c, False, 8); ground(c, '#4a4d55')
        if md == 'n1300':
            LN(c, 960, 840, 960, 560, lw=14); R(c, 760, 220, 400, 340, 14, '#c8463c', 7); text(c, 'PETROL', 960, 290, 44, (1, 1, 1)); R(c, 800, 320, 320, 170, 10, '#101418', 5)
            v = 1275 if e1 <= 0 else int(lerp(1275, 1300, smooth(e1 / .6))); text(c, 'N{:,}'.format(v), 960, 440, 90, rgb('#7dffb0'), font='Patrick Hand')
            if e1 > .4: plate(c, 1450, 400, 'IN SOME PLACES', e1 - .4, 56, '#ffffff', rot=.05)
        if md == 'busstop':
            R(c, 200, 600, 500, 40, 6, '#3b6ea5', 5); LN(c, 230, 640, 230, 860, lw=8); LN(c, 670, 640, 670, 860, lw=8)
            for k in range(3): actor(c, 300 + k * 160, 960, .8, LOOKS[('mot1', 'mot2', 'nb1')[k]], pose(q.tg, [(-9, 'rest')]), smile=-.3)
            danfo(c, 1350, 900, 1.0)
            if e0 > 0: plate(c, 1350, 360, 'FARE: UP', U_(q, 0), 70, '#ff8a7a')
        if md == 'items':
            for k, (nm, fn) in enumerate((('BREAD', lambda c: (R(c, -90, -50, 180, 100, 40, '#d9a35a', 6),)), ('GENERATOR', lambda c: (R(c, -90, -70, 180, 140, 14, '#c8463c', 6), C(c, 0, 0, 34, '#30343c', 4))), ('RENT', lambda c: (PG(c, [(-90, 0), (0, -90), (90, 0)], '#3b6ea5', 6), R(c, -70, 0, 140, 90, 4, '#e9e4d8', 5))))):
                u = q.e(k); x = 480 + k * 480
                if u > 0:
                    with at(c, x, 600, max(.01, sp(u)) * 1.4): fn(c)
                    plate(c, x, 360, nm, u, 50, '#ffffff'); PG(c, [(x + 120, 560), (x + 160, 500), (x + 200, 560)], '#ff8a7a', 5); LN(c, x + 160, 560, x + 160, 640, lw=14, col='#ff8a7a')
    lab(c, q); finish(c, .38)

@sc(pos=[(960, 420), (960, 300), (960, 300)], z=1.1, snd='thunk')
def crowdq(c, q):
    md = q.kw.get('mode'); sky(c, '#f3b35a', '#fbe3b8', (1650, 240), q.t, 2); skyline(c, False, 5); ground(c, '#c9a46a', 740)
    for r in range(5): M.crowd(c, -200, 820 + r * 70, W + 400, 1, 26, .3 + r * .05, seed=r + 3, jump=.3 if md == 'question' else 0)
    if md == 'crowd' and q.e(0) > 0: plate(c, 960, 260, 'A FAIR QUESTION', U_(q, 0), 70, '#f4d35e')
    if md == 'question':
        for k, s in enumerate(('WE HAVE THE OIL.', 'WE HAVE THE REFINERY.', 'WHY WORLD PRICES?')):
            if q.e(k) > 0: plate(c, 960, 170 + k * 140, s, U_(q, k), 64, '#ffffff' if k < 2 else '#f4d35e')
    if md == 'union':
        with at(c, 960, 360, 1, .02 * math.sin(q.tg * 2)): LN(c, -500, 0, -500, 300, lw=10); LN(c, 500, 0, 500, 300, lw=10); R(c, -520, -120, 1040, 160, 8, '#c8312c', 6); text(c, 'LABOUR UNIONS', 0, -20, 70, (1, 1, 1))
        if q.e(0) > 0: plate(c, 960, 620, 'THE SAME QUESTION', U_(q, 0), 60, '#f4d35e')
    finish(c, .4)

@sc(pos=[(960, 400), (1350, 400), (1350, 400)], z=1.14, snd='pop2')
def bird(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); room(c, '#dfe6ee', '#7a6a5a', 860, '#cfd8e2'); window(c, 1450, 120, 330, 280, False, 4); cam(c, 1)
    if md == 'bird':
        actor(c, 760, 960, 1.4, LOOKS['bird'], pose(q.tg, [(-9, 'rest'), (q.ts(1), 'shrug')]), smile=.1, blink=blinking(q.tg, 1.1))
        if e0 > 0: lower_label(c, 'DAVID BIRD, CEO, DANGOTE REFINERY', clamp(e0 / .4))
        if e1 > 0: plate(c, 1350, 360, 'NOT INSULATED FROM|GLOBAL PRICES', U_(q, 1), 56, '#ffffff', rot=-.03)
    elif md == 'brent':
        R(c, 560, 200, 800, 420, 14, '#17181c', 7); text(c, 'CRUDE: WORLD PRICE (BRENT)', 960, 280, 46, (1, 1, 1)); text(c, '$%d' % (80 + 30 * abs(math.sin(q.tg * .8))), 960, 480, 160, rgb('#7dffb0'), font='Patrick Hand')
        with at(c, 1600, 940, .55): tank(c, q, 0, 0, 1, smile=-.2, gaze=(-.8, -.4))
        if e0 > 0: plate(c, 960, 760, 'INTERNATIONAL BENCHMARK', U_(q, 0), 60, '#f4d35e')
    elif md == 'arrows':
        for k, (nm, u, x) in enumerate((('CRUDE', e0, 640), ("REFINERY'S COSTS", e1, 1280))):
            R(c, x - 200, 640, 400, 120, 10, '#ffffff', 6); text(c, nm, x, 715, 50 if k == 0 else 40, INK)
            if u > 0: h = 300 * smooth(u / .6); LN(c, x, 620, x, 620 - h, lw=30, col='#c8463c'); PG(c, [(x - 60, 620 - h), (x, 560 - h), (x + 60, 620 - h)], '#c8463c', 5)
    finish(c, .38)

@sc(pos=[(960, 420), (960, 420)], z=1.12, snd='register')
def club(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    if md == 'office':
        room(c, '#3a6a4a', '#5a4a3a', 860, '#2f5a3e'); cam(c, 1); R(c, 400, 720, 1100, 50, 6, '#8a5a35', 6)
        with at(c, 960, 360, 1): R(c, -200, -120, 400, 240, 10, '#ffffff', 6); C(c, 0, 0, 80, '#e9e4d8', 5); text(c, 'LAGOS FC', 0, 110, 40, INK)
        for k in range(3):
            u = e1 - k * .2
            if u > 0:
                with at(c, 600 + k * 360, 650, max(.01, sp(u)), (k - 1) * .1): R(c, -130, -90, 260, 180, 6, '#fffdf4', 5); text(c, 'CONTRACT', 0, -30, 36, INK); text(c, 'EUR', 0, 40, 70, rgb('#3b6ea5'))
        if e0 > 0: plate(c, 960, 140, 'A LAGOS FOOTBALL CLUB', U_(q, 0), 60, '#f4d35e')
    else:
        sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); ground(c, '#3f8f4a', 700)
        for k in range(5): LN(c, -200, 760 + k * 80, W + 200, 760 + k * 80, lw=3, col='#ffffff', a=.3)
        for k in range(4): actor(c, 300 + k * 420, 960, .9, dict(LOOKS['nb1'], shirt='#1f8a4c', jacket=None), pose(q.tg, [(-9, 'up' if k % 2 else 'rest')]), walk=1, smile=.4)
        if e0 > 0: plate(c, 500, 200, 'PLAYS IN LAGOS', U_(q, 0), 60, '#9be08a')
        if e1 > 0: plate(c, 1400, 300, 'PAYS IN EUROS', U_(q, 1), 60, '#ff8a7a', rot=.05)
    finish(c, .38)

@sc(pos=[(960, 520)], z=1.1, snd='whip')
def flip(c, q):
    room(c, '#e9e4d8', '#7a6a5a', 900, '#dcd5c4'); cam(c, 1); u = q.e(0); k = abs(math.cos(clamp(u / .7) * math.pi)) if u > 0 else 1; side = u > .35
    with at(c, 960, 540, 1):
        c.scale(max(.02, k), 1); R(c, -420, -300, 840, 600, 30, '#3b6ea5' if not side else '#1f8a4c', 8)
        text(c, 'THE PUMP' if not side else 'THE OTHER SIDE', 0, 20, 100, (1, 1, 1))
    finish(c, .38)

@sc(pos=[(960, 420), (1300, 520)], z=1.12, snd='thunk')
def auction(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); room(c, '#7a2a2a', '#4a2a20', 860, '#6a2424'); glow(c, 960, 200, 900, rgb('#ffd27a'), .3); cam(c, 1)
    R(c, 820, 560, 280, 300, 10, '#5a3a26', 7); with_ = None
    with at(c, 960, 500, 1.4): drum(c, 'FUEL', '#c8463c')
    for k, (nm, x) in enumerate((('EUROPE', 300), ('ASIA', 560), ('NIGERIA', 1450))):
        if nm == 'NIGERIA' and md == 'empty':
            R(c, x - 70, 820, 140, 30, 6, '#3b82d8', 5); LN(c, x - 60, 850, x - 60, 960, lw=6, col='#3b82d8'); LN(c, x + 60, 850, x + 60, 960, lw=6, col='#3b82d8'); text(c, nm, x, 1010, 44, (1, 1, 1)); continue
        actor(c, x, 960, 1.0, LOOKS[('boss', 'mgr', 'mot1')[k]], pose(q.tg, [(-9, 'up' if int(q.t * 2 + k) % 2 else 'rest')]), smile=-.2, brow=.5)
        text(c, nm, x, 1010, 44, (1, 1, 1))
    if md == 'empty':
        if e0 > 0: plate(c, 960, 160, 'SUPPORTERS SAY', U_(q, 0), 64, '#ffffff')
        if e1 > 0: plate(c, 1450, 640, 'NOT IN THIS FIGHT', U_(q, 1), 50, '#9be08a', rot=.05)
    else:
        for k in range(5): actor(c, 1300 + k * 120, 980, .7, LOOKS[('nb1', 'nb2', 'mot1', 'mot2', 'cond')[k]], pose(q.tg, [(-9, 'rest')]), smile=-.4)
        if e1 > 0: plate(c, 1500, 640, 'IN THE QUEUE', U_(q, 1), 56, '#ff8a7a')
        if e0 > 0: plate(c, 960, 160, 'WITHOUT THE REFINERY', U_(q, 0), 60, '#ffffff')
    finish(c, .45)

@sc(pos=[(960, 420), (1250, 420)], z=1.14, snd='pop2')
def critic(c, q):
    sky(c, '#9ab6cc', '#e8eef2', None, q.t, 4); skyline(c, False, 2); ground(c, '#8a8f98', 840)
    actor(c, 760, 960, 1.3, LOOKS['nb2'], pose(q.tg, [(-9, 'up')]), smile=-.2, brow=.5)
    with at(c, 1250, 420, 1, .03 * math.sin(q.tg * 2)): LN(c, 0, 0, 0, 400, lw=10); R(c, -320, -160, 640, 200, 8, '#fffdf4', 6); text(c, 'OUR OIL,', 0, -80, 64, INK); text(c, 'OUR PRICE?', 0, 0, 64, rgb('#c8463c'))
    if q.e(0) > 0: plate(c, 760, 200, 'CRITICS SAY', U_(q, 0), 64, '#ffffff')
    finish(c, .38)

# ------------------------------------------------------------------ the money
def stack(c, x, y, h, col='#7fbf7a'):
    for k in range(int(h / 22)): R(c, x - 100, y - k * 22 - 22, 200, 22, 4, col, 3)
@sc(pos=[(960, 420), (960, 420), (960, 420)], z=1.14, snd='register')
def money(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    room(c, '#dfe6ee', '#7a6a5a', 860, '#cfd8e2'); window(c, 1500, 120, 300, 260, False, 2); cam(c, 1)
    if md in ('prospectus', 'flip'):
        R(c, 400, 760, 1100, 50, 6, '#8a5a35', 6); u = e1 if md == 'prospectus' else q.t - .2; y = lerp(-300, 560, smooth(u / .5)) if u > 0 else -400
        with at(c, 960, y, 1.3, -.04): R(c, -260, -180, 520, 360, 10, '#f3ead2', 7); text(c, 'PROSPECTUS', 0, -90, 64, INK); [LN(c, -200, -30 + j * 40, 200 - (j % 2) * 80, -30 + j * 40, lw=5, a=.3) for j in range(5)]
        if md == 'prospectus' and e0 > 0: plate(c, 400, 200, 'THE BOOKS OPEN', U_(q, 0), 60, '#f4d35e')
        if md == 'flip' and e0 > 0: plate(c, 1450, 260, '9 MONTHS', U_(q, 0), 70, '#ffffff')
    elif md == 'ipo':
        R(c, 760, 300, 400, 560, 10, '#8a5a35', 7); C(c, 1110, 600, 14, '#f4d35e', 4)
        with at(c, 960, 380, max(.01, sp(q.t - .3)) if q.t > .3 else .01, -.05): R(c, -220, -60, 440, 120, 10, '#f4d35e', 6); text(c, 'IPO SOON', 0, 24, 70, INK)
    elif md == 'stacks':
        a = smooth(e0 / 1.2) if e0 > 0 else 0; b = smooth(e1 / 1.2) if e1 > 0 else 0
        stack(c, 1300, 900, 660 * a); stack(c, 620, 900, 270 * b, '#9aa3ad')
        if a > .2: plate(c, 1300, 900 - 660 * a - 60, '$22.48B', a, 60, '#9be08a')
        if b > .2: plate(c, 620, 900 - 270 * b - 60, '$9.19B', b, 54, '#ffffff')
        text(c, '2025', 620, 960, 44, INK); text(c, '2026', 1300, 960, 44, INK); text(c, 'REVENUE, FIRST 9 MONTHS', 960, 140, 50, INK)
    elif md == 'tag':
        stack(c, 960, 900, 600); swing_tag(c, 960, 120, '$4.73 BILLION PROFIT', e0 + .05, drop=340, col='#9be08a', size=70)
    elif md == 'red':
        if e1 > 0:
            k = 1 - .6 * smooth((e1 - .8) / 1.0) if e1 > .8 else 1
            with at(c, 960, 520, max(.01, sp(e1)) * k): R(c, -280, -90, 560, 180, 14, '#ff8a7a', 6); text(c, '-$117 MILLION', 0, 26, 76, INK)
        if e0 > 0: plate(c, 960, 160, 'SAME 9 MONTHS OF 2025', U_(q, 0), 56, '#ffffff')
    elif md == 'vending':
        R(c, 760, 200, 400, 700, 20, '#c8312c', 8); R(c, 800, 240, 320, 360, 10, '#bfe3f2', 5); R(c, 820, 700, 280, 120, 10, '#30343c', 5)
        for k in range(int(q.t * 2.5)):
            u = q.t - k * .4; y = min(780, 640 + u * 300)
            with at(c, 960 + (k % 3 - 1) * 60 + (u > .4) * (k % 5) * 50, y if u < .5 else 980 - (k % 4) * 20, .5): EL(c, 0, 0, 70, 60, '#c9a46a', 4); text(c, '$', 0, 16, 50, rgb('#1c4a22'))
        if e1 > 0: plate(c, 1450, 300, '~$17 MILLION|A DAY', U_(q, 1), 60, '#9be08a', rot=.05)
    elif md == 'clock':
        wall_clock(c, 700, 460, 240, 10 + q.t * 2)
        for k in range(int(q.t * 2)):
            with at(c, 1250 + (k % 4) * 110, 900 - (k // 4) * 80, .5): EL(c, 0, 0, 70, 60, '#c9a46a', 4); text(c, '$', 0, 16, 50, rgb('#1c4a22'))
        if e1 > 0: plate(c, 1400, 260, '~$700,000 AN HOUR', U_(q, 1), 60, '#9be08a')
    elif md == 'timer':
        R(c, 560, 300, 800, 360, 20, '#17181c', 8); v = 12000 * (q.tg / 60) if e0 > 0 else 0; text(c, '$' + '{:,}'.format(int(v)), 960, 520, 120, rgb('#7dffb0'), font='Patrick Hand'); text(c, 'SINCE YOU STARTED WATCHING', 960, 610, 40, (1, 1, 1))
        if e0 > 0: plate(c, 960, 200, '~$12,000 A MINUTE', U_(q, 0), 64, '#f4d35e')
    elif md == 'paper':
        u = e0; x = lerp(2400, 960, smooth(u / .5)) if u > 0 else 2600
        with at(c, x, 520, 1.3, .03): R(c, -340, -220, 680, 440, 6, '#f4f1ea', 7); text(c, 'THE OIL TIMES', 0, -150, 60, INK); LN(c, -300, -120, 300, -120, lw=4); [LN(c, -300, -60 + j * 50, 300 - (j % 3) * 60, -60 + j * 50, lw=5, a=.3) for j in range(6)]
        if e1 > 0: plate(c, 960, 140, 'IN FOUR WORDS', U_(q, 1), 64, '#f4d35e')
    finish(c, .38)

@sc(pos=[(960, 420), (960, 420)], z=1.12, snd='thunk')
def scale(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); room(c, '#dfe6ee', '#7a6a5a', 860, '#cfd8e2'); cam(c, 1)
    tilt = (-.25 if md == 'debt' else lerp(-.25, .25, smooth(e1 / 1.0) if e1 > 0 else 0)); tilt = tilt if md == 'cash' or e1 > 0 or md == 'debt' else 0
    if md == 'debt': tilt = -.25 * smooth(e0 / .8) if e0 > 0 else 0
    LN(c, 960, 860, 960, 380, lw=18); PG(c, [(860, 860), (1060, 860), (960, 800)], '#5a5f68', 5)
    with at(c, 960, 380, 1, -tilt):
        LN(c, -500, 0, 500, 0, lw=14)
        for sd, nm, col in ((-1, 'DEBT', '#c8463c'), (1, 'CASH', '#1f8a4c')):
            x = sd * 480; LN(c, x, 0, x - 100, 220, lw=4); LN(c, x, 0, x + 100, 220, lw=4); c.save(); c.translate(x, 220); c.rotate(tilt); R(c, -140, 0, 280, 30, 8, '#9aa3ad', 5); R(c, -100, -110, 200, 110, 10, col, 5); text(c, nm, 0, -40, 50, (1, 1, 1)); c.restore()
    if md == 'debt' and e0 > 0: plate(c, 960, 160, 'NET DEBT: $1.73B (2025)', U_(q, 0), 56, '#ff8a7a')
    if md == 'cash' and e1 > 0: plate(c, 960, 160, 'NET CASH: $650M (2026)', U_(q, 1), 56, '#9be08a')
    finish(c, .38)

@sc(pos=[(960, 520), (960, 520), (960, 520)], z=1.1, snd='pop2')
def gap(c, q):
    md = q.kw.get('mode'); e0, e1, e2 = q.e(0), q.e(1), q.e(2)
    if md == 'tea':
        sky(c, '#f3b35a', '#fbe3b8', (1650, 220), q.t, 2); skyline(c, False, 9); ground(c, '#c9a46a')
        R(c, 400, 600, 700, 220, 8, '#e0a63a', 6); text(c, 'MAI SHAYI', 750, 680, 60, INK); steam(c, q.tg, 520, 560, 1)
        man(c, q, 1300, 960, 1.2, LOOKS['g2'], None, 'hips', smile=.6)
        if e1 > 0: plate(c, 600, 380, 'COST: BREAD + EGG', U_(q, 1) - .3, 50, '#ffffff', rot=-.04); plate(c, 1250, 300, 'PRICE: SANDWICH', U_(q, 1), 50, '#9be08a', rot=.04)
        if e2 > 0: c.new_path(); c.move_to(860, 380); c.line_to(1060, 330); c.set_source_rgb(*rgb('#f4d35e')); c.set_line_width(16); c.stroke(); plate(c, 960, 160, 'THE GAP = MARGIN', U_(q, 2), 64, '#f4d35e')
    else:
        room(c, '#e9e4d8', '#7a6a5a', 900, '#dcd5c4'); cam(c, 1)
        w = 300
        if md == 'stretch': w = 300 + 600 * smooth(e1 / 1.2) if e1 > 0 else 300
        if md == 'shrink': w = 900 - 600 * smooth(e0 / 1.2) if e0 > 0 else 900
        x0 = 960 - w / 2 - 150; x1 = 960 + w / 2 + 150
        with at(c, x0, 800, 2.3): drum(c, 'CRUDE', '#30343c')
        with at(c, x1, 800, 2.3): drum(c, 'FUEL', '#1f8a4c')
        c.new_path(); c.move_to(x0 + 80, 600); c.curve_to(960, 600 - 40 * math.sin(q.tg * 6) * (md != 'refinery'), 960, 600, x1 - 80, 600); c.set_source_rgb(*rgb('#f4d35e')); c.set_line_width(22); c.stroke()
        plate(c, 960, 480, 'MARGIN', 9, 60, '#f4d35e')
        if md == 'refinery' and e1 > 0: plate(c, 960, 160, 'WHAT CRUDE COSTS vs WHAT FUEL SELLS FOR', U_(q, 1), 44, '#ffffff')
        if md == 'stretch' and e0 > 0: plate(c, 960, 160, 'DIESEL + JET FUEL, 2026', U_(q, 0), 56, '#ff8a7a')
        if md == 'shrink' and e0 > 0: plate(c, 960, 160, 'CALMER MARKETS, THINNER MARGINS', U_(q, 0), 50, '#ffffff')
    finish(c, .38)

# ------------------------------------------------------------------ the IPO
@sc(pos=[(960, 420), (960, 420), (960, 520)], z=1.12, snd='pop2')
def exchange(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    room(c, '#1d2a50', '#3a2a20', 860, '#24345e'); cam(c, 1)
    R(c, 260, 120, 1400, 380, 14, '#101418', 8)
    for k in range(4): text(c, ('DANGREF', 'MTNN', 'GTCO', 'ZENITH')[k] + '  ' + ('N525' if k == 0 else '...'), 400 + k * 330, 220, 40, rgb('#7dffb0' if k == 0 else '#8aa0b0'), align='l')
    if md == 'board':
        on = e1 > 0; text(c, 'DANGREF IS LIVE' if on else 'OPENING SOON', 960, 400, 90, rgb('#f4d35e') if on else (1, 1, 1))
        M.crowd(c, -200, 1040, W + 400, 1, 22, .55, seed=11, jump=.8 if on else 0)
    if md == 'hall':
        M.crowd(c, -200, 1040, W + 400, 1, 22, .55, seed=4, jump=.6 if e1 > 0 else 0)
        if e1 > 0:
            for k in range(40): C(c, 200 + (k * 61) % 1500, ((k * 37) % 300 + (e1 * 400)) % 900, 10, ('#f4d35e', '#d8487a', '#3b82d8', '#9be08a')[k % 4], 0.1)
            plate(c, 960, 380, 'THE IPO OPENS', U_(q, 1), 80, '#f4d35e')
    if md in ('cake', 'crumb', 'tag'):
        R(c, 500, 800, 900, 40, 6, '#8a5a35', 6); n = 1 if md == 'cake' and e0 <= 0 else 12
        with at(c, 960, 800, .55): tank(c, q, 0, 0, 1, smile=.5, crown=0, plaster=0)
        if md == 'cake' and e1 > 0:
            for k in range(14): a = k / 14 * TAU; LN(c, 960, 560, 960 + math.cos(a) * 160 * smooth(e1 / .6), 560 + math.sin(a) * 160 * smooth(e1 / .6), lw=3)
            plate(c, 960, 380, 'SOLD TO THE PUBLIC', U_(q, 1), 60, '#f4d35e')
        if md in ('crumb', 'tag'):
            with at(c, 1450, 760, 1): EL(c, 0, 0, 160, 40, '#ffffff', 5); C(c, 0, -20, 12, '#d9c08a', 3); text(c, 'YOU', 0, 80, 44, (1, 1, 1))
            if md == 'crumb' and e1 > 0: plate(c, 1450, 520, 'A TINY PIECE', U_(q, 1), 56, '#ffffff')
            if md == 'tag': swing_tag(c, 1450, 300, 'N525 A SHARE', e0 + .05, drop=260, col='#f4d35e', size=64)
    lab(c, q); finish(c, .4)

@sc(pos=[(960, 520)], z=1.15, snd='thunk')
def apps(c, q):
    cam(c, .8); vgrad(c, -400, -300, W + 800, H + 600, rgb('#2f6f8f'), rgb('#173a52')); cam(c, 1)
    from scenes_u import phone_in_hand, screen_box
    phone_in_hand(c, 960, 640, 1, -.04); c.save(); c.translate(960, 640); c.rotate(-.04); screen_box(c, 0, 0); c.clip(); FB(c, -200, -420, 400, 760, '#eef0f3')
    text(c, 'INVEST APP', 0, -300, 44, INK); bad = q.e(1) > 0
    if not bad:
        a = q.tg * 8; [C(c, math.cos(a + k * .6) * 60, -40 + math.sin(a + k * .6) * 60, 10, '#3b82d8', 0.1) for k in range(8)]
    else: face(c, 0, -40, 90, brow=-1, smile=-.8, sweat=1, skin='#eef0f3'); text(c, 'Please try again', 0, 120, 36, rgb('#c8312c'))
    c.restore()
    if q.e(0) > 0: plate(c, 400, 300, 'SO MUCH DEMAND', U_(q, 0), 60, '#f4d35e')
    finish(c, .45)

@sc(pos=[(960, 520), (960, 300)], z=1.08, snd='pop2')
def queue(c, q):
    sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); skyline(c, False, 12); ground(c, '#8a8f98', 800)
    for k in range(18): actor(c, (k * 150 - q.t * 40) % 2900 - 200, 960 - (k % 2) * 30, .7, LOOKS[('nb1', 'nb2', 'mot1', 'mot2', 'cond', 'bpass', 'g1', 'att')[k % 8]], pose(q.tg, [(-9, 'rest')]), smile=.3, walk=.4)
    if q.e(0) > 0: plate(c, 960, 200, '~3.69 MILLION APPLICANTS', U_(q, 0), 70, '#f4d35e')
    finish(c, .38)

@sc(pos=[(960, 420), (960, 420)], z=1.12, snd='register')
def mountain(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); sky(c, '#f3b35a', '#fbe3b8', (1650, 220), q.t, 2); ground(c, '#c9a46a', 880)
    h = (smooth(e0 / 1.4) if e0 > 0 else 0) if md == 'pile' else 1; half = smooth(e1 / 1.2) if md == 'vault' and e1 > 0 else 0
    c.new_path(); poly(c, [(560 - 400 * h, 880), (960 + 400 * half, 880 - 600 * h * (1 - .45 * half)), (1360 + 400 * h, 880)]); fs(c, rgb('#7fbf7a'), 7)
    for k in range(int(30 * h)): x = 700 + (k * 97) % 520; y = 860 - (k * 53) % int(500 * h + 1); R(c, x - 40, y - 16, 80, 32, 4, '#b9e0b1', 3)
    if md == 'pile' and e0 > 0: plate(c, 960, 160, 'N5.85 TRILLION ASKED FOR', U_(q, 0), 60, '#f4d35e')
    if md == 'vault':
        R(c, 1500, 380, 360, 500, 20, '#6a707a', 8); C(c, 1680, 630, 90, '#9aa3ad', 6)
        if e1 > 0: plate(c, 960, 160, 'N2.8 TRILLION TAKEN', U_(q, 1), 64, '#9be08a')
    finish(c, .38)

@sc(pos=[(960, 420), (960, 420)], z=1.12, snd='ding')
def envelope(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); room(c, '#dfe6ee', '#7a6a5a', 860, '#cfd8e2'); cam(c, 1)
    def env(c): R(c, -160, -100, 320, 200, 8, '#fffdf4', 6); PG(c, [(-160, -100), (0, 20), (160, -100)], '#f4efe0', 5); text(c, '$', 0, 80, 60, rgb('#1c4a22'))
    if md == 'promise':
        if e0 > 0:
            with at(c, 960, 520, max(.01, sp(e0)) * 1.5): env(c); PG(c, [(-40, -120), (0, -90), (40, -120), (0, -150)], '#c8312c', 4)
        if e1 > 0: plate(c, 960, 160, 'DIVIDENDS IN DOLLARS', U_(q, 1), 64, '#f4d35e')
    else:
        for k in range(24):
            u = e0 - k * .07
            if u > 0:
                with at(c, 150 + (k * 173) % 1600, min(880, -100 + u * 700), .5, math.sin(k + u) * .4): env(c)
        if e1 > 0: plate(c, 960, 160, 'INTERIM DIVIDEND: N2.05 TRILLION', U_(q, 1), 54, '#f4d35e')
    finish(c, .38)

@sc(pos=[(960, 420), (1300, 420)], z=1.12, snd='pop2')
def calc(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); room(c, '#cfd9e2', '#6a6f78', 860, '#bcc8d2'); cam(c, 1)
    if md == 'quiet':
        R(c, 1200, 700, 500, 40, 6, '#8a5a35', 6); lamp = glow(c, 1450, 520, 260, rgb('#ffd27a'), .5)
        actor(c, 1450, 940, .95, LOOKS['feyi'], pose(q.tg, [(-9, 'think')]), smile=-.1, gaze=(-.4, .2))
        M.crowd(c, -200, 1040, 1300, 1, 12, .45, seed=2, jump=.7)
        if e0 > 0: plate(c, 600, 300, 'NOT EVERYONE CHEERED', U_(q, 0), 60, '#ffffff')
    elif md == 'calc':
        R(c, 300, 700, 1300, 40, 6, '#8a5a35', 6); actor(c, 600, 960, 1.25, LOOKS['feyi'], pose(q.tg, [(-9, 'rest'), (q.ts(1) - .2, 'point')]), smile=0, blink=blinking(q.tg, .5))
        with at(c, 1250, 560, 1.3, .05): R(c, -140, -200, 280, 400, 20, '#30343c', 6); R(c, -110, -170, 220, 90, 8, '#bfe07e', 4); text(c, 'P/E?', 0, -110, 50, INK); [R(c, -100 + (k % 4) * 52, -50 + (k // 4) * 60, 44, 44, 8, '#e9e4d8', 3) for k in range(12)]
        if e0 > 0: lower_label(c, 'FEYI FAWEHINMI, ACCOUNTANT + WRITER', clamp(e0 / .4))
        if e1 > 0: plate(c, 1250, 200, 'PAYING A LOT PER $1|OF EARNINGS?', U_(q, 1), 50, '#ffffff', rot=-.03)
    else:
        calendar(c, 640, 520, '2026', 'WAR', 2.0); calendar(c, 1280, 520, '2027', '?', 2.0)
        if e0 > 0: [glow(c, 640 + k * 50 - 50, 380, 80, rgb('#ff8a4a'), .5) for k in range(3)]
        if e1 > 0: plate(c, 1280, 200, 'PEACE?', U_(q, 1), 80, '#f4d35e')
    finish(c, .4)

# ------------------------------------------------------------------ the verdict board
@sc(pos=[(960, 420), (960, 420)], z=1.1, snd='paper')
def verdict(c, q):
    n = q.kw['n']; cam(c, .8); vgrad(c, -500, -400, W + 1000, 1900, rgb('#3a2a20'), rgb('#1a120d')); glow(c, 960, 220, 1200, rgb('#ffcf87'), .35); cam(c, 1)
    corkboard(c, 160, 90, 1600, 640); text(c, 'DID THE WAR MAKE IT RICH?', 960, 170, 60, (1, 1, 1))
    notes = (('PARTLY: THE WAR', '#ffd2c2'), ('10 YEARS + $20B', '#fff3b0'), ('THE PUMP PAID', '#d2ecff'))
    for i, (t_, pap) in enumerate(notes):
        x, y = 470 + i * 500, 460; show = (n >= 1 and i == 0) or (n >= 2 and i == 1) or (n >= 3 and i == 2); new = (n == 1 and i == 0) or (n == 2 and i == 1) or (n == 3 and i == 2)
        u = q.e(0) + .02 if new else 9
        if show and u > 0: pin_note(c, x, y, 420, 260, u, [t_], paper=pap, rot=(-.04, .03, -.02)[i], size=50, seed=i + 4)
        else: c.new_path(); rr(c, x - 210, y - 130, 420, 260, 8); c.set_source_rgba(1, 1, 1, .25); c.set_dash([14, 10]); c.set_line_width(4); c.stroke(); c.set_dash([])
    if n == 1 and q.e(1) > 0: plate(c, 960, 840, 'PRICES + MARGINS UP, A SHORT WORLD', U_(q, 1), 48, '#ffffff')
    if n >= 4: red_string(c, [(470, 360), (970, 360), (1470, 360)], clamp(q.e(0) / 1.2) if q.e(0) > 0 else 0); plate(c, 960, 860, 'BOTH ARE TRUE', U_(q, 0) if q.e(0) > 0 else -1, 70, '#f4d35e')
    R(c, -300, 900, W + 600, 400, 4, '#8a5a35', 8)
    finish(c, .45)
