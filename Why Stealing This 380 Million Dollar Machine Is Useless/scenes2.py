"""scenes2.py - sets for chapters 3 (vote) to 7 and the ending."""
from scenes1 import *
from scenes1 import _motif

@sc(pos=[(960, 560)], z=1.04, snd='thunk')
def vote(c, q):
    cam(c, .8); vgrad(c, -500, -400, W + 1000, 2000, rgb('#12304a'), rgb('#2f5a70')); glow(c, 480, 640, 700, rgb('#ffb04a'), .35); glow(c, 1440, 640, 700, rgb('#c48cff'), .35); cam(c, 1); sz = 92; w = text_width(c, q.kw['q'], sz) + 130; R(c, 960 - w / 2, 70, w, 150, 24, '#f4d35e', 9); text(c, q.kw['q'], 960, 176, sz, INK)
    for i, (x, s, col, l) in enumerate(((480, q.kw['a'], '#d8742a', 'A'), (1440, q.kw['b'], '#7a4fc0', 'B'))):
        u = q.e(i); k = max(.01, sp(u + .5))
        with at(c, x, 620, k, wobble(u, .05)): R(c, -370, -290, 740, 560, 30, col, 10); C(c, 0, -290, 78, '#fffdf4', 9); text(c, l, 0, -250, 120, INK); L_ = s.split('|'); [text(c, t_, 0, 10 + (j - (len(L_) - 1) / 2) * 118, 92, (1, 1, 1)) for j, t_ in enumerate(L_)]
    text(c, 'VS', 960, 660, 120, rgb('#f4d35e')); crowd(c, 100, 1010, 1720, 1, 20, .5, 9, jump=.9); finish(c, .4)

# ================================================================================ chapter 4
@sc(pos=[(560, 560), (1330, 400), (1330, 490), (1330, 580), (1330, 700)], z=1.12, snd='pop2')
def kitchen(c, q):
    room(c, '#ffd68a', '#c8764a', 800, '#f7c976'); window(c, 120, 130, 280, 260, False, 2); cam(c, 1); bn = q.kw.get('burnt'); R(c, 420, 690, 620, 400, 10, '#e9ece8', 8); R(c, 470, 800, 520, 230, 10, '#3a3f4a', 7); [C(c, 500 + k * 110, 740, 20, '#4a4f58', 5) for k in range(5)]
    fire(c, q.tg, 730, 700, .6 if not bn or q.e(1) < 0 else 1.25); bad = bn and q.e(1) > 0; R(c, 590, 520, 280, 160, 30, '#2f3640', 9); LN(c, 560, 560, 600, 560, lw=18); LN(c, 860, 560, 900, 560, lw=18); EL(c, 730, 526, 134, 30, '#17120f' if bad else '#e8622c', 7)
    if not bad: [EL(c, 640 + k * 22, 520 + 8 * math.sin(k * 2 + q.tg), 10, 5, '#ffcf8a', 2) for k in range(9)]; steam(c, q.tg, 730, 500, 1.6)
    else: [cloud(c, 730 + 70 * math.sin(q.tg + j), 430 - j * 90 - (q.tg * 60) % 90, .9 + .35 * j, .85, '#3a3638') for j in range(4)]
    lad = math.sin(q.tg * 3) * 30
    if bn: thief(c, q, 310, 1050, 1.5, 'pip', '_', hands=((-62, -92), (240, -330 + lad * .3)) if not bad else HANDS['facepalm'], turn=.5, brow=-.9 if bad else 0, gaze=(.9, -.2), smile=-.6 if bad else .3); man(c, q, 1180, 1050, 1.5, 'gran', hands=HANDS['hips'] if bad else ((-120 + lad, -260), (120 - lad, -260)), turn=-.5, brow=.6 if bad else 0, gaze=(-.9, 0), smile=-.3 if bad else .6); glow(c, 1180, 680, 260, rgb('#ffe9a0'), .6) if q.e(0) > 0 and not bad else None; plate(c, 1340, 330, 'HER HANDS KNOW', q.e(0), 84) if not bad else plate(c, 1500, 330, 'CHARCOAL', q.e(1), 120, '#3a3638', (1, 1, 1))
    else:
        man(c, q, 330, 1050, 1.5, 'gran', hands=((-62, -92), (235 + lad, -340)), turn=.5, gaze=(.8, -.1), smile=.8); LN(c, 682 + lad * 1.5, 540, 682 + lad * 1.5 + 30, 380, lw=14, col='#a5653a')
        with at(c, 1400, 540, max(.01, sp(q.t - .3)), .03):
            R(c, -320, -390, 640, 800, 10, '#fffaf0', 8); text(c, 'JOLLOF RICE', 0, -290, 92, rgb('#b5281f')); LN(c, -260, -262, 260, -262, lw=5); n = len(q.kw['_w'])
            for i, (s, ic) in enumerate((('Rice', 'rice'), ('Tomatoes', 'tomato'), ('Pepper', 'pepper'))):
                if q.e(i + 1) > 0: pop(c, q.e(i + 1), -220, -165 + i * 130, ICON[ic], .85); text(c, s, -140, -140 + i * 130, 92, INK, align='l')
            u = q.e(4)
            if u > 0: R(c, -290, 220, 580 * min(1, ease(u / .4)) + 2, 130, 8, '#f4e04d', 6); text(c, 'Cook until...', 0, 308, 96, rgb('#b5281f')) if u > .25 else None
    finish(c, .32)

