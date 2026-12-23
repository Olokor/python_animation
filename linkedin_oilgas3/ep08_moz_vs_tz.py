"""
EP08 - Mozambique vs Tanzania: Africa's gas race (9:16, acted, vivid)
FINGERPRINT 596310919: entry = a map | lens = the skeptic | countdown (3, 2, 1) |
comparisons = wedding, garden | skit = tired night-shift staff | ending = callback image (the map)

Sources (as of 10 Dec 2026): reserves ~200 tcf (Mozambique) vs ~57 tcf (Tanzania); Tanzania defends
decade-long $42bn LNG talks as necessary for favourable terms; Mozambique producing since Oct 2022
(Club of Mozambique, 25 Nov 2026); Rovuma LNG amended plan approved by Council of Ministers 17 Nov
2026, 12 electrically driven modules, 18.6 Mtpa (Energy News Network, 4 Dec 2026); Mozambique LNG
restarted, first LNG 2029, ~$24.5bn revised (Discovery Alert, 5 Nov 2026); Mozambique LNG force
majeure after Cabo Delgado insurgent attacks (2021).

Run:  python ep08_moz_vs_tz.py check   then   python ep08_moz_vs_tz.py all
"""
import math
import lib as L
from lib import *
import vivid as V
import acts as A

NAME = 'ep08_moz_vs_tz'
VOICES = {'N': 'en-US-AndrewMultilingualNeural',
          'T1': 'en-US-BrianMultilingualNeural',
          'T2': 'en-US-EmmaMultilingualNeural'}

CAST = {
    't1': dict(skin='#5e3a26', shirt='#4361ee', pants='#14213d', hair='#120c08', style='short', hat='hardhat'),
    't2': dict(skin='#8d5a3b', shirt='#f72585', pants='#14213d', hair='#120c08', style='bob', hat='hardhat'),
    'moz': dict(skin='#6e4630', jacket='#2d6a4f', shirt='#f8f9fa', tie='#ffd166', hair='#120c08', style='short'),
    'tz': dict(skin='#5e3a26', jacket='#1d3557', shirt='#f8f9fa', tie='#e63946', hair='#120c08', style='short', glasses=True),
    'bride': dict(skin='#7a4b33', shirt='#ffffff', pants='#ffffff', hair='#120c08', style='bun'),
    'groom': dict(skin='#5e3a26', jacket='#14213d', shirt='#f8f9fa', tie='#e63946', hair='#120c08', style='short'),
    'aunt': dict(skin='#6e4630', shirt='#ff006e', pants='#3d405b', hair='#120c08', style='bun', glasses=True),
    'gardener': dict(skin='#7a4b33', shirt='#80b918', pants='#4a3b2a', hair='#120c08', style='short', hat='cowboy'),
}

def countdown(c, b, k, s):
    a = lab_alpha(k, b.dur, hold=2.6)
    if a <= 0: return
    c.save(); c.identity_matrix()
    V.glass_panel(c, 200, 315, 680, 110, 0.65 * a)
    V.neon_text(c, s, 540, 392, 74, A.AMBER, a=a, kind='label'); c.restore()

# =====================================================================================
def s_map(c, k, tg, b):
    c.identity_matrix(); E.cam(c, 1.0)
    A.east_africa(c, tg, ships=b.kw.get('ships', 0.0), tz_lights=b.kw.get('tzl', False))
    if b.kw.get('cd'): countdown(c, b, k, b.kw['cd'])

def s_reserves(c, k, tg, b):
    c.identity_matrix(); vgrad(c, 0, 0, W, H, rgb('#0b132b'), rgb('#1c2541'))
    E.cam(c, 1.0)
    for i, (lab, v, col, x) in enumerate((('MOZAMBIQUE', 200, '#95d5b2', 330), ('TANZANIA', 57, '#52b788', 780))):
        r = 230 * math.sqrt(v / 200) * smooth((k - 0.05 - i * 0.25) / 0.3)
        if r <= 1: continue
        glow(c, x, 820, r * 1.6, rgb(col), 0.25)
        c.arc(x, 820, r, 0, 2 * math.pi); V.gfill(c, col, 820 - r, 820 + r, 0.3)
        T(c, f'{v} tcf', x, 840, 70 if v > 100 else 52, INK)
        T(c, lab, x, 1130, 52, WHITE, outline=(INK, 8))
    T(c, 'gas reserves (trillion cubic feet)', 540, 470, 46, (0.8, 0.9, 1))

