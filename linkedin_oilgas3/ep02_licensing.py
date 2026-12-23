"""
EP02 - Nigeria's 2026 licensing round: 40 oil and gas blocks (LinkedIn news, 9:16)
FINGERPRINT 985189448: entry = ending first, then rewind | lens = future looking back | reverse ->
forward | comparisons = family dinner + road trip, traffic | skit = nosy neighbours | ending = quiet human detail
Figures as of 9 Dec 2026 (NUPRC, The Energy Year, Zawya, OE Digital, Within Nigeria, Arise, PIA 2021 via
Chambers practice guide).

Run:  python ep02_licensing.py all      (see lib.py for the other commands)
"""
import math
import lib as L
from lib import *

NAME = 'ep02_licensing'
VOICES = {'N': 'en-US-AndrewMultilingualNeural',   # narrator
          'NB1': 'en-NG-EzinneNeural',      # nosy neighbour 1
          'NB2': 'en-KE-ChilembaNeural'}    # nosy neighbour 2

CAST = {
    'official': dict(skin='#6e4630', jacket='#1f3b2e', shirt='#f2f2f2', tie='#e3b341', hair='#120c08', style='bob'),
    'nb1':      dict(skin='#8d5a3b', shirt='#c8312c', pants='#3d405b', hair='#1b1209', style='bun', glasses=True),
    'nb2':      dict(skin='#5e3a26', shirt='#f2b632', pants='#2b2b33', hair='#120c08', style='bald',
                     beard='stubble'),
    'eng':      dict(skin='#7a4b33', shirt='#3b5b8c', pants='#2b2b33', hair='#120c08', style='short'),
    'exec':     dict(skin='#c99a74', jacket='#22252e', shirt='#dfe3ea', tie='#c8312c', hair='#4a3b2a',
                     style='slick'),
    'cousin':   dict(skin='#6e4630', shirt='#5fa35a', pants='#2b2b33', hair='#120c08', style='curly'),
}
TERR = {'on': '#7fb069', 'sh': '#4ea3e0', 'deep': '#1f4e8c'}

# =====================================================================================
#  Scenes
# =====================================================================================
def s_laptop(c, k, tg, b):
    E.cam(c, 0.7)
    vgrad(c, -600, -600, W + 1200, H + 1200, rgb('#1b2238'), rgb('#0c101c'))
    rr(c, 640, 420, 360, 420, 10); fs(c, rgb('#16203a'), 7)
    c.save(); rr(c, 640, 420, 360, 420, 10); c.clip(); skyline(c, 840, seed=5, col='#0b1222', h0=120, h1=330)
    c.restore()
    wall_clock(c, 260, 560, 110, 11.99 + 0.01 * smooth(k / 0.7))
    E.cam(c, 1.0)
    c.rectangle(-600, 1060, W + 1200, 900); fill(c, rgb('#3a2c28'))
    glow(c, 540, 900, 520, rgb('#8ec5ff'), 0.25)
    poly(c, [(250, 1060), (830, 1060), (790, 1100), (290, 1100)]); fs(c, rgb('#9aa3ad'), 5)
    rr(c, 300, 720, 480, 340, 18); fs(c, rgb('#1c1f26'), 6)
    rr(c, 320, 740, 440, 300, 10); fill(c, rgb('#eaf2ff'))
    if k < 0.72:
        T(c, 'LICENSING ROUND 2026', 540, 800, 40, INK)
        secs = max(0, 59 - int(smooth(k / 0.7) * 59))
        T(c, '23:59:%02d' % secs if k < 0.7 else '00:00:00', 540, 900, 96, rgb('#c8312c'))
        T(c, 'REGISTRATION', 540, 990, 46, INK)
    stamp(c, 540, 870, 'CLOSED', (k - 0.72) / 0.08, size=110)
    top_label(c, '15 JAN 2027, 11:59 PM', lab_alpha(k, b.dur))