@sc(pos=[(700, 520), (1200, 560), (1500, 560)], z=1.15, snd='pop2')
def splash(c, q):
    _ch = scenes_ch(c, q); cam(c, 1); s, d, y = (q.e(i) for i in range(3)); clean = y > 0; star(c, 420, 460, 70 + 10 * math.sin(q.tg * 20), 30, 12); fs(c, rgb('#fffbe8'), 6); glow(c, 420, 460, 330, rgb('#c48cff'), .7)
    with at(c, 1180, 560, 1): c.new_path(); c.move_to(60, -360); c.curve_to(-120, -160, -120, 160, 60, 360); c.line_to(130, 360); c.curve_to(-30, 160, -30, -160, 130, -360); c.close_path(); fs(c, rgb('#d8e6f0' if clean or d < 0 else '#a9b0b4'), 9); face(c, 10, 0, 62, skin='#d8e6f0', brow=-.9 if d > 0 and not clean else .1, smile=-.7 if d > 0 and not clean else .7, gaze=(-.8, 0))
    if s > 0:
        for i in range(26):
            a = -.65 + i * .052; v = clamp((s - (i % 7) * .07) / .35); x = lerp(430, 1070 + 60 * abs(a), v); yy = 460 + (x - 430) * a * .7 + 60; gone = clean and y > .12 * (i % 8)
            if not gone: C(c, x, yy, 12 + (i % 4) * 5, '#6d7884', 4)
    plate(c, 700, 900, 'A FEW NANOMETRES OF DIRT', d, 78, '#ffb08a') if d > 0 and not clean else None
    if clean: man(c, q, 1500, 1030, 1.55, 'eng3', hands=((-240 + 30 * math.sin(q.tg * 9), -260 + 60 * math.sin(q.tg * 5)), (62, -92)), turn=-.6, gaze=(-.9, 0), brow=.2); R(c, 1112 + 30 * math.sin(q.tg * 9), 590 + 90 * math.sin(q.tg * 5), 90, 60, 10, '#ffd84d', 6); plate(c, 640, 900, 'CLEANING IT: YEARS', y, 90, '#8fd8c8')
    finish(c, .4)
def scenes_ch(c, q): cam(c, .7); vgrad(c, -700, -500, W + 1400, 2200, rgb('#1c2c4a'), rgb('#3a5a78')); [LN(c, i * 170 - 300, -400, i * 170 - 300, 1400, lw=3, a=.18) for i in range(15)]

# ================================================================================ chapter 5
@sc(pos=[(480, 420), (960, 520), (760, 620), (960, 660)], z=1.1, snd='pop2')
def shed(c, q):
    bb = q.kw.get('baby'); pm = q.kw.get('pumps'); cam(c, .6); vgrad(c, -700, -500, W + 1400, 1500, rgb('#5a6f86'), rgb('#a9b8bc')); [cloud(c, (i * 420 + q.t * 20) % 2500 - 250, 90 + (i * 61) % 120, 1.7, .9, '#8794a0') for i in range(6)]
    cam(c, .85); R(c, -150, 180, 620, 640, 4, '#b98a6a', 8); [R(c, -90 + i * 140, 300 + j * 170, 80, 100, 3, '#dfe9ec', 5) for i in range(4) for j in range(3)]; cam(c, 1); (plate(c, 250, 225, 'PHILIPS', q.e(0) if not bb else 9, 78, '#fffdf4', rgb('#2c5aa0')) if not bb or pm else plate(c, 250, 225, 'PHILIPS', 9, 78, '#fffdf4', rgb('#2c5aa0')))
    c.new_path(); c.rectangle(-600, 850, W + 1200, 900); fs(c, rgb('#7d8a6a'), 7); R(c, 520, 380, 880, 480, 4, '#a5764a', 9); [LN(c, 520 + i * 63, 384, 520 + i * 63, 856, lw=3, a=.3) for i in range(1, 14)]; R(c, 600, 480, 720, 380, 4, '#4a3a34', 7); PG(c, [(450, 400), (960, 190), (1470, 400)], '#6d5348', 9); PG(c, [(860, 290), (960, 250), (1010, 300), (900, 330)], '#2a2220', 5)
    glow(c, 960, 620, 360, rgb('#ffd27a'), .5); rain(c, q.tg, 110)
    for k in range(3): p = (q.tg * 1.4 + k / 3) % 1; EL(c, 930, 420 + p * 400, 8, 15, '#bfe0f4', 3)
    if bb:
        baby(c, q, 1090, 850, .98, smile=-.2 if pm else .3); bucket(c, 930, 862, .78); sweat_drops(c, 1090, 700, 90, .3) if len(q.kw['_w']) > 3 and q.e(3) > 0 else None
        if not pm and len(q.kw['_w']) > 2:
            u = q.e(0)
            for i in range(16): v = u - i * .04; (man(c, q, 60 + i * 118 + 10 * (i % 2), 1085 - 34 * (i % 2) + 300 * (1 - min(1, max(.01, sp(v)))), .72, ('eng', 'eng2', 'eng3', 'brink')[i % 4], hands=HANDS[('rest', 'hips', 'think')[i % 3]], smile=-.2) if v > 0 else None)
            plate(c, 960, 130, '47 PEOPLE', u, 84) if 0 < u and q.e(1) < 0 else None; plate(c, 960, 130, 'RUNS ON OIL', q.e(1), 84, '#c8a06a') if q.e(1) > 0 else None
        if pm:
            man(c, q, 1600, 1050, 1.45, 'brink', hands=HANDS['facepalm'] if q.e(0) > 0 else HANDS['hips'], turn=-.5, gaze=(-.8, 0), smile=-.5); lower_label(c, 'MARTIN VAN DEN BRINK', ease(q.t / .4) * (1 - smooth((q.t - 3.6) / .4)))
            if 0 < q.e(0) and q.e(1) < 0: [(c.new_path(), c.move_to(1180 + j * 40, 700 - j * 26), c.curve_to(1240 + j * 40, 660, 1260 + j * 30, 740, 1330 + j * 40, 690 - j * 20), c.set_source_rgba(*rgb('#7a8a3a'), .8), c.set_line_width(13), c.stroke()) for j in range(3)]
            u = q.e(1)
            if u > 0:
                with at(c, 260 + 6 * math.sin(q.tg * 50), 900, max(.01, sp(u))): R(c, -230, -250, 460, 250, 6, '#c8563c', 9); [LN(c, -200 + i * 45, -240, -200 + i * 45, -10, lw=5, a=.4) for i in range(10)]; text(c, 'PUMPS', 0, -95, 96, (1, 1, 1))
                [plate(c, 130 + i * 250, 560 - 30 * (i % 2), 'BRRR', u - .2 - i * .12, 62, '#fffdf4', rot=.1 * math.sin(q.tg * 20 + i)) for i in range(2)]
    else: bucket(c, 930, 862, 1.1, '#7fb8d8') if q.e(1) > 0 else None; man(c, q, 1200, 1030, 1.4, 'eng', turn=-.4, hands=HANDS['up'] if q.e(1) > 0 else HANDS['hips'], gaze=(-.7, -.8), brow=-.6)
    cam(c, 1); _lb(c, q, 3.4); finish(c, .42)

