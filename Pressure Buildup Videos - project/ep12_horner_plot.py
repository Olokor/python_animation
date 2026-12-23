"""
EP12 - The Horner plot: one straight line, three answers (9:16, technical, about 2 min 20 s)
FINGERPRINT 13393814b: entry = a number on a plot; lens = the detective (three clues from one line);
comparisons = a dirty door and a clean house (skit), a toll gate that takes half your fuel; ending = callback image.

Worked example (rich.RES, my own numbers, not a real well): q = 500 STB/d, B = 1.2 RB/STB, mu = 1.0 cp, h = 30 ft,
k = 32.5 md, phi = 0.18, ct = 15e-6 1/psi, rw = 0.35 ft, pi = 3,500 psi, tp = 480 h, skin = +8.
Checked by code: m = 100 psi/cycle, p1hr = 3,232 psi, pwf(dt=0) = 2,059 psi, s = +8.0, dp_skin = 0.87 m s = 696 psi,
flow efficiency = (3500 - 2059 - 696) / (3500 - 2059) = 0.52, so about 500 / 0.52 = about 970 b/d with the damage gone (ideal case).

Formulas (field units): m = 162.6 q B mu / (k h);  pws = pi - m log((tp + dt) / dt);
s = 1.151 [ (p1hr - pwf) / m - log( k / (phi mu ct rw^2) ) + 3.23 ];  dp_skin = 0.87 m s.
Sources: G. B. Thomas, AIME 1953 (reviews Horner's method); Ramey and Cobb, JPT 1971; PSU PNG 301 and well-test course notes
(slope, permeability and skin equations); Gringarten, SPE 102079, 2008 (pressure derivative introduced in 1983).

Run:  python ep12_horner_plot.py check   then   python ep12_horner_plot.py all
"""
from newsets import *
from lib import B, Episode, card_scene, comment_war_scene, end_card_scene, person
import rich as R

NAME = 'ep12_horner_plot'
VOICES = {'N': 'en-US-AndrewMultilingualNeural', 'E1': 'en-US-EmmaMultilingualNeural', 'E2': 'en-US-BrianMultilingualNeural'}
CAST = dict(e1=dict(skin='#8d5a3b', shirt='#2a9d8f', pants='#22304a', hair='#120c08', style='bun', glasses=True),
            e2=dict(skin='#5e3a26', jacket='#264653', shirt='#e9ecef', tie='#e76f51', hair='#120c08', style='short'),
            dr=dict(skin='#7a4b33', shirt='#f77f00', pants='#264653', hair='#120c08', style='short', hat='hardhat'))
LIME, PINK, SKY = '#80ffdb', '#ff8fa3', '#8ecae6'
G = lambda n: ('g', n)
SUB = lambda *t: ('sub', list(t))
FR = lambda a_, b_: ('frac', a_, b_)
HORNER = [FR(['t', SUB('p'), ' + ', G('D'), 't'], [G('D'), 't'])]
PX, PY, PW, PH = 170, 470, 780, 520          # where the big plot sits

# ------------------------------------------------------------------ sets
def lab_bg(c, tg):
    """dark engineering room: blue gradient, faint grid, soft glow"""
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#10182b', 200, 1500, .15, outline=False)
    E.cam(c, .7)
    for x in range(-600, W + 700, 90): line(c, x, -600, x, H + 600, 2, (1, 1, 1), .05)
    for y in range(-600, H + 700, 90): line(c, -600, y, W + 600, y, 2, (1, 1, 1), .05)
    glow(c, 540, 760, 620, rgb('#4361ee'), .16); E.cam(c, 1)

def at(b, w, d=.6): return clamp((E.TNOW - b.at(w)) / d)

def plot(c, tg, b, **kw):
    return R.plot_horner(c, PX, PY, PW, PH, tg, **kw)

