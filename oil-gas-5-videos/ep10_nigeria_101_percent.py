"""
EP10 - Nigeria: 101% of its OPEC quota, 93% of its budget (9:16, about 2 min)
FINGERPRINT 101552: entry = a school report; lens = the insider; two timelines that meet; comparisons = exam results, two brothers and one gate; skit = crude oil and his light brother condensate; ending = a number nobody puts on a thumbnail.
Sources (13-15 Dec 2026): NUPRC via allAfrica, Channels TV, The Guardian Nigeria (Nov: 1.522M crude, about 0.194M condensate, 1.716M total; quota 1.5M; budget target 1.84M, gap 124,000 b/d; best single day 1.83M; Bonny 332,340 and Forcados 319,430 b/d; seventh month at or above quota);
S&P Global 2025 (condensate is a light liquid from gas streams, not counted in the crude quota). Calculated: 124,000 b/d x $84.78 (Brent, 14 Dec) = about $10.5M a day, used as "around 10 million dollars a day, at today's price".
Note: an OPEC quota is a ceiling, not a goal. The video says so.
"""
from newsets import *
from mascots import barrel_guy, drop_guy, REST, UP, SHRUG, WAVE
from lib import B, Episode, card_scene, comment_war_scene, end_card_scene, person
NAME = 'ep10_nigeria_101_percent'
VOICES = {'N': 'en-US-AndrewMultilingualNeural', 'CR': 'en-US-BrianMultilingualNeural', 'CO': 'en-US-AvaMultilingualNeural'}
CAST = dict(t=dict(skin='#6b4226', shirt='#2a9d8f', pants='#22304a', hair='#120c08', style='bun', glasses=True), m=dict(skin='#7a4b33', robe='#1d7a4f', hair='#120c08', style='short', glasses=True), w=dict(skin='#8d5a3b', shirt='#f77f00', pants='#264653', hair='#120c08', style='short', hat='hardhat'))
def klass(c, tg): desk_room(c, tg, '#fff0cf', '#9b6b48'); board(c, 540, 660, 900, 560)
def crude(c, tg, b, x=330, y=1290, s=1.25, **k): k.setdefault('hands', REST); barrel_guy(c, x, y, s, mouth=b.talk(tg, 'CR'), blink=bk(tg), col='#31435a', **k)
def cond(c, tg, b, x=770, y=1290, s=1.05, **k): k.setdefault('hands', REST); drop_guy(c, x, y, s, mouth=b.talk(tg, 'CO'), blink=bk(tg, 1.7), col='#f2c14e', skin='#f7d98a', **k)
def s_report(c, k, tg, b):
    klass(c, tg); c.save(); c.translate(540, 660); c.rotate(-.02); rr(c, -330, -220, 660, 440, 8); V.gfill(c, '#fffdf4', -220, 220, .04, lw=6); T(c, 'REPORT: NIGERIA, NOVEMBER', 0, -155, 50, INK)
    for i, (n, v, w, col) in enumerate((('OPEC quota', '101%', .25, '#2a9d8f'), ('Budget target', '93%', b.kw.get('w2', .7), '#d62f2f'))):
        yy = -50 + i * 130; T(c, n, -300, yy, 56, INK, align='l'); u = tg - b.at(w)
        if u > 0: T(c, v, 210, yy + 12, 96 * max(.3, min(1.15, pop(u))), rgb(col), kind=None)
    c.restore(); P(c, 840, 1300, 1.2, **CAST['t'], armL=2.0, blink=bk(tg))
def s_twins(c, k, tg, b):
    A.day_sky(c, tg); A.delta_ground(c, tg, 900); E.cam(c, 1); u = tg - b.start; crude(c, tg, b, hands=M.pose(tg, b.kw.get('pc', [(0, REST)])), squash=M.wobble(u, .07), smile=b.kw.get('sc', .5), brow=b.kw.get('bc', 0), gaze=(.7, 0)); cond(c, tg, b, hands=M.pose(tg, b.kw.get('po', [(0, REST)])), squash=M.wobble(u - .1, .07), smile=b.kw.get('so', .6), gaze=(-.7, 0))
    for s, x, w, col in b.kw.get('tags', []): tag(c, x, 560, s, pop(tg - b.at(w)), size=62, col=col)
