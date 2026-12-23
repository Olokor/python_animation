"""scenes_u.py - every set for "Why Uber Gave Up on Nigeria". Each scene is f(c, q): q.t seconds in shot, q.tg film time,
q.e(i) seconds since event word i (the w= list in script.py), q.li(i) seconds since line i started. ASCII only."""
from kit import *
LOOKS.update(kunle=dict(skin='#5a3a26', hair='#16100c', style='short', beard='stubble', jacket=None, shirt='#e8b93a', pants='#2d3a5a'),
             pas=dict(skin='#7a4a2e', hair='#17110f', style='long', jacket='#2f7d74', shirt='#fff3e0', pants='#3a2a50'),
             farouk=dict(skin='#6b4430', hair='#1a120e', style='short', jacket=None, shirt='#4a6fa5', pants='#2b2b33', beard='stubble'),
             d1=dict(skin='#7a4a2e', hair='#1a120e', style='short', jacket=None, shirt='#c8463c'), d2=dict(skin='#5a3a26', hair='#1a120e', style='bald', jacket=None, shirt='#3b6ea5'),
             d3=dict(skin='#8a5a3c', hair='#1a120e', style='curly', jacket=None, shirt='#4b8b5a'), d4=dict(skin='#6b4430', hair='#1a120e', style='short', jacket=None, shirt='#7a4f8f', beard='full'),
             boss=dict(skin='#f0c8a4', hair='#3a2a20', style='short', jacket='#2c3e63', tie='#c8463c'))
NG = '#1f8a4c'
def lab(c, q, hold=3.0):
    if q.kw.get('label'): lower_label(c, q.kw['label'], ease((q.t - .3) / .4) * (1 - smooth((q.t - hold) / .4)))

# ------------------------------------------------------------------ props
def car(c, x, y, s=1.0, col='#2d2f36', v=0.0, glass=True, driverless=False):
    """a plain saloon car facing right, side view. v = speed (wheels spin)."""
    with at(c, x, y, s):
        shadow(c, 0, 0, 330, .3)
        c.new_path(); c.move_to(-200, -150); c.line_to(-150, -285); c.line_to(120, -285); c.line_to(190, -150); c.close_path()
        if glass: fill(c, rgb('#bfe3f2'), .22)
        for xx, yy, x2, y2 in ((-200, -150, -150, -285), (-150, -285, 120, -285), (120, -285, 190, -150), (-20, -285, -20, -150)): LN(c, xx, yy, x2, y2, lw=14, col=col); LN(c, xx, yy, x2, y2, lw=4, a=.5)
        c.new_path(); rr(c, -320, -160, 640, 125, 40); fs(c, rgb(col), 7)
        LN(c, -300, -105, 300, -105, lw=4, col='#ffffff', a=.25); R(c, 270, -140, 40, 26, 8, '#ffe28a', 4); R(c, -318, -140, 26, 26, 6, '#d9473a', 4)
        LN(c, 20, -125, 50, -125, lw=6, col='#9aa0a8'); LN(c, -150, -125, -120, -125, lw=6, col='#9aa0a8')
        for wx in (-190, 190):
            C(c, wx, -40, 58, '#1c1c22', 6); C(c, wx, -40, 30, '#c9ced6', 4)
            for k in range(4): a = k * TAU / 4 - E.TNOW * v * 6; LN(c, wx + math.cos(a) * 8, -40 + math.sin(a) * 8, wx + math.cos(a) * 26, -40 + math.sin(a) * 26, lw=4)
        if driverless:
            R(c, -40, -320, 80, 34, 10, '#3a3f4a', 5); a = E.TNOW * 7; LN(c, 0, -303, math.cos(a) * 34, -303 + math.sin(a) * 10, lw=5, col='#7df9ff'); glow(c, 0, -305, 90, (.4, .9, 1), .35)
def danfo(c, x, y, s=1.0):
    with at(c, x, y, s):
        shadow(c, 0, 0, 300, .25); c.new_path(); rr(c, -300, -300, 600, 260, 30); fs(c, rgb('#f2c12e'), 7); FB(c, -298, -150, 596, 22, '#26262c')
        for k in range(5): R(c, -270 + k * 112, -280, 92, 100, 8, '#bfe0f0', 4)
        for wx in (-180, 180): C(c, wx, -40, 52, '#1c1c22', 6); C(c, wx, -40, 24, '#c9ced6', 4)
def skyline(c, dusk=False, seed=2):
    cam(c, .6)
    for i in range(16):
        x = -300 + i * 165; h = 220 + ((i * 53 + seed * 31) % 260); col = ('#6f87a6', '#8199b5', '#5f7795')[i % 3] if not dusk else ('#3a3358', '#463d66', '#2f2a4a')[i % 3]
        c.new_path(); c.rectangle(x, 760 - h, 140, h); fs(c, rgb(col), 4)
        for r_ in range(int(h / 60)):
            for k in range(3):
                if (i + r_ * 3 + k) % 4: FB(c, x + 18 + k * 40, 790 - h + r_ * 60, 20, 26, '#ffe08a' if dusk else '#cfe3f2', .8 if dusk else .55)
def phone_in_hand(c, x, y, k=1.0, rot=0.0):
    with at(c, x, y, k, rot):
        c.new_path(); c.move_to(-230, 460); c.curve_to(-250, 200, -200, 120, -150, 100); c.line_to(150, 100); c.curve_to(210, 140, 240, 260, 230, 460); c.close_path(); fs(c, rgb('#7a4a2e'), 7)
        R(c, -190, -420, 380, 760, 50, '#17181d', 8)
        for j in range(4): EL(c, -200, 60 + j * 70, 46, 30, '#7a4a2e', 6)
