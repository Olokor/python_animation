"""scenes_d1.py - "How a War in Iran Made a Nigerian Refinery Rich": the hero (Tank), the motif pump, the gate, the Gulf map,
skits and cards. Each scene is f(c, q): q.t seconds in shot, q.tg film time, q.e(i) seconds since event word i. ASCII only."""
from kit import *
from kit import _legs, _limbs
from scenes_u import car, danfo, skyline, phone_in_hand, screen_box, naira, pump_box, AF, PINS, LBL
import scenes_u as U
LOOKS.update(att=dict(skin='#5a3a26', hair='#16100c', style='short', jacket='#2f6f3e', shirt='#e9e4d8', pants='#2b2b33', hat='cap'),
             g1=dict(skin='#6b4430', hair='#1a120e', style='short', jacket='#5a5f3a', shirt='#c9c39a', pants='#3a3d2a', hat='cap'),
             g2=dict(skin='#4e321f', hair='#2a2a2a', style='bald', jacket='#5a5f3a', shirt='#c9c39a', pants='#3a3d2a', beard='stubble'),
             mot1=dict(skin='#7a4a2e', hair='#17110f', style='short', jacket=None, shirt='#3b82d8', pants='#2d2f36'),
             mot2=dict(skin='#8a5a3c', hair='#17110f', style='bun', jacket='#c8463c', shirt='#fff3e0', pants='#3a2a50'),
             mgr=dict(skin='#f0c8a4', hair='#5a4030', style='slick', jacket='#2c3e63', tie='#c8463c'), asst=dict(skin='#c68e63', hair='#2a1a14', style='bob', jacket='#3f6f7f', shirt='#fff6ea'),
             pass_=dict(skin='#f2c9a0', hair='#b0703a', style='long', jacket='#7a3f5f', shirt='#fff6ea'),
             cond=dict(skin='#5a3a26', hair='#16100c', style='short', jacket=None, shirt='#e0a63a', pants='#2d3a5a'), bpass=dict(skin='#7a4a2e', hair='#17110f', style='long', jacket='#2f7d74', shirt='#fff3e0', pants='#3a2a50'),
             nb1=dict(skin='#6b4430', hair='#1a120e', style='short', jacket=None, shirt='#4b8b5a', pants='#2b2b33', beard='stubble'), nb2=dict(skin='#8a5a3c', hair='#17110f', style='curly', jacket=None, shirt='#d8487a', pants='#3a2a50'),
             dang=dict(skin='#4e321f', hair='#1a1a1a', style='short', jacket='#f2efe6', shirt='#f2efe6', pants='#f2efe6', hat=None),
             bird=dict(skin='#f0c8a4', hair='#8d8780', style='short', jacket='#2d3a4a', shirt='#f4f1ea', tie='#3b6ea5', glasses=True),
             feyi=dict(skin='#6b4430', hair='#1a120e', style='short', jacket='#30343c', shirt='#f4f1ea', glasses=True))
LOOKS['pass'] = LOOKS['pass_']
def lab(c, q, hold=3.0):
    if q.kw.get('label'): lower_label(c, q.kw['label'], ease((q.t - .3) / .4) * (1 - smooth((q.t - hold) / .4)))
def U_(q, i): return q.e(i) + .02
def roll(q, P, ro=0, dur=.8):
    """value of a display that moves to P[k+1] when event k+ro is spoken"""
    v = P[0]
    for k in range(len(P) - 1):
        u = q.e(k + ro)
        if u > 0: v = lerp(P[k], P[k + 1], smooth(u / dur))
    return v

# ------------------------------------------------------------------ props
def tanker(c, x, y, s=1.0, cab='#c8463c', tank='#d9dde2', flip=False, lights=False):
    """a fuel tanker truck, side view, facing right"""
    with at(c, x, y, s, flip=flip):
        shadow(c, 0, 0, 380, .3)
        c.new_path(); rr(c, -380, -250, 520, 190, 90); fs(c, rgb(tank), 7); LN(c, -360, -160, 120, -160, lw=5, a=.25)
        for k in range(3): R(c, -320 + k * 150, -268, 50, 22, 6, '#b9bec6', 4)
        R(c, -400, -70, 600, 30, 6, '#3a3d45', 5)
        c.new_path(); c.move_to(170, -60); c.line_to(170, -270); c.line_to(290, -270); c.line_to(340, -170); c.line_to(340, -60); c.close_path(); fs(c, rgb(cab), 7)
        R(c, 200, -250, 90, 70, 8, '#bfe3f2', 4)
        if lights: glow(c, 350, -110, 160, rgb('#ffe9a8'), .55)
        R(c, 326, -130, 22, 26, 6, '#ffe28a', 3)
        for wx in (-300, -180, 250): C(c, wx, -40, 46, '#1c1c22', 6); C(c, wx, -40, 20, '#c9ced6', 4)
def drum(c, label='', col='#2f5f8f', s=1.0):
    with at(c, 0, 0, s):
        R(c, -45, -120, 90, 120, 10, col, 5); LN(c, -45, -80, 45, -80, lw=4, a=.5); LN(c, -45, -40, 45, -40, lw=4, a=.5); EL(c, 0, -120, 45, 12, col, 4)
        if label: text(c, label, 0, -55, 30, (1, 1, 1))
def jerry(c, col='#c8463c', grey=False):
    col = '#8a8f98' if grey else col; PG(c, [(-50, -130), (30, -130), (55, -105), (55, 0), (-50, 0)], col, 5); R(c, -40, -160, 50, 34, 8, col, 5); LN(c, -30, -100, 40, -30, lw=5, a=.35); LN(c, 40, -100, -30, -30, lw=5, a=.35)
def bill(c, txt='$', col='#9bd08a'): R(c, -60, -30, 120, 60, 6, col, 4); C(c, 0, 0, 18, '#d9f0cf', 3); text(c, txt, 0, 10, 30, rgb('#1c4a22'))
def ship(c, s=1.0, label='', col='#c8463c', flip=False):
    with at(c, 0, 0, s, flip=flip):
        PG(c, [(-200, -60), (200, -60), (160, 20), (-170, 20)], col, 6); R(c, -150, -110, 260, 50, 6, '#e9e4d8', 5); R(c, 90, -170, 70, 60, 6, '#fffdf4', 5); R(c, 112, -210, 26, 40, 4, '#30343c', 4)
        if label: text(c, label, -20, -70, 40, INK)
def phone_icon(c, ring=0.0, label='', col='#2d2f36'):
    w = math.sin(ring * 40) * .15 if ring > 0 else 0
    with at(c, 0, 0, 1, w):
        R(c, -50, -90, 100, 180, 16, col, 5); R(c, -40, -74, 80, 140, 8, '#e9eef2', 3)
        if ring > 0:
            for k in (1, 2): c.new_path(); c.arc(0, -10, 60 + k * 26, -2.4, -.7); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    if label: plate(c, 0, 150, label, 9, 36, '#ffffff')