@sc(flat=True, snd='thunk')
def lot(c, q):
    vgrad(c, 0, 0, W, H, rgb('#f2b27a'), rgb('#f9dca8')); u = q.e(0); p = P3((-2 + q.t * .9, lerp(2.4, 7.5, smooth(q.t / 4)), -9.5 + q.t * .3), yaw=.1 - .03 * q.t, pitch=-.12 - .04 * q.t, f=.95, fog='#f7d0a0', fog_far=90); p.floor('#b5a08a')
    for i in range(17):
        r, k = divmod(i, 6); x, z = (k - 2.5) * 3.2 + (r % 2) * 1.2, 2 + r * 4.2
        def b(c, i=i): baby(c, q, 0, 0, 1, smile=-.6, brow=-.9, gaze=(math.sin(q.tg + i), -.3), blink=blinking(q.tg, i)); (R(c, 60, -320, 130, 70, 6, '#f4d35e', 6), text(c, str(i + 1), 125, -266, 60, INK)) if u > i * .05 else None
        p.sprite(x, 0, z, b, 2.2)
    p.flush(c); plate(c, 960, 160, '17 MACHINES, 0 BUYERS' if q.e(1) > 0 else '17 MACHINES', u, 110); finish(c, .3)

@sc(pos=[(960, 640), (960, 640), (960, 420), (960, 520)], z=1.1, snd='down')
def rope(c, q):
    sky(c, '#3a5a78', '#c8b8a0', None, q.t, 3); cam(c, 1); g, th, bd, ls = (q.e(i) for i in range(4)); up = S_(bd - .3, 1.2) if bd > 0 else 0; yb = 1010 + 90 * S_(g, 1.2) - 240 * up + 12 * math.sin(q.tg * 2)
    R(c, -600, 330, 1150, 900, 8, '#8d7058', 9); R(c, -600, 300, 1190, 50, 8, '#b5926f', 8)
    for i, lk in enumerate(('suit', 'suit3', 'suit2')): man(c, q, 60 + i * 120, 312, .72, lk, hands=HANDS['stop' if bd < 0 else 'shrug'], turn=.5, brow=.6 if bd < 0 else -.2, gaze=(.8, .6), smile=-.4)
    baby(c, q, 1220, yb, 1.35, drip=False, brow=-1, smile=-.7 if bd < .5 else .5, mouth=.6 if bd < 0 else .2, gaze=(-.7, -.6)); hx, hy = 520, 312
    if bd > -.4: c.new_path(); c.move_to(hx + 60, hy - 110); c.curve_to(760, 330, 900, yb - 330, 1120, yb - 250); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*rgb('#e8c88a')); c.set_line_width(11); c.stroke()
    man(c, q, hx, hy, .95, 'bodt', hands=((30, -140), (70, -130)) if bd > -.4 else HANDS['think'], turn=.5, lean=-.16 * up, gaze=(.8, .5)); lower_label(c, 'HENK BODT, PHILIPS BOARD', ease(bd / .4) * (1 - smooth((bd - 3) / .4)) if bd > 0 else 0); cam(c, 1.05)
    c.new_path(); c.move_to(-500, 1400); c.line_to(-500, 900); [c.line_to(x, 880 + 20 * math.sin(x * .012 + q.tg * 2)) for x in range(-500, 2500, 40)]; c.line_to(2500, 1400); c.close_path(); c.set_source_rgba(*rgb('#2f6f94'), .86); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    cam(c, 1); plate(c, 1350, 190, '30 MILLION GUILDERS', th, 92) if th > 0 else plate(c, 1350, 190, 'MONEY: ALMOST GONE', g, 84, '#ffb08a'); plate(c, 1500, 330, 'ONE LAST TIME', ls, 72, '#8fd8c8') if ls > 0 else None; finish(c, .4)

@sc(pos=[(520, 520), (1200, 360), (960, 800), (960, 800)], z=1.12, snd='pop2')
def hall(c, q):
    room(c, '#4a5a7a', '#6b4a3a', 700, '#42506e', False); cam(c, 1); k, p, r, b = (q.e(i) for i in range(4)); R(c, 760, 90, 900, 520, 10, '#fffdf4', 10); R(c, 250, 600, 520, 160, 8, '#8a5a3a', 8); man(c, q, 500, 660, 1.35, 'kino', hands=HANDS['point'] if p > 0 else HANDS['hold'], turn=.4, smile=.6 if b < 0 else -.4, brow=0 if b < 0 else -.7, gaze=(.6, -.2) if b < 0 else (0, .4)); R(c, 350, 560, 300, 130, 8, '#a5764a', 8); R(c, 230, 690, 1500, 60, 8, '#7a4e30', 8)
    if p > 0:
        glow(c, 1210, 350, 300, rgb('#d8b0ff'), .9)
        with at(c, 1210, 350, max(.01, sp(p)) * 2.0): _motif(c, 1, (.42, .22, .5))
    for j in range(2):
        for i in range(9 + j):
            x = 120 + i * 210 - j * 100; y = 1150 + j * 110; person(c, x, y, .95, jacket=('#3a4a66', '#5a3f4a', '#3f5a4a', '#5a5a3f')[(i + j) % 4], style=('short', 'bald', 'slick', 'curly')[(i * 3 + j) % 4], hair=('#2a1d16', '#8d8780', '#5a3a24')[i % 3], skin=('#f2c9a0', '#e8b48c', '#c68e63')[(i + j) % 3], mood='neutral' if b < 0 else 'angry', headrot=.16 * math.sin(q.tg * 7 + i) if b > 0 else 0, armL=.15 if b < 0 else 1.2)
    if b > 0: [plate(c, 260 + i * 460, 770 - 26 * (i % 2), s, b - i * .15, 60, '#fffdf4', rot=(-.06, .04, -.03, .05)[i]) for i, s in enumerate(('NO.', 'HMM.', 'NO WAY.', 'NEXT!'))]
    lower_label(c, 'HIROO KINOSHITA, JAPAN', ease(k / .4) * (1 - smooth((k - 3.2) / .4)) if k > 0 else 0); finish(c, .42)