# ------------------------------------------------------------------ scenes
def s_hook(c, k, tg, b):
    lab_bg(c, tg)
    plot(c, tg, b, pts=1, fit=at(b, .05, 1.0), extrap=at(b, .7, .5), mark=[('pstar', at(b, .75))])
    tag(c, 290, 380, 'k = 32.5 md', pop(tg - b.at(.32)), size=56, col=LIME)
    tag(c, 690, 380, 'skin = +8', pop(tg - b.at(.5)), size=56, col=PINK)
    tag(c, 540, 1140, 'p* = 3,500 psi', pop(tg - b.at(.78)), size=56, col=R.PRES)
    R.note(c, ['Example well, not real data'])

def s_test(c, k, tg, b):
    lab_bg(c, tg)
    R.rate_chart(c, PX, 430, PW, 260, clamp((tg - b.start) / max(.6, b.vend - b.start) * 1.15) if b.kw.get('rate') else 1.0, shut_at=.55)
    if b.kw.get('gauge'):
        R.gauge_chart(c, PX, 860, PW, 300, clamp((tg - b.start) / max(.6, b.vend - b.start) * 1.1), shut_at=.55)
    R.note(c, ['Example well, not real data'])

def s_horner(c, k, tg, b):
    lab_bg(c, tg)
    if b.kw.get('rec'):
        R.receipt(c, 90, 380, 900, 'reviews the theory and method of D. R. Horner', 'G. B. Thomas, AIME, 1953', at(b, .3))
    R.eq(c, ['Horner time  =  '] + HORNER, 540, 820 if b.kw.get('rec') else 640, 76, u=at(b, .55 if b.kw.get('rec') else .0, .5))
    if b.kw.get('odo'):
        f = smooth(clamp((tg - b.at(.35)) / max(.6, b.vend - b.at(.35))))
        dt = 10 ** lerp(-2, 3, f); ratio = (480 + dt) / dt
        M.odometer(c, 540, 930, ratio, 5, 80, '', decimals=0 if ratio > 100 else 1, bg='#101317'); L.plate(c, 540, 930, 600, 140)
        R.sans(c, 'shut in for %s h' % ('%.2f' % dt if dt < 1 else '%.0f' % dt), 540, 1080, 40, rgb(R.PRES_HI), align='c', outline=(INK, 8))

def s_theory(c, k, tg, b):
    lab_bg(c, tg)
    plot(c, tg, b, pts=0, fit=at(b, .6, 1.0), a=.55)
    R.eq(c, ['p', SUB('ws'), ' = ', 'p', SUB('i'), ' - ', ('box', ['m']), ' log '] + HORNER, 540, 400, 58, u=at(b, .05, .5))
    R.eq(c, [('col', LIME, ['m']), ' = ', FR(['162.6 q B ', G('mu')], ['k h'])], 540, 1170, 58, u=at(b, .5, .5))

def s_plot(c, k, tg, b):
    lab_bg(c, tg); kw = b.kw
    plot(c, tg, b, pts=kw.get('pts', 1.0) if not kw.get('grow') else at(b, .0, max(.6, b.vend - b.start)),
         fit=kw.get('fit', 0.0) if kw.get('fit_w') is None else at(b, kw['fit_w'], 1.0),
         extrap=kw.get('extrap', 0.0) if kw.get('ex_w') is None else at(b, kw['ex_w'], .8),
         slope=at(b, kw['sl_w'], 1.0) if kw.get('sl_w') is not None else kw.get('slope', 0.0),
         afterflow=at(b, kw['af_w'], .5) if kw.get('af_w') is not None else 0.0,
         mark=[(m_, at(b, w_)) for m_, w_ in kw.get('marks', [])])
    if kw.get('af_w') is not None:                                     # small cut-away: liquid still rising after the valve closed
        u = at(b, kw['af_w'] + .1, 2.0)
        c.save(); c.translate(930, 1250); c.scale(.3, .3)
        c.new_path(); c.rectangle(-170, -560, 340, 620); c.clip()
        c.rectangle(-170, -560, 340, 620); V.gfill(c, '#6f6a64', -560, 60, .15, outline=False)
        R.wellbore(c, 0, -560, 40, tg, pay=(-120, 10), gauge=True, packer=False, fluid=lerp(-80, -470, u), w=70)
        c.restore(); R.label(c, 700, 1180, 905, 1150, 'AFTERFLOW', at(b, kw['af_w'] + .2), size=34)
    if kw.get('tag'): tag(c, *kw['tag'][1:3], kw['tag'][0], pop(tg - b.at(kw['tag'][3])), size=54, col=kw['tag'][4])
    R.note(c, ['Example well, not real data'] + (['Early points tinted blue'] if kw.get('af_w') is not None else []))

