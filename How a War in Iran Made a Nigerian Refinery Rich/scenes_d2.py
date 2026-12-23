"""scenes_d2.py - sets for chapters 1 to 4. ASCII only."""
from kit import *
from scenes_u import car, danfo, skyline, naira, pump_box, AF, PINS, LBL
from scenes_d1 import tank, tanker, drum, jerry, bill, ship, phone_icon, flash, lab, U_, roll, lekki

def ground(c, col='#c9a46a', y=820): cam(c, 1); c.new_path(); c.rectangle(-500, y, W + 1000, 700); fs(c, rgb(col), 6)
def sea(c, q, y=700, col='#2b6f8f'):
    cam(c, 1); FB(c, -500, y, W + 1000, 700, col)
    for k in range(8): x = (k * 300 - q.tg * 40) % 2400 - 300; LN(c, x, y + 40 + (k % 3) * 60, x + 120, y + 40 + (k % 3) * 60, lw=5, col='#ffffff', a=.3)
def nodder(c, x, y, s, t):
    with at(c, x, y, s):
        PG(c, [(-60, 0), (60, 0), (0, -200)], '#3a3d45', 6); a = .35 * math.sin(t * 2.2)
        with at(c, 0, -200, 1, a): R(c, -170, -20, 340, 40, 10, '#e0a63a', 6); C(c, -170, 0, 46, '#3a3d45', 5); LN(c, 150, 20, 150, 200 * (1 - a), lw=6)
def refinery_far(c, x, y, s=1.0, col='#8a96a6', flag=''):
    with at(c, x, y, s):
        for k in range(3): R(c, -200 + k * 150, -360 + k * 40, 50, 360 - k * 40, 6, col, 5)
        R(c, 120, -160, 200, 160, 10, col, 5); [C(c, -170 + k * 150, -380 + k * 40 - (E.TNOW * 30 + k * 20) % 80, 22 + (E.TNOW * 6 + k) % 10, '#d9d9e0', 0.1) for k in range(3)]
        if flag: plate(c, 0, -470, flag, 9, 40, '#ffffff')

# ------------------------------------------------------------------ oil: wells, tankers, foreign refineries
@sc(pos=[(960, 520), (960, 520), (1300, 520)], z=1.12, snd='pop2')
def oil(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    if md in ('delta', 'pump', 'wells', 'closed'):
        sky(c, '#f3b35a', '#fbe3b8', (1600, 220), q.t, 2); cam(c, .7); [C(c, -200 + k * 260, 760, 200, '#4b8b5a', 0.1) for k in range(10)]; ground(c, '#6b8a4a')
        n = 3 if md in ('delta', 'pump') else 6
        for k in range(n):
            x = 300 + k * (1300 / max(1, n - 1)) if n > 1 else 960; nodder(c, x, 860 + (k % 2) * 40, .9 if n == 3 else .7, q.tg + k)
            if md == 'closed' and e0 - k * .12 > 0:
                with at(c, x, 560, max(.01, sp(e0 - k * .12))): R(c, -90, -36, 180, 72, 8, '#c8312c', 5); text(c, 'CLOSED', 0, 14, 40, (1, 1, 1))
        if md == 'delta' and e1 > 0: plate(c, 960, 200, 'A STRANGE OLD HABIT', U_(q, 1), 70, '#f4d35e')
        if md == 'pump' and e0 > 0:
            yr = int(lerp(1960, 2020, clamp(e0 / 2.5))); plate(c, 960, 180, str(yr), 9, 80, '#ffffff')
        if md == 'wells' and e0 > 0: plate(c, 960, 200, 'AN OIL COUNTRY', U_(q, 0), 70, '#f4d35e')
        if md == 'closed' and e0 > 0: plate(c, 960, 200, 'NOT EASY', U_(q, 0), 80, '#ff8a7a')
    elif md in ('out', 'home', 'imports'):
        sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); sea(c, q)
        if md == 'out':
            u = e0; x = lerp(500, 2300, smooth(u / 2.2)) if u > 0 else 500
            with at(c, x, 780, 1): ship(c, 1, 'CRUDE', '#30343c')
            R(c, -300, 700, 600, 80, 6, '#8a5a35', 6); plate(c, 200, 620, 'NIGERIA', 9, 50, '#9be08a')
        if md == 'home':
            u = q.t - .2; x = lerp(2200, 700, smooth(u / 1.8)) if u > 0 else 2200
            with at(c, x, 780, 1, flip=True): ship(c, 1, '', '#1f8a4c')
            if x < 1800: plate(c, x, 560, 'PETROL', 9, 50, '#ffffff')
            R(c, -300, 700, 600, 80, 6, '#8a5a35', 6); plate(c, 200, 620, 'NIGERIA', 9, 50, '#9be08a')
            if u > 1.2: plate(c, 960, 200, 'BOUGHT BACK', u - 1.2, 80, '#f4d35e')
        if md == 'imports':
            for k, (nm, u) in enumerate((('USA', e0), ('BRAZIL', e1))):
                x = lerp(2300, 1000 + k * 500, smooth(u / 1.6)) if u > 0 else 2400
                with at(c, x, 760 + k * 60, .9, flip=True): ship(c, 1, '', '#30343c')
                if u > 0: plate(c, x, 560 + k * 40, nm, u, 50, '#ffffff')
            with at(c, 400, 760, .55): tank(c, q, 0, 0, 1, smile=.1, gaze=(.9, 0), plaster=0, crown=0)
    elif md == 'foreign':
        sky(c, '#9ab6cc', '#e8eef2', None, q.t, 4); ground(c, '#8a8f98', 840)
        refinery_far(c, 700, 860, 1.4, '#9aa6b4'); refinery_far(c, 1350, 860, 1.1, '#8a96a6')
        if e0 > 0: plate(c, 960, 200, 'REFINERIES ABROAD', U_(q, 0), 64, '#f4d35e')
        if e1 > 0:
            with at(c, 1650, 900, max(.01, sp(e1)) * 1.3): jerry(c, '#c8463c')
    lab(c, q); finish(c, .38)