def flash(c, x, y, u, s=1.0):
    """an explosion seen from far away on a map: a pop of light, then smoke (no gore)"""
    if u <= 0: return
    k = clamp(u / .35); glow(c, x, y, 160 * s * (1 + k), rgb('#ffb347'), .8 * (1 - clamp((u - .3) / .8)))
    for j in range(5):
        a = j * 1.3 + u; r = 30 * s + 60 * s * clamp(u / 1.5); C(c, x + math.cos(a) * r * .6, y - 30 * s * clamp(u) - j * 14 * s * clamp(u / 2), 24 * s + 10 * s * clamp(u), '#6a6a70', 0.1) if u > .2 else None
def stopwatch_tick(): return None

# ------------------------------------------------------------------ the hero: Tank, the refinery as a storage tank with a face
def tank(c, q, x, y, s=1.0, mood=None, hands='rest', plaster=None, crown=None, walk=0, squash=0, lean=0, held=None, gaze=(0, 0), lid=0.0, brow=0.0, smile=.3, mouth=None, sweat=0.0, night=False):
    t = E.TNOW; st = q.st or {}
    plaster = st.get('plaster', 0) if plaster is None else plaster; crown = st.get('crown', 0) if crown is None else crown
    hands = pose(q.tg, [(-9, PH[hands])]) if isinstance(hands, str) else hands
    mouth = 0 if mouth is None else mouth
    with at(c, x, y, s):
        shadow(c, 0, 0, 200, .3); _legs(c, t, walk, 70, -40, '#5a6270')
        c.translate(0, -30); c.rotate(lean + .01 * math.sin(t * 1.7)); c.scale(1 + squash * .5 + .006 * math.sin(t * 2.2), 1 - squash - .007 * math.sin(t * 2.2)); w, h = 170, 380
        body = '#dfe5ea' if not night else '#b8c2cf'
        c.new_path(); c.move_to(-w, -h); c.line_to(-w, -20); c.curve_to(-w, 18, w, 18, w, -20); c.line_to(w, -h); c.close_path(); c.set_source_rgb(*rgb(body)); c.fill_preserve(); shade(c, -40, -h * .5, 260, .22); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.new_path(); c.save(); c.translate(0, -h); c.scale(1, .26); c.arc(0, 0, w, 0, TAU); c.restore(); fs(c, rgb('#eef2f5' if not night else '#c9d2dc'), 7)
        FB(c, -w + 4, -150, 2 * w - 8, 26, '#1f8a4c'); FB(c, -w + 4, -118, 2 * w - 8, 10, '#ffffff', .8)
        for k in range(7): LN(c, w - 30, -h + 30 + k * 44, w - 30, -h + 60 + k * 44, lw=4, a=.4)
        LN(c, w - 44, -h + 20, w - 44, -40, lw=4, a=.4); LN(c, w - 16, -h + 20, w - 16, -40, lw=4, a=.4)
        R(c, -30, -h - 80, 60, 50, 8, '#9aa3ad', 5); glow(c, 0, -h - 92, 50, rgb('#ffb347'), .5 + .2 * math.sin(t * 13))
        face(c, -10, -h * .63, 96, gaze=gaze, lid=lid, brow=brow, mouth=mouth, smile=smile, blink=blinking(q.tg, .7) and lid < .5, skin=body, sweat=sweat)
        if plaster:
            with at(c, -95, -h * .34, 1, -.35 + .03 * math.sin(t * 2)): R(c, -90, -26, 180, 52, 12, '#e9b98a', 4); R(c, -22, -26, 44, 52, 3, '#f6d7b4', 3); text(c, '-$476M', 0, 12, 34, rgb('#b5281f'))
        if crown:
            with at(c, 40, -h - 60, .9, .18 + .04 * math.sin(t * 2.6)): i_crown(c)
        _limbs(c, w - 10, -200, hands, '#9aa3ad', t, walk)
        if held:
            hx, hy = hands[1]; held(c, hx + w - 10, hy)
PH.update(tankrest=((-180, -60), (180, -60)), hold=((-120, -200), (120, -200)), lift=((-150, -330), (150, -330)), knock=((-180, -60), (260, -230)), ear=((-180, -60), (70, -350)))

def lekki(c, q, tone='day'):
    """the refinery site: sky, far columns and tanks, flare stack, sand and pipes"""
    sk = dict(day=('#8fc3e6', '#f4e9d2', (1600, 220)), dusk=('#2f3a6a', '#f39a6a', (1500, 640)), night=('#0f1630', '#2a2f55', None))[tone]
    sky(c, sk[0], sk[1], sk[2], q.t, 2 if tone == 'day' else 0)
    cam(c, .7)
    for i in range(8):
        x = -200 + i * 290; hh = 260 + (i * 71) % 200
        if i % 3 == 0: R(c, x, 760 - hh - 120, 46, hh + 120, 6, '#7d8794' if tone != 'night' else '#3a4258', 4)
        else: R(c, x - 40, 760 - 140, 160, 140, 10, '#9aa6b4' if tone != 'night' else '#3f4862', 4)
        if tone == 'night': [FB(c, x + 8, 760 - hh - 60 + k * 50, 10, 10, '#ffd27a', .8) for k in range(int(hh / 50)) if (k + i) % 2]
    LN(c, 1700, 760, 1700, 260, lw=22, col='#7d8794'); glow(c, 1700, 240, 130, rgb('#ffb347'), .6 + .15 * math.sin(q.tg * 11)); C(c, 1700, 238, 26 + 6 * math.sin(q.tg * 13), '#ffb347', 0.1)
    cam(c, 1); c.new_path(); c.rectangle(-600, 760, W + 1200, 700); fs(c, rgb('#d8c49a' if tone != 'night' else '#4a4a52'), 6)
    LN(c, -600, 830, W + 600, 830, lw=14, col='#9aa3ad'); LN(c, -600, 860, W + 600, 860, lw=14, col='#8a929c')