def s_gate(c, k, tg, b):
    A.day_sky(c, tg, '#5aa9e6', '#b8e0f2', '#fff0cf'); E.cam(c, 1); V.ground(c, 1100, '#b9855a'); V.box(c, 180, 470, 720, 110, '#14532d', 16); T(c, 'OPEC GATE: CRUDE ONLY', 540, 543, 64, WHITE, kind='label'); [(rr(c, x - 26, 580, 52, 560, 8), V.hfill(c, '#8d99a6', x - 26, x + 26, lw=6)) for x in (210, 870)]
    ck = clamp((tg - b.at(.3)) / .8); ln = M.keys(tg, [(b.at(.3), 0.), (b.at(.3) + .4, 1.), (b.at(.62), 1.), (b.at(.62) + .5, 0.)]); crude(c, tg, b, lerp(330, 480, ck), 1290, 1.15, smile=.1, brow=-.3); walk = clamp((tg - b.at(.62)) / 1.4); cond(c, tg, b, lerp(760, 1010, walk), 1290, .95, walk=1 if 0 < walk < 1 else 0, smile=.9); c.save(); c.translate(236, 1035); c.rotate(-.9 * (1 - ln)); line(c, 0, 0, 560, 0, 34); line(c, 0, 0, 560, 0, 22, rgb('#e63946')); [line(c, 70 + q * 130, 0, 120 + q * 130, 0, 22, WHITE) for q in range(4)]; c.restore()
def s_make(c, k, tg, b):
    V.sky(c, '#4ea8de', '#bfe9f5', '#fff3d6', .55); E.cam(c, 1); A.reservoir(c, tg, flow=1, valve_open=k); u = clamp((tg - b.at(.35)) / 1.2)
    for q in range(16): ph = (tg * .4 + q / 16) % 1; c.new_path(); c.arc(540 + 60 * math.sin(q * 2.2) * ph, 640 - ph * 260, 12 + 16 * ph, 0, TAU); c.set_source_rgba(.75, .9, 1, .6 * (1 - ph)); c.fill()
    for q in range(int(14 * u)): ph = (tg * .7 + q / 14) % 1; x = 620 + q * 22; c.new_path(); c.move_to(x, 420 + ph * 190); c.curve_to(x + 14, 446 + ph * 190, x + 12, 462 + ph * 190, x, 462 + ph * 190); c.curve_to(x - 12, 462 + ph * 190, x - 14, 446 + ph * 190, x, 420 + ph * 190); fs(c, rgb('#f2c14e'), 3)
    u > .2 and V.box(c, 600, 640, 340, 50, '#f2c14e', 12); tag(c, 540, 372, b.kw['lab'], pop(tg - b.at(.5)), size=64, col=AMBER)
def s_sum(c, k, tg, b):
    klass(c, tg); h = 360 / 1.84; base = 900
    line(c, 150, base, 930, base, 6, WHITE); g = clamp((tg - b.at(.05)) / .9); g2 = clamp((tg - b.at(.3)) / .7); rr(c, 250, base - 1.522 * h * g, 190, max(2, 1.522 * h * g), 6); V.hfill(c, '#31435a', 250, 440, lw=6); g2 > 0 and (rr(c, 250, base - (1.522 + .194 * g2) * h, 190, .194 * h * g2 + 2, 6), V.hfill(c, '#f2c14e', 250, 440, lw=6))
    y = base - 1.84 * h; a = clamp((tg - b.at(.6)) / .6); a > 0 and [line(c, 170 + q * 40, y, 192 + q * 40, y, 8, rgb('#ff6b6b'), a) for q in range(18)]; T(c, '1.716M', 345, 640 - 20 + 40, 60, WHITE, outline=(INK, 9)) if g2 >= 1 else None; a >= 1 and T(c, 'target 1.84M', 700, y - 20, 58, rgb('#ff8a8a')); tag(c, 700, 720, '-124,000 b/d', pop(tg - b.at(.8)), size=62, col='#ffb3c1'); P(c, 850, 1300, 1.15, **CAST['m'], armL=1.9, blink=bk(tg))