# ------------------------------------------------------------------ Mile 12 market
@sc(pos=[(800, 520), (1250, 520)], z=1.14, snd='pop2')
def market(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); eve = md in ('stew', 'stare') and (e1 > 0 or md == 'stare')
    sky(c, '#f3b35a' if not eve else '#2c2a5a', '#fbe3b8' if not eve else '#f39a6a', (1650, 220) if not eve else (1500, 640), q.t, 2 if not eve else 0); cam(c, .8)
    for i in range(6): x = -200 + i * 420; PG(c, [(x, 420), (x + 380, 420), (x + 340, 340), (x + 40, 340)], ('#d8487a', '#f4d35e', '#3b82d8')[i % 3], 6); LN(c, x + 30, 420, x + 30, 820, lw=8); LN(c, x + 350, 420, x + 350, 820, lw=8)
    ground(c, '#c9a46a')
    R(c, 300, 700, 600, 60, 8, '#8a5a35', 6)
    nt = 12 if md == 'sell' and e0 <= 0 else (12 - int(10 * clamp(e1 / 1.5)) if md == 'sell' else 2)
    for k in range(nt): C(c, 360 + (k % 6) * 90, 680 - (k // 6) * 50, 34, '#d9473a', 4)
    man(c, q, 1050, 960, 1.3, LOOKS['mot2'], None, 'point' if md == 'sell' else ('hold' if md == 'stew' else 'hips'), turn=-.2 if md != 'stare' else 0, gaze=(0, 0) if md == 'stare' else (-.6, 0), smile=.5 if md == 'sell' else (-.5 if md == 'stew' and e1 > 0 else -.1), brow=-.6 if md in ('stew', 'stare') and e1 > 0 else 0)
    if md == 'sell' and e1 > 0:
        for k in range(5): C(c, lerp(600, 1700, clamp((e1 - k * .1) / 1.2)), 640, 30, '#d9473a', 4)
        plate(c, 1500, 300, 'SOLD CHEAP', U_(q, 1), 60, '#9be08a')
    if md == 'stew':
        if e0 > 0:
            with at(c, 1350, 760, max(.01, sp(e0)) * 1.2): EL(c, 0, 0, 110, 70, '#30343c', 6); EL(c, 0, -40, 90, 24, '#c8463c', 4)
        if e1 > 0: swing_tag(c, 1350, 330, 'X3?', e1 + .05, drop=300, col='#ff8a7a', size=80)
    if md == 'stare' and e0 > 0: plate(c, 960, 200, 'THAT WAS THE DEAL', U_(q, 0), 70, '#f4d35e')
    lab(c, q); finish(c, .38)

# ------------------------------------------------------------------ dock board / counters
@sc(pos=[(960, 420), (960, 420)], z=1.14, snd='register')
def board(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); sea(c, q, 760); cam(c, 1); R(c, -300, 740, W + 600, 60, 6, '#8a5a35', 6)
    for k in range(5):
        with at(c, 200 + k * 360, 760, .8): tanker(c, 0, 0, .6, ('#c8463c', '#3b6ea5', '#e0a63a', '#4b8b5a', '#7a4f8f')[k]) if md == 'litres' else drum(c, '', '#30343c', 1.4)
    R(c, 460, 120, 1000, 400, 20, '#17181c', 8); FB(c, 470, 130, 980, 70, '#26282e')
    if md == 'barrels':
        text(c, 'NIGERIA FUEL IMPORTS', 960, 182, 46, (1, 1, 1)); v = 400000 * smooth(e1 / 1.6) if e1 > 0 else 0
        text(c, '{:,}'.format(int(v)), 960, 380, 130, rgb('#ff8a7a'), font='Patrick Hand'); text(c, 'BARRELS A DAY', 960, 470, 44, (1, 1, 1))
        if e0 > 0:
            for k in range(int(30 * clamp(e0 / 3))):
                with at(c, 200 + (k * 53) % 1500, 1000 - (k // 10) * 60, .5): drum(c, '', '#c8463c')
    elif md in ('feb', 'mar'):
        text(c, 'NIGERIA FUEL EXPORTS (BARRELS A DAY)', 960, 182, 40, (1, 1, 1))
        rows = [('FEB 2026', 100000, e0 if md == 'feb' else 9), ('MAR 2026', 214000, e0 if md == 'mar' else -1)]
        for k, (m_, v, u) in enumerate(rows):
            if u > 0: text(c, m_, 640, 300 + k * 130, 64, (1, 1, 1)); text(c, '{:,}'.format(int(v * smooth(u / .9))), 1200, 300 + k * 130, 90, rgb('#7dffb0'), font='Patrick Hand')
        if md == 'mar' and e1 > 0: plate(c, 1500, 660, 'X2+', U_(q, 1), 90, '#9be08a')
    elif md == 'record':
        text(c, 'REFINERY EXPORTS, APRIL 2026', 960, 182, 44, (1, 1, 1)); v = 341000 * smooth(e1 / 1.2) if e1 > 0 else 0
        text(c, '{:,}'.format(int(v)), 960, 380, 130, rgb('#7dffb0'), font='Patrick Hand'); text(c, 'BARRELS A DAY', 960, 470, 44, (1, 1, 1))
        if e1 > 0: plate(c, 1500, 640, 'RECORD', U_(q, 1), 90, '#f4d35e', rot=.06)
    elif md == 'litres':
        text(c, 'JET FUEL TO EUROPE, EVERY DAY', 960, 182, 44, (1, 1, 1)); v = 12.7e6 * smooth(e0 / 1.6) if e0 > 0 else 0
        text(c, '{:,}'.format(int(v)), 960, 380, 120, rgb('#7dffb0'), font='Patrick Hand'); text(c, 'LITRES', 960, 470, 44, (1, 1, 1))
        if e1 > 0: plate(c, 1500, 660, 'EVERY. DAY.', U_(q, 1), 80, '#f4d35e')
    lab(c, q); finish(c, .38)

# ------------------------------------------------------------------ the old state refineries
@sc(pos=[(960, 520), (960, 300), (960, 520)], z=1.12, snd='thunk')
def rusty(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    sky(c, '#9a8a7a', '#e0cfb8', None, q.t, 2); ground(c, '#8a7a5a')
    for i in range(4):
        x = 330 + i * 420
        with at(c, x, 860, .95): refinery_far(c, 0, 0, .9, ('#8a5a3a', '#7a4a2e')[i % 2]); [C(c, -150 + j * 90, -200 - j * 40, 14, '#5a3a20', 0.1) for j in range(4)]
        if md == 'four' and e0 - i * .15 > 0:
            with at(c, x, 360, max(.01, sp(e0 - i * .15))): C(c, 0, 0, 56, '#f4d35e', 6); text(c, str(i + 1), 0, 22, 70, INK)
        if md == 'cough' and i == 2 and e0 > 0: [C(c, x + 20 + k * 30, 380 - k * 40 - e0 * 60, 30 + k * 10, '#5a5a60', 0.1) for k in range(3)]
        if md == 'cough':
            for j in range(3): c.new_path(); c.move_to(x - 160 + j * 60, 500); c.line_to(x - 120 + j * 60, 560); c.line_to(x - 180 + j * 60, 600); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(3); c.stroke()
    if md == 'row' and e0 > 0: plate(c, 960, 200, 'STATE REFINERIES', U_(q, 0), 70, '#f4d35e')
    if md == 'sacks':
        for k in range(12):
            u = e0 - k * .12
            if u > 0:
                x = 330 + (k % 4) * 420; y = lerp(-100, 600, clamp(u / .6))
                if y < 600:
                    with at(c, x, y, .7): EL(c, 0, 0, 70, 80, '#c9a46a', 5); text(c, '$', 0, 20, 70, rgb('#1c4a22'))
        if e1 > 0: plate(c, 960, 200, 'ABOUT $18 BILLION', U_(q, 1), 80, '#ff8a7a'); text(c, 'reported', 960, 290, 40, INK)
    if md == 'cough' and e0 > 0: plate(c, 960, 200, 'BARELY RAN', U_(q, 0), 80, '#ff8a7a')
    lab(c, q); finish(c, .4)

# ------------------------------------------------------------------ building the refinery
@sc(pos=[(960, 520), (1300, 400), (1100, 520)], z=1.12, snd='pop2')
def build(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    if md in ('blueprint', 'unroll'):
        room(c, '#dfe6ee', '#7a6a5a', 860, '#cfd8e2'); window(c, 1500, 140, 300, 260, False, 6); cam(c, 1)
        R(c, 300, 760, 1300, 40, 6, '#8a5a35', 6)
        k = (smooth(e1 / 1.0) if e1 > 0 else 0) if md == 'blueprint' else 1; k2 = smooth(e0 / 1.5) if md == 'unroll' and e0 > 0 else 0
        R(c, 500, 600, 600 + 300 * k + 900 * k2, 160, 4, '#2b5ea8', 5)
        for j in range(int(6 + 10 * k2)): LN(c, 540 + j * 90, 620, 540 + j * 90, 740, lw=2, col='#ffffff', a=.4)
        if md == 'unroll' and k2 > .5:
            for j in range(int(8 * k2)): R(c, 1700 + j * 30 - 400 * k2, 780 + j * 20, 300, 40, 4, '#2b5ea8', 4)
        actor(c, 380, 960, 1.15, LOOKS['dang'], pose(q.tg, [(-9, 'rest'), (q.ts(1) if md == 'blueprint' else 0, 'point')]), turn=.3, gaze=(.6, 0), smile=.4, blink=blinking(q.tg, 1))
        if md == 'blueprint' and e1 > 0: lower_label(c, 'ALIKO DANGOTE', clamp(e1 / .4))
        if md == 'blueprint' and e0 > 0: plate(c, 1300, 260, 'SEPTEMBER 2013', U_(q, 0), 64, '#ffffff')
        if md == 'unroll' and e0 > 0: plate(c, 1200, 260, 'NOT SMALL', U_(q, 0), 90, '#f4d35e')
    elif md in ('column', 'tall'):
        sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); ground(c, '#d8c49a', 900)
        if md == 'tall':
            R(c, 1200, 160, 320, 740, 10, '#8199b5', 6); [FB(c, 1230 + k * 90, 200 + r * 60, 50, 36, '#cfe3f2', .7) for r in range(11) for k in range(3)]; text(c, 'OFFICE BLOCK', 1360, 950, 40, INK)
        lift = smooth(e0 / 1.6) if (md == 'column' and e0 > 0) else 1
        cx = 760; LN(c, 300, 920, 300, 60, lw=30, col='#e0a63a'); LN(c, 300, 80, cx + 120, 80, lw=24, col='#e0a63a'); LN(c, cx, 80, cx, 900 - 820 * lift - 10, lw=4)
        with at(c, cx, 900, 1, (1 - lift) * -1.3): R(c, -55, -820 * (1 if md == 'tall' else lerp(.2, 1, lift)), 110, 820 * (1 if md == 'tall' else lerp(.2, 1, lift)), 20, '#c9ced6', 7); [LN(c, -55, -100 * j, 55, -100 * j, lw=3, a=.3) for j in range(8)]
        if md == 'column' and e1 > 0: plate(c, 1300, 300, '2,350 TONNES', U_(q, 1), 80, '#f4d35e')
        if md == 'tall' and e0 > 0: plate(c, 470, 330, '112 METRES', U_(q, 0) if e1 <= 0 else 9, 70, '#f4d35e')
    elif md == 'trailer':
        sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); skyline(c, False, 4); ground(c, '#4a4d55')
        for i in range(10): LN(c, i * 300 - 200, 960, i * 300 - 50, 960, lw=10, col='#f4efe0', a=.8)
        x = 700 + q.t * 18
        with at(c, x, 920, 1): R(c, -500, -60, 1000, 50, 6, '#3a3d45', 6); [C(c, -460 + k * 70, -10, 26, '#1c1c22', 5) for k in range(14)]; R(c, -400, -360, 800, 300, 40, '#c9ced6', 7); text(c, '3,000 TONNES', 0, -190, 60, INK)
        with at(c, x + 640, 920, 1): R(c, -120, -260, 240, 220, 20, '#e0a63a', 6); R(c, -60, -230, 140, 90, 10, '#bfe3f2', 4); [C(c, wx, -20, 40, '#1c1c22', 5) for wx in (-70, 70)]
        for k in range(3): danfo(c, x - 900 - k * 640, 960, .55)
        if e1 > 0: plate(c, 400, 260, 'BY ROAD', U_(q, 1), 80, '#f4d35e')
        if q.kw.get('mode') == 'trailer' and e0 > 0 and e1 <= 0: text(c, 'slowly...', 400, 300, 60, INK)
    elif md == 'ribbon':
        sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); lekki(c, q, 'day')
        cut = e1 > 0; c.new_path(); c.move_to(200, 640)
        if not cut: c.line_to(1720, 640); c.set_source_rgb(*rgb('#c8312c')); c.set_line_width(26); c.stroke()
        else:
            k = clamp(e1 / .5); c.move_to(200, 640); c.line_to(940, 640 + 200 * k); c.set_source_rgb(*rgb('#c8312c')); c.set_line_width(26); c.stroke(); c.new_path(); c.move_to(1720, 640); c.line_to(980, 640 + 200 * k); c.stroke()
            for k_ in range(30): u = e1 - .1; C(c, 200 + (k_ * 61) % 1500, (k_ * 37) % 300 + u * 500 % 900, 10, ('#f4d35e', '#d8487a', '#3b82d8', '#9be08a')[k_ % 4], 0.1)
        if e0 > 0: plate(c, 960, 200, 'MAY 2023', U_(q, 0), 80, '#ffffff')
    elif md == 'callback':
        room(c, '#dfe6ee', '#7a6a5a', 860, '#cfd8e2'); cam(c, 1)
        if e0 > 0:
            with at(c, 600, 560, max(.01, sp(e0))): R(c, -300, -150, 600, 300, 8, '#2b5ea8', 6); [LN(c, -300, -150 + j * 50, 300, -150 + j * 50, lw=2, col='#ffffff', a=.4) for j in range(6)]; text(c, '10 YEARS', 0, 20, 80, (1, 1, 1))
        if e1 > 0: swing_tag(c, 1350, 200, '$20 BILLION BET', e1 + .05, drop=420, col='#f4d35e', size=70)
    lab(c, q); finish(c, .38)

@sc(pos=[(1100, 560), (1300, 560)], z=1.2, snd='pop2')
def lagos(c, q):
    e0, e1 = q.e(0), q.e(1); cam(c, .7); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#1d4a6a'), rgb('#2b6f8f')); cam(c, 1)
    land = [(-300, -200), (2300, -200), (2300, 560), (1900, 600), (1500, 590), (1200, 610), (900, 620), (600, 600), (300, 610), (-300, 600)]
    c.new_path(); poly(c, land); fs(c, rgb('#e6c88f'), 7); FB(c, 300, 470, 1000, 40, '#5aa0c8'); text(c, 'LAGOS LAGOON', 800, 450, 40, (1, 1, 1))
    text(c, 'LAGOS', 500, 300, 80, rgb('#7a5a3a')); text(c, 'ATLANTIC OCEAN', 960, 860, 60, (1, 1, 1), a=.6)
    if e0 > 0:
        y = lerp(-100, 560, clamp(e0 / .5))
        with at(c, 1600, y, 1.3): C(c, 0, -60, 40, '#d9473a', 6); PG(c, [(-28, -40), (0, 0), (28, -40)], '#d9473a', 5); C(c, 0, -60, 14, '#ffffff', 3)
        plate(c, 1600, 380, 'LEKKI', U_(q, 0) + .3, 70, '#f4d35e')
    if e1 > 0: c.new_path(); c.move_to(700, 700); c.curve_to(1000, 760, 1300, 740, 1560, 640); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(6); c.set_dash([16, 12]); c.stroke(); c.set_dash([])
    finish(c, .4)

@sc(pos=[(960, 520)], z=1.15, snd='tear')
def cal(c, q):
    e0, e1 = q.e(0), q.e(1); a, b, top = q.kw['a'], q.kw['b'], q.kw['top']
    room(c, '#dfe6ee', '#7a6a5a', 860, '#cfd8e2'); cam(c, 1); circ = q.kw.get('mode') == 'circle'
    if circ:
        calendar(c, 960, 520, top, b, 2.6); u = e0
        if u > 0: k = clamp(u / .6); c.new_path(); c.arc(960, 560, 190, -math.pi / 2, -math.pi / 2 + k * TAU); c.set_source_rgb(*rgb('#d62f2f')); c.set_line_width(18); c.stroke()
        if u > .5: plate(c, 1450, 300, 'A FEW WEEKS', u - .5, 70, '#ff8a7a', rot=.05)
    else:
        u = e1; flipk = clamp(u / .5) if u > 0 else 0
        if a.isdigit() and b.isdigit() and len(a) == 4:
            cur = str(int(lerp(int(a), int(b), smooth(u / 1.5)))) if u > 0 else a; calendar(c, 960, 520, top, cur, 2.6)
        else:
            calendar(c, 960, 520, top if not b.isdigit() or len(top) > 3 else top, b if flipk >= 1 else a, 2.6)
            if 0 < flipk < 1:
                with at(c, 960 + 400 * flipk, 520 - 300 * flipk, 2.6 * (1 - .5 * flipk), flipk * 1.5): calendar(c, 0, 0, top, a, 1)
        if q.kw.get('mode') is None and e0 > 0 and top == 'YEAR' and u > 0: plate(c, 1500, 300, '10 YEARS', u, 80, '#f4d35e', rot=.05)
        if top == '2026' and u > 0: plate(c, 1500, 300, 'THINGS TURNED', u, 64, '#9be08a', rot=.05)
        if top == 'OCT' and u > 0: plate(c, 1500, 300, 'EXTENDED', u, 70, '#f4d35e', rot=.05)
    finish(c, .38)

@sc(pos=[(800, 520), (1350, 420)], z=1.14, snd='pop2')
def buka(c, q):
    e0, e1 = q.e(0), q.e(1); room(c, '#e9c48a', '#7a5a3e', 860, '#d9b47a'); cam(c, 1)
    R(c, 200, 700, 1100, 60, 8, '#8a5a35', 6)
    for k in range(4): EL(c, 360 + k * 240, 680, 90, 40, '#30343c', 5); steam(c, q.tg, 360 + k * 240, 620, .8)
    man(c, q, 760, 960, 1.25, LOOKS['g1'], None, 'hold' if e1 > 0 else 'rest', turn=.3, smile=-.5 if e1 > 0 else .3, sweat=1 if e1 > 0 else 0)
    with at(c, 1350, 860, 1.3): R(c, -110, -200, 220, 200, 20, '#e9e4d8', 6); text(c, 'RICE', 0, -110, 50, INK); text(c, 'IMPORTED', 0, -50, 34, rgb('#c8312c'))
    if e0 > 0: plate(c, 760, 200, 'A BUKA IN SURULERE', U_(q, 0), 60, '#f4d35e')
    if e1 > 0: plate(c, 1350, 360, 'FROM TEXAS', U_(q, 1), 60, '#ff8a7a', rot=.05)
    lab(c, q); finish(c, .38)

# ------------------------------------------------------------------ the fights
@sc(pos=[(960, 420), (1300, 520)], z=1.12, snd='thunk')
def ring(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    if md in ('bell', 'referee'):
        cam(c, .8); vgrad(c, -400, -300, W + 800, H + 600, rgb('#1d1440'), rgb('#3a2a5a')); glow(c, 960, 200, 900, rgb('#ffffff'), .25); cam(c, 1)
        PG(c, [(200, 760), (1720, 760), (1880, 1000), (40, 1000)], '#c8463c', 7)
        for k in range(3): LN(c, 160, 520 + k * 80, 1760, 520 + k * 80, lw=8, col='#ffffff')
        tank(c, q, 600, 860, .8, smile=-.1, brow=.8, hands='hold' if md == 'bell' else 'tankrest', plaster=0, crown=0)
        actor(c, 1350, 860, 1.2, LOOKS['boss'], pose(q.tg, [(-9, 'hold')]), turn=-.3, brow=.7, smile=-.3)
        if md == 'bell' and e0 > 0 and e0 < 1.2: bigtext(c, 'DING DING', 960, 300, 110, '#f4d35e')
        if md == 'referee':
            u = e0; actor(c, 960, lerp(1300, 900, smooth(u / .6)) if u > 0 else 1400, 1.25, LOOKS['bird'] | dict(jacket='#1f8a4c', glasses=False), pose(q.tg, [(-9, 'shrug')]), smile=.2)
            if u > 0: plate(c, 960, 180, 'LAWMAKERS STEP IN', u, 64, '#f4d35e')
    elif md == 'importers':
        sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); ground(c, '#7a7d85', 840)
        tank(c, q, 1450, 900, .85, smile=.4, gaze=(-.8, 0), plaster=0, crown=0)
        for k in range(3):
            x = 250 + k * 330
            with at(c, x, 920, .7): tanker(c, 0, 0, 1, '#6a707a')
            if e0 > 0: face(c, x + 100, 740, 40, gaze=(.8, 0), brow=.9, smile=-.6, skin='#d9dde2')
        if e0 > 0: plate(c, 600, 300, 'FUEL IMPORTERS', U_(q, 0), 60, '#ffffff')
        if e1 > 0: plate(c, 1450, 300, 'THE GIANT', U_(q, 1), 60, '#f4d35e')
    elif md in ('podiums', 'bubble'):
        room(c, '#33405a', '#4a3a30', 860, '#2b364c'); glow(c, 960, 200, 1000, rgb('#ffffff'), .2); cam(c, 1)
        for x, nm in ((560, 'REGULATOR'), (1360, 'REFINERY')):
            R(c, x - 170, 700, 340, 340, 10, '#5a3a26', 7); text(c, nm, x, 800, 44, (1, 1, 1)); LN(c, x, 700, x + 40, 560, lw=8); C(c, x + 44, 550, 20, '#30343c', 4)
        actor(c, 560, 700, 1.0, LOOKS['boss'] | dict(jacket='#3b6ea5'), pose(q.tg, [(-9, 'point' if md == 'podiums' else 'rest')]), turn=.4, brow=.6, smile=-.3, mouth=abs(math.sin(q.tg * 9)) * .6 if (md == 'podiums' and int(q.t * 1.5) % 2 == 0) else 0)
        actor(c, 1360, 700, 1.0, LOOKS['dang'], pose(q.tg, [(-9, 'point')]), turn=-.4, brow=.6, smile=-.3, mouth=abs(math.sin(q.tg * 9)) * .6 if (md == 'bubble' or int(q.t * 1.5) % 2 == 1) else 0)
        if md == 'bubble':
            if e0 > 0: lower_label(c, 'ALIKO DANGOTE', clamp(e0 / .4))
            if e1 > 0: plate(c, 1150, 260, 'UNDERMINING|THE MARKET?', U_(q, 1), 60, '#ffffff', rot=-.04)
        if md == 'podiums' and e1 > 0: plate(c, 960, 200, 'IN PUBLIC', U_(q, 1), 64, '#f4d35e')
    lab(c, q); finish(c, .4)

@sc(pos=[(960, 420), (700, 420)], z=1.12, snd='ding')
def boards(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); sky(c, '#f3b35a', '#fbe3b8', (1650, 220), q.t, 2); skyline(c, False, 3); ground(c, '#8a8f98', 860)
    vals = dict(face=(774, 900, 900), **{'739': (739, 900, 900), '900': (739, 950, 900), 'nnpc': (739, 950, 860)})[md]
    for k, (x, nm, col) in enumerate(((520, 'DANGOTE AT MRS', '#1f8a4c'), (960, 'RIVALS', '#c8463c'), (1400, 'NNPC', '#2b5ea8'))):
        v = vals[k]
        if md == '739' and k == 0: v = int(lerp(900, 739, smooth(e0 / .8))) if e0 > 0 else 900
        if md == 'nnpc' and k == 2: v = int(lerp(950, 860, smooth(e0 / .8))) if e0 > 0 else 950
        LN(c, x, 860, x, 520, lw=14); R(c, x - 180, 220, 360, 300, 14, col, 7); text(c, nm, x, 290, 36, (1, 1, 1)); R(c, x - 140, 320, 280, 150, 10, '#101418', 5); text(c, 'N%d' % v, x, 425, 84, rgb('#7dffb0'), font='Patrick Hand')
        if md == '900' and k == 1: face(c, x, 720, 44, sweat=1, brow=-.8, smile=-.5, skin='#e9e4d8')
    if md == 'face' and e0 > 0: plate(c, 960, 140, 'PRICE WAR', U_(q, 0), 80, '#f4d35e')
    if md == '739' and e1 > 0: plate(c, 520, 640, 'N739 A LITRE', U_(q, 1), 56, '#9be08a')
    if md == '900' and e1 > 0: plate(c, 1180, 600, 'ABOVE N900', U_(q, 1), 56, '#ff8a7a')
    if md == 'nnpc' and e0 > 0: plate(c, 1400, 640, 'CUT TOO', U_(q, 0), 56, '#ffffff')
    finish(c, .38)

@sc(pos=[(960, 420), (960, 420)], z=1.12, snd='paper')
def staff(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    if md == 'picket':
        sky(c, '#9ab6cc', '#e8eef2', None, q.t, 4); lekki(c, q, 'day')
        for i in range(6):
            x = 200 + i * 300; bob = 12 * math.sin(q.tg * 4 + i)
            actor(c, x, 960, .85, LOOKS[('g1', 'mot1', 'cond', 'nb1', 'g2', 'att')[i]], pose(q.tg, [(-9, 'up')]), smile=-.2, brow=-.5)
            with at(c, x, 520 + bob, .9, .05 * math.sin(q.tg * 2 + i)): LN(c, 0, 0, 0, 140, lw=8); R(c, -110, -100, 220, 110, 6, '#fffdf4', 5); [LN(c, -80, -70 + j * 30, 80 - j * 40, -70 + j * 30, lw=6, a=.3) for j in range(3)]
        if e0 > 0: plate(c, 960, 160, 'PENGASSAN PICKET', U_(q, 0), 64, '#f4d35e')
    else:
        room(c, '#dfe6ee', '#7a6a5a', 860, '#cfd8e2'); window(c, 1450, 120, 330, 280, False, 9); cam(c, 1)
        if md == 'ids':
            R(c, 1300, 120, 400, 300, 6, '#bfe3f2', 0.1)
            for k in range(30):
                u = e1 - k * .06
                if u > 0:
                    with at(c, 1500 - u * 500 - (k % 5) * 60, 260 + u * u * 300 + (k % 4) * 30, .6, u * 4 + k): R(c, -60, -40, 120, 80, 6, '#ffffff', 4); C(c, -28, -4, 16, '#c9ced6', 3); LN(c, 0, -10, 40, -10, lw=4, a=.4)
            if e0 > 0: plate(c, 600, 260, 'SEPTEMBER 2025', U_(q, 0), 60, '#ffffff')
            if e1 > 0: plate(c, 600, 420, 'ABOUT 800 DISMISSED', U_(q, 1), 60, '#ff8a7a')
        elif md == 'alleged':
            R(c, 500, 700, 900, 40, 6, '#8a5a35', 6)
            with at(c, 960, 560, 1.4, -.05): R(c, -220, -160, 440, 300, 10, '#e9c48a', 6); text(c, 'SABOTAGE', 0, -60, 60, INK)
            if e0 > 0: stamp(c, 960, 600, 'ALLEGED', clamp(e0 / .25), -.15, '#d62f2f', 110)
            text(c, "the refinery's accusation", 960, 950, 40, INK)
        elif md == 'ledger':
            R(c, 400, 760, 1100, 40, 6, '#8a5a35', 6)
            with at(c, 960, 520, 1.3): R(c, -380, -220, 760, 440, 10, '#fdf7e6', 6); LN(c, 0, -220, 0, 220, lw=4, a=.5)
            for j in range(6):
                if e1 > j * .15: text(c, '-' + str(10 + j * 7), 760 + (j % 2) * 380 - 260, 360 + (j // 2) * 120, 60, rgb('#c8312c'))
            if e1 > 0: plate(c, 960, 160, 'THE BOOKS LOOKED BAD', U_(q, 1), 60, '#ff8a7a')
    lab(c, q); finish(c, .38)

@sc(pos=[(960, 520)], z=1.06, snd='ding')
def sunset(c, q):
    lekki(c, q, 'dusk')
    for k in range(4): x = (k * 500 + q.tg * 70) % 2400 - 200; y = 260 + 40 * math.sin(k + q.tg); c.new_path(); c.move_to(x - 20, y); c.line_to(x, y + 10); c.line_to(x + 20, y); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    tank(c, q, 960, 960, 1.05, lid=.7, smile=.5, plaster=0, crown=0)
    if q.e(0) > 0: plate(c, 960, 180, 'CALM', U_(q, 0), 90, '#f4d35e')
    finish(c, .4)

# ------------------------------------------------------------------ Third Mainland Bridge
@sc(pos=[(960, 520), (960, 520), (960, 300)], z=1.1, snd='pop2')
def bridge(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    sky(c, '#f3b35a', '#fbe3b8', (1650, 220), q.t, 2); skyline(c, False, 7); sea(c, q, 760, '#3a7fa0')
    cam(c, 1); FB(c, -500, 640, W + 1000, 40, '#9aa3ad'); LN(c, -500, 640, W + 500, 640, lw=6)
    for k in range(14): R(c, -300 + k * 200, 680, 40, 200, 4, '#8a929c', 4)
    tk = (md in ('tankers', 'counter')) or (md == 'rush' and False); conv = clamp(e0 / 1.0) if md == 'tankers' and e0 > 0 else (1 if md == 'counter' else 0)
    for k in range(9):
        x = (k * 260 + q.tg * (60 if md == 'rush' else 30)) % 2400 - 300
        if conv > (k / 9): tanker(c, x, 640, .32)
        else: car(c, x, 640, .3, ('#c8463c', '#3b6ea5', '#e0a63a', '#f2c12e')[k % 4], .5)
    if md == 'rush' and e1 > 0: plate(c, 960, 200, 'RUSH HOUR', U_(q, 1), 70, '#f4d35e')
    if md == 'tankers' and e0 > 0: plate(c, 960, 200, '1/5 OF THE WORLD\'S OIL', U_(q, 0), 64, '#f4d35e')
    if md == 'counter':
        v = 20e6 * smooth(e1 / 1.4) if e1 > 0 else 0; R(c, 640, 140, 640, 170, 16, '#17181c', 6); text(c, '{:,}'.format(int(v)), 960, 250, 96, rgb('#7dffb0'), font='Patrick Hand'); text(c, 'BARRELS A DAY, BEFORE THE WAR', 960, 360, 40, INK)
    lab(c, q); finish(c, .38)

# ------------------------------------------------------------------ a lift with a floor display (prices, shares)
@sc(pos=[(960, 420), (960, 420), (960, 420)], z=1.12, snd='ding')
def lift(c, q):
    vals = q.kw['vals']; v = roll(q, vals, q.kw.get('ro', 0), 1.0); unit = q.kw['unit']; dec = q.kw.get('dec', 0)
    room(c, '#cfd9e2', '#6a6f78', 900, '#bcc8d2', False); cam(c, 1)
    lo, hi = (60, 130) if unit == '$' else (480, 720); k = clamp((v - lo) / (hi - lo)); shaftx = 960
    R(c, shaftx - 300, 120, 600, 860, 10, '#9aa3ad', 7)
    for j in range(9): LN(c, shaftx - 300, 120 + j * 100, shaftx - 260, 120 + j * 100, lw=4)
    if q.kw.get('floor'):
        LN(c, shaftx - 340, lerp(900, 250, clamp((525 - lo) / (hi - lo))), shaftx + 340, lerp(900, 250, clamp((525 - lo) / (hi - lo))), lw=6, col='#c8312c'); text(c, 'IPO PRICE N525', shaftx + 520, lerp(900, 250, clamp((525 - lo) / (hi - lo))) + 14, 40, INK)
    cy = lerp(900, 250, k)
    with at(c, shaftx, cy, 1): R(c, -220, -170, 440, 300, 16, '#e0a63a', 7); R(c, -170, -130, 340, 220, 10, '#30343c', 5); text(c, q.kw['sign'], 0, -60, 48, (1, 1, 1)); text(c, (unit + ('%.1f' % v if dec else '%d' % round(v))) if unit == '$' else ('N' + ('%.2f' % v if dec and v % 1 else '%d' % round(v))), 0, 40, 90, rgb('#7dffb0'), font='Patrick Hand')
    if q.kw.get('down'): [LN(c, shaftx + 330, cy - 60 + j * 40, shaftx + 380, cy - 60 + j * 40, lw=6, col='#ffffff', a=.6) for j in range(3)]
    if q.kw.get('marks'):
        for nm, val, ev in (('MARCH PEAK $118', 118, 2), ('JANUARY', 61, 1)):
            yy = lerp(900, 250, clamp((val - lo) / (hi - lo))); LN(c, shaftx + 300, yy, shaftx + 480, yy, lw=6, col='#c8312c' if val > 100 else '#3b6ea5')
            if q.e(ev) > 0: plate(c, shaftx + 650, yy, nm, q.e(ev), 44, '#ffffff')
    if q.kw.get('floor') and q.e(2) > 0: plate(c, 400, 300, 'JUST N5 ABOVE', U_(q, 2), 60, '#ff8a7a')
    if q.kw.get('plate') and q.e(1) > 0: plate(c, 1500, 300, q.kw['plate'], U_(q, 1), 80, '#9be08a')
    if q.kw.get('ding') and q.e(1) > 0: plate(c, 1500, 300, 'ALMOST $119', U_(q, 1), 70, '#ff8a7a')
    lab(c, q); finish(c, .38)

# ------------------------------------------------------------------ pies and jerrycans
@sc(pos=[(960, 520), (960, 520)], z=1.12, snd='pop2')
def pie(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); room(c, '#e9e4d8', '#7a6a5a', 900, '#dcd5c4'); cam(c, 1)
    def disc(frac, col, lab_, hi_col='#c8463c', u=1, cut=False):
        cx, cy, r = 960, 560, 300; C(c, cx, cy, r, '#e9e4d8', 7); k = smooth(u / .9) if u > 0 else 0
        c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + TAU * frac * k); c.close_path(); fs(c, rgb(hi_col), 6)
        if lab_ and u > .5: plate(c, cx + 480, cy - 200, lab_, u - .5, 60, '#ffffff')
    if md == 'europe':
        disc(.25, '#3b6ea5', '-25% DIESEL + JET', '#c8463c', e1); text(c, 'EUROPE', 960, 960, 60, INK)
    elif md == 'half': disc(.52, '#3b6ea5', 'JUST OVER HALF EXPORTED', '#1f8a4c', e0); text(c, 'APRIL OUTPUT', 960, 960, 60, INK)
    elif md == 'imp60': disc(.60, '#3b6ea5', 'IMPORTS: ~60%', '#8a8f98', e1); text(c, "NIGERIA'S PETROL, 2025", 960, 960, 56, INK)
    elif md == 'imp20':
        u = e0; cx, cy, r = 960, 560, 300; C(c, cx, cy, r, '#1f8a4c', 7); fr = lerp(.6, .22, smooth(u / 1.2)) if u > 0 else .6
        c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + TAU * fr); c.close_path(); fs(c, rgb('#8a8f98'), 6)
        if u > .8: plate(c, cx + 480, cy - 200, 'IMPORTS: ~20%', u - .8, 60, '#ffffff'); plate(c, cx - 480, cy + 200, 'LOCAL', u - .8, 60, '#9be08a')
        text(c, "NIGERIA'S PETROL, 2026", 960, 960, 56, INK)
    elif md == 'jerry':
        for k in range(4):
            g = e0 > .2 + k * .2 and k < 3
            with at(c, 420 + k * 360, 800, 2.0): jerry(c, '#c8463c', grey=g)
        if e1 > 0: plate(c, 960, 220, 'FROM THE MIDDLE EAST: 3 IN 4', U_(q, 1), 60, '#ff8a7a')
        text(c, 'East + Southern Africa fuel imports', 960, 1000, 40, INK)
    finish(c, .38)

# ------------------------------------------------------------------ planes
def plane(c, x, y, s=1.0, rot=0.0, col='#ffffff'):
    with at(c, x, y, s, rot):
        c.new_path(); rr(c, -260, -40, 520, 80, 40); fs(c, rgb(col), 6); PG(c, [(-40, 0), (60, 0), (-20, 200), (-90, 200)], col, 5); PG(c, [(-40, 0), (60, 0), (-20, -200), (-90, -200)], col, 5); PG(c, [(-260, 0), (-200, 0), (-250, -110), (-290, -110)], col, 5)
        for k in range(5): C(c, -120 + k * 60, -6, 10, '#3b82d8', 3)
@sc(pos=[(960, 420), (960, 420)], z=1.12, snd='whip')
def planes(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    if md in ('swerve', 'pipeline'):
        cam(c, .7); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#1d4a6a'), rgb('#2b6f8f')); cam(c, 1)
        eu = [(500, 60), (1500, 40), (1600, 320), (1200, 360), (900, 330), (600, 300)]; afr = [(300, 620), (1100, 600), (1300, 700), (1150, 1100), (700, 1100), (350, 800)]
        c.new_path(); poly(c, eu); fs(c, rgb('#d9c08a'), 6); c.new_path(); poly(c, afr); fs(c, rgb('#e6c88f'), 6); text(c, 'EUROPE', 1000, 200, 60, rgb('#7a5a3a')); text(c, 'AFRICA', 800, 900, 60, rgb('#7a5a3a'))
        if md == 'swerve':
            u = q.t; x = lerp(200, 1700, (u / 4) % 1); y = 480 + (220 * math.sin(u * 2) if e0 > 0 else 0); plane(c, x, y, .3, .4 * math.cos(u * 2) if e0 > 0 else 0)
            if e1 > 0:
                with at(c, 1500, 780, max(.01, sp(e1))): R(c, -120, -70, 240, 140, 14, '#17181c', 5); c.new_path(); c.arc(0, 40, 80, math.pi, TAU); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke(); LN(c, 0, 40, -70, 10, lw=6, col='#c8312c'); text(c, 'E', -84, 10, 26, rgb('#c8312c'))
        else:
            lag = (560, 640); k = smooth(e1 / 1.4) if e1 > 0 else (smooth(e0 / 1.4) * .6 if e0 > 0 else 0)
            c.new_path(); c.move_to(*lag); c.line_to(lerp(lag[0], 1000, k), lerp(lag[1], 220, k)); c.set_source_rgb(*rgb('#9aa3ad')); c.set_line_width(36); c.stroke()
            C(c, lag[0], lag[1], 20, '#1f8a4c', 5); text(c, 'LEKKI', lag[0] - 90, lag[1] + 10, 40, INK)
            if e0 > 0: plate(c, 1450, 560, '~80,000 B/D OF JET FUEL', U_(q, 0), 52, '#f4d35e')
    else:
        sky(c, '#9ab6cc', '#e8eef2', None, q.t, 4); ground(c, '#6a6f78', 760)
        for k in range(6): LN(c, k * 400 - 100, 900, k * 400 + 100, 900, lw=12, col='#f4efe0')
        if md == 'empty':
            for k in range(4):
                plane(c, 240 + k * 480, 680, .6)
                with at(c, 240 + k * 480, 460, .6): R(c, -80, -50, 160, 100, 10, '#17181c', 4); LN(c, 0, 30, -50, 0, lw=6, col='#c8312c'); text(c, 'E', -60, 0, 30, rgb('#c8312c'))
            if e1 > 0: plate(c, 960, 160, 'NEEDED: JET FUEL', U_(q, 1), 70, '#f4d35e')
        else:
            n = int(clamp(q.t / 3.2) * 12) + 1
            for k in range(12):
                x = 120 + (k % 6) * 330; y = 560 + (k // 6) * 230; plane(c, x, y, .38)
                if k < n: with_ = None; C(c, x + 120, y - 70, 26, '#3fbf6a', 4); LN(c, x + 106, y - 70, x + 118, y - 58, lw=6, col='#ffffff'); LN(c, x + 118, y - 58, x + 136, y - 84, lw=6, col='#ffffff')
            if e0 > 0: plate(c, 960, 160, 'ABOUT 490 JETS A DAY', U_(q, 0), 70, '#f4d35e')
            text(c, 'at about 26,000 litres per mid-size jet', 960, 1050, 34, (1, 1, 1))
    finish(c, .38)

# ------------------------------------------------------------------ the spotlight search
@sc(pos=[(960, 520), (900, 600), (760, 640)], z=1.15, snd='whip')
def spot(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    cam(c, .8); vgrad(c, -400, -300, W + 800, H + 600, rgb('#0b1022'), rgb('#1d2550')); [FB(c, (i * 137) % 2200 - 140, (i * 89) % 900, 4, 4, '#ffffff', .5) for i in range(60)]; cam(c, 1)
    if md == 'globe':
        C(c, 960, 560, 380, '#3b82d8', 8); PG(c, [(800, 360), (900, 330), (980, 420), (900, 520), (820, 470)], '#5fbf6a', 5); PG(c, [(1020, 560), (1150, 520), (1200, 700), (1060, 800)], '#5fbf6a', 5)
        a = q.t * 1.7; sx_, sy_ = 960 + 300 * math.cos(a), 560 + 200 * math.sin(a); glow(c, sx_, sy_, 170, rgb('#fff2c4'), .55)
        if e1 > 0: plate(c, 960, 140, 'FUEL FROM... WHERE?', U_(q, 1), 70, '#f4d35e')
    else:
        x0, y0, S_ = 560, 70, 920; P_ = lambda p: (x0 + p[0] * S_ * .92, y0 + p[1] * S_)
        c.new_path(); poly(c, [P_(p) for p in AF]); fs(c, rgb('#e6c88f'), 7); nx, ny = P_(PINS['Nigeria'])
        if md == 'africa': a = q.t * 1.4; sx_, sy_ = lerp(1400, nx, clamp(q.t / 3.5)) + 80 * math.cos(a), lerp(300, ny, clamp(q.t / 3.5)) + 60 * math.sin(a)
        else: sx_, sy_ = nx, ny
        glow(c, sx_, sy_, 200, rgb('#fff2c4'), .6)
        if md == 'africa' and e0 > 0: plate(c, 1500, 200, 'OUTSIDE THE GULF', U_(q, 0), 60, '#f4d35e')
        if md == 'lekki':
            u = e0
            with at(c, nx + 160, ny + 220, .38): tank(c, q, 0, 0, 1, lid=0 if u > 0 else .8, gaze=(-.4, -.4), smile=.4, plaster=1, crown=0)
            for k in range(3): x = (k * 300 + q.tg * 60) % 900 + nx - 700
            if e1 > 0: plate(c, 1450, 200, 'NO HORMUZ NEEDED', U_(q, 1), 60, '#9be08a')
    finish(c, .45)

# ------------------------------------------------------------------ Africa map, new modes
@sc(pos=[(1270, 600), (900, 560), (1000, 500), (1000, 500), (1000, 500)], z=1.12, snd='pop2')
def africa(c, q):
    md = q.kw.get('mode'); cam(c, .7); vgrad(c, -400, -300, W + 800, H + 600, rgb('#1d4a6a'), rgb('#2b6f8f'))
    for i in range(12): LN(c, -400, 80 + i * 90, W + 400, 80 + i * 90 + 20, lw=3, col='#ffffff', a=.06)
    cam(c, 1); x0, y0, S_ = 560, 70, 920; P_ = lambda p: (x0 + p[0] * S_ * .92, y0 + p[1] * S_)
    c.new_path(); poly(c, [P_(p) for p in AF]); fs(c, rgb('#e6c88f'), 7); nx, ny = P_(PINS['Nigeria']); C(c, nx, ny, 18, '#1f8a4c', 5)
    PX = dict(PINS, Cameroon=(.45, .47), Togo=(.31, .43), Tanzania=(.79, .58))
    if md == 'east':
        glow(c, *P_((.8, .62)), 360, rgb('#ff6a4a'), .4); plate(c, *P_((.8, .62)), 'EAST + SOUTHERN AFRICA', q.e(0) + .02 if q.e(0) > 0 else -1, 44, '#ff8a7a')
    if md == 'tripled':
        k = 3 if q.e(1) > 0 else 1
        for j in range(3 * k): a = j / (3 * k) * TAU; d = 120 + 40 * (j % 3);
        for j in range(3 * k):
            a = -1.2 + j * .45; with_ = at(c, nx + math.cos(a) * 200, ny + math.sin(a) * 160, .2 * max(.01, sp(q.e(1) - j * .05)) if j >= 3 else .2)
            with with_: ship(c, 1, '', '#1f8a4c')
        if q.e(1) > 0: plate(c, 1500, 200, 'NEARLY X3', U_(q, 1), 80, '#9be08a')
    if md == 'cargoes':
        for k, nm in enumerate(('Ivory', 'Cameroon', 'Tanzania', 'Ghana', 'Togo')):
            u = q.e(k)
            if u > 0:
                tx, ty = P_(PX[nm]); kk = smooth(u / .8); x, y = lerp(nx, tx, kk), lerp(ny, ty, kk) + (0 if nm != 'Tanzania' else 160 * math.sin(kk * math.pi))
                with at(c, x, y, .16): ship(c, 1, '', '#1f8a4c')
                if kk >= 1: text(c, ('IVORY COAST', 'CAMEROON', 'TANZANIA', 'GHANA', 'TOGO')[k], tx + (40 if nm in ('Tanzania', 'Cameroon') else -40), ty + (k % 2) * 46 - 22, 44, INK, align='l' if nm in ('Tanzania', 'Cameroon') else 'r')
        plate(c, 400, 200, '12 CARGOES', U_(q, 0) if q.e(0) > 0 else -1, 64, '#f4d35e')
    if md == 'tanzania':
        tx, ty = P_(PX['Tanzania']); glow(c, tx, ty, 100, (.3, 1, .5), .5); C(c, tx, ty, 18, '#3fbf6a', 5)
        if q.e(1) > 0: plate(c, tx + 200, ty - 200, 'FIRST IN EAST AFRICA', U_(q, 1), 50, '#9be08a')
    if md == 'lights':
        u = q.e(0)
        for j in range(54):
            px, py = AF[j % len(AF)]; cx_, cy_ = .5 + (px - .5) * (.3 + .6 * ((j * 7) % 10) / 10), .5 + (py - .5) * (.3 + .6 * ((j * 3) % 10) / 10)
            if u - j * .02 > 0: x, y = P_((cx_, cy_)); glow(c, x, y, 40, rgb('#ffe9a8'), .6); C(c, x, y, 8, '#f4d35e', 0.1)
        if u > 0: plate(c, 1550, 200, 'ALL 54 COUNTRIES', U_(q, 0), 64, '#f4d35e')
    lab(c, q); finish(c, .4)

@sc(pos=[(1000, 420), (1000, 420)], z=1.14, snd='pop2')
def presser(c, q):
    room(c, '#33405a', '#4a3a30', 860, '#2b364c'); glow(c, 960, 200, 900, rgb('#ffffff'), .25); cam(c, 1)
    R(c, 500, 700, 900, 60, 8, '#8a5a35', 7); [LN(c, 760 + k * 120, 700, 800 + k * 110, 600, lw=6) for k in range(4)]; [C(c, 800 + k * 110, 590, 18, '#30343c', 4) for k in range(4)]
    actor(c, 960, 780, 1.55, LOOKS['dang'], pose(q.tg, [(-9, 'rest'), (q.ts(1), 'point')]), smile=.3, blink=blinking(q.tg, .4))
    for k in range(5): f = (q.tg * 1.3 + k * .37) % 1; glow(c, 200 + k * 380, 300 + (k % 2) * 80, 120, rgb('#ffffff'), .6 if f < .08 else 0)
    if q.e(0) > 0: lower_label(c, 'ALIKO DANGOTE', clamp(q.e(0) / .4))
    if q.e(1) > 0: plate(c, 960, 180, 'ONE SENTENCE', U_(q, 1), 64, '#f4d35e')
    finish(c, .4)

@sc(pos=[(700, 520), (1100, 520)], z=1.12, snd='register')
def gen(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1); cam(c, .5); vgrad(c, -700, -500, W + 1400, H + 1000, rgb('#0b1022'), rgb('#232a4a')); cam(c, .8)
    for i in range(6): x = -200 + i * 420; R(c, x, 400, 360, 420, 6, '#1d2238', 4)
    cam(c, 1); c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#2a2d38'), 6)
    glow(c, 960, 560, 520, rgb('#ffd27a'), .55); R(c, 660, 360, 600, 460, 10, '#e9c48a', 6); plate(c, 960, 330, 'GENERATORS', 9, 50, '#f4d35e')
    for k in range(3): R(c, 720 + k * 180, 640, 150, 140, 12, '#c8463c', 5); C(c, 795 + k * 180, 700, 30, '#30343c', 4)
    man(c, q, 960, 900, 1.0, LOOKS['nb1'], None, 'hips', smile=.9)
    if md == 'shop' and e1 > 0: plate(c, 400, 200, 'BLACKOUT', U_(q, 1), 70, '#ffffff')
    if md == 'crowd':
        M.crowd(c, -200, 1040, W + 400, 1, 22, .5, seed=7, jump=.8)
        for k in range(6): u = q.t - k * .3; (plate(c, 200 + k * 300, 720 - (k % 2) * 60, 'N!', u, 40, '#9be08a', rot=.1 * (k % 3 - 1)) if u > 0 else None)
        if e0 > 0: plate(c, 400, 200, 'NO DISCOUNT', U_(q, 0), 64, '#ff8a7a')
        if e1 > 0: plate(c, 1500, 200, 'JUST STOCK', U_(q, 1), 64, '#9be08a')
    finish(c, .5)

@sc(pos=[(960, 420), (960, 420)], z=1.12, snd='ding')
def podium(c, q):
    room(c, '#3a2a5a', '#2a1f40', 860, '#33264f'); glow(c, 960, 300, 700, rgb('#ffd27a'), .4); cam(c, 1)
    for x, h, n, lb in ((560, 220, '2', ''), (960, 340, '1', 'LEKKI'), (1360, 160, '3', '')):
        R(c, x - 170, 860 - h, 340, h, 8, '#e9e4d8' if n != '1' else '#f4d35e', 6); text(c, n, x, 860 - h + 110, 110, INK)
    tank(c, q, 960, 520, .45, smile=.9, plaster=1, crown=0)
    if q.e(1) > 0:
        with at(c, 960, 330, max(.01, sp(q.e(1)))): C(c, 0, 0, 40, '#f4d35e', 6); LN(c, -20, -40, -50, -120, lw=10, col='#c8463c'); LN(c, 20, -40, 50, -120, lw=10, col='#3b6ea5')
        plate(c, 960, 140, "EUROPE'S BIGGEST JET FUEL SUPPLIER", U_(q, 1), 50, '#f4d35e')
    if q.e(0) > 0: text(c, 'for a stretch of 2026', 960, 1020, 40, (1, 1, 1))
    finish(c, .4)

@sc(pos=[(960, 420), (1440, 515), (1300, 520)], z=1.12, snd='pop2')
def fert(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    def sack(c, lab_='UREA'): EL(c, 0, -60, 70, 80, '#e9e4d8', 5); text(c, lab_, 0, -40, 34, INK)
    if md == 'stuck':
        from scenes_d1 import gulf_map, SX, SY
        gulf_map(c, q); R(c, SX - 60, SY - 200, 120, 400, 8, '#6a707a', 7)
        for k in range(5):
            with at(c, SX - 200 - k * 90, SY + 20 - (k % 2) * 40, .7): sack(c)
        if e0 > 0: plate(c, 700, 860, '1/5 OF FERTILISER EXPORTS', U_(q, 0), 54, '#ff8a7a')
    else:
        sky(c, '#8fc3e6', '#f4e9d2', (1600, 200), q.t, 3); lekki(c, q, 'day')
        for k in range(8 if md == 'brazil' else 5):
            with at(c, 300 + k * 160, 900 - (k % 2) * 40, 1): sack(c)
        if md == 'plant' and e0 > 0: plate(c, 960, 200, 'NOT ONLY FUEL', U_(q, 0), 80, '#f4d35e')
        if md == 'brazil':
            u = e1; x = lerp(1400, 2400, smooth(u / 2)) if u > 0 else 1400
            with at(c, x, 760, 1): ship(c, 1, 'UREA', '#3b6ea5')
            if u > 0: plate(c, 1500, 300, 'TO BRAZIL', u, 70, '#9be08a')
            if e0 > 0: plate(c, 500, 300, "DANGOTE'S UREA", U_(q, 0), 60, '#f4d35e')
    finish(c, .38)

@sc(pos=[(960, 400), (960, 400), (960, 700)], z=1.12, snd='register')
def score(c, q):
    md = q.kw.get('mode'); e0, e1 = q.e(0), q.e(1)
    sky(c, '#1d2a50', '#3a4a7a', None, q.t, 0); cam(c, .8); [C(c, -200 + k * 200, 300 + (k % 3) * 20, 60, '#ffffff', 0.1) for k in range(0)]
    ground(c, '#3a7a3a', 820); M.crowd(c, -200, 820, W + 400, 1, 26, .35, seed=3, jump=.5 if e0 > 0 else 0)
    R(c, 460, 120, 1000, 420, 20, '#17181c', 8); text(c, "NIGERIA'S TRADE", 960, 200, 50, (1, 1, 1))
    if md == 'wild':
        fl = int(q.tg * 15) % 2; text(c, '+++' if fl else '$$$', 960, 400, 140, rgb('#7dffb0'), font='Patrick Hand')
    if md == 'record':
        text(c, 'Q1 2026 SURPLUS', 960, 330, 60, (1, 1, 1))
        if e1 > 0: text(c, 'RECORD', 960, 470, 130, rgb('#f4d35e'), a=clamp(e1 / .3))
    if md == 'barrow':
        text(c, 'MARCH 2026 EXPORTS', 960, 300, 54, (1, 1, 1)); text(c, 'N8.8 TRILLION', 960, 450, 110, rgb('#7dffb0'), font='Patrick Hand') if e0 > 0 else None
        u = q.t; x = lerp(-300, 2200, u / 6)
        with at(c, x, 980, 1): PG(c, [(-150, -120), (150, -120), (110, 0), (-110, 0)], '#9aa3ad', 6); C(c, 140, 20, 34, '#1c1c22', 5); [R(c, -120 + j * 40, -170 - (j % 2) * 30, 80, 50, 4, '#7fbf7a', 3) for j in range(6)]
        if e1 > 0: plate(c, 1500, 640, 'BEST MONTH', U_(q, 1), 70, '#f4d35e')
    finish(c, .4)