def s_flng(c, k, tg, b):
    A.sunset_sky(c, tg)
    V.sea(c, 980, tg, '#3a0ca3', '#10002b', d=1.0, glint='#ffd166')
    E.cam(c, 1.0)
    A.fpso(c, 330, 1060, 0.55, tg)                                  # Coral South-style floating plant
    V.lng_carrier(c, 600 + 400 * smooth(k), 1180, 0.55, tg)
    tag(c, 330, 470, 'PRODUCING SINCE 2022', back((k - 0.2) / 0.15), size=56, col=A.LIME)

def s_cabinet(c, k, tg, b):
    A.office(c, tg, wall='#e9f5db')
    E.cam(c, 1.0)
    for i, x in enumerate((180, 420, 660, 900)):
        P(c, x, 1040, 0.8, **(CAST['moz'] if i % 2 == 0 else CAST['tz']), mood='happy', blink=blinking(tg, i),
          armR=2.4 if k > 0.5 else -0.2)
    V.box(c, 360, 1030, 360, 40, '#f8f9fa', 6)
    stamp(c, 540, 520, 'APPROVED', (k - 0.4) / 0.08, size=90, col='#2a9d8f')
    top_label(c, 'MAPUTO, 17 NOV 2026', lab_alpha(k, b.dur))