def screen_box(c, x, y):
    c.new_path(); rr(c, x - 168, y - 380, 336, 650, 28)
def naira(c, w=150, h=72, txt='N1000', col='#7fbf7a'):
    R(c, -w / 2, -h / 2, w, h, 6, col, 4); R(c, -w / 2 + 12, -h / 2 + 10, w - 24, h - 20, 4, '#b9e0b1', 2); text(c, txt, 0, h * .18, h * .5, rgb('#1c4a22'))
def pump_box(c, x, y, s, price, col='#c8463c', label='PETROL'):
    with at(c, x, y, s):
        shadow(c, 0, 0, 150, .25); R(c, -110, -520, 220, 520, 16, col, 7); R(c, -86, -470, 172, 110, 10, '#101418', 5)
        text(c, price, 0, -398, 70, rgb('#7dffb0'), font='Patrick Hand'); text(c, label, 0, -320, 38, (1, 1, 1)); R(c, -70, -290, 140, 150, 8, '#f4efe0', 4)
        text(c, 'N / litre', 0, -205, 34, INK); c.new_path(); c.move_to(110, -380); c.curve_to(210, -380, 210, -120, 150, -90); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
        R(c, 130, -110, 46, 70, 8, '#30343c', 5)
def tagp(c, q, i, x, y, s, size=64, col='#f4d35e', rot=-.05):
    plate(c, x, y, s, q.e(i) + .05, size, col, rot=rot)

# ------------------------------------------------------------------ the ride (home base)
@sc(pos=[(960, 620), (900, 620)], foc=dict(D=(1050, 640, 1.75), P=(830, 640, 1.75)), snd='pop2')
def ride(c, q):
    md = q.kw.get('mode', 'drive'); dusk = md == 'end'; moving = md in ('drive',) or (md == 'end' and q.li(1) > 0)
    if md == 'end' and q.li(1) <= 0: moving = False
    v = 1.0 if moving else 0.0
    sky(c, '#2c2a5a' if dusk else '#8fc3e6', '#f39a6a' if dusk else '#f4e9d2', (1500, 260) if not dusk else (1400, 600), q.t, 0 if dusk else 3)
    skyline(c, dusk); cam(c, .8)
    off = (q.tg * 260 * v) % 900
    for i in range(4):
        bx = (i * 900 - off) % 3600 - 600
        R(c, bx, 560, 300, 150, 10, ('#d8487a', '#3b82d8', '#f4d35e', '#4b8b5a')[i], 6); text(c, ('JOLLOF HUB', 'TOP UP HERE', 'GO SLOW?', 'LAGOS 4 LIFE')[i], bx + 150, 650, 44, INK if i == 2 else (1, 1, 1))
        LN(c, bx + 60, 710, bx + 60, 800, lw=8); LN(c, bx + 240, 710, bx + 240, 800, lw=8)
    cam(c, 1); c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#4a4d55'), 6)
    for i in range(10): x = (i * 300 - q.tg * 900 * v) % 3000 - 500; LN(c, x, 960, x + 150, 960, lw=10, col='#f4efe0', a=.8)
    danfo(c, (1900 - q.tg * 140 * v) % 3000 - 500, 880, .7)
    cx, gy = 960, 900; bump = 4 * math.sin(q.tg * 18) * v
    sp_ = who_talks(q)
    c.save(); c.new_path(); c.rectangle(-500, -500, W + 1000, gy - 120 + bump + 500); c.clip()
    man(c, q, cx - 130, gy + 75 + bump, .95, 'pas', 'P', 'rest', gaze=(.9 if sp_ == 'D' else .3, 0), turn=.3, brow=-.6 if md in ('stop', 'cash') else 0, smile=.3 if md == 'end' else -.1)
    man(c, q, cx + 90, gy + 75 + bump, .95, 'kunle', 'D', 'rest', gaze=(-.9 if sp_ == 'P' else .2, 0), turn=-.25 if sp_ == 'P' else .25, brow=-.5 if md == 'stop' else 0, smile=.4 if md in ('cash', 'end') else 0)
    c.restore()
    car(c, cx, gy + bump, 1.0, '#2d2f36', v)
    if md == 'stop' or (md == 'drive' and q.li(0) > 0 and not q.kw.get('label') and False):
        with at(c, cx - 470, gy - 330, 1, wobble(q.t, .1)): R(c, -70, -110, 140, 220, 18, '#17181d', 5); R(c, -58, -96, 116, 192, 10, '#2a2a30', 3); text(c, 'X', 0, 28, 90, rgb('#ff6b5a'))
    if md == 'cash' and q.li(2) > 0:
        u = q.li(2)
        with at(c, lerp(cx - 120, cx + 40, smooth(u / 1.2)), gy - 230, .8, -.2): naira(c)
    if md == 'end':
        u = q.e(0)
        if u > 0:
            with at(c, cx - 470, gy - 330, max(.01, sp(u)), wobble(u, .1)): R(c, -70, -110, 140, 220, 18, '#17181d', 5); R(c, -58, -96, 116, 192, 10, '#4fae8a', 3); C(c, 0, -10, 34, '#ffffff', 4); PG(c, [(-18, -10), (0, 40), (18, -10)], '#ffffff', 3)
        if q.e(2) > 0: plate(c, 960, 210, 'THE DRIVERS NEVER DID', q.e(2), 64, '#f4d35e')
    if q.kw.get('label') and md == 'drive' and q.e(1) > 0:
        with at(c, cx - 470, gy - 330, max(.01, sp(q.e(1))), wobble(q.e(1), .1)): R(c, -70, -110, 140, 220, 18, '#17181d', 5); R(c, -58, -96, 116, 192, 10, '#dfe8f0', 3); PG(c, [(-30, 30), (0, -40), (30, 30)], '#2d2f36', 3)
    lab(c, q); cam(c, 1.1); finish(c, .5 if dusk else .38)

