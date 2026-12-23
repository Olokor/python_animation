"""
EP07 - Libya: one closed valve, 44 days, $56.8M (9:16, about 2 min)
FINGERPRINT 70714: entry = an object (the valve); lens = the thing itself; one-mystery investigation; comparisons = the street tap, swimming pools; skit = two neighbours and a tap; ending = a bigger number.
Sources (15 Dec 2026): NOC via Libya Herald, 14 Dec (634,392 bbl; US$56,778,884; 44 days since 31 Oct; 2026 forced shutdowns above US$434M, about 4M bbl to 30 Nov);
The Rio Times, 15 Dec (pressure rise on 30 Oct, armed group blamed 21 Nov, 14,418 b/d, about 1% of output, no reopening date).
Calculated: $896 a minute = 56,778,884 / 44 days. 40 Olympic pools = 634,392 x 159 litres / 2.5M litres.
"""
from newsets import *
from lib import B, Episode, card_scene, comment_war_scene, end_card_scene
NAME = 'ep07_libya_valve'
VOICES = {'N': 'en-US-AndrewMultilingualNeural', 'A': 'en-US-BrianMultilingualNeural', 'B': 'en-US-EmmaMultilingualNeural'}
CAST = dict(eng=dict(skin='#b98256', shirt='#f77f00', pants='#264653', hair='#20140e', style='short', hat='hardhat', beard='stubble'), a=dict(skin='#c08a5e', shirt='#e9c46a', pants='#3d405b', hair='#2a1a12', style='bald', beard='full'), b=dict(skin='#a9744c', shirt='#e76f51', pants='#3d405b', hair='#20140e', style='long'), noc=dict(skin='#b98256', jacket='#264653', shirt='#f8f9fa', tie='#2a9d8f', hair='#20140e', style='slick', glasses=True))
LOSS = 56778884; PER_MIN = LOSS / 44 / 1440
def s_hook(c, k, tg, b):
    desert(c, tg); u = tg - b.start; hpipe(c, 1010, tg, flow=1 - smooth(u / 1.6), cut=540 if u > 1.0 else None); valve(c, 540, 1010, 1.75, turn=1.5 * smooth(u / 1.6)); P(c, 860, 1290, 1.25, **CAST[b.kw.get('who', 'eng')], armL=2.1 if u < 1.7 else .3, mood='shocked' if u > 1.7 else 'neutral', blink=bk(tg)) if b.kw.get('man', True) else None
def s_money(c, k, tg, b):
    desert(c, tg); hpipe(c, 1010, tg, 0, cut=540); valve(c, 540, 1010, 1.5); notes_fall(c, tg, 540, 1080); u = tg - b.start; meter(c, 540, 480, PER_MIN * min(1, u / (b.vend - b.start)), 'LOST EVERY MINUTE', 120, 4)
def s_map(c, k, tg, b):
    V.sea(c, -700, tg, '#1d7fb5', '#0b4a75'); E.cam(c, 1.0); G = geo(90, 440, 58, 9.4, 33.1); near(c, G, [(-5, 37), (9, 37.2), (11, 37), (10.2, 34.3), (11.5, 33.1), (13.2, 32.9), (15.2, 32.3), (15.7, 31.4), (18, 30.6), (19, 30.3), (20, 31), (20.1, 32.2), (21.6, 32.9), (23.2, 32.3), (25, 31.6), (29, 30.9), (40, 31), (40, 0), (-5, 0)]); land(c, G, LIBYA, '#e6b566'); T(c, 'LIBYA', *G(18, 26), 110, WHITE, outline=(INK, 12), kind='label'); pts = [G(12.1, 29.6), G(12.3, 31.2), G(12.5, 32.7)]
    pin(c, *pts[0], 'HAMADA FIELD', tg - b.at(.15), 66); trail(c, pts, (tg - b.at(.35)) / .9, '#1b1b1b'); pin(c, *pts[2], 'ZAWIYA', tg - b.at(.7), -40, col='#80ffdb')
    if b.kw.get('shut'): x, y = pts[1]; stamp(c, x + 250, y - 10, 'SHUT', (tg - b.at(.4)) / .25, size=80)