@sc(pos=[(960, 400), (960, 360), (1300, 460)], z=1.12, snd='pop2')
def hero(c, q):
    md = q.kw.get('mode'); night = q.kw.get('night', 0); e0, e1, e2 = q.e(0), q.e(1), q.e(2)
    tone = 'night' if night else ('dusk' if md in ('lights', 'calm', 'cake') else 'day')
    if md in ('podium', 'meter', 'phones', 'eucall', 'cake', 'wobble'):
        room(c, '#dfe6ee' if md != 'podium' else '#33405a', '#7a6a5a', 860, '#cfd8e2' if md != 'podium' else '#2b364c'); window(c, 1480, 130, 300, 260, False, 3) if md not in ('podium',) else None; cam(c, 1)
    else: lekki(c, q, tone)
    X, Y, S_ = 960, 960, 1.05; kw = dict(night=night)
    if md == 'wake':
        lid = 1 - .55 * smooth(e0 / .4) if e0 > 0 else 1; tank(c, q, X, Y, S_, lid=lid, smile=0, gaze=(.4, -.2) if e0 > 0 else (0, 0), **kw)
        if e0 <= 0: [text(c, 'z', X + 150 + k * 40, Y - 560 - k * 50 - (q.t * 30) % 40, 60 + k * 14, (1, 1, 1), a=.7) for k in range(3)]
    elif md == 'cashrain':
        tank(c, q, X, Y, S_, smile=.9 if e0 > 0 else .2, gaze=(0, -.6), hands='lift' if e0 > 0 else 'tankrest', **kw)
        if e0 > 0:
            for k in range(40):
                u = e0 - k * .06
                if u > 0: xx = 500 + (k * 197) % 900; yy = min(-100 + u * 900, 880 - (k % 5) * 18)
                if u > 0:
                    with at(c, xx, yy, .9, math.sin(k + u * 3) * .6): bill(c)
            plate(c, 560, 280, '$4.73 BILLION', U_(q, 0), 84, '#9be08a', rot=-.05)
        if e1 > 0: plate(c, 1420, 300, 'IN 9 MONTHS', U_(q, 1), 64, '#ffffff', rot=.05)
    elif md == 'plaster':
        tank(c, q, X, Y, S_, plaster=1 if e0 > 0 else 0, smile=-.6, brow=-1, gaze=(-.3, .2), **kw)
        if e0 > 0: plate(c, 1440, 320, '2025: A LOSS', U_(q, 0), 70, '#ff8a7a', rot=.05)
    elif md == 'tag':
        tank(c, q, X, Y, S_, smile=.6, hands='hips' if 'hips' in PH else 'tankrest')
        swing_tag(c, 1320, 160, '$20 BILLION', e1 + .05, drop=420, col='#f4d35e', size=80)
    elif md == 'gauge':
        g0, g1 = q.kw['g0'], q.kw['g1']; v = g0 if e1 <= 0 else lerp(g0, g1, smooth(e1 / 1.2)); tank(c, q, 700, Y, S_, smile=.5)
        cx, cy, r = 1360, 560, 240; c.new_path(); c.arc(cx, cy, r, math.pi, TAU); c.close_path(); fs(c, rgb('#fffdf4'), 8)
        for p in range(0, 801, 100): a = math.pi + p / 800 * math.pi; LN(c, cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8, cx + math.cos(a) * r * .95, cy + math.sin(a) * r * .95, lw=5); text(c, str(p), cx + math.cos(a) * r * .64, cy + math.sin(a) * r * .64 + 12, 28, INK)
        a = math.pi + v / 800 * math.pi; LN(c, cx, cy, cx + math.cos(a) * r * .85, cy + math.sin(a) * r * .85, lw=12, col='#c8463c'); C(c, cx, cy, 22, '#30343c', 5)
        text(c, 'THOUSAND BARRELS A DAY', cx, cy + 70, 40, INK); plate(c, cx, cy - 330, '{:,}'.format(int(round(v)) * 1000), U_(q, 1) if e1 > 0 else (9 if g0 else -1), 70, '#f4d35e')
    elif md == 'split':
        tank(c, q, 700, Y, S_, smile=.6)
        k = clamp(e0 / .8) if e0 > 0 else 0; LN(c, 870, 700, 870 + 500 * k, 700, lw=60, col='#9aa3ad'); LN(c, 870, 700, 870 + 500 * k, 700, lw=6, a=.4)
        if e0 > .5: plate(c, 1500, 560, "NIGERIA'S PETROL", e0 - .5, 60, '#9be08a')
        if e1 > 0: LN(c, 1300, 700, 1300 + 260 * clamp(e1 / .6), 880, lw=26, col='#9aa3ad'); plate(c, 1650, 960, 'EXPORT', e1, 50, '#ffffff', rot=.05)
    elif md == 'plan':
        tank(c, q, X, Y, S_, smile=.9, gaze=(0, -.2))
        if e0 > 0: plate(c, 960, 170, 'THE PLAN', U_(q, 0), 72, '#f4d35e')
        if e1 > 0:
            u = e1; xx = lerp(-100, 700, smooth(u / 1.0))
            with at(c, xx, 900, 1.1): drum(c, 'CRUDE', '#30343c')
            plate(c, 380, 640, 'NIGERIAN CRUDE IN', u, 50, '#ffffff', rot=-.04)
        if e2 > 0:
            u = e2; xx = lerp(1220, 1800, smooth(u / 1.0))
            with at(c, xx, 900, 1.2): jerry(c, '#1f8a4c')
            plate(c, 1560, 640, 'NIGERIAN FUEL OUT', u, 50, '#9be08a', rot=.04)
    elif md == 'lights':
        on = e1 > 0 or e0 > 1.2
        if on: glow(c, 960, 500, 900, rgb('#ffd27a'), .25)
        tank(c, q, X, Y, S_, lid=0 if on else .7, smile=.6 if on else 0)
        if e1 > 0: plate(c, 1450, 320, 'PRODUCTION STARTS', U_(q, 1), 60, '#f4d35e', rot=.04)
    elif md == 'rumble':
        sh = (math.sin(q.tg * 60) * 14 * max(0, 1 - e0 / .5) if 0 < e0 < .5 else 0) + (math.sin(q.tg * 60) * 18 * max(0, 1 - e1 / .5) if 0 < e1 < .5 else 0)
        tank(c, q, X + sh, Y, S_, smile=-.5, brow=-.8, squash=.05 * (sh / 18), hands='hold')
        if e0 > 0: bigtext(c, 'GRRR', 1400, 420, 120, '#f4d35e')
        if e1 > 0: bigtext(c, 'GRRRRR', 1420, 600, 140, '#ff8a7a')
    elif md == 'bowl':
        tank(c, q, X, Y, S_, smile=.1, hands='hold', mouth=.7 if e0 > 0 else 0)
        with at(c, X, Y - 110, 1): c.new_path(); c.arc(0, 0, 110, 0, math.pi); c.close_path(); fs(c, rgb('#e9e4d8'), 6); text(c, 'CRUDE', 0, 60, 40, INK)
        if e0 > 0:
            for k in range(10 if e1 > 0 else 1):
                u = (e0 if k == 0 else e1) - k * .15
                if u > 0: xx = lerp(-200, X - 60, clamp(u / .8)); yy = lerp(860, Y - 420, clamp(u / .8)); s_ = 1 - .6 * clamp((u - .6) / .3)
                if u > 0 and s_ > .05:
                    with at(c, xx, yy, s_ * .8): drum(c, '', '#30343c')
        if e1 > 0: plate(c, 1450, 300, 'LOTS OF IT', U_(q, 1), 64, '#f4d35e')
    elif md == 'door':
        tank(c, q, 760, Y, S_, hands='knock' if 0 < (e0 % .6) < .3 and e0 < 2 else 'tankrest', smile=-.2, gaze=(.8, 0))
        R(c, 1250, 360, 300, 500, 10, '#8a5a35', 7); C(c, 1500, 620, 14, '#f4d35e', 4); plate(c, 1400, 300, 'LOCAL CRUDE', 9, 50, '#ffffff')
        if e0 > 0 and e0 < 2: text(c, 'KNOCK', 1150, 420 - 20 * (e0 % .6), 60, rgb('#f4d35e'))
        if e1 > 0:
            with at(c, 1400, 600, max(.01, sp(e1))): C(c, 0, 0, 80, '#d9473a', 7); LN(c, -40, -40, 40, 40, lw=14, col='#ffffff'); LN(c, 40, -40, -40, 40, lw=14, col='#ffffff')
    elif md == 'dollars':
        tank(c, q, X, Y, S_, smile=-.7, brow=-.9, sweat=.6)
        for k in range(18):
            u = e0 - k * .08
            if u > 0:
                with at(c, X + 120 + u * (300 + k * 40), Y - 380 - u * 200 + u * u * 200, .8, u * 3): bill(c, '$')
        if e0 > 0: plate(c, 400, 300, 'PAID IN DOLLARS', U_(q, 0), 60, '#ff8a7a', rot=-.05)
    elif md == 'naira':
        k = clamp(e1 / .8) if e1 > 0 else 0; tank(c, q, X, Y, S_, smile=-.2 + 1.0 * k, hands='hold')
        with at(c, X, Y - 110, 1):
            c.new_path(); c.arc(0, 0, 110, 0, math.pi); c.close_path(); fs(c, rgb('#e9e4d8'), 6)
            for j in range(int(6 * k)):
                with at(c, -60 + j * 24, 10 - (j % 2) * 14, .6, (j - 3) * .1): naira(c, 120, 60, 'N')
        if e0 > 0: plate(c, 420, 300, 'NNPC: SELL IN NAIRA', U_(q, 0), 58, '#f4d35e', rot=-.04)
    elif md == 'slap':
        sl = e1 > 0; tank(c, q, X, Y, S_, plaster=1 if sl else 0, smile=-.7 if sl else 0, brow=-1 if sl else 0, squash=wobble(e1, .08) if sl else 0)
        if e0 > 0: plate(c, 1450, 300, '2025', U_(q, 0), 80, '#ffffff', rot=.04)
        if sl: plate(c, 1450, 460, 'LOSS: $476 MILLION', U_(q, 1) + .2, 62, '#ff8a7a', rot=-.03)
    elif md == 'pipe':
        tank(c, q, 600, Y, S_, smile=.8)
        k = 1 + 1.4 * smooth(e1 / .8) if e1 > 0 else 1; LN(c, 780, 820, 1900, 820, lw=30 * k, col='#9aa3ad'); LN(c, 780, 820, 1900, 820, lw=5, a=.4)
        with at(c, (1200 + q.tg * 90) % 1400 + 900, 620, .9): ship(c, 1, 'FUEL', '#1f8a4c')
        if e1 > 0: plate(c, 1300, 300, 'EXPORTS X2', U_(q, 1), 80, '#9be08a')
    elif md == 'phones':
        tank(c, q, X, Y, S_, hands='lift', smile=.7, gaze=(math.sin(q.t * 3) * .7, -.3))
        for k, (x_, nm) in enumerate(((560, 'SOUTH AFRICA'), (960, 'GHANA'), (1360, 'KENYA'))):
            u = q.e(k)
            if u > 0:
                with at(c, x_, 300, max(.01, sp(u))): phone_icon(c, u, nm)
    elif md == 'eucall':
        tank(c, q, 800, Y, S_, hands='ear', smile=.8)
        u = e0
        if u > 0:
            with at(c, 1400, 460, max(.01, sp(u)) * 1.4): phone_icon(c, u, 'EUROPE', '#2b4aa0')
    elif md == 'podium':
        glow(c, 960, 200, 900, rgb('#ffffff'), .2); tank(c, q, X, Y - 20, S_, smile=-.3, sweat=1, brow=-.4, hands='hold')
        R(c, 760, 720, 400, 330, 10, '#5a3a26', 7); LN(c, 960, 720, 1010, 560, lw=8); C(c, 1015, 550, 22, '#30343c', 4)
        if e0 > 0: plate(c, 960, 160, "THE REFINERY'S ANSWER", U_(q, 0), 64, '#f4d35e')
    elif md == 'meter':
        tank(c, q, 700, Y, S_, smile=.4 + .5 * clamp(e1), gaze=(.6, 0))
        v = 0 if e1 <= 0 else 1.82 * smooth(e1 / 1.5); col = '#3fbf6a' if e1 > 0 else '#d9473a'
        R(c, 1120, 380, 560, 300, 20, '#17181c', 7); text(c, 'PROFIT, H1 2026', 1400, 450, 44, (1, 1, 1)); text(c, '$%.2fB' % v, 1400, 600, 120, rgb(col), font='Patrick Hand')
    elif md == 'peel':
        u = e0; pk = clamp(u / .8) if u > 0 else 0; tank(c, q, X, Y, S_, plaster=0, smile=-.3 + 1.1 * pk, lid=.0)
        if pk < 1:
            with at(c, X - 95 + 300 * pk, Y - 30 - 380 * .34 - 500 * pk * pk, 1, -.35 + 4 * pk): R(c, -90, -26, 180, 52, 12, '#e9b98a', 4); text(c, '-$476M', 0, 12, 34, rgb('#b5281f'))
        if e1 > 0: plate(c, 1450, 300, 'AHH.', U_(q, 1), 80, '#9be08a')
    elif md == 'cake':
        tank(c, q, 640, Y, S_ * .9, smile=.5, gaze=(.9, .2))
        R(c, 1050, 760, 700, 40, 6, '#8a5a35', 6)
        with at(c, 1400, 760, .45): tank(c, q, 0, 0, 1, smile=.3, plaster=0, crown=0)
        if e1 > 0:
            u = e1; kx = lerp(1700, 1480, smooth(u / .6))
            with at(c, kx, 420, 1, -.6): R(c, -14, 0, 28, 90, 6, '#5a3a26', 4); PG(c, [(-16, -220), (16, -220), (16, 0), (-16, 0)], '#e9eef2', 4)
            plate(c, 960, 160, 'SELL A SLICE', u, 72, '#f4d35e')
    elif md == 'crown':
        u = e1; tank(c, q, X, Y, S_, crown=1 if u > .5 else 0, smile=.9)
        if 0 < u <= .5:
            with at(c, X + 40, lerp(-100, Y - 470, smooth(u / .5)), .9): i_crown(c)
        if e0 > 0: plate(c, 480, 300, '$2+ BILLION RAISED', U_(q, 0), 60, '#9be08a', rot=-.04)
        if u > 0: plate(c, 1450, 300, "AFRICA'S BIGGEST IPO", u, 58, '#f4d35e', rot=.04)
    elif md == 'wobble':
        tank(c, q, 760, Y, S_, crown=1, smile=-.1, gaze=(.6, -.3), lean=.03 * math.sin(q.tg * 5))
        if e0 > 0: plate(c, 1400, 260, 'STAKE: -$7.6B ON PAPER', U_(q, 0), 52, '#ff8a7a')
        if e1 > 0:
            cx, cy, r = 1400, 640, 200; k = smooth(e1 / .9); c.new_path(); c.arc(cx, cy, r, 0, TAU); fs(c, rgb('#e9e4d8'), 6)
            c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + TAU * .836 * k); c.close_path(); fs(c, rgb('#1f8a4c'), 5); plate(c, cx, cy + 270, 'DANGOTE OWNS 83.6%', e1, 48, '#ffffff')
    elif md in ('blueprint', 'twin', 'globe'):
        tank(c, q, 560, Y, S_ * .9, smile=.6, gaze=(.9, -.3), hands='point')
        if md == 'blueprint':
            u = e0; k = smooth(u / 1.0) if u > 0 else 0
            if k > 0: R(c, 900, 900 - 760 * k, 860, 760 * k, 6, '#2b5ea8', 6); [LN(c, 900, 900 - 760 * k + j * 60, 1760, 900 - 760 * k + j * 60, lw=2, col='#ffffff', a=.3) for j in range(int(12 * k))]
            if k > .8: c.new_path(); c.rectangle(1100, 300, 460, 520); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); text(c, 'PHASE 2', 1330, 260, 50, (1, 1, 1))
        if md == 'twin':
            u = e0; k = smooth(u / .8) if u > 0 else 0
            c.save(); c.push_group(); tank(c, q, 1300, Y, S_ * .9, smile=.6, plaster=0, crown=0); c.pop_group_to_source(); c.paint_with_alpha(.35 * k); c.restore()
            if e1 > 0: plate(c, 960, 170, '1.4 MILLION B/D BY 2029', U_(q, 1), 64, '#f4d35e')
        if md == 'globe':
            u = e1; k = sp(u) if u > 0 else 0
            if k > 0:
                with at(c, 1350, 600, max(.01, k)): C(c, 0, 0, 260, '#3b82d8', 8); PG(c, [(-60, -150), (60, -170), (120, -40), (40, 60), (-30, 0), (-80, -60)], '#5fbf6a', 5); C(c, 0, -40, 20, '#d9473a', 4)
            if e0 > 0: plate(c, 1350, 200, 'AMONG THE BIGGEST', U_(q, 0), 64, '#f4d35e')
    elif md == 'calm':
        tank(c, q, X, Y, S_, crown=1, smile=.4, lid=.3)
        if e1 > 0: plate(c, 1450, 300, '9 MONTHS', U_(q, 1), 80, '#f4d35e', rot=.04)
    else:
        tank(c, q, X, Y, S_)
    lab(c, q); finish(c, .5 if night else .38)