# ------------------------------------------------------------------ the phone, close
@sc(pos=[(960, 430), (960, 560), (960, 700)], z=1.22, snd='pop2')
def phone(c, q):
    md = q.kw.get('mode'); cam(c, .8); vgrad(c, -400, -300, W + 800, H + 600, rgb('#3a3f4a'), rgb('#1d2028')); glow(c, 960, 520, 700, rgb('#ffd27a'), .25)
    for i in range(6): LN(c, -300 + i * 420, 0, -100 + i * 420, H, lw=40, col='#ffffff', a=.03)
    cam(c, 1); phone_in_hand(c, 960, 620, 1, -.03)
    c.save(); c.translate(960, 620); c.rotate(-.03); screen_box(c, 0, 0); c.clip()
    if md == 'blank':
        dead = q.e(0) > 0
        FB(c, -200, -420, 400, 760, '#e9eef2')
        for i in range(-4, 5): LN(c, -200, i * 80, 200, i * 80 + 40, lw=16, col='#ffffff'); LN(c, i * 60, -420, i * 60 + 30, 340, lw=12, col='#ffffff')
        LN(c, -120, 200, 60, -40, lw=10, col='#3b82d8'); LN(c, 60, -40, 100, -220, lw=10, col='#3b82d8'); k = clamp(q.t / 4)
        cx_, cy_ = (lerp(-120, 60, k * 1.3), lerp(200, -40, k * 1.3)) if k < .77 else (60, -40)
        with at(c, cx_, cy_, .25): car(c, 0, 0, 1, '#2d2f36')
        R(c, -150, 180, 300, 70, 12, '#2d2f36', 3); text(c, 'Arriving in 12 min', 0, 228, 34, (1, 1, 1))
        if dead: a = clamp(q.e(0) / .25); FB(c, -200, -420, 400, 760, '#050507', a); text(c, 'Service ended', 0, -10, 48, (1, 1, 1), a=clamp((q.e(0) - .1) / .3))
    else:
        FB(c, -200, -420, 400, 760, '#fbfbfb'); FB(c, -200, -420, 400, 90, '#3a3f4a'); text(c, 'Inbox', 0, -350, 40, (1, 1, 1))
        u = q.e(0)
        with at(c, 0, lerp(-500, -160, snap(clamp(u / .5))) if u > 0 else -900, 1):
            R(c, -150, -70, 300, 210, 10, '#ffffff', 4); text(c, 'From: Uber', -130, -30, 30, INK, align='l'); LN(c, -130, -12, 130, -12, lw=2, a=.3)
            text(c, 'We are writing to', -130, 26, 30, INK, align='l'); text(c, 'share some difficult', -130, 62, 30, INK, align='l'); text(c, 'news...', -130, 98, 30, INK, align='l')
        for i in range(3): R(c, -150, 90 + i * 70, 300, 56, 8, '#eef0f3', 2)
    c.restore()
    if md == 'email':
        if q.e(1) > 0: stamp(c, 960, 380, 'LEAVING', clamp(q.e(1) / .25), -.18, '#d62f2f', 110)
        if q.e(2) > 0: plate(c, 1500, 560, 'THE SAME DAY', q.e(2), 70, '#ff8a7a', rot=.05)
        text(c, 'email text as reported by TechCabal', 960, 1060, 26, (.8, .8, .85))
    finish(c, .45)

# ------------------------------------------------------------------ cards
@sc(flat=True)
def chapter(c, q):
    cam(c, 1); FB(c, -300, -300, W + 600, H + 600, '#0e0c12'); k = ease(q.t / .5); n = q.kw['n']; text(c, 'PART ' + str(n), 960, 400, 60, rgb('#f4d35e'), a=k)
    s = q.kw['title']; m = int(len(s) * clamp((q.t - .15) / .8) + .99); w = text_width(c, s, 130); text(c, s[:m], 960 - w / 2, 580, 130, (1, 1, 1), align='l')
    LN(c, 960 - 330 * k, 660, 960 + 330 * k, 660, lw=5, col='#f4d35e')
    with at(c, 960, 860, .42, wobble(q.t, .2)): car(c, 0, 0, 1, '#2d2f36', 1)
@sc(snd='thunk', flat=True)
def card(c, q): word_card(c, q.tg, q.words(0), punch=q.kw.get('punch'), size=104)