def s_k(c, k, tg, b):
    lab_bg(c, tg)
    R.eq(c, ['k', ' = ', FR(['162.6 q B ', G('mu')], [('col', LIME, ['m']), ' h'])], 540, 520, 80, u=at(b, .2))
    R.eq(c, ['k', ' = ', FR(['162.6 x 500 x 1.2 x 1.0'], [('col', LIME, ['100']), ' x 30'])], 540, 820, 56, u=at(b, .45))
    R.num(c, '32.5 md', 540, 1100, 130, LIME, at(b, .78, .5))
    R.note(c, ['Field units: b/d, cp, ft, md, psi'])

def s_skin_eq(c, k, tg, b):
    lab_bg(c, tg)
    R.eq(c, ['s', ' = ', '1.151', ' [ ', FR(['p', SUB('1hr'), ' - ', 'p', SUB('wf')], [('col', LIME, ['m'])]), ' - ', 'log ',
             FR(['k'], [G('phi'), G('mu'), 'c', SUB('t'), 'r', SUB('w'), ('sup', ['2'])]), ' + 3.23 ]'], 540, 480, 48, u=at(b, .0, .5))
    R.eq(c, ['s', ' = ', '1.151', ' [ ', FR(['3,232 - 2,059'], [('col', LIME, ['100'])]), ' - 7.99 + 3.23 ]'], 540, 790, 48, u=at(b, .25, .5))
    R.num(c, 's = +8', 540, 1080, 130, PINK, at(b, .5, .5))
    stamp(c, 540, 1230, 'DAMAGED', (tg - b.at(.8)) / .25, size=84, col='#e63946')

def s_ring(c, k, tg, b):
    """near-well cut-away: the pressure profile with its steep skin step"""
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#10182b', 200, 1500, .15, outline=False)
    R.strata(c, 1000, 2400, tg, pay=(1060, 1220), seed=7)
    R.funnel(c, 540, 1064, 1216, 480, 0.0)
    R.wellbore(c, 540, 1000, 1280, tg, pay=(1060, 1220), flow=1, packer=False, gauge=False)
    c.new_path(); c.rectangle(-700, 300, W + 1400, 700); c.set_source_rgba(0, 0, 0, .25); c.fill()
    R.pcurve(c, 540, 950, .34, 480, 0.0)
    pw, p6 = float(R.p_at(R.RES['rw'], 480)), float(R.p_at(R.RES['rw'] * 6, 480, skin=False))
    y_w, y_6 = 950 - (pw - R.pwf_shut() + 60) * .34, 950 - (p6 - R.pwf_shut() + 60) * .34
    u = at(b, .3, .6)
    if u > 0:
        line(c, 470, y_6, 470, lerp(y_6, y_w, ease(u)), 8, INK); line(c, 470, y_6, 470, lerp(y_6, y_w, ease(u)), 4, rgb(PINK))
        R.label(c, 230, y_w + 40, 470, (y_6 + y_w) / 2, 'SKIN: ~700 psi', u, size=40, col=rgb(PINK))
    R.eq(c, [G('D'), 'p', SUB('skin'), ' = 0.87 x ', ('col', LIME, ['m']), ' x s'], 540, 420, 56, u=at(b, .15))
    R.note(c, ['Pressure shown in amber', 'Distance from the well not to scale'])

