"""scenes1.py - sets for the opening and chapters 1 to 3. Each scene is f(c, q): q.t seconds in shot, q.tg film time, q.e(i) seconds since event word i."""
from kit import *
S_ = lambda u, a=.5: smooth(u / a)
def lab(c, q, hold=3.2):
    if q.kw.get('label'): lower_label(c, q.kw['label'], ease((q.t - .3) / .4) * (1 - smooth((q.t - hold) / .4)))

# ---------------------------------------------------------------- home base: Ada's repair stall
@sc(foc=dict(K=(640, 600, 1.75), Y=(1290, 610, 1.75), A=(965, 520, 1.6)), snd='pop2')
def shop(c, q):
    dim = q.kw.get('dim'); room(c, '#6d8f8a' if not dim else '#3d4f57', '#7a4e30', 830, '#648480' if not dim else '#374750')
    window(c, 1490, 170, 330, 330, dim, 3); R(c, 90, 120, 470, 22, 4, '#7a4e30', 5); R(c, 90, 330, 470, 22, 4, '#7a4e30', 5)
    for i in range(7):
        for j in range(2):
            with at(c, 130 + i * 65, 80 + j * 210 - 20, .55, .04 * math.sin(i * 3 + j)): mini('KYDKXYD'[(i + j * 3) % 7])(c)
    R(c, 700, 60, 530, 112, 14, '#f4d35e', 7); text(c, 'PHONE CLINIC', 965, 138, 84, INK)
    for x in (430, 1400): LN(c, x, -300, x, 170, lw=5); PG(c, [(x - 60, 220), (x + 60, 220), (x + 28, 168), (x - 28, 168)], '#c8463c', 5); glow(c, x, 235, 300, rgb('#ffe0a0'), .5 if not dim else .25)
    cam(c, 1); talker = who_talks(q); man(c, q, 965, 1010, 1.5, 'ada', 'A', 'hips' if not q.kw.get('blueprint') else 'hold', gaze=({'K': -.9, 'Y': .9}.get(talker, 0), .5), turn={'K': -.35, 'Y': .35}.get(talker, 0), brow=-.2, smile=.3)
    R(c, -300, 830, W + 600, 60, 8, '#b57a48', 7); c.new_path(); c.rectangle(-300, 890, W + 600, 500); fs(c, rgb('#8a5a35'), 7)
    for i in range(8): R(c, -80 + i * 270, 925, 240, 130, 8, '#9c683f', 5); C(c, 40 + i * 270, 985, 9, '#e8c14a', 4)
    if q.kw.get('open'): R(c, 730, 905, 480, 170, 8, '#4a2e1c', 7)
    brick(c, q, 640, 850, 1.12, brow=-.5 if dim else .05, smile=-.3 if dim else .3); berry(c, q, 1290, 850, 1.12, brow=-.7 if dim else .1, smile=-.4 if dim else .2)
    with at(c, 320, 822, .8): i_torch(c) if q.st.get('day', 1) else None
    with at(c, 965, 838, 1): R(c, -62, -16, 124, 18, 4, '#d9dee6', 4); LN(c, -30, -24, 40, -30, lw=8, col='#e0463a')
    if q.kw.get('blueprint'):
        for i in range(5):                                                       # five walls land on the last line
            u = q.e(1) - i * .16
            if u > 0: h = 250 * sp(u, 2, 7); R(c, 380 + i * 235, 830 - h, 205, h, 4, '#c8563c', 6); [LN(c, 380 + i * 235, 830 - h + k * 50, 585 + i * 235, 830 - h + k * 50, lw=4, a=.5) for k in range(1, int(h / 50) + 1)]; text(c, str(i + 1), 482 + i * 235, 830 - h / 2 + 40, 120 * min(1, h / 200), (1, 1, 1))
    cam(c, 1.1); finish(c, .62 if dim else .42)

# ---------------------------------------------------------------- inside the drawer
@sc(pos=[(600, 720), (1330, 740), (960, 800), (960, 590)], foc=dict(K=(690, 620, 1.7), Y=(1230, 620, 1.7)), z=2.1, snd='thunk', hard=True)
def drawer(c, q):
    cam(c, .8); vgrad(c, -400, -300, W + 800, H + 600, rgb('#2a1a12'), rgb('#120a07')); aw = q.kw.get('awake'); o = 1 if aw else ease(q.t / 1.2)
    c.new_path(); poly(c, [(-300, 0), (W + 300, 0), (W + 100, 90 + 130 * o), (-100, 90 + 130 * o)]); fill(c, rgb('#ffdf9a'), .55); glow(c, 960, 60, 1100, rgb('#ffcf80'), .45)
    cam(c, 1); c.new_path(); c.rectangle(-300, 820, W + 600, 600); fs(c, rgb('#5a3a24'), 7)
    for i in range(6): LN(c, -200, 850 + i * 40, W + 200, 850 + i * 40, lw=2, a=.25)
    for i in range(5):
        c.new_path(); c.move_to(120 + i * 400, 900); c.curve_to(260 + i * 400, 700, 60 + i * 400, 660, 330 + i * 400, 860); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.new_path(); c.move_to(120 + i * 400, 900); c.curve_to(260 + i * 400, 700, 60 + i * 400, 660, 330 + i * 400, 860); c.set_source_rgb(*rgb(('#e8e4da', '#3b3f48', '#c8463c')[i % 3])); c.set_line_width(11); c.stroke()
    pop(c, q.e(0), 480, 780, lambda c: (R(c, -44, -40, 88, 80, 12, '#2c2f38', 6), R(c, -20, -66, 10, 28, 2, '#d9b65a', 3), R(c, 10, -66, 10, 28, 2, '#d9b65a', 3)), 1.3)
    if not aw:
        with at(c, 1400, 800, 1.5, 1.2): i_torch(c) if q.e(1) > 0 and (q.t * 7) % 2 < .8 and q.e(1) < 1 else (R(c, -18, -8, 36, 88, 8, '#4a505c', 5), PG(c, [(-18, -8), (18, -8), (34, -50), (-34, -50)], '#8a8f98', 5))
        pop(c, q.e(2), 960, 870, lambda c: (PG(c, [(-46, -30), (30, -30), (46, -14), (46, 30), (-46, 30)], '#f4f1ea', 5), R(c, -22, -12, 40, 28, 5, '#f0c04a', 4)), 1.4)
        u = q.e(3); 
        with at(c, 960, 640, 1.15, math.pi - 2.9 * S_(u, .5) if u > 0 else math.pi + .24): brick(c, q, 0, 180, 1, off=1, blink=True, legs=False, hands=PH['rest'], smile=0)
    else:
        sl = S_(q.li(0) + .2, .8); brick(c, q, 690, 850, 1.15, gaze=(.2, -.6) if q.li(1) < 0 else None or (.9, 0), lid=.75 - .6 * sl, brow=-.3); berry(c, q, 1230, 850, 1.15, lid=.55, brow=.5, gaze=(-.9, -.1), smile=-.2)
    dust(c, q.tg, 100, 0, 1700, 800, 50); finish(c, .7)

# ---------------------------------------------------------------- big counter over a phone conveyor
@sc(pos=[(960, 420)], z=1.15, snd='register')
def billion(c, q):
    room(c, '#f0c26a', '#7a6a5a', 800, '#e6b558'); cam(c, 1); u = q.e(0); v = keys(q.t, [(0, 999999874), (max(.4, q.t - u - .1), 999999994), (max(.5, q.t - u + .35), 1000000000)])
    odometer(c, 960, 320, v, 10, 150, '', bg='#17181c'); text(c, 'PHONES SOLD', 960, 520, 76, INK)
    R(c, -200, 760, W + 400, 70, 30, '#4a4f58', 7); [C(c, i * 110 - (q.tg * 420) % 110, 795, 24, '#9aa2ad', 5) for i in range(-1, 20)]
    for i in range(11): x = i * 210 - (q.tg * 420) % 210 - 60; (lambda k: [c.save(), c.translate(x, 682), mini('K')(c), c.restore()])(i)
    if u > 0:
        for i in range(60): a = i * 2.4; r = 900 * ease(u / 1.4) * (.4 + .6 * ((i * 37) % 10) / 10); R(c, 960 + math.cos(a) * r, 320 + math.sin(a) * r * .6 + 260 * u * u, 18, 26, 3, ('#e0463a', '#3b82c4', '#4fae6a', '#f4d35e', '#d8487a')[i % 5], 3)
    finish(c)

@sc(pos=[(890, 560), (1330, 600)], z=1.3, snd='bell')
def lagos(c, q):
    sky(c, '#4f9fd6', '#f7e2b0', (1500, 250), q.t, 3); P, f = country(NG, 1050, .99); big = q.kw.get('big'); cam(c, 1); u = q.t + .15
    k = max(.001, sp(u, 1.8, 6))
    with at(c, 860, 560, k):
        c.translate(14, 18); c.new_path(); poly(c, P); fill(c, (0, 0, 0), .25); c.translate(-14, -18); PG(c, P, '#4f9a5c', 9)
        c.save(); poly(c, P); c.clip(); FB(c, -175, -600, 350, 1300, '#f4f6ee', .85); c.restore(); c.new_path(); poly(c, P); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        text(c, 'NIGERIA', 0, 10, 130, rgb('#2c5a36')); x, y = f(3.4, 6.5); C(c, x, y - 4, 13, '#e0463a', 4); text(c, 'Lagos', x + 24, y - 28, 58, INK, align='l')
    e = q.e(0)
    if e > 0:
        x, y = 860 + f(3.4, 6.5)[0], 560 + f(3.4, 6.5)[1]; yy = y - 900 * (1 - ease_in(e / .3)) if e < .3 else y - abs(wobble(e - .3, 50, 1.8, 5)); glow(c, x, yy - 120, 260, rgb('#fff0a0'), .7)
        with at(c, x, yy - 135, 1.7): mini('K')(c)
        plate(c, x + 10, yy - 330, '1,000,000,000th', e - .35, 62)
    if big and q.e(1) > 0:
        for i, (lk, hh) in enumerate((('boy', 1.0), ('lady', 1.25), ('girl', 1.05), ('g', 1.3))): man(c, q, 1420 + i * 130, 1030 + 260 * (1 - sp(q.e(1) - i * .1)), hh, lk, hands=HANDS['up'] if i % 2 == 0 else HANDS['wave'], smile=.9, squash=wobble(q.t * 1 % 1.1, .05, 2, 3))
    finish(c, .35)

# ---------------------------------------------------------------- 3D office floor, every head down
@sc(flat=True, snd='ratchet')
def desks(c, q):
    vgrad(c, 0, 0, W, H, rgb('#22304f'), rgb('#3b4c74')); k = q.t / max(q.T, 1)
    p = P3((math.sin(q.t * .3) * 1.2, keys(q.t, [(0, 2.0), (q.T, 9.5 if q.T > 4 else 5)]), -7 + q.t * .9), yaw=.12 * math.sin(q.t * .4), pitch=keys(q.t, [(0, -.06), (q.T, -.42 if q.T > 4 else -.24)]), f=.9, fog='#2c3a60', fog_far=70)
    p.floor('#5a6a8e')
    LK = ('g', 'm', 'man2', 'lady', 'balsillie')
    for j in range(9):
        for i in range(-4, 5):
            x, z = i * 3.4, j * 4.4; p.box(x, 0, z, 2.2, .85, 1.1, '#b98a5a', 2.2); n = (i * 5 + j * 3) % 5
            def who(c, n=n, i=i, j=j):
                actor(c, 0, 0, 1, LOOKS[LK[n]], HANDS['hold'], gaze=(0, .9), nod=.18 + .03 * math.sin(q.tg * 3 + i + j), blink=((q.tg + n + i) % 3) < .12)
                R(c, 8, -175, 42, 54, 8, '#2b2638', 4); on = (q.tg * 1.6 + n * .37 + i * .2) % 1 < .4; C(c, 40, -168, 7, '#ff3b30' if on else '#5a1c1c', 2)
                if on: glow(c, 40, -168, 55, (1, .2, .15), .9)
            if j < 6: p.sprite(x, 0, z + .9, who, 1.75)
    p.flush(c); screen(c)
    for i, s in enumerate(('BANKERS', 'LAWYERS') if q.kw.get('labw') else ()): plate(c, 460 + i * 1000, 240, s, q.e(i), 74)
    u = q.e(2) if q.kw.get('labw') else q.e(0); plate(c, 960, 250 if not q.kw.get('labw') else 480, q.kw.get('label', ''), u, 150, '#ff5a4a', (1, 1, 1), -.04); finish(c, .5)