# ------------------------------------------------------------------ the motif: a Lagos pump display
@sc(pos=[(700, 420), (700, 420), (700, 420)], z=1.14, snd='ding')
def station(c, q):
    night = q.kw.get('night', 0); P = q.kw['p']; v = roll(q, P, q.kw.get('ro', 0)); up = len(P) > 1 and P[-1] > P[0]; moved = len(P) > 1 and q.e(q.kw.get('ro', 0)) > .2
    if night: cam(c, .5); vgrad(c, -700, -500, W + 1400, H + 1000, rgb('#0b1022'), rgb('#232a4a'))
    else: sky(c, '#f3b35a', '#fbe3b8', (1600, 200), q.t, 2)
    cam(c, .8); R(c, 160, 190, 1600, 80, 8, '#1f8a4c', 7); text(c, 'FILLING STATION', 960, 248, 58, (1, 1, 1))
    if night: glow(c, 960, 300, 900, rgb('#fff2c4'), .25)
    for x in (260, 1660): LN(c, x, 270, x, 840, lw=26, col='#e9e4d8'); LN(c, x, 270, x, 840, lw=4, a=.4)
    cam(c, 1); c.new_path(); c.rectangle(-500, 840, W + 1000, 600); fs(c, rgb('#5a5f68' if night else '#8a8f98'), 6)
    pump_box(c, 700, 860, 1.12, '{:,}'.format(int(round(v))), '#c8463c');
    shock = moved and up; happy = moved and not up
    car(c, 1340, 900, .8, '#f2c12e' if night else '#2d2f36')
    man(c, q, 1060, 960, 1.15, 'kunle', None, 'up' if shock else ('hips' if happy else 'rest'), brow=-1 if shock else 0, smile=-.6 if shock else (.7 if happy else .1), mouth=.8 if shock and q.kw.get('boom') else 0, sweat=1 if (shock or q.kw.get('sweat')) else 0, turn=-.3, gaze=(-.8, -.1))
    if night: glow(c, 700, 470, 260, rgb('#7dffb0'), .18)
    if q.kw.get('boom') and q.e(1) > .1: bigtext(c, '+65%', 1420, 420, 130, '#ff8a7a')
    if len(P) > 1 and P[-1] == 1275 and q.e(1) > .3 and not q.kw.get('boom'): plate(c, 1420, 440, 'ABOUT +65%', q.e(1) - .3, 70, '#ff8a7a', rot=.05)
    if q.kw.get('cheer') and q.e(1) > .2: plate(c, 1420, 440, '-N100. FOR A DAY.', q.e(1) - .2, 56, '#9be08a', rot=.05)
    text(c, 'N per litre at the refinery gate' if not night else '', 700, 1050, 30, (1, 1, 1)); lab(c, q); finish(c, .55 if night else .38)