def s_press(c, k, tg, b):
    desert(c, tg); hpipe(c, 1010, tg, .25, cut=700); valve(c, 850, 1010, 1.05); u = clamp((tg - b.at(.35)) / 1.0); sh = math.sin(tg * 60) * 5 * u; c.save(); c.translate(sh, 0); V.gauge(c, 420, 670, 190, .35 + .6 * u, 'PRESSURE', '#e63946' if u > .5 else '#ffb703'); c.restore(); P(c, 200, 1290, 1.2, **CAST['eng'], mood='worried', armR=2.2, blink=bk(tg, 1))
def s_record(c, k, tg, b):
    desk_room(c, tg); board(c, 540, 660, 860, 560); rows = b.kw['rows']
    for i, (s, col) in enumerate(rows): M.pin_note(c, 330 + (i % 2) * 420, 600 + (i // 2) * 220, 370, 180, tg - b.at(.12 + .4 * i), [s] if '|' not in s else s.split('|'), seed=i + 2, rot=(-.04, .04)[i % 2], size=46, col=rgb(col)); (tg > b.at(.12 + .4 * i) + .5) and L.plate(c, 330 + (i % 2) * 420, 600 + (i // 2) * 220, 330, 150)
    P(c, 840, 1290, 1.2, **CAST['noc'], mouth=0, armL=1.9, blink=bk(tg))
def s_pools(c, k, tg, b): pools3d(c, tg - b.start, 40, b.dur); tag(c, 540, 400, '634,392 barrels', pop(tg - b.at(.1)), size=80, col=AMBER)
def s_tap(c, k, tg, b):
    c.identity_matrix(); E.cam(c, .7); V.sky(c, '#4ea8de', '#bfe9f5', '#fff3d6', .6); E.cam(c, .85); [V.house(c, 110 + i * 215, 1010, 2.6, ('#e9c46a', '#f4a261', '#e76f51', '#90be6d', '#f9c74f')[i], .7) for i in range(5)]; E.cam(c, 1.0); V.ground(c, 1000, '#cfa36c'); on = b.kw.get('on', 0)
    c.save(); c.translate(540, 1060); rr(c, -20, -230, 40, 260, 10); V.hfill(c, '#9aa5b1', -20, 20, lw=6); rr(c, -20, -230, 130, 38, 14); V.gfill(c, '#9aa5b1', -230, -192, .2, lw=6); rr(c, 74, -214, 34, 60, 8); V.gfill(c, '#9aa5b1', -214, -154, .2, lw=6); line(c, -46, -262, 46, -262, 22); line(c, -46, -262, 46, -262, 13, rgb('#d62828')); c.restore()
    for i in range(4): x = 730 + i * 80; rr(c, x - 30, 1040, 60, 66, 8); V.gfill(c, ('#4cc9f0', '#f72585', '#ffb703', '#80ed99')[i], 1040, 1106, .2, lw=5)
    P(c, 250, 1290, 1.3, **CAST['a'], mouth=b.talk(tg, 'A'), mood=b.kw.get('ma', 'neutral'), armR=b.kw.get('aa', .2), blink=bk(tg)); P(c, 850, 1290, 1.3, **CAST['b'], flip=True, mouth=b.talk(tg, 'B'), mood=b.kw.get('mb', 'neutral'), blink=bk(tg, 1.4))
def s_tiny(c, k, tg, b):
    desert(c, tg); u = tg - b.start; n = 10
    for i in range(100):
        x, y = 130 + i % 10 * 91, 640 + i // 10 * 58; q = pop(u - i * .008)
        if q < .03: continue
        c.save(); c.translate(x, y); c.scale(q, q); rr(c, -24, -44, 48, 48, 8); hot = i == 44; V.hfill(c, '#e63946' if hot else '#31435a', -24, 24, lw=3); c.restore(); hot and glow(c, x, y - 20, 90 + 14 * math.sin(tg * 6), rgb('#ff4d6d'), .7)
    tag(c, 540, 450, 'Hamada: about 1%', pop(tg - b.at(.35)), size=78, col='#ffb3c1')
def s_total(c, k, tg, b):
    desert(c, tg, True); hpipe(c, 1090, tg, 0, cut=200); [valve(c, x, 1090, .8, locked=True) for x in (200, 540, 880)]; notes_fall(c, tg, 540, 1000, 18, 480, 9); meter(c, 540, 500, 434 * (1 if b.kw.get('full') else smooth((tg - b.at(.2)) / 1.4)), '2026 SO FAR, MILLIONS', 130, 3)
def s_quiet(c, k, tg, b):
    desert(c, tg, True); V.stars(c, tg, 60, 4, 700); E.cam(c, 1.0); hpipe(c, 1010, tg, 0, cut=540); valve(c, 540, 1010, 1.75); tag(c, 540, 372, b.kw['lab'], pop(tg - b.at(.35)), size=72, col=AMBER)
BEATS = [
    B('N', 'Somebody turned this wheel.', s_hook, cam=((540, 900, 1.35), (540, 930, 1.15)), fx=[(0, 'ratchet', .8), (.6, 'ratchet', .8), (1, 'boom', .8)], shake=(1, 14)),
    B('N', 'It has cost Libya about 900 dollars a minute, for 44 days.', s_money, 'It has cost Libya about nine hundred dollars a minute. For forty-four days.', fx=[(.2, 'register', .8), (.6, 'cash', .7)]),
    B('N', 'One valve.', card_scene, kw={'lines': [('One valve.', WHITE), ('$56.8 million.', rgb(AMBER))]}, card=True, say='One valve. Fifty-six point eight million dollars.'),
    B('N', 'It sits on the pipe from the Hamada oil field, up to Zawiya on the coast.', s_map, 'It sits on the pipe from the Hamada oil field, up to Za-wee-ya, on the coast.', tr='push', trk=dict(dir='up'), fx=[(.15, 'pop2', .8), (.7, 'pop2', .8)]),
    B('N', 'A pipeline is a chain. Close one link, and the whole field has to stop.', s_map, kw={'shut': True}, fx=[(.4, 'thud', 1)], shake=(.42, 12)),
    B('N', "Why? Because oil can't be parked in a pipe. Keep pumping against a shut valve, and the pressure climbs until something breaks.", s_press, tr='whip', trk=dict(dir='left'), fx=[(.4, 'riser', .6), (.7, 'buzz', .6)]),
    B('N', 'So the pumps went off in the early hours of 30 October.', s_press, 'So the pumps went off, in the early hours of the thirtieth of October.', fx=[(.2, 'down', .8)]),
    B('N', 'Who closed it? The story changed.', s_record, kw={'rows': [('WHO DID IT?', '#1d3557')]}, tr='push', trk=dict(dir='left')),
    B('N', 'First, the state oil company said pressure had jumped, and called it a forced closure. Three weeks later, it blamed an armed group, without naming it.', s_record, kw={'rows': [('30 OCT:|pressure jumped', '#1d3557'), ('21 NOV:|armed group', '#c1121f')]}, fx=[(.12, 'paper', .9), (.52, 'paper', .9)], cam=((540, 900, 1.0), (540, 860, 1.06))),
    B('N', 'By 14 December, 634,392 barrels had never left the ground. That would fill about 40 Olympic swimming pools.', s_pools, 'By the fourteenth of December, six hundred and thirty-four thousand barrels had stayed in the ground. That would fill about forty Olympic swimming pools.', tr='flood', trk=dict(sprite=lambda c: (c.translate(0, 80), A.barrel(c, 0, 0, 1.7, col='#31435a')), size=165, dir='down'), fx=[(.1, 'pop2', .8)]),
    B('N', 'Now picture your street, with one tap.', s_tap, tr='flip'),
    B('A', 'Who closed the tap?', s_tap, kw={'ma': 'angry'}, cam=((270, 980, 1.35), (270, 975, 1.4))),
    B('B', 'Somebody who wants something.', s_tap, cam=((830, 980, 1.35), (830, 975, 1.4))),
    B('A', 'But they need water too!', s_tap, kw={'ma': 'shocked', 'aa': 2.3}, cam=((270, 980, 1.35), (270, 975, 1.4))),
    B('B', 'That is why it works.', s_tap, kw={'mb': 'happy'}, cam=((830, 980, 1.35), (830, 975, 1.4)), fx=[(1.0, 'rimshot', .8)]),
    B('N', 'In Libya, a valve is leverage. Back in 2018, one landowner closed a pipe over pollution, and stopped a quarter of the country\'s oil.', s_hook, 'In Libya, a valve is leverage. Back in twenty eighteen, one landowner closed a pipe over pollution, and stopped about a quarter of the country\'s oil.', tr='whip', trk=dict(dir='left'), kw={'who': 'a'}, fx=[(.6, 'thunk', .7)], cam=((540, 960, 1.0), (540, 940, 1.12))),
    B('N', 'To be fair, Hamada is small. About one percent of Libya\'s output. The world market will not feel it.', s_tiny, 'To be fair, Hamada is small. About one percent of Libya\'s output. The world market will not feel it.', tr='push', trk=dict(dir='up'), fx=[(.35, 'pop2', .8)]),
    B('N', 'But Hamada is not alone. The state company says forced shutdowns have cost over 434 million dollars this year.', s_total, 'But Hamada is not alone. The state company says forced shutdowns have cost more than four hundred and thirty-four million dollars this year, up to the end of November.', tr='carry', trk=dict(sprite=lambda c: valve(c, 0, 60, 1.3), width=420), fx=[(.3, 'cash', .8), (.6, 'thud', .8)]),
    B('N', 'About 4 million barrels.', s_total, 'About four million barrels.', kw={'full': 1}, fx=[(.3, 'gong', .5)]),
    B('N', 'So, what fixes it? Guards on the pipes, a share of the money for the towns they cross, or a second route? Tell me below.', comment_war_scene, kw={'q': ['What keeps the valves open?'], 'opts': [('A', 'Guards', '#ffb3c1'), ('B', 'Share the money', A.LIME), ('C', 'A second route', AMBER)]}, tr='tear', fx=[(.2, 'pop2', 1), (.35, 'pop2', 1), (.6, 'pop2', 1)]),
    B('N', 'As of Monday, nobody has given a date to open it. It is still one wheel. It still needs a few turns.', s_quiet, 'As of Monday, nobody has given a date to open it. It is still one wheel. It still needs a few turns.', kw={'lab': 'reopening: no date'}, tr='iris', fx=[(.3, 'pop2', .6)]),
    B('N', 'Next: tankers on fire, and oil moves one cent.', end_card_scene, kw={'lines': [('NEXT ON THE FEED', (.7, .75, .8), 54), ('Tankers on fire?', WHITE, 92), ('Oil moves 1 cent.', rgb(AMBER), 92)], 'src': 'As of 15 Dec 2026: NOC via Libya Herald, The Rio Times'}, hold=1.2),
]
def cover(c):
    desert(c, 1.3); E.cam(c, 1); [(poly(c, [(540, 1150), (540 + math.cos(i / 24 * TAU) * 1600, 1150 + math.sin(i / 24 * TAU) * 1600), (540 + math.cos(i / 24 * TAU + .12) * 1600, 1150 + math.sin(i / 24 * TAU + .12) * 1600)]), fill(c, WHITE, .12)) for i in range(24)]
    hpipe(c, 1480, 1.3, 0, cut=300); valve(c, 310, 1480, 2.1); person(c, 800, 2080, 3.0, **CAST['eng'], mood='shocked'); T(c, '$56.8M', 540, 500, 230, rgb('#fff275'), outline=(INK, 24), kind=None); T(c, 'ONE VALVE?', 540, 680, 150, WHITE, outline=(INK, 20), kind=None); V.bloom(c.get_target(), .3)
from lib import person
EP = Episode(NAME, 'One Closed Valve Has Cost Libya 56.8 Million Dollars', BEATS, VOICES, rate='+2%', mood='mystery', seed=714, bpm=92, thumb=cover)
EP.post = lambda s: V.bloom(s, .3); EP.vig, EP.acted, EP.lead = .28, True, .08
if __name__ == '__main__': L.main(EP, __file__)
