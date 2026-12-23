"""
EP03 - AI runs on gas (LinkedIn news, 9:16, vivid style)
FINGERPRINT 677294953: entry = a number (2.5 GW) | lens = the insider (who actually gets the gas to the
servers) | 3-act investigation | comparisons = kitchen, school, video games | skit = tired night-shift
staff | ending = the number nobody puts on a thumbnail (2 GW running of ~90 GW planned)

Figures as of 9 Dec 2026: Williams (Project Argo, via NGI / Big Energy), RBN Energy, PwC, GE Vernova Q3
2026 8-K, LSEG via Reuters (Energy News Beat), EIA STEO Nov 2026, Siemens Energy FY2026, Cleanview via
DE Audits, AGA.

Run:  python ep03_ai_gas.py all        voice samples:  python ep03_ai_gas.py voices
"""
import math, sys
import lib as L
from lib import *
import vivid as V

NAME = 'ep03_ai_gas'
VOICES = {'N': 'en-US-AndrewMultilingualNeural',    # narrator: warm documentary voice
          'T1': 'en-US-BrianMultilingualNeural',    # night-shift tech 1
          'T2': 'en-US-AvaMultilingualNeural'}      # night-shift tech 2
SAMPLE_VOICES = ['en-US-AndrewMultilingualNeural', 'en-GB-RyanNeural', 'en-US-BrianMultilingualNeural',
                 'en-US-ChristopherNeural', 'en-GB-ThomasNeural']

CAST = {
    't1': dict(skin='#8d5a3b', shirt='#3a86ff', pants='#1b263b', hair='#120c08', style='short', glasses=True),
    't2': dict(skin='#f1c27d', shirt='#ff006e', pants='#1b263b', hair='#6d3b1f', style='bun'),
    'trader': dict(skin='#7a4b33', jacket='#14213d', shirt='#e5e5e5', tie='#fca311', hair='#120c08', style='short'),
}
CYAN, AMBER, PINK, LIME = '#4cc9f0', '#ffb703', '#ff4d6d', '#80ffdb'

def act(c, b, k, s):
    """act banner (neon, top of safe area)"""
    a = lab_alpha(k, b.dur, hold=2.6)
    if a <= 0: return
    c.save(); c.identity_matrix()
    V.glass_panel(c, 190, 315, 700, 110, 0.6 * a)
    V.neon_text(c, s, 540, 392, 76, AMBER, a=a, kind='label')
    c.restore()

# =====================================================================================
#  Scenes
# =====================================================================================
def s_campus(c, k, tg, b):
    V.sky(c, '#050a1f', '#1a1446', '#5a2a6e', 0.55)
    V.stars(c, tg, seed=4, y1=800)
    V.moon(c, 860, 470, 60)
    E.cam(c, 0.7); V.far_city(c, 1000, tg, seed=5, col='#1b1b3a')
    V.ground(c, 1000, '#1f2235', haze='#7b2cbf')
    E.cam(c, 1.0)
    V.pipeline(c, [(-300, 1240), (180, 1240), (300, 1120), (560, 1120)], tg, flow=AMBER)
    V.gas_plant(c, 300, 1110, 0.72, tg)
    V.datacenter(c, 760, 1110, 0.55, tg, w=760)
    V.pipeline(c, [(470, 1170), (560, 1170), (600, 1210), (W + 300, 1210)], tg, col='#6c7a89', r=12,
               flow=CYAN, speed=320)
    # giant neon number
    kk = back((k - 0.05) / 0.2)
    if kk > 0.02:
        c.save(); c.translate(540, 640); c.scale(kk, kk)
        V.glass_panel(c, -330, -120, 660, 210, 0.55)
        V.neon_text(c, b.kw.get('big', '2.5 GW'), 0, 40, 170, CYAN)
        c.restore()
    if b.kw.get('tag'): tag(c, 540, 860, b.kw['tag'], back((k - 0.35) / 0.15), size=66, col=AMBER)
    if b.kw.get('label'): top_label(c, b.kw['label'], lab_alpha(k, b.dur))

