"""
THE NIGHT THE SKY POWERED THE TELEGRAPH - cartoon documentary test (open/closed loops)
  L1 MAIN   "Batteries unplugged, the line still works. How?"    opens o6, closes d4-d5
  L2 MICRO  "What did Carrington see?"                            opens a3, closes a4
  L3 MICRO  "Why did the wires spark?"                            opens b3, closes b5-b8
  L4 STAKES "2012: it missed. By how much?"                        opens d1-d3 (before L1 closes), closes d6
Motif object: the unplugged battery jar.

Usage:  python video.py all      -> voices (Edge TTS) -> render -> mix -> mp4 + srt
        python video.py stills   -> check pictures in ./stills
Sources: NOAA Research; History.com (C. Klein); NASA Science "Near Miss: The Solar Superstorm of July 2012";
IEEE Spectrum; Lloyd's 2013 solar storm study (up to US$2.6 trillion, North America).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import engine as E
from engine import *
from toolkit import *

VOICES = {'NAR': ('en-US-GuyNeural', '-4%', '-2Hz'), 'BOSTON': ('en-US-AndrewNeural', '+0%', '+0Hz'),
          'PORTLAND': ('en-GB-RyanNeural', '-4%', '+0Hz'), 'KID': ('en-US-AnaNeural', '+0%', '+0Hz')}

L = [
    ('o1', 'NAR', "Boston. Four in the morning, the 2nd of September, 1859.",
     "Boston. Four in the morning, the second of September, eighteen fifty-nine.", 0.1),
    ('o2', 'NAR', "A telegraph operator does something that should switch his line off.", None, 0.1),
    ('o3', 'NAR', "He unplugs the batteries.", None, 0.15),
    ('o4', 'NAR', "And the messages keep coming.", None, 0.2),
    ('o5', 'NAR', "No battery. Still talking.", None, 0.3),
    ('o6', 'NAR', "Something else was pushing power through that wire. Something 150 million kilometres away.",
     "Something else was pushing power through that wire. Something a hundred and fifty million kilometres away.", 0.2),
    ('s1', 'BOSTON', "Portland, are you still there?", None, 0.1),
    ('s2', 'PORTLAND', "Yes. And my battery is sitting in a box under the desk.", None, 0.15),
    ('s3', 'BOSTON', "...Mine too.", "Mine too.", 0.4),
    ('c2', 'CARD', "1 SEPTEMBER 1859, BEFORE NOON", None, 0.0),
    ('a1', 'NAR', "Rewind about seventeen hours. Near London, astronomer Richard Carrington is drawing sunspots.", None, 0.1),
    ('a2', 'NAR', "He never looks straight at the Sun. His telescope throws its image onto a white screen, like a film on a wall.", None, 0.1),
    ('a3', 'NAR', "Then he sees something no one had ever written down. And he runs out of the room to find a witness.", None, 0.2),
    ('k1', 'KID', "Did the Sun break?", None, 0.1),
    ('k2', 'NAR', "Sort of.", None, 0.2),
    ('a4', 'NAR', "Two patches of blinding white light, flaring inside the sunspots. The first solar flare anyone recorded.", None, 0.1),
    ('a5', 'NAR', "By the time he came back with a witness, they were already fading.", None, 0.1),
    ('a6', 'NAR', "Across London, another astronomer, Richard Hodgson, saw the same flash on his own. Two witnesses. No mistake.", None, 0.3),
    ('c3', 'CARD', "THAT NIGHT", None, 0.0),
    ('b1', 'NAR', "That night, the sky lit up where auroras almost never appear. Cuba. Hawaii.", None, 0.1),
    ('b2', 'NAR', "In Boston, people read the newspaper by its light.", None, 0.1),
    ('b3', 'NAR', "But inside the telegraph offices, the machines began to spark.", None, 0.1),
    ('b4', 'NAR', "Operators got shocks. Paper caught fire.", None, 0.1),
    ('s4', 'PORTLAND', "I asked for a quiet night shift.", None, 0.1),
    ('s5', 'BOSTON', "You got a light show.", None, 0.3),
    ('b5', 'NAR', "Here is why. The flare threw a giant cloud of charged gas at Earth.", None, 0.1),
    ('b6', 'NAR', "When it hit, it shook our planet's magnetic field.", None, 0.1),
    ('b7', 'NAR', "And a shaking magnetic field pushes electric current into any long wire.", None, 0.1),
    ('b8', 'NAR', "A telegraph line is more than a hundred kilometres of long wire.", None, 0.2),
    ('b9', 'NAR', "Think of a kitchen tap. You shut your own valve, but someone outside floods the pipes. Water keeps pouring.", None, 0.2),
    ('b10', 'NAR', "The storm became the battery.", None, 0.3),
    ('c4', 'CARD', "23 JULY 2012", None, 0.0),
    ('d1', 'NAR', "In 2012, the Sun threw another storm, at least as strong.", "In twenty twelve, the Sun threw another storm, at least as strong.", 0.1),
    ('d2', 'NAR', "Today the world runs on long wires. Power lines. Undersea cables. Satellites overhead.", None, 0.1),
    ('d3', 'NAR', "It missed us. The question is: by how much?", None, 0.3),
    ('d4', 'NAR', "First, back to Boston. The batteries stayed unplugged, and the line kept working, because the storm itself was feeding the wire.", None, 0.1),
    ('d5', 'NAR', "They sent messages on sky power alone, until the storm calmed down in the morning.", None, 0.2),
    ('d6', 'NAR', "And 2012? That storm crossed Earth's path nine days after we had passed that exact spot.",
     "And twenty twelve? That storm crossed Earth's path nine days after we had passed that exact spot.", 0.1),
    ('d7', 'NAR', "It hit a NASA spacecraft instead.", None, 0.2),
    ('d8', 'NAR', "A 2013 study by Lloyd's put the cost of a hit like that at up to 2.6 trillion dollars, in North America alone.",
     "A twenty thirteen study by Lloyd's put the cost of a hit like that at up to two point six trillion dollars, in North America alone.", 0.2),
    ('d9', 'NAR', "Nine days. That was the margin.", None, 0.3),
    ('d10', 'NAR', "In 1859, the sky ran one telegraph line for a night. Today it would have a lot more wire to choose from.",
     "In eighteen fifty-nine, the sky ran one telegraph line for a night. Today it would have a lot more wire to choose from.", 1.4),
]

TITLE = 'The Night the Sky Powered the Telegraph'
SH = Show(HERE, L, VOICES, TITLE + '.mp4', card_len=1.5)
at, T, sfx = SH.at, SH.T, SH.sfx


def K(i):
    """progress 0..1 through line i"""
    a, b = T[i]; return clamp((E.TNOW - a) / max(0.1, b - a))


def after(i, word=None, d=0.4): return appear(E.TNOW, at(i, word) if word else T[i][0], d)


# ------------------------------------------------------------------ colours
WOOD, WOOD2, WALL = rgb('#5a3b24'), rgb('#3e2717'), rgb('#2c2236')
AUR_G, AUR_R = rgb('#4be08a'), rgb('#e0475a')
BRASS = rgb('#c9a24a')

# ------------------------------------------------------------------ props


def aurora(c, x, y, w, h, tg, a=1.0, n=7):
    """red and green curtains"""
    for j in range(n):
        col = AUR_G if j % 2 == 0 else AUR_R
        xx = x + w * (j + 0.5) / n
        c.move_to(xx - 50, y + h)
        for q in range(0, 11):
            yy = y + h - h * q / 10
            c.line_to(xx - 50 + 40 * math.sin(tg * 0.9 + q * 0.6 + j), yy)
        for q in range(10, -1, -1):
            yy = y + h - h * q / 10
            c.line_to(xx + 50 + 40 * math.sin(tg * 0.9 + q * 0.6 + j + 0.5), yy)
        c.close_path()
        c.set_source_rgba(*col, (0.22 + 0.12 * math.sin(tg * 1.7 + j)) * a); c.fill()


def battery(c, x, y, s=1.0, a=1.0, label=True):
    """the motif: a glass battery jar with two brass terminals"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -55, -120, 110, 120, 12); fs(c, rgb('#bfe3e8'), 5, a)
    c.rectangle(-50, -70, 100, 66); fill(c, rgb('#6fb7a0'), 0.7 * a)
    rr(c, -62, -132, 124, 18, 6); fs(c, rgb('#3b3b44'), 4, a)
    for dx in (-28, 28): rr(c, dx - 8, -152, 16, 22, 4); fs(c, BRASS, 3, a)
    if label: text(c, 'BATTERY', 0, -30, 30, INK, a=a)
    c.restore()


