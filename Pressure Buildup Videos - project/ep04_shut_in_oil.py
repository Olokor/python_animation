# Example episode. Copy into a project folder next to engine.py, lib.py, vivid.py and acts.py.
"""
EP04 - Nigeria's shut-in oil: 788,000 barrels a day, sitting still (9:16, acted, vivid)
FINGERPRINT 615777347: entry = a document (the regulator's speech) | lens = the outsider |
myth vs record | comparisons = market, family dinner | skit = dry office workers | ending = open question

Sources (as of 10 Dec 2026): NUPRC address at the TBIC 2026 summit, Lagos, 1 Dec (via ThisDay /
allAfrica): more than 788,000 b/d shut in; output 1.38M b/d (2022) -> 1.78M b/d year to date;
targets 2M b/d by 2027, 3M by 2030; two engines (restore shut-in output; deepwater + new licences,
nine deepwater projects ~1M b/d in 4-5 years); 598 well re-entries + 147 new wells approved by
Oct 2026; 101 rigs in country, 47 active.
Note: the article says both "63 fields" and "63 operators", so the count is left out.

Run:  python ep04_shut_in_oil.py check   then   python ep04_shut_in_oil.py all
"""
import math
import lib as L
from lib import *
import vivid as V
import acts as A

NAME = 'ep04_shut_in_oil'
VOICES = {'N': 'en-US-AndrewMultilingualNeural',
          'W1': 'en-US-BrianMultilingualNeural',     # office worker 1
          'W2': 'en-US-EmmaMultilingualNeural'}      # office worker 2

CAST = {
    'op':  dict(skin='#7a4b33', shirt='#f77f00', pants='#264653', hair='#120c08', style='short', hat='hardhat'),
    'op2': dict(skin='#5e3a26', shirt='#f77f00', pants='#264653', hair='#120c08', style='bald', hat='hardhat'),
    'w1':  dict(skin='#8d5a3b', jacket='#264653', shirt='#e9ecef', tie='#e76f51', hair='#120c08', style='short', glasses=True),
    'w2':  dict(skin='#6e4630', jacket='#6d597a', shirt='#f8f9fa', hair='#120c08', style='bun'),
    'trader': dict(skin='#7a4b33', shirt='#2a9d8f', pants='#3d405b', hair='#120c08', style='bob'),
    'fam': dict(skin='#8d5a3b', shirt='#e76f51', pants='#3d405b', hair='#120c08', style='curly'),
}

# =====================================================================================
def s_speech(c, k, tg, b):
    A.office(c, tg)
    A.podium_doc(c, tg, k, ['Output up to 1.78M b/d', 'More than 788,000 b/d', 'shut in today', 'Target: 3M b/d by 2030'],
                 hi=1 if b.kw.get('hi', True) else -1)
    top_label(c, 'LAGOS, 1 DEC 2026', lab_alpha(k, b.dur))