@sc(pos=[(960, 560), (500, 700), (800, 700), (1000, 560), (1500, 600)], z=1.08, snd='thunk')
def race(c, q):
    sky(c, '#4f9fd6', '#ffe4b8', (1620, 170), q.t, 3); cam(c, .8); c.new_path(); c.rectangle(-600, 560, W + 1200, 900); fs(c, rgb('#7dbb6a'), 7); cam(c, 1); c.new_path(); poly(c, [(-600, 1400), (-600, 700), (W + 600, 640), (W + 600, 1400)]); fs(c, rgb('#c8764a'), 7); [LN(c, -600, 790 + i * 110, W + 600, 750 + i * 120, lw=6, col='#ffffff', a=.8) for i in range(3)]
    a, cn, nk, one, n19 = (q.e(i) for i in range(5)); off = (q.tg * 420) % 300
    for i in range(10): x = i * 300 - off; LN(c, x, 640, x, 560, lw=10, col='#fffdf4'); LN(c, x, 575, x + 300, 572, lw=7, col='#fffdf4')
    yr = int(keys(q.tg, [(q.L(0), 1986), (q.ts(0) + 1.2, 1992), (q.ts(3), 2001), (q.ts(4), 2019)])); calendar(c, 960, 230, 'YEAR', str(yr), 1.75)
    for i, (nm, col, u, x0, y) in enumerate((('CANON', '#c8463c', cn, 480, 850), ('NIKON', '#e0b23a', nk, 820, 960))):
        x = x0 - (900 * ease_in(u / 1.0) if u > 0 else 0)
        with at(c, x, y, 1, .0 if u < 0 else -.5 * ease(u / .5)): _runner(c, nm, col, q, u > 0)
    box(c, q, 1380 + 10 * math.sin(q.tg * 3), 1050 - 24 * abs(math.sin(q.tg * 9)), .92, lock=0, hands=((-330 + 60 * math.sin(q.tg * 9), -120), (330 + 60 * math.sin(q.tg * 9), -120)), gaze=(.7, 0), sweat=.3 + .2 * math.sin(q.tg * 3), brow=-.3, smile=-.2 if n19 < 0 else .9); plate(c, 1500, 480, 'FIRST PROTOTYPE', one, 76, '#8fd8c8') if 0 < one and n19 < 0 else None; plate(c, 1500, 480, 'CHIPS ON SALE', n19, 92) if n19 > 0 else None; plate(c, 420, 300, '33 YEARS', a, 100, '#ffb08a'); finish(c, .3)
def _runner(c, nm, col, q, tired):
    t = q.tg * 9; [limb(c, sd * 34, -70, sd * 34 + 60 * math.sin(t + sd * 1.5), -6, -1, 42, 16, '#33333d') for sd in (-1, 1)]; R(c, -120, -270, 240, 210, 24, col, 8); face(c, 0, -190, 66, skin=col, brow=-.8, smile=-.6 if tired else .2, mouth=.6 if tired else 0, gaze=(.5, 0), sweat=.4); text(c, nm, 0, -78, 52, (1, 1, 1))

@sc(pos=[(960, 400), (960, 660), (400, 400), (960, 400), (1520, 400), (960, 700)], z=1.08, snd='register')
def oven(c, q):
    sky(c, '#2c2f5a', '#f08a6a', None, q.t, 2); cam(c, 1); c.new_path(); c.rectangle(-600, 800, W + 1200, 900); fs(c, rgb('#6f6270'), 7); t_, ov, a, b, d, bl = (q.e(i) for i in range(6))
    for i, (nm, col, u) in enumerate((('INTEL', '#3b82c4', a), ('SAMSUNG', '#4a5fc0', b), ('TSMC', '#d8443a', d))):
        x = 330 + i * 630; R(c, x - 250, 260, 500, 545, 6, ('#f0d8b0', '#e0e4d8', '#f4c8b0')[i], 8); R(c, x - 190, 480, 230, 190, 6, '#ffe9a0', 7); R(c, x + 80, 500, 120, 305, 4, '#7a4e30', 7); [PG(c, [(x - 270 + j * 90, 400), (x - 180 + j * 90, 400), (x - 186 + j * 90, 460), (x - 276 + j * 90, 460)], (col, '#fffdf4')[j % 2], 5) for j in range(6)]
        plate(c, x, 320, nm if u > 0 else 'RESTAURANT', u if u > 0 else 9, 78, col if u > 0 else '#fffdf4', (1, 1, 1) if u > 0 else INK); man(c, q, x - 70 + 20 * i, 1000, 1.1, ('suit', 'suit3', 'suit2')[i], turn=(.5, 0, -.5)[i], brow=.8 if ov < 0 else 0, gaze=((.9, 0), (math.sin(q.tg * 2), 0), (-.9, 0))[i], hands=HANDS['hips'] if u < 0 else ((-62, -92), (110, -215)) if i < 2 else ((-110, -215), (62, -92)))
        if u > 0:
            for j in range(3): v = u - j * .16; (lambda X, Y: [c.save(), c.translate(X, Y), c.scale(.6, .6), i_coin(c), c.restore()])(lerp(x, 960, v / .6), lerp(720, 860, v / .6) - 220 * math.sin(v / .6 * math.pi)) if 0 < v < .6 else None
    if ov > -.2:
        with at(c, 960, 1090, max(.01, sp(ov + .2)), 0): R(c, -220, -250, 440, 260, 60, '#b5553a', 9); R(c, -120, -150, 240, 150, 60, '#2a1a14', 7); fire(c, q.tg, 0, -8, .55)
    plate(c, 960, 160, 'EUR 1.38 BILLION FOR RESEARCH', bl, 92); finish(c, .36)

