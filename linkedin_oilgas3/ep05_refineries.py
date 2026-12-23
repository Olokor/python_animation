"""
EP05 - Warri and Port Harcourt refineries: one more restart? (9:16, acted, vivid)
FINGERPRINT 736245559: entry = a number ($1.5B) | lens = the outsider | chronological |
comparisons = sports, farming | skit = nosy neighbours | ending = quiet human detail

Sources (as of 10 Dec 2026): NNPC statement 4 Dec 2026 via Vanguard, Premium Times, Rio Times
(collaboration agreement signed in Jiaxing, China with Capitol International (Sanjiang Chemical)
and New Future Investment Service; equity + technical + operating expertise; project finance
repaid from future income; skills transfer; 2.4 MTPA methanol plant by Dec 2030; update in Q1 2027;
no restart date; Port Harcourt older plant restarted 2024; maintenance shutdown from 24 May 2025;
Ojulari quote). $1.5B Port Harcourt rehabilitation approved by Nigeria's Federal Executive Council,
March 2021.

Run:  python ep05_refineries.py check   then   python ep05_refineries.py all
"""
import math
import lib as L
from lib import *
import vivid as V
import acts as A

NAME = 'ep05_refineries'
VOICES = {'N': 'en-US-AndrewMultilingualNeural',
          'NB1': 'en-US-AvaMultilingualNeural',       # nosy neighbour 1
          'NB2': 'en-US-BrianMultilingualNeural'}     # nosy neighbour 2

CAST = {
    'nb1': dict(skin='#8d5a3b', shirt='#9d4edd', pants='#3d405b', hair='#120c08', style='bun', glasses=True),
    'nb2': dict(skin='#5e3a26', shirt='#ffb703', pants='#2b2b33', hair='#120c08', style='bald', beard='stubble'),
    'op':  dict(skin='#7a4b33', shirt='#2a9d8f', pants='#264653', hair='#120c08', style='short', hat='hardhat'),
    'trainer': dict(skin='#f1c27d', shirt='#e76f51', pants='#264653', hair='#4a3b2a', style='short', hat='hardhat', glasses=True),
    'exec': dict(skin='#6e4630', jacket='#1d3557', shirt='#f1faee', tie='#2a9d8f', hair='#120c08', style='short'),
    'exec2': dict(skin='#f1c27d', jacket='#2b2d42', shirt='#f1faee', tie='#e63946', hair='#120c08', style='slick'),
    'coach': dict(skin='#7a4b33', jacket='#e63946', shirt='#f1faee', hair='#120c08', style='short', hat='cap'),
    'farmer': dict(skin='#6e4630', shirt='#ffd166', pants='#4a3b2a', hair='#120c08', style='short', hat='cowboy'),
}