# ------------------------------------------------------------------ the map of exits
AF = [(.30, .05), (.45, .03), (.60, .07), (.72, .10), (.86, .12), (.90, .22), (.97, .37), (.88, .46), (.81, .60), (.79, .75), (.70, .88), (.60, .97), (.52, .95), (.48, .80), (.45, .62), (.42, .50), (.38, .44), (.28, .45), (.15, .40), (.05, .30), (.08, .18), (.20, .10)]
LBL = dict(Nigeria=(20, 80, 'c'), Uganda=(-32, -10, 'r'), Ivory=(-30, 12, 'r'), Tanzania=(30, 34, 'l'), Egypt=(-30, 12, 'r'), Ghana=(0, -30, 'c'), Kenya=(30, 0, 'l'), SA=(30, 12, 'l'))
PINS = dict(Nigeria=(.40, .40), Uganda=(.78, .50), Ivory=(.21, .42), Tanzania=(.79, .58), Egypt=(.79, .16), Ghana=(.29, .43), Kenya=(.85, .52), SA=(.58, .90))
@sc(pos=[(1270, 540), (900, 560), (1000, 500), (1000, 500)], z=1.12, snd='pop2')
def africa(c, q):
    cam(c, .7); vgrad(c, -400, -300, W + 800, H + 600, rgb('#1d4a6a'), rgb('#2b6f8f'))
    for i in range(12): LN(c, -400, 80 + i * 90, W + 400, 80 + i * 90 + 20, lw=3, col='#ffffff', a=.06)
    cam(c, 1); x0, y0, S_ = 560, 70, 920
    P_ = lambda p: (x0 + p[0] * S_ * .92, y0 + p[1] * S_)
    c.new_path(); poly(c, [P_(p) for p in AF]); fs(c, rgb('#e6c88f'), 7)
    def pin(nm, state, u=9, lab_=None):
        x, y = P_(PINS[nm]); col = dict(off='#7a7a80', gone='#d9473a', on='#3fbf6a')[state]
        if state == 'on': glow(c, x, y, 70, (.3, 1, .5), .5 * min(1, u))
        with at(c, x, y, max(.01, sp(u)) if u < 3 else 1): C(c, 0, 0, 20, col, 5)
        if state == 'gone': LN(c, x - 18, y - 18, x + 18, y + 18, lw=7, col='#ffffff'); LN(c, x + 18, y - 18, x - 18, y + 18, lw=7, col='#ffffff')
        if lab_: dx, dy, al = LBL[nm]; text(c, lab_, x + dx, y + dy, 34, INK, align=al)
    pin('Nigeria', 'gone', 9, 'NIGERIA')
    pin('Uganda', 'gone' if q.e(0) > 0 else 'on', q.e(0) + 1 if q.e(0) > 0 else 9, 'UGANDA' if q.e(0) > 0 else None)
    for nm, lab_ in (('Ivory', 'IVORY COAST'), ('Tanzania', 'TANZANIA')): pin(nm, 'gone' if q.e(1) > 0 else 'off', q.e(1) + 1, lab_ if q.e(1) > 0 else None)
    for k, (nm, lab_) in enumerate((('Egypt', 'EGYPT'), ('Ghana', 'GHANA'), ('Kenya', 'KENYA'), ('SA', 'SOUTH AFRICA'))): pin(nm, 'on' if q.e(2) > 0 else 'off', q.e(2) - k * .15 + .01, lab_ if q.e(3) > 0 else None)
    if q.e(2) > 0: plate(c, 300, 250, 'UBER IN AFRICA:|4 COUNTRIES', q.e(2), 60, '#f4d35e', rot=-.04)
    finish(c, .4)

@sc(pos=[(960, 300), (960, 520)], z=1.1, snd='thunk')
def crowd(c, q):
    sky(c, '#f3b35a', '#fbe3b8', (1650, 240), q.t, 2); skyline(c, False, 5); cam(c, 1); c.new_path(); c.rectangle(-500, 740, W + 1000, 700); fs(c, rgb('#c9a46a'), 6)
    for r in range(5): M.crowd(c, -200, 820 + r * 70, W + 400, 1, 26, .3 + r * .05, seed=r + 3, jump=.3 if q.e(1) > 0 else 0)
    if q.e(0) > 0: plate(c, 960, 300, '237,000,000', q.e(0), 120, '#f4d35e')
    if q.e(1) > 0: plate(c, 960, 470, 'MOST POPULOUS IN AFRICA', q.e(1), 54, '#ffffff', rot=.03)
    finish(c, .4)

def board_bits(c, q, verdict):
    corkboard(c, 160, 90, 1600, 640)
    notes = (('THE PUMP', '#ffd2c2'), ('THE CUT', '#fff3b0'), ('THE EMPTY SEAT', '#d2ecff'))
    icons = (lambda c: pump_box(c, 0, 200, .38, '1,596'), lambda c: (c.save(), naira(c, 170, 80, 'N10,000'), c.restore(), PG(c, [(40, -42), (90, -42), (90, 42), (55, 20)], '#f5e9cc', 0.1)), lambda c: car(c, 0, 110, .42, '#9aa0a8', 0, True, True))
    pts = []
    for i, ((t_, pap), ic) in enumerate(zip(notes, icons)):
        x, y = 470 + i * 500, 420; pts.append((x, y - 150))
        u = (q.e(2) - i * .25) if not verdict else 9
        if u > 0:
            pin_note(c, x, y, 420, 300, u, [t_], paper=pap, rot=(-.04, .03, -.02)[i], size=58, seed=i + 4)
            with at(c, x, y + 60, 1): ic(c)
        if verdict and q.e(i) > 0:
            with at(c, x + 120, y - 90, max(.01, sp(q.e(i))), .2): C(c, 0, 0, 62, '#3fbf6a', 6); LN(c, -26, 0, -6, 24, lw=12, col='#ffffff'); LN(c, -6, 24, 30, -24, lw=12, col='#ffffff')
    if q.e(2) > 0 or verdict: red_string(c, pts, 1 if verdict else clamp(q.e(2) / 1.4))
