"""scenes1.py - sets for the opening and chapters 1 to 3. Each scene is f(c, q): q.t seconds in shot, q.tg film time, q.e(i) seconds since event word i."""
from kit import *
S_ = lambda u, a=.5: smooth(u / a)
def lab(c, q, hold=3.2):
    if q.kw.get('label'): lower_label(c, q.kw['label'], ease((q.t - .3) / .4) * (1 - smooth((q.t - hold) / .4)))

# ---------------------------------------------------------------- home base: the thieves' warehouse
@sc(pos=[(960, 560)] * 3, foc=dict(B=(330, 640, 1.65), P=(1690, 720, 1.75), V=(1380, 640, 1.65), M=(850, 720, 1.5)), z=1.12, snd='thunk')
def hangar(c, q):
    dk = q.kw.get('dark'); cam(c, .75); vgrad(c, -700, -500, W + 1400, 1400, rgb('#26304a' if dk else '#3f5a6e'), rgb('#4a4a68' if dk else '#7d9a9c'))
    for i in range(-3, 14): LN(c, i * 190, -500, i * 190, 820, lw=3, a=.18)
    for i in range(3): window(c, 120 + i * 660, 120, 330, 190, True, i + 2)
    for i, (x, k) in enumerate(((-40, 3), (560, 2), (1760, 3), (1960, 2))):
        for j in range(k): crate(c, x + (j % 2) * 16, 820 - j * 150, 1.22, str(7 + i * 41 + j * 13))
    cam(c, 1); c.new_path(); c.rectangle(-700, 800, W + 1400, 900); fs(c, rgb('#5b4a4a' if dk else '#8a6f5c'), 7)
    for i in range(-2, 12): LN(c, i * 260 - 200, 800, i * 330 - 560, 1500, lw=3, a=.16)
    sw = .05 * math.sin(q.tg * 1.1); c.save(); c.translate(850, -60); c.rotate(sw); LN(c, 0, -300, 0, 190, lw=7); PG(c, [(-95, 250), (95, 250), (42, 186), (-42, 186)], '#d8443a', 6); glow(c, 0, 270, 780, rgb('#ffe0a0'), .5 if dk else .36); c.restore()
    box(c, q, 850, 930, 1.22)
    k = [1, 1, 1]
    if q.kw.get('proud'): k = [sp(q.t - .15 * i + .2) for i in range(3)]
    sm = dict(smile=.9, brow=.3) if q.kw.get('proud') else {}
    g = who_talks(q); gz = lambda me: dict(gaze=((WHERE.get(g, 0) if g != 'M' else (.9 if me == 'B' else -.9)) if g not in (None, 'N', me) else 0, -.05))
    thief(c, q, 300, 1040 + 600 * (1 - min(1, k[0])), 1.6, 'boss', 'B', turn=.3, squash=wobble(q.t, .05), **gz('B'), **sm)
    man(c, q, 1385, 1030 + 600 * (1 - min(1, k[1])), 1.45, 'vera', 'V', turn=-.3, **gz('V'), **sm)
    if q.st.get('bucket'): u = q.e(0) if q.kw.get('bucket') else 9; pop(c, u, 1560, 1050, lambda c: bucket(c, 0, 0), 1.15)
    thief(c, q, 1715, 1050 + 600 * (1 - min(1, k[2])), 1.25, 'pip', 'P', turn=-.35, **gz('P'), **sm)
    for i, s in enumerate(q.kw.get('plates', ())): q.tg < next((l['t0'] for l in q.lines[[k for k, l in enumerate(q.lines) if l['who'] == 'V'][0] + 1:]), 1e9) and plate(c, 1060, 425 + i * 95, s, q.e(i), 60, ('#f4d35e', '#8fd8c8', '#ffb08a')[i % 3], rot=(-.03, .025, -.02)[i % 3])
    if q.kw.get('proud') and q.e(1) > 0:
        for i in range(40): a = i * 2.4; u = q.e(1); r = 1000 * ease(u / 1.2) * (.3 + .7 * ((i * 37) % 10) / 10); R(c, 900 + math.cos(a) * r, 430 + math.sin(a) * r * .5 + 220 * u * u, 18, 26, 3, ('#e0463a', '#3b82c4', '#4fae6a', '#f4d35e', '#d8487a')[i % 5], 3)
    dust(c, q.tg, 300, 100, 1300, 700, 34); finish(c, .5 if dk else .36)

@sc(pos=[(960, 520)], z=1.2, snd='register')
def pricetag(c, q):
    cam(c, .7); vgrad(c, -700, -500, W + 1400, 2200, rgb('#3a1f52'), rgb('#7a3a6a')); c.save(); c.translate(960, 560); c.rotate(q.t * .12)
    for i in range(0, 24, 2): a = i / 24 * TAU; c.new_path(); poly(c, [(0, 0), (2200 * math.cos(a), 2200 * math.sin(a)), (2200 * math.cos(a + .26), 2200 * math.sin(a + .26))]); fill(c, rgb('#ffd27a'), .1)
    c.restore(); cam(c, 1); R(c, 390, 900, 1140, 60, 12, '#f0c04a', 8); R(c, 300, 956, 1320, 300, 12, '#b5452f', 8)
    u = q.e(0); box(c, q, 960, 905, 1.55, hands=PH['hips'] if u < 0 else PH['shrug'], lid=.45, smile=.5, squash=wobble(q.t, .06), lock=0)
    swing_tag(c, 960, 150, '$380,000,000', u, size=130, string=200)
    [(star(c, 250 + i * 290 + (i % 2) * 40, 250 + (i * 197) % 420, 26 * abs(math.sin(q.tg * 3 + i)) + 2, 8 * abs(math.sin(q.tg * 3 + i)) + 1, 4), fill(c, rgb('#fff2c4'), .9)) for i in range(6)]; finish(c, .4)

@sc(pos=[(500, 620), (1400, 520)], z=1.08, snd='thunk')
def elephants(c, q):
    sky(c, '#5aa9dc', '#ffe9c0', (1640, 180), q.t, 3); cam(c, 1); c.new_path(); c.rectangle(-600, 900, W + 1200, 900); fs(c, rgb('#8fbf6a'), 7); u = q.e(0); n = 25; st = .05; land = u + .1
    k = clamp((land - .2) / (n * st)); tilt = -.17 * (1 - smooth(k)) + wobble(land - n * st - .2, .05, 1.2, 2)
    PG(c, [(900, 900), (1020, 900), (960, 690)], '#b5452f', 8)
    with at(c, 960, 690, 1, tilt):
        R(c, -820, -22, 1640, 44, 16, '#a5764a', 8); box(c, q, -520, -22, .98, lock=0, brow=-.4 if k > .9 else .2, gaze=(.9, -.1), legs=True)
        i = 0
        for r, m in enumerate((8, 7, 5, 3, 2)):
            for j in range(m):
                v = land - .1 - i * st
                if v > 0: yy = -24 - r * 98; animal(c, 520 + (j - (m - 1) / 2) * 92, yy - 700 * (1 - ease_in(v / .22)) if v < .22 else yy, .3, 'elephant', ('#9aa6b4', '#8794a4', '#a9b4c0')[i % 3], '#7d8a9a', blink=blinking(q.tg, i))
                i += 1
    C(c, 960, 690, 26, '#f4d35e', 6); plate(c, 900, 130, '25 ELEPHANTS', q.e(1), 92); finish(c, .3)