def s_cash(c, k, tg, b):
    desert_night(c, tg); notes_fall(c, tg, 540, 1060, 18, 460, 5); meter(c, 540, 480, 10.5 * smooth((tg - b.at(.1)) / 1.6), 'MISSING EVERY DAY, $ MILLIONS', 120, 2, dec=1)
def desert_night(c, tg): A.night_sky(c, tg); A.delta_ground(c, tg, 960); E.cam(c, 1.0)
def s_best(c, k, tg, b):
    A.sunset_sky(c, tg); E.cam(c, 1); V.ground(c, 1110, '#3c6e4f'); u = M.inout(clamp((tg - b.at(.15)) / 1.3)); jump = math.sin(clamp((tg - b.at(.5)) / .9) * math.pi); line(c, 230, 520, 850, 520, 20); line(c, 230, 520, 850, 520, 11, rgb('#ff6b6b')); [line(c, x, 520, x, 1150, 20) for x in (230, 850)]; T(c, 'target 1.84M', 540, 490, 64, WHITE, outline=(INK, 10)); crude(c, tg, b, 540, 1280 - 268 * jump, 1.35, hands=UP if jump > .05 else REST, smile=.8 if jump > .05 else -.3, brow=-.5, gaze=(0, -.8)); tag(c, 540, 380, 'best day 1.83M', pop(tg - b.at(.6)), size=56, col=AMBER)
def s_terms(c, k, tg, b):
    V.sea(c, -700, tg, '#1d7fb5', '#0b4a75'); E.cam(c, 1.0); G = geo(90, 1090, 66, 2.7, 4.4); near(c, G, [(-20, 6), (1, 6), (2.7, 6.3), (4.4, 6.35), (5, 5.8), (5.5, 4.9), (6, 4.3), (7, 4.4), (8.5, 4.8), (9, 4), (9.8, 3), (9.6, -8), (40, -8), (40, 40), (-20, 40)]); land(c, G, PR.NG, '#3f9a63'); T(c, 'NIGERIA', *G(8, 9.6), 100, WHITE, outline=(INK, 12), kind='label'); pin(c, *G(7.15, 4.45), 'BONNY', tg - b.at(.25), -44); pin(c, *G(5.35, 5.35), 'FORCADOS', tg - b.at(.5), -44)
def s_rule(c, k, tg, b):
    klass(c, tg); u = tg - b.at(.45); T(c, 'QUOTA =', 540, 560, 100, WHITE); T(c, 'A GOAL', 540, 720, 130, rgb('#80ffdb'), a=1 - .5 * clamp(u * 3)); u > 0 and line(c, 350, 685, 350 + 380 * min(1, u * 4), 685, 14, rgb('#ff6b6b')); u > .4 and T(c, 'A LIMIT', 540, 860, 130, rgb(AMBER)); P(c, 840, 1300, 1.2, **CAST['t'], armL=1.8, blink=bk(tg))
