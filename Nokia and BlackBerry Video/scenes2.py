"""scenes2.py - sets for chapters 4 to 9."""
from scenes1 import *

# ================================================================================ chapter 4
@sc(pos=[(700, 600), (1240, 500), (960, 640)], z=1.12, snd='pop2')
def interview(c, q):
    room(c, '#b8c9a8', '#6f5a48', 850, '#aabc9a'); window(c, 130, 140, 360, 320); cam(c, .75); R(c, 1180, 110, 640, 430, 8, '#fbf7ee', 8)
    n = int(76 * clamp(q.e(1) / 1.3)) if q.e(1) > 0 else 0
    for i in range(n): x, y = 1226 + (i % 13) * 45, 160 + (i // 13) * 60; C(c, x, y, 13, ('#f2c9a0', '#8a5a3c', '#c68e63')[i % 3], 3); c.new_path(); c.arc(x, y + 34, 18, math.pi, 0); c.close_path(); fs(c, rgb(('#3b6ea5', '#c8463c', '#4b8b5a', '#e0a63a')[i % 4]), 3)
    cam(c, 1); R(c, 560, 780, 800, 50, 10, '#a5764a', 8); [R(c, x, 830, 30, 210, 2, '#8a5f3a', 6) for x in (620, 1270)]
    for x, l, t_ in ((430, dict(skin='#f2cda8', hair='#c9a36a', style='short', jacket='#3f5f7f', glasses=True), .5), (250, dict(skin='#e8bd90', hair='#1c1512', style='slick', jacket='#5a4a6a', glasses=True), .5)): man(c, q, x, 1030, 1.4, l, hands=HANDS['hold'], turn=t_, gaze=(.7, 0), held=lambda c, x, y: (R(c, x - 40, y - 50, 64, 84, 5, '#fffdf4', 5)))
    s = q.e(2); man(c, q, 1480, 1030, 1.4, 'man2', hands=((-30, -250), (30, -250)) if s > 0 else HANDS['rest'], turn=-.4, brow=-1 if s > 0 else -.3, smile=-.6, sweat=s if s > 0 else 0, gaze=(-.6, 0), squash=.05 + .012 * math.sin(q.tg * 40) if s > 0 else 0); plate(c, 850, 420, '76 INTERVIEWS', q.e(1) if s < 0 else -1, 84); plate(c, 850, 420, 'SCARED', s, 130, '#e0463a', (1, 1, 1), -.04); finish(c, .4)

def _tower(c, q, yo=0):
    cam(c, .8); [PG(c, [(x - 70, 1000), (x, 640 - x % 110), (x + 70, 1000)], '#4b7f66', 5) for x in range(-300, 2300, 140)]; cam(c, 1)
    R(c, 520, 70, 880, 1000, 8, '#dfe6ee', 10)
    for i in range(4): R(c, 560, 110 + i * 238, 800, 206, 4, ('#f4dcae', '#cfe0ea', '#cfe0ea', '#d8cfc2')[i], 7); [R(c, 600 + k * 190, 130 + i * 238, 90, 70, 3, '#9fd0e8', 5) for k in (0, 3)]
    for i in range(3): LN(c, 1290, 316 + i * 238, 1340, 340 + i * 238, lw=8)
@sc(pos=[(960, 330), (960, 620)], z=1.3, snd='pop2')
def floors(c, q):
    sky(c, '#8fb0cc', '#eef2ee', None, q.t, 4); _tower(c, q); rep = q.kw['mode'] == 'report'; LK = ('man2', 'lady', 'm', 'eng')
    if not rep:
        for i in range(4): e = q.e(0) if i == 0 else q.e(1) - .2 * i; man(c, q, 960, 312 + i * 238, .52, LK[i], hands=((-40, -240), (40, -240)) if e > 0 else HANDS['rest'], brow=-1 if e > 0 else 0, sweat=e if e > 0 else 0, gaze=(0, -.9) if i else (.8, 0), squash=.1 if e > 0 else 0)
        plate(c, 1620, 230, 'INVESTORS', q.e(0), 66, '#e0463a', (1, 1, 1)); plate(c, 1620, 370, 'RIVALS', q.e(0) - .5, 66, '#e0463a', (1, 1, 1)); plate(c, 1620, 640, 'AFRAID OF|THE TOP', q.e(1), 66, '#f0b23a')
        if q.e(0) > 0: [LN(c, 1480, 230 + k * 30, 1400 - 20 * math.sin(q.tg * 8), 220 + k * 24, lw=8, col='#e0463a') for k in range(2)]
    else:
        ev = [q.e(i) for i in range(1, 5)]; lv = sum(1 for e in ev if e > 0) - 1; T_ = ('FALLING BEHIND', 'CHALLENGES', 'IMPROVING', 'SUNSHINE!'); CO = ('#e0463a', '#f08a3a', '#f4d35e', '#58b06a'); k = S_(ev[lv] + .05, .4) if lv >= 0 else 1; y0 = 256 + (3 - max(0, lv - 1)) * 238; y1 = 256 + (3 - max(0, lv)) * 238; y = lerp(y0, y1, k) if lv > 0 else y1; x = 1080
        for i in range(4): act_ = 3 - lv == i; man(c, q, 760, 312 + i * 238, .52, LK[i], hands=HANDS['up'] if act_ and ev[lv] < .8 else HANDS['rest'], smile=.8 if lv >= 2 and act_ else -.2, brow=-.8 if act_ and lv < 2 else 0, turn=.4)
        with at(c, x, y, 1 + .25 * wobble(ev[lv] if lv >= 0 else 0, 1), .05 * math.sin(q.tg * 5)): R(c, -150, -62, 300, 124, 8, '#fffdf4', 6); R(c, -150, -62, 300, 30, 4, CO[max(0, lv)], 5); text(c, T_[max(0, lv)], 0, 32, 38 if len(T_[max(0, lv)]) > 12 else 52, INK)
        if lv == 3: u = ev[3]; C(c, 1600, 220, 90 * sp(u), '#ffd84d', 7); [LN(c, 1600 + math.cos(a + q.tg) * 115, 220 + math.sin(a + q.tg) * 115, 1600 + math.cos(a + q.tg) * 160, 220 + math.sin(a + q.tg) * 160, lw=12, col='#f0b23a') for a in np.arange(8) * TAU / 8]; face(c, 1600, 225, 55, smile=1, skin='#ffd84d')
        if lv <= 1: [cloud(c, 300 + i * 90, 880 - i * 30, .8, .9, '#7a808a') for i in range(3)]; fire(c, q.tg, 400, 1040, .9)
    finish(c, .36)

@sc(foc=dict(G=(960, 520, 1.5), M=(1440, 590, 1.6)))
def topdesk(c, q):
    room(c, '#8a5f4a', '#4a3328', 850, '#7d5442'); window(c, 690, 90, 540, 330); R(c, 130, 150, 300, 220, 6, '#e8c14a', 8); R(c, 150, 170, 260, 180, 2, '#6fa8c8', 4); cam(c, 1); man(c, q, 960, 1010, 1.75, 'man2', 'G', 'hold', smile=.8, gaze=(0, .6) if q.li(1) < 0 else (.7, 0)); man(c, q, 1460, 1030, 1.6, 'm', 'M', turn=-.5, brow=-1, smile=-.1, sweat=q.t, gaze=(-.7, .1))
    R(c, 500, 830, 920, 60, 8, '#a5703f', 8); R(c, 540, 890, 840, 400, 4, '#8a5a35', 8)
    with at(c, 800, 815, 1.2, -.06): R(c, -90, -90, 180, 110, 5, '#fffdf4', 6); R(c, -90, -90, 180, 26, 3, '#58b06a', 4); text(c, 'GOOD NEWS', 0, -18, 37, INK); FB(c, 50, 4, 40, 16, '#33261a')
    for i in range(5): u = (q.tg * .5 + i * .2) % 1; cloud(c, 890 + 30 * math.sin(i * 2 + q.tg), 800 - 330 * u, .3 + .5 * u, .55 * (1 - u), '#6a6a70')
    finish(c, .46)

def with_quote(c, q):
    c.save(); c.translate(1230, 520); c.scale(1.65, 1.65); quote_card(c, 0, 0, 640, q.kw['who'], q.kw['ql'], q.kw['date'], q.t - .25, '#e0463a'); c.restore()
@sc(pos=[(1180, 520)], z=1.12, snd='boom')
def quote(c, q):
    room(c, '#3f4f5f', '#2f2a2a', 860, '#394856'); cam(c, 1); man(c, q, 420, 1030, 1.9, dict(skin='#4a5260', hair='#2f3540', style='short', jacket='#39424f', shirt='#4a5260'), hands=HANDS['think'], turn=.4, gaze=(.6, .3)); glow(c, 420, 300, 500, rgb('#ffcf87'), .25); with_quote(c, q); finish(c, .55)

@sc(pos=[(960, 680), (760, 520), (1260, 520), (960, 360), (960, 560), (960, 600)], z=1.08, snd='thunk')
def house(c, q):
    cr = q.e(5); sky(c, '#8fc0dc', '#f4e8c8', (1650, 180), q.t, 3); cam(c, 1); c.new_path(); c.rectangle(-500, 880, W + 1000, 600); fs(c, rgb('#8fb06a'), 7); sway = (.012 * math.sin(q.tg * 2.2) * sum(1 for i in range(1, 5) if q.e(i) > 0)) + (wobble(cr, .05) if cr > 0 else 0)
    with at(c, 960, 890, 1, sway):
        u = q.e(1); (R(c, -520, -620 - 600 * (1 - ease_in(u / .25)) if u < .25 else -620, 380, 290, 4, '#e0709a', 8), text(c, 'TOUCH', -330, -440 if u > .25 else -900, 96, (1, 1, 1))) if u > 0 else None
        u = q.e(2); (R(c, 120, -640 - 600 * (1 - ease_in(u / .25)) if u < .25 else -640, 400, 310, 4, '#3b82c4', 8), text(c, 'MAPS', 320, -450 if u > .25 else -900, 100, (1, 1, 1))) if u > 0 else None
        u = q.e(3); (R(c, -260, -850 - 600 * (1 - ease_in(u / .25)) if u < .25 else -850, 440, 220, 4, '#4fae6a', 8), text(c, 'BROWSER', -40, -705 if u > .25 else -1000, 96, (1, 1, 1))) if u > 0 else None
        if q.e(1) > .2: [LN(c, x, -330, x2, -620, lw=16, col='#6b4526') for x, x2 in ((-500, -500), (-160, -160), (140, 140), (500, 500))]
        u = q.e(4); (R(c, 530, -420, 240 * sp(u), 420, 4, '#f0b23a', 8), text(c, 'SHOP', 650, -190, 80, INK)) if u > 0 else None
        R(c, -430, -330, 860, 330, 4, '#f3dcae', 9); PG(c, [(-480, -325), (0, -470), (480, -325)], '#b5452f', 9) if q.e(3) < 0 and q.e(1) < 0 else R(c, -480, -350, 960, 30, 2, '#b5452f', 8); R(c, -70, -200, 140, 200, 4, '#6b4526', 8); [R(c, x, -220, 130, 110, 4, '#9fd0e8', 7) for x in (-340, 210)]; text(c, 'SYMBIAN', 0, -245, 84, rgb('#26406e'))
        if cr > 0:
            for i, x in enumerate((-390, -180, 110, 330, 410)):
                y = -320; c.new_path(); c.move_to(x, y); L_ = int(8 * clamp(cr * 2 - i * .2))
                for k in range(L_): y += 36; c.line_to(x + (18 if k % 2 else -18), y)
                c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    man(c, q, 260, 1040, 1.3, 'man2', hands=HANDS['point'], turn=.5, mouth=.6 * abs(math.sin(q.tg * 11)) if q.e(1) > 0 and cr < 0 else 0, brow=.6); man(c, q, 1680, 1040, 1.3, 'eng', hands=HANDS['up'] if q.e(1) > 0 else HANDS['rest'], turn=-.4, brow=-1 if q.e(1) > 0 else 0, sweat=q.e(1) if q.e(1) > 0 else 0); finish(c, .34)

@sc(pos=[(600, 560), (1320, 560)], z=1.15, snd='boom')
def late(c, q):
    room(c, '#c9b9a0', '#6a5040', 850, '#bdac92'); cam(c, 1)
    for i, (x, kd) in enumerate(((580, 'a'), (1340, 'b'))):
        u = q.e(i); pu = q.t - .1 - i * (q.T * .45); R(c, x - 190, 820, 380, 260, 8, '#fbf7ee', 8)
        with at(c, x, 560, 3.0 * max(.01, sp(pu)), wobble(u, .12)): R(c, -48, -84, 96, 168, 14, '#26262c', 4); R(c, -40, -66, 80, 120, 5, '#8fb8d8', 3); [app(c, 0, .01) for _ in ()]; face(c, 0, -14, 30, brow=-1, smile=-.6, skin='#8fb8d8', blink=blinking(q.tg, i), sweat=0)
        stamp(c, x, 560, q.kw['stamps'][i], u / .24, size=88 if i == 0 else 140)
    with at(c, 960, 250, 1): wall_clock(c, 0, 0, 120, q.tg * 3)
    finish(c, .42)

@sc(pos=[(960, 560), (560, 560), (1360, 600)], z=1.1, snd='thunk')
def scale(c, q):
    sky(c, '#b9a5cf', '#f3dfd6', None, q.t, 3); cam(c, 1); c.new_path(); c.rectangle(-500, 900, W + 1000, 600); fs(c, rgb('#7f6a8f'), 7); ev = [q.e(i) for i in range(3)]; tilt = .03 * math.sin(q.tg * 1.3) + (.10 * S_(ev[1], .6) if ev[1] > 0 else 0) + (.08 * S_(ev[2], .6) if ev[2] > 0 else 0) if q.kw['l'].startswith('TELL') else .03 * math.sin(q.tg * 1.3) - (.12 * S_(ev[1], .6) if ev[1] > 0 else 0) + (.26 * S_(ev[2], .5) if ev[2] > 0 else 0)
    PG(c, [(920, 330), (1000, 330), (1040, 920), (880, 920)], '#c9a23a', 8); EL(c, 960, 920, 260, 46, '#c9a23a', 8); A = []
    for sd in (-1, 1): x, y = 960 + sd * 480 * math.cos(tilt), 320 + sd * 480 * math.sin(tilt); A.append((x, y))
    LN(c, *A[0], *A[1], lw=30); LN(c, *A[0], *A[1], lw=17, col='#e8c14a'); C(c, 960, 320, 34, '#e0463a', 8)
    for (x, y), s, col in zip(A, (q.kw['l'], q.kw['r']), ('#9fd0e8', '#f4d35e')):
        LN(c, x, y, x - 170, y + 270, lw=6); LN(c, x, y, x + 170, y + 270, lw=6); c.new_path(); c.arc(x, y + 270, 190, 0, math.pi); c.close_path(); fs(c, rgb('#e8c14a'), 8); plate(c, x, y + 215, s, 9, 60, col)
        if 'PHONES' in s: [c.save(), c.translate(x, y + 90), c.scale(.9, .9), mini('K')(c), c.restore()]
        if 'SURE' in s: [c.save(), c.translate(x, y + 130), i_cash(c), c.restore()]
        if 'FUTURE' in s: text(c, '?', x, y + 160, 170, INK)
    man(c, q, 960, 1060, 1.15, 'balsillie' if 'SURE' in q.kw['l'] else 'man2', hands=HANDS['shrug'], brow=-.8, gaze=(.8 * math.sin(q.tg * 1.6), -.6), sweat=ev[2] if ev[2] > 0 else 0); finish(c, .34)

@sc(pos=[(960, 560), (960, 560), (1100, 560)], z=1.12, snd='pop2')
def dinner(c, q):
    room(c, '#e0a878', '#7a4a34', 830, '#d49c6c'); window(c, 1380, 130, 360, 300, True); cam(c, 1); glow(c, 960, 260, 700, rgb('#ffe0a0'), .5); LN(c, 960, -100, 960, 170, lw=6); PG(c, [(860, 260), (1060, 260), (1000, 170), (920, 170)], '#c8463c', 6)
    j = q.e(2) > 0; man(c, q, 480, 1010, 1.6, 'g', hands=HANDS['hold'] if not j else HANDS['stop'], turn=.4, brow=0 if not j else 1, gaze=(.7, 0), mouth=.5 * abs(math.sin(q.tg * 10)) if 0 < q.e(0) < .8 or j else 0, smile=.4 if not j else -.5); man(c, q, 1440, 1010, 1.6, 'lady', hands=HANDS['hold'] if not j else HANDS['facepalm'], turn=-.4, brow=0 if not j else 1, gaze=(-.7, 0), mouth=.5 * abs(math.sin(q.tg * 10)) if 0 < q.e(1) < .8 else 0, smile=.4 if not j else -.5); man(c, q, 960, 960, 1.15, 'boy', hands=HANDS['hold'], gaze=(0, .6) if not j else (0, -.8), brow=-.5 if not j else -1, sweat=q.t if q.e(0) > 0 else 0, smile=.4 if not j else -.8)
    R(c, 260, 850, 1400, 70, 14, '#a5764a', 8); [(EL(c, x, 848, 100, 26, '#ffffff', 6), EL(c, x, 838, 60, 16, '#d8843a', 5), steam(c, q.tg, x, 820, .6)) for x in (560, 960, 1360)]
    for e, x in ((q.e(0) - .9, 900), (q.e(1) - .9, 1060)): plate(c, x, 480 if x < 960 else 560, 'FINE.', e if not j else -1, 70, '#ffffff')
    if j: document(c, 960, 360 + 60 * (1 - sp(q.e(2))), 420, 350, 'JUNE', ['Maths: 12%', 'English: 19%'], highlight=0, hk=clamp(q.e(2) - .4), rot=.04)
    finish(c, .42)

@sc(pos=[(960, 560)], z=1.04, snd='thunk')
def vote(c, q):
    cam(c, .8); vgrad(c, -500, -400, W + 1000, 2000, rgb('#1d1440'), rgb('#4a2a6a')); glow(c, 480, 640, 700, rgb('#ff6a4a'), .35); glow(c, 1440, 640, 700, rgb('#4aa0ff'), .35); cam(c, 1); R(c, 250, 70, 1420, 150, 24, '#f4d35e', 9); sz = 110 if len(q.kw['q']) < 26 else 88; text(c, q.kw['q'], 960, 180, sz, INK)
    for i, (x, s, col, l) in enumerate(((480, q.kw['a'], '#e0563a', 'A'), (1440, q.kw['b'], '#3b82d8', 'B'))):
        u = q.e(i); k = max(.01, sp(u + .5)); 
        with at(c, x, 620, k, wobble(u, .05)): R(c, -370, -290, 740, 560, 30, col, 10); C(c, 0, -290, 78, '#fffdf4', 9); text(c, l, 0, -250, 120, INK); L_ = s.split('|'); [text(c, t_, 0, 10 + (j - (len(L_) - 1) / 2) * 118, 92, (1, 1, 1)) for j, t_ in enumerate(L_)]
    text(c, 'VS', 960, 660, 120, rgb('#f4d35e')); crowd(c, 100, 1010, 1720, 1, 20, .5, 9, jump=.9); finish(c, .4)

# ================================================================================ chapter 5
@sc(pos=[(700, 560), (1250, 420), (1250, 540), (1250, 660)], z=1.1, snd='paper')
def order(c, q):
    room(c, '#c9505a', '#5a3038', 850, '#bb464f'); cam(c, 1); R(c, 330, 90, 620, 130, 14, '#fffdf4', 8); text(c, q.kw['who'], 640, 190, 110, rgb('#c9302c')); man(c, q, 620, 1020, 1.85, 'lady', hands=HANDS['point'], turn=.5, brow=.4, mouth=.5 * abs(math.sin(q.tg * 10)) if q.e(1) > 0 else 0); R(c, -300, 900, 1250, 400, 6, '#8a3a40', 8); u = q.e(0) + .2
    with at(c, 1330, 560, max(.01, sp(u)), .03): R(c, -320, -330, 640, 690, 6, '#fffdf4', 8); text(c, 'ORDER', 0, -230, 110, INK); LN(c, -280, -200, 280, -200, lw=6); [text(c, s, -270, -90 + i * 130, 66, INK if i < 2 else rgb('#c9302c'), align='l', a=clamp(q.e(1 + i) * 5)) if q.e(1 + i) > 0 else None for i, s in enumerate(q.kw['what'])]
    finish(c, .42)

@sc(pos=[(960, 560), (960, 600), (960, 640), (960, 640)], foc=dict(Y=(430, 620, 1.6), K=(1520, 620, 1.6)), z=1.15, snd='thunk')
def storm(c, q):
    room(c, '#5a6f8a', '#3f3a48', 850, '#52657f'); cam(c, .7); [cloud(c, 200 + i * 320 + 20 * math.sin(q.tg + i), 100, 1.6, .9, '#3c4656') for i in range(6)]; fl = (q.tg * .7) % 1 < .06; cam(c, 1); (PG(c, [(1180, 150), (1120, 300), (1170, 300), (1100, 470), (1250, 270), (1190, 270), (1250, 150)], '#ffe680', 6)) if fl else None
    u = q.e(2); press = abs(math.sin(u * 4.5)) if 0 < u < 3 else 0; R(c, 730, 250, 460, 760, 60, '#26262c', 10); R(c, 760, 310 + 18 * press, 400, 600, 14, '#dfe6f2' if q.e(3) < 0 else '#b9e6a8', 8); text(c, 'PRESS', 960, 640 + 18 * press, 120, INK); text(c, 'HARDER', 960, 750 + 18 * press, 96, INK) if u > .8 else None
    if u > -.3: xx, yy = 1090, 700 + 120 * (1 - press); c.new_path(); c.move_to(xx - 60, yy + 560); c.line_to(xx - 56, yy + 50); c.curve_to(xx - 54, yy - 30, xx + 54, yy - 30, xx + 56, yy + 50); c.line_to(xx + 90, yy + 560); c.close_path(); fs(c, rgb('#c68e63'), 9); EL(c, xx, yy + 26, 32, 26, '#e8c0a0', 5)
    if q.e(3) > 0: plate(c, 1330, 420, 'CLICK!', q.e(3), 110, rot=.1)
    plate(c, 960, 160, 'BLACKBERRY STORM', q.e(0), 92, '#5b3a78', (1, 1, 1)); berry(c, q, 430, 1030, 1.25, gaze=(.8, -.2), brow=.3); brick(c, q, 1520, 1030, 1.25, gaze=(-.8, -.2), lid=.3); finish(c, .46)

@sc(pos=[(960, 620), (800, 640), (800, 640), (1400, 480)], z=1.12, snd='thunk')
def returns(c, q):
    room(c, '#d98a8a', '#6a4a4a', 850, '#cb7c7c'); cam(c, 1); R(c, 1230, 240, 520, 620, 8, '#fbf7ee', 9); R(c, 1190, 170, 600, 110, 10, '#c9302c', 8); text(c, 'RETURNS', 1490, 254, 96, (1, 1, 1)); R(c, 1300, 420, 380, 440, 4, '#4a2f2f', 8); man(c, q, 1490, 860, 1.15, 'm', hands=HANDS['up'] if q.e(1) > 0 else HANDS['rest'], brow=-1 if q.e(1) > 0 else 0, sweat=q.e(1) if q.e(1) > 0 else 0); out = q.e(1) < 0
    n = 3 + int(max(0, q.e(1) if not out else 0) * 9); R(c, -300, 900, 1560, 60, 24, '#4a4f58', 8); [C(c, (i * 110 + (q.tg * 300 if not out else -q.tg * 300)) % 1500 - 250, 930, 20, '#9aa2ad', 5) for i in range(14)]
    for i in range(10): x = (i * 160 + (q.tg * 300 if not out else -q.tg * 300)) % 1600 - 320; [c.save(), c.translate(x, 820 - 6 * abs(math.sin(q.tg * 8 + i))), c.scale(1.05, 1.05), c.rotate(0 if out else .12 * math.sin(i)), R(c, -40, -72, 80, 144, 12, '#26262c', 5), R(c, -32, -58, 64, 108, 4, '#9fb8d0' if out else '#e0463a', 3), (None if out else (LN(c, -24, -44, 24, 40, lw=6), LN(c, 24, -44, -24, 40, lw=6))), c.restore()]
    if not out: [(lambda r_: [c.save(), c.translate(1100 + (i % 9) * 96 - 40, 1060 - (i // 9) * 80 + (1 - clamp(q.e(1) * 4 - i * .1)) * -500), c.rotate(i * 1.3), R(c, -26, -48, 52, 96, 9, '#26262c', 4), c.restore()])(0) for i in range(min(n, 27))]
    plate(c, 520, 220, '1,000,000 SOLD', q.e(0), 92, '#58b06a', (1, 1, 1)); plate(c, 520, 380, 'MOST REPLACED', q.e(2), 92, '#e0463a', (1, 1, 1), -.03); plate(c, 520, 560, 'VERIZON WANTS ' + q.kw['tag'], q.e(3), 76); finish(c, .4)

@sc(pos=[(560, 620), (1400, 560), (1400, 560)], z=1.15, snd='pop2')
def kitchen(c, q):
    sky(c, '#26355e', '#6a5a8a'); cam(c, 1); R(c, 120, 240, 1680, 760, 8, '#f3dcae', 10); PG(c, [(60, 245), (960, 20), (1860, 245)], '#8a3f2f', 10); FB(c, 150, 270, 690, 700, '#b9c9c0'); FB(c, 870, 270, 900, 700, '#e8a5b0'); R(c, 835, 240, 40, 760, 2, '#a5764a', 8); c.new_path(); c.rectangle(-500, 1000, W + 1000, 400); fs(c, rgb('#4b6f4a'), 7)
    R(c, 200, 720, 560, 260, 4, '#e9ecf2', 8); [R(c, 230 + i * 180, 780, 150, 160, 4, '#cfd6de', 6) for i in range(3)]; u = q.e(0) + .1
    if u > 0: [fire(c, q.tg + i, 260 + i * 110, 730, (.7 + .5 * (i % 3)) * min(1.3, .4 + u * .3)) for i in range(5)]; [cloud(c, 260 + i * 120, 420 - 40 * math.sin(q.tg + i), .9, .7, '#5a5a62') for i in range(5)]
    b = q.e(1) + .4; [(C(c, 930 + i * 120, 340 + 16 * math.sin(q.tg * 2 + i), 36, ('#e0463a', '#3b82c4', '#f4d35e', '#4fae6a')[i % 4], 5), LN(c, 930 + i * 120, 376, 930 + i * 120, 440, lw=3)) for i in range(7)] if b > 0 else None
    for i in range(5): man(c, q, 960 + i * 175, 975 - 46 * abs(math.sin(q.tg * 6 + i)) * (q.e(1) > 0), .95, ('girl', 'boy', 'g', 'ada', 'm')[i], hands=HANDS['up'], smile=1)
    berry(c, q, 1320, 985 - 30 * abs(math.sin(q.tg * 6)), .95, PH['up'], smile=1, squash=.06 * math.sin(q.tg * 12)); plate(c, 480, 200, 'THE FUTURE', q.e(0), 76, '#e0463a', (1, 1, 1)); plate(c, 1330, 200, 'SALES CHART', q.e(1), 76, '#58b06a', (1, 1, 1)); finish(c, .4)

@sc(pos=[(960, 600), (520, 600), (700, 600), (1300, 560), (1300, 560)], z=1.12, snd='thunk')
def pitch(c, q):
    sky(c, '#e8a05a', '#fbe8c4', (1600, 220), q.t, 3); cam(c, 1); c.new_path(); c.rectangle(-500, 860, W + 1000, 600); fs(c, rgb('#c9a56c'), 7); w = q.e(0); hits = int(clamp((q.tg - q.li(0) * 0 - q.L(0)) / 6) * 0)
    for r in range(8):
        for k in range(6):
            n = r * 6 + k; gone = w > 0 and ((n * 7) % 48) / 48 < w / 2.2; x, y = 560 + k * 130 - (r % 2) * 50, 800 - r * 74
            if not gone: R(c, x, y, 124, 68, 4, ('#c8563c', '#b84a34')[(r + k) % 2], 6)
            else: d = w / 2.2 * 1.4 - ((n * 7) % 48) / 48 * 1.4; (R(c, x + (k - 2.5) * 130 * d, y + 900 * d * d - 200 * d, 124, 68, 4, '#c8563c', 6) if d < 1.2 else None)
    man(c, q, 400, 1030, 1.5, dict(skin='#f2cda8', hair='#8a5a30', style='short', jacket=None, shirt='#3f8f9a'), hands=((-62, -92), (110 + 40 * math.sin(q.tg * 9), -260)) if w > -1 and w < 3 else HANDS['up'], turn=.5, smile=.6, held=lambda c, x, y: (LN(c, x, y, x + 20, y - 100, lw=12, col='#8a5f3a'), R(c, x - 30, y - 140, 100, 50, 6, '#8a93a0', 6)) if w < 3 else None)
    for i, (kd, e) in enumerate((('X', q.e(1)), ('D', q.e(2)))): pop(c, e, 780 + i * 220, 560, mini(kd), 1.7, .06 * math.sin(q.tg * 4 + i)); pop(c, e - .4, 870 + i * 220, 420, i_chat, .7)
    if q.e(3) > -.3: man(c, q, 1500, 1030, 1.55, 'balsillie', hands=HANDS['up'] if q.e(3) < 1.5 else HANDS['point'], turn=-.4, smile=.9, mouth=.5 * abs(math.sin(q.tg * 10))); 
    if q.e(4) > 0: [pop(c, q.e(4) - i * .06, 1190 + (i % 6) * 120, 190 + (i // 6) * 130, i_mast, .42) for i in range(12)]
    finish(c, .32)

@sc(flat=True, snd='down')
def server(c, q):
    br = [q.e(i) for i in range(4)]; dk = S_(br[1], .5) if br[1] > 0 else 0; vgrad(c, 0, 0, W, H, rgb('#121a2a'), rgb('#22304a')); p = P3((0, 1.9, -5 + q.t * .55), yaw=.06 * math.sin(q.t * .5), pitch=-.03, f=.9, fog='#16203a', fog_far=46); p.floor('#3a4868')
    for j in range(12):
        for sd in (-1, 1):
            z = j * 2.5; p.box(sd * 3.0, 0, z, 1.6, 3.6, 1.9, '#39465e', 2.4)
            for r in range(7):
                for k in range(3): off = br[1] > 0 and j * .12 < br[1]; on = ((q.tg * 6 + j * 3 + r * 5 + k) % 3) > 1; y = .4 + r * .45; zz = z - .6 + k * .55; p.quad([(sd * 2.19, y, zz), (sd * 2.19, y, zz + .3), (sd * 2.19, y + .16, zz + .3), (sd * 2.19, y + .16, zz)], '#5a2222' if off else ('#58e08a' if on else '#2f7f5a'), .8, bias=-.6)
    p.sprite(0, 0, 9, (lambda c: berry(c, q, 0, 0, 1, PH['fear'] if br[1] > 0 else PH['hips'], brow=-1 if br[1] > 0 else 0, smile=-.6 if br[1] > 0 else .3, mouth=.6 if 0 < br[1] < 1 else 0, led=0 if br[1] > 0 else 1, squash=wobble(br[1], .1))), 2.4); p.flush(c); screen(c); 
    if dk: FB(c, 0, 0, W, H, '#2a0508', .45 * dk); glow(c, 960, 60, 1100, (1, .15, .1), .35 * dk * (.6 + .4 * math.sin(q.tg * 9)))
    plate(c, 960, 190, 'CORE SWITCH: FAILED', br[1], 100, '#e0463a', (1, 1, 1)); plate(c, 960, 350, 'BACKUP: ALSO FAILED', br[2], 84, '#e0463a', (1, 1, 1)); plate(c, 960, 520, '3 DAYS. 5 CONTINENTS.', br[3], 100); finish(c, .5)

@sc(pos=[(960, 560), (960, 560)], z=1.15, snd='boom')
def globe(c, q):
    cam(c, .6); vgrad(c, -500, -400, W + 1000, 2000, rgb('#0c1228'), rgb('#26305a')); [C(c, (i * 397) % 2200 - 100, (i * 211) % 1100, 2.5, '#ffffff', .1) for i in range(90)]; cam(c, 1); C(c, 960, 570, 400, '#3b7fb8', 11); c.save(); c.new_path(); c.arc(960, 570, 394, 0, TAU); c.clip(); r = q.tg * 46
    for k in range(-1, 2):
        for x, y, w, h in ((100, 420, 170, 130), (160, 700, 110, 170), (460, 380, 130, 80), (500, 620, 150, 190), (720, 400, 250, 150), (840, 720, 120, 70)): X_ = 560 + (x + r) % 1000 + k * 1000; EL(c, X_, y, w, h, '#5aa86a', 7)
    off = q.e(1) > 0; [(glow(c, 600 + (i * 173 + r) % 1000 - 100, 260 + (i * 97) % 620, 60, rgb('#ffe680'), .8) if not off or i / 26 > q.e(1) / 1.2 else C(c, 600 + (i * 173 + r) % 1000 - 100, 260 + (i * 97) % 620, 8, '#3a2020', 3)) for i in range(26)]; c.restore()
    if off: FB(c, -300, -300, 2600, 1800, '#1a0508', .35)
    with at(c, 960, 590, 1, wobble(q.e(1), .06)): R(c, -120, -190, 240, 400, 10, '#8a5a35', 10); R(c, -92, -160, 184, 340, 4, '#6b4526', 6); C(c, 62, 30, 15, '#f0c04a', 5); (R(c, -240, -30, 480, 60, 6, '#e0463a', 8), text(c, 'JAMMED', 0, 20, 66, (1, 1, 1))) if off else text(c, 'ONE DOOR', 0, -60, 54, (1, 1, 1))
    for i in range(12): a = i * TAU / 12 + q.tg * .12; rr_ = 520 + (0 if off else 60 * math.sin(q.tg * 3 + i)); [c.save(), c.translate(960 + math.cos(a) * rr_ * 1.3, 570 + math.sin(a) * rr_ * .8), c.scale(.7, .7), i_mail(c), c.restore()]
    finish(c, .5)

@sc(pos=[(800, 620), (1240, 560), (800, 620)], z=1.12, snd='thunk')
def exitdoor(c, q):
    room(c, '#9aa8b8', '#4f4a52', 850, '#8d9bab'); cam(c, 1); R(c, 180, 280, 300, 570, 6, '#6b4526', 9); FB(c, 205, 305, 250, 540, '#cfe8f4'); text(c, 'EXIT', 330, 250, 80, rgb('#c9302c')); s = q.e(0); x1 = keys(s, [(0, 900), (2.6, 330, smooth)]) if s > 0 else 900; b = q.e(2); x2 = keys(b, [(0, 1120), (2.4, 330, smooth)]) if b > 0 else 1120
    box = lambda c, x, y: (R(c, x - 70, y - 60, 120, 80, 4, '#c9965a', 6), plant(c, x - 30, y - 60, .4))
    if s < 2.7: man(c, q, x1, 1000, 1.5, 'laz', hands=HANDS['hold'], walk=1 if s > 0 else 0, turn=-.5, smile=-.4, brow=-.6, held=box if s > 0 else None)
    if b < 2.5: man(c, q, x2, 1010, 1.5, 'balsillie', hands=HANDS['hold'] if b > 0 else HANDS['hips'], walk=1 if b > 0 else 0, turn=-.5 if b > 0 else .4, smile=-.4, brow=.6, held=box if b > 0 else None)
    man(c, q, 1500, 1010, 1.6, 'heins', hands=HANDS['stop'] if q.e(1) > 0 else HANDS['hips'], turn=-.3, brow=.3); plate(c, 1400, 160, 'OPEN BBM PLAN', q.t - .2, 84, '#fffdf4'); stamp(c, 1400, 330, 'CANCELLED', q.e(1) / .24, rot=-.08, size=96); finish(c, .42)
    lower_label(c, 'MIKE LAZARIDIS + JIM BALSILLIE' if q.e(1) < -.6 else 'THORSTEN HEINS', ease((q.t - .2) / .4) * (1 if b < 0 else 0))

@sc(pos=[(960, 560), (960, 440), (500, 620)], z=1.12, snd='boom')
def unsold(c, q):
    room(c, '#7f7a8a', '#4a4248', 870, '#736e7e'); cam(c, 1); n = 34
    for i in range(n):
        r_ = next(r for r in range(9) if sum(8 - k for k in range(r + 1)) > i) if i < 36 else 7; k = i - sum(8 - j for j in range(r_)); x = 560 + r_ * 70 + k * 142; y = 960 - r_ * 100; u = q.t * 2.6 - i * .08
        if u > 0: yy = y - 500 * (1 - ease(u)); R(c, x, yy, 134, 94, 4, ('#d9b07a', '#cfa46c')[i % 2], 6); text(c, 'Z10', x + 67, yy + 66, 58, INK)
    for a, b, w in ((600, 560, 150), (1480, 470, 130)): [LN(c, a, b - 300, a + math.cos(t_) * w, b - 300 + math.sin(t_) * w, lw=2, col='#ffffff', a=.7) for t_ in np.linspace(.1, 1.5, 6)] if q.e(1) > 0 else None
    plate(c, 1130, 160, q.kw['tag'], q.e(1), 150, '#e0463a', (1, 1, 1)); berry(c, q, 300, 1010, 1.1, brow=-1 if q.e(1) > 0 else 0, smile=-.6 if q.e(1) > 0 else .4, gaze=(.8, -.4), sweat=q.e(1) if q.e(1) > 0 else 0); e = q.e(2)
    if e > 0: [man(c, q, -100 + ((e * 330 - i * 190) if e * 330 - i * 190 < 2200 else 2400), 1060, 1.0, ('m', 'eng', 'g', 'lady', 'man2', 'boy')[i % 6], hands=HANDS['hold'], walk=1, turn=.5, brow=-.8, smile=-.5, held=lambda c, x, y: R(c, x - 60, y - 60, 110, 76, 4, '#c9965a', 6)) for i in range(7)]; plate(c, 1130, 330, '4,500 JOBS', e - .2, 100)
    finish(c, .44)

@sc(pos=[(700, 620), (700, 620), (1260, 560), (1260, 440)], z=1.1, snd='swoosh')
def train(c, q):
    sky(c, '#7aa6d0', '#f6dcc0', None, q.t, 3); cam(c, .75); [PG(c, [(-200 + i * 420 - 260, 760), (-200 + i * 420, 430), (-200 + i * 420 + 260, 760)], '#8fae8a', 5) for i in range(7)]; cam(c, 1); n = len(q.kw['_w']); go = q.e(n - 2) if n > 2 else q.e(1); off = 0 if go < 0 else 110 * go * go + 60 * go
    c.new_path(); c.rectangle(-500, 800, W + 1000, 60); fs(c, rgb('#5a5560'), 6); [R(c, -300 + i * 110, 820, 60, 22, 2, '#8a6a4a', 4) for i in range(22)]; tx = 620 + off
    R(c, tx, 400, 1500, 380, 40, '#4fae6a', 10); FB(c, tx + 8, 560, 1484, 40, '#e9f6ec'); text(c, 'WHATSAPP EXPRESS', tx + 640, 545, 86, (1, 1, 1))
    for i in range(6): R(c, tx + 60 + i * 230, 610, 180, 120, 12, '#cfe8f4', 7); C(c, tx + 110 + i * 230, 690, 28, ('#8a5a3c', '#f2c9a0', '#c68e63')[i % 3], 4); C(c, tx + 180 + i * 230, 696, 28, ('#f2c9a0', '#6a4028', '#8a5a3c')[i % 3], 4)
    [C(c, tx + 130 + i * 250, 790, 46, '#3a3f4a', 8) for i in range(6)]; c.new_path(); c.rectangle(-500, 870, W + 1000, 600); fs(c, rgb('#c9b48a'), 7); FB(c, -500, 880, W + 1000, 16, '#f4d35e')
    late_ = q.e(0); x = keys(late_, [(-.4, -200), (2.2, 560, smooth)]) if late_ > -.4 else -200; x = x if n > 2 else lerp(-100, 560, ease(q.t / 2)); berry(c, q, x, 1040, 1.15, PH['up'] if go < 0 else PH['shrug'] if go > 1.5 else PH['stop'], walk=1.3 if go < 1.2 else 0, brow=-1, smile=-.5, mouth=.7 if 0 < go < 1.2 else 0, sweat=q.t, gaze=(1, -.2), lean=.12 if go < 1 else 0)
    if n == 4 and 'tag' in q.kw and q.kw['_w'][1] == 'Twenty': plate(c, 480, 200, '20M DOWNLOADS', q.e(1), 80, '#5b3a78', (1, 1, 1)); plate(c, 1380, 190, 'SOLD: ' + q.kw['tag'], q.e(3), 130)
    else: plate(c, 1000, 190, q.kw.get('tag', ''), q.e(3), 130)
    finish(c, .32)

# ================================================================================ chapter 6
@sc(pos=[(960, 520), (960, 430), (960, 820), (1250, 560), (960, 520)], z=1.12, snd='whoosh')
def rig(c, q):
    cam(c, .6); vgrad(c, -600, -400, W + 1200, 2000, rgb('#0d1226'), rgb('#4a2030')); glow(c, 960, 480, 900, rgb('#ff7a3a'), .45 + .08 * math.sin(q.tg * 11)); cam(c, .85); [(c.new_path(), [(c.line_to if i else c.move_to)(-400 + i * 60, 830 + j * 70 + 22 * math.sin(i * .9 + q.tg * (1.5 + j * .3) + j)) for i in range(48)], c.line_to(2500, 1600), c.line_to(-400, 1600), c.close_path(), fs(c, rgb(('#16304a', '#122840', '#0e2035')[j]), 5)) for j in range(3)]
    cam(c, 1); [LN(c, x, 600, x + dx, 960, lw=30) or LN(c, x, 600, x + dx, 960, lw=18, col='#7a6a5a') for x, dx in ((620, -60), (1290, 60))]; LN(c, 600, 640, 1330, 900, lw=12, col='#5a4c40'); LN(c, 1310, 640, 590, 900, lw=12, col='#5a4c40'); R(c, 520, 560, 880, 60, 6, '#8a7460', 9); PG(c, [(640, 560), (720, 130), (780, 130), (860, 560)], '#5a4c40', 8); [LN(c, 655 + i * 12, 480 - i * 80, 845 - i * 12, 480 - i * 80, lw=8, col='#8a7460') for i in range(5)]
    f = q.e(0) + .2; [fire(c, q.tg + i * .7, 580 + i * 115, 566, (.9 + .5 * (i % 3)) * clamp(f)) for i in range(6)] if f > 0 else None; j = q.e(3); 
    if j < 0: x, y, r = 1290 + 12 * math.sin(q.tg * 5), 566, 0
    else: x, y, r = 1330 + 190 * min(j, 1.2), 566 - 420 * j + 620 * j * j, j * 2.2
    if y < 900: 
        with at(c, x, y, .85, r): man(c, q, 0, 0, 1, dict(skin='#f2c9a0', hair='#6b4a30', style='short', jacket=None, shirt='#e0762a', hat='hardhat'), hands=HANDS['up'] if f > 0 else HANDS['rest'], brow=-1, mouth=.8 if f > 0 else 0, smile=-.5, sweat=q.t)
    elif j < 2.6: [C(c, 1540 + math.cos(a) * 190 * (j - 1), 880 + math.sin(a) * 260 * (j - 1) + 300 * (j - 1) ** 2, 14, '#bfe6ff', 4) for a in np.linspace(-2.8, -.3, 9)]
    plate(c, 960, 130, '"A BURNING PLATFORM"', q.e(4), 100, '#fffdf4'); finish(c, .5)

@sc(pos=[(960, 600), (960, 600)], foc=dict(G=(560, 580, 1.55), M=(1330, 560, 1.55)), z=1.08, snd='pop2')
def stall(c, q):
    room(c, '#7fb0a8', '#6a4c3a', 850, '#73a49c'); cam(c, 1); R(c, 760, 110, 420, 100, 12, '#f4d35e', 8); text(c, 'PHONES', 970, 190, 90, INK); man(c, q, 1330, 960, 1.5, 'm', 'M', 'hips', turn=-.3, brow=-.5); man(c, q, 520, 1030, 1.6, 'g', 'G', turn=.4, smile=.6 if q.li(2) < 0 else -.4); R(c, 720, 830, 1200, 400, 8, '#a5764a', 9)
    for i in (0, 1, 2, 4, 5): x = 820 + i * 170; (lambda: [c.save(), c.translate(x, 752), c.scale(1.05, 1.05), mini('K')(c), c.restore()])(); (fire(c, q.tg + i, x, 700, .5), cloud(c, x, 560 - 40 * ((q.tg * .7 + i * .3) % 1), .4, .5, '#5a5a62')) if q.li(2) > 1.0 else None
    if q.e(0) > 0 and q.li(1) < 0: document(c, 960, 480 + 400 * (1 - sp(q.e(0))), 420, 420, 'THE MEMO', ['We are on', 'a burning', 'platform.'], rot=-.04); [pop(c, q.e(1) - i * .08, (250, 420, 590, 720, 1200, 1330, 1500, 1670)[i], 330, lambda c: (EL(c, 0, 0, 50, 32, '#ffffff', 6), C(c, 10 * math.sin(q.tg * 3), 0, 16, '#26262c', 2)), .9) for i in range(8)]
    finish(c, .42)

@sc(pos=[(800, 560), (1300, 620), (960, 600), (500, 600)], z=1.1, snd='swoosh')
def jump(c, q):
    cam(c, .6); vgrad(c, -600, -400, W + 1200, 2000, rgb('#2a2a4a'), rgb('#e07a4a')); cam(c, 1); [(c.new_path(), [(c.line_to if i else c.move_to)(-400 + i * 60, 900 + j * 60 + 18 * math.sin(i + q.tg * 1.6 + j)) for i in range(48)], c.line_to(2500, 1600), c.line_to(-400, 1600), c.close_path(), fs(c, rgb(('#1f4560', '#183a52')[j]), 5)) for j in range(2)]
    R(c, 120, 640, 560, 60, 6, '#8a7460', 9); [R(c, x, 700, 34, 400, 2, '#7a6a5a', 7) for x in (190, 570)]; text(c, 'SYMBIAN', 400, 780, 90, (1, 1, 1)); [fire(c, q.tg + i, 200 + i * 130, 646, 1.0 + .3 * (i % 2)) for i in range(3)]; R(c, 1230, 760, 560, 56, 20, '#3f8fd0', 9); text(c, 'WINDOWS PHONE', 1510, 870, 78, (1, 1, 1)); [R(c, 1440 + (i % 2) * 66, 600 + (i // 2) * 66, 60, 60, 2, '#9fd0f4', 5) for i in range(4)]
    j = q.e(0); d = clamp((j + .05) / 1.1) if j > -.05 else 0; x, y = lerp(600, 1330, d), lerp(640, 762, d) - 420 * math.sin(d * math.pi); brick(c, q, x, y, .95, PH['up'] if d < 1 else PH['shrug'] if q.e(2) > 0 else PH['hips'], lean=.5 * math.sin(d * math.pi), brow=-1, mouth=.8 if 0 < d < 1 else 0, squash=wobble(j - 1.1, .16), smile=-.3)
    plate(c, 1440, 260, 'READY IN: MONTHS', q.e(2), 84, '#fffdf4'); [cloud(c, 260 + i * 110, 420 - 60 * ((q.tg * .5 + i * .3) % 1), .9, .8, '#4a4a52') for i in range(4)] if q.e(3) > 0 else None; plate(c, 440, 260, 'STILL ON SALE', q.e(3), 84, '#e0463a', (1, 1, 1)); finish(c, .42)

@sc(pos=[(960, 560), (620, 620), (620, 620), (1300, 560)], z=1.1, snd='thunk')
def signpost(c, q):
    sky(c, '#e8935a', '#fbe6c0', (960, 560), q.t, 3); cam(c, 1); c.new_path(); c.rectangle(-500, 760, W + 1000, 900); fs(c, rgb('#a8834f'), 7); PG(c, [(900, 1200), (1040, 1200), (560, 770), (500, 770)], '#6b6f78', 6); PG(c, [(900, 1200), (1040, 1200), (1420, 770), (1360, 770)], '#6b6f78', 6); R(c, 945, 250, 34, 760, 4, '#6b4526', 8)
    PG(c, [(960, 290), (560, 290), (500, 350), (560, 410), (960, 410)], '#4fae6a', 8); text(c, 'ANDROID', 745, 384, 92, (1, 1, 1)); PG(c, [(960, 460), (1400, 460), (1460, 520), (1400, 580), (960, 580)], '#3f8fd0', 8); text(c, 'WINDOWS', 1185, 554, 88, (1, 1, 1)); brick(c, q, 960, 1060, 1.2, PH['think'], gaze=(-.8 if (q.tg * .5) % 2 < 1 else .8, -.7), brow=-.7)
    for e, x, s in ((q.e(1), 420, 'HTC: FADED'), (q.e(2), 420, 'LG: QUIT, 2021')): 
        if e > 0: i = 0 if 'HTC' in s else 1; y = 640 + i * 190; R(c, x - 190, y - 70 + 100 * (1 - sp(e)), 380, 170, 60, '#c9ced6', 8); text(c, s, x, y + 30 + 100 * (1 - sp(e)), 62, INK)
    plate(c, 1440, 760, 'A ROAD, NOT|A GUARANTEE', q.e(3), 76); finish(c, .34)

@sc(pos=[(700, 560), (1240, 480), (960, 640)], z=1.1, snd='register')
def deal(c, q):
    room(c, '#4f6f9f', '#3a3040', 850, '#476592'); cam(c, 1); man(c, q, 1480, 1010, 1.7, dict(skin='#f2cda8', hair=None or '#c9a98a', style='bald', jacket='#2f3a4f', tie='#3f8fd0'), hands=HANDS['stop'], turn=-.4, smile=.6); R(c, 560, 830, 800, 60, 10, '#8a5a35', 8); R(c, 600, 890, 720, 400, 4, '#744a2c', 8); brick(c, q, 480, 1010, 1.3, PH['point'] if q.e(0) > 0 else PH['rest'], gaze=(.7, .2), brow=-1, smile=-.5); u = q.e(0)
    with at(c, lerp(480, 960, S_(u, .9)) if u > 0 else 480, lerp(520, 790, S_(u, .9)) - 120 * math.sin(S_(u, .9) * math.pi) if u > 0 else 520, 1.5): i_crown(c)
    swing_tag(c, 960, 330, q.kw['tag'], q.e(1) + .22, 700, size=130, string=400); e = q.e(2)
    if e > 0: [man(c, q, -80 + ((e * 420 - i * 150)), 1075, .62, ('m', 'eng', 'g', 'lady', 'man2')[i % 5], hands=HANDS['hold'], walk=1, turn=.5) for i in range(12) if e * 420 - i * 150 > 0]; plate(c, 960, 130, '32,000 PEOPLE', e, 84, '#fffdf4')
    finish(c, .44)

@sc(pos=[(960, 600), (960, 420)], foc=dict(Y=(430, 640, 1.6), A=(1520, 560, 1.5)), z=1.12, snd='tear')
def shred(c, q):
    room(c, '#8a8fa0', '#4a4450', 850, '#7d8293'); cam(c, 1); R(c, 700, 520, 520, 420, 20, '#3a3f4a', 10); R(c, 670, 480, 580, 80, 16, '#565c6a', 9); u = q.t; C(c, 1160, 620, 14, '#ff3b30', 4); k = clamp(u / (q.T * .5)); h = 300 * (1 - k)
    if h > 5: R(c, 780, 510 - h, 360, h, 4, '#79b471', 7); text(c, '$7.2B', 960, 510 - h + min(170, h * .6), 130, (1, 1, 1)) if h > 130 else None; [c.new_path()]
    FB(c, 760, 496, 400, 20, '#17181d'); [R(c, 740 + i * 36, 930 + 20, 22, 30 + 110 * abs(math.sin(i * 2.1 + q.tg * 6)) * (k < 1) + 80 * k, 2, '#8cc283', 3) for i in range(13)]; plate(c, 960, 160, q.kw['tag'], q.e(0), 160, '#e0463a', (1, 1, 1)); plate(c, 960, 330, 'MORE THAN IT PAID', q.e(1), 76, '#fffdf4') if h < 120 else None; berry(c, q, 430, 1020, 1.2, gaze=(.8, -.2)); man(c, q, 1540, 1030, 1.6, 'ada', 'A', turn=-.4, lid=.3); finish(c, .42)

@sc(pos=[(960, 560), (960, 560), (960, 480), (1030, 400)], z=1.2, snd='thunk')
def lightsout(c, q):
    o = q.e(3); dk = S_(o, 1.2) if o > 0 else 0; cam(c, .8); vgrad(c, -500, -400, W + 1000, 2000, rgb('#2a2440'), rgb('#4a3f60')); cam(c, 1); ev = [('2016', 'LAST OWN PHONE'), ('2019', 'BBM CLOSES'), ('2022', 'SERVICES OFF')]
    for i, (a, b) in enumerate(ev): u = q.e(i); x = (340, 1600, 1600)[i]; y = (330, 230, 640)[i]; (calendar(c, x, y, 'JAN 4' if i == 2 else 'YEAR', a, 1.4 * max(.01, sp(u))), text(c, b, x, y + 205, 56, (1, 1, 1))) if u > 0 else None
    glow(c, 960, 560, 560, rgb('#b9a0ff'), .22 * (1 - dk)); berry(c, q, 960, 980, 2.0, PH['rest'], led=1 if o < 0 else 0, off=1 if o > .5 else 0, lid=.2 + .6 * dk, brow=-.8, smile=-.4, blink=o > 1.6, act=None) if False else berry(c, q, 960, 980, 2.0, PH['rest'], led=1 if o < 0 else 0, off=1 if o > .5 else 0, lid=.2 + .55 * dk, brow=-.8, smile=-.4, blink=o > 1.6)
    FB(c, -300, -300, 2600, 1800, '#05040a', .72 * dk); finish(c, .55)

@sc(pos=[(700, 560), (1240, 560), (500, 660)], z=1.1, snd='thunk')
def nametag(c, q):
    room(c, '#a8c48a', '#6a5540', 850, '#9bb87d'); cam(c, 1); R(c, 1010, 200, 620, 650, 8, '#dfe6ee', 9); R(c, 1010, 120, 620, 110, 8, '#26262c', 9); e = q.e(1); rent = q.e(0); text(c, 'HMD', 1320, 206, 100, (1, 1, 1)); [R(c, 1070, 300 + i * 180, 500, 14, 2, '#8a93a0', 5) for i in range(1, 4)]
    for j in range(3):
        for i in range(4):
            smart = j < 2; x, y = 1130 + i * 125, 400 + j * 180; [c.save(), c.translate(x, y), c.scale(.95, .95), mini('D' if smart else 'K')(c), c.restore()]
            if rent > 0 and not (smart and e > 0): R(c, x - 46, y + 22, 92, 34, 4, '#2c5aa0', 4); text(c, 'NOKIA', x, y + 49, 32, (1, 1, 1))
            elif smart and 0 < e < 1.5: R(c, x - 46 + 20 * e, y + 22 + 700 * e * e, 92, 34, 4, '#2c5aa0', 4)
    man(c, q, 480, 1020, 1.6, 'eng', hands=HANDS['up'] if rent < 1 else HANDS['rest'], turn=.4, held=None); plate(c, 480, 180, 'NAME FOR RENT', rent, 84, '#2c5aa0', (1, 1, 1)); plate(c, 480, 345, 'SMARTPHONES:|ENDED MARCH 2026', e, 66, '#e0463a', (1, 1, 1)) if q.e(2) < 0 else plate(c, 480, 345, 'BUTTON PHONES:|STILL GOING', q.e(2), 70, '#58b06a', (1, 1, 1)); finish(c, .38)

# ================================================================================ chapter 7
@sc(flat=True, snd='boom')
def towers(c, q):
    vgrad(c, 0, 0, W, H, rgb('#2f5f9f'), rgb('#f6cfa0')); p = P3((math.sin(q.t * .25) * 2, keys(q.t, [(0, 1.6), (q.T, 4.5)]), -20 + q.t * .8), pitch=keys(q.t, [(0, .30), (3, .17), (q.T, .10)]), f=.8, fog='#f2d8b8', fog_far=160); p.floor('#8a8f78', bias=900)
    for i in range(16): r_ = np.random.default_rng(i); p.box(-34 + i * 4.6, 0, 46 + r_.uniform(-6, 8), 4, r_.uniform(3, 8), 4, '#b9a894')
    for sd, col, nm, e in ((-1, '#3f9a5c', 'ANDROID', q.e(1)), (1, '#dfe3ea', 'APPLE', q.e(2))): h = 30 * (max(.15, sp(e + .4, 1.6, 6)) if e > -.4 else .15) if e > -50 else 4; p.box(sd * 8, 0, 12, 8, h, 8, col, 4, windows=(5, 14, '#ffe9a8' if sd < 0 else '#8fb0d8')); p.box(sd * 8, 2.5, 7.8, 7.6, 2.7, .3, col, 4, bias=1.5) if h > 8 else None; p.label(nm, (sd * 8 - (3.7 if sd < 0 else 2.9), 3.2, 7.6), (1, 0, 0), (0, 1, 0), 2.0, '#ffffff' if sd < 0 else '#26262c', bias=-4) if h > 8 else None
    t_ = q.e(3); (p.box(0, 0, 6, 1.6, 1.1, 1.6, '#c98a5a', 4), p.box(0, 1.1, 6, 2.0, .2, 2.0, '#b5452f', 3)) if t_ > 0 else None
    for i in range(7): p.sprite(-5 + i * 1.7, 0, 1.5 + (i % 3) * 1.2, (lambda c, i=i: actor(c, 0, 0, 1, LOOKS[('boy', 'girl', 'g', 'lady', 'ada', 'm', 'eng')[i]], HANDS['rest'], gaze=(0, -1), turn=.3 * (-1) ** i)), 1.75)
    p.flush(c); screen(c); plate(c, 960, 130, 'TWO LANDLORDS', q.e(0), 100); plate(c, 960, 960, 'YOUR NEW SYSTEM', t_, 72, '#fffdf4'); finish(c, .4)

@sc(pos=[(960, 600), (960, 600), (960, 460)], z=1.1, snd='thunk')
def clones(c, q):
    room(c, '#c9d0d8', '#5f6670', 840, '#bcc4cd'); cam(c, 1); n = 9
    for i in range(n): x = 200 + i * 190; me = i == 4; R(c, x - 70, 800, 140, 300, 4, '#fbf7ee', 7); pop(c, q.t * 2 - i * .12 + .2, x, 660, mini('D' if not me else 'D'), 1.45, 0)
    u = q.e(1); g = 960; [LN(c, 900 + i * 40, 480, 900 + i * 40, 440 - 12 * math.sin(q.tg * 6 + i), lw=8, col='#e0463a') for i in range(4)]; plate(c, 960, 390, 'YOU', q.e(0), 80, '#f4d35e'); x = keys(q.t, [(0, 200), (q.T * .6, 1500, smooth), (q.T, 1180, smooth)]); man(c, q, x, 1050, 1.35, 'lady', hands=HANDS['think'] if q.e(2) < 0 else HANDS['point'], turn=.4 * math.cos(q.t), walk=.8 if q.e(2) < 0 else 0, gaze=(0, -.5), brow=-.4); plate(c, 960, 170, 'SAME. SAME. SAME.', u if q.e(2) < 0 else -1, 90, '#fffdf4'); plate(c, 960, 170, 'HOW MUCH?', q.e(2), 140, '#e0463a', (1, 1, 1)); finish(c, .38)

@sc(pos=[(1160, 560), (560, 560), (960, 640)], z=1.12, snd='thunk')
def memory(c, q):
    sky(c, '#4a3f7a', '#e0907a', None, q.t, 2); cam(c, 1); c.new_path(); c.rectangle(-500, 840, W + 1000, 600); fs(c, rgb('#5a5068'), 7); ch = abs(math.sin(q.tg * 5)); R(c, 1100, 200, 700, 660, 20, '#39415a', 10); text(c, 'DATA CENTRE', 1450, 290, 88, (1, 1, 1)); [C(c, x, 420, 62, '#ffffff', 8) or C(c, x - 18, 428, 26, '#26262c', 2) for x in (1330, 1570)]; c.new_path(); c.move_to(1180, 600 - 40 * ch); c.line_to(1720, 600 - 40 * ch); c.line_to(1720, 700 + 60 * ch); c.line_to(1180, 700 + 60 * ch); c.close_path(); fs(c, rgb('#5a1620'), 9); [PG(c, [(1180 + i * 60, 600 - 40 * ch), (1240 + i * 60, 600 - 40 * ch), (1210 + i * 60, 650 - 40 * ch)], '#ffffff', 5) for i in range(9)]; [PG(c, [(1180 + i * 60, 700 + 60 * ch), (1240 + i * 60, 700 + 60 * ch), (1210 + i * 60, 650 + 60 * ch)], '#ffffff', 5) for i in range(9)]
    for i in range(7): u = (q.tg * .55 + i / 7) % 1; x = -100 + u * 1500; y = 700 - 190 * math.sin(u * math.pi) - 40; [c.save(), c.translate(x, y), c.rotate(u * 6), c.scale(.85, .85), i_chip(c), c.restore()] if x < 1390 else None
    e = q.e(1); slab(c, q, 330, 1030, .95, PH['shrug'], brow=-1, smile=-.5, lid=0, sweat=q.t); R(c, 520, 250, 440, 320, 10, '#fbf7ee', 8) if e > 0 else None
    if e > 0: P_ = [(560, 330), (650, 345), (740, 335), (820, 350), (905, 510)]; k = clamp(e * 1.6) * 4; [LN(c, *P_[i], lerp(P_[i][0], P_[i + 1][0], clamp(k - i)), lerp(P_[i][1], P_[i + 1][1], clamp(k - i)), lw=13, col='#e0463a') for i in range(4) if k > i]; plate(c, 740, 175, 'ABOUT -20%', e - .4, 84, '#e0463a', (1, 1, 1))
    if q.e(2) > 0: [pop(c, q.e(2) - i * .15, 560 + i * 170, 900, mini('D'), .9 * (1 - .4 * clamp(q.e(2) - 1 - i * .2)), .5 * clamp(q.e(2) - 1 - i * .2)) for i in range(3)]
    finish(c, .42)

@sc(pos=[(960, 600)] * 5 + [(960, 560)], z=1.05, snd='pop2')
def strings(c, q):
    sky(c, '#5a8fb0', '#f0d8c8', None, q.t, 2); cam(c, 1); c.new_path(); c.rectangle(-500, 900, W + 1000, 600); fs(c, rgb('#8a7a6a'), 7); mv = q.e(5); pull = 40 * math.sin(q.tg * 3) if mv > 0 else 10 * math.sin(q.tg * 1.4); man(c, q, 960 + pull, 1040, 1.65, 'girl', hands=((-62, -92), (64, -215)) if mv < 0 else ((-120, -230), (120, -230)), brow=-.6 if mv < 0 else -1, gaze=(.6 * math.sin(q.tg), -.3), smile=.2 if mv < 0 else -.4, lean=.06 * math.sin(q.tg * 3) if mv > 0 else 0, held=(lambda c, x, y: (c.save(), c.translate(x, y - 30), c.scale(.62, .62), mini('X')(c), c.restore())) if mv < 0 else None, sweat=mv if mv > 0 else 0)
    I = ('photo', 'watch', 'chat', 'card', 'family'); P_ = [(330, 330), (520, 720), (960, 200), (1400, 720), (1590, 330)]; hx, hy = 960 + pull + (64 * 1.65 if mv < 0 else 0), 1040 - 250 * 1.65 if mv < 0 else 640
    for i, (n, (x, y)) in enumerate(zip(I, P_)):
        u = q.e(i)
        if u > 0: k = sp(u); c.new_path(); c.move_to(hx, hy); c.curve_to(hx, (hy + y) / 2 + 60, x, (hy + y) / 2 + 60, lerp(hx, x, k), lerp(hy, y, k)); c.set_source_rgb(*rgb('#e0463a')); c.set_line_width(6); c.stroke(); pop(c, u, x, y + 10 * math.sin(q.tg * 2 + i), ICON[n], 1.35)
    if mv > 0: plate(c, 960, 950, 'MOVING HOUSE', mv, 100)
    finish(c, .34)

@sc(pos=[(520, 560), (1250, 560), (1250, 560)], foc=dict(Y=(1560, 700, 1.6)), z=1.12, snd='register')
def shelf(c, q):
    room(c, '#d8a8b8', '#6a4a54', 850, '#cc9bab'); cam(c, 1); R(c, 200, 560, 560, 30, 4, '#a5764a', 8); u = q.e(0); brick(c, q, 480, 565, .95, PH['hips'], smile=.8, squash=wobble(u, .08)); [pop(c, u - i * .12, 330 + i * 150, 190 - 18 * math.sin(q.tg * 2 + i), lambda c: (c.move_to(0, 40), c.curve_to(-90, -20, -40, -80, 0, -34), c.curve_to(40, -80, 90, -20, 0, 40), fs(c, rgb('#e0463a'), 6)), .8) for i in range(3)]; plate(c, 480, 690, 'LOVE: 1 SALE', q.e(0), 70, '#fffdf4')
    e = q.e(1); I = ('slab', 'slab', 'watch', 'photo', 'card'); R(c, 960, 780, 800, 60, 26, '#4a4f58', 8)
    for i in range(6): x = 990 + (i * 150 + q.tg * 140) % 780; [c.save(), c.translate(x, 690), c.scale(.85, .85), ICON[I[i % 5]](c), c.restore()] if e > -.2 else None
    plate(c, 1360, 480, 'ECOSYSTEM:|EVERY MONTH', e, 76, '#58b06a', (1, 1, 1)); t_ = q.e(2); (R(c, 1280, 180, 220, 90, 10, '#f4d35e', 8), text(c, 'TOLL', 1390, 252, 84, INK)) if t_ > 0 else None; berry(c, q, 1600, 1060, .95, gaze=(-.6, -.4)); [pop(c, t_ - i * .1, 1060 + i * 130, 560 - 170, i_coin, .5) for i in range(0)] ; finish(c, .38)

@sc(pos=[(700, 560), (1240, 480), (1240, 620)], z=1.1, snd='bell')
def margin(c, q):
    room(c, '#5f8f7a', '#4a3f38', 850, '#57856f'); cam(c, 1); berry(c, q, 460, 1010, 1.4, PH['stop'] if 0 < q.e(0) < 2.5 else PH['hips'], smile=.6, lid=.3, brow=.2, squash=wobble(q.e(0), .06)); plate(c, 460, 270, 'NO, THANK YOU', q.e(0), 84, '#fffdf4') if q.e(1) < 0 else None; u = q.e(1)
    if u > -.3:
        k = clamp((u + .3) / 1.0) * .78; R(c, 900, 380, 900, 360, 14, '#cfe0c4', 10); c.save(); c.new_path(); c.rectangle(905, 385, 890 * k, 350); c.clip(); FB(c, 900, 380, 900, 360, '#6fae68'); c.restore(); R(c, 930, 410, 840, 300, 10, '#6fae68', 0.1) if False else None; C(c, 1350, 560, 110, '#e4f2da', 8); text(c, '$1', 1350, 610, 140, rgb('#2f5f3a')); LN(c, 900 + 900 * k, 350, 900 + 900 * k, 770, lw=10, col='#e0463a'); plate(c, 1250, 260, 'KEEPS 78 CENTS', u, 100)
    if q.e(2) > 0: [pop(c, q.e(2) - i * .3, 1080 + i * 300, 890, f, 1.0) for i, f in enumerate((lambda c: (text(c, '{ }', 0, 40, 150, (1, 1, 1))), lambda c: (mini('D')(c), LN(c, -70, -70, 70, 70, lw=14, col='#e0463a')), lambda c: (R(c, -70, -40, 140, 100, 4, '#d9b07a', 6), LN(c, -80, -60, 80, 80, lw=14, col='#e0463a'))))]
    finish(c, .42)

# ================================================================================ chapter 8
@sc(pos=[(1300, 420), (1300, 640), (1300, 640)], foc=dict(K=(520, 680, 1.6), A=(860, 600, 1.5)), z=1.12, snd='ding')
def mast(c, q):
    cam(c, .6); vgrad(c, -600, -400, W + 1200, 2000, rgb('#141c3c'), rgb('#7a4a7a')); [C(c, (i * 397) % 2200 - 100, (i * 151) % 620, 3, '#ffffff', .1) for i in range(60)]; cam(c, .8); city_windows(c, -100, 620, 2200, 260, 3, a=.6); cam(c, 1); PG(c, [(700, 1200), (1000, 900), (1320, 800), (1700, 880), (2300, 1200)], '#2f4a4a', 8); c.new_path(); c.rectangle(-500, 960, W + 1000, 500); fs(c, rgb('#263c3c'), 7)
    with at(c, 1320, 540, 2.1): i_mast(c)
    u = q.e(1) if len(q.kw['_w']) > 1 else q.e(0); pop(c, u + .1, 1640, 800, i_server, 1.5); n = q.e(2) if len(q.kw['_w']) > 2 else q.e(0)
    if n > 0 or (len(q.kw['_w']) > 2 and q.e(2) > 0): plate(c, 1570, 985, 'NOKIA', n, 88, '#2c5aa0', (1, 1, 1))
    man(c, q, 860, 1050, 1.35, 'ada', 'A', turn=.3, hands=((-62, -92), (66, -265)) if q.li(0) >= 0 and who_talks(q) != 'A' else None, held=lambda c, x, y: (c.save(), c.translate(x, y - 10), c.scale(.5, .5), mini('X')(c), c.restore()) if who_talks(q) != 'A' else None); brick(c, q, 520, 1050, 1.05, gaze=(.8, -.7), brow=-.6, smile=.5, mouth=.6 if 0 < n < .8 else q.m('K')); k = (q.tg * .8) % 1; x, y = lerp(950, 1320, k), lerp(680, 300, k) - 130 * math.sin(k * math.pi); C(c, x, y, 12, '#ffe680', 4); glow(c, x, y, 70, rgb('#ffe680'), .8); finish(c, .5)

@sc(flat=True, snd='register')
def racks(c, q):
    vgrad(c, 0, 0, W, H, rgb('#1a1440'), rgb('#3a2f7a')); T = q.T; p = P3((math.sin(q.t * .3) * .8, keys(q.t, [(0, 1.7), (T, 4.2)]), -6 + q.t * 1.0), yaw=.1 * math.sin(q.t * .35), pitch=keys(q.t, [(0, 0), (T, -.2)]), f=.85, fog='#2a2260', fog_far=60); p.floor('#4a4488')
    for j in range(14):
        for sd in (-1, 1):
            for k in range(2): p.box(sd * (3.4 + k * 4.6), 0, j * 3, 1.7, 3.8, 2.3, '#5a5f8a', 2.2)
            for r in range(6): on = ((q.tg * 4 + j * 2 + r * 3) % 4) > 1.4; p.quad([(sd * 2.54, .5 + r * .5, j * 3 - .8), (sd * 2.54, .5 + r * .5, j * 3 + .8), (sd * 2.54, .68 + r * .5, j * 3 + .8), (sd * 2.54, .68 + r * .5, j * 3 - .8)], '#7fe0ff' if on else '#3f5fa0', .8, bias=-.6)
        p.box(0, 4.3, j * 3, 4.4, .2, .5, '#f0b23a', 2)
    for i in range(16): z = (i * 2.6 + q.tg * 9) % 42 - 2; p.sprite((-1) ** i * 1.2, 1.2 + (i % 3) * .5, z, (lambda c: (glow(c, 0, 0, 120, rgb('#ffe680'), .7), C(c, 0, 0, 26, '#fff4b0', 5))), 1.0)
    p.sprite(0, 0, 8 + q.t * .6, (lambda c: brick(c, q, 0, 0, 1, PH['up'] if q.e(0) > 0 else PH['hips'], walk=.7, smile=.8, gaze=(0, -.4))), 1.9); p.flush(c); screen(c); plate(c, 480, 200, 'NEW CUSTOMER: AI', q.e(0), 80, '#7fe0ff'); plate(c, 1380, 220, q.kw['tag'], q.e(1), 120); plate(c, 1380, 380, q.kw['sub'] + '   +10%', q.e(1) - .4, 64, '#fffdf4'); plate(c, 1380, 540, 'AI + CLOUD SALES: x2.2', q.e(2), 76, '#58b06a', (1, 1, 1)); finish(c, .48)

@sc(pos=[(960, 520), (960, 620), (1240, 560), (960, 560)], z=1.1, snd='register')
def invest(c, q):
    room(c, '#7f9fb8', '#50484a', 850, '#7392ab'); cam(c, 1); g = q.e(1) > 0; R(c, 1180, 160, 600, 420, 12, '#17202e', 9); f = q.e(3); X_ = [1220 + i * 52 for i in range(11)]; Y_ = [520, 505, 480, 440, 400, 330, 270, 230, 330, 400, 430]; k = clamp(q.t / (q.t - f + .9) if f < 0 else 1) * (7 if f < 0 else 7) + (3 * clamp(f * 1.2) if f > 0 else 0)
    [LN(c, X_[i], Y_[i], lerp(X_[i], X_[i + 1], clamp(k - i)), lerp(Y_[i], Y_[i + 1], clamp(k - i)), lw=12, col='#58e08a' if i < 7 else '#ff5a4a') for i in range(10) if k > i]; text(c, 'NOKIA SHARE PRICE (SHAPE ONLY)', 1480, 625, 40, INK); brick(c, q, 880, 1010, 1.15, PH['up'] if not g else PH['hips'], smile=.8 if not g else .1, brow=0 if not g else -.5, gaze=(.7, -.4), squash=wobble(q.e(0), .1)); u = q.e(0); yy = 330 - 600 * (1 - ease_in(u / .3)) if 0 < u < .3 else 330
    if u > 0: [c.save(), c.translate(300, yy + 80), c.scale(2.0, 2.0), i_cash(c), c.restore()]; plate(c, 420, 190, '$1 BILLION', u - .2, 110)
    plate(c, 400, 660, 'SOLD MORE THAN HALF', q.e(2), 64, '#e0463a', (1, 1, 1)); plate(c, 1480, 720, 'DOWN OVER 50% FROM HIGH', f, 60, '#e0463a', (1, 1, 1)); finish(c, .42)

@sc(pos=[(960, 560), (700, 600), (960, 600), (960, 420)], foc=dict(K=(960, 660, 1.6), A=(1640, 600, 1.5)), z=1.1, snd='register')
def royalty(c, q):
    sky(c, '#6fb0a0', '#f4ecc8', None, q.t, 3); cam(c, .85); [(R(c, -60 + i * 260, 380 + (i % 2) * 60, 220, 560, 4, ('#e2a15a', '#8a9fc4', '#c97a6a', '#7fb0a0')[i % 4], 7), [R(c, -30 + i * 260 + k * 90, 440 + (i % 2) * 60 + j * 120, 60, 70, 3, '#ffe9a8', 5) for k in range(2) for j in range(3)]) for i in range(8)]; cam(c, 1); c.new_path(); c.rectangle(-500, 860, W + 1000, 600); fs(c, rgb('#b9a078'), 7)
    ten = (('APPLE', q.e(1), 330), ('SAMSUNG', q.e(2), 620), ('OTHERS', q.e(2) - .9, 1280)); [(slab(c, q, x, 1010, .85, PH['point'], gaze=(.8, 0) if x < 960 else (-.8, 0), lid=.3, smile=-.1), plate(c, x, 640, s, e, 52, '#26262c', (1, 1, 1))) for s, e, x in ten if e > -.1]
    brick(c, q, 960, 1010, 1.3, PH['up'] if q.e(3) > 0 else PH['hips'], smile=.9, lid=.2); R(c, 900, 985, 120, 60, 8, '#5a3a28', 7)
    for s, e, x in ten:
        if e > 0: [pop(c, 1, lerp(x, 960, k), 760 + 220 * k - 260 * math.sin(k * math.pi), i_coin, .5) for k in [((q.tg * .9 + j * .33 + x) % 1) for j in range(3)]]
    plate(c, 960, 170, 'RENT: ABOUT $2 BILLION, 2024', q.e(3), 92); plate(c, 960, 170, 'PATENT RENT', q.e(0) if q.e(3) < 0 else -1, 92, '#fffdf4'); man(c, q, 1660, 1040, 1.5, 'ada', 'A', turn=-.4); finish(c, .34)

@sc(pos=[(700, 620), (960, 600), (1240, 600)], z=1.12, snd='bell')
def car(c, q):
    sky(c, '#e89a6a', '#fbe4bc', (1400, 320), q.t, 3); cam(c, .75); [PG(c, [(i * 300 - 500 - (q.tg * 60) % 300, 760), (i * 300 - 350 - (q.tg * 60) % 300, 560), (i * 300 - 200 - (q.tg * 60) % 300, 760)], '#a8764f', 5) for i in range(11)]; cam(c, 1); c.new_path(); c.rectangle(-500, 740, W + 1000, 700); fs(c, rgb('#5f636c'), 7); [FB(c, (i * 260 - q.tg * 900) % 2860 - 500, 930, 140, 14, '#f4e8c0') for i in range(11)]; b = 6 * math.sin(q.tg * 13); e = q.e(2)
    with at(c, 960, 830 + b * .5, 1.5): PG(c, [(-400, -40), (-330, -120), (-150, -150), (-60, -270), (170, -270), (280, -150), (390, -130), (410, -30)], '#d8453a', 9); PG(c, [(-110, -155), (-40, -245), (40, -245), (40, -155)], '#cfe8f4', 7); PG(c, [(62, -155), (62, -245), (155, -245), (240, -155)], '#cfe8f4', 7); R(c, -410, -60, 830, 60, 26, '#b5352c', 8); [(C(c, x, 0, 74, '#26262c', 9), C(c, x, 0, 38, '#c9ced6', 6), LN(c, x - 30 * math.cos(q.tg * 14), -30 * math.sin(q.tg * 14), x + 30 * math.cos(q.tg * 14), 30 * math.sin(q.tg * 14), lw=7)) for x in (-230, 240)]
    if q.e(0) > -.3 and e < 0: pop(c, q.e(0), 960, 250, lambda c: (R(c, -110, -70, 220, 140, 14, '#2fb0a8', 8), text(c, 'QNX', 0, 30, 92, (1, 1, 1))), 1.5)
    if e > 0: glow(c, 1010, 520, 330, rgb('#7fe0c0'), .8); R(c, 820, 480, 380, 150, 12, '#17202e', 8); [c.save(), c.translate(920, 555), c.scale(.82, .82), mini('Y')(c), c.restore()]; text(c, 'QNX', 1080, 590, 92, rgb('#7fe0c0')); plate(c, 960, 200, 'SAVED THE COMPANY', e, 100, '#58b06a', (1, 1, 1))
    elif q.e(1) > 0: plate(c, 960, 480, 'DID NOT SAVE THE PHONES', q.e(1), 72, '#e0463a', (1, 1, 1))
    finish(c, .34)

@sc(pos=[(960, 640), (960, 480), (960, 420)], z=1.12, snd='ding')
def cardash(c, q):
    cam(c, .6); vgrad(c, -500, -400, W + 1000, 1500, rgb('#2a3f6a'), rgb('#f0a070')); cam(c, .8); PG(c, [(-400, 900), (2300, 900), (1060, 420), (860, 420)], '#5f636c', 7); [(lambda k: PG(c, [(960 - 10 * k, 420 + 480 * k * k), (960 + 10 * k, 420 + 480 * k * k), (960 + 18 * k, 420 + 480 * k * k + 70 * k), (960 - 18 * k, 420 + 480 * k * k + 70 * k)], '#f4e8c0', 3))((i / 7 + q.tg * 1.3) % 1) for i in range(7)]
    for i in range(6): k = (i / 6 + q.tg * .35) % 1; sd = (-1) ** i; [c.save(), c.translate(960 + sd * (70 + 620 * k * k), 420 + 470 * k * k), c.scale(.1 + 1.1 * k * k, .1 + 1.1 * k * k), R(c, -80, -90, 160, 90, 20, ('#e0564a', '#3b82c4', '#f4f1ea')[i % 3], 7), R(c, -60, -78, 120, 36, 8, '#26355a', 5), [C(c, x, -24, 11, '#ff5a4a', 3) for x in (-58, 58)], c.restore()]
    cam(c, 1); c.new_path(); c.move_to(-300, 760); c.curve_to(400, 660, 1500, 660, 2220, 760); c.line_to(2220, 1500); c.line_to(-300, 1500); c.close_path(); fs(c, rgb('#2b2d36'), 10); fr = len(q.kw['_w']) == 3 and q.kw['_w'][0] == 'freeze' and 0 < q.e(0) < 2; R(c, 620, 740, 680, 300, 20, '#0f1722', 10)
    for i, x in enumerate((760, 1160)): C(c, x, 880, 100, '#17283a', 7); a = 2.4 + (2.6 * (.6 + .3 * math.sin(q.tg * (1 + i)))); LN(c, x, 880, x + 80 * math.cos(a), 880 + 80 * math.sin(a), lw=9, col='#ff5a4a')
    [c.save(), c.translate(960, 880), c.scale(.95, .95), mini('Y')(c), c.restore()]; on = (q.tg * 1.2) % 1 < .4; glow(c, 990, 822, 90, (1, .2, .15), .9) if on else None
    c.new_path(); c.arc(380, 1060, 250, 0, TAU); c.set_source_rgb(*INK); c.set_line_width(58); c.stroke(); c.new_path(); c.arc(380, 1060, 250, 0, TAU); c.set_source_rgb(*rgb('#4a4f5c')); c.set_line_width(40); c.stroke(); [EL(c, x, y, 52, 42, '#8a5a3c', 7) for x, y in ((190, 900), (570, 900))]
    if q.kw['_w'][0] == 'freeze': plate(c, 960, 180, 'NOT ALLOWED TO FREEZE', q.e(0) if q.e(2) < 0 else -1, 92, '#9fe0ff'); plate(c, 960, 180, q.kw['tag'] + ' VEHICLES', q.e(2), 104)
    else: plate(c, 960, 180, q.kw['tag'], q.e(2), 120)
    finish(c, .46)

@sc(pos=[(700, 520), (700, 640), (1300, 480), (1240, 600)], z=1.08, snd='register')
def ledger(c, q):
    room(c, '#a89cc4', '#54486a', 850, '#9c90ba'); cam(c, 1); R(c, 200, 130, 860, 760, 8, '#fffdf4', 9); text(c, 'BLACKBERRY, JUN-AUG 2026', 630, 220, 62, INK); LN(c, 240, 244, 1020, 244, lw=6); [text(c, s, 250, 350 + i * 120, 68, INK if i != 3 else rgb('#2f7f4a'), align='l', a=clamp(e * 5)) if e > 0 else None for i, (s, e) in enumerate((('Revenue: $163 million', q.e(0)), ('Growth: +26% in a year', q.e(0) - 1.3), ('Profitable quarters: 6 in a row', q.e(1)), ('Secure messages: governments', q.e(2))))]
    e = q.e(3); berry(c, q, 1487, 1010, 1.2 if e < 0 else .78, PH['hips'], smile=.6 if e < 0 else 0, brow=0 if e < 0 else -.6, gaze=(-.5, -.4)); pop(c, q.e(2), 1720, 560, i_shield, 1.4) if e < 0 else None
    if e > 0: R(c, 1180, 870 - 700 * sp(e, 1.6, 6), 150, 700 * sp(e, 1.6, 6), 4, '#c9a23a', 8); R(c, 1370 - 20, 870 - 143, 150, 143, 4, '#7a5fb0', 8) if False else None; text(c, 'OLD TOLL', 1255, 930, 48, INK); text(c, '$800M', 1255, 150, 76, INK); R(c, 1640, 870 - 143, 150, 143, 4, '#7a5fb0', 8); text(c, 'NOW', 1715, 930, 48, INK); text(c, '$163M', 1715, 700, 70, INK)
    finish(c, .38)

# ================================================================================ chapter 9
@sc(pos=[(960, 400), (560, 600), (560, 600), (960, 600), (1440, 600)], z=1.06, snd='thunk')
def verdict(c, q):
    cam(c, .8); vgrad(c, -500, -400, W + 1000, 2000, rgb('#3a2a3f'), rgb('#7a4a4a')); glow(c, 960, 200, 1000, rgb('#ffcf87'), .3); cam(c, 1); T_ = (('APPLE +|GOOGLE', '#e0709a', q.e(0), 'CHANGED THE GAME'), ('FEAR +|THE TOLL', '#f0b23a', q.e(1), 'INSIDE THE HOUSE'), ('LUCK +|TIMING', '#5a9fd0', q.e(4), 'NOBODY CONTROLS IT'))
    for i, (s, col, e, sub) in enumerate(T_):
        x = 360 + i * 600; k = sp(e + .1) if e > -.1 else 0
        if k > 0: PG(c, [(x - 250, 900), (x - 250, 900 - 560 * k), (x + 250, 900 - 560 * k), (x + 250, 900)], col, 10); [text(c, t_, x, 900 - 560 * k + 130 + j * 110, 100, INK if i == 1 else (1, 1, 1)) for j, t_ in enumerate(s.split('|'))] if k > .5 else None; text(c, sub, x, 870, 46, INK if i == 1 else (1, 1, 1)) if k > .5 else None
    (pop(c, q.e(2), 830, 690, lambda c: ([LN(c, -80 + i * 40, 60 - i * 36, -40 + i * 40, 60 - i * 36, lw=9) or LN(c, -40 + i * 40, 60 - i * 36, -40 + i * 40, 24 - i * 36, lw=9) for i in range(4)]), 1.0), pop(c, q.e(3), 1080, 690, i_truck if False else (lambda c: (R(c, -80, -50, 160, 90, 16, '#4fae6a', 7), [R(c, -60 + i * 44, -34, 34, 34, 4, '#cfe8f4', 4) for i in range(3)], [C(c, x, 44, 17, '#26262c', 5) for x in (-44, 44)])), 1.0)); c.new_path(); c.rectangle(-500, 900, W + 1000, 600); fs(c, rgb('#5a3a34'), 8)
    brick(c, q, 660, 1065, .8, gaze=(0, -.9), smile=-.1, brow=-.6); berry(c, q, 1260, 1065, .8, gaze=(0, -.9), smile=-.1, brow=-.6); finish(c, .44)

@sc(pos=[(960, 560), (520, 560), (1400, 560)], z=1.1, snd='bell')
def mirror(c, q):
    room(c, '#8aa8a0', '#5f4a3c', 850, '#7e9c94'); cam(c, 1); R(c, 620, 90, 680, 780, 340, '#c9a23a', 12); c.new_path(); rr(c, 660, 130, 600, 700, 300); c.save(); c.clip(); vgrad(c, 660, 130, 600, 700, rgb('#cfe4ea'), rgb('#9fc0cc')); man(c, q, 960, 1000, 1.9, dict(skin='#7a8a90', hair='#5a6a70', style='short', jacket='#6a7a82', shirt='#8a9aa0'), hands=HANDS['think'], gaze=(0, 0), brow=-.4); c.restore(); text(c, 'YOU', 960, 790, 110, INK) if q.e(0) > 0 else None
    plate(c, 355, 420, 'WHO IS AFRAID|TO TELL YOU|THE TRUTH?', q.e(1), 64, '#e0463a', (1, 1, 1), -.04); plate(c, 1585, 420, 'WHICH TOLL|ARE YOU|PROTECTING?', q.e(2), 70, '#f4d35e', rot=.04); finish(c, .42)

@sc(pos=[(960, 560), (800, 600), (1420, 420), (1260, 760)], foc=dict(K=(690, 640, 1.8), Y=(1010, 640, 1.8)), z=1.14, snd='thunk')
def closing(c, q):
    nt = q.kw.get('night'); cam(c, .6); vgrad(c, -600, -400, W + 1200, 2000, rgb('#10183a'), rgb('#5a3a6a')); [C(c, (i * 397) % 2200 - 100, (i * 151) % 480, 3, '#ffffff', .1) for i in range(60)]; C(c, 330, 170, 60, '#fff4d0', 5); cam(c, .75); PG(c, [(900, 900), (1300, 560), (1500, 500), (1750, 570), (2300, 900)], '#22304a', 6)
    with at(c, 1500, 380, .95): i_mast(c)
    city_windows(c, -200, 640, 2400, 160, 5, a=.7); cam(c, 1); c.new_path(); c.rectangle(-500, 800, W + 1000, 700); fs(c, rgb('#3a3f52'), 7); [FB(c, -300 + i * 200, 950, 110, 10, '#c9b98a', .7) for i in range(14)]
    e = q.e(3) if not nt else -99; cx = keys(e, [(-.6, -500), (3.6, 2500)]) if e > -.6 else -900
    if cx > -600:
        with at(c, cx, 985, 1.0): PG(c, [(-250, -30), (-200, -90), (-90, -110), (-30, -190), (110, -190), (180, -110), (250, -90), (260, -30)], '#4a6fa8', 8); PG(c, [(-64, -112), (-18, -172), (100, -172), (150, -112)], '#26355a', 6); C(c, 60, -122, 9, '#ff3b30', 3); glow(c, 60, -122, 110, (1, .2, .15), .95); R(c, -262, -46, 530, 46, 20, '#3f5f94', 7); [C(c, x, 0, 44, '#17181d', 7) for x in (-150, 160)]; glow(c, 330, -40, 240, rgb('#fff0b0'), .6)
    R(c, 380, 170, 880, 700, 10, '#7a4e30', 10); R(c, 380, 170, 880, 120, 8, '#f4d35e', 9); text(c, 'PHONE CLINIC', 820, 262, 92, INK); R(c, 440, 340, 760, 470, 6, '#ffdf9a', 9); glow(c, 820, 560, 560, rgb('#ffdf9a'), .4)
    sh = q.e(0) if not nt else 99; w = q.e(1) if not nt else 99; brick(c, q, 690, 806, .92, PH['rest'], lid=.0 if not nt else .5, smile=.4, gaze=(.6, -.3) if not nt else (.4, 0), legs=True) if w > -.2 else None; berry(c, q, 1010, 806, .92, PH['rest'], led=1, lid=.2 if not nt else .5, smile=.3, gaze=(.5, -.3) if not nt else (-.4, 0)) if w > -.2 else None
    R(c, 420, 800, 800, 40, 4, '#a5764a', 8); h = 0 if sh < 0 else 120 * clamp(sh / 1.4) if sh < 50 else 120; R(c, 430, 330, 780, 12 + h, 4, '#9aa2ad', 7); [LN(c, 440, 350 + k * 22, 1200, 350 + k * 22, lw=3, a=.5) for k in range(int(h / 22))]
    if not nt and q.e(2) < .5: man(c, q, 300, 1040, 1.45, 'ada', hands=HANDS['up'] if 0 < sh < 1.4 else HANDS['rest'], turn=.4, smile=.5, walk=0)
    finish(c, .5)