@sc(flat=True, snd='whip')
def convoy(c, q):
    vgrad(c, 0, 0, W, H, rgb('#141a38'), rgb('#4a3a6a')); glow(c, 1500, 200, 420, rgb('#e8ecff'), .5); C(c, 1500, 200, 74, '#f4f2e4', 4)
    z0 = q.t * 15; p = P3((7.2 - q.t * .5, 2.6 + q.t * .75, z0 - 3.5), yaw=-.62 + .05 * q.t, pitch=-.07 - .03 * q.t, f=.95, fog='#2c2850', fog_far=95); p.floor('#3f5040'); p.floor('#3a3b48', y=.02, x0=-4, x1=4)
    for i in range(24): z = (int(z0 / 6) + i) * 6; p.quad([(-.12, .04, z), (.12, .04, z), (.12, .04, z + 3), (-.12, .04, z + 3)], '#f4d35e', 1)
    for i in range(13):
        z = -6 + i * 8.2 + q.t * 16; p.box(0, .7, z, 2.6, 2.9, 5.6, '#f2f0ea', 4, bias=-.2); p.box(0, .5, z + 3.8, 2.5, 2.2, 1.7, '#c8463c', 4, bias=-.2); [p.box(x, 0, z + dz, .3, .8, .9, '#1b1a20', 2) for x in (-1.2, 1.2) for dz in (-1.8, 1.6, 3.8)]
        if z - z0 > 1.5: p.label('CRATE ' + str(19 * i + 6), (1.32, 1.7, z - 2.1), (0, 0, 1), (0, 1, 0), .85, INK, bias=-2)
    for i in range(20): z = (int(z0 / 11) + i) * 11 - 10; [p.box(x, 0, z + (x > 0) * 4, .9, 3 + (i % 3), .9, '#2a4438', 3) for x in (-8.5 - i % 2, 9.5 + i % 3)]
    p.flush(c); u = q.e(0); plate(c, 960, 190, '250 CRATES', u, 130); finish(c, .5)

@sc(pos=[(960, 620), (520, 470), (1400, 470)], z=1.12, snd='pop2')
def prints(c, q):
    room(c, '#bfe3e6', '#6f8fa0', 850, '#aed8dc', False); cam(c, 1); R(c, -300, 880, W + 600, 70, 30, '#4a4f58', 7); [C(c, i * 110 - (q.tg * 260) % 110, 915, 24, '#9aa2ad', 5) for i in range(-1, 20)]
    for i in range(12):
        x = i * 230 - (q.tg * 260) % 230 - 200
        with at(c, x + 1150 if x > -200 else x, 830, .72): i_chip(c)
    st = (q.tg * 260) % 230 / 230; box(c, q, 960, 862, 1.2, on=1, lock=0, squash=.05 * max(0, math.sin(st * math.pi * 2)), lid=.2, smile=.6)
    for i, (x, ic, s) in enumerate(((960, 'chip', 1.35), (400, 'phone', 1.7), (1520, 'robot', 1.75))):
        y = 230 if i == 0 else 480; u = q.e(i)
        if u > 0: c.save(); glow(c, x, y, 330, rgb('#fff6c4'), .8); c.restore(); pop(c, u, x, y + 10 * math.sin(q.tg * 2 + i), ICON[ic], s)
        if i and u > .25: LN(c, 960 + (-170 if i == 1 else 170), 250, x + (120 if i == 1 else -130), y - 60, lw=7, col='#2f9c95')
    finish(c, .3)

@sc(pos=[(620, 640)], foc=dict(M=(1290, 560, 1.5)), z=1.3, snd='ratchet')
def lever(c, q):
    cam(c, .8); vgrad(c, -600, -400, W + 1200, 1400, rgb('#20283e'), rgb('#4a4560')); [LN(c, i * 200, -400, i * 200, 900, lw=3, a=.25) for i in range(-2, 12)]; cam(c, 1); c.new_path(); c.rectangle(-600, 880, W + 1200, 800); fs(c, rgb('#5b4a4a'), 7); glow(c, 700, 420, 800, rgb('#ffe0a0'), .33)
    of = q.kw.get('off'); u = 9 if of else q.e(0); a = lerp(-.8, .8, snap(u / .25)) if u > 0 else -.8
    R(c, 560, 470, 230, 410, 14, '#8a93a0', 8); R(c, 600, 700, 150, 60, 8, '#f4d35e', 5); text(c, 'ON / OFF', 675, 744, 42, INK)
    with at(c, 675, 610, 1, a): LN(c, 0, 0, 0, -220, lw=34); LN(c, 0, 0, 0, -220, lw=20, col='#d9dee6'); C(c, 0, -225, 38, '#e0463a', 7)
    C(c, 675, 610, 34, '#4a4f58', 7); hx = 675 + 225 * math.sin(a); hy = 610 - 225 * math.cos(a)
    thief(c, q, 400, 1040, 1.5, 'pip', 'P', hands=((-62, -92), ((hx - 400) / 1.5, (hy - 1040) / 1.5 + 10)) if u < .5 else HANDS['shrug' if of else 'hold'], turn=.5, gaze=(.9, -.1), brow=-.5 if of else 0)
    thief(c, q, 130, 1050, 1.75, 'boss', 'B', turn=.5, gaze=(.9, 0), smile=.7 if not of else -.3)
    box(c, q, 1330, 900, 1.45, lock=0, on=.9 * (q.tg * 9 % 2 < 1) * (0 < u < .6), gaze=(-.8, 0), lid=.45, smile=-.3)
    if of and q.t > .3: [plate(c, 1620, 120, 'zzz', q.t - .3, 60, '#cfe4f2') if 0 else None]
    if not of and u > .55: [LN(c, 960 + 14 * math.sin(q.tg * 2), 250, 960 + 14 * math.sin(q.tg * 2), 250, lw=1)]
    finish(c, .5)