def s_bars(c, k, tg, b):
    V.sky(c, '#0b132b', '#1c2541', '#3a506b', 0.6)
    E.cam(c, 0.8)
    for i in range(12): line(c, -200, 400 + i * 80, W + 200, 400 + i * 80, 1.5, (0.5, 0.7, 1), 0.12)
    E.cam(c, 1.0)
    V.glass_panel(c, 110, 450, 860, 720, 0.45)
    V.neon_text(c, 'DATA CENTER GAS USE (US)', 540, 530, 58, LIME)
    V.bars(c, 260, 1010, [('2023', 1.5, '#4361ee', '1.5'), ('2026', 2.8, CYAN, '2.8')], smooth(k / 0.6), 3.0,
           h=380, bw=200, gap=160)
    T(c, 'billion cubic feet / day', 540, 1135, 46, (0.8, 0.9, 1))
    act(c, b, k, b.kw.get('act', ''))

def s_homes(c, k, tg, b):
    V.sky(c, '#0d1b2a', '#1b263b', '#415a77', 0.6); V.stars(c, tg, n=50, seed=9, y1=600)
    V.ground(c, 1000, '#1b2a1f')
    E.cam(c, 1.0)
    V.pipeline(c, [(-300, 560), (W + 300, 560)], tg, flow=AMBER, r=18)
    n_lit = int(40 * smooth(k / 0.7))
    i = 0
    for r_ in range(5):
        for q in range(8):
            x = 90 + q * 130 + (r_ % 2) * 60; y = 720 + r_ * 115
            V.house(c, x, y, 0.95, ['#e9c46a', '#f4a261', '#90be6d', '#43aa8b'][(q + r_) % 4], lit=1 if i < n_lit else 0.08)
            if i < n_lit: glow(c, x, y - 30, 60, rgb('#ffd166'), 0.18)
            i += 1
    V.glass_panel(c, 230, 380, 620, 130, 0.65)
    V.neon_text(c, b.kw.get('big', '1 Bcf/d = 5M homes'), 540, 468, 72, AMBER)

def s_kitchen(c, k, tg, b):
    V.sky(c, '#2b2d42', '#3d3f5a', '#4a4e69', 0.7)
    E.cam(c, 0.8)
    for i in range(6): V.box(c, -40 + i * 200, 380, 180, 220, '#5c6784', 8)
    E.cam(c, 1.0)
    V.box(c, 100, 980, 880, 360, '#adb5bd', 18)
    for q in range(4):
        x = 230 + q * 205
        c.save(); c.translate(x, 980); c.scale(1, 0.3); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore()
        V.gfill(c, '#343a40', 950, 1010, 0.2)
        for f in range(10):                                    # blue gas flames
            a = f / 10 * 2 * math.pi
            fx, fy = x + math.cos(a) * 62, 980 + math.sin(a) * 18
            hgt = 40 + 12 * math.sin(tg * 18 + f + q)
            poly(c, [(fx - 8, fy), (fx, fy - hgt), (fx + 8, fy)])
            c.set_source_rgba(0.3, 0.6, 1, 0.85); c.fill()
        glow(c, x, 960, 120, (0.3, 0.6, 1), 0.35)
    V.gpu(c, 540, 700, 0.9 * ease((k - 0.35) / 0.2) + 0.001, tg, heat=1.0)
    for q in range(4): V.box(c, 160 + q * 205, 1180, 120, 60, '#6c757d', 10)

def s_aisle(c, k, tg, b):
    c.identity_matrix(); E.cam(c, 0.9)
    V.server_aisle(c, tg)
    E.cam(c, 1.0)
    P(c, 330, 1300, 1.2, **CAST['t1'], mouth=b.talk(tg, 'T1'), blink=blinking(tg, 0.4),
      mood=b.kw.get('m1', 'worried'), armR=-1.0 if b.spk == 'T1' else -0.2)
    P(c, 760, 1300, 1.2, **CAST['t2'], flip=True, mouth=b.talk(tg, 'T2'), blink=blinking(tg, 2.2),
      mood=b.kw.get('m2', 'neutral'))
    for x in (330, 760):                                    # mugs of coffee: night shift
        V.box(c, x + 70, 1090, 46, 56, '#f8f9fa', 8); steam(c, tg, x + 93, 1088, 0.8)
    c.save(); c.translate(540, 470)
    V.glass_panel(c, -170, -60, 340, 110, 0.6, col='#3a0ca3')
    T(c, '03:00', 0, 25, 84, rgb(LIME)); c.restore()