def s_desk(c, k, tg, b):
    A.office(c, tg, night=True); E.cam(c, 1)
    rr(c, 300, 420, 480, 330, 18); V.gfill(c, '#2b2d42', 420, 750, .2)
    c.save(); c.translate(320, 440); c.scale(.55, .55); R.plot_horner(c, 50, 30, 680, 360, tg, pts=1, fit=1, extrap=1, a=1); c.restore()
    rr(c, 520, 750, 40, 90, 6); V.hfill(c, '#5c6770', 520, 560)
    P(c, 250, 1230, 1.1, **CAST['e1'], mouth=b.talk(tg, 'E1'), blink=bk(tg, .6), mood=b.kw.get('m1', 'neutral'), armR=1.0 if b.spk == 'E1' else -.2)
    P(c, 830, 1230, 1.1, **CAST['e2'], flip=True, mouth=b.talk(tg, 'E2'), blink=bk(tg, 1.9), mood=b.kw.get('m2', 'neutral'), armR=1.0 if b.spk == 'E2' else -.2)

def s_fe(c, k, tg, b):
    lab_bg(c, tg)
    R.eq(c, ['FE', ' = ', FR(['p*', ' - ', 'p', SUB('wf'), ' - ', G('D'), 'p', SUB('skin')], ['p*', ' - ', 'p', SUB('wf')])], 540, 470, 58, u=at(b, .0))
    x0, w_ = 150, 780; y = 760; u = at(b, .2, .8)
    rr(c, x0, y, w_ * u, 110, 14); V.gfill(c, R.PRES, y, y + 110, .25)
    R.sans(c, 'drawdown 1,441 psi', x0, y - 24, 38, (1, 1, 1), outline=(INK, 8))
    v = at(b, .4, .8); lost = w_ * 696 / 1441
    if v > 0:
        rr(c, x0 + w_ - lost * v, y, lost * v, 110, 14); V.gfill(c, '#e63946', y, y + 110, .25)
        R.sans(c, 'lost at the door: ~700', x0 + w_, y + 170, 38, rgb(PINK), align='r', outline=(INK, 8))
    R.num(c, 'FE = 52%', 540, 1160, 120, LIME, at(b, .75, .5))

def s_toll(c, k, tg, b):
    A.day_sky(c, tg, '#f4a261', '#ffd6a5', '#fff1e6'); E.cam(c, 1)
    c.rectangle(-700, 1000, W + 1400, 900); V.gfill(c, '#3d405b', 1000, 1400, .1, outline=False)
    for x in range(-300, 1400, 200): rr(c, x, 1150, 110, 14, 4); fill(c, (1, 1, 1), .8)
    rr(c, 640, 700, 220, 300, 12); V.gfill(c, '#e9ecef', 700, 1000, .2); rr(c, 610, 660, 280, 60, 10); V.gfill(c, '#e63946', 660, 720, .2)
    T(c, 'TOLL', 750, 702, 54, WHITE, kind='label')
    up = at(b, .55, .5); c.save(); c.translate(640, 880); c.rotate(1.3 * up); rr(c, -520, -14, 520, 28, 12); V.gfill(c, '#ffd166', -14, 14, .2); c.restore()
    car_x = lerp(-200, 300, smooth(at(b, .0, 1.2)))
    c.save(); c.translate(car_x, 1000)
    rr(c, -170, -110, 340, 90, 26); V.gfill(c, '#2a9d8f', -110, -20, .25); rr(c, -100, -170, 190, 70, 22); V.gfill(c, '#8ecae6', -170, -100, .2)
    for wx in (-100, 100): c.new_path(); c.arc(wx, -18, 34, 0, TAU); fs(c, rgb('#22223b'), 6)
    c.restore()
    fuel = 1 - .5 * smooth(at(b, .45, .8))
    V.gauge(c, 300, 560, 120, fuel, 'FUEL', col='#80ffdb')