def s_locked_field(c, k, tg, b):
    A.day_sky(c, tg)
    A.delta_ground(c, tg)
    E.cam(c, 1.0)
    A.fence_gate(c, 80, 1000, 1180, 300, locked=True, tg=tg)
    for i, x in enumerate((240, 540, 840)):
        A.wellhead(c, x, 1150, 0.75, tg, locked=True)
    n = int(14 * smooth(k / 0.7))
    for i in range(n):
        A.barrel(c, 120 + (i % 7) * 140, 1290 + (i // 7) * 40, 0.55, col=['#1d3557', '#e63946', '#2a9d8f'][i % 3])
    tag(c, 540, 470, '788,000 b/d', back((k - 0.3) / 0.15), size=74, col=A.AMBER)
    if b.kw.get('stamp'): stamp(c, 540, 680, b.kw['stamp'], (k - 0.35) / 0.08, size=100,
                                col='#d62f2f' if b.kw['stamp'] == 'MYTH' else '#2a9d8f')

def s_reservoir(c, k, tg, b):
    A.day_sky(c, tg)
    E.cam(c, 1.0)
    A.reservoir(c, tg, flow=b.kw.get('flow', 0.0), valve_open=b.kw.get('turn', 0.0) * smooth(k))
    if b.kw.get('flow', 0) == 0:
        stamp(c, 820, 520, 'CLOSED', (k - 0.4) / 0.08, size=70, col='#d62f2f')
    P(c, 360, 690, 0.7, **CAST['op'], armR=2.0 if b.kw.get('turn') else -0.2, mood='happy' if b.kw.get('flow') else 'neutral',
      blink=blinking(tg, 0.4))

def s_myth_growth(c, k, tg, b):
    A.day_sky(c, tg, '#0077b6', '#48cae4', '#ade8f4')
    E.cam(c, 1.0)
    c.rectangle(-700, 1160, W + 1400, 900); V.gfill(c, '#6c757d', 1160, 1500, 0.1, outline=False)
    stamp(c, 330 if b.kw.get('ghost') else 540, 450, b.kw.get('stamp', 'RECORD'), (k - 0.05) / 0.08, size=84,
          col='#d62f2f' if b.kw.get('stamp') == 'MYTH' else '#2a9d8f')
    for i, (lab, v, col) in enumerate((('2022', 1.38, '#adb5bd'), ('2026', 1.78, '#2a9d8f'))):
        x = 330 + i * 420
        lvl = smooth((k - 0.15 - i * 0.15) / 0.4)
        rr(c, x - 120, 600, 240, 500, 30); V.gfill(c, '#e9ecef', 600, 1100, 0.1)
        hh = 480 * v / 2.0 * lvl
        rr(c, x - 108, 1090 - hh, 216, hh, 24); V.gfill(c, col, 1090 - hh, 1090, 0.25, outline=False)
        if lvl > 0.9: T(c, '%.2fM' % v, x, 1060 - hh, 64, WHITE, outline=(INK, 8))
        T(c, lab, x, 1160, 58, WHITE, outline=(INK, 8))
    if b.kw.get('ghost'):
        gk = smooth((k - 0.4) / 0.4)
        hh = 480 * 0.788 / 2.0 * gk
        rr(c, 642, 600 - hh, 216, hh, 24); c.set_source_rgba(1, 0.72, 0.01, 0.55); c.fill_preserve()
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(3); c.set_dash([12, 8]); c.stroke(); c.set_dash([])
        if gk > 0.8: T(c, '+788k locked', 750, 580 - hh, 52, rgb(A.AMBER), outline=(INK, 8))

def s_market(c, k, tg, b):
    A.day_sky(c, tg, '#f4a261', '#ffd6a5', '#fff1e6')
    E.cam(c, 1.0)
    c.rectangle(-700, 1180, W + 1400, 900); V.gfill(c, '#bc6c25', 1180, 1500, 0.1, outline=False)
    A.market_stall(c, tg, locked=True)
    x = A.walk_x(k, -150, 980 * 0 + 900, 0.0, 0.6)
    P(c, x, 1300, 0.95, **CAST['trader'], walk=A.walking(k, 0.0, 0.6), mood='worried' if k > 0.6 else 'neutral',
      armR=2.3 if k > 0.6 else -0.2, blink=blinking(tg, 2))

def s_office(c, k, tg, b):
    A.office(c, tg)
    A.pile_of_files(c, 540, 990, 16)
    P(c, 250, 1200, 1.1, **CAST['w1'], mouth=b.talk(tg, 'W1'), blink=blinking(tg, 0.6),
      mood=b.kw.get('m1', 'neutral'), armR=1.0 if b.spk == 'W1' else -0.2)
    P(c, 830, 1200, 1.1, **CAST['w2'], flip=True, mouth=b.talk(tg, 'W2'), blink=blinking(tg, 1.9),
      mood=b.kw.get('m2', 'neutral'), armR=1.0 if b.spk == 'W2' else -0.2)
    wall = b.kw.get('wall')
    if wall:
        c.save(); c.translate(300, 470); c.rotate(-0.04)
        rr(c, -170, -70, 340, 130, 10); V.gfill(c, '#fffcf2', -70, 60, 0.05)
        text(c, wall, 0, 20, 64, rgb('#c1121f')); L.reg(c, -170, -70, 340, 130, 'tag'); c.restore()

def s_wake(c, k, tg, b):
    A.day_sky(c, tg)
    A.delta_ground(c, tg)
    E.cam(c, 1.0)
    for i, x in enumerate((240, 540, 840)):
        on = smooth((k - 0.15 - i * 0.15) / 0.25)
        A.wellhead(c, x, 1150, 0.75, tg, open_=on, turning=on, locked=False)
    P(c, A.walk_x(k, 100, 700, 0.1, 0.7), 1300, 0.85, **CAST['op'], walk=A.walking(k, 0.1, 0.7), armR=2.2, mood='happy',
      blink=blinking(tg, 1))
    if b.kw.get('tags'):
        tag(c, 300, 470, '598 re-entries', back((k - 0.35) / 0.15), size=58, col=A.LIME)
        tag(c, 760, 600, '147 new wells', back((k - 0.55) / 0.15), size=58, col=A.AMBER)

def s_deep(c, k, tg, b):
    A.sunset_sky(c, tg)
    V.sea(c, 1000, tg, '#3a0ca3', '#10002b', d=1.0, glint='#ffd166')
    E.cam(c, 1.0)
    A.fpso(c, 1300 - 760 * smooth(k / 0.7), 1060, 0.55, tg)
    tag(c, 540, 470, '9 projects = ~1M b/d', back((k - 0.35) / 0.15), size=60, col=A.AMBER)

def s_dinner(c, k, tg, b):
    A.dinner(c, tg, k)
    E.cam(c, 1.0)
    for i, x in enumerate((130, 950)):
        P(c, x, 1240, 0.95, **(CAST['fam'] if i else CAST['trader']), flip=i == 1, mood='happy' if i == 0 else 'worried',
          blink=blinking(tg, i), armR=1.6 if i == 0 else -0.2)
    A.dinner_table(c, tg, k)

def s_rigs(c, k, tg, b):
    A.sunset_sky(c, tg)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 900); V.gfill(c, '#7f5539', 1150, 1500, 0.1, outline=False)
    A.rig_row(c, tg, n=10, active=int(round(10 * 47 / 101)) if k > 0.35 else 10)
    tag(c, 300, 470, '101 rigs', back((k - 0.1) / 0.15), size=62, col='#f8f9fa')
    tag(c, 780, 560, '47 working', back((k - 0.4) / 0.15), size=62, col=A.LIME)

# =====================================================================================
def wk(spk, cap, say=None, **kw):
    cams = {'W1': ((290, 880, 1.25), (290, 880, 1.3)), 'W2': ((800, 880, 1.25), (800, 880, 1.3))}
    fx = kw.pop('fx', ())
    return B(spk, cap, s_office, say, kw=kw, cam=cams[spk], fx=fx)

BEATS = [
    B('N', 'Lagos, December 1. One line in a regulator\'s speech stood out.', s_speech,
      "Lagos, December first. One line in a regulator's speech stood out.", fx=[(0.3, 'swish', 1)]),
    B('N', 'More than 788,000 barrels of Nigerian oil a day are shut in.', s_locked_field,
      'More than seven hundred and eighty-eight thousand barrels of Nigerian oil a day are shut in.',
      fx=[(0.3, 'thud', 1), (0.35, 'pop', 1)], shake=(0.3, 18)),
    B('N', 'Shut in. Not empty.', card_scene, kw={'lines': [('Shut in.', WHITE), ('Not empty.', rgb(A.AMBER))]}, card=True),
    B('N', 'Shut in means the oil is still down there. The wells just are not flowing.', s_reservoir,
      kw={'flow': 0.0}, fx=[(0.4, 'thud', 1)]),
    B('N', 'Myth: Nigeria is running out of oil.', s_locked_field, kw={'stamp': 'MYTH'},
      fx=[(0.35, 'thud', 1)], shake=(0.35, 22)),
    B('N', 'Record: output averaged 1.78 million barrels a day this year. Up from 1.38 million in 2022.', s_myth_growth,
      'Record: output averaged one point seven eight million barrels a day this year. Up from one point three eight '
      'million, in twenty twenty-two.', kw={'stamp': 'RECORD'}, fx=[(0.05, 'thud', 1), (0.4, 'pop', 1)]),
    B('N', 'The oil sitting still equals about 44% of what is flowing.', s_myth_growth,
      'The oil sitting still equals about forty-four percent of what is flowing.',
      kw={'stamp': 'RECORD', 'ghost': True}, fx=[(0.5, 'ding', 1)]),
    B('N', 'Picture a market stall full of rice, with a padlock on the door.', s_market, fx=[(0.62, 'thud', 1)]),
    wk('W1', 'Two million barrels a day by 2027?', 'Two million barrels a day, by twenty twenty-seven?',
       wall='2M by 2027'),
    wk('W2', 'Three million by 2030.', 'Three million, by twenty thirty.', wall='3M by 2030'),
    wk('W1', 'From where?', m1='worried', wall='3M by 2030'),
    wk('W2', 'From the barrels we already have.', m2='happy', wall='3M by 2030', fx=[(0.95, 'rimshot', 1)]),
    B('N', 'That is engine one: re-enter old wells, work them over, wake them up.', s_wake,
      fx=[(0.3, 'pop', 0.8), (0.45, 'pop', 0.8), (0.6, 'pop', 0.8)]),
    B('N', 'By October, the regulator had approved 598 well re-entries and 147 new wells.', s_wake,
      'By October, the regulator had approved five hundred and ninety-eight well re-entries, and a hundred and '
      'forty-seven new wells.', kw={'tags': True}, fx=[(0.35, 'pop', 1), (0.55, 'pop', 1)]),
    B('N', 'Engine two is deep water: nine projects that could add about a million barrels a day within five years.',
      s_deep, 'Engine two is deep water. Nine projects that could add about a million barrels a day, within five years.',
      fx=[(0.4, 'ding', 1)]),
    B('N', 'Family dinner logic: finish the pots on the fire before buying new ones.', s_dinner,
      fx=[(0.5, 'pop', 1)]),
    B('N', 'But in October, of 101 rigs in the country, only 47 were working.', s_rigs,
      'But in October, of a hundred and one rigs in the country, only forty-seven were working.',
      fx=[(0.1, 'pop', 1), (0.4, 'thud', 1)], shake=(0.4, 12)),
    B('N', "So what's really keeping Nigeria's oil locked in? Money, security, or pipelines? Tell me in the comments.",
      comment_war_scene, kw={'q': ['What keeps it locked?'], 'opts': [('A', 'Money', A.LIME), ('B', 'Security', '#ffb3c1'),
                                                                      ('C', 'Pipelines', A.AMBER)]},
      fx=[(0.0, 'thud', 1), (0.3, 'pop', 1), (0.42, 'pop', 1), (0.54, 'pop', 1)]),
    B('N', 'Next: the refineries that keep coming back.', end_card_scene,
      kw={'lines': [('NEXT ON THE FEED', (0.7, 0.75, 0.8), 54), ('The refineries that', WHITE, 92),
                    ('keep coming back.', rgb(A.AMBER), 92)],
          'src': 'As of 10 Dec 2026: NUPRC via ThisDay / allAfrica'}, hold=1.2),
]

def cover(c):
    c.identity_matrix(); E.CAM[:] = [540, 960, 1.0, 0, 0]
    V.sky(c, '#ff7b00', '#ffb700', '#ffd000', 1.0); E.cam(c, 1.0)
    for i in range(24):
        a = i / 24 * 2 * math.pi
        poly(c, [(540, 1150), (540 + math.cos(a) * 1500, 1150 + math.sin(a) * 1500),
                 (540 + math.cos(a + 0.12) * 1500, 1150 + math.sin(a + 0.12) * 1500)]); fill(c, (1, 1, 1), 0.15)
    A.wellhead(c, 290, 1500, 1.25, 1.0, locked=True)
    person(c, 800, 2080, 3.0, **CAST['trader'], mood='shocked')
    T(c, '788,000 b/d', 540, 470, 150, WHITE, outline=(INK, 18), kind=None)
    T(c, 'LOCKED?', 540, 650, 170, rgb('#fff275'), outline=(INK, 20), kind=None)
    V.bloom(c.get_target(), 0.35)

EP = Episode(NAME, "Nigeria's Oil on Pause - 788K Barrels a Day Shut In", BEATS, VOICES, rate='+4%', mood='warm', seed=615777347 % 1000,
             bpm=90, thumb=cover)
EP.post = lambda surf: V.bloom(surf, 0.35)
EP.vig = 0.28

if __name__ == '__main__':
    L.main(EP, __file__)
