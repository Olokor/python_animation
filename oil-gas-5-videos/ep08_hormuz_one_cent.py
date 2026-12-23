"""
EP08 - Hormuz: tankers on fire, oil moves one cent (9:16, about 2 min). POST FAST: this story moves by the hour.
FINGERPRINT 80233: entry = a number (one cent); lens = the skeptic; myth vs record; comparisons = a car alarm, an umbrella seller; skit = two traders; ending = open question.
Sources (15 Dec 2026): Reuters 14 Dec (Iran navy claim, CENTCOM denial, not independently verified); CNBC 13 Dec; Anadolu 15 Dec (8 tankers Monday, 2 more overnight, by Iran's count);
UKMTO / Nakilat via Baird Maritime 15 Dec (LNG carrier Al Kharsaah hit, crew safe); Rigzone/Bloomberg 14 Dec (Brent 84.78, +0.01%; -6% Friday; IEA second-biggest surplus on record; Sen quote); CNBC 11 Dec (why it fell).
Only smoke and glow are shown. Nobody is hurt on screen. Claims stay claims.
"""
from newsets import *
from lib import B, Episode, card_scene, comment_war_scene, end_card_scene, person
NAME = 'ep08_hormuz_one_cent'
VOICES = {'N': 'en-US-AndrewMultilingualNeural', 'A': 'en-US-BrianMultilingualNeural', 'B': 'en-US-AvaMultilingualNeural'}
CAST = dict(a=dict(skin='#e0ac7e', shirt='#f1faee', jacket='#1d3557', tie='#e63946', hair='#3b2417', style='short'), b=dict(skin='#7a4b33', shirt='#f1faee', jacket='#6d2e46', hair='#120c08', style='bob', glasses=True), ir=dict(skin='#c08a5e', shirt='#e9ecef', jacket='#3a4a3f', hair='#20140e', beard='full', style='short'), us=dict(skin='#e6b48c', shirt='#e9ecef', jacket='#2b3a67', tie='#8d99ae', hair='#7a5a3a', style='short'), um=dict(skin='#8d5a3b', shirt='#ffb703', pants='#3d405b', hair='#120c08', style='short', hat='cap'))
def s_fire(c, k, tg, b):
    sea_set(c, tg, b.kw.get('dusk', True)); n = b.kw.get('n', 2); [tanker(c, *p, tg, flip=f, smoke=1) for p, f in (((760, 985, .42), True), ((330, 1120, .78), False))[-n:]]; b.kw.get('lab') and top_label(c, b.kw['lab'], lab_alpha(k, b.dur))
def s_cent(c, k, tg, b):
    desk_room(c, tg, night=True); screen_wall(c, tg, '#ffd166', 0, k * 1.3, lab='BRENT, MONDAY'); u = tg - b.at(.35); q = pop(u)
    if u > 0: coin(c, 540, 1010 - 120 * max(0, 1 - clamp(u / .3)), 120 * max(.05, min(q, 1.2)), '1c'); L.plate(c, 540, 1010, 200, 200)
def s_map(c, k, tg, b):
    V.sea(c, -700, tg, '#1d7fb5', '#0b4a75'); E.cam(c, 1.0); G = geo(540, 800, 96, 55.6, 26.2); land(c, G, IRAN, '#d8b98a'); land(c, G, OMAN, '#e8cf9c'); near(c, G, SAUDI, '#d9c08f'); T(c, 'IRAN', *G(57.6, 29.2), 96, WHITE, outline=(INK, 12), kind='label'); T(c, 'OMAN / UAE', *G(55.9, 23.3), 62, WHITE, outline=(INK, 10), kind='label')
    pts = [G(52.2, 26.3), G(54.4, 25.9), G(55.8, 26.25), G(56.45, 26.62), G(56.8, 26.1), G(57.4, 24.7)]; e = trail(c, pts, (tg - b.at(.1)) / 2.2, '#ffd166', 10); e and tanker(c, e[0], e[1], .17, tg); pin(c, *G(56.5, 26.55), 'STRAIT OF HORMUZ', tg - b.at(.45), -58, 54)
def s_claims(c, k, tg, b):
    desk_room(c, tg, '#e5e1da', '#6b5a4a'); podium(c, 290, 1290, 'TEHRAN', '#3f7d5a', **CAST['ir'], mouth=.7 * abs(math.sin(tg * 9)) if b.kw['who'] == 'ir' else 0, mood='neutral', blink=bk(tg)); podium(c, 790, 1290, 'WASHINGTON', '#34508f', **CAST['us'], flip=False, mouth=.7 * abs(math.sin(tg * 9)) if b.kw['who'] == 'us' else 0, blink=bk(tg, 2))
    for s, x, w, r, *y in b.kw['says']: u = tg - b.at(w); y = y[0] if y else 560; u > 0 and PR.plate(c, x, y, s, u, 62, '#fffdf4', rot=r); u > .4 and L.plate(c, x, y, 340, 120)