def s_gain(c, k, tg, b):
    A.sunset_sky(c, tg); E.cam(c, 1); V.ground(c, 1120, '#5a4632')
    u = smooth(at(b, .15, 1.6))
    A.wellhead(c, 330, 1060, .9, tg, open_=.5 + .5 * u)
    M.odometer(c, 700, 560, lerp(500, 970, u), 3, 96, '', bg='#101317'); L.plate(c, 700, 560, 420, 170)
    R.sans(c, 'barrels a day', 700, 700, 44, (1, 1, 1), align='c', outline=(INK, 9))
    for i in range(int(8 * u)): A.barrel(c, 560 + (i % 4) * 110, 1180 - (i // 4) * 120, .55, col='#2a9d8f')
    R.note(c, ['My worked example, ideal case', 'Same drawdown, damage fully removed'])

def s_deriv(c, k, tg, b):
    lab_bg(c, tg)
    R.plot_deriv(c, PX, PY + 60, PW, PH - 60, tg, pts=at(b, .0, 1.2), deriv=at(b, .2, 1.2), flat=at(b, .65, .8))
    R.receipt(c, 90, 330, 900, 'With the introduction of pressure-derivative analysis in 1983', 'Gringarten, SPE 102079, 2008', at(b, .1), size=32)
    R.label(c, 860, 1240, 820, 900, 'RADIAL FLOW', at(b, .7), size=38, col=rgb(LIME))
    R.note(c, ['Example well, not real data', 'Derivative shown in amber'])

def s_fair(c, k, tg, b):
    lab_bg(c, tg)
    plot(c, tg, b, pts=1, fit=1, a=.6)
    for i, (s_, x, y, w_) in enumerate((('STEADY RATE?', 330, 420, .25), ('ONE FLUID?', 760, 560, .45), ('SIMPLE RESERVOIR?', 540, 1150, .62))):
        tag(c, x, y, s_, pop(tg - b.at(w_)), size=48, col='#e9ecef', rot=(-.06, .05, -.03)[i])

def s_callback(c, k, tg, b):
    lab_bg(c, tg)
    plot(c, tg, b, pts=1, fit=1, extrap=1, mark=[('pstar', 1.0)])
    glow(c, 540, 700, 400, rgb(R.PRES), .12 + .06 * math.sin(tg * 2))
    R.wellbore(c, 950, 1130, 1300, tg, pay=(1220, 1290), flow=.5, w=36, packer=False)

# ------------------------------------------------------------------ beats
DESK = dict(E1=((440, 900, 1.06), (440, 900, 1.1)), E2=((640, 900, 1.06), (640, 900, 1.1)))
def eng(spk, cap, say=None, **kw):
    fx = kw.pop('fx', ())
    return B(spk, cap, s_desk, say, kw=kw, cam=DESK[spk], fx=fx)
STILL = ((540, 960, 1.0), (540, 960, 1.03))

BEATS = [
    B('N', 'One straight line tells you how good the rock is, how damaged the well is, and the reservoir pressure.', s_hook,
      fx=[(.05, 'swoosh', .6), (.32, 'pop2', .8), (.5, 'pop2', .8), (.78, 'pop2', .8)], cam=STILL),
    B('N', 'One line.', card_scene, 'One line. Three answers.', kw={'lines': [('One line.', WHITE), ('Three answers.', rgb(R.PRES))]}, card=True),
    B('N', 'Our test: a well flows 500 barrels a day for 480 hours. Then we shut it in, and a gauge records the pressure climbing.', s_test,
      'Our test. A well flows five hundred barrels a day, for four hundred and eighty hours. Then we shut it in, and a gauge records the pressure climbing.',
      kw={'rate': True, 'gauge': True, 'key': 'shut'}, tr='push', trk=dict(dir='up'), fx=[(.45, 'thunk', .8)], cam=STILL),
    B('N', 'In 1951, D. R. Horner plotted that pressure against one strange number.', s_horner,
      'In nineteen fifty-one, D. R. Horner plotted that pressure against one strange number.', kw={'rec': True}, tr='push', trk=dict(dir='left'),
      fx=[(.3, 'paper', .7), (.6, 'pop2', .6)], cam=STILL),
    B('N', 'Flowing time plus shut-in time, over shut-in time. It starts huge, and falls toward 1.', s_horner,
      'Flowing time plus shut-in time, over shut-in time. It starts huge, and falls toward one.', kw={'odo': True, 'key': 'huge'},
      fx=[(.4, 'ratchet', .6)], cam=STILL),
    B('N', 'Theory says the middle of the test is a straight line, with a slope called m.', s_theory, tr='flip', fx=[(.6, 'swoosh', .5)], cam=STILL),
    B('N', 'The early points bend. That is afterflow: the well still filling after the valve closes. Skip them.', s_plot,
      kw={'grow': True, 'af_w': .3, 'key': 'afterflow'}, fx=[(.35, 'pop2', .5)], cam=STILL),
    B('N', 'Fit the straight part. Over one log cycle, the pressure moves 100 psi. That is m.', s_plot,
      'Fit the straight part. Over one log cycle, the pressure moves a hundred P S I. That is m.', kw={'fit_w': .05, 'sl_w': .4, 'key': 'cycle'},
      fx=[(.05, 'swoosh', .5), (.7, 'ding', .6)], cam=STILL),
    B('N', 'Clue one: permeability. k = 162.6 q B mu, over m h. Our rock: 32.5 millidarcies.', s_k,
      'Clue one: permeability. k equals one sixty-two point six, times q B mu, over m h. Our rock: thirty-two point five millidarcies.',
      kw={'key': 'permeability'}, tr='push', trk=dict(dir='left'), fx=[(.78, 'register', .8)], cam=STILL),
    B('N', 'Clue two: slide the line to a ratio of 1. That means infinite shut-in. p star: about 3,500 psi.', s_plot,
      'Clue two: slide the line to a ratio of one. That means infinite shut-in. P star: about three thousand five hundred P S I.',
      kw={'fit': 1, 'ex_w': .2, 'marks': [('pstar', .7)], 'key': 'infinite'}, tr='push', trk=dict(dir='right'), fx=[(.7, 'ding', .8)], cam=STILL),
    B('N', 'Clue three: the damage. Read the line at one hour: 3,232. Flowing pressure at shut-in: 2,059.', s_plot,
      'Clue three: the damage. Read the line at one hour: three thousand, two hundred and thirty-two. Flowing pressure at shut-in: two thousand and fifty-nine.',
      kw={'fit': 1, 'marks': [('p1hr', .3), ('pwf', .72)], 'key': 'damage'}, fx=[(.3, 'pop2', .7), (.72, 'pop2', .7)], cam=STILL),
    B('N', 'Into the skin equation, and s comes out at plus 8. This well is damaged.', s_skin_eq,
      'Into the skin equation, and s comes out at plus eight. This well is damaged.', tr='push', trk=dict(dir='up'),
      fx=[(.5, 'register', .8), (.8, 'thud', 1)], shake=(.8, 12), cam=STILL),
    B('N', 'Skin steals pressure. 0.87 times m times s: about 700 psi, lost in a thin ring around the hole.', s_ring,
      'Skin steals pressure. Zero point eight seven, times m, times s: about seven hundred P S I, lost in a thin ring around the hole.',
      kw={'key': 'steals'}, tr='push', trk=dict(dir='down'), fx=[(.3, 'down', .7)], cam=((540, 960, 1.0), (540, 980, 1.05)), focus=(540, 900)),
    eng('E1', 'So the rock is bad?', fx=[(0, 'swoosh', .5)], m1='worried'),
    eng('E2', 'No. The rock is fine. The door is dirty.', m2='happy'),
    eng('E1', 'So we wash the door...'),
    eng('E2', 'Not the whole house.', m2='happy', fx=[(1, 'rimshot', .9)]),
    B('N', 'Out of a 1,441 psi drawdown, about 700 is lost at that door. Flow efficiency: 52 percent.', s_fe,
      'Out of a fourteen hundred and forty-one P S I drawdown, about seven hundred is lost at that door. Flow efficiency: fifty-two percent.',
      tr='push', trk=dict(dir='up'), fx=[(.4, 'buzz', .6), (.75, 'ding', .7)], cam=STILL),
    B('N', 'Like a toll gate that takes half your fuel before you even leave the estate.', s_toll, tr='whip', trk=dict(dir='left'),
      fx=[(.45, 'register', .6), (.6, 'ratchet', .6)], cam=STILL),
    B('N', 'Clean it, and the same drawdown could give about 970 barrels a day instead of 500. My own example numbers, ideal case.', s_gain,
      'Clean it, and the same drawdown could give about nine hundred and seventy barrels a day, instead of five hundred. My own example numbers, ideal case.',
      tr='push', trk=dict(dir='up'), fx=[(.3, 'riser', .6), (.6, 'cash', .7)], focus=(600, 760)),
    B('N', 'Since 1983, engineers check the pressure derivative first. Where it runs flat, the straight line is real.', s_deriv,
      'Since nineteen eighty-three, engineers check the pressure derivative first. Where it runs flat, the straight line is real.',
      kw={'key': 'flat'}, tr='flip', fx=[(.15, 'paper', .6), (.7, 'ding', .6)], cam=STILL),
    B('N', 'To be fair, Horner assumes a steady rate, one fluid and a simple reservoir. Real wells bend those rules.', s_fair,
      tr='push', trk=dict(dir='left'), fx=[(.25, 'pop2', .7), (.45, 'pop2', .7), (.62, 'pop2', .7)], cam=STILL),
    B('N', 'Skin is plus 8. What would you do? An acid job, new perforations, or test again, longer?', comment_war_scene,
      'Skin is plus eight. What would you do? An acid job, new perforations, or test again, longer?',
      kw={'q': ['Skin = +8.', 'What would you do?'], 'opts': [('A', 'Acid job', LIME), ('B', 'New perforations', PINK), ('C', 'Test again, longer', SKY)]},
      tr='tear', fx=[(.3, 'pop2', 1), (.5, 'pop2', 1), (.7, 'pop2', 1)]),
    B('N', 'One straight line. And a well giving only half of what it could.', s_callback, tr='iris', fx=[(.4, 'bell', .4)], cam=((540, 900, 1.0), (540, 900, 1.06))),
    B('N', 'Next: why the early points bend.', end_card_scene,
      kw={'lines': [('NEXT ON THE FEED', (.7, .75, .8), 54), ('Why the early', WHITE, 92), ('points bend.', rgb(R.PRES), 92)],
          'src': 'Horner 1951 | Thomas 1953 | Ramey and Cobb 1971 | Gringarten 2008 | example numbers are mine'}, hold=1.2),
]

def cover(c):
    c.identity_matrix(); E.CAM[:] = [540, 960, 1.0, 0, 0]
    V.sky(c, '#0b1d51', '#3a0ca3', '#f72585', 1.0); E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * TAU
        poly(c, [(320, 1250), (320 + math.cos(a) * 1600, 1250 + math.sin(a) * 1600), (320 + math.cos(a + .12) * 1600, 1250 + math.sin(a + .12) * 1600)]); fill(c, (1, 1, 1), .10)
    c.save(); c.translate(40, 900); c.scale(.75, .75)
    R.plot_horner(c, 60, 40, 720, 560, 1.0, pts=1, fit=1, extrap=1, mark=[('pstar', 1.0)]); c.restore()
    person(c, 820, 2080, 3.0, **CAST['e1'], mood='shocked')
    T(c, 'ONE LINE', 540, 470, 180, rgb('#fff275'), outline=(INK, 22), kind=None)
    T(c, '3 ANSWERS', 540, 680, 150, WHITE, outline=(INK, 22), kind=None)
    V.bloom(c.get_target(), .3)

EP = Episode(NAME, 'The Horner Plot - One Straight Line Reads an Oil Well', BEATS, VOICES, rate='+5%', mood='mystery', seed=1951, bpm=92, thumb=cover)
EP.post = lambda s: V.bloom(s, .3); EP.vig, EP.acted, EP.lead = .28, True, .08
if __name__ == '__main__': L.main(EP, __file__)
