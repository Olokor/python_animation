"""
EP11 - Why engineers shut a good oil well on purpose: the pressure buildup test, no formulas (9:16, about 2 min)
FINGERPRINT 13393814: entry = an action (a flowing well gets shut); lens = the insider; myth vs record;
comparisons = the borehole pump in a compound, zobo through a pinched straw; skit = night shift in a control room;
mascot = the oil drop (two feelings, no facts); ending = a quiet human detail.

First video to use rich.py: cut-away well, amber = pressure everywhere, leader-line labels, honesty notes,
receipts from sources, a magnifier into the pores, keyword boxes in captions.

Sources:
  Ramey and Cobb, "A General Pressure Buildup Theory for a Well in a Closed Drainage Area", JPT, Dec 1971 (Theis 1935, water wells; Horner 1951)
  Miller, Dyes and Hutchinson, AIME 1950, abstract ("the rise in bottom hole pressure when a well is shut in")
  SLB Oilfield Review, "The Defining Series: Well Testing Fundamentals", 2024 (skin = damage incurred during drilling)
  Southwestern Petroleum Short Course 1994, buildup design paper ("Lengthy shut-in periods are undesirable due to costs and lost daily production")
  "Almost twice" = my own worked example (rich.RES: skin +8, flow efficiency about 52 percent), said as such in the video.

Run:  python ep11_shut_in_on_purpose.py check   then   python ep11_shut_in_on_purpose.py all
"""
from newsets import *
from mascots import drop_guy, REST, UP, SHRUG, WAVE
from lib import B, Episode, card_scene, comment_war_scene, end_card_scene, person
import rich as R

NAME = 'ep11_shut_in_on_purpose'
VOICES = {'N': 'en-US-AndrewMultilingualNeural', 'OIL': 'en-US-BrianMultilingualNeural',
          'OP1': 'en-US-EmmaMultilingualNeural', 'OP2': 'en-US-AvaMultilingualNeural'}
CAST = dict(eng=dict(skin='#6b4226', shirt='#f77f00', pants='#264653', hair='#120c08', style='short', hat='hardhat'),
            mama=dict(skin='#8d5a3b', shirt='#2a9d8f', pants='#6d597a', hair='#120c08', style='bun'),
            op1=dict(skin='#7a4b33', shirt='#3a86ff', pants='#22304a', hair='#120c08', style='bob', glasses=True),
            op2=dict(skin='#5e3a26', shirt='#f77f00', pants='#264653', hair='#120c08', style='bald', hat='hardhat'),
            kid=dict(skin='#6e4630', shirt='#e63946', pants='#3d405b', hair='#120c08', style='curly'))
GREY = (.82, .84, .86)

# ------------------------------------------------------------------ shared sets
def dusk(c, tg):
    V.sky(c, '#1b1f4a', '#c0507a', '#ffb36b', .55); E.cam(c, .55); glow(c, 760, 900, 380, rgb('#ffd9a0'), .5)
    c.arc(760, 900, 70, 0, TAU); fill(c, rgb('#fff0c8')); V.clouds(c, tg, 620, col=(1, .8, .85), a=.3, seed=8); E.cam(c, 1)

def field(c, tg, y=1120):
    dusk(c, tg); E.cam(c, .8); V.far_city(c, y - 40, tg, seed=4, col='#2a2440') if hasattr(V, 'far_city') else None
    E.cam(c, 1); V.ground(c, y, '#5a4632')

SURF, PAY, BOT = 520, (1035, 1170), 1232

def cutaway(c, tg, b, flow=0.0, t_flow=480.0, dt=0.0, funnel=True, curve=False, notes=(), shut=0.0, turning=0.0, fluid=None, skin=False):
    """the master cut-away: sky strip, ground, layers, oil sand, one well, amber pressure"""
    dusk(c, tg); R.surface(c, SURF, tg)
    R.strata(c, SURF + 38, 2300, tg, pay=PAY, seed=2)
    if funnel: R.funnel(c, 540, PAY[0] + 4, PAY[1] - 4, t_flow, dt, skin=skin)
    R.wellbore(c, 540, SURF + 38, BOT, tg, pay=PAY, flow=flow, fluid=fluid)
    R.valve_top(c, 540, SURF, .5, tg, shut, turning)
    if curve:
        R.pcurve(c, 540, 980, .25, t_flow, dt, skin=skin)
        R.sans(c, 'PRESSURE', 170, 640, 34, rgb(R.PRES_HI), outline=(INK, 8), spacing=3)
    R.note(c, list(notes))