def s_modules(c, k, tg, b):
    A.night_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#343a40', 1150, 1500, 0.1, outline=False)
    n = int(12 * smooth((k - 0.05) / 0.6))
    for i in range(n):
        x = 90 + (i % 6) * 180; y = 1130 - (i // 6) * 190
        V.box(c, x - 75, y - 150, 150, 150, '#adb5bd', 8)
        for q in range(3): line(c, x - 60, y - 120 + q * 40, x + 60, y - 120 + q * 40, 4, (0.3, 0.3, 0.35))
        if math.sin(tg * 9 + i * 1.7) > 0.6:                     # electric zap
            poly(c, [(x - 10, y - 200), (x + 12, y - 170), (x - 4, y - 168), (x + 14, y - 140), (x - 16, y - 172), (x - 2, y - 174)])
            c.set_source_rgb(*rgb('#4cc9f0')); c.fill(); glow(c, x, y - 170, 50, rgb('#4cc9f0'), 0.5)
    tag(c, 540, 470, '18.6 Mt / year', back((k - 0.6) / 0.15), size=70, col=A.AMBER)

def s_restart(c, k, tg, b):
    A.day_sky(c, tg)
    V.sea(c, 1000, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1060, W + 1400, 900); V.gfill(c, '#bc6c25', 1060, 1500, 0.1, outline=False)
    for i, x in enumerate((220, 420)):
        c.save(); c.translate(x, 1060); c.scale(1, 0.4); c.arc(0, -40, 110, math.pi, 2 * math.pi); c.restore()
        V.box(c, x - 110, 900, 220, 160, '#e9ecef', 8)
    A.refinery_rusty(c, 780, 1060, 0.45, tg, rust=0.0, lights=1.0, crane=1.0)
    calendar(c, 300, 600, 'FIRST LNG', '2029', 1.0)
    stamp(c, 760, 470, 'RESTARTED', (k - 0.2) / 0.08, size=70, col='#2a9d8f')

def s_meeting(c, k, tg, b):
    A.office(c, tg, wall='#f1faee')
    E.cam(c, 1.0)
    wall_clock(c, 540, 470, 90, tg * 3)
    for i, x in enumerate((180, 900)):
        P(c, x, 1180, 1.0, **(CAST['tz'] if i == 0 else CAST['moz']), flip=i == 1, mood='worried', blink=blinking(tg, i))
    A.pile_of_files(c, 540, 990, int(4 + 18 * smooth(k)))
    for q in range(4):
        c.arc(1000, 380, 20 + q * 22, math.pi / 2, math.pi); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(2); c.stroke()
    tag(c, 330, 680, '$42B LNG talks', back((k - 0.2) / 0.15), size=56, col=A.AMBER)
    if b.kw.get('terms'): stamp(c, 760, 680, 'BETTER TERMS?', (k - 0.4) / 0.08, size=52, col='#2a9d8f')

def s_wedding(c, k, tg, b):
    A.wedding(c, tg, k)
    E.cam(c, 1.0)
    # left: honeymoon couple waving from a car; right: aunties still negotiating
    V.box(c, 60, 1060, 400, 120, '#e63946', 40)
    for q in range(2):
        c.arc(140 + q * 240, 1190, 34, 0, 2 * math.pi); V.gfill(c, '#212529', 1156, 1224, 0.2)
    P(c, 180, 1080, 0.6, **CAST['bride'], mood='happy', armR=2.5, blink=blinking(tg, 0.2))
    P(c, 330, 1080, 0.6, **CAST['groom'], mood='happy', armR=2.5, blink=blinking(tg, 0.9))
    T(c, 'JUST MARRIED', 260, 1140, 40, WHITE)
    V.box(c, 620, 1030, 380, 50, '#8d5524', 10)
    A.pile_of_files(c, 810, 1020, 6)
    P(c, 640, 1250, 0.85, **CAST['aunt'], mood='angry', armR=1.6, blink=blinking(tg, 1.2))
    P(c, 960, 1250, 0.85, **CAST['tz'], flip=True, mood='worried', blink=blinking(tg, 2.3))
    tag(c, 800, 560, 'BRIDE PRICE TALKS', back((k - 0.45) / 0.15), size=46, col='#ffafcc')

def s_control(c, k, tg, b):
    A.control_room(c, tg)
    P(c, 300, 1290, 1.15, **CAST['t1'], mouth=b.talk(tg, 'T1'), blink=blinking(tg, 0.5), mood=b.kw.get('m1', 'neutral'))
    P(c, 790, 1290, 1.15, **CAST['t2'], flip=True, mouth=b.talk(tg, 'T2'), blink=blinking(tg, 2.1), mood=b.kw.get('m2', 'neutral'))
    V.box(c, 400, 1035, 46, 56, '#f8f9fa', 8); steam(c, tg, 423, 1030, 0.8)
    c.save(); c.translate(540, 470); V.glass_panel(c, -220, -60, 440, 110, 0.6, col='#3a0ca3')
    T(c, 'CARGO LOADING', 0, 22, 50, rgb(A.LIME)); c.restore()

def s_skeptic(c, k, tg, b):
    A.night_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1060, W + 1400, 900); V.gfill(c, '#3c2a21', 1060, 1500, 0.1, outline=False)
    A.refinery_rusty(c, 560, 1060, 0.55, tg, rust=0.6, lights=0.0)
    A.fence_gate(c, 80, 1000, 1180, 260, locked=True, tg=tg)
    stamp(c, 540, 470, 'FORCE MAJEURE', (k - 0.35) / 0.08, size=62, col='#d62f2f')
    countdown(c, b, k, '1: THE CATCH')

def s_garden(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 1.0)
    A.garden(c, tg, k, bloom=smooth((k - 0.2) / 0.6))
    P(c, A.walk_x(k, 900, 700, 0.0, 0.4), 1250, 0.9, **CAST['gardener'], flip=True, walk=A.walking(k, 0.0, 0.4),
      mood='worried', blink=blinking(tg, 1))

# =====================================================================================
def ops(spk, cap, say=None, **kw):
    cams = {'T1': ((320, 900, 1.22), (320, 900, 1.28)), 'T2': ((770, 900, 1.22), (770, 900, 1.28))}
    fx = kw.pop('fx', ())
    return B(spk, cap, s_control, say, kw=kw, cam=cams[spk], fx=fx)

