"""
EP09 - Mozambique: Exxon's $30 billion decision (9:16, about 2 min)
FINGERPRINT 90951: entry = a place waiting; lens = the outsider; countdown; comparisons = a packed suitcase, a long engagement; skit = a grandmother and a kid on the beach; ending = a date.
Sources (15 Dec 2026): Club of Mozambique 14 Dec (President Chapo: signed "in January, at the latest"; nearly US$30bn; 15.2 -> 18.6 Mt a year; 25% of the gas for the home market; TotalEnergies' project stopped almost five years, now 10,000 workers);
Forbes 14 Dec citing FT (Exxon not announced; "FID is weeks away, not months", Peter Clarke; due 2031; Palma attack 2021; UN rapporteur warning; Exxon calls the environment conducive); ExxonMobil newsroom Aug 2026 (12 modules).
Engineering facts: LNG is natural gas at about -162 C, about 600 times smaller. Calculated: 18.6 Mt / about 70,000 t a cargo = about 5 ships a week.
The security beat stays sober: no people hurt, no weapons, no jokes near it.
"""
from newsets import *
from lib import B, Episode, card_scene, comment_war_scene, end_card_scene, person
NAME = 'ep09_mozambique_lng'
VOICES = {'N': 'en-US-AndrewMultilingualNeural', 'GM': 'en-US-EmmaMultilingualNeural', 'KID': 'en-US-AnaNeural'}
CAST = dict(gm=dict(skin='#6b4226', robe='#b5179e', hair='#d8d4d0', style='bun'), kid=dict(skin='#7a4b33', shirt='#ffb703', pants='#1d3557', hair='#120c08', style='curly'), ex=dict(skin='#e0ac7e', jacket='#22304a', shirt='#f8f9fa', tie='#c1121f', hair='#5a3a22', style='slick'), pr=dict(skin='#5e3a26', jacket='#2f3e46', shirt='#f8f9fa', tie='#2a9d8f', hair='#120c08', style='short'), eng=dict(skin='#7a4b33', shirt='#f77f00', pants='#264653', hair='#120c08', style='short', hat='hardhat'))
def beach(c, tg, dusk=False):
    sea_set(c, tg, dusk, 860); c.move_to(-700, 1090); c.curve_to(200, 1040, 700, 1120, W + 700, 1070); c.line_to(W + 700, 2700); c.line_to(-700, 2700); c.close_path(); V.gfill(c, '#f0cf91' if not dusk else '#a87a62', 1060, 1700, .12, outline=False)
    for x, h, s in ((70, 470, 1), (1010, 540, -1)): c.move_to(x, 1150); c.curve_to(x + 10 * s, 1150 - h * .5, x + 50 * s, 1150 - h * .8, x + 80 * s, 1150 - h); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*rgb('#8a5a3b')); c.set_line_width(24); c.stroke(); [(c.save(), c.translate(x + 80 * s, 1150 - h), c.rotate(a + .05 * math.sin(tg * 1.3 + a)), c.new_path(), c.move_to(0, 0), c.curve_to(60, -70, 140, -50, 200, 20), c.curve_to(130, -10, 60, -10, 0, 0), V.gfill(c, '#3f9a55', -60, 20, .2, lw=5), c.restore()) for a in (-2.6, -1.9, -1.2, -.4, .3)]
def s_beach(c, k, tg, b):
    beach(c, tg, b.kw.get('dusk', False)); P(c, 330, 1290, 1.3, **CAST['gm'], mouth=b.talk(tg, 'GM'), mood=b.kw.get('mg', 'neutral'), armR=b.kw.get('ag', .2), blink=bk(tg)); P(c, 760, 1290, .95, **CAST['kid'], flip=True, mouth=b.talk(tg, 'KID'), mood=b.kw.get('mk', 'neutral'), armL=b.kw.get('ak', .2), blink=bk(tg, 2)); b.kw.get('lab') and tag(c, 540, 480, b.kw['lab'], pop(tg - b.at(.4)), size=74, col=AMBER)
def s_empty(c, k, tg, b):
    beach(c, tg); u = tg - b.at(.4)
    if u > 0: PR.plate(c, 540, 1000, b.kw.get('p', '$30,000,000,000'), u, 104, '#fff3b8'); u > .4 and L.plate(c, 540, 1000, 740, 170)
