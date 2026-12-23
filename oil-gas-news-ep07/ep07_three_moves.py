"""
EP07 - Nigerian Oil Firms Just Made 3 Big Moves (9:16, acted, vivid, about 3 minutes)
FINGERPRINT 28140424: entry = a calendar date (Monday 7 Dec) | lens = the customer (shareholder,
Gabon household) | structure = three doors | comparisons = school fees before a new term,
a bigger jollof pot for a party | skit = office workers | ending = quiet human detail (short quote)

Sources (as of 11 Dec 2026):
- Oando rights issue: 4,076,185,240 shares at N50, 1 for 2, about N203.8bn, opened 7 Dec 2026, closes
  15 Jan 2027; proceeds for working capital, balance sheet / debt, new oil and gas wells on OMLs 60-63;
  9M 2026 production up 14% to 42,985 boe/d, uptime 96.1% (ThisDay 8 Dec, Gazette 7 Dec, Proshare, APO)
- Cycrest Energy: CypherCrescent subsidiary launched at its 10th anniversary, Presidential Hotel, Port
  Harcourt; direct participation in oilfield development; backs Nigeria's $10/bbl production-cost
  ambition; 1,000+ wells supported, 20+ E&P clients; Egbe quote (The Sun, 10 Dec 2026)
- Oilserv / FrazOil Gabon PSC, Mounda block G4-274 (DEF-3), signed 7 Dec 2026 Libreville, first gas
  targeted end-2028, six power plants in Greater Libreville and Owendo, 795 MW (Nairametrics 9 Dec,
  Gazette 9 Dec, EcoMatin)
- Independents 27% of output vs 12% a decade ago; opex close to $15/boe (Wood Mackenzie, May 2026,
  via BusinessDay / ThisDay)
- Gas ~7.5 bcf/d, target 10 bcf/d by 2027 (Arise / Ministry); Ubeta start-up 2027, 300 MMscf/d
  (TotalEnergies via LNG Prime); NLNG Train 7 start-up targeted by end-2027, 22 -> 30 mtpa (NLNG via Arise)

Run:  python ep07_three_moves.py check   then   python ep07_three_moves.py all
"""
import math
import numpy as np
import lib as L
from lib import *
import vivid as V
import acts as A

NAME = 'ep07_three_moves'
VOICES = {'N': 'en-US-AndrewMultilingualNeural',
          'W1': 'en-US-BrianMultilingualNeural',     # office worker 1
          'W2': 'en-US-EmmaMultilingualNeural'}      # office worker 2

CAST = {
    'w1':  dict(skin='#6e4630', shirt='#4361ee', pants='#22223b', hair='#120c08', style='short', tie='#e63946'),
    'w2':  dict(skin='#8d5a3b', shirt='#f72585', pants='#22223b', hair='#120c08', style='bun', glasses=True),
    'eng': dict(skin='#7a4b33', shirt='#219ebc', pants='#023047', hair='#120c08', style='short', hat='hardhat'),
    'par': dict(skin='#5e3a26', shirt='#2a9d8f', pants='#3d405b', hair='#120c08', style='short'),
    'kid': dict(skin='#6e4630', shirt='#ffbe0b', pants='#3a86ff', hair='#120c08', style='curly'),
    'spk': dict(skin='#5e3a26', shirt='#f8f9fa', pants='#22223b', hair='#120c08', style='bald', jacket='#1d3557', tie='#ffb703'),
    'gab': dict(skin='#4a2e1f', shirt='#f8f9fa', pants='#22223b', hair='#120c08', style='short', jacket='#264653', tie='#3a86ff'),
}
GREEN, NGW = '#008751', '#ffffff'


def ground_strip(c, col, y=1150):
    c.rectangle(-700, y, W + 1400, 1400); V.gfill(c, col, y, y + 350, 0.1, outline=False)


def flag(c, x, y, cols, tg, vertical=True, s=1.0):
    """small waving flag on a pole. cols: 3 stripes (vertical for Nigeria, horizontal for Gabon)"""
    line(c, x, y + 220 * s, x, y, 6, rgb('#adb5bd'))
    wv = 6 * math.sin(tg * 3)
    w, h = 120 * s, 80 * s
    for i, col in enumerate(cols):
        if vertical:
            x0 = x + i * w / 3
            poly(c, [(x0, y + wv * i / 3), (x0 + w / 3, y + wv * (i + 1) / 3),
                     (x0 + w / 3, y + h + wv * (i + 1) / 3), (x0, y + h + wv * i / 3)])
        else:
            y0 = y + i * h / 3
            poly(c, [(x, y0), (x + w, y0 + wv), (x + w, y0 + h / 3 + wv), (x, y0 + h / 3)])
        c.set_source_rgb(*rgb(col)); c.fill()
    rr(c, x, y, w, h + abs(wv), 2); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()


