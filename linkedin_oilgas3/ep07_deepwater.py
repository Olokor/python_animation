"""
EP07 - Nigeria's deepwater comeback, and why it is slow (9:16, acted, vivid)
FINGERPRINT 153958377: entry = a sound (the FPSO hum) | lens = the insider | myth vs record |
comparisons = hospital waiting room, weather | skit = nosy neighbours | ending = the number nobody
puts on a thumbnail (about 11 years without a big deepwater decision)

Sources (as of 10 Dec 2026): Bonga FPSO ~120 km offshore in >1,000 m water, Nigeria's first
deepwater project (Reuters via CNBC Africa); Bonga North FID Dec 2024, >300 MMboe, peak 110,000 b/d,
first oil by end of decade, subsea tie-back to Bonga FPSO (Shell, JPT); first major deepwater FID in
over a decade; Egina FID ~2012-2013, first oil 2019, no major deepwater FID until Bonga North 2024
(SNEPCo via ThisDay, 3 Dec 2026); African Energy Chamber 9 Dec 2026: growth from gas and local
producers as deepwater starts late (IntelliNews); $11.50/bbl production-linked tax credit for Bonga
Southwest Aparo, more than double the standard PIA incentive (IAEOGS / Wood Mackenzie).

Run:  python ep07_deepwater.py check   then   python ep07_deepwater.py all
"""
import math
import lib as L
from lib import *
import vivid as V
import acts as A

NAME = 'ep07_deepwater'
VOICES = {'N': 'en-US-AndrewMultilingualNeural',
          'NB1': 'en-US-AvaMultilingualNeural',
          'NB2': 'en-US-BrianMultilingualNeural'}

CAST = {
    'nb1': dict(skin='#8d5a3b', shirt='#3a86ff', pants='#3d405b', hair='#120c08', style='bun', glasses=True),
    'nb2': dict(skin='#5e3a26', shirt='#06d6a0', pants='#2b2b33', hair='#120c08', style='bald', beard='stubble'),
    'pres': dict(skin='#7a4b33', jacket='#ef476f', shirt='#f8f9fa', hair='#120c08', style='bob'),
    'pat': dict(skin='#6e4630', shirt='#118ab2', pants='#073b4c', hair='#120c08', style='short'),
    'off': dict(skin='#6e4630', jacket='#073b4c', shirt='#f8f9fa', tie='#ffd166', hair='#120c08', style='short'),
}

# =====================================================================================
def s_fpso(c, k, tg, b):
    A.sunset_sky(c, tg)
    V.sea(c, 980, tg, '#023e8a', '#03045e', d=1.0, glint='#ffd166')
    E.cam(c, 1.0)
    A.fpso(c, 560, 1080, 0.85, tg, hum=b.kw.get('hum', 0.0))
    if b.kw.get('stamp'):
        stamp(c, 540, 470, b.kw['stamp'], (k - 0.1) / 0.08, size=96,
              col='#d62f2f' if b.kw['stamp'] == 'MYTH' else '#2a9d8f')
    if b.kw.get('label'): top_label(c, b.kw['label'], lab_alpha(k, b.dur))
    if b.kw.get('tag'): tag(c, 540, 470, b.kw['tag'], back((k - 0.3) / 0.15), size=62, col=A.AMBER)

def s_tieback(c, k, tg, b):
    A.sunset_sky(c, tg)
    E.cam(c, 1.0)
    A.fpso(c, 220, 600, 0.35, tg)
    A.seabed_tieback(c, tg, k=smooth((k - 0.1) / 0.6) if b.kw.get('grow') else 1.0)
    T(c, 'BONGA NORTH', 880, 1120, 46, WHITE, outline=(INK, 8))
    if b.kw.get('tags'):
        tag(c, 330, 470, '300M+ barrels', back((k - 0.2) / 0.15), size=58, col=A.LIME)
        tag(c, 770, 800, '110,000 b/d peak', back((k - 0.45) / 0.15), size=54, col=A.AMBER)