def s_radar(c, k, tg, b): desk_room(c, tg, night=True); radar(c, 540, 720, 310, tg, [(-.5, -.3), (.2, -.55), (.55, .1), (-.15, .45), (-.6, .3), (.3, .5)], clamp((tg - b.at(.35)) / 2.2)); P(c, 230, 1310, 1.15, **CAST['b'], mood='shocked', blink=bk(tg)); tag(c, 700, 1130, 'tracker: OFF', pop(tg - b.at(.7)), size=66, col='#ffb3c1')
def s_lng(c, k, tg, b): sea_set(c, tg, False); V.lng_carrier(c, 520, 1120, 1.05, tg); u = tg - b.at(.3); u > 0 and [(glow(c, 800, 1020, 130, rgb('#ff8c3a'), .6 * flicker(tg)), [(c.new_path(), c.arc(800 + ph * 150, 1000 - ph * 420, 26 + ph * 84, 0, TAU), c.set_source_rgba(.17, .16, .19, .5 * (1 - ph)), c.fill()) for ph in [(tg * .25 + q / 8) % 1 for q in range(8)]])]; tag(c, 540, 480, b.kw.get('lab', 'crew safe'), pop(tg - b.at(.72)), size=78, col=A.LIME)
def s_drop(c, k, tg, b): desk_room(c, tg, night=True); screen_wall(c, tg, '#ff4d6d', -1, k * 1.4); tag(c, 700, 480, b.kw.get('lab', '-6%'), pop(tg - b.at(.4)), size=96, col='#ffb3c1'); [P(c, x, 1290, 1.2, **CAST[w], flip=f, mood='shocked', armL=2.2, blink=bk(tg, x)) for x, w, f in ((260, 'a', False), (830, 'b', True))]
def s_desk(c, k, tg, b): desk_room(c, tg); V.box(c, 60, 1110, 960, 70, '#8a5f42', 12); P(c, 300, 1320, 1.35, **CAST['a'], mouth=b.talk(tg, 'A'), mood=b.kw.get('ma', 'neutral'), armR=b.kw.get('aa', .2), blink=bk(tg)); P(c, 790, 1320, 1.35, **CAST['b'], flip=True, mouth=b.talk(tg, 'B'), mood=b.kw.get('mb', 'neutral'), armL=b.kw.get('ab', .2), blink=bk(tg, 1.6))
def s_glut(c, k, tg, b): stack3d(c, tg - b.start, b.dur); tag(c, 540, 400, b.kw['lab'], pop(tg - b.at(.45)), size=68, col=AMBER)
def s_alarm(c, k, tg, b):
    c.identity_matrix(); V.sky(c, '#14213d', '#3a3a6a', '#5b4b7a', .6); V.stars(c, tg, 60); E.cam(c, .85); [V.house(c, 60 + i * 240, 1000, 3.0, ('#7f8fb0', '#8f7fa8', '#6f90a0')[i % 3], .9 if i == b.kw.get('wake', 9) else .12) for i in range(5)]; E.cam(c, 1); V.ground(c, 1000, '#4a4a62'); c.save(); c.translate(540 + 5 * math.sin(tg * 50), 1180); on = int(tg * 4) % 2
    rr(c, -250, -110, 500, 110, 30); V.gfill(c, '#d62839', -110, 0, .2, lw=7); poly(c, [(-150, -110), (-100, -200), (110, -200), (170, -110)]); V.gfill(c, '#a8dadc', -200, -110, .15, lw=7); [(c.new_path(), c.arc(x, 0, 46, 0, TAU), fs(c, (.12, .12, .15), 6), c.arc(x, 0, 18, 0, TAU), fs(c, (.7, .72, .76), 4)) for x in (-150, 150)]
    if on: [(glow(c, x, -66, 170, rgb('#ffb703'), .8), c.new_path(), c.arc(x, -66, 16, 0, TAU), fs(c, rgb('#ffd166'), 4)) for x in (-236, 236)]; [(c.new_path(), c.arc(0, -210, 60 + q * 46, math.pi * 1.2, math.pi * 1.8), c.set_source_rgba(1, .85, .4, .9 - q * .25), c.set_line_width(12), c.stroke()) for q in range(3)]
    c.restore()
