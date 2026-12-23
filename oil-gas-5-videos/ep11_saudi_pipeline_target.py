"""
EP11 - Saudi Arabia: the pipeline that escapes Hormuz is now a target (9:16, about 2 min). POST FAST: claims may be confirmed or denied any hour.
FINGERPRINT 111207: entry = a map; lens = the money; mini investigation; comparisons = the back door of a house, a bridge when the main road is blocked; skit = two control room operators; ending = a quiet human detail.
Sources (15 Dec 2026): Marine Insight 14 Dec and Reuters via GSM 12 Dec (Houthi claim on pumping station No. 9; no Saudi comment at the time; not independently verified); Anadolu explainer Sept 2026 (7M b/d maximum, about 2M to refineries in the west; September shutdown after drone strikes);
Modern Diplomacy 6 Dec (September shutdown lasted almost two weeks, 4-5M b/d removed, Brent above $107; loadings at Yanbu under 3M b/d in November, Kpler); Wikipedia / Meridian (built in the 1980s during the tanker war, about 1,200 km).
Attacks appear only as smoke and glow. Claims stay claims.
"""
from newsets import *
from lib import B, Episode, card_scene, comment_war_scene, end_card_scene, person
NAME = 'ep11_saudi_pipeline_target'
VOICES = {'N': 'en-US-AndrewMultilingualNeural', 'A': 'en-US-BrianMultilingualNeural', 'B': 'en-US-EmmaMultilingualNeural'}
CAST = dict(a=dict(skin='#c08a5e', shirt='#2a9d8f', pants='#264653', hair='#20140e', style='short', beard='stubble'), b=dict(skin='#a9744c', shirt='#e9c46a', pants='#3d405b', hair='#20140e', style='bob', glasses=True), eng=dict(skin='#b98256', shirt='#f77f00', pants='#264653', hair='#20140e', style='short', hat='hardhat', beard='stubble'), hm=dict(skin='#8d5a3b', shirt='#e76f51', pants='#3d405b', hair='#120c08', style='short'))
G = geo(60, 470, 39, 34.0, 32.4); ROUTE = [(49.7, 25.9), (47.5, 25.0), (45, 24.5), (42.5, 24.5), (40, 24.3), (38.1, 24.1)]
def base(c, tg):
    V.sea(c, -700, tg, '#1d7fb5', '#0b4a75'); E.cam(c, 1.0); near(c, G, [(20, 60), (34.2, 31.3), (34.9, 29.4), (35.2, 28), (37.2, 25), (38.5, 23.7), (39, 21.3), (41, 19), (42.8, 16.4), (43.3, 12.6), (45, 12.8), (52, 15.6), (55, 17), (58, 20), (59.8, 22.5), (58.6, 23.6), (56.8, 24.2), (56.3, 26.3), (55, 25.2), (54, 24.1), (51.6, 24.2), (50.8, 24.8), (50.2, 25.5), (50, 26.7), (48.4, 28.5), (48, 30), (49.5, 30), (50.8, 28.8), (52.6, 27.4), (54.7, 26.5), (56.4, 27.1), (57.4, 25.7), (64, 25), (90, 60)]); near(c, G, [(20, 60), (33.5, 31), (32.5, 29.9), (34, 27), (35.5, 24), (37.2, 20), (39.5, 15.3), (43, 12.3), (43.3, 11), (20, -20), (0, 0)]); land(c, G, SAUDI, '#dcb56b'); T(c, 'SAUDI ARABIA', *G(45.3, 21.2), 62, WHITE, outline=(INK, 10), kind='label')
def s_map(c, k, tg, b):
    base(c, tg); kw = b.kw
    if kw.get('hz'): x, y = G(56.4, 26.5); pin(c, x - 14, y, 'HORMUZ', tg - b.at(kw['hz']), -46, 54, '#ff6b6b'); stamp(c, x - 170, y - 210, 'RISKY', (tg - b.at(min(.95, kw['hz'] + .2))) / .25, size=64)
    if kw.get('rt') is not None: trail(c, [G(*p) for p in ROUTE], (tg - b.at(kw['rt'])) / 1.6, '#1d1a20', 12); u = tg - b.at(kw['rt']) - 1.5; pin(c, *G(38.1, 24.1), 'YANBU', u, -44, 56, '#80ffdb'); tag(c, 590, 480, kw.get('lab', '1,200 km'), pop(u - .2), size=70, col=AMBER)
def s_fly(c, k, tg, b):
    t = tg - b.start; st = b.kw.get('st', [26]); p = pipe3d(c, t, st, hot=b.kw.get('hot'), speed=b.kw.get('v', 6.5), dusk=b.kw.get('dusk', False), tg=tg); p.flush(c); c.identity_matrix(); b.kw.get('lab') and tag(c, 540, 420, b.kw['lab'], pop(tg - b.at(b.kw.get('w', .5))), size=70, col=b.kw.get('col', AMBER))