# ---------------------------------------------------------------- the climb
@sc(pos=[(1010, 330)], z=1.25, snd='thunk')
def mountain(c, q):
    sky(c, '#3f78b8', '#f6d9a8', (350, 250), q.t, 4); cam(c, .7); PG(c, [(-400, 1200), (200, 560), (480, 760), (900, 420), (1300, 800), (1700, 520), (2400, 1200)], '#8ba3c4', 5); cam(c, 1)
    PG(c, [(150, 1250), (620, 760), (760, 800), (1010, 420), (1240, 690), (1380, 640), (1900, 1250)], '#6f8a5f' if q.kw['who'] == 'K' else '#7a6a9a', 8); PG(c, [(1010, 420), (900, 590), (960, 570), (1010, 620), (1060, 560), (1135, 567)], '#fbfdff', 6)
    u = q.e(0); w = max(.3, q.t - u) if u > -50 else 1; k = ease((q.t + .35) / (w + .35)); x, y = (lerp(560, 1010, k), lerp(850, 425, k)) if k < 1 else (1010, 425)
    LN(c, 1010 + 110, 470 - 200, 1010 + 110, 500, lw=9)
    if u > 0: fl = 20 * math.sin(q.tg * 6); k2 = sp(u); PG(c, [(1124, 275), (1124 + 400 * k2, 290 + fl), (1124 + 400 * k2, 400 + fl), (1124, 395)], '#e0463a', 6); (text(c, q.kw['tag'], 1130 + 200 * k2, 365 + fl * .6, 84 if len(q.kw['tag']) < 7 else 66, (1, 1, 1)) if k2 > .5 else None)
    HERO[q.kw['who']](c, q, x, y + 8, .78, PH['up'] if u > -.1 else PH['hips'], walk=.9 if k < .98 else 0, smile=.9, squash=wobble(u, .12), gaze=(.6, -.6) if u < 0 else (0, 0), lean=-.08 if k < .98 else 0)
    if q.e(1) > 0:
        for i, (a, b) in enumerate(((330, 930), (1480, 800), (1660, 960))): man(c, q, a, b + 60 * (1 - sp(q.e(1) - .1 * i)), .6, ('man2', 'lady', 'g')[i], hands=HANDS['wave'], gaze=(0, -1))
    snow(c, q.tg, 40) if q.kw['who'] == 'K' else None; finish(c, .35)

# ---------------------------------------------------------------- pie / share as a sliced cake on a market table
@sc(pos=[(960, 560)], z=1.12, snd='thunk')
def pie(c, q):
    room(c, '#f3cdb8', '#8a5a3c', 820, '#ebbfa8'); cam(c, 1); EL(c, 960, 850, 640, 90, '#ffffff', 7); u = q.e(0); f = q.kw['frac']; col = q.kw.get('col', '#3a66ad'); o = 1 - smooth(u / .5) if u > 0 else 1; sl = 130 * sp(u, 1.8, 6) if u > 0 else 0
    def wedge(a0, a1, dx, col, top):
        cx, cy, rx, ry, h = 960 + dx, 620, 430, 150, 200; A = np.linspace(a0, a1, 40); P = [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in A]
        low = [(x, y + h) for x, y in P]; fr = [p for p, a in zip(P, A) if math.sin(a) >= -.02]
        PG(c, [(cx, cy)] + [(cx, cy + h)] + [low[0], P[0]], '#f4e3c0', 5); PG(c, [(cx, cy), (cx, cy + h), low[-1], P[-1]], '#f4e3c0', 5)
        if fr: PG(c, fr + [(x, y + h) for x, y in fr[::-1]], col, 6); m = len(fr); c.new_path(); [(c.line_to if i else c.move_to)(x, y + h * .5) for i, (x, y) in enumerate(fr)]; c.set_source_rgb(*rgb('#fff6e0')); c.set_line_width(26); c.stroke()
        PG(c, [(cx, cy)] + P, top, 6)
    wedge(math.pi * .5 + .001, math.pi * .5 + TAU * (1 - f), -sl * .3, '#d88a5a', '#f2b98a'); wedge(-math.pi * 2 * f + math.pi * .5, math.pi * .5, sl * .8, col, '#fff4dc' if not u > 0 else '#ffe9a8')
    if u > 0: plate(c, 1440, 560, str(int(f * 100)) + '%', u - .15, 150, '#f4d35e', rot=.05); plate(c, 1440, 760, q.kw['lab'], u - .3, 70, col, (1, 1, 1))
    else:
        for i in range(5): LN(c, 820 + i * 70, 560 - 8 * (i % 2), 820 + i * 70, 500, lw=14, col=('#e0463a', '#3b82c4')[i % 2]); glow(c, 820 + i * 70, 482, 40, rgb('#ffd27a'), .9)
    R(c, 960 - 560, 110, 1120, 120, 16, '#fffdf4', 7); text(c, q.kw['title'], 960, 194, 78, INK)
    if q.kw.get('extra') == 'film': pop(c, q.e(1), 400, 480, i_film, 2.0, -.1); plate(c, 400, 680, 'BLACKBERRY BABES', q.e(1) - .2, 54, '#d8487a', (1, 1, 1))
    finish(c, .35)

@sc(foc=dict(K=(690, 560, 1.6), Y=(1230, 560, 1.6)), snd='boom')
def spot(c, q):
    cam(c, .8); FB(c, -500, -400, W + 1000, 2000, '#14121f'); 
    for x in (690, 1230):
        c.new_path(); poly(c, [(960 + (x - 960) * .3 - 40, -100), (960 + (x - 960) * .3 + 40, -100), (x + 290, 960), (x - 290, 960)]); fill(c, rgb('#fff0c0'), .20 if q.e(0) > 0 else .08); EL(c, x, 930, 290, 60, '#5a5470', 0.1)
    cam(c, 1); brick(c, q, 690, 930, 1.35, brow=-.6, smile=-.2, squash=wobble(q.e(0), .1)); berry(c, q, 1230, 930, 1.35, brow=.7 if q.li(1) > 0 else 0, smile=-.4, squash=wobble(q.li(1), .06)); dust(c, q.tg, 300, 0, 1300, 900, 50); finish(c, .5)

# ---------------------------------------------------------------- keynote stage
@sc(pos=[(960, 560), (1060, 500), (960, 600)], foc=dict(X=(1100, 520, 1.3)), z=1.3, snd='swoosh')
def stage(c, q):
    cam(c, .7); vgrad(c, -500, -400, W + 1000, 2000, rgb('#0d1430'), rgb('#27356e')); lab(c, q) ; cam(c, .7)
    R(c, 470, 90, 980, 500, 10, '#0a0d1c', 8); glow(c, 960, 330, 700, rgb('#6f8cff'), .35); u = max(q.e(1), q.e(0)) if len(q.kw.get('_w', [])) > 1 else q.e(0)
    if u <= 0 and not q.kw.get('label'): text(c, 'WHO DID THIS?', 960, 400, 130, rgb('#f4d35e'), a=ease(q.t / .5))
    if u > 0: text(c, 'ONE MORE PHONE' if len(q.kw['_w']) > 1 else 'iPHONE', 960, 250, 110, (1, 1, 1), a=ease(u / .4))
    cam(c, 1); c.new_path(); c.rectangle(-400, 820, W + 800, 500); fs(c, rgb('#2b2444'), 8); two = len(q.kw['_w']) > 1
    for x in (500, 1420): c.new_path(); poly(c, [(x, -200), (x + 60, -200), (1150, 830), (800, 830)]); fill(c, rgb('#dfe8ff'), .10)
    if two:
        x = lerp(300, 780, ease(q.e(0) / 1.0 + .2)) if q.e(0) > -1 else 200; man(c, q, x, 840, 1.25, 'jobs', hands=HANDS['up'] if 0 < q.e(1) < 1.6 else HANDS['point'] if q.e(1) > 0 else HANDS['rest'], walk=1 if x < 770 else 0, turn=.35, smile=.5)
    if u > 0: slab(c, q, 1130 if two else 960, 840 - 60 * (1 - sp(u, 1.6, 5)), 1.25, PH['wave'] if q.li(2) > 0 else PH['hips'], squash=wobble(u, .14)); glow(c, 1130 if two else 960, 620, 420, rgb('#ffd0f0'), .3)
    cam(c, 1.12)
    for i in range(16): C(c, 60 + i * 122, 1050 - 18 * abs(math.sin(q.tg * 2 + i)), 62, '#12101c', 0.1)
    for i in range(5): (lambda k: glow(c, 200 + (i * 389) % 1600, 940, 130, (1, 1, 1), .9) if k < .07 else None)((q.tg * 1.1 + i * .31) % 1)
    finish(c, .45)

@sc(pos=[(960, 560), (1250, 420), (1400, 400), (1400, 400), (1420, 340)], z=1.12, snd='swoosh')
def rise(c, q):
    sky(c, '#2c4f8a', '#f2b98a', None, q.t, 3); cam(c, .8); [(c.new_path(), c.rectangle(-200 + i * 190, 760 - (i * 83) % 260, 150, 900), fs(c, rgb(('#3d4f78', '#4a5f8c')[i % 2]), 5), city_windows(c, -200 + i * 190, 760 - (i * 83) % 260, 150, 600, i)) for i in range(13)]; cam(c, 1); c.new_path(); c.rectangle(-400, 940, W + 800, 500); fs(c, rgb('#5a5470'), 7)
    n = 9; k = clamp((q.t + .2) / (q.T * .72)); B = [1, 1.3, 1.8, 2.5, 3.5, 4.8, 6.0, 7.2, 8.0]
    for i in range(n):
        u = k * n - i; h = 70 * B[i] * clamp(u) if u > 0 else 0; x = 260 + i * 165
        if h > 2: R(c, x, 940 - h, 128, h, 6, '#7a5fb0' if i < n - 1 else '#f0b23a', 6)
    for i, s in ((0, q.kw['a']), (n - 1, q.kw['b'])): text(c, s, 324 + i * 165, 1010, 64, (1, 1, 1))
    j = min(n - 1, int(k * n)); u = k * n - j; hx = 324 + j * 165; hy = 940 - 70 * B[j] * clamp(u); berry(c, q, hx, hy, .62, PH['up'], smile=.9, walk=.5 * (k < 1), squash=.04 * math.sin(q.tg * 9) * (k < 1))
    plate(c, 324, 800, q.kw['va'] + ' USERS', q.t - .3, 50); plate(c, 1420, 160, q.kw['vb'] + ' USERS', q.e(len(q.kw['_w']) - 1), 84)
    if q.kw.get('flags'):
        for i, (s, cl) in enumerate((('NIGERIA', '#4f9a5c'), ('INDONESIA', '#d8453a'), ('SOUTH AFRICA', '#e0a63a'))): plate(c, 350 + i * 60, 230 + i * 150, s, q.e(1 + i), 66, cl, (1, 1, 1), -.03)
    if not q.kw.get('flags') and q.e(1) > -3: pop(c, q.e(0) + .1, 330, 500, mini('X'), 1.2); 
    finish(c, .35)

@sc(pos=[(960, 600), (960, 600), (960, 560)], z=1.1, snd='pop2')
def wallpeek(c, q):
    room(c, '#8fb7a6', '#70503a', 830, '#84ab9a'); cam(c, 1); a, b, t_ = q.e(0), q.e(1), q.e(2); a0 = q.t - .5
    R(c, 170, 260, 620, 570, 10, '#dfe9ee', 7); R(c, 1130, 260, 620, 570, 10, '#dfe9ee', 7)
    for x, h, w in ((480, brick, 'K'), (1440, berry, 'Y')): h(c, q, x, 870, 1.15 * max(.01, sp(a0)), PH['up'] if b > 0 else PH['hips'] if a > 0 else PH['rest'], smile=.8 if a > 0 else -.2, lid=0 if a > 0 else .6, squash=wobble(b, .1))
    for i in range(10):
        if b > 0:
            for x in (480, 1440): yy = 200 + ((b * 380 + i * 97) % 640); (lambda: pop(c, 1, x - 260 + (i * 61) % 520, yy, i_coin, .45, i))()
    if t_ > 0: pop(c, t_, 960, 430, i_mast, .95); pop(c, t_ - .2, 960, 720, lambda c: (PG(c, [(-96, 10), (-60, -46), (40, -46), (80, 10)], '#e0564a', 6), R(c, -120, 4, 240, 52, 18, '#e0564a', 6), [C(c, x, 58, 24, '#26262c', 6) for x in (-66, 66)]), 1.1)
    plate(c, 960, 150, 'BOTH ALIVE', a, 90, '#58b06a', (1, 1, 1)) if t_ <= 0 else plate(c, 960, 150, 'YOU USED ONE TODAY?', t_, 80); finish(c, .35)