def tel_key(c, x, y, tg, clicking=False, s=1.0):
    """telegraph key + sounder on the desk; clicks when clicking"""
    down = clicking and (math.sin(tg * 19) > 0.2 or math.sin(tg * 7) > 0.85)
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -110, -26, 220, 30, 6); fs(c, rgb('#7a4b2a'), 4)
    rr(c, -40, -50, 20, 26, 4); fs(c, BRASS, 3)
    ang = 0.06 if down else -0.08
    c.save(); c.translate(-30, -46); c.rotate(ang); rr(c, -10, -10, 130, 14, 6); fs(c, BRASS, 3)
    c.arc(118, -3, 15, 0, 2 * math.pi); fs(c, INK, 2); c.restore()
    c.restore()
    return down


def tape(c, x, y, tg, run=False, burn=0.0):
    """paper tape coming off a roll; burn 0..1 curls and smokes it"""
    c.arc(x, y - 40, 40, 0, 2 * math.pi); fs(c, (0.96, 0.94, 0.86), 4)
    c.arc(x, y - 40, 10, 0, 2 * math.pi); fill(c, INK)
    off = (tg * 120) % 40 if run else 0
    c.rectangle(x + 30, y - 18, 170, 18); fs(c, (0.96, 0.94, 0.86), 3)
    for k in range(7):
        xx = x + 50 + k * 36 - off
        if x + 34 < xx < x + 190: c.rectangle(xx, y - 12, 10 + (k % 2) * 14, 5); fill(c, INK)
    if burn > 0:
        c.rectangle(x + 120, y - 22, 80, 24); fill(c, rgb('#2a1a10'), burn)
        fire(c, tg, x + 160, y - 16, 0.35 * burn)
        steam(c, tg, x + 160, y - 60, burn)


def sparks(c, x, y, tg, a=1.0, seed=0):
    if a <= 0: return
    r_ = np.random.default_rng(int(tg * 15) + seed)
    glow(c, x, y, 130, (1, 0.95, 0.6), 0.5 * a)
    for j in range(9):
        ang = r_.uniform(0, 2 * math.pi); ln = r_.uniform(30, 90)
        line(c, x, y, x + math.cos(ang) * ln, y + math.sin(ang) * ln, 4, (1, 0.95, 0.5), a)
    star(c, x, y, 26, 10, 8); fill(c, (1, 1, 0.85), a)


def window(c, x, y, w, h, tg, view='aurora'):
    rr(c, x - 14, y - 14, w + 28, h + 28, 6); fs(c, WOOD2, 6)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    if view == 'aurora':
        vgrad(c, x, y, w, h, rgb('#120c22'), rgb('#2a1530'))
        aurora(c, x - 40, y - 20, w + 80, h * 0.85, tg)
        for j in range(6): c.rectangle(x + j * w / 6, y + h - 60 - (j * 37) % 60, w / 6 - 8, 120); fill(c, rgb('#0d0a14'))
    else:
        vgrad(c, x, y, w, h, rgb('#0b1430'), rgb('#22305a'))
        for j in range(7):
            bh = 120 + (j * 53) % 160; c.rectangle(x + j * w / 7, y + h - bh, w / 7 - 6, bh); fill(c, rgb('#151b2e'))
            city_windows(c, x + j * w / 7, y + h - bh, w / 7 - 6, bh, seed=j)
    c.restore()
    line(c, x + w / 2, y, x + w / 2, y + h, 8, WOOD2); line(c, x, y + h / 2, x + w, y + h / 2, 8, WOOD2)


def office_room(c, tg, view='aurora', lamp=1.0):
    cam(c, 0.7)
    vgrad(c, -500, -400, W + 1000, 1300, rgb('#3b2c3e'), WALL)
    for k in range(-6, 30): line(c, -400 + k * 90, -400, -400 + k * 90, 760, 3, (0, 0, 0), 0.12)
    window(c, 1280, 110, 420, 380, tg, view)
    if view == 'aurora': glow(c, 1490, 300, 520, AUR_G, 0.12)
    wall_clock(c, 980, 200, 70, 4.0 + (tg / 3600))
    cam(c, 1.0)
    c.rectangle(-500, 760, W + 1000, 700); fill(c, rgb('#3a271a'))
    for k in range(-6, 30): line(c, -400 + k * 120, 760, -600 + k * 120, 1400, 3, (0, 0, 0), 0.15)


def desk(c, x0, x1, top=700):
    rr(c, x0, top, x1 - x0, 40, 6); fs(c, WOOD, 5)
    c.rectangle(x0 + 20, top + 40, 40, 300); fs(c, WOOD2, 4); c.rectangle(x1 - 60, top + 40, 40, 300); fs(c, WOOD2, 4)