def lab(c, b, items):
    """items: (text, x, y, tx, ty, when 0..1 of the line)"""
    for s, x, y, tx, ty, w in items: R.label(c, x, y, tx, ty, s, clamp((tg_now() - b.at(w)) / .6))

def tg_now(): return E.TNOW

# ------------------------------------------------------------------ scenes
def s_hook(c, k, tg, b):
    field(c, tg); shut = clamp((tg - b.at(.62)) / .9)
    A.wellhead(c, 360, 1130, 1.0, tg, open_=1 - shut, turning=shut * 1.5)
    P(c, 600, 1310, 1.15, **CAST['eng'], armL=2.4 if shut > 0 else -.2, mood='neutral', blink=bk(tg), flip=True)
    tag(c, 300, 600, '500 b/d', pop(tg - b.at(.15)), size=74, col='#80ffdb')
    if shut > 0: stamp(c, 760, 560, 'SHUT', (tg - b.at(.75)) / .25, size=96, col='#e63946')

def s_myth(c, k, tg, b):
    field(c, tg); A.wellhead(c, 360, 1130, 1.0, tg, open_=0)
    stamp(c, 600, 560, b.kw.get('stamp', 'MYTH'), (tg - b.at(.05)) / .25, size=110, col='#e63946')
    T(c, 'shut = dead?', 600, 760, 86, WHITE, outline=(INK, 10))

def s_gauge(c, k, tg, b):
    cutaway(c, tg, b, shut=1, funnel=False, notes=['Well drawn wider than true', 'Depths illustrative, none measured'])
    stamp(c, 820, 400, 'RECORD', (tg - b.at(.02)) / .25, size=74, col='#2a9d8f')
    lab(c, b, [('GAUGE', 820, 1290, 548, BOT - 30, .35), ('CASING', 860, 760, 580, 760, .55), ('CEMENT', 200, 860, 480, 860, .65),
               ('OIL SAND', 820, 1110, 700, 1100, .8)])

def s_funnel(c, k, tg, b):
    cutaway(c, tg, b, flow=1, curve=True, notes=['Pressure shown in amber', 'Distance from the well not to scale'])
    lab(c, b, [('LOW', 380, 1000, 540, 975, .55), ('HIGH', 1000, 620, 900, 700, .75)])

def s_fill(c, k, tg, b):
    dt = 10 ** lerp(-2.0, 2.0, smooth(clamp((tg - b.at(.1)) / max(.5, b.vend - b.at(.1)))))
    cutaway(c, tg, b, shut=1, dt=dt, curve=True, notes=['Pressure shown in amber', 'Time compressed'])
    for q in range(3):
        ph = (tg * .5 + q / 3) % 1; R.ring(c, 540, (PAY[0] + PAY[1]) / 2, 700, 1 - ph)
    M.odometer(c, 830, 400, min(99.9, dt), 2, 56, '', decimals=1)
    L.plate(c, 830, 400, 260, 110); T(c, 'hours shut', 830, 490, 44, WHITE, outline=(INK, 8))

def s_tunnel(c, k, tg, b):
    """inside the oil sand, at a perforation: the mascot and the steel door"""
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#9a7448', 300, 1400, .2, outline=False)
    R.grain(c, 'tun', -200, 250, W + 200, 1400, 2.4, light=(1, .95, .8), dark=(.2, .12, .05), a=.4)
    c.rectangle(-700, -700, W + 1400, H + 1400); c.set_source_rgba(.17, .12, .07, .35); c.fill()
    glow(c, 300, 760, 300, rgb(R.PRES), .25)
    c.new_path(); c.save(); c.translate(300, 760); c.scale(1, 1.2); c.arc(0, 0, 210, 0, TAU); c.restore(); c.set_source_rgb(.07, .06, .06); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    c.new_path(); c.save(); c.translate(300, 760); c.scale(1, 1.2); c.arc(0, 0, 230, 0, TAU); c.restore(); c.set_source_rgb(*rgb(R.STEEL)); c.set_line_width(26); c.stroke()
    shut = b.kw.get('shut', 1.0); u = clamp((tg - b.start) / .7)
    gate = lerp(0, 1, u) if shut else lerp(1, 0, u)
    if gate > 0:
        c.save(); c.new_path(); c.save(); c.translate(300, 760); c.scale(1, 1.2); c.arc(0, 0, 214, 0, TAU); c.restore(); c.clip()
        hh = 520 * gate; c.new_path(); c.rectangle(80, 500, 440, hh); V.hfill(c, '#8d99a6', 80, 520, .3, lw=6)
        for q in range(4): line(c, 80, 540 + q * 110, 520, 540 + q * 110, 4, INK, .5 * gate)
        c.restore()
    happy = not shut
    drop_guy(c, 760, 1290, 1.25, hands=M.pose(tg, [(0, REST), (b.start + .3, UP if happy else SHRUG)]), mouth=b.talk(tg, 'OIL'),
             blink=bk(tg), col='#2b2a33', smile=.9 if happy else -.4, brow=0 if happy else -.8, gaze=(-.7, 0), squash=M.wobble(tg - b.start - .3, .08))