def s_timeline(c, k, tg, b):
    A.day_sky(c, tg, '#0077b6', '#48cae4', '#ade8f4')
    E.cam(c, 1.0)
    c.rectangle(-700, 1100, W + 1400, 900); V.gfill(c, '#495057', 1100, 1500, 0.1, outline=False)
    line(c, 80, 860, 1000, 860, 12, rgb('#f8f9fa'))
    pts = b.kw['pts']
    for i, (x, lab, col) in enumerate(pts):
        kk = back((k - 0.1 - i * 0.2) / 0.15)
        if kk <= 0.02: continue
        c.save(); c.translate(x, 860); c.scale(kk, kk)
        c.arc(0, 0, 26, 0, 2 * math.pi); V.gfill(c, col, -26, 26, 0.2)
        rr(c, -110, -150, 220, 90, 14); V.gfill(c, col, -150, -60, 0.2)
        text(c, lab, 0, -90, 50, INK); L.reg(c, -110, -150, 220, 90, 'tag'); c.restore()
    if b.kw.get('span'):
        sk = smooth((k - 0.5) / 0.3)
        x0, x1 = pts[0][0], pts[1][0]
        c.move_to(x0, 940); c.curve_to(x0, 1040, lerp(x0, x1, sk), 1040, lerp(x0, x1, sk), 940)
        c.set_source_rgb(*rgb(A.AMBER)); c.set_line_width(8); c.stroke()
        if sk > 0.95: T(c, b.kw['span'], (x0 + x1) / 2, 1080, 60, WHITE, outline=(INK, 8))
    if b.kw.get('stamp'):
        stamp(c, 540, 470, b.kw['stamp'], (k - 0.05) / 0.08, size=90, col='#2a9d8f')

def s_waiting(c, k, tg, b):
    A.waiting_room(c, tg, k)
    E.cam(c, 1.0)
    for i, x in enumerate((140, 380, 620, 860)):
        P(c, x, 1080, 0.75, **(CAST['pat'] if i % 2 else CAST['nb1']), mood='worried' if i == 2 else 'neutral',
          blink=blinking(tg, i))
    rr(c, 560, 1130, 160, 70, 10); V.gfill(c, '#f8f9fa', 1130, 1200, 0.05); text(c, 'BONGA N.', 640, 1178, 40, INK)

def s_chamber(c, k, tg, b):
    A.office(c, tg, wall='#e9f5db')
    E.cam(c, 1.0)
    P(c, 260, 1200, 1.05, **CAST['off'], armR=2.2, blink=blinking(tg, 0.4), mood='happy')
    V.box(c, 470, 440, 520, 460, '#1b4332', 16)
    T(c, 'GROWTH THIS DECADE', 730, 520, 46, WHITE)
    for i, (lab, v, col) in enumerate((('GAS', 0.9, A.LIME), ('LOCAL', 0.75, A.AMBER), ('DEEP', 0.25, '#90e0ef'))):
        kk = smooth((k - 0.1 - i * 0.12) / 0.4)
        y = 600 + i * 95
        rr(c, 620, y - 30, 330 * v * kk, 56, 14); V.gfill(c, col, y - 30, y + 26, 0.2, outline=False)
        T(c, lab, 560, y + 14, 44, WHITE)
    top_label(c, 'AFRICAN ENERGY CHAMBER, 9 DEC', lab_alpha(k, b.dur))

def s_fence(c, k, tg, b):
    A.sunset_sky(c, tg)
    V.sea(c, 960, tg, '#023e8a', '#03045e', d=0.8)
    E.cam(c, 0.8); A.fpso(c, 540, 990, 0.25, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1020, W + 1400, 900); V.gfill(c, '#e9c46a', 1020, 1400, 0.1, outline=False)
    P(c, 260, 1240, 1.15, **CAST['nb1'], mouth=b.talk(tg, 'NB1'), blink=blinking(tg, 0.3), mood=b.kw.get('m1', 'neutral'),
      armR=-1.0 if b.spk == 'NB1' else -0.2)
    P(c, 820, 1240, 1.15, **CAST['nb2'], flip=True, mouth=b.talk(tg, 'NB2'), blink=blinking(tg, 1.7),
      mood=b.kw.get('m2', 'neutral'))
    for i in range(12):
        x = -40 + i * 100
        rr(c, x, 1050, 60, 240, 8); V.gfill(c, '#8ecae6', 1050, 1290, 0.1, lw=2)
    line(c, -100, 1120, W + 100, 1120, 14); line(c, -100, 1120, W + 100, 1120, 7, rgb('#8ecae6'))