def lamp(c, x, y, tg):
    line(c, x, y, x, y - 40, 8, WOOD2)
    glow(c, x, y - 60, 380, rgb('#ffcf87'), 0.32 * flicker(tg, 2))
    rr(c, x - 24, y - 20, 48, 20, 6); fs(c, BRASS, 3)
    c.save(); c.translate(x, y - 60); c.scale(0.8, 1.2); c.arc(0, 0, 34, 0, 2 * math.pi); c.restore()
    fs(c, rgb('#fff2c8'), 4, 0.85)


BOSTON_OP = dict(shirt='#e9e2cf', jacket=None, pants='#3a3442', hair='#3a2414', style='slick', beard='stubble', tie='#7a1f2b')
PORTLAND_OP = dict(shirt='#c9d6e8', pants='#2f3a2f', hair='#8a4a22', style='curly', beard='full', tie=None)


def operator(c, x, who, mood='neutral', armR=-0.9, flip=False, jump=0.0):
    kw = dict(BOSTON_OP if who == 'BOSTON' else PORTLAND_OP)
    person(c, x, 990 - jump, 1.18, mouth=SH.talk(who, E.TNOW), blink=blinking(E.TNOW, 0.4 if who == 'BOSTON' else 1.3),
           mood=mood, armR=armR, armL=0.2, flip=flip, **kw)


def office_scene(who='BOSTON', batt=0.0, click=False, spark=0.0, burn=0.0, mood='neutral', view='aurora', jump=0.0, label=None,
                 lbl_t=None):
    """the telegraph office. batt: 0 = battery wired to the key, 1 = unplugged and boxed under the desk"""
    def draw(c, t, tg):
        office_room(c, tg, view)
        lamp(c, 300, 560, tg)
        desk(c, 620, 1300, top=780)
        operator(c, 470, who, mood, armR=1.25 if not jump else 2.4, jump=jump * 60 * abs(math.sin(tg * 9)))
        down = tel_key(c, 780, 780, tg, clicking=click)
        tape(c, 960, 780, tg, run=click, burn=burn)
        # box under the desk + battery jar(s)
        bx, by = 960, 1060
        b = smooth(batt)
        jx, jy = lerp(1220, bx, b), lerp(780, by - 6, b)
        if b < 0.98:
            for j, dx in enumerate((-20, 20)):
                line(c, 810 + dx, 770, jx + (28 if j else -28), jy - 150, 4, rgb('#2a2a2a'))
        else:
            line(c, 800, 770, 840, 850, 4, rgb('#2a2a2a')); line(c, 820, 770, 870, 860, 4, rgb('#2a2a2a'))
        battery(c, jx, jy, 0.9)
        if b > 0.6:
            rr(c, bx - 110, by - 70, 220, 90, 6); fs(c, rgb('#8a6a42'), 5)
            text(c, 'UNPLUGGED', bx, by - 15, 34, INK)
        if spark > 0: sparks(c, 810, 730, tg, spark)
        if down and click: steam(c, tg, 900, 640, 0.0)
        if click and spark == 0:
            for j in range(3):
                ph = (tg * 1.2 + j / 3) % 1
                text(c, ('dot', 'dash', 'dot')[j], 860 + ph * 260, 700 - ph * 160, 34, (1, 0.95, 0.7), a=(1 - ph) * 0.9)
        screen(c); vignette(c, 0.55)
        if label: SH.fade_label(c, label, lbl_t if lbl_t is not None else T['o1'][0])
        SH.fin(c, tg, 0.4)
    return draw


def split_skit(c, t, tg):
    office_room(c, tg)
    c.rectangle(940, -400, 40, 1800); fill(c, WOOD2)
    for x, who, flip in ((480, 'BOSTON', False), (1440, 'PORTLAND', True)):
        d = -1 if flip else 1
        desk(c, x - 60 if not flip else x - 320, x + 320 if not flip else x + 60, top=780)
        operator(c, x - 230 * d, who, 'shocked' if (who == 'BOSTON' and E.TNOW > T['s3'][0] - 0.2) else 'neutral', flip=flip, armR=1.25)
        tel_key(c, x + 60 * d, 780, tg, clicking=SH.speaking(who, tg), s=0.9)
        rr(c, x + 130 * d - 110, 1000, 220, 90, 6); fs(c, rgb('#8a6a42'), 5)
        battery(c, x + 130 * d, 1006, 0.7, label=False)
        text(c, 'UNPLUGGED', x + 130 * d, 1060, 30, INK)
    screen(c)
    for x, s in ((420, 'BOSTON'), (1450, 'PORTLAND')):
        rr(c, x - 150, 60, 300, 64, 10); c.set_source_rgba(0, 0, 0, 0.6); c.fill(); text(c, s, x, 106, 46, YEL)
    vignette(c, 0.5); SH.fin(c, tg, 0.4)


def typed(i, rows):
    """black typed card on narrator line i. rows: [(text, colour)]"""
    def draw(c, t, tg):
        a, b = T[i]; n = len(rows); span = (b - a) * 0.65 / n
        ys = [H / 2 - 60 * (n - 1) + 120 * j + 30 for j in range(n)]
        typed_card(c, tg, [(s, a + j * span, a + (j + 0.8) * span, ys[j], 120, col) for j, (s, col) in enumerate(rows)])
    return draw