def s_chart(c, k, tg, b):
    cutaway(c, tg, b, shut=1, funnel=True, dt=50)
    c.new_path(); c.rectangle(-700, -700, W + 1400, H + 1400); c.set_source_rgba(0, 0, 0, .45); c.fill()
    R.gauge_chart(c, 110, 470, 860, 560, clamp((tg - b.start) / max(.5, b.vend - b.start) * 1.1))
    R.note(c, ['Example well, not real data'])

def s_borehole(c, k, tg, b):
    """compound, borehole pump, overhead tank; underground the water cone fills back when the pump stops"""
    A.day_sky(c, tg); E.cam(c, 1); gy = 760
    c.new_path(); rr(c, 600, 430, 300, 210, 8); V.gfill(c, '#e9d8b4', 430, 640, .15); c.new_path(); poly(c, [(580, 440), (750, 360), (920, 440)]); V.gfill(c, '#b5452f', 360, 440, .2)
    for x in (680, 820): c.new_path(); rr(c, x - 30, 500, 60, 70, 4); V.gfill(c, '#8ecae6', 500, 570, .1)
    for x in (150, 310): line(c, x, gy, x + 10 * (1 if x > 200 else -1), 470, 12)
    c.new_path(); rr(c, 120, 360, 220, 120, 12); V.gfill(c, '#1d3557', 360, 480, .25)
    T(c, 'TANK', 230, 440, 54, WHITE, kind='label')
    R.surface(c, gy, tg, col='#7aa95c', soil='#9a6b43')
    R.strata(c, gy + 38, 1500, tg, seed=5)
    wt = 940
    pump_off = clamp((tg - b.at(.3)) / .4); rec = smooth(clamp((tg - b.at(.4)) / max(.4, b.vend - b.at(.4))))
    xs = np.arange(-100, 1200, 10.0); d = np.abs(xs - 420)
    draw_down = (1 - rec) * 230 * np.exp(-d / 160) + (1 - rec) * 30
    c.new_path(); poly(c, list(zip(xs, wt + draw_down)) + [(1200, 1400), (-100, 1400)])
    c.set_source_rgba(.2, .55, .95, .45); c.fill()
    c.new_path(); [c.line_to(x, y) for x, y in zip(xs, wt + draw_down)]; c.set_source_rgb(.55, .85, 1); c.set_line_width(6); c.stroke()
    rr(c, 404, gy - 30, 32, 560, 6); V.hfill(c, '#adb5bd', 404, 436, .3, lw=4)
    rr(c, 380, gy - 90, 80, 70, 10); V.gfill(c, '#2a9d8f', gy - 90, gy - 20, .25)
    if pump_off < 1:
        for q in range(8): ph = (tg * 1.3 + q / 8) % 1; c.new_path(); c.arc(420, lerp(gy + 500, gy - 60, ph), 8, 0, TAU); c.set_source_rgba(.5, .8, 1, .9 * (1 - pump_off)); c.fill()
    P(c, 560, 1000 - 240, .9, **CAST['mama'], armL=2.2 if pump_off > 0 else -.2, blink=bk(tg), mood='happy' if rec > .5 else 'neutral', flip=True)
    tag(c, 720, 900, 'WATER LEVEL', pop(tg - b.at(.5)), size=50, col='#8ecae6')
    R.note(c, ['Water shown in blue'])