# =====================================================================================
#  Hook and setup
# =====================================================================================
def s_date(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#1d3557'), rgb('#0b132b'))
    E.cam(c, 1.0)
    glow(c, 540, 700, 420, rgb('#ffd166'), 0.25)
    # pages tear off the calendar until MON 7 DEC stays
    days = ['4', '5', '6', '7']
    i = min(3, int(k * 6))
    calendar(c, 540, 640, 'DEC 2026', days[i], 2.4)
    for q in range(i):                                   # flying pages
        ph = clamp(k * 6 - q - 1)
        if ph <= 0 or ph >= 1: continue
        c.save(); c.translate(540 + ph * 500, 620 - ph * 260); c.rotate(ph * 2.4)
        rr(c, -150, -120, 300, 240, 10); V.gfill(c, '#f8f9fa', -120, 120, 0.05); c.restore()
    if i == 3:
        stamp(c, 540, 990, 'MONDAY', (k - 0.62) / 0.08, size=84, col='#e63946')
        for x in (230, 850):                             # two phones buzz at once
            L.phone(c, x, 960, 0.55, ('', ''), lit=1.0, buzz=0.6 * (0.5 + 0.5 * math.sin(tg * 9)), tg=tg)


def s_lagos(c, k, tg, b):
    A.office(c, tg, wall='#e0fbfc')
    E.cam(c, 1.0)
    # trading board with OANDO ticker
    V.box(c, 90, 400, 520, 300, '#0b132b', 14)
    T(c, 'NGX', 350, 470, 56, rgb(A.CYAN))
    T(c, 'OANDO  N50', 350, 590, 74, rgb(A.LIME))
    for q in range(5):
        ph = (tg * 0.4 + q / 5) % 1
        line(c, 120 + ph * 460, 660, 150 + ph * 460, 640 - 30 * math.sin(q), 5, rgb(A.LIME), 0.6)
    flag(c, 700, 420, (GREEN, NGW, GREEN), tg)
    tag(c, 540, 860, 'N203.8 billion', back((k - 0.35) / 0.15), size=66, col=A.AMBER)
    P(c, 840, 1260, 0.95, **CAST['w1'], flip=True, mood='happy', blink=blinking(tg, 0.4), armR=-1.0)


def s_libreville(c, k, tg, b):
    A.day_sky(c, tg, '#0096c7', '#48cae4', '#caf0f8')
    E.cam(c, 1.0)
    V.sea(c, 860, tg, '#0077b6', '#023e8a', d=1.0)
    ground_strip(c, '#e9c46a', 1100)
    flag(c, 120, 560, (GREEN, NGW, GREEN), tg, s=1.6)
    flag(c, 770, 560, ('#009e60', '#fcd116', '#3a75c4'), tg, vertical=False, s=1.6)
    V.box(c, 170, 1000, 740, 80, '#6d4c41', 12)
    hk = smooth((k - 0.25) / 0.3)                        # two people walk in and shake hands
    x1 = lerp(250, 430, hk); x2 = lerp(830, 650, hk)
    P(c, x1, 1230, 0.9, **CAST['spk'], walk=1.0 if 0 < hk < 1 else 0, armR=-0.9 * hk, mood='happy', blink=blinking(tg, 0.2))
    P(c, x2, 1230, 0.9, **CAST['gab'], flip=True, walk=1.0 if 0 < hk < 1 else 0, armR=-0.9 * hk, mood='happy', blink=blinking(tg, 1.3))
    for i in range(5):
        if math.sin(tg * 9 + i * 2.1) > 0.9: glow(c, 100 + i * 220, 760, 120, (1, 1, 1), 0.7)
    tag(c, 540, 470, 'GABON', back((k - 0.1) / 0.15), size=70, col=A.LIME)


def s_ph_launch(c, k, tg, b):
    A.sunset_sky(c, tg)
    E.cam(c, 1.0)
    ground_strip(c, '#6d597a', 1150)
    V.box(c, 180, 560, 720, 590, '#e9ecef', 14)            # building
    for r_ in range(3):
        for q in range(4):
            V.box(c, 230 + q * 170, 760 + r_ * 120, 110, 80, '#4cc9f0', 6)
    V.box(c, 250, 600, 580, 110, '#1d3557', 10)
    kk = smooth((k - 0.2) / 0.3)
    V.neon_text(c, 'CYCREST ENERGY', 540, 675, 58, '#ffd166', a=kk)
    # ribbon across the door that snaps
    cut = k > 0.6
    if not cut:
        line(c, 120, 1080, 960, 1080, 14, rgb('#e63946'))
    else:
        line(c, 120, 1080, 520, 1120, 14, rgb('#e63946')); line(c, 560, 1120, 960, 1080, 14, rgb('#e63946'))
        rng = np.random.default_rng(4)
        for q in range(60):                                # confetti
            ph = clamp((k - 0.6) / 0.4)
            x = 540 + rng.uniform(-420, 420) * ph
            y = 1000 - rng.uniform(100, 600) * math.sin(ph * math.pi * 0.9) + 200 * ph
            c.rectangle(x, y, 14, 8); c.set_source_rgb(*rgb(['#ffd166', '#ef476f', '#06d6a0', '#118ab2'][q % 4])); c.fill()
    tag(c, 540, 470, 'PORT HARCOURT', back((k - 0.05) / 0.15), size=60, col=A.AMBER)


# =====================================================================================
#  Myth vs record: 100 barrels, local share grows 12 -> 27
# =====================================================================================
def s_barrels(c, k, tg, b):
    A.day_sky(c, tg, '#ffb703', '#ffd166', '#fff3b0')
    E.cam(c, 1.0)
    ground_strip(c, '#9c6644', 1150)
    rec = b.kw.get('stamp') == 'RECORD'
    n = 12 if not rec else int(lerp(12, 27, smooth((k - 0.15) / 0.5)))
    for i in range(100):
        r_, q = divmod(i, 10)
        x, y = 135 + q * 90, 770 + r_ * 48
        local = i < n
        c.save(); c.translate(x, y); c.scale(0.55, 0.42)
        rr(c, -45, -110, 90, 110, 12); V.hfill(c, GREEN if local else '#6c757d', -45, 45, lw=2)
        c.restore()
    if rec:
        tag(c, 250, 655, '12% then', 1.0, size=46, col='#ced4da', rot=0.05)
        tag(c, 830, 655, f'{n}% now', back((k - 0.2) / 0.15), size=58, col=A.LIME)
    stamp(c, 540, 430, b.kw['stamp'], (k - 0.1) / 0.08, size=84, col='#2a9d8f' if rec else '#d62f2f')


# =====================================================================================
#  Doors
# =====================================================================================
def s_door(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#2b2d42'), rgb('#14111f'))
    E.cam(c, 1.0)
    ground_strip(c, '#3d405b', 1150)
    which = b.kw['n']
    cols = ['#e76f51', '#2a9d8f', '#4361ee']
    for i in range(3):
        x = 200 + i * 340
        V.box(c, x - 130, 620, 260, 530, '#1b1b2f', 10)             # frame
        op = smooth((k - 0.15) / 0.35) if i == which - 1 else 0.0
        if op > 0:
            glow(c, x, 880, 260, rgb('#fff3b0'), 0.8 * op)
            rr(c, x - 115, 635, 230, 515, 6); c.set_source_rgba(1, 0.95, 0.75, 0.9 * op); c.fill()
        wdt = 230 * (1 - 0.8 * op)
        rr(c, x - 115, 635, wdt, 515, 6); V.hfill(c, cols[i] if (i < which) else '#495057', x - 115, x - 115 + wdt)
        c.arc(x - 115 + wdt - 30, 900, 12, 0, 2 * math.pi); c.set_source_rgb(*rgb('#ffd166')); c.fill()
        T(c, str(i + 1), x, 590, 70, WHITE, outline=(INK, 8))
    tag(c, 200 + (which - 1) * 340, 470, b.kw['lab'], back((k - 0.35) / 0.15), size=60,
        col=cols[which - 1], rot=-0.05)


# =====================================================================================
#  Door 1: Oando
# =====================================================================================
def s_oando_wells(c, k, tg, b):
    A.day_sky(c, tg)
    A.delta_ground(c, tg, y=1020)
    E.cam(c, 1.0)
    for i, x in enumerate((200, 540, 880)):
        o = smooth((k - 0.05 - i * 0.12) / 0.3)
        A.wellhead(c, x, 1150, 0.75, tg, open_=o, turning=o)
    v = int(lerp(37614, 42985, smooth((k - 0.2) / 0.5)))
    tag(c, 540, 470, f'{v:,} boe/d', back((k - 0.15) / 0.15), size=64, col=A.LIME)
    stamp(c, 820, 640, '+14%', (k - 0.65) / 0.08, size=78, col='#2a9d8f')


def s_shares(c, k, tg, b):
    A.office(c, tg, wall='#fefae0')
    E.cam(c, 1.0)
    for i in range(int(2 + 10 * smooth(k / 0.6))):                     # share certificates pile up
        c.save(); c.translate(330 + (i % 2) * 8, 980 - i * 26); c.rotate(-0.02 + 0.03 * (i % 3))
        rr(c, -170, -14, 340, 26, 4); V.gfill(c, '#f1faee' if i % 2 else '#e9d8a6', -14, 12, 0.1, lw=2); c.restore()
    c.save(); c.translate(330, 600); c.rotate(-0.05)
    rr(c, -190, -110, 380, 220, 12); V.gfill(c, '#fff8e1', -110, 110, 0.05)
    c.rectangle(-170, -90, 340, 180); c.set_source_rgb(*rgb('#bc6c25')); c.set_line_width(4); c.stroke()
    text(c, 'OANDO PLC', 0, -20, 50, rgb('#1d3557')); text(c, 'NEW SHARE', 0, 50, 40, INK)
    c.restore()
    tag(c, 790, 600, 'N50 each', back((k - 0.25) / 0.15), size=66, col=A.AMBER)
    tag(c, 790, 820, '4.07 billion', back((k - 0.5) / 0.15), size=60, col=A.LIME, rot=0.05)


def s_bins(c, k, tg, b):
    A.day_sky(c, tg, '#90e0ef', '#caf0f8', '#ffffff')
    E.cam(c, 1.0)
    ground_strip(c, '#adb5bd', 1150)
    labs = [('WELLS', '#2a9d8f'), ('DEBT', '#e63946'), ('CASH', '#4361ee')]
    for i, (lab, col) in enumerate(labs):
        x = 200 + i * 340
        V.box(c, x - 120, 900, 240, 250, col, 18)
        T(c, lab, x, 1050, 50 if len(lab) > 6 else 58, WHITE, outline=(INK, 8))
        for q in range(6):                                              # coins drop in
            ph = (tg * 0.9 + q / 6 + i * 0.17) % 1
            if ph < 0.75:
                cx, cy = lerp(540, x, ph / 0.75), 560 + 330 * (ph / 0.75) ** 2 - 140 * math.sin(ph / 0.75 * math.pi)
                coin(c, cx, cy, 26, 'N')
    rr(c, 400, 440, 280, 140, 20); V.gfill(c, '#ffd166', 440, 580, 0.2)          # money bag source
    text(c, '1 for 2', 540, 530, 60, INK); L.reg(c, 400, 440, 280, 140, 'tag')


def s_school(c, k, tg, b):
    A.day_sky(c, tg, '#a2d2ff', '#bde0fe', '#e9f5ff')
    E.cam(c, 1.0)
    ground_strip(c, '#c9ada7', 1150)
    V.box(c, 120, 520, 840, 630, '#f4a261', 12)                          # school block
    poly(c, [(90, 530), (540, 380), (990, 530)]); V.gfill(c, '#9d0208', 380, 530, 0.2)
    T(c, 'NEW TERM', 540, 500, 56, WHITE, outline=(INK, 8))
    V.box(c, 640, 700, 260, 180, '#e9ecef', 8)                           # bursar window
    T(c, 'BURSAR', 770, 750, 44, INK, kind='label')
    # classroom chairs through a window: one fades / shrinks if the fee is skipped
    V.box(c, 170, 640, 400, 300, '#fefae0', 8)
    for q in range(4):
        sc = 1.0 if q < 3 else (1 - 0.6 * smooth((k - 0.55) / 0.3))
        c.save(); c.translate(230 + q * 95, 880); c.scale(sc, sc)
        rr(c, -30, -60, 60, 60, 6); V.gfill(c, '#6d4c41', -60, 0, 0.2, lw=2); c.restore()
    px = lerp(-80, 560, smooth(k / 0.45))
    P(c, px, 1260, 0.9, **CAST['par'], walk=1.0 if k < 0.45 else 0, armR=-1.2, mood='neutral', blink=blinking(tg, 0.6),
      prop=lambda c_, hx, hy: (rr(c_, hx - 30, hy - 20, 60, 40, 4), V.gfill(c_, '#ffffff', hy - 20, hy + 20, 0.1, lw=2)))
    P(c, 300, 1260, 0.7, **CAST['kid'], mood='happy' if k < 0.55 else 'worried', blink=blinking(tg, 1.1))


def s_deadline(c, k, tg, b):
    A.office(c, tg, wall='#ffe8d6')
    E.cam(c, 1.0)
    calendar(c, 540, 680, 'JAN 2027', '15', 2.0)
    stamp(c, 540, 1000, 'OFFER CLOSES', (k - 0.35) / 0.08, size=66, col='#e63946')


# =====================================================================================
#  Door 2: CypherCrescent / Cycrest
# =====================================================================================
def s_software(c, k, tg, b):
    A.control_room(c, tg)
    E.cam(c, 1.0)
    for i in range(36):                                                  # well dots light up
        x, y = 120 + (i % 9) * 80, 870 + (i // 9) * 40
        on = i < int(36 * smooth(k / 0.7))
        c.arc(x, y, 12, 0, 2 * math.pi); c.set_source_rgb(*(rgb(A.LIME) if on else (0.3, 0.3, 0.35))); c.fill()
    tag(c, 320, 470, '1,000+ wells', back((k - 0.3) / 0.15), size=56, col=A.LIME)
    tag(c, 780, 500, '20+ firms', back((k - 0.5) / 0.15), size=56, col=A.CYAN, rot=0.06)
    P(c, 900, 1290, 0.85, **CAST['eng'], mood='happy', blink=blinking(tg, 0.9), flip=True)


def s_walk_field(c, k, tg, b):
    A.day_sky(c, tg)
    A.delta_ground(c, tg, y=1020)
    E.cam(c, 1.0)
    V.box(c, 40, 760, 260, 360, '#e9ecef', 10)                           # small office at left
    for q in range(2): V.box(c, 80 + q * 110, 820, 70, 60, '#4cc9f0', 6)
    A.wellhead(c, 860, 1150, 0.8, tg, open_=smooth((k - 0.7) / 0.25), turning=smooth((k - 0.65) / 0.25))
    x = lerp(220, 700, smooth((k - 0.05) / 0.6))
    P(c, x, 1270, 0.95, **CAST['eng'], walk=1.0 if 0.05 < k < 0.65 else 0, armR=-1.4 if k > 0.65 else -0.15,
      mood='happy', blink=blinking(tg, 0.3))
    tag(c, 540, 470, 'CYCREST', back((k - 0.1) / 0.15), size=66, col=A.AMBER)


def s_ten(c, k, tg, b):
    A.sunset_sky(c, tg)
    E.cam(c, 1.0)
    ground_strip(c, '#3c2a21', 1150)
    A.barrel(c, 540, 1130, 3.0, col='#1d3557')
    glow(c, 540, 900, 300, rgb('#ffd166'), 0.3)
    c.save(); c.translate(760, 620); c.rotate(-0.15); kk = back((k - 0.2) / 0.2)
    if kk > 0.02:
        c.scale(kk, kk); rr(c, -150, -80, 300, 160, 20); V.gfill(c, '#80ffdb', -80, 80, 0.2)
        c.arc(-110, -40, 12, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        text(c, '$10', 10, 40, 120, INK); L.reg(c, -150, -80, 300, 160, 'tag')
    c.restore()
    tag(c, 300, 470, 'COST PER BARREL', back((k - 0.05) / 0.15), size=50, col=A.AMBER)


def s_fifteen(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#22223b'), rgb('#0b0b14'))
    E.cam(c, 1.0)
    ground_strip(c, '#2b2d42', 1150)
    A.barrel(c, 300, 1120, 2.2, col='#6c757d')
    A.barrel(c, 790, 1120, 2.2, col='#1d3557')
    tag(c, 300, 620, 'about $15', back((k - 0.1) / 0.15), size=66, col='#ffb3c1')
    tag(c, 790, 620, '$10 target', back((k - 0.35) / 0.15), size=62, col=A.LIME, rot=0.06)
    if k > 0.5:
        L.arrow(c, 420, 760, 660, 760, col='#ffd166', lw=16)
    T(c, 'TODAY', 300, 1210, 54, WHITE, outline=(INK, 8))
    T(c, 'GOAL', 790, 1210, 54, WHITE, outline=(INK, 8))


def s_skit(c, k, tg, b):
    A.office(c, tg, wall='#cdeac0')
    E.cam(c, 1.0)
    rr(c, 440, 900, 200, 120, 8); V.gfill(c, '#343a40', 900, 1020, 0.1)    # laptop
    rr(c, 455, 912, 170, 96, 4); c.set_source_rgb(*rgb('#4cc9f0')); c.fill()
    V.box(c, 700, 940, 50, 60, '#f8f9fa', 8); steam(c, tg, 725, 935, 0.8)
    P(c, 290, 1290, 1.15, **CAST['w1'], mouth=b.talk(tg, 'W1'), blink=blinking(tg, 0.5), mood=b.kw.get('m1', 'neutral'))
    P(c, 800, 1290, 1.15, **CAST['w2'], flip=True, mouth=b.talk(tg, 'W2'), blink=blinking(tg, 2.1), mood=b.kw.get('m2', 'neutral'))


# =====================================================================================
#  Door 3: Gas
# =====================================================================================
def s_map(c, k, tg, b):
    c.identity_matrix(); E.cam(c, 0.9)
    V.sea(c, -700, tg, '#0a4f7a', '#062a43')
    E.cam(c, 1.0)
    # West/Central African coast: Nigeria top, Cameroon, Gabon lower right
    c.move_to(-300, 300); c.line_to(1400, 300); c.line_to(1400, 1350); c.line_to(820, 1350)
    c.curve_to(760, 1150, 700, 1040, 720, 900)            # Gabon coast
    c.curve_to(740, 800, 700, 720, 620, 700)              # Cameroon bend
    c.curve_to(520, 690, 420, 720, 330, 690)              # Nigeria delta coast
    c.curve_to(200, 650, 60, 640, -300, 640); c.close_path()
    V.gfill(c, '#95d5b2', 300, 1350, 0.15)
    T(c, 'NIGERIA', 220, 600, 60, WHITE, outline=(INK, 8), kind='label')
    T(c, 'GABON', 960, 1200, 56, WHITE, outline=(INK, 8), kind='label')
    kk = smooth((k - 0.1) / 0.5)
    p0, p1 = (380, 640), (860, 1040)
    cx_, cy_ = lerp(p0[0], p1[0], kk), lerp(p0[1], p1[1], kk) - 120 * math.sin(kk * math.pi)
    c.move_to(*p0)
    n = 30
    for i in range(1, n + 1):
        t = kk * i / n
        c.line_to(lerp(p0[0], p1[0], t), lerp(p0[1], p1[1], t) - 120 * math.sin(t * math.pi))
    c.set_source_rgb(*rgb('#ffb703')); c.set_line_width(10); c.set_dash([24, 16]); c.stroke(); c.set_dash([])
    glow(c, cx_, cy_, 60, rgb('#ffb703'), 0.6)
    if kk > 0.95:
        glow(c, 860, 1040, 80 + 20 * math.sin(tg * 5), rgb('#ff4d6d'), 0.6)
        c.arc(860, 1040, 16, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        T(c, 'MOUNDA', 780, 1000, 46, WHITE, outline=(INK, 8), align='r')
    tag(c, 640, 430, 'FIRST GAS 2028', back((k - 0.6) / 0.15), size=58, col=A.AMBER)


def s_plants(c, k, tg, b):
    A.night_sky(c, tg)
    E.cam(c, 1.0)
    ground_strip(c, '#1b263b', 1150)
    for i in range(6):
        x = 120 + (i % 3) * 420 - (0 if i < 3 else 210)
        base = 900 if i < 3 else 1150
        built = i < 3
        if built:
            V.gas_plant(c, x + 40, base, 0.42, tg, running=smooth((k - 0.1 - i * 0.1) / 0.2))
        else:
            for q in range(3):                                      # scaffold = under construction
                line(c, x - 80 + q * 60, base, x - 80 + q * 60, base - 180, 5, rgb('#ffb703'))
            for q in range(4): line(c, x - 80, base - q * 50, x + 40, base - q * 50, 3, rgb('#ffb703'), 0.8)
    tag(c, 540, 470, '795 MW', back((k - 0.3) / 0.15), size=72, col=A.LIME)


def s_blackout(c, k, tg, b):
    A.night_sky(c, tg)
    E.cam(c, 1.0)
    ground_strip(c, '#14213d', 1150)
    on = smooth((k - 0.45) / 0.25)
    flick = 1.0 if k > 0.7 else on * (0.5 + 0.5 * (math.sin(tg * 40) > 0))
    for i in range(10):
        x = 110 + (i % 5) * 215; y = 950 + (i // 5) * 190
        V.house(c, x, y, 1.6, ['#e9c46a', '#f4a261', '#90be6d', '#a8dadc', '#cdb4db'][i % 5], lit=flick)
        if flick > 0.5: glow(c, x, y - 50, 70, rgb('#ffd166'), 0.3 * flick)
    for q in range(5):                                             # power line
        line(c, -50 + q * 260, 760, -50 + q * 260, 860, 6, rgb('#495057'))
    line(c, -100, 770, W + 100, 790, 3, rgb('#adb5bd'))
    tag(c, 540, 470, 'LIGHTS ON?', back((k - 0.1) / 0.15), size=64, col=A.AMBER)


def s_gauge(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#0b132b'), rgb('#03071e'))
    E.cam(c, 1.0)
    A.wellhead(c, 180, 1150, 0.6, tg, open_=1.0)
    V.pipeline(c, [(230, 1100), (900, 1100)], tg, flow='#4cc9f0', r=16)
    v = 0.75 * smooth(k / 0.4)
    V.gauge(c, 540, 760, 260, v, 'bcf a day', col=A.CYAN)
    T(c, f'{7.5 * smooth(k / 0.4):.1f}', 540, 1000, 110, WHITE, outline=(INK, 10))
    if k > 0.5:                                                    # target marker at 10 = full
        a = 2 * math.pi
        line(c, 540 + math.cos(a) * 220, 760, 540 + math.cos(a) * 310, 760, 10, rgb('#ff4d6d'))
        tag(c, 860, 520, 'target 10', back((k - 0.5) / 0.15), size=56, col='#ffb3c1', rot=0.06)


def s_bonny(c, k, tg, b):
    A.sunset_sky(c, tg)
    V.sea(c, 1000, tg, '#3a0ca3', '#10002b', d=1.0, glint='#ffd166')
    E.cam(c, 1.0)
    c.rectangle(-700, 820, 1400, 180); V.gfill(c, '#6d597a', 820, 1000, 0.1, outline=False)
    for i, x in enumerate((140, 330)):                              # LNG tanks
        rr(c, x - 80, 700, 160, 130, 20); V.hfill(c, '#f1f3f5', x - 80, x + 80)
    for q in range(4):                                              # trains (process towers)
        x = 470 + q * 70
        rr(c, x - 20, 560 - q * 10, 40, 270 + q * 10, 8); V.hfill(c, '#ced4da' if q < 3 else '#ffd166', x - 20, x + 20)
    if k > 0.3:
        glow(c, 680, 560, 90, rgb('#ffd166'), 0.4 + 0.2 * math.sin(tg * 4))
    V.lng_carrier(c, lerp(1300, 820, smooth((k - 0.2) / 0.6)), 1060, 0.55, tg)
    V.pipeline(c, [(-50, 1180), (200, 1180), (260, 900)], tg, flow='#4cc9f0', r=14)
    tag(c, 230, 470, 'UBETA', back((k - 0.1) / 0.15), size=62, col=A.CYAN)
    tag(c, 760, 470, 'TRAIN 7', back((k - 0.45) / 0.15), size=62, col=A.AMBER, rot=0.05)


def s_capacity(c, k, tg, b):
    A.sunset_sky(c, tg)
    V.sea(c, 960, tg, '#3a0ca3', '#10002b', d=1.0, glint='#ffd166')
    E.cam(c, 1.0)
    V.lng_carrier(c, 540, 1120, 0.8, tg)
    v = lerp(22, 30, smooth((k - 0.2) / 0.4))
    c.save(); c.translate(540, 720); rr(c, -260, -110, 520, 200, 24); V.gfill(c, '#0b132b', -110, 90, 0.2)
    T(c, f'{v:.0f}', 0, 40, 150, rgb(A.LIME), kind='tag'); c.restore()
    T(c, 'million tonnes a year', 540, 890, 52, WHITE, outline=(INK, 8))
    stamp(c, 540, 450, 'IF GAS ARRIVES', (k - 0.7) / 0.08, size=60, col='#e63946')


def s_jollof(c, k, tg, b):
    A.day_sky(c, tg, '#ffcad4', '#ffe5ec', '#fff0f3')
    E.cam(c, 1.0)
    ground_strip(c, '#b5838d', 1150)
    for q in range(3):                                              # firewood + flames
        line(c, 380 + q * 120, 1150, 460 + q * 80, 1120, 16, rgb('#6f4518'))
    fire(c, tg, 540, 1110, 1.0)
    s = lerp(0.8, 1.35, smooth((k - 0.05) / 0.35))
    c.save(); c.translate(540, 1080); c.scale(s, s)
    rr(c, -180, -220, 360, 220, 40); V.hfill(c, '#adb5bd', -180, 180)
    c.save(); c.scale(1, 0.25); c.arc(0, -880, 180, 0, 2 * math.pi); c.restore()
    V.gfill(c, '#e85d04', -260, -180, 0.2)
    c.restore()
    for q in range(3): steam(c, tg, 460 + q * 80, 720)
    bx = lerp(1200, 820, smooth((k - 0.5) / 0.3))                    # rice bag arrives (gas)
    P(c, bx + 150, 1270, 0.85, **CAST['w1'], flip=True, walk=1.0 if 0.5 < k < 0.8 else 0, mood='happy', blink=blinking(tg, 1))
    rr(c, bx - 90, 1000, 180, 160, 30); V.gfill(c, '#f8f1e5', 1000, 1160, 0.2)
    T(c, 'RICE', bx, 1080, 46, rgb('#6c584c'), kind='label')
    tag(c, 540, 470, 'BIGGER POT', back((k - 0.1) / 0.15), size=64, col=A.AMBER)


# =====================================================================================
#  Fair side, comment war, ending
# =====================================================================================
def s_dilute(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#264653'), rgb('#132a33'))
    E.cam(c, 1.0)
    f = lerp(0.30, 0.20, smooth((k - 0.25) / 0.4))
    L.pie(c, 540, 820, 300, [(f, '#e76f51', 'YOU', 0.6), (1 - f, '#2a9d8f', '', 0.6)])
    stamp(c, 540, 470, 'DILUTED', (k - 0.6) / 0.08, size=84, col='#e63946')


def s_build(c, k, tg, b):
    A.day_sky(c, tg, '#0096c7', '#48cae4', '#caf0f8')
    E.cam(c, 1.0)
    ground_strip(c, '#e9c46a', 1100)
    A.refinery_rusty(c, 620, 1100, 0.75, tg, rust=0.0, lights=0.0, crane=1.0)
    n = int(1 + 5 * smooth(k / 0.7))
    pts = [(-50, 1180)] + [(80 + i * 140, 1180) for i in range(n)]
    V.pipeline(c, pts, tg, flow='#4cc9f0', r=14, dots=False)
    tag(c, 300, 470, 'NOT BUILT YET', back((k - 0.3) / 0.15), size=56, col='#ffb3c1')


def s_quote(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#1b1030'), rgb('#07040d'))
    E.cam(c, 1.0)
    for q in range(3):                                              # stage lights
        glow(c, 200 + q * 340, 380, 140, rgb('#ffd166'), 0.25)
    glow(c, 540, 900, 380, rgb('#ffd166'), 0.25)
    ground_strip(c, '#3d2c1e', 1150)
    P(c, 540, 1180, 1.1, **CAST['spk'], mouth=talking(tg, (b.start, b.vend)) if k > 0.35 else 0.0,
      mood='happy', blink=blinking(tg, 0.7), armR=-1.6)
    V.box(c, 420, 960, 240, 200, '#6d4c41', 14)                      # podium
    line(c, 450, 960, 420, 880, 6, rgb('#adb5bd')); c.arc(418, 872, 14, 0, 2 * math.pi); c.set_source_rgb(0.15, 0.15, 0.15); c.fill()
    tag(c, 540, 470, '10 YEARS IN', back((k - 0.05) / 0.15), size=60, col=A.AMBER)


# =====================================================================================
def skit(spk, cap, say=None, **kw):
    cams = {'W1': ((320, 900, 1.2), (320, 900, 1.26)), 'W2': ((770, 900, 1.2), (770, 900, 1.26))}
    fx = kw.pop('fx', ())
    return B(spk, cap, s_skit, say, kw=kw, cam=cams[spk], fx=fx)


BEATS = [
    # -------- hook
    B('N', 'Monday, December 7. Two Nigerian oil companies made two very different moves on the same day.', s_date,
      'Monday, December the seventh. Two Nigerian oil companies made two very different moves, on the same day.',
      fx=[(0.1, 'swish', 1), (0.25, 'swish', 1), (0.4, 'swish', 1), (0.62, 'thud', 1)], shake=(0.62, 14)),
    B('N', 'In Lagos, Oando opened a share offer to raise N203.8 billion.', s_lagos,
      'In Lagos, Oando opened a share offer to raise two hundred and three point eight billion naira.',
      fx=[(0.35, 'cash', 1)]),
    B('N', 'In Libreville, Oilserv signed a deal to develop gas for Gabon.', s_libreville,
      fx=[(0.1, 'pop', 1), (0.55, 'ding', 1)]),
    B('N', 'And days later in Port Harcourt, CypherCrescent launched an oilfield company of its own.', s_ph_launch,
      fx=[(0.6, 'pop', 1), (0.62, 'pop', 0.8), (0.65, 'pop', 0.6)]),
    B('N', 'Three doors. One week.', card_scene,
      kw={'lines': [('Three doors.', WHITE), ('One week.', rgb(A.AMBER), 110)]}, card=True),
    # -------- myth vs record
    B('N', 'Myth: Nigerian oil is still run by the foreign majors.', s_barrels, kw={'stamp': 'MYTH'},
      fx=[(0.1, 'thud', 1)], shake=(0.1, 18)),
    B('N', 'Record: Wood Mackenzie says local independents now pump 27% of national output. A decade ago, it was 12%.',
      s_barrels, 'Record: Wood Mackenzie says local independents now pump twenty-seven percent of national output. '
                 'A decade ago, it was twelve.', kw={'stamp': 'RECORD'},
      fx=[(0.1, 'thud', 1), (0.65, 'ding', 1)], focus=(540, 900)),
    # -------- door 1: Oando
    B('N', 'Door one. Oando.', s_door, kw={'n': 1, 'lab': 'OANDO'}, fx=[(0.15, 'whoosh', 1)]),
    B('N', 'Its production rose 14% in the first nine months of 2026, to about 43,000 barrels of oil equivalent a day.',
      s_oando_wells, 'Its production rose fourteen percent in the first nine months of twenty twenty-six, '
                     'to about forty-three thousand barrels of oil equivalent a day.',
      fx=[(0.15, 'pop', 1), (0.65, 'ding', 1)], focus=(540, 800)),
    B('N', 'Now it wants more. So it is selling 4.07 billion new shares, at N50 each.', s_shares,
      'Now it wants more. So it is selling four point zero seven billion new shares, at fifty naira each.',
      fx=[(0.25, 'pop', 1), (0.5, 'pop', 1)]),
    B('N', 'One new share for every two you hold. The money goes to new wells, debt, and working capital.', s_bins,
      fx=[(0.3, 'cash', 0.8), (0.6, 'cash', 0.8)], focus=(540, 860)),
    B('N', "Think of it like school fees before a new term. Parents who pay keep their child's full seat. Skip it, and the seat gets smaller.",
      s_school, fx=[(0.4, 'ding', 0.8), (0.6, 'swish', 1)], focus=(480, 900)),
    B('N', 'The offer closes on January 15, 2027.', s_deadline,
      'The offer closes on January the fifteenth, twenty twenty-seven.', fx=[(0.35, 'thud', 1)]),
    # -------- door 2: Cycrest
    B('N', 'Door two. CypherCrescent.', s_door, kw={'n': 2, 'lab': 'CYPHER'}, fx=[(0.15, 'whoosh', 1)]),
    B('N', 'For ten years it built software and engineering for oil producers. More than 1,000 wells. Over 20 companies.',
      s_software, 'For ten years it built software and engineering for oil producers. More than one thousand wells. '
                  'Over twenty companies.', fx=[(0.3, 'pop', 1), (0.5, 'pop', 1)], focus=(540, 800)),
    B('N', 'Now its new subsidiary, Cycrest Energy, steps from the office into the oilfield itself.', s_walk_field,
      fx=[(0.75, 'ding', 1)]),
    B('N', 'The goal it is backing: producing crude for 10 dollars a barrel.', s_ten,
      'The goal it is backing: producing crude, for ten dollars a barrel.', fx=[(0.2, 'pop', 1)]),
    B('N', 'For scale, Wood Mackenzie puts Nigerian independents close to 15 dollars per barrel of oil equivalent.',
      s_fifteen, 'For scale, Wood Mackenzie puts Nigerian independents close to fifteen dollars, per barrel of oil equivalent.',
      fx=[(0.1, 'pop', 1), (0.35, 'pop', 1), (0.5, 'whoosh', 1)]),
    skit('W1', 'Ten dollars a barrel? Seriously?'),
    skit('W2', 'They say they will invest in high performance computing.'),
    skit('W1', 'So the computer drills the well?', m1='worried'),
    skit('W2', 'No. It helps each barrel cost less.', m2='happy', fx=[(0.95, 'rimshot', 1)]),
    # -------- door 3: gas
    B('N', 'Door three. Gas.', s_door, kw={'n': 3, 'lab': 'GAS'}, fx=[(0.15, 'whoosh', 1)]),
    B('N', "Oilserv's contract covers Gabon's Mounda block. First gas is targeted for the end of 2028.", s_map,
      "Oilserv's contract covers Gabon's Mounda block. First gas is targeted for the end of twenty twenty-eight.",
      fx=[(0.1, 'whoosh', 1), (0.6, 'ding', 1)], focus=(700, 900)),
    B('N', 'It is meant to feed six power plants around Libreville and Owendo. Three running, three being built, 795 megawatts.',
      s_plants, 'It is meant to feed six power plants around Libreville and Owendo. Three running, three being built. '
                'Seven hundred and ninety-five megawatts.', fx=[(0.3, 'pop', 1)], focus=(540, 800)),
    B('N', 'For a family in Libreville, the customer here, that is about keeping the lights on.', s_blackout,
      fx=[(0.45, 'buzz', 0.6), (0.7, 'ding', 1)]),
    B('N', 'Back home, Nigeria makes about 7.5 billion cubic feet of gas a day. The target is 10 by 2027.', s_gauge,
      'Back home, Nigeria makes about seven point five billion cubic feet of gas a day. The target is ten, by twenty twenty-seven.',
      fx=[(0.5, 'thud', 1)], focus=(540, 800)),
    B('N', "Two big pieces are due in 2027: TotalEnergies' Ubeta gas field, and Train 7 at Nigeria LNG on Bonny Island.",
      s_bonny, "Two big pieces are due in twenty twenty-seven. TotalEnergies' Ubeta gas field, and Train Seven, "
               "at Nigeria L N G, on Bonny Island.", fx=[(0.1, 'pop', 1), (0.45, 'pop', 1)], focus=(540, 800)),
    B('N', 'Train 7 lifts capacity from 22 to about 30 million tonnes a year. If the gas arrives.', s_capacity,
      'Train Seven lifts capacity from twenty-two, to about thirty million tonnes a year. If the gas arrives.',
      fx=[(0.3, 'tick', 1), (0.7, 'thud', 1)], shake=(0.7, 14)),
    B('N', 'Like a bigger jollof pot for the party. Lovely, but only if someone brings enough rice.', s_jollof,
      fx=[(0.1, 'pop', 1), (0.55, 'whoosh', 1)]),
    # -------- fairness
    B('N', 'Now the fair worry. Shareholders who skip the Oando offer get diluted.', s_dilute,
      fx=[(0.6, 'thud', 1)]),
    B('N', 'Ten dollars is a long way below today. And Mounda still needs plants and pipes built first.', s_build,
      fx=[(0.3, 'pop', 1)]),
    B('N', 'So, where should local oil money go first? A, more wells at home. B, cheaper barrels. Or C, gas across Africa.',
      comment_war_scene,
      kw={'q': ['Local oil money:', 'where first?'],
          'opts': [('A', 'More wells at home', A.LIME), ('B', 'Cheaper barrels', '#ffd166'), ('C', 'Gas across Africa', '#ffb3c1')]},
      fx=[(0.0, 'thud', 1), (0.25, 'pop', 1), (0.4, 'pop', 1), (0.55, 'pop', 1)]),
    # -------- ending: quiet human detail
    B('N', "At the Cycrest launch, CypherCrescent's ThankGod Egbe said: \"It can be done. We can build world-class technology in Nigeria.\"",
      s_quote, "At the Cycrest launch, CypherCrescent's ThankGod Egbe said: It can be done. We can build world-class "
               "technology, in Nigeria.", cam=((540, 860, 1.0), (540, 840, 1.08)), focus=(540, 820)),
    B('N', 'Next: why Train 7 is waiting on one gas field.', end_card_scene,
      'Next: why Train Seven is waiting on one gas field.',
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ('Why Train 7 waits', WHITE, 92),
                    ('on one gas field.', rgb(A.AMBER), 92)],
          'src': 'As of 11 Dec 2026: ThisDay, The Sun, Nairametrics, Wood Mackenzie, NLNG'},
      hold=1.4),
]


def cover(c):
    c.identity_matrix(); E.CAM[:] = [540, 960, 1.0, 0, 0]
    V.sky(c, '#023e8a', '#0096c7', '#ffd166', 1.0); E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 1150), (540 + math.cos(a) * 1500, 1150 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 1150 + math.sin(a + 0.12) * 1500)]); fill(c, (1, 1, 1), 0.12)
    glow(c, 270, 1250, 380, rgb('#ffd166'), 0.5)
    A.wellhead(c, 270, 1700, 1.3, 1.3, open_=1.0)
    A.barrel(c, 160, 1790, 1.3, col=GREEN)
    c.save(); c.translate(330, 1150); c.rotate(-0.15)
    rr(c, -150, -80, 300, 160, 20); V.gfill(c, '#80ffdb', -80, 80, 0.2); text(c, '$10', 10, 40, 120, INK); c.restore()
    person(c, 800, 2080, 3.0, **CAST['eng'], mood='shocked')
    T(c, '3 BIG MOVES', 540, 470, 150, WHITE, outline=(INK, 18), kind=None)
    T(c, '$10 OIL?', 540, 660, 180, rgb('#fff275'), outline=(INK, 20), kind=None)
    V.bloom(c.get_target(), 0.35)


EP = Episode(NAME, 'Nigerian Oil Firms Just Made 3 Big Moves', BEATS, VOICES, rate='+4%', mood='mystery',
             seed=28140424 % 1000, bpm=88, thumb=cover)
EP.post = lambda surf: V.bloom(surf, 0.35)
EP.vig = 0.28

if __name__ == '__main__':
    L.main(EP, __file__)