@sc(snd='boom')
def chapter(c, q):
    cam(c, 1); FB(c, -300, -300, W + 600, H + 600, '#0e0c12'); k = ease(q.t / .5); n = q.kw['n']; text(c, 'PART ' + str(n), 960, 400, 60, rgb('#f4d35e'), a=k)
    s = q.kw['title']; m = int(len(s) * clamp((q.t - .15) / .8) + .99); w = text_width(c, s, 130); text(c, s[:m], 960 - w / 2, 580, 130, (1, 1, 1), align='l')
    LN(c, 960 - 330 * k, 660, 960 + 330 * k, 660, lw=5, col='#f4d35e')
    with at(c, 960 - 60, 800, .8, wobble(q.t, .3)): mini('K')(c)
    with at(c, 960 + 60, 800, .8, -wobble(q.t, .3)): mini('Y')(c)

@sc(snd='thunk')
def card(c, q): l = q.lines[0]; word_card(c, q.tg, q.words(0), punch=q.kw.get('punch'), size=104)

# ================================================================================ chapter 1
@sc(pos=[(960, 640), (1420, 640)], z=1.15, snd='pop2')
def mill(c, q):
    sky(c, '#9cc4dc', '#f5e6cc', (1560, 220), q.t, 4); cam(c, .7); [PG(c, [(x - 70, 700), (x, 360 - (x * 7) % 90), (x + 70, 700)], ('#3f6f5a', '#4b7f66')[i % 2], 5) for i, x in enumerate(range(-300, 2300, 105))]; cam(c, 1); c.new_path(); c.rectangle(-500, 690, W + 1000, 700); fs(c, rgb('#eef4f4'), 7)
    c.new_path(); c.move_to(-400, 860); c.curve_to(500, 800, 1300, 960, 2400, 850); c.line_to(2400, 1400); c.line_to(-400, 1400); c.close_path(); fs(c, rgb('#5a9fc4'), 7)
    for i in range(14): x = (i * 190 + q.tg * 130) % 2500 - 300; LN(c, x, 930 + (i % 4) * 36, x + 80, 936 + (i % 4) * 36, lw=5, col='#d6eef8', a=.8)
    R(c, 560, 420, 560, 400, 6, '#b5563c', 8); PG(c, [(520, 425), (840, 250), (1160, 425)], '#5a3a30', 8); R(c, 980, 180, 70, 190, 4, '#9c4a36', 7); steam(c, q.tg, 1015, 180, 1.6); [cloud(c, 1015 + 60 * j + q.t * 14, 90 - j * 46, .5 + .2 * j, .5) for j in range(3)]
    for i in range(3): R(c, 620 + i * 160, 520, 90, 110, 4, '#ffdf9a', 6); LN(c, 665 + i * 160, 520, 665 + i * 160, 630, lw=5)
    with at(c, 520, 800, 1, q.tg * 1.1):
        C(c, 0, 0, 170, '#8a5f3a', 8); C(c, 0, 0, 120, '#5a9fc4', 6); [(LN(c, 0, 0, 170 * math.cos(a), 170 * math.sin(a), lw=14), LN(c, 0, 0, 170 * math.cos(a), 170 * math.sin(a), lw=7, col='#a5764a')) for a in np.arange(8) * TAU / 8]; C(c, 0, 0, 24, '#4a3324', 5)
    if q.kw.get('sign'): u = q.e(0); LN(c, 1440, 560, 1440, 860, lw=16); LN(c, 1440, 560, 1440, 860, lw=8, col='#8a5f3a'); plate(c, 1440, 560, 'NOKIA', u, 120, '#fffdf4', rgb('#2c5aa0')); text(c, '(a town)', 1440, 690, 52, INK, a=clamp(u * 2 - 1)) if u > 0 else None
    else:
        man(c, q, 1330, 900, 1.15, dict(skin='#f2cda8', hair='#6b4a30', style='short', jacket='#3a3a44', hat=None, beard='full'), hands=HANDS['point'], turn=-.4); lower = 0
        for i in range(6):
            u = q.e(1) - i * .12
            if u > 0: x = 1160 + u * 260 * (1 if u < 1.6 else 0) + (416 if u >= 1.6 else 0); R(c, min(1620, 1150 + u * 300), 760 - i * 9, 150, 14, 2, '#fffdf4', 4)
    lab(c, q); snow(c, q.tg, 70); finish(c, .35)

@sc(snd='thunk')
def row(c, q):
    room(c, '#f2d58a', '#7f5a3f', 800, '#e8c977'); cam(c, 1); R(c, 560, 60, 800, 110, 14, '#2c5aa0', 7); text(c, 'NOKIA SINCE 1865', 960, 142, 82, (1, 1, 1))
    for i, n in enumerate(q.kw['items']):
        x = 250 + i * 355; R(c, x - 115, 720, 230, 320, 8, '#fbf7ee', 7); u = q.e(i)
        if u > 0: yy = 625 - 700 * (1 - ease_in(u / .22)) if u < .22 else 625 - abs(wobble(u - .22, 40, 1.9, 6)); glow(c, x, 600, 230, rgb('#fff6d0'), .7); [c.save(), c.translate(x, yy), c.scale(1.5, 1.5), ICON[n](c), c.restore()]; text(c, ('PAPER', 'BOOTS', 'TYRES', 'CABLES', 'TVs')[i], x, 850, 62, INK)
    finish(c)

@sc(pos=[(700, 560), (1200, 560), (1200, 560)], z=1.1, snd='pop2')
def figure(c, q):
    """a real person or a type, as a labelled caricature beside one prop or one short real quote"""
    nm = q.kw['name']; hue = {'laz': ('#37506e', '#2f4560'), 'balsillie': ('#7a4a4a', '#6d4141'), 'ollila': ('#4b7f8a', '#43727c'), 'elop': ('#5f6f8a', '#55647e'), 'eng': ('#7f8f5a', '#748350')}.get(q.kw['look'], ('#6d8f8a', '#648480'))
    room(c, hue[0], '#5a4032', 840, hue[1]); window(c, 1240, 130, 460, 340, False, len(nm)) if not q.kw.get('quote') else None; plant(c, 250, 850, 1.3); cam(c, 1); run = q.kw.get('run') and q.e(2) > 0
    u = q.t; x = lerp(380, 640, ease(u / .6)); tk = q.tg * 1.0; sayw = q.kw.get('quote') and q.ev(q.kw['qw']) > -.2
    man(c, q, x, 1030, 1.95, q.kw['look'], hands=pose(q.tg, [(-9, 'rest'), (q.ts(0) if q.e(0) > -50 else 1e9, 'point'), (q.ts(1) if q.e(1) > -50 else 1e9, 'shrug')]), walk=1 if u < .5 or run else 0, turn=.3, smile=.15, brow=-.4 if sayw else 0, sweat=q.e(2) if run else 0)
    if q.kw.get('year'): calendar(c, 1420 if q.kw.get('quote') else 330, 250, 'YEAR', q.kw['year'], 1.35)
    p = q.kw.get('prop')
    if p: pu = q.e(1) if p != 'slab' else q.e(0); pop(c, pu, 1180, 700, ICON.get(p, i_memo), 3.0); R(c, 1010, 900, 340, 130, 8, '#8a5a35', 7) if pu > 0 else None
    if q.kw.get('quote'):
        e = q.ev(q.kw['qw']) + .35
        if e > 0:
            L_ = q.kw['quote']; k = sp(e); hh = 130 + 130 * len(L_)
            with at(c, 1290, 600, max(.01, k), wobble(e, .05)): R(c, -440, -hh / 2, 880, hh, 40, '#fffdf4', 8); PG(c, [(-430, 30), (-540, 70), (-430, 90)], '#fffdf4', 8); FB(c, -436, 34, 16, 52, '#fffdf4'); [text(c, s, 0, (i - (len(L_) - 1) / 2) * 120 + 38, 104, INK) for i, s in enumerate(L_)]
    cam(c, 1.1); finish(c, .42); lower_label(c, nm, ease((q.t - .3) / .4) * (1 - smooth((q.t - 4.4) / .4)))

@sc(pos=[(960, 560), (500, 640), (860, 640), (1230, 640)], z=1.08, snd='thunk')
def yard(c, q):
    sky(c, '#6fb3e0', '#eaf4e0', (300, 200), q.t, 3); cam(c, .8); [PG(c, [(x - 60, 640), (x, 400), (x + 60, 640)], '#4b8b66', 5) for x in range(-200, 2200, 170)]; cam(c, 1); c.new_path(); c.rectangle(-500, 630, W + 1000, 900); fs(c, rgb('#8fbf6a'), 7)
    R(c, 560, 110, 800, 120, 12, '#e0463a', 7); text(c, 'EVERYTHING MUST GO', 960, 198, 86, (1, 1, 1)); LN(c, 600, 230, 600, 640, lw=12); LN(c, 1320, 230, 1320, 640, lw=12)
    R(c, 270, 800, 1150, 50, 8, '#a5764a', 7); [R(c, x, 850, 26, 190, 2, '#8a5f3a', 6) for x in (320, 1340)]
    for i, (n, x) in enumerate((('boot', 480), ('cable', 840), ('tv', 1190))):
        u = q.e(1 + i); d = ease_in((u - .55) / .5) if u > .55 else 0
        with at(c, x - 1500 * d, 690 - 90 * math.sin(d * 3), 1.45, -1.2 * d): ICON[n](c); (stamp(c, 0, 0, 'SOLD', u / .22, size=70) if u > 0 else None)
    u = q.e(0); g = glow(c, 1650, 720, 330, rgb('#fff6c0'), .8) if u > 0 else None; R(c, 1560, 830, 190, 210, 8, '#fbf7ee', 7); brick(c, q, 1655, 840, .82, PH['hips'] if u < 0 else PH['up'], smile=.7, squash=wobble(u, .1)); plate(c, 1655, 420, 'NOT FOR SALE', u, 56)
    man(c, q, 150, 1060, 1.3, 'lady', hands=HANDS['point'], turn=.5, smile=.5); finish(c, .32)

@sc(pos=[(960, 560), (760, 600), (1080, 600)], z=1.12, snd='thunk')
def border(c, q):
    sky(c, '#8ec7ea', '#f4ecd0', (1500, 200), q.t, 3); cam(c, .8); PG(c, [(-400, 760), (200, 480), (700, 700), (1300, 430), (2400, 760)], '#7fae86', 5); cam(c, 1); c.new_path(); c.rectangle(-500, 740, W + 1000, 900); fs(c, rgb('#c9b48a'), 7); R(c, -500, 850, W + 1000, 130, 2, '#6b6f78', 6)
    R(c, 1100, 400, 280, 440, 8, '#f2efe6', 8); PG(c, [(1070, 405), (1240, 300), (1410, 405)], '#3b6ea5', 8); text(c, 'BORDER', 1240, 382, 54, (1, 1, 1)); R(c, 1150, 470, 180, 130, 6, '#9fd0e8', 6); man(c, q, 1240, 760, .95, 'man2', hands=HANDS['stop'], turn=-.4) if q.e(2) < 0 else man(c, q, 1240, 760, .95, 'man2', hands=HANDS['wave'], turn=-.4, smile=.8)
    c.save(); c.rectangle(1100, 600, 280, 240); c.clip(); R(c, 1100, 600, 280, 240, 4, '#f2efe6', 8); c.restore(); op = S_(q.e(2) - .3, .5) if q.e(2) > 0 else 0; C(c, 1080, 800, 26, '#4a4f58', 6)
    with at(c, 1080, 800, 1, -1.25 * op): R(c, -520, -14, 520, 28, 6, '#ffffff', 6); [FB(c, -500 + k * 100, -11, 50, 22, '#e0463a') for k in range(5)]
    x = keys(q.t, [(0, 180), (1.6, 480, ease)]) + (1500 * ease_in((q.e(2) - .7) / 1.8) if q.e(2) > .7 else 0); ok = q.e(2) > 0; brick(c, q, x, 960, 1.15, PH['up'] if ok else PH['rest'], walk=1 if q.t < 1.5 or q.e(2) > .7 else 0, brow=-1 if not ok else .1, smile=.9 if ok else -.5, sweat=0, turn=.3)
    if 0 < q.e(1) and not ok: pop(c, q.e(1), x, 420, lambda c: (R(c, -90, -56, 180, 112, 16, '#ffffff', 6), text(c, 'NO', 0, 24, 88, rgb('#d8453a'))), 1.2)
    plate(c, 520, 230, 'GSM', q.e(0), 140, '#3b6ea5', (1, 1, 1)); pop(c, q.e(2), x + 190, 560, lambda c: (R(c, -50, -70, 100, 140, 8, '#7a1f2b', 6), C(c, 0, -10, 26, '#e8c14a', 4), text(c, 'GSM', 0, 52, 38, rgb('#e8c14a'))), 1.1); finish(c, .32)