def s_history(c, k, tg, b):
    """1935: a water well with a windmill, sepia sky; the receipt"""
    V.sky(c, '#c9a46a', '#e8d2a0', '#f5e6c4', .55); E.cam(c, 1); V.ground(c, 1150, '#9c7a52')
    x = 300; line(c, x - 60, 1150, x, 640, 12); line(c, x + 60, 1150, x, 640, 12); line(c, x - 30, 900, x + 30, 900, 8)
    c.save(); c.translate(x, 630); c.rotate(tg * 1.4)
    for q in range(8): c.save(); c.rotate(q * TAU / 8); c.new_path(); poly(c, [(0, 0), (120, -14), (120, 14)]); V.gfill(c, '#e9ecef', -14, 14, .2, lw=3); c.restore()
    c.restore(); c.new_path(); c.arc(x, 630, 16, 0, TAU); fill(c, INK)
    calendar(c, 820, 470, 'YEAR', '1935', 1.1)
    R.receipt(c, 90, 960, 900, 'buildup pressures in a shut-in waterwell', 'Ramey and Cobb, JPT, Dec 1971', clamp((tg - b.at(.45)) / .6),
              before='In 1935, Theis showed that')

def s_oilmen(c, k, tg, b):
    A.office(c, tg); E.cam(c, 1)
    calendar(c, 250, 470, 'MDH', '1950', 1.0)
    calendar(c, 560, 470, 'HORNER', '1951', 1.0 * min(1.15, pop(tg - b.at(.7))))
    R.receipt(c, 90, 700, 900, 'the rise in bottom hole pressure when a well is shut in', 'Miller, Dyes and Hutchinson, AIME, 1950',
              clamp((tg - b.at(.2)) / .6))
    P(c, 870, 1300, 1.05, **CAST['op1'], armL=2.0, blink=bk(tg), flip=True)

def s_tworocks(c, k, tg, b):
    """two wells, two rocks: the pressure in the good rock climbs fast, in the tight rock slowly"""
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#141821', 300, 1300, .1, outline=False)
    u = clamp((tg - b.at(.15)) / max(.6, b.vend - b.at(.15)))
    for i, (x, nm, dmg, speed, col) in enumerate(((290, 'GOOD ROCK', 0.0, 4.0, '#80ffdb'), (790, 'TIGHT ROCK', .9, .7, '#ff8fa3'))):
        R.loupe(c, x, 600, 190, x, 600, lambda c_, d=dmg: R.pores(c_, 190, tg, damage=d, oil=.8, seed=4 + i), 1.0)
        lvl = 1 - math.exp(-u * speed)
        rr(c, x - 50, 840, 100, 380, 26); V.gfill(c, '#2b2d42', 840, 1220, .2)
        hh = 340 * lvl; rr(c, x - 34, 1200 - hh, 68, hh, 18); V.gfill(c, R.PRES, 1200 - hh, 1200, .25, outline=False)
        glow(c, x, 1200 - hh, 70, rgb(R.PRES), .4)
        R.sans(c, nm, x, 400 - 18, 40, rgb(col), align='c', outline=(INK, 9), spacing=3)
    R.note(c, ['Grains drawn far larger than true', 'Pressure shown in amber'])

def s_skin(c, k, tg, b):
    cutaway(c, tg, b, flow=.5, funnel=True, skin=True, notes=['Magnified illustration', 'Pressure shown in amber'])
    R.loupe(c, 820, 780, 190, 640, 1100, lambda c_: R.pores(c_, 190, tg, damage=b.kw.get('dmg', 1.0), flow=.3, oil=.7, seed=4),
            clamp((tg - b.at(.15)) / .5))
    lab(c, b, [('SKIN', 330, 960, 612, 1100, b.kw.get('lw', .6))])
    if b.kw.get('rec'):
        R.receipt(c, 40, 560, 420, 'damage to the formation incurred during drilling', 'SLB Oilfield Review, 2024', clamp((tg - b.at(.35)) / .6), size=32)