def s_credit(c, k, tg, b):
    A.office(c, tg, wall='#fefae0')
    E.cam(c, 1.0)
    s = 0.6 + 0.6 * smooth((k - 0.1) / 0.5) * (2 if b.kw.get('double') else 1) / (2 if b.kw.get('double') else 1)
    c.save(); c.translate(540, 650); c.rotate(-0.05); c.scale(s, s)
    rr(c, -300, -120, 600, 240, 24); V.gfill(c, '#b7e4c7', -120, 120, 0.2)
    text(c, 'TAX CREDIT', 0, -50, 54, INK)
    text(c, '$11.50 / bbl', 0, 60, 96, rgb('#1b4332')); L.reg(c, -300, -120, 600, 240, 'tag'); c.restore()
    if b.kw.get('double'):
        stamp(c, 800, 900, '2x', (k - 0.4) / 0.08, size=110, col='#2a9d8f')
    T(c, 'BONGA SOUTHWEST APARO', 540, 1100, 54, WHITE, outline=(INK, 8))

def s_weather(c, k, tg, b):
    A.weather_board(c, tg, k)
    E.cam(c, 1.0)
    P(c, 880, 1300, 1.0, **CAST['pres'], armL=2.0, flip=True, mood='happy', blink=blinking(tg, 1))