# ================================================================================ chapter 6
@sc(pos=[(500, 560), (1300, 420), (1300, 560)], z=1.1, snd='thunk')
def court(c, q):
    room(c, '#8a5a3c', '#5a3424', 840, '#7d5034'); cam(c, 1); s, e, b = (q.e(i) for i in range(3)); R(c, 120, 560, 800, 330, 8, '#6b3f26', 9); man(c, q, 520, 900, 1.75, 'judge', hands=((-62, -92), (130, -190 - 70 * abs(math.sin(q.tg * 5)) * (0 < e < .9))), brow=.5, gaze=(.6, 0)); R(c, 80, 690, 880, 400, 8, '#7a4a2e', 9); R(c, 120, 730, 800, 60, 6, '#6b3f26', 6)
    with at(c, 770, 660, 1, -.6 + .7 * (abs(math.sin(q.tg * 5)) if 0 < e < .9 else 0)): R(c, -14, -10, 28, 150, 8, '#a5764a', 6); R(c, -60, -70, 120, 66, 10, '#8a5a35', 7)
    with at(c, 1400, 560, 1, 0):
        R(c, -260, -60, 520, 400, 16, '#4a6f94' if b < 0 else '#6d7580', 9); face(c, 0, 80, 120, skin='#4a6f94' if b < 0 else '#6d7580', brow=-.9 if e > 0 else .3, smile=-.8 if e > 0 else .5, gaze=(-.8, -.2), sweat=max(0, e)); text(c, 'XTAL', 0, 305, 96, (1, 1, 1))
        pop(c, s, -330, 170, i_usb, 1.2, -.3)
        if b > 0: [(LN(c, sd * 250, 60, sd * 300, 150, lw=16), PG(c, [(sd * 290, 130), (sd * 350, 130), (sd * 340, 220), (sd * 300, 220)], '#e8ecee', 6)) for sd in (-1, 1)]
    if e > 0: swing_tag(c, 1400, 120, '$845,000,000', e, size=116, string=170, col='#f0dca0' if b < 0 else '#b9b4a8')
    plate(c, 1400, 955, 'BANKRUPT', b, 110, '#e0463a', (1, 1, 1), rot=-.05); finish(c, .4)