def s_straw(c, k, tg, b):
    A.day_sky(c, tg, '#f4a261', '#ffd6a5', '#fff1e6'); E.cam(c, 1); V.ground(c, 1140, '#b07a4a')
    rr(c, 60, 1010, 560, 40, 8); V.gfill(c, '#8a5a2b', 1010, 1050, .2)
    for x in (110, 570): rr(c, x - 14, 1050, 28, 200, 4); V.hfill(c, '#6b4526', x - 14, x + 14)
    pinch = clamp((tg - b.at(.45)) / .4)
    x0, y0, x1, y1 = 330, 880, 738, 985
    line(c, x0, y0, x1, y1, 22); line(c, x0, y0, x1, y1, 13, rgb('#e9ecef'))
    for q in range(10):
        ph = (tg * (1.6 - 1.35 * pinch) + q / 10) % 1
        c.new_path(); c.arc(lerp(x0, x1, ph), lerp(y0, y1, ph), 5, 0, TAU); c.set_source_rgba(.75, .05, .1, .95); c.fill()
    c.new_path(); poly(c, [(200, 800), (420, 800), (400, 1010), (220, 1010)]); V.gfill(c, '#9d0208', 800, 1010, .2)
    line(c, 206, 830, 414, 830, 8, rgb('#d00000'))
    if pinch > 0:
        cx_, cy_ = lerp(x0, x1, .18), lerp(y0, y1, .18)
        c.save(); c.translate(cx_, cy_); c.rotate(.3); c.scale(1, 1 - .4 * pinch); c.new_path(); rr(c, -36, -30, 72, 60, 16); V.gfill(c, '#ffb3c1', -30, 30, .2); c.restore()
    P(c, 790, 1300, 1.15, **CAST['kid'], armL=1.5, blink=bk(tg), mood='worried' if pinch > .5 else 'happy', flip=True)
    if pinch > .5: R.label(c, 230, 690, lerp(x0, x1, .18), lerp(y0, y1, .18) - 30, 'SKIN', clamp((tg - b.at(.6)) / .5))

def s_ops(c, k, tg, b):
    A.control_room(c, tg); E.cam(c, 1)
    R.gauge_chart(c, 640, 400, 340, 200, 1.0, a=.95, title='WELL 7', pen=False)
    P(c, 270, 1220, 1.1, **CAST['op1'], mouth=b.talk(tg, 'OP1'), blink=bk(tg, .6), mood=b.kw.get('m1', 'neutral'), armR=1.0 if b.spk == 'OP1' else -.2)
    P(c, 810, 1220, 1.1, **CAST['op2'], flip=True, mouth=b.talk(tg, 'OP2'), blink=bk(tg, 1.9), mood=b.kw.get('m2', 'neutral'), armR=1.0 if b.spk == 'OP2' else -.2)

def s_acid(c, k, tg, b):
    u = clamp((tg - b.at(.1)) / max(.6, b.at(.7) - b.at(.1)))
    cutaway(c, tg, b, flow=1, funnel=True, notes=['My worked example, ideal case', 'Acid shown in green'])
    for q in range(10):
        ph = (tg * .8 + q / 10) % 1
        if ph < u: c.new_path(); c.arc(540 + 10 * math.sin(q), lerp(SURF + 60, BOT - 80, ph), 9, 0, TAU); c.set_source_rgba(.4, 1, .5, .8); c.fill()
    R.loupe(c, 790, 700, 200, 640, 1100, lambda c_: R.pores(c_, 200, tg, damage=1 - u, flow=.4 + .6 * u, oil=.7, seed=4), 1.0)
    tag(c, 260, 420, '500 b/d', 1.0, size=60, col='#e9ecef')
    tag(c, 260, 560, '~970 b/d', pop(tg - b.at(.75)), size=64, col='#80ffdb')