def s_turbine(c, k, tg, b):
    V.sky(c, '#1b1b1e', '#2d2d34', '#3c3c46', 0.7)
    E.cam(c, 0.85)
    for i in range(6): line(c, -100 + i * 260, 300, 200 + i * 260, 1400, 30, (1, 0.8, 0.5), 0.04)
    E.cam(c, 1.0)
    V.ground(c, 1150, '#2b2d42')
    V.turbine(c, 540, 720, 260, tg, speed=4 + 4 * smooth(k))
    if b.kw.get('board'):
        c.save(); c.translate(540, 1110)
        V.glass_panel(c, -360, -70, 720, 130, 0.7)
        V.neon_text(c, b.kw['board'], 0, 28, 84, AMBER); c.restore()
    act(c, b, k, b.kw.get('act', ''))

def s_queue(c, k, tg, b):
    V.sky(c, '#e9f5ff', '#cfe6f7', '#b8d4ea', 0.7)
    E.cam(c, 0.85)
    for i in range(7): V.box(c, -60 + i * 180, 520, 150, 420, '#c3d0dc', 6)
    E.cam(c, 1.0)
    V.ground(c, 1100, '#8d99ae')
    V.box(c, -300, 1060, W + 600, 50, '#495057', 6)          # conveyor
    off = (tg * 60) % 230
    for i in range(7):
        x = -140 + i * 230 + off
        V.shadow(c, x, 1060, 90, 16)
        c.save(); c.translate(x, 990); c.scale(1, 1)
        rr(c, -95, -60, 190, 120, 40); V.hfill(c, '#adb5bd', -95, 95)
        c.arc(-95, 0, 58, 0, 2 * math.pi); V.gfill(c, '#6c757d', -58, 58, 0.2)
        c.restore()
    for q, (top, big) in enumerate((('2026', 'NOW'), ('2031', '+5 yrs'))):
        calendar(c, 270 + q * 540, 640, top, big, 1.25)
    arrow(c, 420, 640, 640, 640, AMBER, 16)
    tag(c, 540, 860, '122 GW booked', back((k - 0.15) / 0.15), size=62, col=AMBER)

def s_canteen(c, k, tg, b):
    V.sky(c, '#fff3d6', '#ffe5b4', '#ffd29d', 0.7)
    E.cam(c, 1.0)
    V.ground(c, 1150, '#c9a227')
    V.box(c, 120, 760, 840, 300, '#e76f51', 14)
    T(c, 'CANTEEN', 540, 850, 80, WHITE, outline=(INK, 8))
    V.glass_panel(c, 300, 400, 480, 200, 0.85, col='#ffffff')
    T(c, 'LUNCH ORDERS', 540, 470, 54, INK)
    T(c, 'booked to 2031', 540, 560, 64, rgb('#c1121f'))
    for i in range(7):
        P(c, 80 + i * 150, 1260, 0.55, **(CAST['t1'] if i % 2 else CAST['t2']), mood='worried',
          blink=blinking(tg, i))

def s_lng(c, k, tg, b):
    V.sky(c, '#ff9e00', '#ff5d8f', '#7b2cbf', 0.55)
    glow(c, 540, 820, 600, rgb('#ffd166'), 0.4); c.arc(540, 860, 120, 0, 2 * math.pi); fill(c, rgb('#ffe5a8'))
    E.cam(c, 0.8)
    for x in (100, 260):                                     # terminal tanks on the shore
        c.save(); c.translate(x, 900); c.scale(1, 0.35); c.arc(0, -40, 110, math.pi, 2 * math.pi); c.restore()
        V.box(c, x - 110, 760, 220, 150, '#e9ecef', 6)
    V.sea(c, 900, tg, '#3a0ca3', '#10002b', d=1.0, glint='#ffd166')
    E.cam(c, 1.0)
    V.lng_carrier(c, 760 - 200 * smooth(k), 1060, 0.7, tg)
    V.lng_carrier(c, 1250 - 150 * smooth(k), 1210, 0.55, tg + 1)
    if b.kw.get('tag'): tag(c, 540, 460, b.kw['tag'], back((k - 0.25) / 0.15), size=62, col=AMBER)