LAND = [[(-.62, -.42), (-.3, -.66), (.1, -.7), (.34, -.5), (.2, -.28), (.02, -.2), (-.16, -.02), (-.42, -.1)], [(-.22, .06), (.12, .02), (.34, .2), (.22, .5), (.06, .74), (-.1, .46), (-.28, .28)], [(.46, -.34), (.8, -.3), (.86, .04), (.66, .2), (.5, -.02)], [(-.9, -.1), (-.66, .02), (-.6, .4), (-.76, .42), (-.92, .14)]]
@sc(pos=[(430, 620), (960, 470), (960, 470), (1500, 620)], z=1.15, snd='pop2')
def onepin(c, q):
    cam(c, .6); vgrad(c, -700, -500, W + 1400, 2200, rgb('#0f1a3a'), rgb('#2c3f78')); rg = np.random.default_rng(5); [(c.new_path(), c.arc(rg.uniform(-200, W + 200), rg.uniform(-100, H), rg.uniform(1, 4), 0, TAU), fill(c, (1, 1, 1), .4 + .4 * math.sin(q.tg * 2 + i))) for i in range(90)]
    cam(c, 1); glow(c, 960, 560, 700, rgb('#7fc0ff'), .4); C(c, 960, 560, 420, '#4f9fd6', 9); c.save(); c.new_path(); c.arc(960, 560, 416, 0, TAU); c.clip()
    for L in LAND: PG(c, [(960 + x * 420 + 12 * math.sin(q.tg * .5), 560 + y * 420) for x, y in L], '#7dbb6a', 6)
    c.new_path(); c.arc(1160, 700, 560, 0, TAU); c.restore(); u = q.e(2); px, py = 985, 345
    if u > 0:
        yy = py - 600 * (1 - ease_in(u / .25)) if u < .25 else py - abs(wobble(u - .25, 30)); glow(c, px, py, 200, rgb('#ffd27a'), .9); LN(c, px, yy, px, yy - 110, lw=9); C(c, px, yy - 130, 40, '#e0463a', 7); plate(c, px + 270, py - 130, 'VELDHOVEN', u - .3, 66)
    for i, x in enumerate((210, 420)):
        if q.e(0) > 0: thief(c, q, x, 1060 + 500 * (1 - min(1, sp(q.e(0) - i * .12))), 1.2, ('boss', 'pip')[i], '_', smile=.6, hands=HANDS['wave'])
    plate(c, 350, 560, 'CARTOONS', q.e(0) - .2, 66, '#8fd8c8'); v = q.e(1)
    if v > 0: box(c, q, 1620, 1010 + 500 * (1 - min(1, sp(v))), .82, lock=0, smile=.5); plate(c, 1620, 560, 'REAL', v - .2, 90, '#ffb08a')
    w = q.e(3)
    if w > 0: [(LN(c, x - 28, y - 28, x + 28, y + 28, lw=18, col='#e0463a'), LN(c, x + 28, y - 28, x - 28, y + 28, lw=18, col='#e0463a')) for i, (x, y) in enumerate(((750, 400), (1230, 520), (960, 690), (640, 600), (1180, 380))) if w > i * .12]
    finish(c, .45)

@sc(pos=[(480, 520), (960, 520), (1440, 520)], z=1.2, snd='thunk')
def tried(c, q):
    cam(c, 1); FB(c, -600, -500, W + 1200, 2200, '#5d4468'); corkboard(c, 130, 110, 1660, 860)
    for i, (ic, s) in enumerate((('usb', 'STOLEN FILES'), ('badge', 'FALSE NAMES'), ('flask', 'SECRET LAB'))):
        x = 440 + i * 520
        def pic(c, ic=ic, s=s):
            with at(c, 0, -50, 1.9): ICON[ic](c)
            text(c, s, 0, 205, 66, INK)
        pin_note(c, x, 540 + 30 * (i % 2), 430, 520, q.e(i), draw=pic, rot=(-.05, .03, -.02)[i], seed=i)
    u = q.e(2) - .3
    if u > 0: red_string(c, [(440, 310), (960, 340), (1480, 310)], S_(u, .8))
    finish(c, .42)

# ---------------------------------------------------------------- the shopping list
@sc(pos=[(900, 420)] * 4, z=1.12, snd='paper')
def listpad(c, q):
    cam(c, .9); FB(c, -600, -500, W + 1200, 2200, '#8a5a3a'); [LN(c, -600, y, W + 600, y + 20, lw=4, a=.2) for y in range(-400, 1500, 130)]; cam(c, 1); big = len(q.kw['items']) > 2
    with at(c, 960, 560, 1, -.02):
        R(c, -520, -500, 1040, 1100, 10, '#fbf6e6', 8); [LN(c, -470, -270 + i * 130, 470, -270 + i * 130, lw=3, col='#7fb0d0', a=.7) for i in range(7)]; LN(c, -400, -490, -400, 590, lw=4, col='#e0736a', a=.7); R(c, -130, -545, 260, 90, 14, '#9aa2ad', 7); text(c, 'SHOPPING LIST', 30, -330, 108, rgb('#b5281f'))
        for i, (s, ev, mk, me) in enumerate(q.kw['items']):
            y = -160 + i * (170 if big else 190); v = 9 if ev is None else q.e(ev); sz = 100 if big else 112
            if v > 0:
                n = int(len(s) * clamp(v / .6) + .99); text(c, s[:n], -360, y, sz, INK, align='l'); tw = text_width(c, s[:n], sz)
                if v < .9: hx = -360 + tw + 20; R(c, hx - 6, y - 150, 24, 130, 5, '#f4d35e', 5); PG(c, [(hx - 6, y - 22), (hx + 18, y - 22), (hx + 6, y + 4)], '#f2d9b0', 4); C(c, hx + 46, y - 60, 46, '#3d5a6c', 6)
            m = 9 if me is None else q.e(me) - (.95 if ev is not None and ev == me else 0)
            if mk and m > 0:
                with at(c, 462, y - 36, sp(m, 2.5, 7) * 1.1): (LN(c, -44, 0, -10, 36, lw=20, col='#2f9c55'), LN(c, -10, 36, 50, -46, lw=20, col='#2f9c55')) if mk == 'y' else (LN(c, -42, -42, 42, 42, lw=22, col='#d8342a'), LN(c, 42, -42, -42, 42, lw=22, col='#d8342a'))
    with at(c, 1660, 900, 1.3, -.5): i_torch(c)
    if not big: bucket(c, 230, 1000, 1.5) if q.st.get('bucket') else None
    finish(c, .5)

@sc(snd='boom')
def chapter(c, q):
    cam(c, 1); FB(c, -300, -300, W + 600, H + 600, '#0e0c12'); k = ease(q.t / .5); n = q.kw['n']; text(c, 'PART ' + str(n), 960, 400, 60, rgb('#8fd8c8'), a=k)
    s = q.kw['title']; m = int(len(s) * clamp((q.t - .15) / .8) + .99); w = text_width(c, s, 124); text(c, s[:m], 960 - w / 2, 580, 124, (1, 1, 1), align='l'); LN(c, 960 - 330 * k, 660, 960 + 330 * k, 660, lw=5, col='#8fd8c8')
    for i in range(7):
        with at(c, 960 + (i - 3) * 84, 800, max(.01, sp(q.t - .2 - i * .05)) * (.6 if i < n else .42), .05 * math.sin(q.tg * 2 + i)):
            if i < n: i_lock(c)
            else: C(c, 0, 10, 30, '#33303c', 5)

@sc(snd='thunk')
def card(c, q): word_card(c, q.tg, q.words(0), punch=q.kw.get('punch'), size=104)