def s_rewind(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#1d1d2b'), rgb('#0d0d14'))
    for i in range(40):
        y = (i * 53 + tg * 900) % H
        line(c, 0, y, W, y, 2, (1, 1, 1), 0.06)
    for j, (top, big) in enumerate((('JAN', '15'), ('DEC', '16'), ('NOV', '20'), ('OCT', '6'))):
        kk = clamp(k * 4 - j)
        if kk <= 0.02: continue
        x = 540 + (j - 1.5) * 40 + (1 - ease(kk)) * 600
        calendar(c, x, 760 + j * 20, top, big, 1.6 - j * 0.1)
    for q in range(2):
        poly(c, [(420 + q * 120, 1140), (520 + q * 120, 1080), (520 + q * 120, 1200)]); fs(c, WHITE, 5)
    T(c, 'REWIND', 540, 470, 110, YEL)

def s_podium(c, k, tg, b):
    office_bg(c, '#d9e4dc', '#5c4a3c', win=False)
    E.cam(c, 0.7)
    rr(c, 100, 380, 880, 120, 10); fs(c, rgb('#1f3b2e'), 6)
    text(c, '2026 LICENSING ROUND', 540, 460, 66, WHITE)
    calendar(c, 860, 700, 'OCT', '6', 1.1)
    E.cam(c, 1.0)
    P(c, 460, 1100, 1.15, **CAST['official'], mouth=0.5 + 0.4 * math.sin(tg * 12) if k < 0.9 else 0,
      armR=1.6, blink=blinking(tg, 0.2))
    rr(c, 300, 920, 320, 300, 10); fs(c, rgb('#8a5a2b'), 6)
    line(c, 520, 920, 560, 780, 6); c.arc(565, 770, 16, 0, 2 * math.pi); fs(c, rgb('#333333'), 4)
    for i in range(5):
        glow(c, 120 + i * 200, 1250, 60, WHITE, 0.6 * (math.sin(tg * 7 + i * 2) > 0.85))

def nigeria_map(c, tg, k_pins=1.0, hi=None, show_pins=True):
    """stylised coast: land above, sea below. pins: 17 on land, 14 shallow, 9 deep (Benin basin, west)"""
    vgrad(c, -600, -600, W + 1200, H + 1200, rgb('#cfe8f5'), rgb('#9fcbe6'))
    # sea bands
    c.rectangle(-600, 900, W + 1200, 1500); fill(c, rgb('#4ea3e0'))
    c.rectangle(-600, 1080, W + 1200, 1500); fill(c, rgb('#1f4e8c'))
    for q in range(6): line(c, -100 + q * 230, 960 + (q % 2) * 40, 0 + q * 230, 960 + (q % 2) * 40, 4, WHITE, 0.4)
    # land with a delta bulge
    c.move_to(-600, 300); c.line_to(W + 600, 300); c.line_to(W + 600, 850)
    c.curve_to(900, 860, 780, 850, 700, 900); c.curve_to(620, 980, 460, 990, 380, 910)
    c.curve_to(300, 850, 150, 860, -600, 860); c.close_path(); fs(c, rgb('#a8c97f'), 6)
    for q in range(7):
        line(c, 430 + q * 40, 700, 400 + q * 55, 930, 3, rgb('#4ea3e0'), 0.7)
    T(c, 'NIGER DELTA', 560, 640, 58, INK, outline=(WHITE, 8), kind='label')
    T(c, 'BENIN BASIN', 230, 1250, 54, WHITE, kind='label')
    if not show_pins: return
    pins = []
    for i in range(17): pins.append(('on', 300 + (i * 137) % 560, 700 + (i * 53) % 170))
    for i in range(14): pins.append(('sh', 360 + (i * 151) % 620, 935 + (i * 29) % 120))
    for i in range(9): pins.append(('deep', 80 + (i * 97) % 330, 1120 + (i * 41) % 90))
    n = int(len(pins) * k_pins)
    for j, (kind, x, y) in enumerate(pins[:n]):
        dim = hi is not None and hi != kind
        a = 0.3 if dim else 1.0
        c.arc(x, y - 26, 16, 0, 2 * math.pi); fs(c, rgb('#e63946'), 4, a)
        line(c, x, y - 10, x, y, 4, INK, a)

def s_map(c, k, tg, b):
    nigeria_map(c, tg, k_pins=smooth(k / 0.7) if b.kw.get('grow') else 1.0, hi=b.kw.get('hi'))
    if b.kw.get('tag'): tag(c, 540, 430, b.kw['tag'], back((k - 0.3) / 0.15), size=68)

def s_area(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, H + 1200, rgb('#fff1d6'), rgb('#ffe0b5'))
    E.cam(c, 1.0)
    tag(c, 540, 430, '15,183 sq km', back(k / 0.15), size=70)
    for i in range(4):
        kk = back((k - 0.25 - i * 0.1) / 0.15)
        if kk <= 0.02: continue
        x, y = 300 + (i % 2) * 480, 720 + (i // 2) * 330
        c.save(); c.translate(x, y); c.scale(kk, kk)
        c.move_to(-190, -40); c.curve_to(-150, -130, 40, -120, 120, -90); c.curve_to(200, -60, 210, 40, 160, 80)
        c.curve_to(60, 120, -120, 110, -190, 60); c.close_path(); fs(c, rgb('#f4a261'), 6)
        text(c, 'LAGOS STATE', 0, 18, 46, INK); c.restore()
    T(c, 'x 4', 540, 1260, 90, INK, a=ease((k - 0.7) / 0.15))

def cross_section(c, tg, hi=None, ruler=False):
    """land -> swamp -> shallow shelf -> slope -> deep water, with a rig on each"""
    vgrad(c, -600, -600, W + 1200, 1500, rgb('#9fd3ff'), rgb('#e0f2ff'))
    sea = 640
    c.rectangle(-600, sea, W + 1200, 1600); fill(c, rgb('#4ea3e0'))
    c.rectangle(-600, sea + 200, W + 1200, 1600); fill(c, rgb('#2f74b5'))
    c.rectangle(-600, sea + 420, W + 1200, 1600); fill(c, rgb('#1f4e8c'))
    # seabed / land profile
    c.move_to(-600, 600); c.line_to(250, 600); c.line_to(300, sea + 10); c.line_to(560, sea + 160)
    c.line_to(700, sea + 200); c.curve_to(780, sea + 400, 820, sea + 560, 900, sea + 640)
    c.line_to(W + 600, sea + 660); c.line_to(W + 600, 2400); c.line_to(-600, 2400); c.close_path()
    fs(c, rgb('#b08b5e'), 6)
    zones = {'on': (-20, 250), 'sh': (300, 700), 'deep': (760, 1100)}
    if hi:
        x0, x1 = zones[hi]
        c.rectangle(x0, 300, x1 - x0, 1000); fill(c, rgb('#fff275'), 0.16 + 0.05 * math.sin(tg * 4))
    # land rig
    poly(c, [(110, 600), (150, 380), (190, 600)]); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for q in range(4): line(c, 115 + q * 8, 560 - q * 50, 185 - q * 8, 560 - q * 50, 4)
    # jack-up in shallow water
    for lx in (430, 520): line(c, lx, 420, lx, sea + 120, 8)
    rr(c, 400, 520, 150, 50, 6); fs(c, rgb('#f2b632'), 5)
    poly(c, [(450, 520), (475, 420), (500, 520)]); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    # drillship in deep water
    bob = 6 * math.sin(tg * 2)
    poly(c, [(780, sea - 10 + bob), (1020, sea - 10 + bob), (990, sea + 40 + bob), (810, sea + 40 + bob)])
    fs(c, rgb('#d9dde3'), 5)
    poly(c, [(880, sea - 10 + bob), (900, sea - 160 + bob), (920, sea - 10 + bob)])
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    line(c, 900, sea + 40 + bob, 900, sea + 600, 3, INK, 0.7)
    T(c, 'ONSHORE', 160, 330, 52, INK, outline=(WHITE, 8))
    T(c, 'SHALLOW', 480, 380, 52, INK, outline=(WHITE, 8))
    T(c, 'DEEP', 900, 420, 52, INK, outline=(WHITE, 8))
    if ruler:
        line(c, 700, sea, 700, sea + 200, 6, rgb('#f4d35e'))
        line(c, 680, sea, 720, sea, 6, rgb('#f4d35e')); line(c, 680, sea + 200, 720, sea + 200, 6, rgb('#f4d35e'))
        T(c, '200 m', 600, sea + 120, 58, WHITE, outline=(INK, 8))

def s_section(c, k, tg, b):
    cross_section(c, tg, b.kw.get('hi'), b.kw.get('ruler', False))
    if b.kw.get('tag'):
        tag(c, b.kw.get('tx', 540), b.kw.get('ty', 1180), b.kw['tag'], back((k - 0.2) / 0.15), size=72,
            col=b.kw.get('tcol', '#f4d35e'))

def s_fence(c, k, tg, b):
    sky(c, '#ffd6a5', '#ffadad', 0.6); sun(c, 540, 560, 100, '#fff2a8')
    E.cam(c, 0.8); skyline(c, 1000, seed=17, col='#e09f8f', win=False, h0=120, h1=360)
    E.cam(c, 1.0)
    c.rectangle(-600, 1000, W + 1200, 900); fill(c, rgb('#8ab17d'))
    P(c, 260, 1240, 1.15, **CAST['nb1'], mouth=b.talk(tg, 'NB1'), blink=blinking(tg, 0.3),
      mood=b.kw.get('m1', 'neutral'), armR=-1.0 if b.spk == 'NB1' else -0.2)
    P(c, 820, 1240, 1.15, **CAST['nb2'], flip=True, mouth=b.talk(tg, 'NB2'), blink=blinking(tg, 1.7),
      mood=b.kw.get('m2', 'neutral'))
    for i in range(12):                              # fence in front
        x = -40 + i * 100
        rr(c, x, 1010, 60, 260, 8); fs(c, rgb('#e9d8a6'), 5)
    line(c, -100, 1080, W + 100, 1080, 14); line(c, -100, 1080, W + 100, 1080, 7, rgb('#e9d8a6'))
    line(c, -100, 1200, W + 100, 1200, 14); line(c, -100, 1200, W + 100, 1200, 7, rgb('#e9d8a6'))

def s_royalty(c, k, tg, b):
    office_bg(c, '#eef2f5', '#6b7480', win=False)
    E.cam(c, 1.0)
    board(c, 540, 760, 920, 860, '#f7f4ec')
    T(c, 'ROYALTY (top rate)', 540, 420, 58, INK)
    data = [('ONSHORE', 15.0, TERR['on'], '15%'), ('SHALLOW', 12.5, TERR['sh'], '12.5%'),
            ('DEEP', 7.5, TERR['deep'], '5-7.5%')]
    upto = b.kw.get('n', 3)
    for i, (lab, v, col, s) in enumerate(data):
        if i >= upto: continue
        kk = ease((k - 0.1 - i * 0.08) / 0.3) if i == upto - 1 else 1.0
        x = 260 + i * 280; base = 1010; h = 32 * v * kk
        rr(c, x - 80, base - h, 160, h, 10); fs(c, rgb(col), 6)
        T(c, s, x, base - h - 24, 60, INK)
        T(c, lab, x, base + 55, 46, INK)
    T(c, 'Petroleum Industry Act 2021', 540, 1145, 40, rgb('#555555'), kind=None)

def s_cost(c, k, tg, b):
    cross_section(c, tg, 'deep')
    for i in range(int(6 * smooth(k / 0.6))):
        cash(c, 820 + (i % 3) * 60, 1180 - (i // 3) * 50, 120, 50)
    tag(c, 260, 820, 'COST', back((k - 0.15) / 0.15), size=80, col='#ff8fa3')

def s_dinner(c, k, tg, b):
    E.cam(c, 0.7)
    vgrad(c, -600, -600, W + 1200, H + 1200, rgb('#f6d7a7'), rgb('#e8b77d'))
    rr(c, 700, 420, 280, 220, 8); fs(c, rgb('#fff7e0'), 6)
    T(c, 'ABUJA', 840, 500, 50, INK, kind=None); T(c, '800 km', 840, 580, 56, rgb('#c8312c'), kind=None)
    E.cam(c, 1.0)
    glow(c, 540, 700, 500, rgb('#ffcf87'), 0.3)
    for i, (x, kw) in enumerate(((200, CAST['nb1']), (540, CAST['eng']), (880, CAST['cousin']))):
        P(c, x, 1180, 0.95, **kw, mood='happy', flip=i == 2, blink=blinking(tg, i),
          armR=1.2 if i == 2 else -0.3)
    rr(c, 60, 1010, 960, 70, 16); fs(c, rgb('#8a5a2b'), 6)
    c.save(); c.translate(370, 1000); c.scale(1.3, 0.45); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore()
    fs(c, rgb('#e76f51'), 5)
    steam(c, tg, 370, 975)
    tag(c, 880, 760, 'pays less', back((k - 0.45) / 0.15), size=56, col='#7ee08a')

def s_cheque(c, k, tg, b):
    office_bg(c, '#e3ecf5', '#4d5866', win=False)
    E.cam(c, 1.0)
    c.save(); c.translate(540, 640); c.rotate(-0.06 + 0.02 * math.sin(tg))
    rr(c, -440, -200, 880, 400, 16); fs(c, rgb('#d8f3dc'), 6)
    text(c, 'SIGNATURE BONUS', -400, -120, 56, INK, align='l')
    line(c, -400, 40, 400, 40, 4)
    text(c, '$3M - $7M', 0, 20, 130, rgb('#1b4332'))
    text(c, 'per block', 300, 140, 50, INK)
    reg(c, -440, -200, 880, 400, 'tag')
    c.restore()
    P(c, 880, 1250, 0.8, **CAST['exec'], mood='worried', blink=blinking(tg, 1.4))

def s_limit(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, H + 1200, rgb('#e9f5db'), rgb('#cfe1b9'))
    E.cam(c, 1.0)
    c.rectangle(-600, 1180, W + 1200, 900); fill(c, rgb('#8a8277'))
    P(c, 540, 1250, 1.2, **CAST['exec'], armL=1.2, armR=1.2, mood='worried', blink=blinking(tg, 0.8))
    for i, x in enumerate((300, 780)):
        crate(c, x, 1080, 150, 110, 'BLOCK', TERR['sh'])
    crate(c, 540, 760, 150, 110, 'BLOCK', TERR['on'])
    stamp(c, 540, 460, 'MAX 2', (k - 0.4) / 0.08, size=100)
    if k > 0.5: line(c, 450, 640, 630, 770, 14, rgb('#d62f2f'))

def s_mask(c, k, tg, b):
    office_bg(c, '#2b2d42', '#1c1d2b', win=False)
    E.cam(c, 1.0)
    glow(c, 540, 700, 500, rgb('#ffcf87'), 0.3)
    P(c, 540, 1240, 1.4, **CAST['exec'], mood='worried', blink=blinking(tg, 0.6))
    lift = smooth((k - 0.35) / 0.3)
    c.save(); c.translate(540, 1240 - 1.4 * 272 - lift * 240); c.rotate(-0.4 * lift)
    rr(c, -120, -110, 240, 220, 60); fs(c, rgb('#d9dde3'), 6)
    text(c, 'COMPANY', 0, 20, 52, INK); c.restore()
    if k > 0.6: tag(c, 540, 400, 'BENEFICIAL OWNER', back((k - 0.6) / 0.15), size=56)

def s_quote(c, k, tg, b):
    c.identity_matrix(); c.set_source_rgb(0, 0, 0); c.paint()
    T(c, '"Our licensing will be', 540, 820, 88, WHITE)
    T(c, 'regular and predictable."', 540, 930, 88, YEL)
    a = ease((tg - b.start - 0.6) / 0.5)
    T(c, 'Oritsemeyiwa Eyesan, head of the NUPRC', 540, 1080, 46, (0.75, 0.78, 0.82), a=a)

def s_road(c, k, tg, b):
    sky(c, '#9fd3ff', '#e6f5ff', 0.6)
    E.cam(c, 0.8)
    for q in range(5): c.arc(100 + q * 250, 820, 160, math.pi, 2 * math.pi); fill(c, rgb('#9cc58a'))
    E.cam(c, 1.0)
    c.rectangle(-600, 800, W + 1200, 1200); fill(c, rgb('#7fb069'))
    poly(c, [(470, 800), (610, 800), (1040, 1400), (40, 1400)]); fill(c, rgb('#555a63'))
    for q in range(6):
        yy = 830 + q * 90 + (tg * 120) % 90
        line(c, 540, yy, 540, yy + 40, 10, WHITE)
    stops = ['2020', '2022/23', '2024', '2025', '2026']
    for i, s in enumerate(stops):
        kk = back((k - 0.05 - i * 0.1) / 0.12)
        if kk <= 0.02: continue
        x = 150 if i % 2 == 0 else 930; y = 560 + i * 120
        line(c, x, y, x, y + 150, 8)
        c.save(); c.translate(x, y); c.scale(kk, kk)
        rr(c, -90, -45, 180, 90, 10); fs(c, rgb('#2e7d32') if i < 4 else rgb('#f4d35e'), 5)
        text(c, s, 0, 20, 54, WHITE if i < 4 else INK); reg(c, -90, -45, 180, 90, 'tag'); c.restore()
    if b.kw.get('car', True):
        cy = 1250 - 300 * smooth(k)
        rr(c, 470, cy - 60, 140, 110, 20); fs(c, rgb('#e63946'), 5)

def s_trophy(c, k, tg, b):
    vgrad(c, -600, -600, W + 1200, H + 1200, rgb('#3a2a5e'), rgb('#1a1230'))
    E.cam(c, 1.0)
    glow(c, 540, 700, 500, rgb('#ffd166'), 0.3)
    c.rectangle(-600, 1150, W + 1200, 900); fill(c, rgb('#2a2040'))
    rr(c, 440, 820, 200, 60, 8); fs(c, rgb('#8a5a2b'), 5)
    c.move_to(420, 560); c.curve_to(420, 760, 660, 760, 660, 560); c.close_path(); fs(c, rgb('#e3b341'), 6)
    line(c, 540, 740, 540, 820, 20); line(c, 540, 740, 540, 820, 12, rgb('#e3b341'))
    tag(c, 270, 500, '31 companies', back((k - 0.2) / 0.15), size=60)
    tag(c, 810, 500, '37 blocks', back((k - 0.4) / 0.15), size=60, col='#7ee08a')
    for i in range(5):
        P(c, 120 + i * 210, 1250, 0.6, **(CAST['exec'] if i % 2 else CAST['eng']), mood='happy',
          armL=2.5, armR=2.5, blink=blinking(tg, i))
    top_label(c, 'ABUJA, 21 JULY 2026', lab_alpha(k, b.dur))

def s_traffic(c, k, tg, b):
    sky(c, '#ffb36b', '#ff7a59', 0.6)
    E.cam(c, 0.8); skyline(c, 900, seed=9, col='#4a3b5c', win=True)
    E.cam(c, 1.0)
    c.rectangle(-600, 900, W + 1200, 1200); fill(c, rgb('#2f3137'))
    rr(c, -600, 880, W + 1200, 40, 4); fs(c, rgb('#9aa3ad'), 5)
    cols = ['#e63946', '#f4d35e', '#4ea3e0', '#7fb069', '#f4a261', '#9d4edd']
    for r_ in range(3):
        for q in range(5):
            x = -60 + q * 250 + r_ * 70 + 4 * math.sin(tg * 3 + q)
            y = 1000 + r_ * 110
            rr(c, x, y, 190, 80, 20); fs(c, rgb(cols[(q + r_) % 6]), 5)
            rr(c, x + 40, y - 40, 110, 50, 14); fs(c, rgb('#cfe8ff'), 4)
    rr(c, 330, 420, 420, 170, 14); fs(c, rgb('#f3ead2'), 6)
    T(c, 'LICENCE', 540, 490, 70, INK); T(c, 'no first oil yet', 540, 560, 46, rgb('#c8312c'))
    for q in range(3): c.arc(380 + q * 20, 610 + q * 10, 30, math.pi, 1.6 * math.pi)
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3); c.stroke()

def s_newrig(c, k, tg, b):
    sky(c, '#8fc6ff', '#dff0ff', 0.6); sun(c, 880, 520, 90, '#fff2a8')
    E.cam(c, 1.0)
    water(c, 900, tg)
    x = 1300 - 760 * smooth(k / 0.7)
    c.save(); c.translate(x, 900)
    for lx in (-80, 80): line(c, lx, -260, lx, 120, 10)
    rr(c, -140, -200, 280, 70, 8); fs(c, rgb('#f2b632'), 5)
    poly(c, [(-40, -200), (0, -380), (40, -200)]); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()
    tag(c, 300, 450, 'new money', back((k - 0.3) / 0.15), size=58, col='#7ee08a')
    tag(c, 760, 600, 'new operators', back((k - 0.5) / 0.15), size=58)

def s_dates(c, k, tg, b):
    office_bg(c, '#f0e1c8', '#8a6a4a', win=False)
    E.cam(c, 1.0)
    calendar(c, 300, 660, 'DEC', '16', 1.6)
    calendar(c, 780, 660, 'JAN', '15', 1.6)
    T(c, 'PRE-BID, LAGOS', 300, 900, 48, INK)
    T(c, 'REGISTRATION ENDS', 780, 900, 48, INK)
    if k > 0.2:
        rr(c, 200, 1000, 680, 110, 16); fs(c, WHITE, 5)
        T(c, 'br2026.nuprc.gov.ng', 540, 1075, 62, rgb('#2d5aa0'))

def s_future(c, k, tg, b):
    sky(c, '#ffc58a', '#ff8a5c', 0.6); sun(c, 540, 820, 140)
    E.cam(c, 1.0)
    water(c, 900, tg, '#3a7fb0', '#2a6390')
    for lx in (380, 700): line(c, lx, 700, lx, 1150, 14)
    rr(c, 320, 620, 440, 100, 10); fs(c, rgb('#d9dde3'), 6)
    poly(c, [(500, 620), (540, 420), (580, 620)]); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    fire(c, tg, 760, 620, 0.4)
    stamp(c, 540, 470, 'FIRST OIL', (k - 0.5) / 0.08, size=90, col='#2e7d32')
    top_label(c, 'SOMEDAY, OFFSHORE', lab_alpha(k, b.dur))

def s_desk(c, k, tg, b):
    E.cam(c, 0.7)
    vgrad(c, -600, -600, W + 1200, H + 1200, rgb('#232946'), rgb('#121629'))
    rr(c, 640, 420, 340, 400, 10); fs(c, rgb('#1a2340'), 7)
    for q in range(20):
        c.arc(660 + (q * 53) % 300, 440 + (q * 37) % 360, 2, 0, 2 * math.pi); fill(c, WHITE, 0.7)
    E.cam(c, 1.0)
    c.rectangle(-600, 1150, W + 1200, 900); fill(c, rgb('#2a2230'))
    glow(c, 230, 800, 420, rgb('#ffcf87'), 0.35 * flicker(tg))
    line(c, 230, 1050, 230, 820, 8); poly(c, [(160, 820), (300, 820), (270, 740), (190, 740)]); fs(c, rgb('#f2c46d'), 5)
    rr(c, 80, 1050, 920, 50, 12); fs(c, rgb('#6d4c3d'), 6)
    P(c, 760, 1260, 1.2, **CAST['eng'], flip=True, armR=-1.3, blink=blinking(tg, 0.5))
    rr(c, 390, 880, 260, 170, 12); fs(c, rgb('#1c1f26'), 5)
    rr(c, 405, 895, 230, 140, 6); fill(c, rgb('#eaf2ff'))
    star(c, 520, 965, 40, 18); fs(c, rgb('#f4d35e'), 4)
    rr(c, 80, 440, 500, 150, 16); fs(c, WHITE, 5)
    T(c, 'Bookmarked:', 330, 500, 50, INK); T(c, 'br2026.nuprc.gov.ng', 330, 565, 48, rgb('#2d5aa0'))

# =====================================================================================
#  Beats
# =====================================================================================
def nb(spk, cap, say=None, **kw):
    cams = {'NB1': ((300, 860, 1.25), (300, 860, 1.31)), 'NB2': ((780, 860, 1.25), (780, 860, 1.31))}
    fx = kw.pop('fx', ())
    return B(spk, cap, s_fence, say, kw=kw, cam=cams[spk], fx=fx)

BEATS = [
    # ---- ending first
    B('N', '15 January 2027. Midnight. A website stops taking names.', s_laptop,
      'Fifteenth of January, twenty twenty-seven. Midnight. A website stops taking names.',
      fx=[(0.72, 'thud', 1)], shake=(0.72, 24), cam=((540, 860, 1.0), (540, 860, 1.07))),
    B('N', '40 oil blocks. One door.', card_scene, 'Forty oil blocks, behind one door.',
      kw={'lines': [('40 oil blocks.', WHITE), ('One door.', YEL)]}, card=True),
    B('N', 'Rewind.', s_rewind, fx=[(0.0, 'whoosh', 1.2)]),
    # ---- the announcement
    B('N', '6 October 2026. The upstream regulator, NUPRC, opens a new licensing round.', s_podium,
      'October sixth, twenty twenty-six. The upstream regulator, N U P R C, opens a new licensing round.'),
    B('N', '40 blocks. Land, swamp and sea.', s_map, 'Forty blocks. Land, swamp, and sea.',
      kw={'grow': True}, fx=[(0.2, 'pop', 0.7), (0.4, 'pop', 0.7), (0.6, 'pop', 0.7)]),
    B('N', 'Together: 15,183 square kilometres. About four Lagos States.', s_area,
      'Together, fifteen thousand one hundred and eighty-three square kilometres. About four Lagos States.',
      fx=[(0.0, 'pop', 1), (0.3, 'pop', 0.8), (0.4, 'pop', 0.8), (0.5, 'pop', 0.8), (0.6, 'pop', 0.8)]),
    B('N', '17 are onshore, in the Niger Delta.', s_section, 'Seventeen are onshore, in the Niger Delta.',
      kw={'hi': 'on', 'tag': '17 onshore', 'tx': 300, 'ty': 1180, 'tcol': '#7ee08a'}, fx=[(0.2, 'pop', 1)]),
    B('N', '14 sit in shallow water.', s_section, 'Fourteen sit in shallow water.',
      kw={'hi': 'sh', 'tag': '14 shallow', 'tx': 500, 'ty': 1180, 'tcol': '#a9d6f5'}, fx=[(0.2, 'pop', 1)]),
    B('N', 'And 9 are in deep water, in the Benin basin.', s_section,
      'And nine are in deep water, in the Benin basin.',
      kw={'hi': 'deep', 'tag': '9 deep', 'tx': 760, 'ty': 1180, 'tcol': '#f4d35e'}, fx=[(0.2, 'pop', 1)]),
    B('N', 'Deep means the seabed sits more than 200 metres down.', s_section,
      'Deep means the seabed sits more than two hundred metres down.', kw={'hi': 'deep', 'ruler': True},
      cam=((540, 860, 1.0), (640, 860, 1.12))),
    # ---- skit: nosy neighbours
    nb('NB1', 'Did you hear? Government is selling the sea.', fx=[(0.0, 'swish', 1)]),
    nb('NB2', 'The whole sea?', m2='shocked'),
    nb('NB1', 'Only nine deep pieces.'),
    nb('NB2', "I'll wait for a shallow one. Closer to the market.", m2='happy', fx=[(0.95, 'rimshot', 1)]),
    # ---- why depth matters (the money)
    B('N', 'Why sort blocks by depth? Because depth changes the bill.', s_royalty,
      kw={'n': 0}, fx=[(0.1, 'swish', 1)]),
    B('N', 'Under the Petroleum Industry Act, big onshore fields pay up to 15% royalty.', s_royalty,
      'Under the Petroleum Industry Act, big onshore fields pay up to fifteen percent royalty.',
      kw={'n': 1}, fx=[(0.3, 'pop', 1)]),
    B('N', 'Shallow water: up to 12.5%. Deep water: from 5%.', s_royalty,
      'Shallow water, up to twelve and a half. Deep water, from five percent.',
      kw={'n': 3}, fx=[(0.2, 'pop', 1), (0.5, 'pop', 1)]),
    B('N', 'Deep wells cost far more to drill, so the state takes a smaller cut.', s_cost,
      fx=[(0.2, 'cash', 1), (0.5, 'cash', 1)]),
    B('N', 'Family dinner logic: the cousin who drove from Abuja pays less for the meat.', s_dinner,
      'Family dinner logic. The cousin who drove from Abuja pays less for the meat.',
      fx=[(0.45, 'ding', 1)]),
    # ---- the rules of entry
    B('N', 'Entry is not cheap: $3 million to $7 million in signature bonus per block.', s_cheque,
      'Entry is not cheap. Three to seven million dollars in signature bonus, per block.',
      fx=[(0.3, 'cash', 1)]),
    B('N', 'Each bidder can chase two blocks at most.', s_limit, fx=[(0.4, 'thud', 1)], shake=(0.4, 18)),
    B('N', 'And bidders must name their beneficial owners: the real people behind the company.', s_mask,
      fx=[(0.45, 'whoosh', 1), (0.62, 'pop', 1)]),
    B('N', 'The regulator\'s chief put it this way: "Our licensing will be regular and predictable."', s_quote,
      "The regulator's chief put it this way. Our licensing will be regular, and predictable.",
      card=True, fx=[(0.0, 'thud', 1)]),
    B('N', 'Fifth round since 2020. A road trip with planned stops.', s_road,
      'Fifth round since twenty twenty. A road trip, with planned stops.',
      fx=[(0.1, 'pop', 0.7), (0.2, 'pop', 0.7), (0.3, 'pop', 0.7), (0.4, 'pop', 0.7), (0.5, 'ding', 1)]),
    B('N', 'At the last stop, 31 companies won 37 blocks.', s_trophy,
      'At the last stop, thirty-one companies won thirty-seven blocks.', fx=[(0.2, 'pop', 1), (0.4, 'pop', 1)]),
    # ---- the fair warning, both sides
    B('N', 'But a licence is not oil. Think Third Mainland Bridge at 6 pm: licensed, going nowhere.',
      s_traffic, 'But a licence is not oil. Think Third Mainland Bridge at six P M. Licensed, going nowhere.',
      fx=[(0.5, 'buzz', 1)]),
    B('N', 'Supporters say regular rounds bring new money and new operators.', s_newrig,
      fx=[(0.3, 'pop', 1), (0.5, 'pop', 1)]),
    B('N', 'Your pick: onshore, shallow or deep? Tell me why in the comments.',
      comment_war_scene,
      kw={'q': ['Your bid:'], 'opts': [('A', 'Onshore', TERR['on']), ('B', 'Shallow water', '#a9d6f5'),
                                       ('C', 'Deep water', '#f4d35e')]},
      fx=[(0.0, 'thud', 1), (0.3, 'pop', 1), (0.42, 'pop', 1), (0.54, 'pop', 1)]),
    # ---- forward again
    B('N', 'Registration is open now. A pre-bid conference comes on December 16 in Lagos.', s_dates,
      'Registration is open now. A pre-bid conference comes on December sixteenth, in Lagos.',
      fx=[(0.2, 'pop', 1)]),
    B('N', 'Years from now, one of these blocks may flow first oil.', s_future,
      fx=[(0.5, 'thud', 1)], shake=(0.5, 14)),
    B('N', 'Someone will remember bookmarking that portal, late one night in 2026.', s_desk,
      'Someone will remember bookmarking that portal, late one night in twenty twenty-six.',
      cam=((560, 860, 1.0), (580, 840, 1.08))),
    B('N', 'Next: why deeper water pays a smaller royalty.', end_card_scene,
      'Next: why deeper water pays a smaller royalty.',
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ('Deeper water,', WHITE, 100),
                    ('smaller royalty. Why?', YEL, 96)],
          'src': 'As of 9 Dec 2026: NUPRC, The Energy Year, OE Digital, Zawya, PIA 2021'}, hold=1.2),
]

# =====================================================================================
#  Cover
# =====================================================================================
def cover(c):
    c.identity_matrix()
    vgrad(c, 0, 0, W, H, rgb('#0b3d91'), rgb('#1f78d1'))
    for i in range(24):
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 1000), (540 + math.cos(a) * 1500, 1000 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 1000 + math.sin(a + 0.12) * 1500)])
        fill(c, rgb('#4ea3e0'), 0.35)
    # prop: a sea block with a FOR SALE sign
    rr(c, 60, 1060, 420, 420, 14); fs(c, rgb('#1f4e8c'), 8)
    for q in range(5): line(c, 90, 1120 + q * 70, 450, 1120 + q * 70, 5, rgb('#4ea3e0'))
    line(c, 270, 1060, 270, 940, 10)
    rr(c, 130, 820, 280, 130, 12); fs(c, rgb('#f4d35e'), 7)
    text(c, 'FOR BID', 270, 905, 70, INK)
    person(c, 790, 2080, 3.0, **CAST['nb1'], mood='shocked')
    T(c, '40 OIL BLOCKS', 540, 450, 150, rgb('#fff275'), outline=(INK, 18), kind=None)
    T(c, 'WHO BIDS?', 540, 620, 160, WHITE, outline=(INK, 20), kind=None)

EP = Episode(NAME, '40 Oil Blocks, One Deadline', BEATS, VOICES, rate='+6%', mood='mystery',
             seed=985189448 % 1000, bpm=78, thumb=cover)

if __name__ == '__main__':
    L.main(EP, __file__)