BEATS = [
    B('N', "Two neighbours on Africa's east coast. Both sitting on huge amounts of gas.", s_map,
      kw={'cd': '3: THE GAS'}, fx=[(0.05, 'whoosh', 1)], cam=((360, 860, 1.0), (380, 860, 1.07))),
    B('N', 'Mozambique: about 200 trillion cubic feet. Tanzania: about 57.', s_reserves,
      'Mozambique: about two hundred trillion cubic feet. Tanzania: about fifty-seven.',
      fx=[(0.1, 'pop', 1), (0.4, 'pop', 1)]),
    B('N', 'Mozambique already exports. It has been producing since 2022.', s_flng,
      'Mozambique already exports. It has been producing since twenty twenty-two.', fx=[(0.2, 'ding', 1)]),
    B('N', "On November 17, Mozambique approved ExxonMobil's new plan for Rovuma LNG.", s_cabinet,
      "On November seventeenth, Mozambique approved ExxonMobil's new plan for Rovuma L N G.",
      fx=[(0.4, 'thud', 1)], shake=(0.4, 14)),
    B('N', 'Twelve electric-drive modules. 18.6 million tonnes a year.', s_modules,
      'Twelve electric-drive modules. Eighteen point six million tonnes a year.', fx=[(0.6, 'pop', 1)]),
    B('N', "And TotalEnergies' Mozambique LNG has restarted, aiming for first LNG in 2029.", s_restart,
      "And TotalEnergies' Mozambique L N G has restarted, aiming for first L N G in twenty twenty-nine.",
      fx=[(0.2, 'thud', 1)]),
    B('N', 'Tanzania? Talks on its 42 billion dollar LNG project have run for about a decade.', s_meeting,
      'Tanzania? Talks on its forty-two billion dollar L N G project have run for about a decade.',
      fx=[(0.2, 'pop', 1)]),
    B('N', 'The government says the wait is about winning better terms.', s_meeting, kw={'terms': True},
      fx=[(0.4, 'thud', 1)]),
    B('N', 'A wedding where one couple is already on honeymoon, and the other family is still negotiating the bride price.',
      s_wedding, fx=[(0.45, 'pop', 1)]),
    ops('T1', 'Another cargo loading.', fx=[(0.0, 'swish', 1)]),
    ops('T2', 'Any news from Tanzania?'),
    ops('T1', 'Still in the meeting.', m1='worried'),
    ops('T2', 'The same meeting?', m2='shocked', fx=[(0.95, 'rimshot', 1)]),
    B('N', 'The skeptic in me remembers: Mozambique LNG sat under force majeure for years after insurgent attacks.',
      s_skeptic, fx=[(0.35, 'thud', 1)], shake=(0.35, 18)),
    B('N', 'Garden rule: planting first does not guarantee the first harvest.', s_garden),
    B('N', "Who wins East Africa's gas race? Speed or patience? A or B in the comments.", comment_war_scene,
      kw={'q': ["East Africa's gas race:"], 'opts': [('A', 'Mozambique: speed', '#95d5b2'),
                                                       ('B', 'Tanzania: patience', '#52b788')]},
      fx=[(0.0, 'thud', 1), (0.3, 'pop', 1), (0.45, 'pop', 1)]),
    B('N', 'For now, only one of these coastlines has gas ships leaving.', s_map, kw={'ships': 1.0, 'tzl': True},
      cam=((560, 860, 1.0), (600, 860, 1.08))),
    B('N', 'Next: what happened in African oil and gas this month.', end_card_scene,
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ('African oil and gas', WHITE, 92),
                    ('this month.', rgb(A.AMBER), 92)],
          'src': 'As of 10 Dec 2026: Club of Mozambique, Energy News Network, Discovery Alert'}, hold=1.2),
]

def cover(c):
    c.identity_matrix(); E.CAM[:] = [540, 960, 1.0, 0, 0]
    V.sky(c, '#004b23', '#38b000', '#ccff33', 1.0); E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 1150), (540 + math.cos(a) * 1500, 1150 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 1150 + math.sin(a + 0.12) * 1500)]); fill(c, (1, 1, 1), 0.12)
    V.lng_carrier(c, 330, 1400, 0.5, 1.0)
    person(c, 800, 2080, 3.0, **CAST['tz'], mood='shocked')
    T(c, '200 vs 57', 540, 470, 170, rgb('#fff275'), outline=(INK, 20), kind=None)
    T(c, 'GAS RACE', 540, 650, 160, WHITE, outline=(INK, 18), kind=None)
    V.bloom(c.get_target(), 0.35)

EP = Episode(NAME, "Mozambique vs Tanzania - Africa's Gas Race", BEATS, VOICES, rate='+4%', mood='epic',
             seed=596310919 % 1000, bpm=94, thumb=cover)
EP.post = lambda surf: V.bloom(surf, 0.35)
EP.vig = 0.28

if __name__ == '__main__':
    L.main(EP, __file__)