# ================================================================================ chapter 1
@sc(flat=True, snd='pop2')
def engineers(c, q):
    vgrad(c, 0, 0, W, H, rgb('#dff0f2'), rgb('#a9cdd4')); k = q.t / max(q.T, 1); p = P3((4 * math.sin(q.t * .25), lerp(2.6, 13, smooth(k * 1.3)), -10 + q.t * .5), yaw=-.06 * math.sin(q.t * .3), pitch=lerp(-.06, -.42, smooth(k * 1.3)), f=.9, fog='#b9d8de', fog_far=80); p.floor('#e8f0f0')
    for i in range(-12, 13): p.quad([(i * 2.4 - .03, .01, -4), (i * 2.4 + .03, .01, -4), (i * 2.4 + .03, .01, 60), (i * 2.4 - .03, .01, 60)], '#b5cdd2', .1)
    def bx(c): box(c, q, 0, 0, 1, lock=0, on=0, gaze=(0, .5), brow=.2, smile=-.2)
    p.sprite(0, 0, 2.0, bx, 2.6)
    n = 0
    for j in range(10):
        for i in range(25):
            x, z = (i - 12) * 1.25, 5.5 + j * 1.9
            def who(c, n=n, i=i, j=j):
                if j < 4: actor(c, 0, 0, 1, LOOKS[('eng', 'eng2', 'eng3')[(n * 7) % 3]], HANDS[('up', 'hold', 'wave', 'think')[(n * 3 + int(q.tg * 1.2 + n * .3)) % 4]], blink=((q.tg + n) % 3) < .12)
                else: person(c, 0, 0, 1, jacket='#f4f6f8', shirt='#8fb8d8', hair=('#2a1d16', '#8a5a2b', '#17110f')[n % 3], skin=('#f2c9a0', '#8a5a3c', '#c68e63')[(n * 5) % 3], armL=.3 + .3 * math.sin(q.tg * 4 + n))
            p.sprite(x, 0, z, who, 1.6); n += 1
    p.flush(c); plate(c, 560, 170, '250 ENGINEERS', q.e(0), 100); u = q.e(1)
    if u > 0: m = min(5, int(u / .13)); calendar(c, 1480, 240, 'MONTH', str(m + 1), 1.5 * max(.01, sp(u)) * (1 + .06 * math.sin(clamp((u / .13) % 1) * math.pi) * (m < 5)))
    finish(c, .25)

def _remote(c, q, es, ebb, eh):
    cam(c, 1); FB(c, -500, -500, 1460, 2200, '#f2c879'); [LN(c, i * 160 - 400, -500, i * 160 - 400, 860, lw=3, col='#e5b866') for i in range(9)]; c.new_path(); c.rectangle(-500, 860, 1460, 900); fs(c, rgb('#9b6b48'), 7); window(c, 110, 130, 300, 260, False, 4); plate(c, 640, 190, 'VELDHOVEN', 9, 70)
    R(c, 380, 700, 470, 60, 8, '#7a4e30', 7); R(c, 420, 760, 40, 260, 4, '#6b4526', 6); R(c, 770, 760, 40, 260, 4, '#6b4526', 6); u = q.e(eh); pr = 26 * math.exp(-max(0, u) * 4) if u > 0 else 0; R(c, 590, 655, 170, 46, 8, '#3a3f4a', 6); c.new_path(); rr(c, 610, 606 + pr, 130, 52 - pr * .6, 16); fs(c, rgb('#e0463a'), 7)
    man(c, q, 395, 1030, 1.6, 'eng2', hands=((-62, -92), (172, -255 + pr * .4)) if u > -.5 else HANDS['think'], turn=.5, gaze=(.8, .5)); FB(c, 960, -500, 1500, 2200, '#2c3350'); [LN(c, 960 + i * 180, -500, 960 + i * 180, 860, lw=3, a=.25) for i in range(1, 9)]; c.new_path(); c.rectangle(960, 860, 1500, 900); fs(c, rgb('#4a4252'), 7); glow(c, 1460, 350, 700, rgb('#ffe0a0'), .3); LN(c, 960, -500, 960, 1500, lw=14)
    lk = 1 if u > .75 else 0; box(c, q, 1450, 1000, 1.25, lock=lk, on=0 if lk else .8, squash=wobble(u - .75, .1), brow=-.8 if u > .3 else 0, lid=.1, gaze=(-.7, -.4), smile=-.6 if lk else .2)
    v = q.e(es)
    if v > 0:                                                             # the wire: friendly blue updates, then one red order
        pts = [(740, 560), (960, 300), (1220, 420)]
        for k in range(5): a = (q.tg * .8 + k / 5) % 1; x = lerp(700, 1300, a); y = 560 - 300 * math.sin(a * math.pi); C(c, x, y, 15, '#7fd0ff', 5) if u < 0 else None
        if 0 < u < .75: a = ease(u / .75); C(c, lerp(700, 1400, a), 560 - 300 * math.sin(a * math.pi), 38, '#ff3b30', 7)
    if lk: plate(c, 1450, 300, 'LOCKED', u - .8, 130, '#e0463a', (1, 1, 1), rot=-.05)
    if ebb is not None and q.e(ebb) > 0 and u < .5: plate(c, 1450, 190, 'BLOOMBERG, MAY 2024', q.e(ebb), 70, '#fffdf4')
    finish(c, .36)
@sc(pos=[(500, 600), (960, 500), (1400, 500), (960, 560)], z=1.1, snd='thunk')
def remote(c, q): _remote(c, q, 1, 2, 3)
@sc(pos=[(960, 560)], z=1.1, snd='thunk')
def remoteshort(c, q): _remote(c, q, 0, None, 0)

def _motif(c, s=1.0, col=(1, .93, .7), lw=16):
    """the pattern: a tiny circuit"""
    c.save(); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_MITER)
    for P in ([(-34, -34), (34, -34), (34, 34), (-34, 34), (-34, -34)], [(-100, -60), (-60, -60), (-60, -100)], [(100, -60), (60, -60), (60, -100)], [(-100, 60), (-60, 60), (-60, 100)], [(100, 60), (60, 60), (60, 100)], [(0, -100), (0, -34)], [(0, 34), (0, 100)], [(-100, 0), (-34, 0)], [(34, 0), (100, 0)]): c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgb(*col); c.set_line_width(lw); c.stroke(); [(c.new_path(), c.arc(x, y, lw * .95, 0, TAU), c.fill()) for x, y in (P[0], P[-1])]
    c.restore()