def s_cost(c, k, tg, b):
    field(c, tg); A.wellhead(c, 300, 1130, .95, tg, open_=0, locked=False)
    n = int(clamp((tg - b.start) / max(.6, b.vend - b.start)) * 12)
    for i in range(n): A.barrel(c, 600 + (i % 4) * 95, 1180 - (i // 4) * 120, .5, col='#6c757d')
    wall_clock(c, 820, 520, 90, 3 + (tg - b.start) * 2)
    R.receipt(c, 60, 330, 560, 'Lengthy shut-in periods are undesirable due to costs and lost daily production',
              'Southwestern Petroleum Short Course, 1994', clamp((tg - b.at(.35)) / .6), size=30)

def s_quiet(c, k, tg, b):
    A.night_sky(c, tg); E.cam(c, 1); V.ground(c, 1130, '#2a2233')
    A.wellhead(c, 380, 1130, 1.0, tg, open_=0)
    glow(c, 380, 1100, 120, rgb('#7cff6b'), .25 + .2 * math.sin(tg * 4))
    P(c, 700, 1300, 1.1, **CAST['eng'], armL=1.0, blink=bk(tg), mood='happy', flip=True)
    c.new_path(); c.arc(380, 1060, 10, 0, TAU); c.set_source_rgb(.5, 1, .45); c.fill()

# ------------------------------------------------------------------ beats
OPS = dict(OP1=((300, 900, 1.25), (300, 900, 1.3)), OP2=((790, 900, 1.25), (790, 900, 1.3)))
def op(spk, cap, say=None, **kw):
    fx = kw.pop('fx', ())
    return B(spk, cap, s_ops, say, kw=kw, cam=OPS[spk], fx=fx)

BEATS = [
    B('N', 'This well makes 500 barrels a day. And the engineer just shut it.', s_hook,
      'This well makes five hundred barrels a day. And the engineer just shut it.', fx=[(.2, 'pop2', .8), (.65, 'ratchet', .8), (.76, 'thud', 1)], shake=(.76, 14)),
    B('N', 'Shut a good well?', card_scene, 'Shut a good well? On purpose.', kw={'lines': [('Shut a good well?', WHITE), ('On purpose.', rgb(R.PRES))]}, card=True),
    B('N', 'Myth: a shut well is a dead well.', s_myth, fx=[(.08, 'thud', 1)], shake=(.08, 16)),
    B('N', 'Record: down the hole, a gauge is still awake, writing down the pressure.', s_gauge, kw={'key': 'gauge'},
      tr='push', trk=dict(dir='up'), fx=[(.05, 'thud', .8), (.35, 'pop2', .6), (.55, 'pop2', .5)], cam=((540, 900, 1.0), (540, 980, 1.06))),
    B('N', 'While oil flows, the pressure near the well drops. Like a funnel in the rock.', s_funnel, kw={'key': 'funnel'},
      fx=[(.55, 'down', .6)], cam=((540, 940, 1.0), (540, 980, 1.08)), focus=(540, 1000)),
    B('OIL', 'Hey! Who closed the door?', s_tunnel, kw={'shut': 1}, tr='portal_in', trk=dict(rect=(470, 1035, 140, 135), dur=.8),
      fx=[(.05, 'thunk', 1), (1, 'rimshot', .5)], cam=((540, 960, 1), (540, 960, 1))),
    B('N', 'Now nothing leaves. Oil from far away keeps pushing in, and the funnel fills back up.', s_fill, tr='portal_out',
      trk=dict(rect=(470, 1035, 140, 135), dur=.8), fx=[(.3, 'riser', .5)], cam=((540, 940, 1.0), (540, 960, 1.04)), focus=(540, 1000)),
    B('N', 'That climb is called a pressure buildup. The gauge draws it like a heartbeat.', s_chart, kw={'key': 'buildup'}, fx=[(.3, 'ding', .5)]),
    B('N', 'You already know this. Switch off the borehole pump in your compound, and the water level rises back.', s_borehole,
      tr='whip', trk=dict(dir='left'), fx=[(.32, 'key', .8), (.5, 'ding', .5)], focus=(420, 900)),
    B('N', 'And that is where this idea started. Water wells. 1935. A hydrologist named Charles Theis.', s_history,
      'And that is where this idea started. Water wells. Nineteen thirty-five. A hydrologist named Charles Theis.', tr='flip',
      fx=[(.35, 'paper', .8)], focus=(540, 1000)),
    B('N', 'Oil engineers borrowed it. Miller, Dyes and Hutchinson in 1950. Horner in 1951.', s_oilmen,
      'Oil engineers borrowed it. Miller, Dyes and Hutchinson, in nineteen fifty. Horner, in nineteen fifty-one.', tr='push', trk=dict(dir='left'),
      fx=[(.2, 'paper', .7), (.72, 'pop2', .8)]),
    B('N', 'How fast the pressure climbs tells you how easily oil moves through the rock.', s_tworocks, tr='push', trk=dict(dir='down'),
      fx=[(.2, 'riser', .5)]),
    B('N', 'And the gap right at the well tells you if the doorway is blocked. Engineers call it skin.', s_skin, kw={'key': 'skin', 'dmg': 1.0, 'lw': .8},
      tr='push', trk=dict(dir='up'), fx=[(.85, 'thud', .8)], cam=((540, 960, 1.0), (600, 980, 1.06)), focus=(600, 900)),
    B('N', 'Mud and fine bits from drilling clog the rock around the hole.', s_skin, kw={'dmg': 1.0, 'rec': True, 'lw': -5},
      fx=[(.4, 'paper', .7)]),
    B('N', 'Like drinking zobo through a straw someone pinched at the bottom.', s_straw, tr='whip', trk=dict(dir='right'),
      fx=[(.48, 'boing', .6)], cam=((540, 960, 1.0), (500, 900, 1.08))),
    op('OP1', 'Oga, we closed a flowing well?', fx=[(0, 'swoosh', .5)]),
    op('OP2', 'For a day. To listen to it.', m2='happy'),
    op('OP1', 'And what did it say?', m1='worried'),
    op('OP2', 'My door is blocked. Please wash me.', m2='happy', fx=[(1, 'rimshot', .9)]),
    B('N', 'Here is the money part. Wash the skin with acid, and the same well can flow much more. In my worked example, almost twice.',
      s_acid, kw={'key': 'acid'}, tr='push', trk=dict(dir='up'), fx=[(.4, 'riser', .6), (.76, 'register', .9)], focus=(540, 860)),
    B('OIL', 'Finally! Room to breathe!', s_tunnel, kw={'shut': 0}, tr='iris', fx=[(.1, 'boing', .7)], cam=((540, 960, 1), (540, 960, 1))),
    B('N', 'To be fair, every hour shut in is oil not sold. So the tests are kept short.', s_cost, tr='push', trk=dict(dir='left'),
      fx=[(.3, 'register', .6), (.5, 'paper', .7)]),
    B('N', 'Would you shut a good well for a day, just to read it? A, yes. B, keep it flowing. C, only when it is already down.',
      comment_war_scene, kw={'q': ['Shut a good well', 'for a day to read it?'], 'opts': [('A', 'Yes, test it', '#80ffdb'),
                                                                                         ('B', 'Keep it flowing', '#ffb3c1'),
                                                                                         ('C', 'Only when down', '#a8c4e6')]},
      tr='tear', fx=[(.3, 'pop2', 1), (.5, 'pop2', 1), (.7, 'pop2', 1)]),
    B('N', 'One day of silence, to hear what the rock has been saying for years.', s_quiet, tr='iris', fx=[(.5, 'bell', .4)],
      cam=((540, 960, 1.0), (560, 980, 1.08))),
    B('N', 'Next: the straight line that reads a well.', end_card_scene,
      kw={'lines': [('NEXT ON THE FEED', (.7, .75, .8), 54), ('The straight line', WHITE, 92), ('that reads a well.', rgb(R.PRES), 92)],
          'src': 'Theis 1935 | MDH 1950 | Horner 1951 | SLB 2024 | SWPSC 1994 | example numbers are mine'}, hold=1.2),
]

def cover(c):
    c.identity_matrix(); E.CAM[:] = [540, 960, 1.0, 0, 0]
    V.sky(c, '#3a0ca3', '#c0507a', '#ffb36b', 1.0); E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * TAU
        poly(c, [(300, 1250), (300 + math.cos(a) * 1600, 1250 + math.sin(a) * 1600), (300 + math.cos(a + .12) * 1600, 1250 + math.sin(a + .12) * 1600)]); fill(c, (1, 1, 1), .12)
    R.surface(c, 1420, 1.0); R.strata(c, 1458, 2100, 1.0, pay=(1640, 1760), seed=2)
    R.funnel(c, 300, 1644, 1756, 480, 0.0)
    R.wellbore(c, 300, 1458, 1820, 1.0, pay=(1640, 1760), w=50)
    A.wellhead(c, 300, 1420, 1.05, 1.0, open_=0, locked=True)
    person(c, 800, 2080, 3.0, **CAST['eng'], mood='shocked')
    T(c, '500 b/d', 540, 480, 170, rgb('#fff275'), outline=(INK, 22), kind=None)
    T(c, 'SHUT IT?', 540, 680, 170, WHITE, outline=(INK, 22), kind=None)
    V.bloom(c.get_target(), .3)

EP = Episode(NAME, 'Why Engineers Shut a Good Oil Well on Purpose', BEATS, VOICES, rate='+5%', mood='mystery', seed=1335, bpm=88, thumb=cover)
EP.post = lambda s: V.bloom(s, .3); EP.vig, EP.acted, EP.lead = .28, True, .08
if __name__ == '__main__': L.main(EP, __file__)