def s_map(c, k, tg, b):
    c.identity_matrix(); E.cam(c, 0.9)
    V.sea(c, -700, tg, '#0a2463', '#061539', d=0.9)
    E.cam(c, 1.0)
    def blob(pts, col):
        c.move_to(*pts[0])
        for i in range(1, len(pts) - 1, 2): c.curve_to(*pts[i], *pts[i + 1], *pts[i + 1])
        c.close_path(); V.gfill(c, col, 300, 1300, 0.2)
    blob([(-200, 380), (120, 360), (260, 520), (200, 760), (300, 900), (120, 1100), (-200, 1150), (-200, 380)], '#2d6a4f')
    blob([(760, 380), (1000, 330), (1300, 420), (1300, 820), (1100, 860), (900, 760), (760, 620), (760, 380)], '#40916c')
    blob([(860, 900), (1300, 880), (1300, 1260), (1020, 1300), (900, 1120), (860, 900)], '#95d5b2')
    T(c, 'US GULF COAST', 230, 1180, 46, WHITE, outline=(INK, 6))
    T(c, 'EUROPE', 950, 470, 58, WHITE, outline=(INK, 6))
    # shipping arcs US -> Europe
    for i in range(5):
        kk = clamp(smooth(k / 0.7) * 1.3 - i * 0.08)
        c.move_to(220, 820 + i * 22)
        c.curve_to(450, 400 - i * 30, 700, 420, 880, 560 + i * 18)
        c.set_source_rgba(*rgb(AMBER), 0.85 * kk); c.set_line_width(6); c.set_dash([18, 14], -tg * 60); c.stroke()
        c.set_dash([])
    # Hormuz warning, far right edge
    if b.kw.get('hormuz'):
        pulse = 0.5 + 0.5 * math.sin(tg * 6)
        glow(c, 900, 1110, 160, rgb(PINK), 0.35 * pulse)
        c.arc(900, 1110, 26, 0, 2 * math.pi); c.set_source_rgb(*rgb(PINK)); c.fill()
        T(c, 'HORMUZ RISK', 860, 1200, 50, WHITE, outline=(INK, 6))
    tag(c, 540, 1000, b.kw.get('tag', '77% to Europe'), back((k - 0.35) / 0.15), size=64, col=AMBER)

def s_price(c, k, tg, b):
    V.sky(c, '#03071e', '#14213d', '#1d3557', 0.6)
    E.cam(c, 0.85)
    for i in range(30):                                       # ticker wall
        x = (i * 97 + tg * 50) % (W + 400) - 200
        line(c, x, 380 + (i % 6) * 120, x + 60, 380 + (i % 6) * 120 - 30 * math.sin(i), 4, rgb(LIME), 0.25)
    E.cam(c, 1.0)
    V.glass_panel(c, 120, 430, 840, 520, 0.7)
    T(c, 'HENRY HUB, WINTER', 540, 520, 56, (0.8, 0.9, 1))
    V.neon_text(c, b.kw.get('price', '$2.87'), 540, 700, 170, LIME)
    T(c, 'per MMBtu (EIA forecast)', 540, 800, 46, (0.8, 0.9, 1))
    if b.kw.get('pct'): tag(c, 540, 1060, b.kw['pct'], back((k - 0.3) / 0.15), size=72, col=PINK)
    P(c, 900, 1320, 0.8, **CAST['trader'], mood='shocked' if b.kw.get('pct') else 'neutral', flip=True,
      blink=blinking(tg, 1))
    act(c, b, k, b.kw.get('act', ''))