@sc(pos=[(960, 600), (1100, 560), (1200, 560)], z=1.12, snd='swoosh')
def race(c, q):
    sky(c, '#5fb0e6', '#dff0f4', None, q.t, 3); cam(c, .85); R(c, -400, 330, W + 800, 270, 4, '#8a93a5', 7); crowd(c, -100, 400, 2100, 3, 34, .30, 4, jump=.5); cam(c, 1); c.new_path(); c.rectangle(-500, 600, W + 1000, 900); fs(c, rgb('#d8694a'), 7)
    for i in range(4): LN(c, -500, 640 + i * 130, W + 500, 640 + i * 130, lw=6, col='#ffffff')
    for i in range(12): x = (i * 260 - q.tg * 900) % 3000 - 500; LN(c, x, 690 + (i % 3) * 130, x + 120, 690 + (i % 3) * 130, lw=5, col='#ffffff', a=.35)
    lose = q.kw.get('lose'); me = q.kw['who']; n = len(q.kw['_w']); turn_ = q.e(1); g = S_(turn_ + .6, 1.1) if turn_ > -50 else 0; xa = lerp(680, 1240, g) if not lose else lerp(1240, 640, g); xb = lerp(1180, 660, g) if not lose else lerp(560, 1330, g)
    foe = (lambda: slab(c, q, xb, 830, 1.05, PH['up'], walk=1, lean=.12, gaze=(1, 0))) if lose else (lambda: man(c, q, xb, 830, 1.25, dict(skin='#f2c9a0', hair='#2a1d16', jacket=None, shirt='#3a3f4a'), hands=HANDS['hips'], walk=1, lean=.14, turn=.5, brow=-.6, sweat=q.t if g > .3 else 0))
    foe(); HERO[me](c, q, xa, 945, 1.12, PH['hips'] if not lose else PH['rest'], walk=1.1, lean=.14, gaze=(1, 0) if not lose else (.9, -.3), smile=.8 if not lose or g < .3 else -.6, brow=-.9 if lose and g > .3 else .2, sweat=q.t if lose and g > .3 else 0, turn=.3)
    plate(c, xb, 345, q.kw['b'], q.t - .2, 56, '#26262c', (1, 1, 1)); plate(c, xa, 1000, q.kw['a'], q.t - .3, 56, '#f4d35e')
    if q.kw.get('pb'): plate(c, 480, 190, q.kw['a'] + '  ' + (q.kw['pa'] if g < .5 or me == 'Y' else q.kw['pb']), q.t - .5 if me == 'K' else q.e(2), 80, '#e0463a' if g > .5 else '#58b06a', (1, 1, 1)); plate(c, 1440, 170, 'ANDROID  ' + q.kw['pb'], q.e(2) - .2, 80, '#4fae8a', (1, 1, 1)) if me == 'Y' else None
    if not lose and q.e(2) > 0:
        u = q.e(2); [c.save(), c.translate(xa, 555 - 500 * (1 - ease_in(u / .25)) if u < .25 else 555 - 8 * math.sin(q.tg * 18)), c.scale(1.1, 1.1), i_crown(c), c.restore()]; plate(c, 960, 170, 'WORLD NUMBER ONE', u - .2, 90)
    finish(c, .3)

@sc(pos=[(960, 600), (1300, 660)], z=1.12, snd='boom')
def droptest(c, q):
    room(c, '#c9d6e2', '#8a8f98', 900, '#bccbd8', False); cam(c, 1)
    for i in range(6, -1, -1): R(c, -500, 330 + i * 85, 830 + i * 150, 800, 3, ('#d9b48a', '#cfa87c')[i % 2], 6)
    u = q.e(0); d = clamp(u / 1.5) if u > 0 else 0; n = d * 6; i = int(n); f = n - i; x = 250 + n * 150; y = 330 + i * 85 + (85 * f * f) - 95 * math.sin(f * math.pi) if d < 1 else 925; d1 = d >= 1
    if d < 1: 
        with at(c, x, y - 120, .8, n * 2.4): brick(c, q, 0, 180, 1, PH['up'], legs=False, mouth=.8, brow=-1, scar=0)
    else:
        k = q.t - (q.t - u) - 1.5; k = u - 1.5; brick(c, q, 1300, 1000, 1.0, PH['rest'] if q.e(1) < 0 else PH['wave'], squash=wobble(k, .25), smile=.8, gaze=(-.8, -.3), scar=0)
        for a in (-1.1, -.5, .2, .9, 1.6, 2.4, 3.2): LN(c, 1300, 1010, 1300 + math.cos(a) * 190, 1010 + abs(math.sin(a)) * 60, lw=6); LN(c, 1300 + math.cos(a) * 120, 1010 + abs(math.sin(a)) * 40, 1300 + math.cos(a + .3) * 200, 1012 + abs(math.sin(a + .3)) * 60, lw=4)
        plate(c, 1300, 1060, '', -1)
    if q.e(1) > 0: plate(c, 560, 250, 'SORRY, STAIRS', q.e(1), 90, '#fffdf4')
    man(c, q, 1680, 985, 1.4, 'm', hands=HANDS['facepalm'] if 0 < u < 1.4 else HANDS['rest'] if u < 0 else HANDS['shrug'], turn=-.5, brow=-.8 if u > 0 else 0, gaze=(-.9, 0)); finish(c)

@sc(flat=True, snd='thunk')
def warehouse(c, q):
    sl = q.kw.get('slabs'); vgrad(c, 0, 0, W, H, rgb('#3c4658'), rgb('#6f7f95')); T = q.T; p = P3((keys(q.t, [(0, 1.2), (T, -1.5)]), keys(q.t, [(0, 1.5), (T * .5, 3), (T, 9)]), -6 + q.t * 2.2), yaw=-.08 * math.sin(q.t * .4), pitch=keys(q.t, [(0, 0), (T * .5, -.05), (T, -.26)]), f=.9, fog='#59677c', fog_far=110); p.floor('#8a8278')
    for j in range(16):
        for sd in (-1, 1):
            for lv in range(4): p.box(sd * 5.4, lv * 1.75, j * 6, 2.6, .14, 5.2, '#c8642f', 2); [p.box(sd * 5.4, lv * 1.75 + .14, j * 6 - 1.7 + k * 1.7, 2.1, 1.25, 1.35, (('#d9b07a', '#cfa46c') if not sl else ('#e9ecf2', '#dfe3ea'))[(k + lv + j) % 2], 1.6) for k in range(3)]
            for dz in (-2.6, 2.6): p.box(sd * 4.1, 0, j * 6 + dz, .16, 7.4, .16, '#3b5f9a', 2)
        if j % 2 == 0 and j < 14: p.sprite((-1.6 if j % 4 else 1.6), 0, j * 6 + 2, (lambda c: (c.translate(0, -150), c.scale(2, 2), mini('X' if sl else 'K')(c))), 2.3)
    p.flush(c); screen(c)
    if sl: plate(c, 620, 250, '45 OF EVERY 100 PHONES', q.e(0), 84, '#f4d35e'); plate(c, 620, 400, 'SAMSUNG + APPLE', q.e(0) - .35, 64, '#26262c', (1, 1, 1)); plate(c, 1500, 560, '50 MILLION PARTS?|RIGHT AWAY, SIR', q.e(1), 64, '#58b06a', (1, 1, 1)); plate(c, 1500, 820, '50 THOUSAND?|PLEASE HOLD', q.e(2), 64, '#e0463a', (1, 1, 1))
    else:
        plate(c, 960, 240, 'NOKIA 1100: 250 MILLION', q.e(1), 100); plate(c, 960, 420, 'iPHONE 6: 222 MILLION', q.e(2), 84, '#e9ecf2')
        if q.e(0) > 0: glow(c, 960, 640, 620 * sp(q.e(0)), rgb('#fff2b0'), .5 * math.exp(-q.e(0) * .5))
    finish(c, .5)

@sc(pos=[(760, 560), (1300, 440), (1300, 700)], z=1.1, snd='thunk')
def finland(c, q):
    sky(c, '#5a8fc4', '#e8f2f6', None, q.t, 4); cam(c, 1); P, f = country(FI, 480, .48); c.new_path()
    with at(c, 520, 560, max(.01, sp(q.t + .1))): PG(c, P, '#f4f8fb', 9); c.save(); poly(c, P); c.clip(); FB(c, -70, -600, 90, 1300, '#3b6ec4'); FB(c, -400, 60, 900, 90, '#3b6ec4'); c.restore(); c.new_path(); poly(c, P); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); 
    text(c, 'FINLAND', 820, 1000, 84, INK); brick(c, q, 560, 740, .95, PH['up'] if q.e(1) > 0 else PH['hips'], smile=.8, squash=wobble(q.e(1), .1) + wobble(q.e(2), .08))
    for i, (big, sm, e) in enumerate((('4%', 'OF THE WHOLE ECONOMY', q.e(1)), ('1/4', 'OF ALL COMPANY TAX', q.e(2)))):
        if e > 0: yy = 330 + i * 370; R(c, 960, yy - 150, 860 * sp(e), 290, 20, '#fffdf4', 8); text(c, big, 1180, yy + 60, 200, rgb('#2c5aa0')); text(c, sm.split(' ')[0] + ' ' + sm.split(' ')[1], 1550, yy - 10, 62, INK); text(c, ' '.join(sm.split(' ')[2:]), 1550, yy + 66, 62, INK)
    finish(c, .32)

@sc(flat=True, snd='thunk')
def street3d(c, q):
    bad = S_(q.e(1), .8) if q.e(1) > 0 else 0; vgrad(c, 0, 0, W, H, tuple(lerp(a, b, bad) for a, b in zip(rgb('#6fb3e0'), rgb('#59606e'))), tuple(lerp(a, b, bad) for a, b in zip(rgb('#f2ecd8'), rgb('#9aa0aa')))); z = -13 + q.t * 1.1; p = P3((-1.6 + q.t * .25, 2.6, z), yaw=.10 - .02 * q.t, pitch=-.02, f=.95, fog='#dfe6ea' if not bad else '#9aa0aa', fog_far=100); p.floor('#b98f62')
    for i in range(9):
        for sd in (-1, 1):
            if sd > 0 and i == 1: continue
            col = ('#e2a15a', '#7fb0a0', '#c97a6a', '#d8c27a', '#8a9fc4')[(i * 2 + (sd > 0)) % 5]; zz = i * 6.4; p.box(sd * 7.6, 0, zz, 5, 3.6, 5.4, col); p.box(sd * 5.0, 2.5, zz, .9, .16, 5.2, ('#c8463c', '#3b7f77')[i % 2]); p.box(sd * 5.05, 0, zz, .1, 2.2, 1.8, '#4a3a30'); p.box(sd * 7.6, 3.6, zz, 5.4, .25, 5.8, '#7a4a38')
    p.box(8.2, 0, 6.4, 6.2, 9, 6, '#2c5aa0', 4, windows=(4, 5, '#ffe9a8' if bad < .5 else '#3a4558')); p.box(5.0, 3, 6.4, .5, 1.4, 5.8, '#f4d35e'); p.label('NOKIA', (4.72, 3.35, 8.6), (0, 0, -1), (0, 1, 0), 1.7, INK)
    for i in range(6): p.sprite(-3.2 + (i % 3) * 2.2, 0, 3 + i * 4.5, (lambda c, i=i: actor(c, 0, 0, 1, LOOKS[('boy', 'girl', 'g', 'lady', 'ada', 'm')[i]], HANDS['rest' if not bad else 'facepalm'], walk=1 - bad, brow=-bad, turn=.4 if i % 2 else -.4)), 1.75)
    p.flush(c); rain(c, q.tg, int(160 * bad)) if bad > .05 else None; screen(c); plate(c, 620, 220, 'PAYS 1/4 OF ALL THE BILLS', q.e(0), 84); finish(c, .4)