def s_old(c, k, tg, b): sea_set(c, tg, True); tanker(c, 360, 1010, .5, tg, smoke=.8); tanker(c, 700, 1150, .72, tg, flip=True); calendar(c, 250, 520, 'THE', '1980s', 1.35 * pop(tg - b.at(.1)))
def s_door(c, k, tg, b):
    A.night_sky(c, tg) if b.kw.get('night') else A.day_sky(c, tg); E.cam(c, 1); V.ground(c, 1130, '#7f9a5b'); poly(c, [(120, 700), (540, 430), (960, 700)]); V.gfill(c, '#9c4a3a', 430, 700, .2, lw=8); V.box(c, 170, 700, 740, 440, '#f0d9a8', 6); blk = b.kw.get('blk', True)
    V.box(c, 250, 840, 170, 300, '#6d4c41', 8); T(c, 'FRONT', 335, 815, 50, INK); V.box(c, 660, 840, 170, 300, '#2a9d8f', 8); T(c, 'BACK', 745, 815, 50, INK)
    if blk: [line(c, 225, 880 + q * 90, 445, 940 + q * 90, 26) or line(c, 225, 880 + q * 90, 445, 940 + q * 90, 16, rgb('#c98f4e')) for q in range(3)]
    if b.kw.get('both'): u = clamp((tg - b.at(.5)) / .4); u > 0 and [line(c, 635, 880 + q * 90, 635 + 220 * u, 880 + q * 90 + 60 * u, 26) or line(c, 635, 880 + q * 90, 635 + 220 * u, 880 + q * 90 + 60 * u, 16, rgb('#c98f4e')) for q in range(3)]
    x = lerp(470, 730, M.inout(clamp((tg - b.at(.3)) / 1.2))); P(c, x, 1290, 1.15, **CAST['hm'], walk=1 if 480 < x < 725 else 0, mood=b.kw.get('m', 'neutral'), blink=bk(tg))
def s_ctrl(c, k, tg, b): A.control_room(c, tg, b.kw.get('al', False)); P(c, 300, 1310, 1.3, **CAST['a'], mouth=b.talk(tg, 'A'), mood=b.kw.get('ma', 'neutral'), armR=b.kw.get('aa', .2), blink=bk(tg)); P(c, 790, 1310, 1.3, **CAST['b'], flip=True, mouth=b.talk(tg, 'B'), mood=b.kw.get('mb', 'neutral'), armL=b.kw.get('ab', .2), blink=bk(tg, 1.6))
def s_split(c, k, tg, b):
    desert(c, tg); E.cam(c, 1); f = clamp((tg - b.at(.2)) / 1.2); g = clamp((tg - b.at(.5)) / 1.0); V.pipeline(c, [(-100, 760), (420, 760)], tg, r=46, flow='#ffb703'); f > 0 and V.pipeline(c, [(420, 760), (420 + 140 * f, 760 - 170 * f), (420 + 700 * f, 760 - 170 * f)], tg, r=22, flow='#80ffdb'); g > 0 and V.pipeline(c, [(420, 760), (420 + 140 * g, 760 + 170 * g), (420 + 700 * g, 760 + 170 * g)], tg, r=38, flow='#ffb703'); c.new_path(); c.arc(420, 760, 62, 0, TAU); V.gfill(c, '#e63946', 700, 820, .25, lw=7)
    T(c, '7 million a day, at most', 360, 660 - 20, 54, WHITE, outline=(INK, 10)) if not f else T(c, '7 million', 200, 680, 60, WHITE, outline=(INK, 10)); f >= 1 and T(c, '2M: refineries', 790, 540, 58, WHITE, outline=(INK, 10)); g >= 1 and T(c, 'up to 5M: ships', 790, 1030, 58, rgb(AMBER), outline=(INK, 10))