def space_far(c, t, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#05060f'), rgb('#0d0f24'))
    for j in range(90): c.arc((j * 211) % 2600 - 300, (j * 137) % 1500 - 200, 1.5 + j % 3, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.5)
    cam(c, 1.0)
    glow(c, 260, 540, 520, rgb('#ffb347'), 0.6); c.arc(260, 540, 170, 0, 2 * math.pi); fs(c, rgb('#ffcc4d'), 6)
    k = after('o6', 'something a hundred', 0.6)
    line(c, 470, 540, lerp(470, 1500, k), 540, 6, YEL);
    c.arc(1640, 540, 90, 0, 2 * math.pi); fs(c, rgb('#3f7fd1'), 5)
    c.save(); c.translate(1620, 520); c.scale(1.2, 0.8); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore(); fill(c, rgb('#5fb86a'))
    label_tag(c, 985, 450, '150,000,000 km', back((tg - at('o6', 'a hundred and fifty')) / 0.45), size=70, rot=-0.05)
    screen(c); vignette(c, 0.5); SH.fin(c, tg, 0.4)


CARR = dict(shirt='#e9e2cf', jacket='#2b2b33', pants='#2b2b33', hair='#3a2414', style='short', beard='full', tie='#2b2b33')


def observatory(flare=0.0, run=False, kid=False):
    def draw(c, t, tg):
        cam(c, 0.7)
        vgrad(c, -500, -400, W + 1000, 1300, rgb('#d9c7a3'), rgb('#bfa77c'))
        c.rectangle(1450, -400, 240, 900); fill(c, rgb('#fff3cf'))           # roof slit with daylight
        glow(c, 1570, 200, 500, rgb('#fff3cf'), 0.4)
        cam(c, 1.0)
        c.rectangle(-500, 800, W + 1000, 700); fill(c, rgb('#8a6a42'))
        # telescope on a tripod, beam onto the screen
        line(c, 1500, 1000, 1560, 640, 8, WOOD2); line(c, 1640, 1000, 1580, 640, 8, WOOD2)
        c.save(); c.translate(1570, 600); c.rotate(-0.55); rr(c, -40, -230, 80, 330, 18); fs(c, BRASS, 5); c.restore()
        c.move_to(1440, 640); c.line_to(820, 300); c.line_to(820, 720); c.close_path(); c.set_source_rgba(1, 1, 0.85, 0.12); c.fill()
        rr(c, 400, 200, 440, 560, 6); fs(c, (0.98, 0.97, 0.93), 6)          # the white screen
        line(c, 620, 760, 620, 1000, 10, WOOD2)
        c.arc(620, 470, 190, 0, 2 * math.pi); fs(c, rgb('#fff6d0'), 4)
        for (sx, sy, r) in ((560, 430, 26), (600, 452, 18), (640, 420, 14), (690, 520, 20)):
            c.arc(sx, sy, r, 0, 2 * math.pi); fill(c, rgb('#3a2a1a'))
        fk = flare(tg) if callable(flare) else flare
        if fk > 0:
            for (sx, sy) in ((578, 440), (622, 446)):
                glow(c, sx, sy, 120 * fk, (1, 1, 1), 0.9 * fk)
                c.save(); c.translate(sx, sy); c.scale(1.6, 0.8); c.arc(0, 0, 16 * fk, 0, 2 * math.pi); c.restore(); fill(c, (1, 1, 1), fk)
        # sketch pad on a stand
        line(c, 1290, 700, 1290, 1000, 8, WOOD2)
        rr(c, 1190, 560, 200, 150, 6); fs(c, (0.96, 0.94, 0.86), 4)
        c.arc(1290, 635, 52, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        for (sx, sy) in ((1275, 622), (1295, 630), (1310, 615)): c.arc(sx, sy, 6, 0, 2 * math.pi); fill(c, INK)
        rk = run(tg) if callable(run) else (1.0 if run else 0.0)
        px = lerp(1000, 2300, ease_in(rk))
        person(c, px, 1020, 1.15, flip=rk > 0, walk=1.0 if rk > 0 else 0.0, mood='shocked' if fk > 0.3 else 'neutral',
               armR=-0.6 if rk == 0 else 2.4, blink=blinking(tg, 2.2), **CARR)
        if kid:
            person(c, 230, 1030, 0.7, skin='#c98e63', shirt='#e0475a', hair='#1b120d', style='bob', mood='shocked' if not SH.speaking('KID', tg) else 'neutral',
                   mouth=SH.talk('KID', E.TNOW), blink=blinking(tg, 0.3), armR=2.2)
        screen(c); vignette(c, 0.35)
        SH.fade_label(c, 'Richard Carrington, astronomer', T['a1'][0] + 0.5)
        SH.fin(c, tg, 0.3)
    return draw


def two_witnesses(c, t, tg):
    vgrad(c, -500, -400, W + 1000, 1500, rgb('#d9c7a3'), rgb('#bfa77c'))
    c.rectangle(940, -400, 40, 1800); fill(c, WOOD2)
    for x, nm, kw in ((480, 'Carrington', CARR),
                      (1440, 'Hodgson', dict(shirt='#e9e2cf', jacket='#4a3b2a', pants='#2b2b33', hair='#6a6a6a', style='bald', beard='stubble', hat='tophat'))):
        rr(c, x - 170, 200, 260, 300, 6); fs(c, (0.98, 0.97, 0.93), 5)
        c.arc(x - 40, 350, 110, 0, 2 * math.pi); fs(c, rgb('#fff6d0'), 3)
        k = after('a6', 'same flash', 0.3) * (0.7 + 0.3 * math.sin(tg * 14))
        glow(c, x - 50, 340, 90, (1, 1, 1), 0.9 * k); c.arc(x - 50, 340, 14 * k + 0.1, 0, 2 * math.pi); fill(c, (1, 1, 1), k)
        person(c, x + 200, 1000, 1.05, mood='shocked' if k > 0.2 else 'neutral', armR=-2.4 if False else 2.2, flip=True, blink=blinking(tg, x), **kw)
        rr(c, x - 140, 560, 280, 64, 10); c.set_source_rgba(0, 0, 0, 0.6); c.fill(); text(c, nm, x, 606, 48, YEL)
    k2 = back((tg - at('a6', 'two witnesses')) / 0.45)
    label_tag(c, 960, 860, '2 WITNESSES', k2, size=74, rot=-0.06)
    screen(c); vignette(c, 0.35); SH.fin(c, tg, 0.3)


def palm_scene(c, t, tg):
    place = 'HAWAII' if tg > at('b1', 'hawaii') - 0.1 else ('CUBA' if tg > at('b1', 'cuba') - 0.1 else None)
    cam(c, 0.6)
    vgrad(c, -500, -400, W + 1000, 1300, rgb('#0a0a1e'), rgb('#251232'))
    aurora(c, -300, -150, W + 600, 820, tg, 1.4, 9)
    cam(c, 1.0)
    c.rectangle(-500, 860, W + 1000, 600); fill(c, rgb('#121022') if place != 'HAWAII' else rgb('#1a1424'))
    for px, sc in ((380, 1.0), (1560, 0.8)):
        c.move_to(px, 900); c.curve_to(px + 30 * sc, 700, px + 10 * sc, 520, px + 60 * sc, 380)
        c.set_source_rgb(*rgb('#2a1d14')); c.set_line_width(26 * sc); c.stroke()
        for j in range(6):
            ang = -2.6 + j * 0.45
            c.move_to(px + 60 * sc, 380); c.curve_to(px + 60 * sc + math.cos(ang) * 110 * sc, 380 + math.sin(ang) * 60 * sc,
                                                  px + 60 * sc + math.cos(ang) * 200 * sc, 380 + math.sin(ang) * 30 * sc + 80 * sc,
                                                  px + 60 * sc + math.cos(ang) * 230 * sc, 380 + 120 * sc)
            c.set_source_rgb(*rgb('#16301e')); c.set_line_width(18 * sc); c.stroke()
    person(c, 960, 1000, 1.05, skin='#a46a42', shirt='#f2e8d0', hair='#1b120d', style='short', mood='shocked', armR=2.6, armL=0.3,
           blink=blinking(tg, 1.1))
    screen(c)
    if place:
        rr(c, 760, 190, 400, 110, 14); c.set_source_rgba(0, 0, 0, 0.6); c.fill(); text(c, place, 960, 270, 90, YEL)
    vignette(c, 0.45); SH.fin(c, tg, 0.3)


def boston_street(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -500, -400, W + 1000, 1300, rgb('#140a1c'), rgb('#3a1424'))
    aurora(c, -300, -150, W + 600, 700, tg, 1.3, 8)
    for j in range(8):
        bh = 260 + (j * 71) % 200; c.rectangle(-300 + j * 330, 820 - bh, 300, bh + 100); fill(c, rgb('#1d1626'))
        city_windows(c, -300 + j * 330, 820 - bh, 300, bh, seed=j, col='#ffcf87', a=0.4)
    cam(c, 1.0)
    c.rectangle(-500, 860, W + 1000, 600); fill(c, rgb('#2a2230'))
    glow(c, 960, 500, 700, AUR_R, 0.12)
    person(c, 820, 1020, 1.2, shirt='#e9e2cf', jacket='#3b4a6b', hair='#2a1d16', style='short', hat='tophat',
           armL=-1.6, armR=-1.6, blink=blinking(tg, 0.9))
    rr(c, 640, 600, 330, 230, 4); fs(c, (0.94, 0.92, 0.84), 4)
    text(c, 'THE DAILY NEWS', 805, 650, 38, INK)
    for j in range(5): line(c, 665, 690 + j * 26, 945 - (j % 2) * 60, 690 + j * 26, 6, INK, 0.5)
    person(c, 1300, 1020, 1.1, shirt='#b04a5a', hair='#6a3a1a', style='bun', mood='happy', armR=2.6, flip=True, blink=blinking(tg, 2.1))
    screen(c); SH.fade_label(c, 'BOSTON, 2 SEPT 1859', T['b2'][0]); vignette(c, 0.45); SH.fin(c, tg, 0.3)


def earth_field(c, t, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#05060f'), rgb('#0d0f24'))
    for j in range(80): c.arc((j * 211) % 2600 - 300, (j * 137) % 1500 - 200, 1.5 + j % 3, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.5)
    cam(c, 1.0)
    ex, ey = 1260, 540
    hit = at('b6', 'when it hit')
    cx = lerp(-300, ex - 420, smooth((tg - T['b5'][0] - 0.8) / max(0.5, hit - T['b5'][0] - 0.8)))
    wob = 0.0 if tg < hit else 0.12 * math.sin((tg - hit) * 9) * math.exp(-(tg - hit) * 0.25) + 0.05 * math.sin(tg * 5)
    for j in range(5):
        r = 220 + j * 70
        for side in (-1, 1):
            c.save(); c.translate(ex + side * r * 0.55, ey); c.scale(0.55 * (1 - side * wob * (j + 1)), 1.0)
            c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*rgb('#8ec9ff'), 0.45 - j * 0.06); c.set_line_width(5); c.stroke()
    c.arc(ex, ey, 160, 0, 2 * math.pi); fs(c, rgb('#3f7fd1'), 6)
    for (dx, dy, r) in ((-40, -40, 60), (50, 30, 50), (-20, 80, 30)):
        c.arc(ex + dx, ey + dy, r, 0, 2 * math.pi); fill(c, rgb('#5fb86a'))
    if tg > T['b5'][0] + 0.5:
        for j in range(14):
            yy = 540 + 260 * math.sin(j * 1.7); xx = cx + 120 * math.cos(j * 2.3)
            c.arc(xx, yy, 50 + 20 * math.sin(j), 0, 2 * math.pi); fill(c, rgb('#ff8a3c'), 0.35)
        glow(c, cx, 540, 300, rgb('#ff9a3c'), 0.4)
        text(c, 'charged gas', cx, 210, 54, YEL)
    label_tag(c, ex, 900, 'MAGNETIC FIELD', back((tg - at('b6', 'magnetic')) / 0.45), size=60, rot=0.04)
    screen(c); vignette(c, 0.5); SH.fin(c, tg, 0.3)


def wire_map(c, t, tg):
    vgrad(c, -500, -400, W + 1000, H + 800, rgb('#e9dcb8'), rgb('#d3c095'))
    c.move_to(1500, -100); c.curve_to(1300, 300, 1450, 500, 1200, 700); c.curve_to(1100, 820, 1300, 1000, 1150, 1200)
    c.line_to(2400, 1200); c.line_to(2400, -100); c.close_path(); fs(c, rgb('#8fb8c9'), 5)
    text(c, 'ATLANTIC', 1750, 700, 60, rgb('#3b5b7a'))
    bx, by, px, py = 1010, 860, 1250, 230
    k = after('b8', 'telegraph', 0.8)
    for j in range(9):
        f = j / 8; x, y = lerp(bx, px, f) - 60 * math.sin(f * math.pi), lerp(by, py, f)
        line(c, x, y, x, y + 60, 6, WOOD2); line(c, x - 18, y + 8, x + 18, y + 8, 5, WOOD2)
    c.move_to(bx, by)
    for j in range(1, 41):
        f = j / 40; c.line_to(lerp(bx, px, f) - 60 * math.sin(f * math.pi), lerp(by, py, f))
    glowing = tg > at('b7', 'pushes')
    c.set_source_rgb(*(YEL if glowing else INK)); c.set_line_width(7 if glowing else 4); c.stroke()
    if glowing:
        for j in range(6):
            f = ((tg * 0.35 + j / 6) % 1); x, y = lerp(bx, px, f) - 60 * math.sin(f * math.pi), lerp(by, py, f)
            glow(c, x, y, 60, (1, 0.9, 0.4), 0.7); c.arc(x, y, 9, 0, 2 * math.pi); fill(c, (1, 1, 0.8))
    for (x, y, nm) in ((bx, by, 'BOSTON'), (px, py, 'PORTLAND')):
        c.arc(x, y, 18, 0, 2 * math.pi); fs(c, RED, 4); text(c, nm, x - 140, y + 14, 56, INK)
    label_tag(c, 600, 500, '100+ km of wire', back((tg - at('b8', 'hundred kilometres')) / 0.45), size=66)
    text(c, 'current from the storm', 600, 300, 50, INK, a=appear(tg, at('b7', 'pushes')))
    screen(c); vignette(c, 0.25); SH.fin(c, tg, 0.2)


def kitchen(c, t, tg):
    vgrad(c, -500, -400, W + 1000, 1300, rgb('#cfe3d8'), rgb('#a9c7b8'))
    for x in range(-400, 2400, 80):
        for y in range(-400, 760, 80): c.rectangle(x, y, 78, 78); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
    c.rectangle(-500, 760, W + 1000, 700); fill(c, rgb('#7a5a3a'))
    rr(c, 500, 640, 760, 60, 6); fs(c, rgb('#dcdcdc'), 5)                 # counter + sink
    rr(c, 700, 600, 360, 60, 10); fs(c, rgb('#b8c4cc'), 5)
    line(c, 900, 600, 900, 430, 16); line(c, 900, 600, 900, 430, 9, rgb('#aab3ba'))
    line(c, 900, 430, 820, 430, 16); line(c, 820, 430, 820, 470, 16); line(c, 900, 430, 820, 430, 9, rgb('#aab3ba'))
    pour = 1.0
    for j in range(14):
        yy = 480 + ((tg * 500 + j * 30) % 140)
        line(c, 818 + 3 * math.sin(j), yy, 818, yy + 20, 10, rgb('#5aa9e6'), 0.8 * pour)
    # your valve (closed) under the counter
    line(c, 900, 700, 900, 980, 16); line(c, 900, 700, 900, 980, 9, rgb('#aab3ba'))
    c.arc(900, 860, 40, 0, 2 * math.pi); fs(c, RED, 5)
    kv = after('b9', 'shut your', 0.3)
    c.save(); c.translate(900, 860); c.rotate(kv * math.pi / 2); line(c, -60, 0, 60, 0, 12, INK); c.restore()
    label_tag(c, 650, 920, 'YOUR VALVE: OFF', back((tg - at('b9', 'shut your')) / 0.45), size=46, rot=-0.04)
    # outside pipe pushing water in
    kp = after('b9', 'floods', 0.3)
    line(c, 900, 760, 1900, 760, 18); line(c, 900, 760, 1900, 760, 10, rgb('#aab3ba'))
    for j in range(5):
        f = ((tg * 0.6 + j / 5) % 1)
        x = lerp(1850, 940, f); poly(c, [(x, 740), (x - 30, 760), (x, 780)]); fill(c, rgb('#5aa9e6'), kp)
    label_tag(c, 1500, 640, 'OUTSIDE: THE STORM', back((tg - at('b9', 'floods')) / 0.45), size=46, rot=0.04, col='#ff9a3c')
    person(c, 1250, 1020, 1.1, shirt='#6b8f3a', hair='#2a1d16', style='short', mood='shocked' if tg > at('b9', 'keeps') else 'neutral',
           armR=0.9, flip=True, blink=blinking(tg, 0.5))
    screen(c); vignette(c, 0.3); SH.fin(c, tg, 0.2)


def orbit_scene(mode='launch'):
    def draw(c, t, tg):
        cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#05060f'), rgb('#0d0f24'))
        for j in range(90): c.arc((j * 211) % 2600 - 300, (j * 137) % 1500 - 200, 1.5 + j % 3, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.5)
        cam(c, 1.0)
        sx, sy, rx, ry = 760, 540, 640, 380
        glow(c, sx, sy, 360, rgb('#ffb347'), 0.6); c.arc(sx, sy, 100, 0, 2 * math.pi); fs(c, rgb('#ffcc4d'), 5)
        c.save(); c.translate(sx, sy); c.scale(rx / 100, ry / 100); c.arc(0, 0, 100, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 1, 1, 0.35); c.set_dash([14, 14]); c.set_line_width(4); c.stroke(); c.set_dash([])
        hit_ang = -0.25
        gap = 9 / 365 * 2 * math.pi * 3.0          # drawn 3x wider so 9 days is visible
        earth_ang = hit_ang + gap * (1 if mode != 'launch' else smooth((tg - T['d1'][0]) / 3.0))
        if mode == 'launch':
            kc = smooth((tg - at('d1', 'threw')) / 2.2)
        else:
            kc = 1.0
        ex, ey = sx + rx * math.cos(earth_ang), sy + ry * math.sin(earth_ang)
        hx, hy = sx + rx * math.cos(hit_ang), sy + ry * math.sin(hit_ang)
        # the cloud along the hit direction
        dx, dy = hx - sx, hy - sy
        for j in range(10):
            f = kc * (0.6 + 0.08 * j / 10 * 5) if kc < 1 else 1.0 + 0.04 * j
            px, py = sx + dx * f * 0.98, sy + dy * f * 0.98
            c.arc(px + 30 * math.sin(j * 2.1), py + 30 * math.cos(j * 1.7), 40 + 10 * (j % 3), 0, 2 * math.pi)
            fill(c, rgb('#ff8a3c'), 0.25 * min(1, kc * 2))
        c.arc(ex, ey, 42, 0, 2 * math.pi); fs(c, rgb('#3f7fd1'), 4); text(c, 'EARTH', ex + 10, ey - 60, 44, (1, 1, 1))
        if mode == 'gap':
            ka = after('d6', 'nine days', 0.6)
            c.save(); c.translate(sx, sy); c.scale(rx / 100, ry / 100)
            c.arc(0, 0, 100, hit_ang, hit_ang + gap * ka); c.restore()
            c.set_source_rgb(*YEL); c.set_line_width(10); c.stroke()
            label_tag(c, hx + 120, hy - 150, '9 DAYS', back((tg - at('d6', 'nine days')) / 0.45), size=80)
            c.arc(hx, hy, 18, 0, 2 * math.pi); fs(c, RED, 4)
        if mode == 'question':
            label_tag(c, 1500, 900, 'MISSED BY ... ?', back((tg - at('d3', 'how much')) / 0.45), size=70, col='#ff9a3c')
        screen(c); vignette(c, 0.45); SH.fin(c, tg, 0.3)
    return draw


def modern_city(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -500, -400, W + 1000, 1300, rgb('#141c3a'), rgb('#3a2a5a'))
    for j in range(60): c.arc((j * 211) % 2600 - 300, (j * 97) % 500 - 200, 1.5, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.5)
    for j in range(10):
        bh = 260 + (j * 71) % 260; c.rectangle(-300 + j * 260, 740 - bh, 230, bh + 100); fill(c, rgb('#1d2240'))
        city_windows(c, -300 + j * 260, 740 - bh, 230, bh, seed=j, col='#9ad1ff', a=0.55)
    cam(c, 1.0)
    c.rectangle(-500, 760, W + 1000, 140); fill(c, rgb('#252a3a'))
    c.rectangle(-500, 900, W + 1000, 600); fill(c, rgb('#16345a'))                       # sea
    k1 = after('d2', 'power lines', 0.4)
    for x in (200, 760, 1320, 1880):
        poly(c, [(x - 50, 760), (x, 380), (x + 50, 760)]); c.set_source_rgba(*INK, k1); c.set_line_width(7); c.stroke()
        line(c, x - 90, 440, x + 90, 440, 6, INK, k1)
    for side in (-1, 1):
        c.move_to(-400, 440);
        for x in (200, 760, 1320, 1880, 2400):
            c.curve_to(x - 280, 520, x - 280, 520, x + side * 80 * 0, 440)
        c.set_source_rgba(*INK, k1); c.set_line_width(3); c.stroke()
    k2 = after('d2', 'undersea', 0.4)
    c.move_to(-400, 1080); c.curve_to(500, 1000, 1400, 1140, 2400, 1040); c.set_source_rgba(*YEL, k2); c.set_line_width(9); c.stroke()
    k3 = after('d2', 'satellites', 0.4)
    sxp = 400 + ((tg * 60) % 1400)
    c.save(); c.translate(sxp, 150); rr(c, -26, -20, 52, 40, 6); fs(c, rgb('#c9c9d1'), 3, k3)
    for d in (-1, 1): c.rectangle(d * 30 + (0 if d > 0 else -90), -14, 90, 28); fs(c, rgb('#3a5aa8'), 3, k3)
    c.restore()
    label_tag(c, 760, 330, 'POWER LINES', back((tg - at('d2', 'power lines')) / 0.45), size=46)
    label_tag(c, 1200, 980, 'UNDERSEA CABLES', back((tg - at('d2', 'undersea')) / 0.45), size=46, rot=0.04)
    label_tag(c, sxp, 260, 'SATELLITES', back((tg - at('d2', 'satellites')) / 0.45), size=46, rot=0.03)
    screen(c); vignette(c, 0.4); SH.fin(c, tg, 0.3)


def probe_hit(c, t, tg):
    cam(c, 0.6); vgrad(c, -500, -400, W + 1000, H + 800, rgb('#05060f'), rgb('#0d0f24'))
    for j in range(90): c.arc((j * 211) % 2600 - 300, (j * 137) % 1500 - 200, 1.5 + j % 3, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.5)
    cam(c, 1.0)
    hit = at('d7', 'hit')
    cx = lerp(-400, 1100, smooth((tg - T['d7'][0] + 0.6) / max(0.4, hit - T['d7'][0] + 0.6)))
    for j in range(12):
        c.arc(cx - 200 + 60 * math.cos(j * 2.3), 540 + 240 * math.sin(j * 1.7), 60, 0, 2 * math.pi); fill(c, rgb('#ff8a3c'), 0.3)
    c.save(); c.translate(1200, 540); c.rotate(0.1 * math.sin(tg * 6) if tg > hit else 0)
    rr(c, -70, -60, 140, 120, 10); fs(c, BRASS, 5)
    for d in (-1, 1): c.rectangle(-70 - 230 if d < 0 else 70, -40, 230, 80); fs(c, rgb('#3a5aa8'), 4)
    c.restore()
    if tg > hit: sparks(c, 1130, 520, tg, 1 - clamp((tg - hit) / 1.5), 3)
    rr(c, 940, 700, 520, 70, 10); c.set_source_rgba(0, 0, 0, 0.6); c.fill(); text(c, 'NASA STEREO-A probe', 1200, 750, 50, YEL)
    screen(c); vignette(c, 0.45); SH.fin(c, tg, 0.3)


def price_scene(c, t, tg):
    vgrad(c, -500, -400, W + 1000, 1300, rgb('#2a1030'), rgb('#5a1a2a'))
    c.rectangle(-500, 800, W + 1000, 700); fill(c, rgb('#2a2230'))
    # a big grid transformer
    rr(c, 260, 360, 520, 460, 10); fs(c, rgb('#7a8a94'), 6)
    for j in range(7): rr(c, 280 + j * 70, 400, 40, 380, 6); fs(c, rgb('#5d6b73'), 3)
    for j in range(3): rr(c, 330 + j * 150, 280, 50, 90, 10); fs(c, rgb('#c9b28a'), 4)
    text(c, 'TRANSFORMER', 520, 880, 50, (1, 1, 1))
    k = back((tg - at('d8', 'two point six')) / 0.45)
    label_tag(c, 1300, 480, '$2.6 TRILLION', k, size=110, rot=-0.06)
    text(c, 'up to, North America only', 1300, 680, 50, (1, 1, 1), a=appear(tg, at('d8', 'north america')))
    text(c, "Lloyd's study, 2013", 1300, 760, 44, YEL, a=appear(tg, at('d8', 'study')))
    screen(c); vignette(c, 0.4); SH.fin(c, tg, 0.3)


# ------------------------------------------------------------------ plan: one beat per line
def keys_wide(cx=960, cy=540, z=1.0, close=None):
    def f(a, b):
        ks = [(a, cx, cy, z)]
        if close and b - a > 5.5: ks.append(((a + b) / 2, close[0], close[1], close[2]))
        return ks
    return f


hop = lambda i: (lambda tg: clamp((tg - at(i, 'runs out')) / 1.6))
flare_on = lambda tg: appear(tg, at('a3', 'sees something'), 0.3) if tg < T['a5'][0] else max(0.15, 1 - clamp((tg - at('a5', 'fading')) / 1.2))

PLAN = [
    ('o1', office_scene('BOSTON', label='BOSTON, 2 SEPT 1859, 4 A.M.', lbl_t=0.3), 'office', 'office', keys_wide(960, 560, 1.0)),
    ('o2', office_scene('BOSTON', click=True), 'office', 'office', keys_wide(800, 720, 1.35)),
    ('o3', lambda c, t, tg: office_scene('BOSTON', batt=clamp((tg - T['o3'][0] - 0.3) / 1.0))(c, t, tg), 'office', 'office',
     keys_wide(900, 820, 1.2)),
    ('o4', office_scene('BOSTON', batt=1, click=True, mood='shocked'), 'office', 'office', keys_wide(820, 760, 1.45)),
    ('o5', typed('o5', [('No battery.', (1, 1, 1)), ('Still talking.', YEL)]), 'card', None, None),
    ('o6', space_far, 'space', None, keys_wide(960, 540, 1.0)),
    ('s1', split_skit, 'skit', 'office', lambda a, b: [(a, 420, 640, 1.45)]),
    ('s2', split_skit, 'skit', 'office', lambda a, b: [(a, 1500, 720, 1.4), (at('s2', 'box') - 0.1, 1330, 960, 1.6)]),
    ('s3', split_skit, 'skit', 'office', lambda a, b: [(a, 960, 560, 1.0)]),
    ('c2', SH.card('c2'), 'card', None, None),
    ('a1', observatory(), 'obs', 'room', keys_wide(900, 560, 1.0, (1060, 660, 1.45))),
    ('a2', observatory(), 'obs', 'room', keys_wide(900, 540, 1.0, (620, 470, 1.6))),
    ('a3', observatory(flare=flare_on, run=hop('a3')), 'obs', 'room', keys_wide(760, 560, 1.15)),
    ('k1', observatory(flare=flare_on, run=True, kid=True), 'obs', 'room', lambda a, b: [(a, 420, 620, 1.35)]),
    ('k2', observatory(flare=flare_on, run=True, kid=True), 'obs', 'room', lambda a, b: [(a, 620, 470, 1.7)]),
    ('a4', observatory(flare=flare_on, run=True), 'obs', 'room', keys_wide(620, 470, 2.0, (600, 445, 2.6))),
    ('a5', observatory(flare=flare_on, run=lambda tg: 1 - clamp((tg - T['a5'][0]) / 1.6)), 'obs', 'room', keys_wide(900, 560, 1.0)),
    ('a6', two_witnesses, 'wit', 'room', keys_wide(960, 540, 1.0)),
    ('c3', SH.card('c3'), 'card', None, None),
    ('b1', palm_scene, 'palm', 'none', keys_wide(960, 500, 1.0)),
    ('b2', boston_street, 'street', 'crowd', keys_wide(900, 600, 1.1)),
    ('b3', office_scene('BOSTON', spark=0.0, click=True), 'office', 'office', keys_wide(800, 720, 1.3)),
    ('b4', lambda c, t, tg: office_scene('BOSTON', spark=1.0 if tg < at('b4', 'paper') else 0.6, burn=appear(tg, at('b4', 'paper')),
                                         mood='shocked', jump=1.0 if tg < at('b4', 'paper') else 0.0)(c, t, tg),
     'office', 'office', lambda a, b: [(a, 780, 720, 1.4), (at('b4', 'paper') - 0.05, 1080, 740, 1.7)]),
    ('s4', lambda c, t, tg: office_scene('PORTLAND', spark=0.5, burn=0.5, mood='worried')(c, t, tg), 'office', 'office',
     lambda a, b: [(a, 600, 660, 1.5)]),
    ('s5', office_scene('BOSTON', spark=0.4, mood='happy'), 'office', 'office', lambda a, b: [(a, 600, 660, 1.5)]),
    ('b5', earth_field, 'earth', None, keys_wide(960, 540, 1.0)),
    ('b6', earth_field, 'earth', None, keys_wide(1150, 540, 1.15)),
    ('b7', wire_map, 'map', None, keys_wide(960, 540, 1.0)),
    ('b8', wire_map, 'map', None, keys_wide(1100, 560, 1.2)),
    ('b9', kitchen, 'kitchen', 'living', keys_wide(1100, 640, 1.0, (900, 760, 1.4))),
    ('b10', typed('b10', [('The storm became', (1, 1, 1)), ('the battery.', YEL)]), 'card', None, None),
    ('c4', SH.card('c4'), 'card', None, None),
    ('d1', orbit_scene('launch'), 'orbit', None, keys_wide(1000, 520, 1.0)),
    ('d2', modern_city, 'city', 'crowd', keys_wide(960, 560, 1.0, (1000, 700, 1.2))),
    ('d3', orbit_scene('question'), 'orbit', None, keys_wide(1100, 520, 1.1)),
    ('d4', lambda c, t, tg: office_scene('BOSTON', batt=1, click=True, mood='happy')(c, t, tg), 'office', 'office',
     keys_wide(960, 560, 1.0, (960, 920, 1.6))),
    ('d5', office_scene('BOSTON', batt=1, click=True, mood='happy'), 'office', 'office', keys_wide(780, 720, 1.4)),
    ('d6', orbit_scene('gap'), 'orbit', None, keys_wide(1000, 520, 1.0, (1380, 530, 1.5))),
    ('d7', probe_hit, 'probe', None, keys_wide(1100, 540, 1.1)),
    ('d8', price_scene, 'price', None, keys_wide(960, 540, 1.0, (1300, 560, 1.3))),
    ('d9', typed('d9', [('Nine days.', (1, 1, 1)), ('That was the margin.', YEL)]), 'card', None, None),
    ('d10', office_scene('BOSTON', batt=1, click=True, view='city', mood='neutral'), 'office', 'office',
     keys_wide(960, 560, 1.0, (1490, 300, 1.8))),
]

SCENES = build_scenes(SH, PLAN)
E.SHAKES[:] = [(T['o3'][0] + 1.2, 10), (T['b4'][0] + 0.1, 18), (at('b6', 'when it hit'), 14), (at('d7', 'hit'), 20),
               (at('d8', 'two point six'), 8), (at('a3', 'sees something'), 8)]


def plan_sfx():
    s = sfx
    s(0.3, 'tick', 0.5)
    for t0 in np.arange(T['o2'][0], T['o2'][1], 0.22): s(t0, 'tick', 0.5)
    s(T['o3'][0] + 1.2, 'thud', 0.8); s(T['o3'][0] + 0.4, 'slide', 0.5)
    for t0 in np.arange(T['o4'][0] + 0.2, T['o4'][1], 0.2): s(t0, 'tick', 0.6)
    for i in ('o5', 'b10', 'd9'):
        s(T[i][0], 'thud', 0.7)
        for t0 in np.arange(T[i][0] + 0.1, T[i][1], 0.09): s(t0, 'tick', 0.35)
    s(at('o6', 'a hundred and fifty'), 'pop', 0.8)
    s(T['s3'][1] + 0.1, 'rimshot', 0.5)
    s(at('a3', 'sees something'), 'flash', 0.8); s(at('a3', 'runs out'), 'whoosh', 0.7)
    s(T['k2'][1] + 0.05, 'boing', 0.4); s(T['a4'][0] + 0.1, 'chime', 0.6)
    s(at('a6', 'same flash'), 'flash', 0.6); s(at('a6', 'two witnesses'), 'pop', 0.7)
    s(at('b1', 'cuba'), 'whoosh', 0.5); s(at('b1', 'hawaii'), 'whoosh', 0.5)
    for t0 in np.arange(T['b3'][0] + 1.0, T['b4'][1], 0.5): s(t0, 'buzz', 0.35)
    s(T['b4'][0] + 0.1, 'burst', 0.8); s(at('b4', 'paper'), 'flash', 0.6)
    s(T['s5'][1] + 0.1, 'rimshot', 0.5)
    s(at('b6', 'when it hit'), 'thud', 0.9); s(at('b6', 'magnetic'), 'pop', 0.6)
    s(at('b7', 'pushes'), 'sweep', 0.6); s(at('b8', 'hundred kilometres'), 'pop', 0.7)
    s(at('b9', 'shut your'), 'scratch', 0.4); s(at('b9', 'floods'), 'swish', 0.6)
    s(at('d1', 'threw'), 'whoosh', 0.8)
    for w0 in ('power lines', 'undersea', 'satellites'): s(at('d2', w0), 'pop', 0.6)
    s(at('d3', 'how much'), 'plink_lo', 0.7)
    for t0 in np.arange(T['d4'][0] + 0.2, T['d5'][1], 0.25): s(t0, 'tick', 0.45)
    s(at('d6', 'nine days'), 'ding', 0.8); s(at('d7', 'hit'), 'burst', 0.9)
    s(at('d8', 'two point six'), 'cash', 0.7)


plan_sfx()


def stills_times():
    out = []
    for i, sp, *_ in L:
        a, b = T[i]; out.append(a + (b - a) * 0.7)
    return out


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='mystery', seed=1859, bpm=74))