@sc(pos=[(960, 520), (960, 560), (1300, 640)], z=1.15, snd='pop2')
def inside(c, q):
    cam(c, .7); vgrad(c, -500, -400, W + 1000, 2000, rgb('#0f2a2e'), rgb('#1d4a44')); [LN(c, -300, i * 90, W + 300, i * 90, lw=3, col='#3f8f7a', a=.35) for i in range(-3, 18)]; [C(c, (i * 331) % 2100 - 60, 45 + (i * 180) % 1080, 8, '#8fe0b8', 2) for i in range(26)]; cam(c, 1)
    R(c, 560, 120, 800, 860, 90, '#26406e', 10); R(c, 610, 190, 700, 720, 40, '#12302c', 7)
    for i in range(6): LN(c, 640, 260 + i * 110, 1280, 260 + i * 110, lw=8, col='#2f7f66'); C(c, 700 + (i * 190 + q.tg * 260) % 560, 260 + i * 110, 13, '#f4d35e', 3)
    u = q.e(0) + .3; sm = 1 - .25 * S_(q.e(1), .5) if q.e(1) > 0 else 1
    if u > 0:
        with at(c, 960, 560, 1.5 * sp(u) * sm, .03 * math.sin(q.tg * 2)):
            for a in range(8): c.new_path(); c.arc(math.cos(a * TAU / 8) * 92, math.sin(a * TAU / 8) * 66, 58, 0, TAU); fs(c, rgb('#f0a0a8'), 6)
            EL(c, 0, 0, 118, 92, '#f0a0a8', .1); face(c, 0, 4, 84, blink=blinking(q.tg, 1), gaze=(math.sin(q.tg) * .5, 0), brow=-.3 if q.e(1) > 0 else .1, smile=.5, skin='#f0a0a8'); R(c, -26, -152, 52, 34, 6, '#8a8f98', 5)
        plate(c, 960, 860, q.kw['name'], u - .3, 92)
    if q.e(1) > 0: plate(c, 380, 420, 'SMALL|SCREEN', q.e(1), 66, '#9fd0e8'); plate(c, 1560, 420, 'LITTLE|MEMORY', q.e(1) - .5, 66, '#9fd0e8')
    if q.e(2) > 0: plate(c, 1560, 760, 'REMEMBER ME', q.e(2), 66, '#e0463a', (1, 1, 1), .06)
    finish(c, .5)

# ================================================================================ chapter 2
@sc(pos=[(960, 600), (700, 640), (1240, 560)], z=1.1, snd='pop2')
def snowtown(c, q):
    sky(c, '#7a9fc9', '#f1e8ee', (420, 230), q.t, 3); cam(c, .75); [(c.new_path(), c.rectangle(-300 + i * 170, 620 - (i * 71) % 130, 140, 600), fs(c, rgb(('#a8b7cc', '#97a8c0')[i % 2]), 5)) for i in range(16)]; cam(c, 1); c.new_path(); c.rectangle(-500, 780, W + 1000, 800); fs(c, rgb('#f4f8fb'), 7)
    R(c, 1010, 360, 620, 470, 6, '#c98a5a', 8); PG(c, [(970, 365), (1320, 220), (1670, 365)], '#f8fbff', 8); R(c, 1260, 610, 130, 220, 4, '#5a3a28', 7); [R(c, x, 480, 120, 100, 4, '#ffdf9a', 6) for x in (1080, 1450)]
    plate(c, 1320, 430, 'RESEARCH IN MOTION', q.e(2) if not q.kw.get('argue') else 9, 56, '#26262c', (1, 1, 1)); ar = q.kw.get('argue'); sh = ar and q.e(0) > 0
    man(c, q, 560, 1000, 1.45, 'laz' if ar else dict(skin='#f2cda8', hair='#4a3a30', style='slick', jacket='#5a7f5a', shirt='#e8e4da'), hands=HANDS['point'] if sh and (q.tg * 2) % 2 < 1 else HANDS['rest'] if not ar else HANDS['shrug'], turn=.4, mouth=.6 * abs(math.sin(q.tg * 13)) if sh else 0, brow=.8 if ar else 0, smile=.5 if not ar else -.3)
    man(c, q, 860, 1000, 1.45, 'balsillie' if ar else dict(skin='#f2c9a0', hair='#8a5a30', style='curly', jacket='#b5653a', glasses=True), hands=HANDS['stop'] if sh and (q.tg * 2 + .7) % 2 < 1 else HANDS['rest'], turn=-.4, flip=0 if False else None, mouth=.6 * abs(math.sin(q.tg * 11 + 1)) if sh else 0, brow=.8 if ar else 0, smile=.5 if not ar else -.3) if False else None
    man(c, q, 880, 1000, 1.45, 'balsillie' if ar else dict(skin='#f2c9a0', hair='#8a5a30', style='curly', jacket='#b5653a', glasses=True), hands=HANDS['up'] if sh and (q.tg * 2 + .7) % 2 < 1 else HANDS['hips'], turn=-.4, mouth=.6 * abs(math.sin(q.tg * 11 + 1)) if sh else 0, brow=.8 if ar else 0, smile=.5 if not ar else -.3)
    if sh:
        for i in range(5): u = (q.e(0) * 1.1 + i * .2) % 1; text(c, '!?#'[i % 3], 720 + math.sin(i * 2) * 90, 560 - 260 * u, 110, rgb(('#e0463a', '#3b6ea5')[i % 2]), a=1 - u)
    lab(c, q); snow(c, q.tg, 130); finish(c, .32)

@sc(pos=[(960, 560), (420, 620), (760, 620), (1140, 620), (1520, 620)], z=1.08, snd='swoosh')
def envelope(c, q):
    room(c, '#a9c4d8', '#6f5a48', 820, '#9db9ce'); cam(c, 1); n = sum(1 for i in range(1, 5) if q.e(i) > 0); X = (420, 800, 1160, 1520)
    if q.e(1) < 0: R(c, 560, 760, 800, 60, 8, '#a5764a', 7); pop(c, q.e(0), 960, 600, lambda c: mini('Y')(c), 2.6); R(c, 250, 560, 240, 200, 12, '#d9d2c2', 7) if False else None
    else:
        S3 = ((lambda c: (R(c, -130, 40, 260, 30, 4, '#a5764a', 6), R(c, -90, -120, 180, 130, 10, '#d9d2c2', 6), R(c, -74, -106, 148, 100, 4, '#8fb8d8', 5), R(c, -30, 10, 60, 30, 2, '#c9c2b2', 5)), 'DESK'), (i_bus, 'TAXI'), (lambda c: (EL(c, 0, 30, 130, 44, '#ffffff', 6), EL(c, 0, 24, 80, 26, '#e8a55a', 5), LN(c, -150, -20, -150, 60, lw=8), LN(c, 150, -20, 150, 60, lw=8), steam(c, q.tg, 0, 10)), 'DINNER'), (lambda c: (R(c, -70, -120, 140, 80, 8, '#f4f8fb', 6), EL(c, 0, 10, 80, 34, '#ffffff', 6), PG(c, [(-50, 30), (50, 30), (34, 90), (-34, 90)], '#f4f8fb', 6)), 'BATHROOM'))
        for i, (f, s) in enumerate(S3): pop(c, q.e(1 + i) + .2, X[i], 620, f, 1.25); plate(c, X[i], 830, s, q.e(1 + i), 56)
        j = max(0, n - 1); e = q.e(n) if n else 0; k = S_(e, .4); x = lerp(X[max(0, j - 1)], X[j], k); y = 330 - 130 * math.sin(k * math.pi)
        with at(c, x, y + 14 * math.sin(q.tg * 5), 1.2, .15 * math.sin(q.tg * 4)): PG(c, [(-66, -20), (-150, -70 - 30 * math.sin(q.tg * 22)), (-60, 10)], '#ffffff', 5); PG(c, [(66, -20), (150, -70 - 30 * math.sin(q.tg * 22)), (60, 10)], '#ffffff', 5); i_mail(c)
    finish(c, .36)

@sc(pos=[(1060, 470), (960, 600)], z=1.35, snd='ding')
def redlight(c, q):
    cam(c, .8); vgrad(c, -500, -400, W + 1000, 2000, rgb('#1c1830'), rgb('#38304f')); cam(c, 1); on = q.e(0) > 0 and (q.e(0) * 1.5) % 1 < .45
    R(c, 560, 240, 800, 1100, 130, '#3d3554', 12); R(c, 590, 270, 740, 1040, 110, '#453c60', 5); R(c, 650, 400, 620, 400, 26, '#e8dcf8', 9); C(c, 1180, 325, 26, '#ff3b30' if on else '#5a1c1c', 6); 
    if on: glow(c, 1180, 325, 420, (1, .2, .15), .8)
    u = q.e(1); pop(c, q.e(0) - .1, 960, 560, i_mail, 2.2) if u < 0 else [R(c, 700, 450 + i * 80, (460, 520, 380)[i] * clamp(u * 3 - i * .5) + 1, 44, 10, '#a89cc4', 4) for i in range(3)]
    for r in range(3):
        for k in range(8): R(c, 640 + k * 82, 850 + r * 80, 66, 58, 14, '#15131c', 5); text(c, 'QWERTYUIASDFGHJKZXCVBNML'[r * 8 + k], 673 + k * 82, 892 + r * 80, 44, rgb('#e8e0f4'))
    t = q.tg; y = keys(u, [(-.3, 1300), (-.02, 890, snap)]) if u > -.4 else 1300; y += 22 * abs(math.sin(t * 13)) if u > 0 else 0; xx = 1100 + (130 * math.sin(t * 5) if u > 0 else 0)
    c.new_path(); c.move_to(xx - 90, y + 600); c.line_to(xx - 74, y + 60); c.curve_to(xx - 70, y - 40, xx + 70, y - 40, xx + 74, y + 60); c.line_to(xx + 110, y + 600); c.close_path(); fs(c, rgb('#8a5a3c'), 9); EL(c, xx, y + 34, 42, 34, '#c99a7a', 5); finish(c, .55)