# ------------------------------------------------------------------ the refinery gate at night
@sc(pos=[(1100, 560), (960, 420), (960, 420)], z=1.14, snd='thunk')
def gate(c, q):
    md = q.kw.get('mode'); day = q.kw.get('day', 0); e0, e1 = q.e(0), q.e(1)
    if day: sky(c, '#8fc3e6', '#f4e9d2', (1600, 220), q.t, 3)
    else: cam(c, .5); vgrad(c, -700, -500, W + 1400, H + 1000, rgb('#0b1022'), rgb('#232a4a'))
    cam(c, .7)
    for i in range(7): x = -100 + i * 320; R(c, x, 380, 50, 400, 6, '#3a4258' if not day else '#8a96a6', 4); [FB(c, x + 12, 420 + k * 60, 10, 10, '#ffd27a', .8) for k in range(6) if (k + i) % 2 and not day]
    glow(c, 1500, 300, 120, rgb('#ffb347'), .5); cam(c, 1); c.new_path(); c.rectangle(-600, 820, W + 1200, 700); fs(c, rgb('#3e4048' if not day else '#7a7d85'), 6)
    gx = 1180; opened = (md == 'open' and e0 > 0); ok = smooth(e0 / 1.2) if opened else 0
    R(c, gx - 30, 380, 60, 460, 6, '#6a707a', 6); R(c, gx + 640, 380, 60, 460, 6, '#6a707a', 6)
    rat = (math.sin(q.tg * 50) * 8 * max(0, 1 - e0 / .6)) if md == 'shut' and 0 < e0 < .6 else 0
    c.save(); c.translate(ok * 620 + rat, 0)
    for k in range(13): LN(c, gx + 30 + k * 48, 420, gx + 30 + k * 48, 830, lw=10, col='#8a909a')
    LN(c, gx + 30, 440, gx + 640, 440, lw=12, col='#8a909a'); LN(c, gx + 30, 800, gx + 640, 800, lw=12, col='#8a909a')
    sg = 'GATE' if md in ('wait', 'shut', 'open') else ('LOADING SUSPENDED' if (md == 'sign' and e0 > 0) or (md == 'sign80' and e1 > 0) else 'LOADING')
    flip = (md == 'sign' and 0 < e0 < .3) or (md == 'sign80' and 0 < e1 < .3)
    with at(c, gx + 335, 620, 1, 0):
        c.scale(1, abs(math.cos((e0 if md == 'sign' else e1) / .3 * math.pi)) if flip else 1); R(c, -230, -60, 460, 120, 10, '#c8312c' if 'SUSP' in sg else '#f4efe0', 6); text(c, sg, 0, 18, 48 if len(sg) > 10 else 60, (1, 1, 1) if 'SUSP' in sg else INK)
    c.restore()
    queue_x = 120 if md != 'open' else 120 + 900 * smooth(e0 / 2.5) if e0 > 0 else 120
    arr = clamp(e0 / 1.2) if md == 'wait' and e0 > 0 else 1
    for k in range(3): tanker(c, queue_x + lerp(-900, 0, arr) - k * 760 + 500, 960, .9, ('#c8463c', '#3b6ea5', '#e0a63a')[k], lights=not day)
    hx, hy = queue_x + lerp(-900, 0, arr) + 500 + 245 * .9, 960 - 225 * .9
    with at(c, hx, hy + 40, .38): actor(c, 0, 0, 1, LOOKS['kunle'], pose(q.tg, [(-9, 'rest')]), lid=.5 if md in ('wait', 'shut') and not day else 0, smile=-.3 if md in ('sign', 'sign80') else 0, brow=-.6 if md in ('shut', 'sign', 'sign80') else 0, mouth=.6 if md == 'wait' and (q.t % 3) < .5 and not day else 0, blink=blinking(q.tg, 1))
    if md == 'shut' and 0 < e0 < 1.2: bigtext(c, 'HONK!', 900, 520, 110, '#f4d35e')
    if md == 'wait' and e1 > 0 and not day: plate(c, 1500, 250, "AFRICA'S BIGGEST REFINERY", U_(q, 1), 56, '#f4d35e')
    if md == 'sign80' and e0 > 0: plate(c, 500, 280, 'CRUDE PASSES $80', U_(q, 0), 64, '#ff8a7a', rot=-.04)
    if md == 'open' and e0 > 0: plate(c, 1500, 250, 'OPEN', U_(q, 0), 90, '#9be08a')
    lab(c, q); finish(c, .38 if day else .55)