def s_ring(c, k, tg, b):
    V.sky(c, '#10002b', '#240046', '#3c096c', 0.6)
    E.cam(c, 1.0)
    kk = smooth(k / 0.6)
    c.arc(540, 760, 270, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(64); c.stroke()
    c.arc(540, 760, 270, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.09 * kk)
    c.set_source_rgb(*rgb(CYAN)); c.set_line_width(70); c.stroke()
    glow(c, 540 + 270 * math.cos(-math.pi / 2 + 0.5 * kk), 760 - 260, 110, rgb(CYAN), 0.3)
    V.neon_text(c, '< 10%', 540, 800, 140, CYAN)
    T(c, 'data centers', 540, 890, 54, WHITE)
    T(c, 'share of Siemens Energy backlog', 540, 1150, 46, (0.85, 0.85, 0.95))

def s_loading(c, k, tg, b):
    c.identity_matrix()
    g = __import__('cairo').LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *rgb('#240046')); g.add_color_stop_rgb(1, *rgb('#10002b')); c.set_source(g); c.paint()
    E.cam(c, 1.0)
    for i in range(16):                                    # pixel "game world" skyline
        h = 100 + (i * 37) % 160
        V.box(c, -40 + i * 75, 1260 - h, 70, h, ['#7209b7', '#3a0ca3', '#4361ee', '#4cc9f0'][i % 4], 4)
    V.glass_panel(c, 140, 520, 800, 280, 0.75)
    V.neon_text(c, 'GAMEPLAY LOADING', 540, 620, 70, PINK)
    rr(c, 200, 680, 680, 60, 30); c.set_source_rgba(1, 1, 1, 0.15); c.fill()
    lv = 0.03 + 0.02 * smooth(k)
    rr(c, 200, 680, 680 * lv + 30, 60, 30); c.set_source_rgb(*rgb(LIME)); c.fill()
    T(c, '3%', 540, 860, 70, WHITE, a=1)

def s_ninety(c, k, tg, b):
    V.sky(c, '#0b132b', '#1c2541', '#3a506b', 0.6)
    E.cam(c, 1.0)
    V.glass_panel(c, 110, 400, 860, 800, 0.5)
    n = 90; lit = 2
    for i in range(n):
        r_, q = divmod(i, 10)
        x = 200 + q * 76; y = 500 + r_ * 70
        kk = ease((k - i * 0.004) / 0.2)
        if kk <= 0.02: continue
        on = i < lit and k > 0.45
        rr(c, x - 27, y - 27, 54, 54, 9)
        if on:
            glow(c, x, y, 56, rgb(LIME), 0.3); V.gfill(c, LIME, y - 27, y + 27, 0.25)
        else:
            c.set_source_rgba(1, 1, 1, 0.12 * kk); c.fill_preserve()
            c.set_source_rgba(1, 1, 1, 0.35 * kk); c.set_line_width(2); c.stroke()
    T(c, '1 square = 1 GW planned on site', 540, 1150, 44, (0.85, 0.9, 1))
    if k > 0.5: tag(c, 420, 330, '2 running', back((k - 0.5) / 0.15), size=56, col=LIME, rot=-0.05)

# =====================================================================================
#  Beats
# =====================================================================================
def tech(spk, cap, say=None, **kw):
    cams = {'T1': ((360, 880, 1.22), (360, 880, 1.28)), 'T2': ((740, 880, 1.22), (740, 880, 1.28))}
    fx = kw.pop('fx', ())
    return B(spk, cap, s_aisle, say, kw=kw, cam=cams[spk], fx=fx)