@sc(pos=[(960, 560), (700, 560), (1300, 560)], foc=dict(G=(960, 520, 1.45), M=(1500, 620, 1.6)), z=1.2, snd='pop2')
def boardroom(c, q):
    sh = q.kw['mode'] == 'shout'; room(c, '#b9a7c9' if not sh else '#a86a5a', '#5f4436', 800, '#ac9abd' if not sh else '#9b5f50'); window(c, 130, 130, 420, 300, sh, 2); window(c, 1370, 130, 420, 300, sh, 5); cam(c, 1)
    boom = sh and 0 < q.e(0); man(c, q, 960, 800, 1.5 + .06 * (boom and math.sin(q.tg * 30)), 'g' if not sh else 'man2', 'G' if not sh else None, 'hips', hands=HANDS['up'] if boom and (q.tg * 2.2) % 1 < .6 else HANDS['point'] if boom else None, mouth=(.5 + .5 * abs(math.sin(q.tg * 16))) if boom and q.e(1) < 0 else (q.m('G') if not sh else 0), brow=1 if sh else -.4, smile=-.5 if sh else .2)
    if boom and q.e(1) < .2:
        for i in range(6): a = -2.9 + i * .52; r = 240 + 130 * ((q.tg * 2 + i * .3) % 1); LN(c, 960 + math.cos(a) * r, 400 + math.sin(a) * r * .8, 960 + math.cos(a) * (r + 80), 400 + math.sin(a) * (r + 80) * .8, lw=10, col='#f4d35e')
    LK = ('lady', 'man2', 'm', 'eng', 'balsillie', 'lady'); 
    for i in range(6): x = 290 + i * 268 + (40 if i > 2 else -40); man(c, q, x, 985, 1.12, LK[i], 'M' if i == 5 and not sh else None, hands=HANDS['hold'] if not sh else ((-40, -240), (40, -240)), gaze=(0, .9) if not sh else (0, .6), nod=.14, brow=0 if not sh else -1, sweat=(q.e(0) + i * .3) if boom else 0, smile=.1 if not sh else -.6, squash=.06 if sh else 0); (R(c, x - 24, 985 - 182, 44, 56, 8, '#2b2638', 4), C(c, x + 8, 985 - 174, 6, '#ff3b30' if (q.tg * 1.6 + i * .3) % 1 < .4 else '#5a1c1c', 2)) if not sh else None
    R(c, 60, 900, 1800, 300, 80, '#8a5a35', 9); [R(c, 250 + i * 270, 930, 120, 70, 4, '#fffdf4', 4) for i in range(6)] if sh else None
    if sh and q.e(1) > 0: man(c, q, 960, 1190, 1.85, 'eng', hands=HANDS['think'], brow=-1, smile=-.5, gaze=(0, -.7), turn=.1); pop(c, q.e(1), 1330, 520, lambda c: (R(c, -150, -110, 300, 210, 50, '#ffffff', 7), [C(c, -150 - i * 40, 110 + i * 40, 22 - i * 7, '#ffffff', 5) for i in range(2)], c.translate(0, 14), c.scale(1.3, 1.3), i_family(c) if q.e(2) > -.6 else i_house(c)), 1.3)
    finish(c, .45)