@sc(pos=[(960, 540), (1350, 600)], z=1.12, snd='thunk')
def cell(c, q):
    room(c, '#8a94a0', '#5f6670', 840, '#7f8994', False); cam(c, 1); t_, f = q.e(0), q.e(1); window(c, 800, 150, 220, 170, True, 2); R(c, 520, 700, 520, 60, 8, '#6b7480', 7); LN(c, 550, 760, 550, 860, lw=12); LN(c, 1010, 760, 1010, 860, lw=12); man(c, q, 780, 1030, 1.55, 'eng', hands=HANDS['rest'], brow=-.8, smile=-.6, gaze=(0, .5), nod=.1)
    for k in range(3): pop(c, t_ - k * .16, 1260 + k * 170, 300, lambda c, k=k: calendar(c, 0, 0, 'YEAR', str(k + 1)), .95)
    if f > 0: [pop(c, f - j * .1, 1290 + (j % 3) * 150, 640 + (j // 3) * 190, i_memo, 1.0, (-.1, .06, .12)[j % 3]) for j in range(6)]
    d = 1100 * (1 - min(1, ease_in((t_ + .25) / .3))) if t_ > -.25 else 1100; [(LN(c, 420 + k * 92, -200 - d, 420 + k * 92, 1080 - d, lw=30), LN(c, 420 + k * 92, -200 - d, 420 + k * 92, 1080 - d, lw=18, col='#c9ced6')) for k in range(8)]; lower_label(c, 'ROTTERDAM, JULY 2025', ease((q.t - .2) / .4) * (1 - smooth((q.t - 4) / .4))); finish(c, .46)

@sc(flat=True, snd='pop2')
def lab(c, q):
    vgrad(c, 0, 0, W, H, rgb('#1d3a4a'), rgb('#3f6a74')); s, b, f, cm = (q.e(i) for i in range(4)); k = smooth(q.t / max(q.T, 1)); p = P3((2.2 * math.sin(q.t * .22), lerp(2.3, 4.6, k), -7.5 + 5.5 * k), yaw=-.1 * math.sin(q.t * .22), pitch=lerp(-.08, -.26, k), f=.9, fog='#2f5560', fog_far=46); p.floor('#5f8088')
    LK = ('eng', 'eng2', 'eng3')
    for j in range(6):
        for i in range(-3, 4):
            x, z = i * 2.9, j * 3.6; n = i * 5 + j * 3 + 40; p.box(x, 0, z, 2.0, .85, .9, '#d8e2e4', 2.2); p.box(x + .2, .85, z, .7, .35, .4, '#c8764a', 2, bias=-.2)
            def who(c, n=n): actor(c, 0, 0, 1, LOOKS[LK[n % 3]], HANDS['hold'], gaze=(math.sin(q.tg + n), .6), blink=((q.tg + n) % 3) < .12); (R(c, -46, -282, 92, 30, 12, '#1b1a20', 3), [C(c, sd * 24, -267, 8, '#ffffff', 2) for sd in (-1, 1)]) if f > (n % 6) * .05 else None
            p.sprite(x, 0, z + .9, who, 1.55)
            if cm > (n % 5) * .06:
                def cam_(c, n=n): LN(c, 0, -60, 0, -420, lw=12); R(c, -60, -60, 120, 64, 12, '#2a2f38', 6); C(c, 34, -28, 22, '#7fd0ff', 5); C(c, -38, -42, 8, '#ff3b30' if (q.tg * 2 + n) % 1 < .5 else '#5a1c1c', 2)
                p.sprite(x, 2.25, z + .1, cam_, 1.2, bias=-.3)
    p.flush(c); plate(c, 960, 130, 'SECRET LAB, SHENZHEN (REUTERS)', s, 80, '#fffdf4') if b < -.2 else plate(c, 960, 130, 'BIG BONUSES', b, 96) if f < -.2 else plate(c, 960, 130, 'FALSE NAMES', f, 96, '#ffb08a') if cm < -.2 else plate(c, 960, 130, 'A CAMERA PER DESK', cm, 96, '#8fd8c8'); finish(c, .5)

@sc(pos=[(960, 560), (960, 560), (960, 480), (1560, 800)], z=1.08, snd='boom')
def proto(c, q):
    room(c, '#3f6670', '#55707a', 860, '#385d66', False); cam(c, 1); m, g, l, ch = (q.e(i) for i in range(4)); k = max(.01, sp(m + .3)); on = l > 0; gl = .7 + .3 * math.sin(q.tg * 30)
    with at(c, 1010, 870, k, 0):
        for x, w, h, col in ((-620, 330, 420, '#8a9aa0'), (-300, 420, 600, '#a5b4b8'), (110, 380, 520, '#94a4aa'), (480, 260, 380, '#8a9aa0')): R(c, x, -h, w, h, 12, col, 9); [LN(c, x + 20, -h + 40 + j * 56, x + w - 20, -h + 40 + j * 56, lw=4, a=.3) for j in range(int(h / 60))]
        for a, b, y in ((-560, 60, -470), (-100, 560, -640), (-620, 300, -120)): LN(c, a, y, b, y, lw=40); LN(c, a, y, b, y, lw=26, col='#e0a63a')
        if on: glow(c, -90, -330, 480, rgb('#b06cff'), .9 * gl)
        C(c, -90, -330, 120, '#c9d4da', 9); C(c, -90, -330, 92, '#d8b0ff' if on else '#39314f', 7); face(c, 290, -300, 110, skin='#94a4aa', gaze=(-.2, 0) if ch < 0 else (.8, .7), brow=.2 if ch < 0 else -.8, smile=.6 if ch < 0 else -.6)
    if g > 0: pop(c, g, 200, 1040, lambda c: box(c, q, 0, 0, .42, lock=0, gaze=(.9, -.8), brow=-.6), 1.0); text(c, 'ASML', 200, 1070 - 210, 60, (1, 1, 1))
    plate(c, 960, 130, 'IT MAKES THE LIGHT', l, 96, '#d8b0ff') if on and ch < 0 else None
    if ch > 0: R(c, 1440, 960, 420, 40, 8, '#c9ced6', 7); R(c, 1470, 940, 360, 24, 4, '#3a3f4a', 5); plate(c, 1600, 850, 'WORKING CHIPS: 0', ch, 72, '#ffb08a'); text(c, 'as of Dec 2025', 1650, 1060, 50, (1, 1, 1))
    finish(c, .42)

@sc(pos=[(560, 560), (560, 560), (1350, 500)], z=1.08, snd='ding')
def bulbs(c, q):
    cam(c, .8); vgrad(c, -600, -500, W + 1200, 2200, rgb('#23203f'), rgb('#4f3f5f')); cam(c, 1); c.new_path(); c.rectangle(-600, 880, W + 1200, 900); fs(c, rgb('#5a4a52'), 7); f, ck, v = (q.e(i) for i in range(3)); LN(c, 470, 690, 470, 880, lw=26); R(c, 360, 850, 220, 34, 8, '#7a808a', 6); bulb(c, 470, 600, .9, .45 if f > 0 else 0, '#d8b0ff'); plate(c, 470, 400, '15 WATTS', f, 96, '#d8b0ff') if f > 0 else None
    if ck > 0: plate(c, 470, 970, 'CLAIMED, NOT CHECKED', ck, 62, '#fffdf4')
    man(c, q, 890, 1030, 1.25, 'eng2', hands=HANDS['hold'] if v < 0 else ((-40, -330), (60, -330)), turn=-.3 if v < 0 else .5, gaze=(-.8, 0) if v < 0 else (.9, -.3), squash=wobble(v, .1), brow=-.5)
    if v > 0:
        kk = max(.01, sp(v)); glow(c, 1430, 450, 1000, rgb('#d8b0ff'), .9 * min(1, kk)); LN(c, 1430, 700, 1430, 880, lw=50); R(c, 1260, 850, 340, 40, 8, '#7a808a', 7); bulb(c, 1430, 430, 3.2 * kk, 1, '#f0dcff'); plate(c, 1430, 975, 'NEEDED: AROUND 500', v, 84)
    finish(c, .42)

WALLS = [(0, 0, 5, 0), (0, 4, 5, 4), (0, 1, 0, 4), (5, 0, 5, 3), (1, 0, 1, 2), (1, 3, 3, 3), (2, 1, 2, 2), (2, 1, 4, 1), (3, 2, 5, 2), (3, 2, 3, 3), (1, 3, 1, 3.0), (4, 3, 4, 4), (2, 2, 2, 2)]
GOOD = [(-.4, .5), (.5, .5), (.5, 2.5), (2.5, 2.5), (2.5, 1.5), (4.5, 1.5), (3.5, 1.5), (2.5, 1.5), (2.5, 2.5), (.5, 2.5), (.5, 3.5), (3.5, 3.5), (3.5, 2.5), (4.5, 2.5), (4.5, 3.5), (5.5, 3.5)]
SOLVE = [(-.4, .5), (.5, .5), (.5, 3.5), (3.5, 3.5), (3.5, 2.5), (4.5, 2.5), (4.5, 3.5), (5.5, 3.5)]
def _walk(P, k):
    D = [math.dist(a, b) for a, b in zip(P, P[1:])]; L = sum(D) * clamp(k)
    for a, b, d in zip(P, P[1:], D):
        if L <= d: return lerp(a[0], b[0], L / d), lerp(a[1], b[1], L / d)
        L -= d
    return P[-1]
@sc(pos=[(960, 560), (960, 560)], z=1.06, snd='pop2')
def maze(c, q):
    cam(c, 1); FB(c, -600, -500, W + 1200, 2200, '#5f9a6a'); X = lambda p: (460 + p[0] * 200, 220 + p[1] * 185); f, y = q.e(0), q.e(1); R(c, 440, 200, 1040, 780, 10, '#e9dcb4', 8); st = y > -1.2; k1 = clamp(q.t / max(.5, q.ts(1) - 1.2 - q.L(0)))
    if not st:
        for i in range(60):
            if i / 60 < k1: x_, y_ = X(_walk(GOOD, i / 60)); EL(c, x_ + 8 * (i % 2), y_, 12, 8, '#8d5f30', .1)
    else:
        [(lambda p: EL(c, p[0] + 10 * (i % 2 * 2 - 1), p[1], 14, 10, '#8d5f30', .1))(X(_walk(SOLVE, i / 44))) for i in range(45)]
    for a in WALLS:
        if a[:2] != a[2:]: p, r = X(a[:2]), X(a[2:]); LN(c, *p, *r, lw=38); LN(c, *p, *r, lw=26, col='#2f6f4a')
    if not st: x_, y_ = X(_walk(GOOD, k1)); box(c, q, x_, y_ + 60, .27, lock=0, brow=-.8, sweat=.4, lid=0, gaze=(math.sin(q.tg * 5), 0)); plate(c, 960, 110, 'ASML: IS THERE A WAY OUT?', q.t, 70)
    else: u = y + 1.2; x_, y_ = X(_walk(SOLVE, u / 2.6)); thief(c, q, x_, y_ + 62, .42, 'pip', '_', walk=1, smile=.8); plate(c, 960, 110, 'EVERYONE ELSE: THERE IS.', u, 70, '#8fd8c8')
    text(c, 'IN', 330, 335, 80, (1, 1, 1)); text(c, 'OUT', 1690, 890, 80, (1, 1, 1)); finish(c, .3)

@sc(pos=[(480, 520), (960, 520), (1440, 520)], z=1.1, snd='thunk')
def dates(c, q):
    sky(c, '#f2a06a', '#ffe4b0', (960, 420), q.t, 3); cam(c, 1); c.new_path(); c.rectangle(-600, 800, W + 1200, 900); fs(c, rgb('#9b7a5a'), 7); c.new_path(); poly(c, [(-600, 960), (-600, 1100), (W + 600, 1010), (W + 600, 930)]); fs(c, rgb('#6f6270'), 6)
    for i, (y, s, col) in enumerate((('2028', 'THE TARGET', '#8fd8c8'), ('2030', 'MORE REALISTIC', '#f4d35e'), ('10 YRS+', 'SAY DOUBTERS', '#ffb08a'))):
        u = q.e(i); x = 400 + i * 560
        if u > 0:
            with at(c, x, 900, max(.01, sp(u)), wobble(u, .06)): LN(c, 0, 0, 0, -420, lw=26); LN(c, 0, 0, 0, -420, lw=14, col='#8a5f3a'); R(c, -235, -600, 470, 300, 18, col, 9); text(c, y, 0, -440, 170 if len(y) < 5 else 130, INK); text(c, s, 0, -345, 52 if len(s) > 15 else 64, INK)
    thief(c, q, -60 + 150 * q.t, 1060, 1.0, 'pip', '_', walk=1, turn=.5, gaze=(.8, -.4)); finish(c, .3)

# ================================================================================ chapter 7
@sc(pos=[(700, 620), (1300, 560)], z=1.08, snd='swoosh')
def chase(c, q):
    mo = q.kw.get('money'); sky(c, '#6a4fa8', '#ffa08a', (1560, 240), q.t, 3); cam(c, .7); off = q.tg * 300
    for i in range(14): x = (i * 210 - off) % 2900 - 450; h = 190 + (i * 83) % 220; c.new_path(); c.rectangle(x, 760 - h, 150, h + 40); fs(c, rgb(('#4a3f78', '#584a86')[i % 2]), 6); city_windows(c, x, 760 - h, 150, h, i)
    cam(c, 1); c.new_path(); c.rectangle(-600, 780, W + 1200, 900); fs(c, rgb('#5a4a6a'), 7); [R(c, (i * 260 - q.tg * 900) % 2800 - 400, 940, 150, 16, 4, '#f4d35e', .1) for i in range(11)]
    a = q.tg * 9; gap = 60 * math.sin(q.tg * .8); box(c, q, 1400 + gap, 900 - 22 * abs(math.sin(a)), 1.02, lock=0, on=.8, hands=((-340 + 70 * math.sin(a), -130), (340 + 70 * math.sin(a), -130)), gaze=(-.6, 0), lid=.45, smile=.8); [EL(c, 1140 + gap - 60 * j - (q.tg * 300) % 60, 890, 34 - 8 * j, 18 - 4 * j, '#e8d8e8', .1) for j in range(3)]
    if not mo or q.e(1) < -1.5:
        with at(c, 480, 1030 - 24 * abs(math.sin(a + 1)), 1, .06): [limb(c, sd * 90, -70, sd * 90 + 60 * math.sin(a + sd), -6, -1, 42, 16, '#33333d') for sd in (-1, 1)]; R(c, -210, -300, 420, 240, 10, '#b98a5a', 8); LN(c, -205, -180, 205, -180, lw=5, a=.4); [R(c, x, y, 60, 34, 3, '#e8dcb0', 4) for x, y in ((-200, -290), (130, -110))]; face(c, 0, -190, 80, skin='#b98a5a', brow=-.9, smile=-.5, mouth=.5, gaze=(.9, 0), sweat=.4); text(c, 'COPY', 0, -78, 60, INK)
        if not mo: plate(c, 480, 560, 'COPY OF YESTERDAY' , q.e(1), 84, '#ffb08a') if q.e(1) > 0 else None; plate(c, 1400 + gap, 320, 'TODAY', q.e(1), 84, '#8fd8c8') if q.e(1) > 0 else None
    if mo:
        u, v = q.e(0), q.e(1); plate(c, 960, 180, 'RESEARCH IN 2025: EUR 4.7 BILLION', u, 88) if u > 0 else None
        if v > -1.5: odometer(c, 560, 420, 8942 * ease((v + 1.5) / 1.6), 4, 190, ''); text(c, 'EUROS A MINUTE', 560, 640, 92, (1, 1, 1)); [(lambda X, Y: [c.save(), c.translate(X, Y), c.scale(.55, .55), i_coin(c), c.restore()])(180 + (i * 137) % 760, 700 + ((q.tg * 500 + i * 90) % 420)) for i in range(9)]
    finish(c, .34)

@sc(flat=True, snd='register')
def queue(c, q):
    vgrad(c, 0, 0, W, H, rgb('#7fc4e0'), rgb('#f4ead0')); a, r, e = (q.e(i) for i in range(3)); k = smooth(q.t / max(q.T, 1)); p = P3((lerp(3.5, 6.5, k), lerp(2.2, 7, k), lerp(-8, -11, k)), yaw=lerp(-.2, -.34, k), pitch=lerp(-.06, -.3, k), f=.9, fog='#d8e4dc', fog_far=70); p.floor('#a9c08a'); p.floor('#d8ccb0', y=.02, x0=-1.6, x1=1.6); p.box(0, 0, 30, 14, 7, 6, '#e8ecee', 5, windows=(8, 3, '#8fd0f0')); p.label('ASML', (-2.6, 7.4, 26.9), (1, 0, 0), (0, 1, 0), 3.2, rgb('#1f3f8a'), bias=-2)
    for i in range(24):
        z = -2 + i * 1.22
        def who(c, i=i): actor(c, 0, 0, 1, LOOKS[('suit', 'suit2', 'suit3')[i % 3]], HANDS[('hold', 'hips', 'wave', 'think')[(i + int(q.tg * .8 + i * .37)) % 4]], turn=.3 * math.sin(q.tg + i), brow=-.4, blink=((q.tg + i) % 3) < .12, held=lambda c, x, y: R(c, x - 36, y - 60, 72, 50, 6, '#79b471', 5))
        p.sprite(.3 * math.sin(i), 0, z, who, 1.7)
    p.flush(c)
    if r > 0 and e < 0: plate(c, 960, 950, 'EUR 11.7 BILLION IN 3 MONTHS', r, 96)
    if e > 0: plate(c, 960, 950, 'NOT ENOUGH FOR 2027 OR 2028', e, 96, '#ffb08a')
    finish(c, .28)

@sc(pos=[(960, 500), (960, 560)], foc=dict(V=(960, 560, 1.04)), z=1.08, snd='bell')
def lastnight(c, q):
    cam(c, .6); vgrad(c, -700, -500, W + 1400, 1500, rgb('#0f1636'), rgb('#3f3f78')); rg = np.random.default_rng(9); [(c.new_path(), c.arc(rg.uniform(-200, W + 200), rg.uniform(-100, 560), rg.uniform(1, 4), 0, TAU), fill(c, (1, 1, 1), .5 + .4 * math.sin(q.tg * 2 + i))) for i in range(70)]; C(c, 330, 190, 66, '#f4f2e4', 4); cam(c, 1); c.new_path(); c.rectangle(-600, 880, W + 1200, 900); fs(c, rgb('#2c3a4a'), 7); en = q.kw.get('end')
    R(c, 420, 250, 1080, 640, 8, '#5a6a88', 10); R(c, 480, 340, 960, 470, 6, '#ffe9b8', 9); glow(c, 960, 600, 800, rgb('#ffe0a0'), .5); R(c, 480, 330, 960, 14, 2, '#3a4a66', 5)
    u = q.e(0) if not en else 9; box(c, q, 830, 812, .95, lock=0, on=.7, gaze=(.6, .3), brow=-.3 if u > 0 else 0, smile=.2)
    man(c, q, 1270, 812, 1.0, 'eng3', hands=((-150 + 14 * math.sin(q.tg * 6), -190), (62, -92)), turn=-.5, gaze=(-.8, .2), brow=.2)
    if u > 0:
        for k in range(3): p = (q.tg * .9 + k / 3) % 1; EL(c, 1100, 650 + 140 * p * p, 7, 12, '#2a2118', 2)
        LN(c, 1096, 640, 1060, 620, lw=12)
    if not en:
        v = q.e(1)
        if v > 0: x = keys(v, [(0, 2100), (.9, 1720, snap)]); thief(c, q, x, 1060, 1.25, 'pip', '_', walk=1 if v < .8 else 0, turn=-.6, gaze=(-.9, -.2), hands=HANDS['hold'], smile=.5)
    else:
        w = q.e(0); man(c, q, 1560, 1050, 1.3, 'vera', 'V', turn=-.3, gaze=(-.8, .2)); thief(c, q, 300, 1060, 1.25, 'pip', '_', turn=.5, gaze=(.9, .1), squash=wobble(w, .08), hands=HANDS['facepalm'] if w > .3 else HANDS['rest'])
        bucket(c, 1100, 812 + 4, .62) if w > -.1 else None; glow(c, 1100, 770, 190, rgb('#fff0a0'), .8 * S_(w)) if w > 0 else None
    cam(c, 1); _lb(c, q, 3.4); finish(c, .5)
import scenes1 as _s1
_lb = _s1.lab