def s_map(c, k, tg, b):
    V.sea(c, -700, tg, '#1d7fb5', '#0b4a75'); E.cam(c, 1.0); G = geo(760, 470, 48, 40.4, -11.5); near(c, G, [(20, 5), (41, 5), (39.2, -5), (39.4, -8), (40.4, -10.5), (40.6, -14.5), (39.8, -16.3), (36.9, -17.9), (34.9, -19.8), (35.5, -24), (32.9, -25.5), (32.8, -28), (28, -34), (20, -34)]); land(c, G, MOZ, '#57b98a'); T(c, 'MOZAMBIQUE', *G(36.6, -15.4), 66, WHITE, outline=(INK, 10), kind='label'); x, y = G(40.6, -10.9)
    pin(c, x, y, 'AFUNGI', tg - b.at(.2), -44, 64); tg > b.at(.5) and [V.lng_carrier(c, 900 + ((tg * 24 + i * 120) % 330), 620 + i * 130, .17, tg + i) for i in range(3)]
def s_yard(c, k, tg, b): lng3d(c, tg - b.start if b.kw.get('drop', True) else 99, b.dur); b.kw.get('lab') and tag(c, 540, 400, b.kw['lab'], pop(tg - b.at(b.kw.get('w', .5))), size=72, col=AMBER)
def s_case(c, k, tg, b):
    desk_room(c, tg, '#fde2c4', '#8a5f42'); sq = M.inout(clamp((tg - b.at(.45)) / .8)); r = lerp(230, 46, sq); cold = sq; c.save(); c.translate(540, 760)
    for q in range(16): a = q / 16 * TAU + tg * .4; c.new_path(); c.arc(math.cos(a) * r * .55 * (1 + .12 * math.sin(tg * 3 + q)), math.sin(a) * r * .55, r * .42, 0, TAU); c.set_source_rgba(*mix3('#ffd166', '#4cc9f0', cold), .35); c.fill()
    c.restore(); glow(c, 540, 760, r * 1.9, rgb('#4cc9f0' if cold > .5 else '#ffd166'), .5); V.box(c, 400, 1030, 280, 170, '#9c5a3c', 20); line(c, 400, 1078, 680, 1078, 7); rr(c, 500, 996, 80, 40, 12); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); tag(c, 270, 520, 'gas', pop(tg - b.at(.05)) * (1 - cold), size=80, col=AMBER) if cold < .9 else None; tag(c, 540, 520, '-162 C, 600x smaller', pop(tg - b.at(.45) - .6), size=70, col='#a8e6ff'); P(c, 880, 1290, 1.1, **CAST['eng'], armL=2.0, blink=bk(tg))
def mix3(a, b, k): return tuple(lerp(p, q, k) for p, q in zip(rgb(a), rgb(b)))
def s_ships(c, k, tg, b): sea_set(c, tg); n = 5; [V.lng_carrier(c, lerp(-300, 1400, ((tg - b.start) * .10 + i * .2) % 1), 960 + i * 62, .34 + .09 * i, tg + i) for i in range(n)]; tag(c, 540, 480, 'about 5 a week', pop(tg - b.at(.5)), size=80, col=A.LIME)
def s_sign(c, k, tg, b):
    desk_room(c, tg); V.box(c, 120, 1040, 840, 80, '#6d4c41', 12); rr(c, 440, 1012, 200, 28, 4); V.gfill(c, '#f8f9fa', 1012, 1040, .05); P(c, 300, 1330, 1.25, **CAST['pr'], mouth=.6 * abs(math.sin(tg * 9)) if b.kw.get('who') == 'pr' else 0, armR=.9, blink=bk(tg)); P(c, 780, 1330, 1.25, **CAST['ex'], flip=True, mouth=.6 * abs(math.sin(tg * 9)) if b.kw.get('who') == 'ex' else 0, blink=bk(tg, 2)); u = tg - b.at(b.kw['w'][1]); u > 0 and (PR.plate(c, b.kw['w'][2], 500, b.kw['w'][0], u, 62, '#fffdf4'), u > .4 and L.plate(c, b.kw['w'][2], 500, 420, 120))
def s_stop(c, k, tg, b):
    E.cam(c, 1); V.sky(c, '#2b3247', '#5b5a78', '#c98a78', .6); V.clouds(c, tg, 560, a=.25); V.ground(c, 1080, '#5f4a44'); A.refinery_rusty(c, 560, 1140, .85, tg, rust=.5); A.fence_gate(c, 40, 1040, 1290, 210, locked=True); cal = b.kw.get('years'); i = int(clamp((tg - b.start) / b.dur * 1.2) * 5); cal and calendar(c, 540, 470, 'YEAR', str(2021 + i), 1.15)