@sc(pos=[(850, 560), (350, 620), (1500, 520), (1500, 520), (1500, 560)], z=1.16, snd='pop2')
def stencil(c, q):
    cam(c, .8); vgrad(c, -600, -500, W + 1200, 2200, rgb('#2a2f52'), rgb('#4b4a76')); cam(c, 1); c.new_path(); c.rectangle(-600, 900, W + 1200, 900); fs(c, rgb('#5a4660'), 7); R(c, 1260, 130, 560, 760, 10, '#e9dcc0', 8)
    s, tch, pc, shr, hr = (q.e(i) for i in range(5)); z = keys(shr, [(0, 1.9), (2.0, .1)]) if shr > 0 else 1.9; on = tch > 0
    if on: hh = 112 * z; c.new_path(); poly(c, [(330, 560), (800, 420), (1540, 500 - hh), (1540, 500 + hh), (800, 660)]); fill(c, rgb('#ffe9a0'), .42); glow(c, 1540, 500, 160 + 210 * z, rgb('#ffe9a0'), .8)
    with at(c, 250, 560, 2.0, math.pi / 2): i_torch(c) if on else (R(c, -18, -8, 36, 88, 8, '#4a505c', 5), PG(c, [(-18, -8), (18, -8), (34, -50), (-34, -50)], '#8a8f98', 5))
    if s > 0:
        with at(c, 800, 540, max(.01, sp(s))): R(c, -120, -150, 240, 300, 10, '#3a3f4a', 8); _motif(c, .92, (1, .93, .7) if on else (.65, .7, .8)); LN(c, 0, 150, 0, 370, lw=18)
    if pc > 0 or (on and pc > -.4):
        with at(c, 1540, 500, 1): _motif(c, z, (.42, .22, .5))
    if hr > 0:                                                            # magnifier with a huge hair beside the pattern
        with at(c, 1540, 520, max(.01, sp(hr)), wobble(hr, .1)): LN(c, 170, 170, 290, 290, lw=44); LN(c, 170, 170, 290, 290, lw=28, col='#b5452f'); C(c, 0, 0, 240, '#fff6dc', 16); c.save(); c.new_path(); c.arc(0, 0, 230, 0, TAU); c.clip(); c.new_path(); c.move_to(-140, -260); c.curve_to(-60, -80, -190, 80, -90, 280); c.set_source_rgb(*rgb('#4a2d1c')); c.set_line_width(130); c.stroke(); c.restore(); text(c, 'HAIR', -118, 14, 60, (1, 1, 1)); c.save(); c.translate(130, 0); _motif(c, .12, (.42, .22, .5), 20); c.restore(); text(c, 'US', 130, 80, 44, INK)
    finish(c, .45)

@sc(pos=[(960, 620), (960, 520), (1300, 560), (960, 560)], z=1.15, snd='pop2')
def rice(c, q):
    room(c, '#f0b8a0', '#a5653a', 760, '#e8ab92'); cam(c, 1); a, b, t2, m = (q.e(i) for i in range(4)); shadow(c, 960, 800, 620)
    with at(c, 960, 620, max(.01, sp(a + .2)), -.06):
        EL(c, 0, 0, 560, 190, '#fffaf0', 9); EL(c, -90, -110, 330, 30, '#ffffff', .1)
        if t2 < 0 and b > 0:
            c.save(); c.new_path(); c.save(); c.scale(1, 190 / 560); c.arc(0, 0, 552, 0, TAU); c.restore(); c.clip(); k = S_(b, 1.3); c.new_path(); c.move_to(-430, 20); c.curve_to(-200, -140, -60, 150, -430 + 860 * k, -20 + 60 * math.sin(k * 7)); c.set_source_rgb(*rgb('#3b4fc0')); c.set_line_width(170); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
        if t2 > 0: n = int(15 * clamp(t2 / 1.2)); text(c, 'made with light'[:n], -300, 28, 104, rgb('#7a3fc0'), align='l') if n else None
    k = S_(b, 1.3); 
    if t2 < 0 and b > -.5:
        with at(c, 560 + 820 * k, 560 + 40 * math.sin(k * 9), 1.1, .5): PG(c, [(-60, 20), (60, 20), (74, -150), (-74, -150)], '#3b4fc0', 8); R(c, -80, -230, 160, 90, 8, '#c9ced6', 7); R(c, -34, -560, 68, 340, 20, '#b5763a', 7)
    if t2 > 0: x = 680 + 560 * clamp(t2 / 1.2); beam(c, [(x + 60, -300), (x, 600)], 1, lw=9); glow(c, x, 600, 90, rgb('#b06cff'), .9)
    plate(c, 960, 170, 'TOO FAT' if t2 < 0 else 'THIN ENOUGH', b - .8 if t2 < 0 else t2 - .2, 110, '#f4d35e' if t2 < 0 else '#cfa8ff'); finish(c, .35)

# ================================================================================ chapter 2
def _chamber(c, q, sp_=1.0):
    cam(c, .6); vgrad(c, -700, -500, W + 1400, 2200, rgb('#1a1440'), rgb('#3f2a6a')); rg = np.random.default_rng(3)
    for i in range(60): y = rg.uniform(-100, H + 100); L = rg.uniform(80, 300); x = (rg.uniform(0, 2600) - q.tg * 1700 * sp_ * rg.uniform(.6, 1.3)) % 2800 - 400; LN(c, x, y, x + L, y, lw=4, col='#b9a8ff', a=.35)
@sc(pos=[(960, 560), (960, 560), (960, 560)], z=1.12, snd='pop2')
def tin(c, q):
    hit = q.kw['mode'] == 'hit'; l1, pk, l2 = (q.e(i) for i in range(3)) if hit else (-9, -9, -9); short = len(q.kw['_w']) and q.kw['_w'][0] == 'lasers'
    if short: l1, pk, l2 = q.e(0), q.e(0) - .25, q.e(1) - .5
    _chamber(c, q, 1 if not hit else .25); cam(c, 1); x, y = 960, 560 + 14 * math.sin(q.tg * 3)
    if not hit:
        x = keys(q.t, [(0, 2200), (.5, 960, snap)]); drop(c, x, y, 1.9, 1.12, .04 * math.sin(q.tg * 6), smile=.9, mouth=q.m('T'), gaze=(-.5, 0)); 
        u = q.e(1)
        if u > 0: [LN(c, 420 + k * 34, 180 + k * 8, 420 + k * 34, 180 + k * 8, lw=1) for k in range(1)]
        plate(c, 960, 960, '250 KM/H', q.e(2), 120); plate(c, 960, 160, 'TIN. MELTED.', q.e(0), 84, '#cfd8e4')
    else:
        flat = 1 + 1.0 * min(1, sp(pk + .15)) if pk > -.15 else 1 + .2 * max(0, wobble(l1, 1))
        if l2 < .35: drop(c, x, y, 1.9, flat, 0, mouth=q.m('T'), gaze=(-.2, 0) if l2 < -.6 else (-.9, -.5), smile=.3 if l2 < -.6 else -.6, brow=-.2 if l2 < -.6 else -1, sweat=max(0, l2 + .9))
        for u, col, w in ((l1, '#ff8a5a', 16), (l2 - .25, '#ff3b5a', 60)):
            if 0 < u < .45: c.new_path(); beam(c, [(-400, 60), (x - 120, y - 40)], ease(u / .12), col, w * (1 - u / .6))
        if l2 > .35:
            v = l2 - .35; r = 1500 * ease(v / .5); glow(c, x, y, max(60, r), rgb('#e0c8ff'), .95 * (1 - .4 * clamp(v / 2))); n = 16
            for k in range(n): a = k / n * TAU + v * .3; c.new_path(); poly(c, [(x, y), (x + 1600 * math.cos(a) * ease(v / .4), y + 1600 * math.sin(a) * ease(v / .4)), (x + 1600 * math.cos(a + .16) * ease(v / .4), y + 1600 * math.sin(a + .16) * ease(v / .4))]); fill(c, rgb('#b06cff'), .28)
            star(c, x, y, 210 + 40 * math.sin(q.tg * 22), 90, 12); fs(c, rgb('#fffbe8'), 8)
            if v < .16: screen(c); c.set_source_rgba(1, 1, 1, 1 - v / .16); c.paint()
            if short: cam(c, 1); plate(c, 960, 900, '50,000 EVERY SECOND', q.e(2), 100)
    finish(c, .4)