def s_scale(c, k, tg, b):
    V.sky(c, '#264653', '#2a9d8f', '#e9c46a', .6); E.cam(c, 1); V.ground(c, 1150, '#7a5638'); t = M.keys(tg, [(b.start, -.7), (b.at(.45), -.7), (b.at(.45) + .6, .7, M.snap), (b.at(.8), .7), (b.at(.8) + .7, 0., M.inout)]) if b.kw.get('flip') else .10 * math.sin(tg * 2.2); balance(c, 540, 850, t, lambda c: tanker(c, 0, -30, .22, tg, smoke=.7), lambda c: [A.barrel(c, x, y, .62, col=q) for x, y, q in ((-50, 0, '#1d3557'), (0, 0, '#e63946'), (50, 0, '#2a9d8f'), (-25, -70, '#e0a33a'), (25, -70, '#1d3557'))], 1.0)
    T(c, 'FEAR', 200, 480, 80, WHITE, outline=(INK, 10)); T(c, 'TOO MUCH OIL', 770, 480, 72, rgb(AMBER), outline=(INK, 10))
def s_umb(c, k, tg, b):
    c.identity_matrix(); dry = b.kw.get('dry', 1); V.sky(c, *(('#4ea8de', '#c5ecf7', '#fff3d6') if dry else ('#4a5568', '#718096', '#a0aec0')), .6); V.clouds(c, tg, 520, a=.8); E.cam(c, 1); V.ground(c, 1080, '#b58a5f'); dry or rain(c, tg)
    for i in range(4): x = 420 + i * 170; c.save(); c.translate(x, 1010); c.new_path(); c.arc(0, 0, 80, math.pi, TAU); c.close_path(); V.gfill(c, ('#e63946', '#2a9d8f', '#ffb703', '#7b2cbf')[i], -80, 0, .2, lw=6); line(c, 0, 0, 0, 110, 8); c.restore()
    P(c, 210, 1290, 1.3, **CAST['um'], mood='worried', armR=2.0, blink=bk(tg)); PR.plate(c, 660, 640, b.kw['p'], tg - b.at(.3), 70, '#fffdf4'); tg > b.at(.3) + .4 and L.plate(c, 660, 640, 380, 120)