@sc(pos=[(960, 300), (960, 420), (960, 420)], z=1.12, snd='paper')
def suspects(c, q):
    vd = q.kw.get('verdict'); cam(c, .8); vgrad(c, -500, -400, W + 1000, 1900, rgb('#3a2a20'), rgb('#1a120d')); glow(c, 960, 220, 1200, rgb('#ffcf87'), .35); cam(c, 1)
    board_bits(c, q, vd)
    if not vd and q.e(0) > 0: plate(c, 800, 830, 'NO REASON GIVEN|JUST A "BUSINESS REVIEW"', q.e(0), 50, '#ffffff', rot=-.03)
    R(c, -300, 900, W + 600, 400, 4, '#8a5a35', 8)
    man(c, q, 1640, 1080, 1.3, 'kunle', None, 'hold' if not vd else 'point', turn=-.5, gaze=(-.8, -.2), brow=-.3)
    if vd and q.e(2) > 0: plate(c, 960, 820, 'ALL THREE, AT ONCE', q.e(2), 60, '#f4d35e')
    finish(c, .45)

# ------------------------------------------------------------------ chapter 1
@sc(pos=[(960, 500), (960, 500), (1200, 620)], z=1.12, snd='pop2')
def launch(c, q):
    sky(c, '#8fc3e6', '#f4e9d2', (300, 200), q.t, 3); skyline(c, False, 9); cam(c, 1); c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#4a4d55'), 6)
    for i in range(10): LN(c, i * 300 - 200, 960, i * 300 - 50, 960, lw=10, col='#f4efe0', a=.8)
    u = q.e(0)
    if u > 0:
        with at(c, 520, 470, max(.01, sp(u)), wobble(u, .08)): R(c, -110, -190, 220, 380, 26, '#17181d', 6); R(c, -94, -170, 188, 330, 14, '#e9eef2', 3); C(c, 0, -20, 56, '#2d2f36', 4); text(c, 'RIDE', 0, -6, 40, (1, 1, 1)); text(c, '2014', 0, 120, 44, INK)
    car(c, 1150, 900, .9, '#2d2f36', 0); man(c, q, 1420, 960, 1.05, 'kunle', None, 'hips', smile=.6, turn=-.3)
    if q.e(1) > 0: plate(c, 1150, 330, 'A SHOP WITH NO RENT', q.e(1), 70, '#f4d35e', rot=-.04)
    u = q.e(2)
    for k in range(5):
        if u > k * .3: x = lerp(-150 - k * 120, 860 - k * 70, smooth((u - k * .3) / 2.2)); actor(c, x, 960 + (k % 2) * 30, .75, LOOKS[('d1', 'd2', 'd3', 'd4', 'pas')[k]], walk=1 if (u - k * .3) < 2.2 else 0, smile=.4)
    lab(c, q); finish(c, .38)
@sc(pos=[(960, 330), (960, 660)], z=1.15, snd='register')
def cash(c, q):
    room(c, '#d9c7a3', '#8a5e3e', 820, '#c9b48e'); window(c, 1450, 140, 330, 300, False, 2); cam(c, 1)
    R(c, 420, 640, 1080, 60, 8, '#7a4e30', 6); k = clamp(q.e(0) / 1.6) if q.e(0) > 0 else 0
    for i in range(int(36 * k)):
        r, col = divmod(i, 9)
        with at(c, 560 + col * 100 + (r % 2) * 20, 620 - r * 42, .62): R(c, -70, -22, 140, 44, 6, '#7fbf7a', 4); FB(c, -12, -22, 24, 44, '#e9e4d8')
    if q.e(0) > 0: plate(c, 960, 210, 'N6.1 BILLION A YEAR', q.e(0), 80, '#f4d35e')
    if q.e(1) > 0: plate(c, 960, 360, 'ABOUT N16.7 MILLION A DAY', q.e(1), 58, '#ffffff', rot=.03)
    text(c, 'Uber Nigeria figure, 2023, drivers combined', 960, 1050, 30, (1, 1, 1))
    finish(c, .38)

# ------------------------------------------------------------------ chapter 2
@sc(pos=[(700, 400), (700, 300), (700, 420), (700, 420)], z=1.14, snd='ding')
def pump(c, q):
    sky(c, '#f3b35a', '#fbe3b8', (1600, 200), q.t, 2); cam(c, .8); R(c, 200, 200, 1500, 70, 8, '#c8463c', 7); text(c, 'FILLING STATION', 950, 255, 54, (1, 1, 1))
    for x in (300, 1600): LN(c, x, 270, x, 840, lw=26, col='#e9e4d8'); LN(c, x, 270, x, 840, lw=4, a=.4)
    cam(c, 1); c.new_path(); c.rectangle(-500, 840, W + 1000, 600); fs(c, rgb('#8a8f98'), 6)
    u1, u2 = q.e(2), q.e(3); val = 185
    if u1 > 0: val = 185
    if u2 > 0: val = int(lerp(185, 1596, smooth(u2 / 2.0)))
    yr = '2023' if u2 < .8 else '2026'
    pump_box(c, 700, 860, 1.0, '{:,}'.format(val)); text(c, 'MAY ' + yr, 700, 330, 48, (1, 1, 1))
    if q.e(1) > 0 and q.e(1) < 9:
        with at(c, 1150, 470, max(.01, sp(q.e(1))), -.08): R(c, -170, -50, 340, 100, 10, '#ffffff', 6); text(c, 'SUBSIDY', 0, 20, 60, INK)
        if q.e(1) > .8: LN(c, 970, 430, 1330, 510, lw=14, col='#d62f2f')
    shock = u2 > .4
    car(c, 1320, 900, .8, '#2d2f36'); man(c, q, 1000, 960, 1.15, 'kunle', None, 'up' if shock else 'hips', brow=-1 if shock else 0, smile=-.6 if shock else .2, mouth=.8 if shock else 0, sweat=1 if shock else 0, turn=-.3)
    if u2 > 1.6: plate(c, 1400, 560, 'X8', u2 - 1.6, 120, '#ff8a7a', rot=.08)
    text(c, 'NBS average pump price', 700, 1050, 30, (1, 1, 1)); lab(c, q, 2.2); finish(c, .38)