def s_people(c, k, tg, b):
    V.sky(c, '#3a4a6b', '#8a7a94', '#e8b48a', .6); E.cam(c, 1); V.ground(c, 980, '#8a6248'); [V.house(c, 130 + i * 205, 1000 + (i % 2) * 40, 2.3, ('#c98b5e', '#b5795a', '#d3a06c')[i % 3], .85) for i in range(5)]; [P(c, x, 1290, .95, **CAST[w], mood='worried', flip=f, blink=bk(tg, x)) for x, w, f in ((300, 'gm', False), (560, 'kid', False), (800, 'eng', True))]
def s_share(c, k, tg, b):
    beach(c, tg); L.pie(c, 540, 760, 260, [(.25, '#ffb703', '25%', .6), (.75, '#4cc9f0', '', .6)], smooth(k / .35)); T(c, 'stays home', 540, 1120, 72, WHITE, outline=(INK, 10)) if tg > b.at(.55) else None
def s_ring(c, k, tg, b):
    A.wedding(c, tg, k); E.cam(c, 1); P(c, 330, 1290, 1.3, **CAST['ex'], armR=1.2, blink=bk(tg)); P(c, 760, 1290, 1.3, **CAST['gm'], flip=True, mood='happy' if not b.kw.get('wait') else 'neutral', blink=bk(tg, 1)); c.new_path(); c.arc(545, 930, 34, 0, TAU); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*rgb('#ffd166')); c.set_line_width(11); c.stroke(); glow(c, 545, 890, 70, rgb('#fff3b0'), .7 + .3 * math.sin(tg * 5)); tag(c, 540, 560, b.kw['lab'], pop(tg - b.at(.4)), size=70, col='#ffc8dd')