BEATS = [
    B('N', 'Iran says tankers are burning near the Strait of Hormuz.', s_fire, kw={'n': 2, 'lab': 'HORMUZ, 14 DEC 2026'}, cam=((420, 1000, 1.3), (520, 960, 1.05)), fx=[(0, 'boom', .6)]),
    B('N', 'And the price of oil moved one cent.', s_cent, tr='whip', trk=dict(dir='left'), fx=[(.35, 'ding', 1), (.6, 'pop2', .6)]),
    B('N', 'One cent.', card_scene, 'One cent. Why?', kw={'lines': [('One cent.', WHITE), ('Why?', rgb(AMBER))]}, card=True),
    B('N', 'This is Hormuz. A narrow strip of water, and the only way out of the Gulf by ship.', s_map, tr='push', trk=dict(dir='up'), fx=[(.45, 'pop2', .8)]),
    B('N', 'On Monday, Iran said eight tankers hit sea mines and caught fire. Overnight, it added two more.', s_claims, kw={'who': 'ir', 'says': [('8 TANKERS', 290, .12, -.03), ('+ 2 MORE', 300, .72, .03, 720)]}, tr='push', trk=dict(dir='left'), fx=[(.12, 'pop2', .8), (.72, 'pop2', .8)]),
    B('N', 'Washington says: false. No ship has hit a mine in the recognised lanes.', s_claims, kw={'who': 'us', 'says': [('FALSE', 770, .22, .03)]}, fx=[(.22, 'thud', 1)], shake=(.22, 8)),
    B('N', 'Reuters could not verify the claims. Iran says some tankers had switched off their trackers, so even counting them is hard.', s_radar, 'Reuters could not verify the claims. And Iran says some of the tankers had switched off their trackers. So even counting them is hard.', tr='portal_in', trk=dict(rect=(330, 300, 420, 747), dur=.7), fx=[(.4, 'down', .6), (.7, 'pop2', .6)]),
    B('N', 'One hit is confirmed. A gas carrier from Qatar was struck by something on Monday. Its crew is safe.', s_lng, tr='whip', trk=dict(dir='right'), fx=[(.3, 'thud', .8), (.72, 'ding', .7)]),
    B('N', 'So why is nobody panicking?', s_alarm, kw={'wake': 9}, tr='flip', fx=[(0, 'buzz', .7), (.5, 'buzz', .7)]),
    B('N', 'Think of a car alarm. The first night, the whole street wakes up. By month ten, people turn over and sleep.', s_alarm, fx=[(0, 'buzz', .6), (.4, 'buzz', .4)], cam=((540, 1000, 1.0), (540, 1000, 1.1))),
    B('N', 'This war is in its tenth month. And on Friday, oil fell six percent, because traders saw politics in Washington and Israel turning towards calm.', s_drop, tr='tear', fx=[(.4, 'down', .9)], shake=(.42, 10)),
    B('A', 'Tankers on fire! Buy!', s_desk, kw={'ma': 'shocked', 'aa': 2.4}, tr='push', trk=dict(dir='left'), cam=((330, 980, 1.35), (330, 975, 1.4))),
    B('B', 'Have you seen how much oil is coming next year?', s_desk, cam=((770, 980, 1.35), (770, 975, 1.4))),
    B('A', 'How much?', s_desk, kw={'ma': 'worried'}, cam=((330, 980, 1.4), (330, 975, 1.45))),
    B('B', 'Too much.', s_desk, kw={'mb': 'happy'}, cam=((770, 980, 1.4), (770, 975, 1.45)), fx=[(1, 'rimshot', .8)]),
    B('N', 'That is the real answer. The International Energy Agency expects the second biggest surplus on record in 2027.', s_glut, 'That is the real answer. The International Energy Agency expects the second biggest oil surplus on record, in twenty twenty-seven.', kw={'lab': '2027: 2nd biggest surplus'}, tr='flood', trk=dict(sprite=lambda c: (c.translate(0, 80), A.barrel(c, 0, 0, 1.7, col='#1d5f8a')), size=165, dir='down'), fx=[(.45, 'thud', .8)]),
    B('N', 'So there are two forces. Fear pushes the price up. Too much oil pushes it down. On Monday, they cancelled out.', s_scale, kw={'flip': 1}, tr='push', trk=dict(dir='up'), fx=[(.45, 'thunk', .9)]),
    B('N', 'It is like selling umbrellas. Dark clouds help you. But not if every shop on the street already has a thousand.', s_umb, kw={'p': '1,000 in stock', 'dry': 0}, tr='whip', trk=dict(dir='left'), fx=[(.3, 'pop2', .7)]),
    B('N', 'But some people think the market is too relaxed. One analyst calls it not oversupplied, but "precariously-balanced".', s_scale, 'But some people think the market is too relaxed. Amrita Sen, of Energy Aspects, says it is not oversupplied. She calls it, precariously balanced.', tr='iris', fx=[(.8, 'boing', .5)]),
    B('N', 'So who is right? The traders who shrugged, or the people who say January will hurt? Tell me below.', comment_war_scene, kw={'q': ['Who is right?'], 'opts': [('A', 'The calm traders', A.LIME), ('B', 'The worried ones', '#ffb3c1')]}, tr='tear', fx=[(.2, 'pop2', 1), (.4, 'pop2', 1)]),
    B('N', 'Brent closed Monday at 84 dollars and 78 cents. At least one hit is real. The fear, for now, is on sale.', s_fire, 'Brent closed Monday at eighty-four dollars and seventy-eight cents. At least one hit is real. The fear, for now, is on sale.', kw={'n': 1, 'lab': 'BRENT, 14 DEC: $84.78'}, tr='push', trk=dict(dir='down'), fx=[(.9, 'gong', .5)]),
    B('N', 'Next: a 30 billion dollar plan to skip Hormuz.', end_card_scene, 'Next: a thirty billion dollar plan, to skip Hormuz.', kw={'lines': [('NEXT ON THE FEED', (.7, .75, .8), 54), ('$30 billion', WHITE, 92), ('to skip Hormuz.', rgb(AMBER), 92)], 'src': 'As of 15 Dec 2026: Reuters, CNBC, UKMTO, Anadolu, Rigzone'}, hold=1.2),
]
def cover(c):
    sea_set(c, 1.3, True, 1180); tanker(c, 360, 1330, .9, 1.3, smoke=1); person(c, 800, 2080, 3.0, **CAST['b'], mood='shocked'); T(c, 'TANKERS BURN?', 540, 480, 150, WHITE, outline=(INK, 22), kind=None); T(c, 'OIL: +1 CENT?', 540, 650, 150, rgb('#fff275'), outline=(INK, 22), kind=None); V.bloom(c.get_target(), .3)
EP = Episode(NAME, 'Iran Says Tankers Are Burning and Oil Moved One Cent', BEATS, VOICES, rate='+2%', mood='tense', seed=823, bpm=98, thumb=cover)
EP.post = lambda s: V.bloom(s, .3); EP.vig, EP.acted, EP.lead = .28, True, .08
if __name__ == '__main__': L.main(EP, __file__)