@sc(pos=[(560, 520), (1360, 520)], z=1.18, snd='thunk')
def tank(c, q):
    room(c, '#cfd9e2', '#6a6f78', 840, '#bcc8d2', False); cam(c, 1)
    for i, (yr, amt, col) in enumerate((('2023', 'N7,600', '#3fbf6a'), ('2026', 'N63,850', '#d9473a'))):
        x = 560 + i * 800; u = q.e(i)
        with at(c, x, 800, 1.1): R(c, -130, -330, 260, 330, 30, col, 7); R(c, -40, -380, 80, 60, 10, '#30343c', 5); text(c, '40 L', 0, -150, 70, (1, 1, 1))
        text(c, yr, x, 360, 60, INK)
        if u > 0: plate(c, x, 260, amt, u, 90, '#f4d35e', rot=(-.05, .05)[i])
    if q.e(1) > 0: plate(c, 960, 960, 'ONE FULL TANK, 40 LITRES', q.e(1) - .4, 46, '#ffffff')
    finish(c, .38)
@sc(pos=[(600, 400), (1300, 400), (700, 760), (1200, 760)], z=1.14, snd='pop2')
def parts(c, q):
    room(c, '#e0c49a', '#7a5a3e', 840, '#cfb28a'); cam(c, 1)
    for i, (rate, u) in enumerate((('$1 = N400', q.e(0)), ('$1 = N1,400', q.e(1)))):
        x = 600 + i * 700
        if u > 0: plate(c, x, 380, rate, u, 90, '#ffffff' if i == 0 else '#ff8a7a', rot=(-.04, .04)[i])
    for i, (fn, u) in enumerate(((lambda c: (R(c, -90, -40, 180, 80, 14, '#5a5f68', 5), R(c, -60, -20, 120, 40, 8, '#c9ced6', 3)), q.e(2)), (i_tyre, q.e(3)))):
        x = 700 + i * 500; k = 1 + .5 * smooth(u / 1.2) if u > 0 else 1
        with at(c, x, 740, k * 2.1): fn(c)
        text(c, ('BRAKE PAD', 'TYRE')[i], x, 960, 50, INK)
        if u > .6: plate(c, x + 190, 590, 'DEARER', u - .6, 50, '#f4d35e', rot=.1)
    finish(c, .38)
@sc(pos=[(900, 520), (1350, 360)], z=1.18, snd='thunk')
def quote(c, q):
    room(c, '#3d4f57', '#4a3a30', 820, '#374750'); glow(c, 900, 400, 700, rgb('#ffd27a'), .3); cam(c, 1)
    man(c, q, 900, 1000, 1.7, 'farouk', None, 'shrug' if q.e(1) > 0 else 'rest', brow=-.6, smile=-.3, turn=.2)
    if q.e(0) > 0: lower_label(c, 'FAROUK ADEBAYO, DRIVER (TO AL JAZEERA)', clamp(q.e(0) / .4))
    if q.e(1) > 0: plate(c, 1380, 360, '"NOT WORTH IT"', q.e(1), 92, '#ffffff', rot=-.05)
    finish(c, .5)
@sc(pos=[(960, 420), (600, 400), (1320, 400)], z=1.12, snd='ding')
def globe(c, q):
    sky(c, '#7fb3d6', '#e6f2f7', None, q.t, 3); cam(c, 1); c.new_path(); c.rectangle(-500, 860, W + 1000, 600); fs(c, rgb('#8a8f98'), 6)
    for i, (nm, usd, u, col) in enumerate((('NIGERIA', .88, q.e(1), NG), ('WORLD AVERAGE', 1.32, q.e(2), '#3b6ea5'))):
        x = 600 + i * 720; s = .55 + .55 * usd * smooth(u / 1.2) if u > 0 else .55
        pump_box(c, x, 870, s, '$%.2f' % usd if u > 0 else '--', col, 'PER LITRE'); text(c, nm, x, 940 + 70, 46, (1, 1, 1))
    if q.e(0) > 0: plate(c, 960, 170, 'THE OTHER SIDE', q.e(0), 64, '#f4d35e')
    text(c, 'GlobalPetrolPrices data via Nairametrics, March 2026', 960, 1065, 28, (1, 1, 1)); finish(c, .38)