# ------------------------------------------------------------------ the Gulf map
GULF_IRAN = [(-200, -100), (1100, -120), (1500, 150), (1900, 260), (2200, 300), (2200, -200)]
def gulf_map(c, q, dawn=False):
    cam(c, .7); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#1d4a6a' if not dawn else '#3a5a8a'), rgb('#2b6f8f' if not dawn else '#f0a070'))
    for i in range(14): LN(c, -400, 60 + i * 80, W + 400, 60 + i * 80 + 20, lw=3, col='#ffffff', a=.05)
    cam(c, 1)
    iran = [(-300, -200), (-300, 380), (200, 330), (600, 300), (900, 330), (1150, 380), (1330, 470), (1440, 470), (1600, 420), (2300, 400), (2300, -200)]
    arab = [(-300, 1400), (-300, 780), (200, 700), (650, 600), (900, 560), (1040, 640), (1120, 600), (1250, 560), (1350, 610), (1420, 560), (1480, 640), (1600, 720), (1900, 800), (2300, 820), (2300, 1400)]
    c.new_path(); poly(c, iran); fs(c, rgb('#d9c08a'), 7); c.new_path(); poly(c, arab); fs(c, rgb('#e6cc96'), 7)
    text(c, 'IRAN', 700, 160, 80, rgb('#7a5a3a')); text(c, 'ARABIAN PENINSULA', 600, 900, 64, rgb('#7a5a3a')); text(c, 'THE GULF', 760, 470, 48, (1, 1, 1), a=.7)
    text(c, 'STRAIT OF HORMUZ', 1430, 360, 38, (1, 1, 1), a=.8)
SX, SY = 1440, 515
def tankers_line(c, q, speed, n=9, k0=0):
    for k in range(n):
        p = ((k / n) + q.tg * speed * .02) % 1 if speed else (k / n + k0) % 1
        x = lerp(500, 2100, p); y = 470 + 60 * math.sin(p * 6) if x < 1300 else lerp(500, 540, (x - 1300) / 800)
        with at(c, x, y, .28): ship(c, 1, '', '#30343c')