def s_price(c, k, tg, b): desk_room(c, tg, night=True); screen_wall(c, tg, '#ff4d6d' if b.kw.get('up') else '#80ffdb', 1 if b.kw.get('up') else 0, k * 1.4, lab=b.kw.get('l')); tag(c, 420, 480, b.kw['lab'], pop(tg - b.at(b.kw.get('w', .5))), size=78, col='#ffb3c1'); P(c, 820, 1290, 1.2, **CAST['a'], flip=True, mood='shocked' if b.kw.get('up') else 'neutral', armL=2.1, blink=bk(tg))
def s_claim(c, k, tg, b):
    desk_room(c, tg, '#e5e1da', '#6b5a4a'); board(c, 540, 680, 900, 600)
    for i, (s, w, col) in enumerate(b.kw['notes']): x, y = 330 + (i % 2) * 420, 560 + (i // 2) * 240; M.pin_note(c, x, y, 380, 190, tg - b.at(w), s.split('|'), seed=i + 5, rot=(-.04, .03, .02, -.03)[i], size=46, col=rgb(col)); tg > b.at(w) + .5 and L.plate(c, x, y, 330, 150)
    P(c, 890, 1310, 1.15, **CAST['b'], flip=True, blink=bk(tg))
def s_bridge(c, k, tg, b):
    sea_set(c, tg, False, 900); line(c, -100, 1010, W + 100, 1010, 60); line(c, -100, 1010, W + 100, 1010, 46, rgb('#adb5bd')); [(rr(c, x - 24, 1030, 48, 260, 6), V.hfill(c, '#8d99a6', x - 24, x + 24, lw=5)) for x in range(60, 1080, 240)]
    for i in range(9): x = -60 + i * 138 + 5 * math.sin(tg * 3 + i); rr(c, x - 52, 930, 104, 48, 12); V.gfill(c, ('#e63946', '#ffb703', '#2a9d8f', '#4361ee', '#f1faee')[i % 5], 930, 978, .2, lw=5); rr(c, x - 28, 902, 56, 34, 10); V.gfill(c, '#a8dadc', 902, 936, .1, lw=5); [(c.new_path(), c.arc(x + q * 30, 980, 13, 0, TAU), fs(c, (.12, .12, .14), 4)) for q in (-1, 1)]
    PR.plate(c, 540, 560, 'MAIN ROAD CLOSED|USE BRIDGE', tg - b.at(.15), 70, '#ffb703'); tg > b.at(.15) + .4 and L.plate(c, 540, 560, 560, 220)
def s_night(c, k, tg, b):
    E.cam(c, 1); desert(c, tg, True); V.stars(c, tg, 80, 5, 760); E.cam(c, 1); hpipe(c, 1090, tg, 1.0); P(c, 300, 1290, 1.2, **CAST['eng'], armR=1.1, blink=bk(tg)); glow(c, 400, 1080, 210, rgb('#fff3b0'), .55); b.kw.get('lab') and tag(c, 600, 480, b.kw['lab'], pop(tg - b.at(.5)), size=70, col=AMBER)
BEATS = [
    B('N', 'Saudi Arabia has a way to skip the Strait of Hormuz.', s_map, kw={'hz': .55}, cam=((600, 820, 1.12), (540, 940, 1.0)), fx=[(.55, 'pop2', .8), (.8, 'thud', .8)]),
    B('N', 'A pipe, 1,200 kilometres long, straight across the desert.', s_map, 'A pipe, twelve hundred kilometres long, straight across the desert.', kw={'rt': .08}, fx=[(.1, 'swoosh', .7), (.9, 'ding', .7)]),
    B('N', 'Now it is a target.', card_scene, kw={'lines': [('The escape route', WHITE), ('is now a target.', rgb(AMBER))]}, card=True, say='The escape route, is now a target.'),
    B('N', 'This is the East-West Pipeline. From the oil fields in the east, to the port of Yanbu on the Red Sea.', s_fly, tr='portal_in', trk=dict(rect=(300, 420, 420, 747), dur=.8), kw={'lab': 'East-West Pipeline', 'st': [30, 78]}),
    B('N', 'It was built in the 1980s, when tankers were being attacked in the Gulf. The idea was simple.', s_old, 'It was built in the nineteen eighties, when tankers were being attacked in the Gulf. The idea was simple.', tr='whip', trk=dict(dir='right'), fx=[(.1, 'bell', .4)]),
    B('N', 'If someone blocks your front door, have a back door.', s_door, tr='push', trk=dict(dir='left'), fx=[(.3, 'swoosh', .5)]),
    B('N', 'And this is a big back door. At full power it carries about 7 million barrels a day.', s_split, 'And this is a big back door. At full power, it carries about seven million barrels a day.', kw={}, tr='push', trk=dict(dir='down'), fx=[(.5, 'riser', .5)]),
    B('N', 'About two million feed refineries in the west. Up to five million can go on ships.', s_split, fx=[(.2, 'pop2', .7), (.55, 'pop2', .7)]),
    B('N', 'On Saturday, the Houthis in Yemen said they had hit pumping station number nine, and set it on fire.', s_fly, 'On Saturday, the Hoothees in Yemen said they had hit pumping station number nine, and set it on fire.', tr='tear', kw={'hot': 0, 'st': [40], 'dusk': True, 'v': 4.2, 'lab': 'claimed: station 9', 'w': .6, 'col': '#ffb3c1'}, fx=[(.6, 'boom', .7)], shake=(.6, 12)),
    B('N', 'They called it revenge for Saudi airstrikes. But the hit is not independently confirmed, and Saudi Arabia did not comment at first.', s_claim, kw={'notes': [('CLAIM:|station 9 hit', .04, '#c1121f'), ('CONFIRMED?|not yet', .42, '#1d3557'), ('SAUDI REPLY:|none at first', .72, '#1d3557')]}, tr='portal_out', trk=dict(rect=(140, 470, 380, 676), dur=.8), fx=[(.42, 'paper', .8), (.72, 'paper', .8)]),
    B('N', 'But we know what happens when this pipe really stops.', s_ctrl, kw={'al': True, 'ma': 'worried', 'mb': 'worried'}, tr='whip', trk=dict(dir='left'), fx=[(.4, 'buzz', .6)]),
    B('N', 'In September, drones damaged pumping stations. It was shut for almost two weeks, and oil went above 107 dollars.', s_price, 'In September, drones damaged pumping stations. The pipe was shut for almost two weeks, and oil went above a hundred and seven dollars.', kw={'up': 1, 'lab': 'above $107', 'w': .78, 'l': 'BRENT, SEPTEMBER'}, tr='push', trk=dict(dir='left'), fx=[(.6, 'riser', .5), (.78, 'register', .8)]),
    B('A', 'Good news. We have a backup for the sea.', s_ctrl, kw={'ma': 'happy'}, tr='push', trk=dict(dir='right'), cam=((330, 980, 1.35), (330, 975, 1.4))),
    B('B', 'And what is the backup for the backup?', s_ctrl, cam=((770, 980, 1.35), (770, 975, 1.4))),
    B('A', '...', s_ctrl, kw={'ma': 'shocked'}, say='Um.', cam=((330, 980, 1.4), (330, 975, 1.5))),
    B('B', 'I will make coffee.', s_ctrl, cam=((770, 980, 1.4), (770, 975, 1.45)), fx=[(1, 'rimshot', .8)]),
    B('N', 'That is the weak point. A pipe is fixed. It cannot turn away like a ship, and it needs every pumping station on the line.', s_fly, kw={'st': [12, 32, 52, 72], 'v': 9, 'lab': 'one line, many weak points', 'w': .45}, tr='flip', fx=[(.45, 'pop2', .7)]),
    B('N', 'Anyone who lives in Lagos knows this one. Close the main road, send everybody to one bridge, and now the bridge is the problem.', s_bridge, tr='whip', trk=dict(dir='left'), fx=[(.15, 'pop2', .7), (.7, 'buzz', .5)]),
    B('N', 'To be fair, the pipe was hit in September too, and it came back. In November, it was still feeding ships at Yanbu.', s_night, kw={'lab': 'hit before, came back'}, tr='iris', fx=[(.5, 'pop2', .7)]),
    B('N', 'So what would you build next? A second pipeline, or better protection for this one? Tell me below.', comment_war_scene, kw={'q': ['Spend the money on...'], 'opts': [('A', 'A second pipeline', A.LIME), ('B', 'Protecting this one', AMBER)]}, tr='tear', fx=[(.3, 'pop2', 1), (.55, 'pop2', 1)]),
    B('N', 'Tonight, somewhere in that desert, someone is walking along the pipe with a torch, listening to it run.', s_night, tr='push', trk=dict(dir='up'), fx=[(.9, 'gong', .4)]),
    B('N', 'Follow for the next one.', end_card_scene, kw={'lines': [('THE ESCAPE ROUTE', (.7, .75, .8), 54), ('1,200 km long.', WHITE, 92), ('One line.', rgb(AMBER), 92)], 'src': 'As of 15 Dec 2026: Reuters, Marine Insight, Anadolu, Modern Diplomacy'}, hold=1.2),
]
def cover(c):
    desert(c, 1.3, True); E.cam(c, 1); hpipe(c, 1500, 1.3, 1.0, r=80); glow(c, 260, 1400, 330, rgb('#ff8c3a'), .9); [(c.new_path(), c.arc(260 + q * 26, 1380 - q * 62, 50 + q * 17, 0, TAU), c.set_source_rgba(.17, .15, .18, .6 - q * .055), c.fill()) for q in range(9)]; person(c, 800, 2080, 3.0, **CAST['eng'], mood='shocked'); T(c, '1,200 KM', 540, 490, 210, rgb('#fff275'), outline=(INK, 24), kind=None); T(c, 'NOW A TARGET?', 540, 660, 140, WHITE, outline=(INK, 22), kind=None); V.bloom(c.get_target(), .3)
EP = Episode(NAME, 'The Pipeline That Escapes Hormuz Is Now a Target', BEATS, VOICES, rate='+4%', mood='mystery', seed=1127, bpm=90, thumb=cover)
EP.post = lambda s: V.bloom(s, .3); EP.vig, EP.acted, EP.lead = .28, True, .08
if __name__ == '__main__': L.main(EP, __file__)