BEATS = [
    # ---- the number
    B('N', '2.5 gigawatts.', s_campus, 'Two point five gigawatts.', kw={'label': 'TEXAS, 2 DEC 2026'},
      fx=[(0.05, 'thud', 1), (0.1, 'pop', 1)], shake=(0.1, 14), cam=((540, 900, 1.0), (540, 880, 1.07))),
    B('N', "That's the gas power one AI customer just signed for in Texas. A 20-year deal.", s_campus,
      "That's the gas power one A I customer just signed for, in Texas. A twenty-year deal.",
      kw={'tag': '20-YEAR DEAL'}, fx=[(0.4, 'pop', 1)], focus=(560, 900)),
    B('N', 'AI runs on code. Code runs on gas.', card_scene,
      'A I runs on code. Code runs on gas.',
      kw={'lines': [('AI runs on code.', WHITE), ('Code runs on gas.', rgb(AMBER))]}, card=True),
    # ---- act 1: the bill
    B('N', 'US data centers burn about 2.8 billion cubic feet of gas a day this year. Up from 1.5 in 2023.',
      s_bars, 'U S data centers burn about two point eight billion cubic feet of gas a day this year. '
              'Up from one point five, in twenty twenty-three.',
      kw={'act': 'ACT 1: THE BILL'}, fx=[(0.3, 'pop', 1), (0.55, 'pop', 1)]),
    B('N', 'One billion cubic feet a day can power about 5 million American homes. So: roughly 14 million homes.',
      s_homes, 'One billion cubic feet a day can power about five million American homes. '
               'So, roughly fourteen million homes.',
      kw={'big': '2.8 Bcf/d = ~14M homes'}, fx=[(0.2, 'ding', 0.8)]),
    B('N', 'Picture a kitchen with every burner on high, all night, and nobody cooking.', s_kitchen,
      fx=[(0.1, 'whoosh', 1), (0.4, 'pop', 1)]),
    # ---- skit: night shift
    tech('T1', 'Rack 42 is running hot again.', 'Rack forty-two is running hot again.'),
    tech('T2', "It's 3 AM. Everything runs hot.", "It's three A M. Everything runs hot."),
    tech('T1', 'Who even pays for this much power?'),
    tech('T2', 'Someone who owns a pipeline.', m2='happy', fx=[(0.95, 'rimshot', 1)]),
    # ---- act 2: the queue
    B('N', 'Now follow the gas to the real bottleneck: the turbine that burns it.', s_turbine,
      kw={'act': 'ACT 2: THE QUEUE'}, fx=[(0.1, 'whoosh', 1)]),
    B('N', 'GE Vernova has 122 gigawatts of gas turbines booked or reserved.', s_turbine,
      'G E Vernova has a hundred and twenty-two gigawatts of gas turbines, booked or reserved.',
      kw={'board': '122 GW in the queue'}, fx=[(0.3, 'thud', 1)], shake=(0.3, 10)),
    B('N', 'It builds about 20 to 24 gigawatts a year. That is five years of output, already spoken for.',
      s_queue, 'It builds about twenty to twenty-four gigawatts a year. That is five years of output, already spoken for.',
      fx=[(0.15, 'pop', 1), (0.6, 'thud', 1)]),
    B('N', 'A school canteen taking lunch orders for 2031.', s_canteen,
      'A school canteen, taking lunch orders for twenty thirty-one.', fx=[(0.5, 'rimshot', 0.6)]),
    B('N', 'The same molecules are sailing abroad. US LNG exports hit a record 12.06 million tonnes in November.',
      s_lng, 'The same molecules are sailing abroad. U S L N G exports hit a record twelve point oh six '
             'million tonnes in November.', kw={'tag': 'RECORD: 12.06 Mt'}, fx=[(0.4, 'ding', 1)]),
    B('N', 'About 77% went to Europe, as Gulf cargoes face attacks near Hormuz.', s_map,
      'About seventy-seven percent went to Europe, as Gulf cargoes face attacks near Hormuz.',
      kw={'hormuz': True}, fx=[(0.4, 'pop', 1), (0.6, 'buzz', 1)]),
    B('N', 'Servers at home. Ships abroad. Same molecule.', card_scene,
      kw={'lines': [('Servers at home.', WHITE), ('Ships abroad.', WHITE), ('Same molecule.', rgb(AMBER))]},
      card=True),
    # ---- act 3: the catch
    B('N', 'Yet US gas is still cheap. The EIA sees Henry Hub near $2.87 this winter.', s_price,
      'Yet U S gas is still cheap. The E I A sees Henry Hub near two dollars eighty-seven, this winter.',
      kw={'act': 'ACT 3: THE CATCH'}, fx=[(0.4, 'ding', 1)]),
    B('N', "That's 36% below last winter, because production keeps breaking records too.", s_price,
      "That's thirty-six percent below last winter, because production keeps breaking records too.",
      kw={'pct': '-36% vs last winter'}, fx=[(0.3, 'thud', 1)], shake=(0.3, 12)),
    B('N', 'And Siemens Energy says data centers are under 10% of its record backlog.', s_ring,
      'And Siemens Energy says data centers are under ten percent of its record backlog.',
      fx=[(0.3, 'pop', 1)]),
    B('N', 'Think video game trailer. The planned power looks huge. The gameplay is still loading.', s_loading,
      fx=[(0.6, 'buzz', 0.8)]),
    B('N', 'AI gas boom: real demand, or mostly hype? A or B, in the comments.', comment_war_scene,
      'The A I gas boom. Real demand, or mostly hype? A or B, in the comments.',
      kw={'q': ["AI's gas boom is..."], 'opts': [('A', 'Real demand', LIME), ('B', 'Mostly hype', '#ffb3c1')]},
      fx=[(0.0, 'thud', 1), (0.3, 'pop', 1), (0.45, 'pop', 1)]),
    # ---- ending: the number nobody puts on a thumbnail
    B('N', 'One last number. A tracker counted about 90 gigawatts of on-site power planned for data centers.',
      s_ninety, 'One last number. A tracker counted about ninety gigawatts of on-site power planned for data centers.',
      fx=[(0.1, 'tick', 1)]),
    B('N', 'Around 2 were actually running by mid-2026.', s_ninety,
      'Around two were actually running, by mid twenty twenty-six.', fx=[(0.5, 'ding', 1)]),
    B('N', 'Two out of ninety. The AI gas race has barely left the starting line.', s_ninety,
      'Two out of ninety. The A I gas race has barely left the starting line.',
      cam=((540, 820, 1.0), (540, 800, 1.06))),
    B('N', 'Next: what if Hormuz reopens tomorrow?', end_card_scene,
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ('What if Hormuz', WHITE, 100),
                    ('reopens tomorrow?', rgb(AMBER), 100)],
          'src': 'As of 9 Dec 2026: Williams, RBN, PwC, GE Vernova, LSEG, EIA, Siemens Energy, Cleanview'},
      hold=1.2),
]