@sc(pos=[(480, 560), (480, 560), (960, 500), (1430, 560)], z=1.1, snd='bell')
def sunny(c, q):
    cam(c, .6); vgrad(c, -700, -500, W + 1400, 2200, rgb('#130f30'), rgb('#4a2048')); cam(c, 1); a, d, th, sn = (q.e(i) for i in range(4)); glow(c, 470, 520, 420, rgb('#c48cff'), .9); star(c, 470, 520, 60 + 14 * math.sin(q.tg * 21), 24, 12); fs(c, rgb('#fffbe8'), 6); text(c, 'one speck of tin', 470, 660, 60, (1, 1, 1))
    k = sp(sn + 1.2); sx = 1430 + 700 * (1 - min(1, max(.01, k))); glow(c, sx, 520, 560, rgb('#ffb040'), .8)
    with at(c, sx, 520, 1, q.tg * .2): [(c.rotate(TAU / 14), PG(c, [(-30, -250), (30, -250), (0, -330)], '#ffb030', 6)) for _ in range(14)]
    C(c, sx, 520, 235, '#ffd23c', 9); face(c, sx, 530, 170, gaze=(-.9, 0), brow=-.8, smile=-.5, skin='#ffd23c', sweat=max(.01, sn)); plate(c, 470, 830, '220,000 C', d, 110, '#e0c8ff')
    if sn > 0: plate(c, 1430, 900, 'ABOUT 5,500 C', sn, 84)
    if th > 0: plate(c, 950, 190, '30+ TIMES HOTTER', th, 100, '#ff8a5a'); LN(c, 790, 520, 1080 - 40, 520, lw=14, col='#ffffff'); PG(c, [(790, 480), (790, 560), (730, 520)], '#ffffff', 4)
    finish(c, .45)

@sc(pos=[(960, 620), (960, 600), (960, 420), (1480, 700)], z=1.08, snd='tick')
def counter(c, q):
    _chamber(c, q, .3); cam(c, 1); a, b, f, bl = (q.e(i) for i in range(4)); sp2 = 1.2 if f < 0 else 16
    R(c, 150, 600, 200, 130, 10, '#8a93a0', 8); text(c, 'TIN', 250, 690, 70, INK)
    for k in range(16 if f > 0 else 4):
        x = 360 + ((q.tg * sp2 * .25 + k / (16 if f > 0 else 4)) % 1) * 590; C(c, x, 665, 15, '#c3ccd6', 4)
    on = a > 0 and (f > 0 or a < .7 or (b > 0 and (q.tg * 1.2) % 1 < .25)); fl = (.6 + .4 * math.sin(q.tg * 70)) if f > 0 else 1
    if on: glow(c, 960, 665, 520, rgb('#c48cff'), .95 * fl); star(c, 960, 665, 110 * fl + 20, 46, 12); fs(c, rgb('#fffbe8'), 7)
    if f > 0: odometer(c, 960, 260, min(50000, 50000 * ease(f / 1.1)), 5, 170, ''); text(c, 'DROPS EVERY SECOND', 960, 465, 84, (1, 1, 1))
    if bl > -.2:
        with at(c, 1560, 800, max(.01, sp(bl + .2)) * 1.2): shut = (q.tg * 1.1) % 1 < .25; EL(c, 0, 0, 180, 100 if not shut else 12, '#ffffff', 10); (C(c, 0, 0, 62, '#6b4526', 7), C(c, 0, 0, 28, '#171515', 2)) if not shut else None; [LN(c, math.cos(g) * 190, -abs(math.sin(g)) * 105, math.cos(g) * 230, -abs(math.sin(g)) * 150, lw=9) for g in np.linspace(.4, 2.74, 6)]
    finish(c, .4)

def ray(c, x, y, s, **f):
    """the light: a small violet star with a face"""
    with at(c, x, y, s, .06 * math.sin(E.TNOW * 5)): glow(c, 0, 0, 230, rgb('#b06cff'), .8); star(c, 0, 0, 130, 88, 10); fs(c, rgb('#d8b0ff'), 7); f.setdefault('skin', '#d8b0ff'); face(c, 0, 0, 62, **f)
@sc(pos=[(960, 560), (500, 560), (960, 560), (1450, 560)], z=1.12, snd='down')
def absorb(c, q):
    sky(c, '#3f78b8', '#bfe0ee', None, q.t, 2); cam(c, 1); c.new_path(); c.rectangle(-600, 880, W + 1200, 900); fs(c, rgb('#6fa07a'), 7); d, a, g, l = (q.e(i) for i in range(4))
    if a < -.3: ray(c, 960, 520, 1.5 * (1 - .1 * S_(d)), smile=.8 if d < 0 else -.7, brow=0 if d < 0 else -.9, lid=.5 * S_(d, .6)); (plate(c, 960, 840, 'DIES EASILY', d, 100, '#d8b0ff') if d > 0 else None)
    for i, (u, x) in enumerate(((a, 420), (g, 960), (l, 1500))):
        if u > -.3:
            k = max(.01, sp(u + .3)); eat = S_(u - .15, .4); chew = .5 + .5 * math.sin(q.tg * 14) if .5 < u < 1.6 else (1 - eat if u < .5 else 0)
            if eat < 1: ray(c, x, 160 + 330 * S_(u, .4), .62 * (1 - eat) + .02, brow=-1, smile=-.8)
            with at(c, x, 560, k):
                if i == 0: cloud(c, 0, 0, 2.6, 1); face(c, 0, 30, 110, mouth=chew, smile=.6, skin='#ffffff')
                elif i == 1: R(c, -150, -190, 300, 380, 12, '#a8dcec', 9); LN(c, -110, -130, -30, -170, lw=12, col='#ffffff'); face(c, 0, 20, 110, mouth=chew, smile=.6, skin='#a8dcec')
                else: LN(c, 110, 120, 210, 260, lw=44); LN(c, 110, 120, 210, 260, lw=26, col='#b5452f'); C(c, 0, 0, 180, '#c8ecf4', 18); face(c, 0, 10, 110, mouth=chew, smile=.6, skin='#c8ecf4')
            text(c, ('AIR', 'GLASS', 'LENSES')[i], x, 1000, 100, (1, 1, 1))
    finish(c, .32)