# ------------------------------------------------------------------ chapter 3
@sc(pos=[(960, 300), (960, 300), (900, 560), (1250, 560)], z=1.14, snd='thunk')
def bite(c, q):
    room(c, '#f0d6a8', '#8a5e3e', 840, '#e0c496'); cam(c, 1)
    if q.e(0) > 0: plate(c, 960, 170, 'SUSPECT 2: THE CUT', q.e(0), 70, '#f4d35e')
    u = q.e(2)
    with at(c, 900, 560, 2.6 if u > 0 else 2.2):
        naira(c, 300, 140, 'N10,000')
        if q.e(3) > 0:
            k = smooth(q.e(3) / .4); c.new_path(); c.move_to(60, -72); [c.line_to(60 + 90 * k + 20 * math.sin(a * 9), -72 + a * 144) for a in np.linspace(0, 1, 9)]; c.line_to(152, 72); c.line_to(152, -72); c.close_path(); fill(c, rgb('#f0d6a8'))
    if q.e(1) > 0: plate(c, 1480, 380, '25 TO 30%|PER TRIP', q.e(1), 66, '#ff8a7a', rot=.06)
    if q.e(3) > 0: plate(c, 1420, 760, 'UP TO N3,000 GONE', q.e(3) - .3, 60, '#ffffff', rot=-.04)
    if q.e(1) > 0: lower_label(c, 'AYOADE IBRAHIM, DRIVERS UNION (TO AL JAZEERA)', clamp(q.e(1) / .4) * (1 - smooth((q.e(1) - 3.5) / .4)))
    finish(c, .38)
@sc(pos=[(1300, 300), (960, 560)], z=1.15, snd='pop2')
def haggle(c, q):
    sky(c, '#f3b35a', '#fbe3b8', (1650, 220), q.t, 2); cam(c, .8)
    for i in range(6): x = -200 + i * 420; PG(c, [(x, 420), (x + 380, 420), (x + 340, 340), (x + 40, 340)], ('#d8487a', '#f4d35e', '#3b82d8')[i % 3], 6); LN(c, x + 30, 420, x + 30, 820, lw=8); LN(c, x + 350, 420, x + 350, 820, lw=8)
    cam(c, 1); c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#c9a46a'), 6)
    talk = int(q.t * 1.6) % 2
    man(c, q, 700, 960, 1.35, 'pas', None, 'point' if talk == 0 else 'rest', mouth=abs(math.sin(q.t * 9)) if talk == 0 else 0, turn=.4, gaze=(.9, 0))
    man(c, q, 1220, 960, 1.35, 'kunle', None, 'shrug' if talk == 1 else 'rest', mouth=abs(math.sin(q.t * 9)) if talk == 1 else 0, turn=-.4, gaze=(-.9, 0))
    for i, (s, x) in enumerate((('N3,000?', 600), ('N4,500!', 1320), ('N3,800.', 780))):
        if q.t > .6 + i * 1.3: plate(c, x, 420 + (i == 2) * 60, s, q.t - .6 - i * 1.3, 54, '#ffffff', rot=(-.05, .05, -.02)[i])
    if q.e(0) > 0: plate(c, 960, 170, 'RIVAL: AROUND 10%', q.e(0), 70, '#f4d35e')
    finish(c, .38)
@sc(pos=[(960, 300)], z=1.1, snd='thunk')
def strike(c, q):
    sky(c, '#9ab6cc', '#e8eef2', None, q.t, 4); skyline(c, False, 11); cam(c, 1); c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#4a4d55'), 6)
    for i in range(4): car(c, 140 + i * 560, 1020, .6, ('#2d2f36', '#c8463c', '#3b6ea5', '#e9e4d8')[i], 0)
    signs = ('FAIR FARES', 'WE CANNOT', 'FUEL IS', 'PARKED')
    sub = ('', 'SURVIVE THIS', 'NOT FREE', 'FOR 3 DAYS')
    for i, lk in enumerate(('d1', 'd2', 'kunle', 'd3', 'd4')):
        x = 250 + i * 360; bob = 12 * math.sin(q.tg * 4 + i)
        man(c, q, x, 900, .95, lk, None, 'up', smile=-.2, brow=-.5)
        with at(c, x, 520 + bob, 1, .05 * math.sin(q.tg * 2 + i)): LN(c, 0, 0, 0, 120, lw=8); R(c, -130, -110, 260, 120, 6, '#fffdf4', 5); text(c, (signs + ('FAIR FARES',))[i], 0, -60, 40, INK); text(c, (sub + ('',))[i], 0, -20, 34, rgb('#c8463c'))
    if q.e(0) > 0: plate(c, 960, 190, '3-DAY STRIKE: LAGOS + OGUN', q.e(0), 64, '#f4d35e')
    lab(c, q); finish(c, .38)
@sc(pos=[(960, 520), (960, 520), (1400, 760)], z=1.14, snd='ding')
def dial(c, q):
    room(c, '#c9e0d0', '#6a5a4a', 840, '#b8d2c0'); cam(c, 1); cx, cy, r = 960, 640, 330
    c.new_path(); c.arc(cx, cy, r, math.pi, 2 * math.pi); c.close_path(); fs(c, rgb('#fffdf4'), 8)
    for p in range(0, 41, 5): a = math.pi + p / 40 * math.pi; LN(c, cx + math.cos(a) * r * .82, cy + math.sin(a) * r * .82, cx + math.cos(a) * r * .95, cy + math.sin(a) * r * .95, lw=5); text(c, str(p), cx + math.cos(a) * r * .68, cy + math.sin(a) * r * .68 + 12, 34, INK)
    c.new_path(); c.arc(cx, cy, r * .9, math.pi + 18 / 40 * math.pi, 2 * math.pi); c.set_source_rgba(*rgb('#d9473a'), .25); c.set_line_width(40); c.stroke()
    val = 25 if q.e(1) <= 0 else lerp(25, 18, smooth(q.e(1) / 1.5)); a = math.pi + val / 40 * math.pi
    LN(c, cx, cy, cx + math.cos(a) * r * .85, cy + math.sin(a) * r * .85, lw=14, col='#c8463c'); C(c, cx, cy, 26, '#30343c', 5)
    text(c, 'COMMISSION %', cx, cy + 80, 50, INK)
    if q.e(0) > 0: plate(c, 960, 160, 'KENYA CAP: 18%', q.e(0), 74, '#f4d35e')
    if q.e(2) > 0:
        car(c, 1500, 1000, .55, '#2d2f36', 0)
        with at(c, 1500, 720, max(.01, sp(q.e(2)))): C(c, 0, 0, 56, '#3fbf6a', 6); LN(c, -24, 0, -6, 22, lw=11, col='#ffffff'); LN(c, -6, 22, 28, -22, lw=11, col='#ffffff')
        plate(c, 1500, 590, 'UBER STAYED', q.e(2), 50, '#ffffff')
    lab(c, q); finish(c, .38)