# =====================================================================================
#  Cover - one face, one prop, number contrast, 4 words max
# =====================================================================================
def cover(c):
    c.identity_matrix()
    V.sky(c, '#050a1f', '#3c096c', '#ff006e', 1.0)
    E.CAM[:] = [540, 960, 1.0, 0, 0]; E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 1100), (540 + math.cos(a) * 1500, 1100 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 1100 + math.sin(a + 0.12) * 1500)])
        fill(c, rgb('#ff9e00'), 0.16)
    V.gpu(c, 300, 1100, 0.95, 1.3)
    for f in range(12):                                   # gas flame under the chip
        x = 140 + f * 28
        poly(c, [(x - 12, 1310), (x, 1230 - 30 * math.sin(f * 1.7)), (x + 12, 1310)])
        c.set_source_rgba(0.3, 0.6, 1, 0.9); c.fill()
    person(c, 790, 2080, 3.0, **CAST['t2'], mood='shocked')
    V.neon_text(c, 'AI RUNS ON GAS?', 540, 480, 140, AMBER, kind=None)
    T(c, '2 of 90 GW', 540, 660, 130, WHITE, outline=(INK, 18), kind=None)
    V.bloom(c.get_target(), 0.5)

EP = Episode(NAME, 'AI Runs on Gas', BEATS, VOICES, rate='+4%', mood='mystery', seed=677294953 % 1000,
             bpm=92, thumb=cover)
EP.post = lambda surf: V.bloom(surf, 0.5)
EP.vig = 0.30

def voice_samples():
    """python ep03_ai_gas.py voices -> out/voice_samples/*.wav so you can pick a narrator"""
    d = L.ROOT / 'out' / 'voice_samples'; d.mkdir(parents=True, exist_ok=True)
    line_ = 'Two point five gigawatts. That is the gas power one A I customer just signed for, in Texas.'
    for v in SAMPLE_VOICES:
        p = L.synth(EP, line_, v, '+4%')
        if p:
            import shutil; shutil.copy(p, d / f'{v}.wav'); print('sample ->', d / f'{v}.wav')

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'voices':
        voice_samples()
    else:
        L.main(EP, __file__)