def s_eleven(c, k, tg, b):
    A.night_sky(c, tg)
    V.sea(c, 1000, tg, '#03045e', '#020122', d=1.0)
    E.cam(c, 1.0)
    for i in range(11):
        kk = back((k - 0.05 - i * 0.05) / 0.1)
        if kk <= 0.02: continue
        x = 140 + (i % 6) * 160; y = 560 + (i // 6) * 190
        c.save(); c.translate(x, y); c.scale(kk, kk)
        calendar(c, 0, 0, 'YEAR', str(2013 + i), 0.55); c.restore()
    T(c, '11', 540, 1000, 200, rgb(A.AMBER), outline=(INK, 14))

# =====================================================================================
def nb(spk, cap, say=None, **kw):
    cams = {'NB1': ((300, 860, 1.25), (300, 860, 1.31)), 'NB2': ((780, 860, 1.25), (780, 860, 1.31))}
    fx = kw.pop('fx', ())
    return B(spk, cap, s_fence, say, kw=kw, cam=cams[spk], fx=fx)

BEATS = [
    B('N', 'Listen. That hum is a floating oil platform, 120 kilometres off Nigeria, over a kilometre of water below it.',
      s_fpso, 'Listen. That hum is a floating oil platform, a hundred and twenty kilometres off Nigeria, with over a '
              'kilometre of water below it.', kw={'hum': 1.0, 'label': 'OFFSHORE NIGERIA'},
      fx=[(0.0, 'buzz', 1.2), (0.3, 'buzz', 1.0)], focus=(560, 900)),
    B('N', "This is Bonga, Nigeria's first deepwater oil project.", s_fpso, kw={'tag': 'BONGA FPSO'}, fx=[(0.3, 'pop', 1)]),
    B('N', 'Now a new field will plug into it on the seabed: Bonga North.', s_tieback, kw={'grow': True},
      fx=[(0.2, 'whoosh', 1), (0.7, 'ding', 1)]),
    B('N', 'Over 300 million barrels, peaking at 110,000 barrels a day.', s_tieback,
      'Over three hundred million barrels, peaking at a hundred and ten thousand barrels a day.', kw={'tags': True},
      fx=[(0.2, 'pop', 1), (0.45, 'pop', 1)]),
    B('N', 'The first big deepwater yes in over a decade.', card_scene,
      kw={'lines': [('First big deepwater yes', WHITE, 88), ('in over a decade.', rgb(A.AMBER))]}, card=True),
    B('N', "Myth: deep water will lift Nigeria's output soon.", s_fpso, kw={'stamp': 'MYTH'},
      fx=[(0.1, 'thud', 1)], shake=(0.1, 20)),
    B('N', 'Record: the last big one, Egina, took six to seven years from decision to first oil.', s_timeline,
      kw={'pts': [(250, '2012/13', '#90e0ef'), (830, '2019', A.LIME)], 'span': '6-7 years', 'stamp': 'RECORD'},
      fx=[(0.05, 'thud', 1), (0.3, 'pop', 1), (0.5, 'pop', 1)]),
    B('N', "Bonga North's decision came in 2024. First oil is expected by the end of the decade.", s_timeline,
      "Bonga North's decision came in twenty twenty-four. First oil is expected by the end of the decade.",
      kw={'pts': [(250, '2024', '#90e0ef'), (830, '~2030', A.AMBER)], 'span': 'waiting...'},
      fx=[(0.3, 'pop', 1), (0.5, 'pop', 1)]),
    B('N', 'Hospital waiting room logic: you are registered, but your number has not been called.', s_waiting,
      fx=[(0.5, 'ding', 1)]),
    B('N', "So the African Energy Chamber says this decade's growth will lean on gas and local producers.", s_chamber,
      fx=[(0.2, 'pop', 0.8), (0.35, 'pop', 0.8)]),
    nb('NB1', 'They are going deep offshore again.', fx=[(0.0, 'swish', 1)]),
    nb('NB2', 'How deep?'),
    nb('NB1', 'More than a kilometre of water.', m1='happy'),
    nb('NB2', 'Wake me up in 2030.', 'Wake me up in twenty thirty.', m2='worried', fx=[(0.95, 'rimshot', 1)]),
    B('N', 'To push the next project, the government approved a tax credit of $11.50 a barrel for Bonga Southwest Aparo.',
      s_credit, 'To push the next project, the government approved a tax credit of eleven dollars fifty a barrel, '
                'for Bonga Southwest Aparo.', fx=[(0.2, 'cash', 1)]),
    B('N', "That is more than double the standard incentive.", s_credit, kw={'double': True},
      fx=[(0.4, 'thud', 1)], shake=(0.4, 14)),
    B('N', 'Weather report: gas showers now. Deepwater sunshine later.', s_weather, fx=[(0.3, 'ding', 0.8)]),
    B('N', 'Where should Nigeria bet first: deep water, or gas? A or B in the comments.', comment_war_scene,
      kw={'q': ['Bet first on:'], 'opts': [('A', 'Deep water', '#90e0ef'), ('B', 'Gas', A.LIME)]},
      fx=[(0.0, 'thud', 1), (0.3, 'pop', 1), (0.45, 'pop', 1)]),
    B('N', 'The number nobody prints: about 11. The years Nigeria went without a big deepwater decision.', s_eleven,
      'The number nobody prints: about eleven. The years Nigeria went without a big deepwater decision.',
      fx=[(0.1, 'tick', 1), (0.6, 'thud', 1)], cam=((540, 860, 1.0), (540, 840, 1.06))),
    B('N', "Next: Mozambique versus Tanzania, Africa's gas race.", end_card_scene,
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ('Mozambique vs', WHITE, 100),
                    ('Tanzania.', rgb(A.AMBER), 100)],
          'src': 'As of 10 Dec 2026: Shell, SNEPCo via ThisDay, AEC via IntelliNews, Wood Mackenzie'}, hold=1.2),
]

def cover(c):
    c.identity_matrix(); E.CAM[:] = [540, 960, 1.0, 0, 0]
    V.sky(c, '#03045e', '#0077b6', '#00b4d8', 1.0); E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 1150), (540 + math.cos(a) * 1500, 1150 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 1150 + math.sin(a + 0.12) * 1500)]); fill(c, (1, 1, 1), 0.1)
    A.fpso(c, 330, 1400, 0.5, 1.0)
    person(c, 800, 2080, 3.0, **CAST['nb2'], mood='shocked')
    T(c, '11 YEARS', 540, 470, 170, rgb('#fff275'), outline=(INK, 20), kind=None)
    T(c, 'NO DEEP OIL?', 540, 650, 140, WHITE, outline=(INK, 18), kind=None)
    V.bloom(c.get_target(), 0.35)

EP = Episode(NAME, "Nigeria's Deepwater Comeback - Why It Is Slow", BEATS, VOICES, rate='+4%', mood='epic',
             seed=153958377 % 1000, bpm=80, thumb=cover)
EP.post = lambda surf: V.bloom(surf, 0.35)
EP.vig = 0.28

if __name__ == '__main__':
    L.main(EP, __file__)