@sc(pos=[(700, 300), (1440, 515), (1440, 515), (1440, 515)], z=1.25, snd='boom')
def gulf(c, q):
    md = q.kw.get('mode'); e0, e1, e2 = q.e(0), q.e(1), q.e(2); gulf_map(c, q, md in ('dawn', 'flow'))
    moving = md in ('freeze',) and e1 <= 0 or md in ('flow', 'dawn') or (md == 'reopen' and e1 > 0) or md == 'strike' and q.kw.get('label') is None
    sp_ = .9 if md in ('flow',) else (.25 if md in ('reopen', 'dawn') else (.9 if moving else 0))
    if md == 'freeze' and e1 > 0: sp_ = 0
    tankers_line(c, q, sp_ if sp_ else 0, k0=.03 if md == 'freeze' else 0)
    gate_k = 0
    if md in ('shut',): gate_k = smooth(e0 / .3) if e0 > 0 else 0
    if md in ('zero', 'ceasefire', 'mines', 'creak', 'hitback', 'zoom'): gate_k = 1 if md in ('zero', 'ceasefire', 'creak', 'mines') else 0
    if md == 'reopen': gate_k = 1 - .5 * smooth(e0 / 1.0) if e0 > 0 else 1
    if md in ('creak',): gate_k = .5
    if md == 'mines': gate_k = .45
    if md == 'dawn': gate_k = .5 - .4 * smooth(e0 / 2) if e0 > 0 else .5
    if gate_k > 0:
        h = 330 * gate_k; cr = .03 * math.sin(q.tg * 3) if md == 'creak' else 0
        with at(c, SX, SY, 1, cr):
            R(c, -60, -200, 120, h * 1.2 if h else 1, 8, '#6a707a', 7)
            for k in range(4): LN(c, -40 + k * 27, -180, -40 + k * 27, -200 + h * 1.2 - 10, lw=8, col='#9aa3ad')
    if md == 'strike':
        for k, (x, y) in enumerate(((520, 160), (760, 120), (980, 220), (360, 260))): flash(c, x, y, e0 - k * .18, 1.0)
        if e1 > 0: plate(c, 700, 70, 'IRAN', U_(q, 1), 60, '#ff8a7a')
    if md == 'freeze':
        if e0 > 0: glow(c, SX, SY, 220, rgb('#ffffff'), .25 * clamp(e0));
        if e1 > 0: bigtext(c, '...', SX, 380, 120, '#ffffff')
    if md == 'hitback':
        for k, (x, y) in enumerate(((600, 700), (900, 620), (1250, 640), (1500, 700))):
            u = e0 - k * .15
            if u > 0: kk = clamp(u / .8); sx_, sy_ = 800, 250; c.new_path(); c.move_to(sx_, sy_); c.curve_to(sx_, sy_ - 200, x, y - 300, lerp(sx_, x, kk), lerp(sy_, y, kk)); c.set_source_rgba(1, .6, .3, .8); c.set_line_width(6); c.stroke()
            if u > .8: flash(c, x, y, u - .8, .7)
    if md == 'shut' and e0 > 0: plate(c, SX, 820, 'CLOSED', U_(q, 0), 90, '#ff8a7a')
    if md == 'zoom':
        if e0 > 0: glow(c, SX, SY, 260, rgb('#fff2c4'), .5 * clamp(e0))
        if e1 > 0: plate(c, SX, 820, 'ABOUT 1/5 OF THE WORLD\'S OIL', U_(q, 1), 50, '#f4d35e')
    if md in ('zero', 'flow'):
        v = (20e6 * (1 - smooth(e1 / 1.5)) if e1 > 0 else 20e6) if md == 'zero' else (lerp(10e6, 17e6, smooth(e1 / 1.5)) if e1 > 0 else 10e6)
        R(c, 1180, 760, 640, 150, 16, '#17181c', 6); text(c, '{:,}'.format(int(v)), 1500, 865, 90, rgb('#7dffb0'), font='Patrick Hand'); text(c, 'BARRELS / DAY', 1500, 950, 40, (1, 1, 1))
        if md == 'flow' and e1 > 0: plate(c, 1500, 680, 'MIDDLE EAST EXPORTS, DEC 2026', U_(q, 1), 44, '#ffffff')
    if md == 'ceasefire' and e0 > 0:
        u = e0
        with at(c, 960, 300, max(.01, sp(u))): LN(c, 0, 0, 0, 260, lw=10); PG(c, [(0, 0), (180 + 10 * math.sin(q.tg * 6), 20), (170, 110), (0, 100)], '#ffffff', 6)
        plate(c, 960, 640, 'CEASEFIRE', u, 80, '#ffffff')
    if md == 'reopen' and e0 > 0: plate(c, 1500, 820, 'OPEN... SLOWLY', U_(q, 0), 64, '#f4d35e')
    if md == 'mines':
        for k in range(3): flash(c, SX - 120 + k * 120, SY + 60 - k * 20, e0 - k * .3, .6)
        if e1 > 0: plate(c, SX, 820, '3 TANKERS HIT MINES', U_(q, 1), 56, '#ff8a7a')
    if md == 'creak' and e0 > 0: plate(c, 1500, 820, 'NOT OVER', U_(q, 0), 90, '#ff8a7a')
    if md == 'dawn' and e0 > 0: plate(c, 960, 160, 'SLOWLY OPENING', U_(q, 0), 70, '#f4d35e')
    lab(c, q); finish(c, .4)

# ------------------------------------------------------------------ cold open extras
@sc(pos=[(960, 520)], z=1.08, snd='boom')
def titlecard(c, q):
    cam(c, .8); vgrad(c, -400, -300, W + 800, H + 600, rgb('#1d1440'), rgb('#4a2a6a')); glow(c, 960, 560, 900, rgb('#ff8a4a'), .3); cam(c, 1)
    gulf_k = clamp(q.t / .6)
    with at(c, 1450, 980, .6): tank(c, q, 0, 0, 1, smile=.7, gaze=(-.6, -.3), crown=0, plaster=0)
    pump_box(c, 430, 1000, .75, '1,275')
    bigtext(c, 'HOW A WAR IN IRAN', 960, 300, 120 * (1 + .08 * wobble(q.e(0), .3) if q.e(0) > 0 else 1), '#ffffff')
    bigtext(c, 'MADE A NIGERIAN REFINERY', 960, 450, 104, '#ffffff')
    bigtext(c, 'RICH', 960, 640, 210 * (max(.01, sp(q.e(1))) if q.e(1) > 0 else .01), '#f4d35e')
    finish(c, .45)
@sc(pos=[(960, 600)], z=1.2, snd='ding')
def drip(c, q):
    cam(c, .8); vgrad(c, -400, -300, W + 800, H + 600, rgb('#0b1022'), rgb('#232a4a')); cam(c, 1)
    with at(c, 960, 420, 2.2, -.5): R(c, -60, -40, 260, 80, 16, '#30343c', 6); R(c, 180, -26, 120, 52, 10, '#9aa3ad', 5)
    u = q.e(0); y = 520 + (600 * u * u if u > 0 else 0) + 10 * math.sin(q.t * 4)
    if y < 1000: c.new_path(); c.move_to(1250, y - 40); c.curve_to(1220, y, 1225, y + 30, 1250, y + 32); c.curve_to(1275, y + 30, 1280, y, 1250, y - 40); fs(c, rgb('#f4d35e'), 4)
    if u > .6: plate(c, 960, 200, 'WHO PAID?', u - .6, 90, '#ffffff')
    finish(c, .55)