@sc(pos=[(960, 520), (960, 560), (700, 640), (1150, 560)], z=1.12, snd='register')
def toll(c, q):
    sky(c, '#f2a36a', '#fbe3b8', (960, 330), q.t, 3); cam(c, .8); FB(c, -500, 640, W + 1000, 900, '#4f8fb0'); [LN(c, (i * 260 + q.tg * 40) % 2600 - 300, 690 + (i % 5) * 60, (i * 260 + q.tg * 40) % 2600 - 180, 690 + (i % 5) * 60, lw=5, col='#bfe0ec', a=.7) for i in range(22)]; cam(c, 1); cut = q.kw.get('mode') == 'cut'
    for sd in (430, 1490): R(c, sd - 26, 130, 52, 800, 4, '#b5432f', 7); c.new_path(); c.move_to(sd, 150); c.curve_to(960 if sd < 960 else 960, 900, 960, 700, 960, 690); 
    c.new_path(); c.move_to(-300, 400); c.curve_to(200, 320, 380, 150, 430, 140); c.curve_to(700, 760, 1220, 760, 1490, 140); c.curve_to(1540, 150, 1720, 320, 2200, 400); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    R(c, -400, 800, W + 800, 90, 2, '#6b6f78', 7); [FB(c, -300 + i * 150, 842, 80, 8, '#f4e8c0') for i in range(18)]; R(c, 860, 420, 240, 380, 8, '#3d3554', 8); R(c, 900, 560, 160, 120, 6, '#e8dcf8', 6); R(c, 780, 330, 400, 100, 12, '#f4d35e', 8); text(c, 'TOLL', 980, 408, 96, INK)
    berry_look = who_talks(q); face(c, 980, 622, 52, gaze=(-.8, .2), smile=.8 if not (cut and q.e(0) > 0) else -.6, brow=0 if not (cut and q.e(0) > 0) else -1, blink=blinking(q.tg, 2), skin='#e8dcf8')
    sp_ = 330
    for i in range(8):
        x = (i * 330 + q.tg * sp_) % 2640 - 360; past = x > 980
        with at(c, x, 800, .72, .02 * math.sin(q.tg * 12 + i)): PG(c, [(-96, -10), (-66, -70), (50, -70), (90, -10)], ('#e0564a', '#3b82c4', '#4fae6a')[i % 3], 6); R(c, -120, -18, 240, 54, 18, ('#e0564a', '#3b82c4', '#4fae6a')[i % 3], 6); [C(c, w, 40, 24, '#26262c', 6) for w in (-66, 66)]; c.translate(0, -120); c.scale(.7, .7); i_mail(c)
        d = (x - 980) / sp_
        if 0 < d < .7: pop(c, d + .1, 980 - 100 * d, 520 - 330 * d, i_coin, .6 if not cut else .25)
    n = int((q.tg * sp_) / 330) % 40
    if not cut:
        for k in range(min(14, 3 + int(q.t * 1.3))): EL(c, 1250 + (k % 2) * 96, 790 - (k // 2) * 20, 46, 15, '#f0c04a', 5)
        for i, s in enumerate(('EVERY EMAIL', 'EVERY MONTH', 'SELL THE CAR ONCE', 'TOLL FOREVER')): plate(c, 480 if i % 2 == 0 else 1480, 250 if i < 2 else 560, s, q.e(i), 62, '#fffdf4')
    else:
        plate(c, 480, 260, 'CUT THE TOLL?', q.e(0), 84, '#e0463a', (1, 1, 1)); plate(c, 1480, 260, '$800M A QUARTER', q.e(1), 76); e = q.e(2)
        if e > 0: document(c, 1480, 640 + 500 * (1 - sp(e)), 420, 330, 'SIGN HERE', ['Sure money: NO', 'Maybe: YES'], rot=.04)
    finish(c, .36)

@sc(pos=[(960, 480), (960, 640)], z=1.12, snd='register')
def cashgate(c, q):
    room(c, '#4f6f5a', '#4a3a30', 840, '#466450'); cam(c, 1); R(c, 620, 160, 680, 600, 40, '#8a93a0', 10); C(c, 960, 460, 200, '#b8c0cc', 10); [LN(c, 960, 460, 960 + 170 * math.cos(a + q.tg * .6), 460 + 170 * math.sin(a + q.tg * .6), lw=16) for a in np.arange(5) * TAU / 5]; C(c, 960, 460, 46, '#e8c14a', 8)
    n = int(60 * clamp((q.t + .3) / (q.T * .8))); [(R(c, 190 + (i % 12) * 136 - 60, 1000 - (i // 12) * 46, 120, 42, 4, ('#79b471', '#8cc283')[(i + i // 12) % 2], 5), C(c, 190 + (i % 12) * 136, 1021 - (i // 12) * 46, 11, '#d9edcf', 2)) for i in range(n)]
    plate(c, 960, 130, q.kw['tag'], q.e(0), 150); plate(c, 960, 290, q.kw['sub'], q.e(0) - .3, 64, '#fffdf4'); plate(c, 1530, 520, '90%+|PROFIT', q.e(1), 110, '#58b06a', (1, 1, 1), .07); berry(c, q, 330, 800, .95, PH['up'] if q.e(0) > 0 else PH['hips'], smile=.9, lid=.3, squash=wobble(q.e(0), .1)); finish(c, .45)

@sc(pos=[(960, 600), (700, 560), (1240, 560)], z=1.1, snd='pop2')
def party(c, q):
    cam(c, .7); vgrad(c, -500, -400, W + 1000, 2000, rgb('#3a1f5a'), rgb('#c2476a')); [glow(c, 200 + i * 310, 120, 330, rgb(('#ffcf4a', '#4fd0ff', '#ff6fb0')[i % 3]), .35 + .3 * math.sin(q.tg * 5 + i)) for i in range(6)]
    for i in range(22): x = -60 + i * 98; y = 170 + 46 * math.sin(i * .9); C(c, x, y, 13, ('#f4d35e', '#ff8a5a', '#7fe0c0')[i % 3], 3)
    cam(c, 1); c.new_path(); c.rectangle(-500, 830, W + 1000, 900); fs(c, rgb('#3a2440'), 7); crowd(c, -60, 820, 2040, 2, 22, .5, 3, jump=.55); LK = ('girl', 'boy', 'ada', 'g', 'm')
    for i in range(5):
        x = 260 + i * 350; man(c, q, x, 1030 - 30 * abs(math.sin(q.tg * 5 + i)), 1.35, LK[i], hands=((-62, -92), (96, -290)) if q.e(1) > -1 else HANDS['up'], smile=.9, turn=.25 * math.sin(q.tg + i), held=lambda c, x, y: (c.save(), c.translate(x, y - 36), c.scale(.55, .55), mini('Y')(c), c.restore()))
    plate(c, 960, 200, 'COOL', q.e(0), 170, '#ff6fb0', (1, 1, 1), -.05) if q.e(1) < 0 else (plate(c, 560, 240, 'YOUR NUMBER?', q.e(1), 90, '#8a8f98', (1, 1, 1)), plate(c, 1360, 240, 'YOUR PIN?', q.e(2), 120, '#f4d35e', rot=.05)); LN(c, 360, 240, 760, 240, lw=12, col='#e0463a') if q.e(2) > 0 else None; finish(c, .42)

@sc(foc=dict(G=(700, 560, 1.6), M=(1230, 560, 1.6)))
def date(c, q):
    cam(c, .7); vgrad(c, -500, -400, W + 1000, 2000, rgb('#2a1f4a'), rgb('#a8466a')); [glow(c, 150 + i * 330, 200, 300, rgb(('#ffcf4a', '#4fd0ff', '#ff6fb0')[i % 3]), .4) for i in range(6)]; city_windows(c, -100, 300, 2100, 420, 2, a=.35); cam(c, 1); c.new_path(); c.rectangle(-500, 850, W + 1000, 900); fs(c, rgb('#3a2440'), 7); R(c, 780, 760, 360, 40, 10, '#e8e4da', 6); R(c, 945, 800, 30, 200, 4, '#8a8f98', 6)
    sad = q.li(3) > 0; man(c, q, 680, 1030, 1.75, 'boy', 'G', turn=.4, smile=.7 if not sad else -.7, brow=0 if not sad else -1, gaze=(.7, 0), squash=wobble(q.li(3) - .2, .08)); man(c, q, 1250, 1030, 1.75, 'girl', 'M', turn=-.4, gaze=(-.7, 0), brow=.4, lid=.3 if sad else 0, smile=.1)
    pop(c, q.li(2), 890, 690, mini('K'), .9); pop(c, q.li(1), 1040, 690, mini('Y'), .9); finish(c, .5)

@sc(pos=[(960, 520), (960, 420), (1080, 620), (1080, 740)], z=1.1, snd='ding')
def chat(c, q):
    room(c, '#c9b3dc', '#5f4a70', 840, '#bda6d2'); cam(c, 1); R(c, 560, 60, 800, 1200, 90, '#3d3554', 11); R(c, 610, 130, 700, 800, 20, '#f4eefb', 8); FB(c, 614, 134, 692, 96, '#5b3a78'); text(c, 'MESSENGER', 900, 204, 68, (1, 1, 1)); C(c, 1262, 98, 12, '#ff3b30' if (q.tg * 1.5) % 1 < .4 else '#5a1c1c', 3)
    W_ = q.kw.get('wall'); M_ = (('Hi!', 0), ('Where are you?', 0), ('Almost there', 1), ('You said that', 0), ('at 4pm', 0), ('PIN: 2A4F91C', 1)) if not W_ else (('60 million people', 0), ('every month', 0), ('Free', 1), ('No phone numbers', 1))
    for i, (s, me) in enumerate(M_):
        u = q.t - .4 - i * (q.T / (len(M_) + 2.5))
        if u > 0: w = text_width(c, s, 58) + 60; k = sp(u); x = 1280 - w if me else 640; yy = 262 + i * 108; [c.save(), c.translate(x + (w if me else 0), yy + 40), c.scale(k, k), c.translate(-x - (w if me else 0), -yy - 40), R(c, x, yy, w, 84, 30, '#b9e6a8' if me else '#ffffff', 5), text(c, s, x + w / 2, yy + 60, 58, INK), c.restore()]; (text(c, 'R' if q.e(3) > 0 else 'D', x - 34, yy + 60, 46, rgb('#2b7fd0' if q.e(3) > 0 else '#8a8f98')) if me and not W_ and q.e(2) > 0 else None)
    if not W_: plate(c, 330, 420, 'FREE', q.e(1), 130, '#58b06a', (1, 1, 1), -.06); plate(c, 1620, 480, 'D = DELIVERED', q.e(2), 56, '#e9ecf2'); plate(c, 1620, 620, 'R = READ', q.e(3), 80, '#2b7fd0', (1, 1, 1), .04); man(c, q, 1640, 1050, 1.15, 'girl', hands=HANDS['think'], turn=-.5, brow=.6 if q.e(3) > 0 else 0, lid=.3 if q.e(3) > 0 else 0) ; man(c, q, 290, 1050, 1.15, 'boy', hands=HANDS['shrug'] if q.e(3) > 0 else HANDS['rest'], turn=.5, brow=-1 if q.e(3) > 0 else 0, sweat=q.e(3) if q.e(3) > 0 else 0)
    else:
        u = q.e(2); plate(c, 960, 985, '60 MILLION PEOPLE', q.e(1), 84)
        if u > 0:
            for r in range(9):
                for k in range(4):
                    h = u * 14 - r
                    if h > 0:
                        for sx in (60, 1390): R(c, sx + k * 118 - (r % 2) * 40, 980 - r * 76 - 30 * (1 - ease(h)), 112, 70, 4, ('#c8563c', '#b84a34')[(r + k) % 2], 5)
            for x, kd in ((210, 'X'), (1640, 'D')): pop(c, u - .5, x, 240, mini(kd), 1.1, .15 * math.sin(q.tg * 5))
        else: pop(c, q.e(0), 300, 560, lambda c: (R(c, -120, -30, 240, 130, 8, '#8a5a35', 7), R(c, -126, -70, 252, 60, 26, '#a5703f', 7), R(c, -22, -20, 44, 50, 6, '#f0c04a', 5), glow(c, 0, -80, 220, rgb('#ffe680'), .8)), 1.5)
    finish(c, .4)

def _photo(c, q):
    """the scene before the board becomes the photo pinned on it"""
    if q.prev is not None and not hasattr(q, 'ph'): keep = (list(E.CAM), E.TNOW); q.ph_ = np.ascontiguousarray(scene_img(q.prev, q.prev.end - .03)); E.CAM[:], E.TNOW = keep; q.ph = cairo.ImageSurface.create_for_data(q.ph_, cairo.FORMAT_ARGB32, W, H)
    c.save(); c.translate(-190, -125); c.scale(380 / W, 380 / W); c.set_source_surface(q.ph, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore(); c.new_path()
@sc(pos=[(1260, 340), (700, 660), (1260, 660)], foc=dict(A=(1060, 520, 1.10), K=(760, 640, 1.3), Y=(800, 650, 1.3)), z=1.12, snd='paper')
def board(c, q):
    cam(c, .8); vgrad(c, -500, -400, W + 1000, 1900, rgb('#3a2a20'), rgb('#1a120d')); glow(c, 900, 220, 1200, rgb('#ffcf87'), .35); cam(c, 1); corkboard(c, 130, 70, 1330, 690); N_ = [s.split('|') for s in q.kw['notes']]; P_ = [(1170, 240), (560, 560), (1170, 580)]
    red_string(c, [(420, 110)] + [(x, y - 88) for x, y in P_], clamp((q.e(0) + .2) / 1.5) * .34 + clamp(q.e(1) / .8) * .33 + clamp(q.e(2) / .8) * .34 if q.e(0) > -.2 else 0, 22)
    with at(c, 420, 250, 1, 0): R(c, -210, -145, 420, 300, 4, '#fffdf8', 6); _photo(c, q); text(c, 'THE SUSPECTS', 0, 138, 46, INK); C(c, 0, -138, 11, '#d23b34', 4)
    for i, (n, (x, y)) in enumerate(zip(N_, P_)): pin_note(c, x, y, 470, 180, q.e(i) + .12, n, seed=i + 2, rot=(.04, -.04, .03)[i], size=66, paper=('#fbf6e6', '#fff3b8', '#ffd9d0')[i])
    R(c, -300, 900, W + 600, 400, 4, '#8a5a35', 8); man(c, q, 1620, 1040, 1.85, 'ada', 'A', 'hold', turn=-.45, gaze=(-.8, .1)); brick(c, q, 480, 1010, .82); berry(c, q, 790, 1010, .82); finish(c, .5)

# ================================================================================ chapter 3
@sc(snd='thunk')
def flaws(c, q):
    room(c, '#f2b8a8', '#7a5a6a', 820, '#e9ab9a'); cam(c, 1); slab(c, q, 960, 1000, 1.65, PH['hips'], smile=.8, lid=.4 + .1 * math.sin(q.tg), squash=wobble(min([e for e in (q.e(i) for i in range(5)) if e > 0] or [0]), .05))
    for i, s in enumerate(q.kw['labs']): x, y = ((380, 260), (1540, 260), (360, 500), (1560, 440), (1540, 620))[i]; plate(c, x, y, s, q.e(i), 70, '#fffdf4', rgb('#c9302c'), (-.06, .05, .04, -.05, .03)[i])
    brick(c, q, 330, 1040, .8, gaze=(.9, -.3)); berry(c, q, 1600, 1060, .78, gaze=(-.9, -.3), brow=.5); finish(c, .38)

@sc(pos=[(1380, 440)], z=1.25, snd='swoosh')
def treadmill(c, q):
    room(c, '#8fa6b8', '#5a4a42', 840, '#8399ac'); window(c, 120, 160, 360, 320); cam(c, 1); R(c, 1120, 180, 600, 400, 18, '#1c1d24', 9); FB(c, 1146, 206, 548, 348, '#3b4f9a'); LN(c, 1420, 580, 1420, 850, lw=20); u = q.e(0)
    c.save(); c.new_path(); c.rectangle(1146, 206, 548, 348); c.clip(); glow(c, 1420, 380, 400, rgb('#b8c8ff'), .6); slab(c, q, 1420, 590, .92, PH['wave'], squash=.03 * math.sin(q.tg * 4)); c.restore(); glow(c, 1300, 450, 700, rgb('#a8c0ff'), .16)
    R(c, 330, 950, 620, 46, 20, '#3a3f4a', 7); [LN(c, 360 + (i * 90 - q.tg * 700) % 560, 973, 400 + (i * 90 - q.tg * 700) % 560, 973, lw=5, col='#9aa2ad') for i in range(7)]; LN(c, 900, 960, 960, 560, lw=22); LN(c, 900, 960, 960, 560, lw=12, col='#9aa2ad'); R(c, 880, 520, 170, 60, 10, '#3a3f4a', 6)
    sl = 0 if u < 0 else 110 * ease(u / 1.2); man(c, q, 620 - sl, 950, 1.5, dict(LOOKS['laz'], jacket=None, shirt='#6f9fc0', pants='#33425a'), hands=HANDS['hips'] if u < 0 else HANDS['stop'], walk=1.2 if u < .8 else .35, turn=.6, mouth=.8 * (u > 0), brow=-1 if u > 0 else 0, gaze=(.8, -.3), sweat=q.t); finish(c, .42)

@sc(pos=[(900, 620), (960, 560), (1220, 500), (500, 600)], z=1.2, snd='thunk')
def bench(c, q):
    room(c, '#5f7f8f', '#3f3430', 820, '#557383'); cam(c, .75); R(c, 1380, 120, 420, 300, 6, '#6b4526', 7); [LN(c, 1430 + i * 62, 160, 1430 + i * 62, 300, lw=12, col=('#c8463c', '#e8c14a', '#c9ced6')[i % 3]) for i in range(6)]; cam(c, 1); man(c, q, 960, 960, 1.6, 'laz', hands=pose(q.tg, [(-9, 'hold'), (q.ts(0), 'up'), (q.ts(1), 'think')]), gaze=(0, .8) if q.e(1) < 0 else (.5, .5), brow=-1 if q.e(0) > 0 else 0, mouth=.7 * (0 < q.e(0) < .9), smile=-.2); R(c, -300, 830, W + 600, 500, 6, '#a5764a', 9)
    o = S_(q.e(0), .4) if q.e(0) > 0 else 0; u = q.e(1)
    with at(c, 960, 900, 1.6): R(c, -60, -40, 120, 90, 14, '#26262c', 6); R(c, -50, -32, 100, 74, 8, '#4a5568', 4); [R(c, -42 + i * 30, -24 + j * 30, 22, 20, 3, ('#58e08a', '#f4d35e', '#e0564a')[(i + j) % 3], 3) for i in range(3) for j in range(2)]
    with at(c, 960 - 190 * o, 890 - 150 * math.sin(o * math.pi), 1.6, -.9 * o): R(c, -60, -44, 120, 90, 14, '#e0709a', 6)
    if u > 0: pop(c, u, 1330, 640, lambda c: (R(c, -130, -110, 260, 170, 12, '#e9ecf2', 7), R(c, -114, -94, 228, 138, 6, '#5a7fd0', 5), PG(c, [(-160, 60), (160, 60), (190, 92), (-190, 92)], '#d2d7e0', 6), text(c, 'A COMPUTER', 0, -12, 46, (1, 1, 1))), 1.35); glow(c, 1330, 620, 380, rgb('#bcd0ff'), .3)
    plate(c, 1330, 320, 'iPHONE: 700 MB', q.e(2), 80, '#e0709a', (1, 1, 1)); plate(c, 470, 420, 'BLACKBERRY: 32 MB', q.e(3), 72, '#5b3a78', (1, 1, 1)); pop(c, q.e(3), 470, 700, mini('Y'), 1.5); finish(c, .45)

@sc(pos=[(560, 560), (1360, 620)], z=1.15, snd='boom')
def compare(c, q):
    room(c, '#e4c79a', '#7f5f48', 860, '#d9ba8a'); cam(c, 1); I = dict(wardrobe=(i_ward, 1.5, 560), lunch=(i_lunch, 1.1, 800), bigcash=(lambda c: [R(c, -230 + i * 92, 130 - j * 44, 88, 40, 3, ('#79b471', '#8cc283')[(i + j) % 2], 4) for i in range(5) for j in range(11 - abs(i - 2) * 2)], 1.1, 660), smallcash=(i_cash, 1.0, 830), phones=(lambda c: (c.save(), c.translate(-75, 0), mini('K')(c), c.restore(), c.translate(75, 0), mini('Y')(c)), 2.0, 660), gear=(lambda c: (c.save(), c.translate(-110, 20), c.scale(1.1, 1.1), i_server(c), c.restore(), c.translate(90, 40), c.scale(.9, .9), i_bus(c)), 1.5, 640))
    ev = [q.e(0), q.e(1) if len(q.kw['_w']) > 1 else q.e(0) + .3]
    if len(q.kw['_w']) == 1: ev[0] = q.t - .1; ev[1] = q.t - q.T * .5
    for i, (k, s, x) in enumerate(((q.kw['lo'], q.kw['l'], 540), (q.kw['ro'], q.kw['r'], 1380))): f, z, y = I[k]; u = ev[i] + .25; pop(c, u, x, y, f, z); plate(c, x, 960, s, u - .2, 78, '#f4d35e' if i else '#fffdf4')
    if q.kw.get('note'): text(c, q.kw['note'], 960, 130, 64, INK)
    finish(c, .36)

@sc(pos=[(700, 640), (960, 640), (960, 560)], z=1.1, snd='thunk')
def jam(c, q):
    sky(c, '#7fb6d8', '#f0e4c8', (1600, 180), q.t, 3); cam(c, 1); wide = S_(q.e(2), 1) if q.e(2) > 0 else 0; c.new_path(); c.rectangle(-500, 430, W + 1000, 1000); fs(c, rgb('#8fb06a'), 7); h = lerp(190, 470, wide); R(c, -500, 700 - h / 2, W + 1000, h, 2, '#62666f', 8); 
    for r in range(1 + 2 * (wide > .5)): yy = 700 if wide < .5 else 700 - h / 6 + r * h / 3; [FB(c, -400 + i * 150, yy - 4, 80, 8, '#f4e8c0') for i in range(18)]
    stuck = 0 < q.e(1) and wide < .3
    for i in range(16):
        ln = i % (2 if wide < .5 else 4); sp_ = 260 if q.e(1) < 0 else (18 if stuck else 340); gap = 210 if i else 210; x = (i * 180 + (q.t * 260 if q.e(1) < 0 else (q.t - q.e(1)) * 260 + (q.e(1) * 18 if stuck else (q.e(1) - q.e(2)) * 18 + q.e(2) * 340))) % 2900 - 420; y = 700 + ((-48, 48) if wide < .5 else (-168, -56, 56, 168))[ln]
        with at(c, x, y - 10, .78, .01 * math.sin(q.tg * 20 + i)): i_truck(c)
        if stuck and i % 3 == 0: text(c, 'BEEP', x, y - 90, 44, rgb('#e0463a'), a=.5 + .5 * math.sin(q.tg * 9 + i))
    plate(c, 960, 200, 'NETWORK ROAD, 2007', q.t - .3, 76, '#3b7f5a', (1, 1, 1)) if wide < .1 else plate(c, 960, 200, 'WIDER ROAD', q.e(2) - .2, 100); finish(c, .32)

@sc(pos=[(960, 560), (960, 540), (960, 640), (960, 640)], z=1.1, snd='bell')
def appshop(c, q):
    full = q.kw['n']; room(c, '#6f6fb8' if full else '#7a9a9a', '#463f5a', 850, '#6464ac' if full else '#709090'); cam(c, 1); R(c, 360, 250, 1200, 610, 14, '#fbf7ee', 9); PG(c, [(320, 250), (1600, 250), (1520, 130), (400, 130)], '#e0564a' if full else '#3f8f9a', 9); [PG(c, [(420 + i * 218, 130), (500 + i * 218, 130), (490 + i * 218 + 40, 250), (400 + i * 218, 250)], '#ffffff', 5) for i in range(5)]; text(c, 'APP STORE' if full else 'WINDOWS PHONE APPS', 960, 118, 84, (1, 1, 1))
    k = 1 if not full else clamp(q.e(1) * 1.2 + .1) if q.e(1) > 0 else 0
    for j in range(4):
        R(c, 400, 386 + j * 118, 1120, 16, 3, '#a5764a', 5)
        for i in range(13):
            n = j * 13 + i; s = (n < 52 * k) if full else n in (3, 19, 33, 41, 22)
            if s: [c.save(), c.translate(446 + i * 85, 350 + j * 118), app(c, n * 5 + j), c.restore()]
            elif not full and n % 9 == 4: LN(c, 420 + i * 85, 384 + j * 118, 450 + i * 85, 340 + j * 118, lw=2, a=.5)
    if full: plate(c, 1500, 220, '500 APPS', q.e(1), 100, '#f4d35e', rot=.06); slab(c, q, 230, 1010, 1.0, PH['up'], smile=.9); crowd(c, 420, 985, 1300, 1, 10, .62, 5, jump=.7)
    else:
        plate(c, 350, 420, 'NICE|PHONES', q.e(0), 70, '#58b06a', (1, 1, 1)); plate(c, 1580, 420, 'THIRD|SHOP', q.e(1), 80, '#e0463a', (1, 1, 1)); w = q.e(2) > 0; man(c, q, 560, 1040, 1.2, 'eng', hands=HANDS['hips'] if w else HANDS['rest'], turn=.5, gaze=(.8, 0), brow=-.4); man(c, q, 1360, 1040, 1.2, 'lady', hands=HANDS['hips'] if w else HANDS['rest'], turn=-.5, gaze=(-.8, 0), brow=-.4)
        if w: plate(c, 560, 600, 'AFTER YOU', q.e(2), 54, '#fffdf4'); plate(c, 1360, 600, 'NO, AFTER YOU', q.e(2) - .9, 54, '#fffdf4')
        pop(c, q.e(3), 960, 930, lambda c: (R(c, -110, 20, 220, 60, 8, '#ffffff', 6), R(c, -80, -40, 160, 60, 8, '#ffe0ea', 6), R(c, -50, -95, 100, 56, 8, '#ffffff', 6), C(c, -14, -112, 14, '#5a3a28', 3), C(c, 14, -112, 14, '#f4d8e0', 3)), 1.15)
    finish(c, .42)

@sc(foc=dict(K=(680, 560, 1.5), Y=(680, 560, 1.5), X=(1240, 560, 1.5)))
def duo(c, q):
    both = {q.kw['a'], q.kw['b']} == {'K', 'Y'}; room(c, '#8f8fc9' if not both else '#d08a5a', '#54486a' if not both else '#5a3a2c', 850, '#8585bf' if not both else '#c47e50'); cam(c, 1); a, b = HERO[q.kw['a']], HERO[q.kw['b']]; a(c, q, 680, 1020, 1.6, gaze=(.9, 0) if not both else None or (.2, 0), brow=-.5, **({} if not both else dict(smile=.6))); b(c, q, 1240, 1020, 1.6, gaze=(-.9, 0) if not both else (0, 0), **(dict(lid=.35) if not both else dict(brow=-.6)))
    if not both: [pop(c, q.li(1) - .1 * i, 1240 + math.cos(i * 1.05 + q.tg * .6) * 330, 640 + math.sin(i * 1.05 + q.tg * .6) * 300, app, .9, 0, i) for i in range(6)]
    else: plate(c, 620, 250, '300B EUR', q.li(0) - .6, 84, '#3a66ad', (1, 1, 1)); plate(c, 1290, 250, '$83B', q.li(1) - .2, 100, '#5b3a78', (1, 1, 1))
    finish(c, .42)

@sc(pos=[(960, 520), (430, 640), (800, 640), (1150, 640), (1500, 640), (960, 560)], z=1.06, snd='pop2')
def giveaway(c, q):
    sky(c, '#5fb8c9', '#f4efc8', (1650, 180), q.t, 3); cam(c, 1); c.new_path(); c.rectangle(-500, 760, W + 1000, 900); fs(c, rgb('#d9b98a'), 7); R(c, 560, 380, 800, 400, 10, '#fbf7ee', 8); PG(c, [(510, 380), (1410, 380), (1330, 250), (590, 250)], '#4fae6a', 8); text(c, 'PHONE BRAINS: FREE', 960, 345, 84, (1, 1, 1))
    for i in range(5): 
        with at(c, 680 + i * 140, 560 + 10 * math.sin(q.tg * 3 + i), .62): [(c.new_path(), c.arc(math.cos(a * TAU / 7) * 62, math.sin(a * TAU / 7) * 46, 40, 0, TAU), fs(c, rgb('#9fe0a8'), 6)) for a in range(7)]; EL(c, 0, 0, 84, 66, '#9fe0a8', .1); face(c, 0, 2, 56, smile=.8, skin='#9fe0a8', blink=blinking(q.tg, i))
    R(c, 540, 660, 840, 120, 8, '#a5764a', 8); NM = ('SAMSUNG', 'HTC', 'MOTOROLA', 'TECNO')
    for i, s in enumerate(NM): u = q.e(1 + i); x = 240 + i * 480; (man(c, q, x, 1040, 1.15, ('man2', 'lady', 'm', 'g')[i], hands=HANDS['up'] if u > .2 else HANDS['rest'], smile=.8, squash=wobble(u, .08), walk=1 if u < .3 else 0) if u > -.4 else None); pop(c, u - .2, x, 600, mini('D'), .9); plate(c, x, 1010, s, u, 56, '#26262c', (1, 1, 1))
    if q.e(5) > 0:
        for i in range(18): pop(c, q.e(5) - i * .05, 100 + i * 104, 140 + 50 * math.sin(i * 1.7) + 10 * math.sin(q.tg * 4 + i), mini('D'), .75, .1 * math.sin(i))
    finish(c, .3)

@sc(flat=True, snd='swoosh')
def market3d(c, q):
    a = S_((q.t - (q.t - q.e(2))) + .9, 1.4) if q.e(2) > -.9 else 0; vgrad(c, 0, 0, W, H, rgb('#79b8dc'), rgb('#f4ead0')); p = P3((lerp(-13, 12, a), 2.6 + 2 * math.sin(a * math.pi), -11 + q.t * .5), yaw=lerp(-.04, .03, a), pitch=-.06, f=.95, fog='#e8e4d4', fog_far=90); p.floor('#c9a778')
    def stall(x, z, col, w=4.4): p.box(x, 0, z, w, 1.1, 1.6, '#a5764a'); [p.box(x + sx * w / 2, 0, z, .12, 3.2, .12, '#6b4526') for sx in (-1, 1)]; p.box(x, 3.1, z, w + .8, .3, 2.6, col)
    stall(-13, 4, '#e0709a', 6); p.box(-13, 3.5, 4, 5, 1.2, .3, '#f4d35e'); p.label('LOVELY', (-14.7, 3.75, 3.82), (1, 0, 0), (0, 1, 0), 1.0); p.sprite(-13, 1.1, 3.6, (lambda c: berry(c, q, 0, 0, 1, PH['rest'], brow=-.8, smile=-.4, gaze=(.8, 0))), 1.5)
    for i in range(5): p.box(-24 + i * 5.2 - (i > 2) * 0, 0, 14, 4.6, 4 + i % 3, 4, ('#b7c4c0', '#c4b7a8')[i % 2])
    for j in range(5):
        for i in range(5): stall(5 + i * 6, 2 + j * 7, ('#3b82c4', '#e0564a', '#4fae6a', '#f0b23a', '#8a5fc0')[(i + j) % 5])
        for i in range(8): n = i + j * 8; p.sprite(3.4 + (i * 3.7 + j * 1.3 + q.tg * (.5 if n % 2 else -.5)) % 27, 0, -.6 + j * 7 + (n % 3) * .5, (lambda c, n=n: actor(c, 0, 0, 1, LOOKS[('boy', 'girl', 'g', 'lady', 'ada', 'm', 'eng', 'man2')[n % 8]], HANDS[('rest', 'wave', 'point')[n % 3]], walk=1, turn=.5 if n % 2 else -.5, smile=.6)), 1.75)
    p.flush(c); screen(c); plate(c, 620, 190, 'EMPTY STREET', q.e(1) if a < .4 else -1, 84, '#e9ecf2'); plate(c, 1300, 190, 'PACKED MARKET', q.e(2), 90); plate(c, 960, 190, 'WHERE DO THE PROGRAMMERS GO?', q.e(0) if q.e(1) < 0 else -1, 76); finish(c, .36)

@sc(pos=[(960, 560), (960, 520), (960, 520)], foc=dict(K=(430, 660, 1.6), A=(1500, 540, 1.5)), z=1.15, snd='thunk')
def cupboard(c, q):
    room(c, '#7d8f9f', '#4f4038', 850, '#728494'); cam(c, 1); o = S_(q.e(0) + .2, .7) if q.e(0) > -.2 else 0; R(c, 660, 150, 600, 720, 8, '#6b4526', 10); FB(c, 690, 180, 540, 660, '#2a1a10'); glow(c, 960, 520, 420 * o + 1, rgb('#ffe6a0'), .85 * o); [R(c, 690, y, 540, 18, 2, '#8a5f3a', 5) for y in (420, 660)]
    [R(c, 710 + i * 84, 560 + (i % 2) * 14, 66, 98 - (i % 2) * 14, 3, ('#c8463c', '#3b6ea5', '#e0a63a')[i % 3], 5) for i in range(6)]; [c.save(), c.translate(960, 320), c.scale(1.35, 1.35), mini('X')(c), c.restore()]; LN(c, 905, 230, 870, 190, lw=3); LN(c, 1015, 230, 1060, 190, lw=3)
    for sd in (-1, 1): w = 290 * (1 - 1.55 * o); x = 960 + sd * 290; PG(c, [(x, 160), (x - sd * w, 160 - 26 * o), (x - sd * w, 860 + 30 * o), (x, 860)], '#a5764a', 8); C(c, x - sd * w * .86, 520, 11, '#e8c14a', 4)
    plate(c, 960, 90, 'TOUCHSCREEN, 2004', q.e(1), 84); brick(c, q, 430, 1030, 1.25, brow=-.9 if q.e(1) > 0 else .1, smile=-.5 if q.e(1) > 0 else .3, gaze=(.9, -.6)); man(c, q, 1520, 1040, 1.6, 'ada' if not q.kw.get('fx') else 'eng', 'A', turn=-.5, gaze=(-.8, -.2)); dust(c, q.tg, 600, 150, 700, 700, 40); finish(c, .5)