def s_streak(c, k, tg, b):
    klass(c, tg)
    for i, m in enumerate(('MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV')):
        q = pop(tg - b.start - .15 - i * .22); x, y = 220 + (i % 4) * 213, 560 + (i // 4) * 210
        if q > .03: calendar(c, x, y, m, 'OK', .95 * min(q, 1.15))
    P(c, 890, 1310, 1.15, **CAST['w'], mood='happy', armL=2.5, blink=bk(tg))
TS = lambda t: [(0, REST), (t, SHRUG)]
BEATS = [
    B('N', 'Nigeria just scored 101 percent.', s_report, 'Nigeria just scored a hundred and one percent.', kw={'w2': 3}, cam=((540, 860, 1.16), (540, 880, 1.06)), fx=[(.3, 'ding', 1)]),
    B('N', 'And 93 percent. Same oil. Same month.', s_report, 'And ninety-three percent. Same oil. Same month.', kw={'w2': .08}, fx=[(.1, 'buzz', .8)], shake=(.1, 10)),
    B('N', 'Same oil?', card_scene, kw={'lines': [('Same oil.', WHITE), ('Two different scores?', rgb(AMBER), 92)]}, card=True, say='Same oil. Two different scores?'),
    B('N', 'To understand it, meet two brothers. This one is crude oil. Heavy, dark, famous.', s_twins, kw={'tags': [('CRUDE', 310, .5, '#a8c4e6')], 'pc': [(0, REST), (2.5, WAVE)]}, tr='push', trk=dict(dir='up'), fx=[(.5, 'pop2', .8)]),
    B('CO', "And I'm condensate!", s_twins, kw={'tags': [('CONDENSATE', 740, .1, AMBER)], 'po': [(0, UP)], 'so': .9}, fx=[(0, 'boing', .5)], cam=((740, 980, 1.25), (740, 975, 1.3))),
    B('CR', 'Nobody has heard of you.', s_twins, kw={'sc': .2, 'bc': .4, 'so': -.2}, cam=((350, 980, 1.25), (350, 975, 1.3)), fx=[(1, 'rimshot', .7)]),
    B('N', 'Condensate comes up with natural gas. At the surface it cools, and drips out as a light, pale liquid.', s_make, kw={'lab': 'gas cools, liquid drips out'}, tr='push', trk=dict(dir='down'), fx=[(.4, 'ding', .5), (.55, 'ding', .5)]),
    B('N', 'You can sell it. You can tax it. But at the OPEC gate, only one brother gets counted.', s_gate, 'You can sell it. You can tax it. But at the O-PEC gate, only one brother gets counted.', tr='whip', trk=dict(dir='left'), fx=[(.3, 'thunk', .8), (.64, 'swoosh', .7)]),
    B('N', 'Crude alone: 1.522 million barrels a day. The quota is 1.5 million. That is the 101 percent.', s_report, 'Crude alone made one point five two two million barrels a day. The quota is one point five million. That is the hundred and one percent.', kw={'w2': 3}, tr='flip', fx=[(.3, 'ding', .8)]),
    B('N', 'Seven months in a row.', s_streak, fx=[(q, 'pop2', .5) for q in (.1, .25, .4, .55, .7, .85)]),
    B('N', 'But the government budget counts both brothers. Together, 1.716 million. The plan needed 1.84.', s_sum, 'But the government budget counts both brothers. Together, they made one point seven one six million. The plan needed one point eight four.', tr='push', trk=dict(dir='left'), fx=[(.3, 'pop2', .6), (.62, 'thunk', .7), (.8, 'buzz', .6)]),
    B('N', 'That gap is 124,000 barrels a day. At today\'s oil price, around 10 million dollars. Every day.', s_cash, "That gap is a hundred and twenty-four thousand barrels a day. At today's oil price, that is around ten million dollars. Every day.", tr='flood', trk=dict(sprite=lambda c: (c.rotate(.2), rr(c, -120, -60, 240, 120, 12), V.gfill(c, '#7cc48a', -60, 60, .2, lw=6), c.new_path(), c.arc(0, 0, 32, 0, TAU), fs(c, rgb('#d9f2dc'), 5)), size=165, dir='down'), fx=[(.3, 'cash', .8), (.8, 'gong', .5)]),
    B('CO', 'So I helped, and we still failed?', s_twins, kw={'so': -.5, 'po': [(0, SHRUG)], 'sc': -.2}, tr='whip', trk=dict(dir='right'), cam=((740, 980, 1.25), (740, 975, 1.3))),
    B('CR', 'Welcome to the family.', s_twins, kw={'sc': .6, 'so': -.3}, cam=((350, 980, 1.25), (350, 975, 1.3)), fx=[(1, 'rimshot', .8)]),
    B('N', 'And even on its best single day of November, Nigeria made 1.83. Still under 1.84.', s_best, 'And here is the painful part. Even on its best single day in November, Nigeria made one point eight three. Still under one point eight four.', tr='push', trk=dict(dir='up'), fx=[(.5, 'boing', .7), (.75, 'thud', .9)], shake=(.76, 12)),
    B('N', 'One more thing. An OPEC quota is not a goal. It is a limit. So with crude, there is almost no room left to grow.', s_rule, 'One more thing. An O-PEC quota is not a goal. It is a limit. So with crude, there is almost no room left to grow.', tr='push', trk=dict(dir='left'), fx=[(.45, 'swish', .8), (.6, 'thud', .7)]),
    B('N', 'That is why the quiet brother matters. Condensate can grow without breaking the rule.', s_gate, tr='flip', fx=[(.62, 'swoosh', .7)]),
    B('N', 'And to be fair, output went up in November, with no major pipeline outages. Bonny and Forcados alone moved over 650,000 barrels a day.', s_terms, 'And to be fair, output went up in November, with no major pipeline outages. Bonny and Forcados alone moved over six hundred and fifty thousand barrels a day.', tr='whip', trk=dict(dir='left'), fx=[(.6, 'pop2', .7), (.72, 'pop2', .7)]),
    B('N', 'So what should Nigeria do? Ask OPEC for a bigger quota, push condensate, or write a more careful budget? Tell me below.', comment_war_scene, 'So what should Nigeria do? Ask O-PEC for a bigger quota, push condensate, or write a more careful budget? Tell me below.', kw={'q': ['What should Nigeria do?'], 'opts': [('A', 'A bigger quota', A.LIME), ('B', 'More condensate', AMBER), ('C', 'A careful budget', '#ffb3c1')]}, tr='tear', fx=[(.25, 'pop2', 1), (.5, 'pop2', 1), (.7, 'pop2', 1)]),
    B('N', 'One country. Two brothers. And a gap the size of one good oil field.', s_twins, 'One country. Two brothers. And a gap the size of one good oil field.', kw={'pc': [(0, WAVE)], 'po': [(0, WAVE)]}, tr='iris'),
    B('N', 'Next: an escape route that became a target.', end_card_scene, kw={'lines': [('NEXT ON THE FEED', (.7, .75, .8), 54), ('The escape route', WHITE, 92), ('is now a target.', rgb(AMBER), 92)], 'src': 'As of 15 Dec 2026: NUPRC via allAfrica, Channels TV, The Guardian NG'}, hold=1.2),
]
def cover(c):
    A.sunset_sky(c, 1.3); E.cam(c, 1); V.ground(c, 1500, '#2d6a4f'); barrel_guy(c, 330, 1830, 2.15, REST, col='#31435a', smile=.9, gaze=(.6, 0)); drop_guy(c, 820, 1840, 1.75, REST, col='#f2c14e', skin='#f7d98a', smile=-.6, brow=-1, gaze=(-.7, 0)); T(c, '101% ... 93%', 540, 500, 190, rgb('#fff275'), outline=(INK, 24), kind=None); T(c, 'SAME OIL?', 540, 690, 165, WHITE, outline=(INK, 22), kind=None); V.bloom(c.get_target(), .3)
EP = Episode(NAME, 'Nigeria Beat Its OPEC Quota and Still Missed', BEATS, VOICES, rate='+6%', mood='warm', seed=1012, bpm=100, thumb=cover)
EP.post = lambda s: V.bloom(s, .3); EP.vig, EP.acted, EP.lead = .28, True, .08
if __name__ == '__main__': L.main(EP, __file__)