@sc(pos=[(960, 540), (620, 400), (1000, 700), (1300, 400), (1500, 800)], z=1.1, snd='ding')
def bounce(c, q):
    cam(c, .7); vgrad(c, -700, -500, W + 1400, 2200, rgb('#141230'), rgb('#2a2458')); cam(c, 1); R(c, 90, 90, 1740, 900, 60, '#221d48', 14); v = q.e(0); P = [(240, 820), (560, 260), (860, 800), (1180, 260), (1500, 830)]; T = [-1] + [q.e(i) for i in (1, 2, 3, 4)]
    k = 0
    for i in range(1, 5): k += .25 * ease((T[i] + .3) / .35) if T[i] > -.3 else 0
    for i, (x, y) in enumerate(P[1:4]):
        u = T[i + 1]; s = -1 if i % 2 == 0 else 1
        with at(c, x, y + s * 34, 1.0, wobble(u, .06)): c.new_path(); c.move_to(-130, 0); c.curve_to(-50, s * 34, 50, s * 34, 130, 0); c.line_to(130, s * 50); c.curve_to(50, s * 84, -50, s * 84, -130, s * 50); c.close_path(); fs(c, rgb('#d8e6f0'), 8)
        if 0 < u < .6: glow(c, x, y, 220, (1, 1, 1), .8 * (1 - u / .6))
    star(c, 240, 820, 64 + 8 * math.sin(q.tg * 20), 28, 12); fs(c, rgb('#fffbe8'), 6); end = beam(c, P, k, lw=20) if k > 0 else None
    EL(c, 1500, 880, 190, 44, '#9aa8c8', 8); [LN(c, 1400 + j * 40, 862, 1400 + j * 40, 898, lw=3, a=.5) for j in range(6)]
    if T[4] > .05: glow(c, 1500, 860, 240, rgb('#b06cff'), .8); plate(c, 1500, 640, 'CHIP', T[4], 80)
    plate(c, 960, 520, 'NO AIR IN HERE', v, 78, '#cfd8ff') if T[1] < -.2 else None; finish(c, .35)