# ------------------------------------------------------------------ skits: two people, closeup on whoever talks
L_ = (760, 620, 1.55); R_ = (1160, 620, 1.55)
@sc(foc=dict(A=L_, G=L_, M=L_, K=L_, P=L_, C=L_, U=L_, D=R_, H=R_, F=R_, S=R_, Q=R_, R=R_, V=R_), snd='pop2')
def skit(c, q):
    st = q.kw['set']; a, b = q.kw['a'], q.kw['b']; wa = q.lines[0]['who']; wb = next((l['who'] for l in q.lines if l['who'] != wa), 'X')
    if st in ('nightpump', 'daypump'):
        night = st == 'nightpump'
        if night: cam(c, .5); vgrad(c, -700, -500, W + 1400, H + 1000, rgb('#0b1022'), rgb('#232a4a'))
        else: sky(c, '#f3b35a', '#fbe3b8', (1600, 200), q.t, 2)
        cam(c, .8); R(c, 160, 190, 1600, 80, 8, '#1f8a4c', 7); text(c, 'FILLING STATION', 960, 248, 58, (1, 1, 1)); cam(c, 1)
        c.new_path(); c.rectangle(-500, 840, W + 1000, 600); fs(c, rgb('#5a5f68' if night else '#8a8f98'), 6)
        v = 774 if night else 739
        if night and q.li(2) > 0: v = int(lerp(774, 874, smooth(q.li(2) / 1.5)))
        pump_box(c, 300, 860, .9, '{:,}'.format(v));
        if night: car(c, 1650, 900, .8, '#f2c12e')
        if st == 'daypump':
            with at(c, 300, 860 - 400 * .9, 1, .12 * smooth(q.li(1) / .5) if q.li(1) > 0 else 0): face(c, 0, -60, 60, gaze=(.8, 0), smile=.2, skin='#101418')
    elif st == 'rustygate':
        sky(c, '#2c2a5a', '#f39a6a', (1400, 640), q.t, 0); cam(c, .7)
        for i in range(4): x = 200 + i * 420; R(c, x, 340, 220, 420, 10, ('#8a5a3a', '#7a4a2e')[i % 2], 5); [C(c, x + 30 + j * 50, 380 + j * 70, 16, '#5a3a20', 0.1) for j in range(4)]
        cam(c, 1); c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#6a5a4a'), 6)
        fall = q.li(3) > 0; ang = .9 * smooth(q.li(3) / .6) if fall else 0
        with at(c, 960, 820, 1, ang): [LN(c, -300 + k * 60, 0, -300 + k * 60, -380, lw=10, col='#8a6a4a') for k in range(11)]; LN(c, -300, -360, 300, -360, lw=12, col='#8a6a4a')
    elif st == 'airport':
        room(c, '#d6dde6', '#6a6f78', 860, '#c4ccd6'); window(c, 1380, 120, 420, 300, False, 8); cam(c, 1)
        R(c, 200, 180, 300, 220, 10, '#fffdf4', 6); c.new_path(); c.arc(350, 330, 100, math.pi, TAU); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); LN(c, 350, 330, 262, 300, lw=8, col='#c8312c'); text(c, 'FUEL', 350, 380, 40, INK); text(c, 'E', 258, 300, 30, rgb('#c8312c'))
        with at(c, 1590, 330, .5, 0): PG(c, [(-200, 0), (200, -20), (230, 10), (-180, 30)], '#ffffff', 6)
    elif st == 'cabin':
        cam(c, .8); FB(c, -400, -300, W + 800, H + 600, '#e6e2d8')
        for k in range(4): R(c, 160 + k * 440, 220, 200, 150, 60, '#bfe3f2', 7); cloud(c, 260 + k * 440 - (q.tg * 80) % 300, 300, .6)
        cam(c, 1); FB(c, -400, 820, W + 800, 400, '#5a5f68')
        for k in range(3): R(c, 1300 + k * 140, 600, 120, 260, 30, '#3b5b8c', 6)
        on = who_talks(q) == 'Q'; R(c, 1420, 120, 260, 80, 12, '#30343c', 5)
        for k in range(8): C(c, 1450 + k * 28, 160, 8, '#7dffb0' if on and (k + int(q.tg * 12)) % 3 else '#555566', 0.1)
        text(c, 'CAPTAIN', 1550, 240, 40, INK)
    elif st == 'danfo':
        sky(c, '#f3b35a', '#fbe3b8', (1650, 200), q.t, 2); U.skyline(c, False, 6); cam(c, 1); c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#4a4d55'), 6)
        gone = q.li(2) > 1.0; dx = 1400 * smooth((q.li(2) - 1.0) / 1.2) if gone else 0
        danfo(c, 1400 + dx, 900, 1.15)
    elif st == 'compound':
        sky(c, '#2c2a5a', '#f39a6a', (1500, 620), q.t, 0); cam(c, .8); R(c, -200, 420, W + 400, 400, 6, '#c9b48e', 6); window(c, 300, 480, 260, 200, True, 2); window(c, 1360, 480, 260, 200, True, 5); cam(c, 1)
        c.new_path(); c.rectangle(-500, 820, W + 1000, 600); fs(c, rgb('#8a7a5a'), 6)
        for x in (700, 1220): R(c, x - 70, 780, 140, 30, 6, '#3b82d8', 5); LN(c, x - 60, 810, x - 60, 900, lw=6, col='#3b82d8'); LN(c, x + 60, 810, x + 60, 900, lw=6, col='#3b82d8')
    sp_ = who_talks(q)
    if st == 'cabin':
        man(c, q, 760, 1000, 1.3, a, wa, 'rest', turn=.4, gaze=(.9, -.4) if sp_ == 'Q' else (.3, 0), brow=-.3)
    elif st == 'danfo':
        dx = 1400 * smooth((q.li(2) - 1.0) / 1.2) if q.li(2) > 1.0 else 0
        man(c, q, 1080 + dx, 960, 1.15, a, wa, 'point', turn=-.4, gaze=(-.9, 0))
        man(c, q, 560, 960, 1.25, b, wb, 'hips', turn=.4, gaze=(.9, 0), brow=-.6)
    else:
        sa = 1.2; man(c, q, 760, 960, sa, a, wa, 'rest', turn=.35, gaze=(.9, 0) if sp_ == wb else (.4, 0), brow=-.3 if st in ('airport',) else 0)
        man(c, q, 1160, 960, sa, b, wb, 'rest', turn=-.35, gaze=(-.9, 0) if sp_ == wa else (-.4, 0), brow=-.4 if st == 'airport' and q.li(1) > 0 else 0)
    finish(c, .45 if st in ('nightpump', 'rustygate', 'compound') else .38)

# ------------------------------------------------------------------ cards
@sc(flat=True)
def chapter(c, q):
    cam(c, 1); FB(c, -300, -300, W + 600, H + 600, '#0e0c12'); k = ease(q.t / .5); n = q.kw.get('num', q.kw['n']); text(c, 'PART ' + str(n), 960, 380, 60, rgb('#f4d35e'), a=k)
    s = q.kw['title']; m = int(len(s) * clamp((q.t - .15) / .8) + .99); w = text_width(c, s, 120); text(c, s[:m], 960 - w / 2, 560, 120, (1, 1, 1), align='l')
    LN(c, 960 - 330 * k, 640, 960 + 330 * k, 640, lw=5, col='#f4d35e')
    with at(c, 960, 1000, .45, wobble(q.t, .2)): tank(c, q, 0, 0, 1, smile=.5)
@sc(snd='thunk', flat=True)
def card(c, q):
    word_card(c, q.tg, q.words(0), punch=q.kw.get('punch'), size=96)
    if q.kw.get('src'): screen(c); text(c, '- ' + q.kw['src'], 960, 900, 44, (.75, .75, .8), a=clamp((q.t - .6) / .5))
@sc(flat=True)
def endcard(c, q):
    cam(c, 1); FB(c, -300, -300, W + 600, H + 600, '#0e0c12')
    with at(c, 960, 760, .7): tank(c, q, 0, 0, 1, crown=1, smile=.8, hands='wave' if 'wave' in PH else 'lift')
    text(c, 'Figures as of December 2026. Sources are in the description.', 960, 880, 46, (1, 1, 1), a=clamp(q.t / .5))
    text(c, 'Nothing in this video is investment advice.', 960, 950, 46, rgb('#f4d35e'), a=clamp((q.t - .3) / .5))