def s_date(c, k, tg, b): beach(c, tg, True); i = min(2, int(k * 3.4)); top, big = (('JAN', '2027'), ('BUILD', '4 yrs'), ('FIRST', '2031'))[i]; calendar(c, 540, 700, top, big, 2.0 * (.9 + .1 * pop(tg - b.start - i * b.dur / 3.4)))
BEATS = [
    B('N', 'This beach may be about to get 30 billion dollars.', s_empty, 'This beach may be about to get thirty billion dollars.', cam=((540, 980, 1.25), (540, 960, 1.0)), fx=[(.4, 'register', .8)]),
    B('N', 'And every ship that leaves it can skip the Strait of Hormuz.', s_map, tr='push', trk=dict(dir='up'), fx=[(.2, 'pop2', .8), (.5, 'swoosh', .5)]),
    B('N', 'Not signed yet.', card_scene, kw={'lines': [('$30 billion.', WHITE), ('Not signed yet.', rgb(AMBER))]}, card=True, say='Thirty billion dollars. Not signed yet.'),
    B('N', 'The place is Afungi, in the far north of Mozambique. The company is ExxonMobil. The plan is called Rovuma LNG.', s_map, 'The place is Afungi, in the far north of Mozambique. The company is ExxonMobil. The plan is called Rovuma L N G.', tr='push', trk=dict(dir='left'), fx=[(.2, 'pop2', .7)], cam=((540, 960, 1.0), (660, 760, 1.25)), focus=(700, 700)),
    B('N', 'LNG means natural gas, made so cold that it turns to liquid. At minus 162 degrees, it shrinks about 600 times. Like packing a whole house into one suitcase.', s_case, 'L N G means natural gas, made so cold that it turns into liquid. At minus one hundred and sixty-two degrees, it shrinks about six hundred times. Like packing a whole house, into one suitcase.', tr='whip', trk=dict(dir='left'), fx=[(.45, 'down', .8), (.62, 'thunk', .8)]),
    B('N', 'Then a ship can carry it anywhere. Twelve identical units would do the freezing, side by side.', s_yard, 'Then a ship can carry it anywhere. Twelve identical units would do the freezing, side by side.', kw={'lab': '12 modules', 'w': .55}, tr='portal_in', trk=dict(rect=(400, 560, 280, 498), dur=.8), fx=[(q, 'thunk', .35) for q in (.1, .2, .3, .4, .5, .6)]),
    B('N', 'Together, 18.6 million tonnes a year. Roughly five shiploads every week.', s_ships, 'Together, eighteen point six million tonnes a year. That is roughly five shiploads, every week.', tr='push', trk=dict(dir='left'), fx=[(.3, 'gong', .4), (.5, 'pop2', .7)]),
    B('KID', 'Grandma, is it coming?', s_beach, kw={'ak': 2.1}, tr='flip', cam=((720, 1010, 1.4), (720, 1005, 1.45))),
    B('GM', "They said that before you were born.", s_beach, cam=((370, 960, 1.35), (370, 955, 1.4))),
    B('KID', "I'm five!", s_beach, kw={'mk': 'shocked'}, cam=((720, 1010, 1.45), (720, 1005, 1.5))),
    B('GM', 'Exactly.', s_beach, kw={'mg': 'happy'}, cam=((370, 960, 1.4), (370, 955, 1.45)), fx=[(1, 'rimshot', .8)]),
    B('N', 'She has a point. The first plan was approved in 2019.', s_ring, 'She has a point. The first plan was approved in twenty nineteen.', kw={'lab': 'engaged: 2019'}, tr='whip', trk=dict(dir='right'), fx=[(.4, 'bell', .5)]),
    B('N', 'Then, in 2021, armed attackers hit the nearby town of Palma. The project next door, run by TotalEnergies, stopped for almost five years.', s_stop, 'Then, in twenty twenty-one, armed attackers hit the nearby town of Palma. The project next door, run by TotalEnergies, stopped for almost five years.', kw={'years': 1}, tr='iris', fx=[(q, 'paper', .5) for q in (.2, .4, .6, .8)]),
    B('N', 'Now it is moving again. The president says Exxon signs in January, at the latest.', s_sign, kw={'who': 'pr', 'w': ('JANUARY', .6, 320)}, tr='push', trk=dict(dir='left'), fx=[(.6, 'pop2', .8)]),
    B('N', 'Exxon itself has announced nothing. But its LNG boss says the decision is "weeks away, not months".', s_sign, 'Exxon itself has announced nothing. But its L N G boss, Peter Clarke, says the decision is weeks away, not months.', kw={'who': 'ex', 'w': ('WEEKS, NOT MONTHS', .7, 540)}, fx=[(.7, 'pop2', .8)]),
    B('N', 'Why the hurry? In March, strikes damaged gas plants in Qatar. Buyers want gas that does not pass through a war.', s_map, 'Why the hurry? In March, strikes damaged gas plants in Qatar. Buyers now want gas that does not have to pass through a war.', tr='whip', trk=dict(dir='left')),
    B('N', 'For Mozambique, the plan keeps 25 percent of the gas at home.', s_share, 'For Mozambique, the plan keeps twenty-five percent of the gas at home.', tr='push', trk=dict(dir='up'), fx=[(.55, 'pop2', .8)]),
    B('N', 'But the danger has not gone. A United Nations expert says attacks on civilians there have become more frequent and more severe. Exxon says it checked, and the conditions are right.', s_people, 'But the danger has not gone. A United Nations expert says attacks on civilians there have become more frequent, and more severe. Exxon says it has assessed the risk, and that the conditions are right.', tr='push', trk=dict(dir='left')),
    B('N', 'So, should they sign? Yes, the country needs it. Or wait, until people are safe? Tell me below.', comment_war_scene, kw={'q': ['Sign in January?'], 'opts': [('A', 'Sign now', A.LIME), ('B', 'Safety first', '#ffb3c1')]}, tr='tear', fx=[(.2, 'pop2', 1), (.45, 'pop2', 1)]),
    B('N', 'If they sign in January, the plant is due in 2031. The kid on the beach will be ten.', s_date, 'If they sign in January, the plant is due in twenty thirty-one. The kid on the beach will be about ten.', tr='iris', fx=[(0, 'paper', .7), (.3, 'paper', .7), (.6, 'paper', .7)]),
    B('N', 'Next: how Nigeria scored 101 percent and still failed.', end_card_scene, 'Next: how Nigeria scored a hundred and one percent, and still failed.', kw={'lines': [('NEXT ON THE FEED', (.7, .75, .8), 54), ('Nigeria scored 101%', WHITE, 92), ('and still failed?', rgb(AMBER), 92)], 'src': 'As of 15 Dec 2026: Club of Mozambique, FT via Forbes, ExxonMobil'}, hold=1.2),
]
def cover(c):
    beach(c, 1.3, True); V.lng_carrier(c, 360, 1330, .95, 1.3); person(c, 800, 2080, 3.0, **CAST['eng'], mood='shocked'); T(c, '$30 BILLION', 540, 490, 180, rgb('#fff275'), outline=(INK, 24), kind=None); T(c, 'FOR THIS BEACH?', 540, 660, 130, WHITE, outline=(INK, 20), kind=None); V.bloom(c.get_target(), .3)
EP = Episode(NAME, "Exxon's 30 Billion Dollar Bet on Mozambique", BEATS, VOICES, rate='+6%', mood='warm', seed=951, bpm=94, thumb=cover)
EP.post = lambda s: V.bloom(s, .3); EP.vig, EP.acted, EP.lead = .28, True, .08
if __name__ == '__main__': L.main(EP, __file__)