# ================================================================================ chapter 3
@sc(pos=[(960, 560), (960, 560), (560, 760), (1280, 480), (1280, 480)], z=1.1, snd='swoosh')
def nigeria(c, q):
    sky(c, '#3f97cf', '#ffe4b0', (250, 200), q.t, 3); P, f = country(NG, 1150, .99); cam(c, 1); a, s, l, b, h = (q.e(i) for i in range(5)); k = clamp(s / .9) if s > 0 else 0; k = inout(k); cx, cy = 860, 570; n = 72; XS = np.linspace(0, 1, n, endpoint=False)
    D = [math.dist(u, v) for u, v in zip(P, P[1:] + P[:1])]; tot = sum(D); cum = np.cumsum([0] + D); best = []
    Q_ = []
    for t in XS: d = t * tot; i = min(len(P) - 1, int(np.searchsorted(cum, d, 'right') - 1)); u = (d - cum[i]) / D[i]; p0, p1 = P[i], P[(i + 1) % len(P)]; Q_.append((lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u)))
    r = 230; a0 = math.atan2(Q_[0][1], Q_[0][0]); M_ = [(lerp(r * math.cos(a0 + t * TAU), p[0], k), lerp(r * math.sin(a0 + t * TAU), p[1], k)) for t, p in zip(XS, Q_)]
    with at(c, cx, cy, max(.01, sp(q.t + .2))):
        c.translate(14, 20); c.new_path(); poly(c, M_); fill(c, (0, 0, 0), .25); c.translate(-14, -20); c.new_path(); poly(c, M_); g = cairo.LinearGradient(-500, -400, 500, 400); [g.add_color_stop_rgb(o, *rgb(x)) for o, x in ((0, '#f4fbff'), (.45, '#a9c6dc'), (.55, '#e8f4fb'), (1, '#8fb0cc'))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
        c.save(); c.new_path(); poly(c, M_); c.clip(); gx = ((q.tg * .35) % 1.6) * 1500 - 900; c.new_path(); poly(c, [(gx, -600), (gx + 130, -600), (gx - 250, 600), (gx - 380, 600)]); fill(c, (1, 1, 1), .55); c.restore()
        if k < .05 and a > 0: LN(c, -230, 290, 230, 290, lw=8); LN(c, -230, 268, -230, 312, lw=8); LN(c, 230, 268, 230, 312, lw=8); text(c, '1 METRE', 0, 372, 84, INK)
        if k > .95:
            text(c, 'NIGERIA', -60, 70, 130, rgb('#3f6f8f')); x, y = f(3.4, 6.6)
            if l > 0: C(c, x, y, 15, '#e0463a', 5); text(c, 'Lagos', x + 26, y - 22, 64, INK, align='l'); x2, y2 = f(11.6, 7.2); 
    if b > 0:
        with at(c, 1490, 400, max(.01, sp(b)), wobble(b, .08)):
            LN(c, -150, 160, -290, 300, lw=44); LN(c, -150, 160, -290, 300, lw=26, col='#b5452f'); C(c, 0, 0, 235, '#e8f4fb', 16); c.save(); c.new_path(); c.arc(0, 0, 226, 0, TAU); c.clip(); c.new_path(); c.move_to(-300, 90); [c.line_to(x, 90 - 46 * math.exp(-((x - 60) / 40) ** 2) - 14 * math.exp(-((x + 110) / 26) ** 2)) for x in range(-300, 301, 8)]; c.line_to(300, 300); c.line_to(-300, 300); c.close_path(); fs(c, rgb('#a9c6dc'), 7)
            c.restore(); text(c, 'BUMP', 60, 20, 50, INK)
            if h > 0: LN(c, -190, 64, -20, 64, lw=46, col='#4a2d1c'); text(c, 'A HAIR', -90, -10, 50, rgb('#4a2d1c'))
    finish(c, .3)

@sc(pos=[(960, 400), (960, 560), (1200, 620), (1200, 620)], z=1.1, snd='pop2')
def town(c, q):
    sky(c, '#7fb8dc', '#f7efd8', (1600, 190), q.t, 3); cam(c, .7); [PG(c, [(x - 260, 760), (x, 380 - (i * 53) % 110), (x + 260, 760)], ('#5f9a6a', '#4f8a5f')[i % 2], 6) for i, x in enumerate(range(-200, 2300, 300))]; cam(c, 1); c.new_path(); c.rectangle(-600, 740, W + 1200, 900); fs(c, rgb('#8fbf7a'), 7); z, e, n, l = (q.e(i) for i in range(4))
    for i, x in enumerate((60, 250, 1560, 1760)): R(c, x - 80, 560 - 20 * (i % 2), 160, 200 + 20 * (i % 2), 4, ('#f7ead0', '#f3d8b8')[i % 2], 6); PG(c, [(x - 104, 564 - 20 * (i % 2)), (x, 440 - 20 * (i % 2)), (x + 104, 564 - 20 * (i % 2))], '#b5553a', 6); R(c, x - 22, 670, 44, 90, 3, '#6b4526', 5); [LN(c, x + dx, 570, x + dx, 660, lw=6, col='#7a4e30') for dx in (-50, 50)]
    R(c, 470, 400, 900, 400, 8, '#dfe7ee', 9); R(c, 470, 340, 900, 70, 8, '#3b5f8a', 8); [R(c, 520 + i * 150, 460, 100, 110, 4, '#ffe9a0', 6) for i in range(3)]; plate(c, 920, 280, 'ZEISS', z, 120, '#fffdf4', rgb('#2c5aa0')); R(c, 1130, 560, 200, 240, 4, '#2a3550', 8); plate(c, 320, 250, 'POP. ABOUT 8,000', e, 60)
    t = (q.tg * .22) % 1; R(c, 1000, 800, 900, 40, 14, '#4a4f58', 6)
    with at(c, 1230 + 640 * t, 720, .9): EL(c, 0, 0, 84, 84, '#cfe2f0', 8); EL(c, -22, -22, 30, 20, '#ffffff', .1); LN(c, 0, 84, 0, 84, lw=1)
    for i in range(7):
        x = 90 + i * 132; man(c, q, x, 1060, .95, ('suit', 'suit2', 'suit3')[i % 3], hands=HANDS[('rest', 'hips', 'wave', 'think')[(i + int(q.tg * .7)) % 4]], turn=.5, gaze=(.9, -.3), brow=-.3)
    plate(c, 1450, 480, 'ONLY SOURCE', n, 84, '#ffb08a', rot=-.04) if n > 0 and l < 0 else None; plate(c, 1450, 480, 'SETS THE LIMIT', l, 84, '#ffb08a', rot=-.04) if l > 0 else None; finish(c, .3)

@sc(flat=True, snd='ratchet')
def suppliers(c, q):
    vgrad(c, 0, 0, W, H, rgb('#ffcf8a'), rgb('#f7a08a')); p = P3((0, lerp(3, 11, smooth(q.t / max(q.T, 1))), -9 + q.t * 4.2), yaw=.07 * math.sin(q.t * .5), pitch=-.12 - .035 * q.t, f=.85, fog='#f9b48a', fog_far=110); p.floor('#8a7f86'); p.floor('#5a5660', y=.02, x0=-3.2, x1=3.2); N_ = ('MIRRORS', 'LASERS', 'PIPES', 'CABLES', 'PUMPS', 'VALVES', 'SCREWS', 'SENSORS', 'FRAMES', 'SEALS', 'MAGNETS', 'CHILLERS')
    for i in range(22):
        for sd in (-1, 1): z = i * 5.2 - 4; h = 2.6 + (i * 7 + sd) % 4; col = ('#c8563c', '#4f8fb8', '#e0a63a', '#5f9a6a', '#8a5fa8')[(i * 3 + sd) % 5]; p.box(sd * 7, 0, z, 5, h, 4.4, col, 4, windows=(3, 2, '#ffe9a0')); z > -9 + q.t * 4.2 + 6.5 and p.label(N_[(i * 2 + (sd > 0)) % 12], (sd * 4.46, h - .9, z + 1.9 if sd > 0 else z - 1.9), (0, 0, -1 if sd > 0 else 1), (0, 1, 0), .95, (1, 1, 1), bias=-1.5)
    for i in range(16): z = (i * 7 + q.t * 11) % 112 - 4; x = -1.5 if i % 2 else 1.5; p.box(x, .3, z, 1.7, 1.8, 3, '#f2f0ea', 3); p.box(x, .3, z + 1.9, 1.6, 1.3, .9, '#c8463c', 3)
    p.flush(c); u = q.e(0); odometer(c, 960, 210, 5100 * ease((u + .3) / 1.4) if u > -.3 else 0, 4, 170, ''); plate(c, 960, 420, 'SUPPLIERS', u, 84); finish(c, .3)

@sc(pos=[(960, 640), (960, 520), (960, 560)], z=1.08, snd='pop2')
def band(c, q):
    room(c, '#7a3040', '#a5653a', 820, '#6f2838'); cam(c, 1); [PG(c, [(x, -300), (x + 190, -300), (x + 150, 760), (x + 20, 760)], '#b5303c', 7) for x in (-120, 1850)]; o, h, t_ = (q.e(i) for i in range(3)); sync = t_ > 0
    IC = (lambda c: (C(c, 0, 0, 70, '#c9ced6', 7), C(c, 0, 0, 24, '#7a3040', 5)), lambda c: EL(c, 0, 0, 84, 84, '#cfe2f0', 8), lambda c: R(c, -80, -44, 160, 88, 14, '#e0563a', 7), lambda c: R(c, -50, -80, 100, 160, 12, '#4f8fb8', 7), lambda c: R(c, -64, -64, 128, 128, 12, '#5f9a6a', 7), lambda c: PG(c, [(0, -84), (80, 60), (-80, 60)], '#e0a63a', 7), lambda c: R(c, -90, -34, 180, 68, 30, '#8a5fa8', 7))
    for i in range(7):
        x = 220 + i * 247; ph = q.tg * (9 if sync else 6 + i * 1.7) + (0 if sync else i * 2.3); y = 760 - 60 * abs(math.sin(ph)) ; r = (.12 if sync else .4) * math.sin(ph)
        with at(c, x, y - 1 * 0, max(.01, sp(q.e(0) + .5 - i * .06)), r): IC[i](c); face(c, 0, 6, 44, skin='#ffffff', mouth=abs(math.sin(ph)), smile=.8 if sync else -.5, brow=0 if sync else .9, gaze=(0, .6) if sync else (math.sin(ph), 0))
        if q.e(0) > 0: nx, ny = x + 70 * math.sin(q.tg * 2 + i), 600 - ((q.tg * 130 + i * 60) % 260); (C(c, nx, ny, 15, '#f4d35e', 5), LN(c, nx + 13, ny, nx + 13, ny - 62, lw=8), LN(c, nx + 13, ny - 62, nx + 40, ny - 46, lw=10)) if sync else (LN(c, nx - 24, ny - 24, nx + 24, ny + 24, lw=13, col='#e0463a'), LN(c, nx + 24, ny - 24, nx - 24, ny + 24, lw=13, col='#e0463a')) if i % 2 else None
    b = math.sin(q.tg * 9) * 60; box(c, q, 960, 1120, .95, hands=((-380, -300 + b), (380, -300 + (b if sync else -b))), lock=0, gaze=(math.sin(q.tg * 2), -.8), smile=.6 if sync else -.3); plate(c, 960, 190, 'ASML KEEPS THIS JOB', h, 88) if h > 0 else None; finish(c, .36)

@sc(foc=dict(P=(700, 620, 1.35), B=(1480, 620, 1.5)), snd='paper')
def scroll(c, q):
    room(c, '#4f7a84', '#8a6f5c', 800, '#47707a'); cam(c, 1); u = q.t; L = clamp(u / 1.4)
    c.new_path(); c.move_to(560, 480); c.line_to(820, 480); c.line_to(840, 930); c.curve_to(850, 1010, 1100 + 900 * L, 960, 1200 + 1000 * L, 990); c.line_to(1200 + 1000 * L, 1110); c.curve_to(1000, 1090, 560, 1140, 560, 930); c.close_path(); fs(c, rgb('#fbf6e6'), 7)
    for i in range(11): LN(c, 596, 540 + i * 36, 596 + 150 + (i * 53) % 60, 540 + i * 36, lw=6, a=.55)
    thief(c, q, 690, 1010, 1.5, 'pip', 'P', hands=((-70, -330), (70, -330)), turn=.2, brow=-.8, gaze=(.6, .1), sweat=.5); R(c, 560, 470, 270, 110, 8, '#fbf6e6', 7); text(c, 'LIST', 695, 545, 64, rgb('#b5281f')); thief(c, q, 1480, 1030, 1.7, 'boss', 'B', turn=-.4, gaze=(-.9, .2)); plate(c, 1080, 350, '5,102 LINES', q.e(0), 92) if q.li(1) < -.1 else None; finish(c, .36)