# ------------------------------------------------------------------ chapter 4
@sc(pos=[(960, 300), (960, 560)], z=1.15, snd='whip')
def robotaxi(c, q):
    sky(c, '#8f9aa8', '#d6dbe0', None, q.t, 5); cam(c, .6)
    for i in range(10): x = -300 + i * 260; h = 260 + (i * 47) % 200; c.new_path(); c.rectangle(x, 760 - h, 230, h); fs(c, rgb(('#b9a58a', '#a89478', '#c4b296')[i % 3]), 4); [FB(c, x + 25 + k * 65, 790 - h + r_ * 70, 40, 46, '#e8eef2', .8) for r_ in range(int(h / 75)) for k in range(3)]
    cam(c, 1); c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#5a5d65'), 6)
    for i in range(10): x = (i * 300 - q.tg * 200) % 3000 - 500; LN(c, x, 960, x + 150, 960, lw=10, col='#f4efe0', a=.8)
    with at(c, (q.tg * 120) % 3000 - 700, 900, .75): c.new_path(); rr(c, -340, -420, 680, 380, 30); fs(c, rgb('#c8312c'), 7); [R(c, -300 + k * 120, -390, 96, 90, 8, '#bfe0f0', 4) for k in range(6)]; [R(c, -300 + k * 120, -260, 96, 90, 8, '#bfe0f0', 4) for k in range(6)]; [C(c, wx, -40, 52, '#1c1c22', 6) for wx in (-220, 220)]
    u = q.e(1); x = lerp(-400, 1000, smooth(u / 2.4)) if u > 0 else -600
    car(c, x, 940, 1.0, '#e9e4d8', 1 if 0 < u < 2.4 else 0, True, True)
    if u > 2.2:
        plate(c, x, 420, 'NO DRIVER', u - 2.2, 70, '#f4d35e', rot=-.05)
    if q.e(0) > 0: plate(c, 960, 170, 'SUSPECT 3: THE EMPTY SEAT', q.e(0), 66, '#ffffff')
    lab(c, q); finish(c, .38)
@sc(pos=[(960, 460), (1400, 500)], z=1.12, snd='pop2')
def office(c, q):
    room(c, '#dfe6ee', '#7a6a5a', 820, '#cfd8e2'); window(c, 1500, 120, 330, 280, False, 4); cam(c, 1)
    gone = 7
    for i in range(10):
        r, k = divmod(i, 5); x, y = 260 + k * 250, 640 + r * 220
        if i == gone and q.e(0) > 0:
            a = 1 - clamp(q.e(0) / .6)
            if a <= 0: R(c, x - 90, y - 10, 180, 20, 6, '#cfc6b6', 3); continue
        R(c, x - 90, y - 10, 180, 70, 8, '#a5683a', 5); actor(c, x, y - 10, .55, LOOKS[('d1', 'boss', 'd3', 'pas', 'd2')[i % 5]], smile=.1, blink=blinking(q.tg, i * .3))
        R(c, x - 40, y - 70, 80, 56, 6, '#30343c', 4)
    if q.e(0) > 0: plate(c, 760, 230, '-10% STAFF WORLDWIDE', q.e(0), 62, '#ff8a7a', rot=-.04)
    if q.e(1) > 0:
        with at(c, 1500, 720, 1): car(c, 0, 120, .5, '#e9e4d8', 0, True, True)
        plate(c, 1500, 520, 'SELF-DRIVING RESEARCH', q.e(1), 44, '#f4d35e')
    finish(c, .38)

# ------------------------------------------------------------------ chapter 5
@sc(snd='boom')
def vote(c, q):
    cam(c, .8); vgrad(c, -500, -400, W + 1000, 2000, rgb('#1d1440'), rgb('#4a2a6a')); glow(c, 480, 640, 700, rgb('#ff6a4a'), .35); glow(c, 1440, 640, 700, rgb('#4a8aff'), .35); cam(c, 1)
    text(c, q.kw['q'], 960, 150, 84, (1, 1, 1))
    for i, (x, s, col, l) in enumerate(((480, q.kw['a'], '#e0563a', 'A'), (1440, q.kw['b'], '#3b82d8', 'B'))):
        u = q.e(i); k = max(.01, sp(u + .5))
        with at(c, x, 560, k, wobble(u, .05)):
            R(c, -370, -230, 740, 440, 30, col, 10); C(c, 0, -230, 70, '#fffdf4', 9); text(c, l, 0, -196, 100, INK)
            for j, ln in enumerate(s.split('|')): text(c, ln, 0, -20 + j * 110, 96 if j == 0 else 70, (1, 1, 1))
    text(c, 'VS', 960, 600, 110, rgb('#f4d35e')); M.crowd(c, 100, 1010, 1720, 1, 20, .5, 9, jump=.9); text(c, 'Tell us in the comments', 960, 880, 50, rgb('#f4d35e')); finish(c, .4)