# =====================================================================================
def s_refinery(c, k, tg, b):
    mode = b.kw.get('mode', 'rust')
    (A.night_sky if mode == 'off' else A.sunset_sky)(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#5c4d3c', 1150, 1500, 0.1, outline=False)
    lights = {'rust': 0.0, 'on': smooth((k - 0.2) / 0.3), 'off': 1 - smooth((k - 0.2) / 0.3)}[mode]
    A.refinery_rusty(c, 600, 1150, 0.95, tg, rust=1.0, lights=lights, crane=b.kw.get('crane', 0.0))
    if b.kw.get('money'):
        kk = back((k - 0.25) / 0.2)
        if kk > 0.02:
            c.save(); c.translate(230, 1130); c.scale(kk, kk)
            c.arc(0, -90, 110, 0, 2 * math.pi); V.gfill(c, '#7bc47f', -200, 20, 0.25)
            text(c, '$1.5B', 0, -70, 72, INK); c.restore(); L.reg(c, 120, 930, 220, 220, 'tag')
    if b.kw.get('stamp'): stamp(c, 760, 600, b.kw['stamp'], (k - 0.45) / 0.08, size=96)
    if b.kw.get('label'): top_label(c, b.kw['label'], lab_alpha(k, b.dur))
    if b.kw.get('year'): tag(c, 760 if not b.kw.get('stamp') else 260, 470, b.kw['year'], back((k - 0.1) / 0.15), size=66, col=A.AMBER)

def s_football(c, k, tg, b):
    A.day_sky(c, tg, '#023e8a', '#0096c7', '#90e0ef')
    E.cam(c, 1.0)
    A.football(c, tg, k)
    # coaches keep swapping
    i = int(k * 3) % 3
    cols = ['#e63946', '#2a9d8f', '#ffb703']
    P(c, A.walk_x((k * 3) % 1, 1150, 700, 0, 0.6), 1250, 1.0, **dict(CAST['coach'], jacket=cols[i]),
      walk=1.0 if (k * 3) % 1 < 0.6 else 0, mood='worried', blink=blinking(tg, 1))
    P(c, 250, 1250, 0.9, **CAST['op'], mood='angry', blink=blinking(tg, 2))

def s_signing(c, k, tg, b):
    A.office(c, tg, wall='#f1faee')
    E.cam(c, 1.0)
    A.signing_table(c, tg, k)
    P(c, 300, 960, 0.95, **CAST['exec'], armR=-1.4, blink=blinking(tg, 0.5), mood='happy')
    P(c, 780, 960, 0.95, **CAST['exec2'], flip=True, armR=-1.4, blink=blinking(tg, 1.5), mood='happy')
    T(c, 'NNPC', 300, 1120, 52, WHITE, outline=(INK, 8))
    T(c, 'CONSORTIUM', 780, 1120, 52, WHITE, outline=(INK, 8))
    top_label(c, 'JIAXING, CHINA, 4 DEC 2026', lab_alpha(k, b.dur))

def s_two(c, k, tg, b):
    A.sunset_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#5c4d3c', 1150, 1500, 0.1, outline=False)
    A.refinery_rusty(c, 280, 1150, 0.5, tg, rust=0.8)
    A.refinery_rusty(c, 820, 1150, 0.5, tg, rust=0.8)
    tag(c, 280, 650, 'WARRI', back((k - 0.1) / 0.15), size=62)
    tag(c, 800, 560, 'PORT HARCOURT', back((k - 0.35) / 0.15), size=56)

def s_handover(c, k, tg, b):
    A.office(c, tg, wall='#e9f5db')
    E.cam(c, 1.0)
    P(c, 230, 1200, 1.1, **CAST['exec2'], armR=-1.2, blink=blinking(tg, 0.3), mood='happy')
    P(c, 850, 1200, 1.1, **CAST['exec'], flip=True, armR=-1.2, blink=blinking(tg, 1.3), mood='happy')
    for i, (lab, col) in enumerate((('EQUITY', '#7bc47f'), ('KNOW-HOW', '#ffb703'))):
        x = A.walk_x(k, 340, 720, 0.15 + i * 0.25, 0.55 + i * 0.25)
        y = 760 + i * 170 - 60 * math.sin(clamp((k - 0.15 - i * 0.25) / 0.4) * math.pi)
        V.box(c, x - 110, y - 60, 220, 110, col, 16); text(c, lab, x, y + 15, 52, INK)

def s_farm(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 1.0)
    A.farm(c, tg, k, grown=smooth((k - 0.1) / 0.6))
    P(c, A.walk_x(k, 120, 780, 0.5, 0.9), 1260, 0.95, **CAST['farmer'], walk=A.walking(k, 0.5, 0.9), mood='happy',
      armR=-1.0, blink=blinking(tg, 1))
    c.save(); c.translate(900, 1100); V.box(c, -70, -60, 140, 110, '#e9c46a', 20); text(c, 'LOAN', 0, 10, 46, INK); c.restore()
    if k > 0.85: stamp(c, 900, 700, 'PAID', (k - 0.85) / 0.08, size=72, col='#2a9d8f')

def s_training(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#5c4d3c', 1150, 1500, 0.1, outline=False)
    A.refinery_rusty(c, 720, 1000, 0.55, tg, rust=0.3, lights=1.0)
    V.box(c, 80, 420, 420, 260, '#1b4332', 14)
    T(c, 'CONTROL PANEL', 290, 500, 46, WHITE)
    for q in range(4): line(c, 120, 560 + q * 28, 120 + 340 * abs(math.sin(tg + q)), 560 + q * 28, 6, rgb(A.LIME))
    P(c, 200, 1270, 0.95, **CAST['trainer'], armR=2.2, blink=blinking(tg, 0.6), mood='happy')
    for i in range(3):
        P(c, 420 + i * 200, 1280, 0.8, **CAST['op'], blink=blinking(tg, i + 1), mood='happy', armR=-1.0 if i == 1 else -0.2)

def s_fence(c, k, tg, b):
    A.sunset_sky(c, tg)
    E.cam(c, 0.8); A.refinery_rusty(c, 540, 1000, 0.4, tg, rust=1.0)
    E.cam(c, 1.0)
    c.rectangle(-700, 1000, W + 1400, 900); V.gfill(c, '#8ab17d', 1000, 1400, 0.1, outline=False)
    P(c, 260, 1240, 1.15, **CAST['nb1'], mouth=b.talk(tg, 'NB1'), blink=blinking(tg, 0.3), mood=b.kw.get('m1', 'neutral'),
      armR=-1.0 if b.spk == 'NB1' else -0.2)
    P(c, 820, 1240, 1.15, **CAST['nb2'], flip=True, mouth=b.talk(tg, 'NB2'), blink=blinking(tg, 1.7),
      mood=b.kw.get('m2', 'neutral'))
    for i in range(12):
        x = -40 + i * 100
        rr(c, x, 1010, 60, 260, 8); V.gfill(c, '#e9d8a6', 1010, 1270, 0.1, lw=2)
    line(c, -100, 1090, W + 100, 1090, 14); line(c, -100, 1090, W + 100, 1090, 7, rgb('#e9d8a6'))

def s_methanol(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#6c757d', 1150, 1500, 0.1, outline=False)
    for i in range(4):
        hh = 420 * smooth((k - 0.05 - i * 0.1) / 0.4)
        x = 170 + i * 240
        rr(c, x - 80, 1150 - hh, 160, hh, 70); V.hfill(c, '#e9ecef', x - 80, x + 80)
    tag(c, 540, 470, '2.4M tonnes/yr', back((k - 0.3) / 0.15), size=66, col=A.AMBER)
    calendar(c, 870, 1270 - 520, 'DEC', '2030', 0.8)

def s_waiting(c, k, tg, b):
    A.office(c, tg, wall='#ffe8d6')
    E.cam(c, 1.0)
    calendar(c, 540, 600, 'Q1', '2027', 1.6)
    stamp(c, 820, 470, '?', (k - 0.35) / 0.08, size=110, col='#d62f2f')
    P(c, 250, 1200, 1.0, **CAST['nb2'], mood='worried', blink=blinking(tg, 1), armR=1.2)
    P(c, 850, 1200, 1.0, **CAST['nb1'], flip=True, mood='worried', blink=blinking(tg, 2))

def s_hardhat(c, k, tg, b):
    E.cam(c, 0.8)
    V.sky(c, '#3d2c1e', '#6f4518', '#99582a', 0.8)
    glow(c, 820, 520, 500, rgb('#ffb703'), 0.4)                    # evening window light
    E.cam(c, 1.0)
    V.box(c, 140, 800, 800, 40, '#8d6e63', 6)                       # shelf
    c.save(); c.translate(540, 790)                                 # old hard hat
    c.arc(0, 0, 110, math.pi, 2 * math.pi); c.close_path(); V.gfill(c, '#f2b632', -110, 0, 0.25)
    rr(c, -140, -12, 280, 22, 10); V.gfill(c, '#e0a21f', -12, 10, 0.2)
    text(c, 'PHRC', 0, -40, 40, INK); c.restore()
    for i in range(30):                                             # dust in the light
        ph = (tg * 0.1 + i / 30) % 1
        c.arc(400 + (i * 37) % 400, 700 - ph * 300, 3, 0, 2 * math.pi); c.set_source_rgba(1, 0.9, 0.6, 0.6 * (1 - ph)); c.fill()
    c.save(); c.identity_matrix()
    T(c, 'Bayo Ojulari, NNPC Group CEO', 540, 1000, 50, rgb(A.AMBER), outline=(INK, 8))
    c.restore()

# =====================================================================================
def nb(spk, cap, say=None, **kw):
    cams = {'NB1': ((300, 860, 1.25), (300, 860, 1.31)), 'NB2': ((780, 860, 1.25), (780, 860, 1.31))}
    fx = kw.pop('fx', ())
    return B(spk, cap, s_fence, say, kw=kw, cam=cams[spk], fx=fx)

BEATS = [
    B('N', '1.5 billion dollars.', s_refinery, 'One point five billion dollars.',
      kw={'money': True, 'label': 'PORT HARCOURT'}, fx=[(0.25, 'cash', 1), (0.3, 'thud', 1)], shake=(0.3, 14)),
    B('N', 'That is what Nigeria approved in 2021 to fix just one refinery: Port Harcourt.', s_refinery,
      'That is what Nigeria approved in twenty twenty-one, to fix just one refinery. Port Harcourt.',
      kw={'money': True, 'year': '2021'}, fx=[(0.1, 'pop', 1)]),
    B('N', 'Its older plant restarted in 2024.', s_refinery, 'Its older plant restarted in twenty twenty-four.',
      kw={'mode': 'on', 'year': '2024'}, fx=[(0.25, 'ding', 1)]),
    B('N', 'By May 2025, it was shut again for maintenance.', s_refinery,
      'By May twenty twenty-five, it was shut again, for maintenance.', kw={'mode': 'off', 'stamp': 'SHUT', 'year': 'MAY 2025'},
      fx=[(0.45, 'thud', 1)], shake=(0.45, 20)),
    B('N', 'Restart. Shutdown. Repeat?', card_scene,
      kw={'lines': [('Restart.', WHITE), ('Shutdown.', WHITE), ('Repeat?', rgb(A.AMBER))]}, card=True),
    B('N', 'Like a football team that changes coaches every season and still loses at home.', s_football,
      fx=[(0.3, 'whoosh', 0.8), (0.65, 'whoosh', 0.8)]),
    B('N', 'Now a new attempt. On December 4, NNPC signed with a Chinese-led consortium.', s_signing,
      'Now, a new attempt. On December fourth, N N P C signed with a Chinese-led consortium.',
      fx=[(0.4, 'ding', 1)]),
    B('N', 'The deal covers two refineries: Warri and Port Harcourt.', s_two, fx=[(0.1, 'pop', 1), (0.35, 'pop', 1)]),
    B('N', 'This time the partners bring equity, plus technical and operating know-how.', s_handover,
      fx=[(0.2, 'swish', 1), (0.45, 'swish', 1)]),
    B('N', 'Loans get repaid from future income. A farmer paying back the seed loan from the harvest.', s_farm,
      fx=[(0.85, 'thud', 1)]),
    B('N', 'And Nigerian staff are to be trained to run and maintain the plants.', s_training, fx=[(0.3, 'ding', 0.8)]),
    nb('NB1', 'They signed for the refinery again.', fx=[(0.0, 'swish', 1)]),
    nb('NB2', 'Again again?', m2='shocked'),
    nb('NB1', 'This time there is a methanol plant too.'),
    nb('NB2', 'Methanol? I just want petrol.', m2='angry', fx=[(0.95, 'rimshot', 1)]),
    B('N', 'That plant: 2.4 million tonnes of methanol a year, by December 2030.', s_methanol,
      'That plant: two point four million tonnes of methanol a year, by December twenty thirty.',
      fx=[(0.3, 'pop', 1)]),
    B('N', 'Still, no restart date yet. NNPC promises an update in early 2027.', s_waiting,
      'Still, no restart date yet. N N P C promises an update in early twenty twenty-seven.',
      fx=[(0.35, 'thud', 1)], shake=(0.35, 12)),
    B('N', 'Will Warri and Port Harcourt really run this time? A or B in the comments.', comment_war_scene,
      kw={'q': ['Will they run this time?'], 'opts': [('A', 'Yes, this time', A.LIME), ('B', 'Seeing is believing', '#ffb3c1')]},
      fx=[(0.0, 'thud', 1), (0.3, 'pop', 1), (0.45, 'pop', 1)]),
    B('N', 'NNPC\'s chief put it simply: "Nigerians have waited a long time for these refineries to return to operations."',
      s_hardhat, "N N P C's chief put it simply. Nigerians have waited a long time for these refineries to return "
                 "to operations.", cam=((540, 900, 1.0), (540, 880, 1.06))),
    B('N', "Next: Uganda's heated pipeline, and the oil that isn't there yet.", end_card_scene,
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ("Uganda's heated", WHITE, 96),
                    ('pipeline.', rgb(A.AMBER), 96)],
          'src': 'As of 10 Dec 2026: NNPC via Vanguard, Premium Times, Rio Times; FEC 2021'}, hold=1.2),
]

def cover(c):
    c.identity_matrix(); E.CAM[:] = [540, 960, 1.0, 0, 0]
    V.sky(c, '#7b2cbf', '#e63946', '#ffb703', 1.0); E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 1150), (540 + math.cos(a) * 1500, 1150 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 1150 + math.sin(a + 0.12) * 1500)]); fill(c, (1, 1, 1), 0.12)
    A.refinery_rusty(c, 330, 1500, 0.6, 1.0, rust=1.0)
    person(c, 800, 2080, 3.0, **CAST['nb1'], mood='shocked')
    T(c, '$1.5 BILLION', 540, 470, 150, rgb('#fff275'), outline=(INK, 18), kind=None)
    T(c, 'FIXED AGAIN?', 540, 650, 150, WHITE, outline=(INK, 20), kind=None)
    V.bloom(c.get_target(), 0.35)

EP = Episode(NAME, "Nigeria's Refineries - One More Restart?", BEATS, VOICES, rate='+4%', mood='sad',
             seed=736245559 % 1000, bpm=84, thumb=cover)
EP.post = lambda surf: V.bloom(surf, 0.35)
EP.vig = 0.28

if __name__ == '__main__':
    L.main(EP, __file__)
