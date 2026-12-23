"""
Monty Hall - 1 minute cartoon documentary test (The Code Artist)
FINGERPRINT: seed 501347534 | entry: a pile of letters | lens: the skeptic |
structure: three-act investigation | skit cast: tired night-shift staff | ending: open question

Usage (run from this folder):
  python video.py voice     -> makes Edge TTS audio for every line into ./audio
  python video.py stills    -> renders check frames into ./stills
  python video.py render    -> renders the video, mixes voices + music, writes monty_hall_test.mp4
  python video.py all       -> voice + render

Timing is measured from the audio files. With no audio, durations are estimated
and the narration is shown as captions (preview mode).
"""
import os, sys, json, random, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *

AUD = os.path.join(HERE, 'audio')
OUT = os.path.join(HERE, 'monty_hall_test.mp4')

# ------------------------------------------------------------------ script
# (id, speaker, text sent to TTS, gap after in seconds)
VOICES = {
    'NAR':   ('en-US-GuyNeural', '-4%'),
    'MAIL':  ('en-US-ChristopherNeural', '+0%'),
    'CLERK': ('en-US-JennyNeural', '+0%'),
    'CONT':  ('en-GB-RyanNeural', '+0%'),
    'TECH':  ('en-US-AriaNeural', '+0%'),
    'TECH2': ('en-US-EricNeural', '+0%'),
}
LINES = [
    ('n1', 'NAR', "In the autumn of nineteen ninety, a magazine mailroom started to drown.", 0.30),
    ('n2', 'NAR', "About ten thousand letters arrived, all about one puzzle.", 0.30),
    ('n3', 'NAR', "Nearly a thousand were signed by people with P H Ds. Most of them said the columnist got it wrong.", 0.35),
    ('s1', 'MAIL', "Another sack.", 0.25),
    ('s2', 'CLERK', "Let me guess. Three doors?", 0.70),
    ('n4', 'NAR', "The puzzle came from a reader of Parade's Ask Marilyn column, printed on September the ninth.", 0.50),
    ('n5', 'NAR', "Three doors. A car behind one, goats behind the other two. You pick a door. The host, who knows where the car is, opens another one. A goat. Do you switch?", 0.30),
    ('s3', 'CONT', "Two doors left. That's fifty fifty, surely.", 0.60),
    ('n6', 'NAR', "Marilyn voss suh-vahnt said switch. Your first pick wins one time in three. The host never reveals the car, so the other two thirds pile onto the last closed door.", 0.90),
    ('n7', 'NAR', "Staying wins one in three. Switching wins two in three.", 0.80),
    ('n8', 'NAR', "Even Paul Air-dosh, one of the most prolific mathematicians in history, refused to accept it. A proof did not change his mind. A computer did, playing the game over and over.", 0.30),
    ('s4', 'TECH', "Switch wins again.", 0.25),
    ('s5', 'TECH2', "Run it another thousand times.", 0.50),
    ('n9', 'NAR', "So, be honest. Would you have switched?", 1.80),
]
# caption text (how it should read on screen in preview mode)
CAPTION = {'n3': "Nearly a thousand were signed by people with PhDs. Most of them said the columnist got it wrong.",
           'n6': "Marilyn vos Savant said switch. Your first pick wins one time in three. The host never reveals the car, so the other two thirds pile onto the last closed door.",
           'n8': "Even Paul Erdos, one of the most prolific mathematicians in history, refused to accept it. A proof did not change his mind. A computer did, playing the game over and over."}
TXT = {i: tx for i, _, tx, _ in LINES}
SPK = {i: sp for i, sp, _, _ in LINES}


def mp3(i): return os.path.join(AUD, i + '.mp3')


def have_audio(): return all(os.path.exists(mp3(i)) and os.path.getsize(mp3(i)) > 0 for i, *_ in LINES)


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def make_voice():
    import asyncio, edge_tts
    os.makedirs(AUD, exist_ok=True)

    async def go():
        for i, sp, tx, _ in LINES:
            if os.path.exists(mp3(i)) and os.path.getsize(mp3(i)) > 0:
                print('skip', i); continue
            v, rate = VOICES[sp]
            for attempt in range(3):
                try:
                    await edge_tts.Communicate(tx, v, rate=rate).save(mp3(i))
                    print('voice', i, v); break
                except Exception as ex:
                    print('retry', i, v, ex)
                    if os.path.exists(mp3(i)): os.remove(mp3(i))
            else:
                raise SystemExit('Could not make audio for %s with voice %s' % (i, v))
    asyncio.run(go())


# ------------------------------------------------------------------ timeline
AUDIO = have_audio()
T = {}
_t = 0.6
for i, sp, tx, gap in LINES:
    d = probe(mp3(i)) if AUDIO else len(tx.split()) / 2.55 + 0.25
    T[i] = (_t, _t + d)
    _t += d + gap
END = _t


def at(i, word=None, frac=0.0):
    s, e = T[i]
    if word:
        k = TXT[i].lower().find(word.lower())
        frac = max(0, k) / len(TXT[i])
    return s + (e - s) * frac


def span(i): return T[i]


# scene boundaries
SA = 0.0
SB1 = T['n4'][0] - 0.35
SB2 = T['n5'][0] - 0.25
SC = T['n6'][0] - 0.30
SD = T['n7'][0] - 0.45
SE = T['n8'][0] - 0.40
SF = T['n9'][0] - 0.55

# ------------------------------------------------------------------ small props
def envelope(c, x, y, rot=0.0, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rr(c, -40, -26, 80, 52, 4); fs(c, rgb('#f3ead2'), 3, a)
    c.move_to(-40, -26); c.line_to(0, 4); c.line_to(40, -26)
    c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()


def sack(c, x, y, s=1.0, k=1.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s * (0.6 + 0.4 * k))
    c.move_to(-70, 0); c.curve_to(-95, -60, -70, -150, -30, -165)
    c.line_to(30, -165); c.curve_to(70, -150, 95, -60, 70, 0); c.close_path(); fs(c, rgb('#9c7a4e'), 5)
    rr(c, -34, -185, 68, 26, 10); fs(c, rgb('#7a5c37'), 4)
    text(c, 'MAIL', 0, -70, 46, INK)
    c.restore()


def goat(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-45, -20, 25, 50):
        line(c, lx, -60, lx, -4, 16); line(c, lx, -60, lx, -4, 9, rgb('#eeeae0'))
    c.save(); c.translate(0, -85); c.scale(1.5, 0.8); c.arc(0, 0, 55, 0, 2 * math.pi); c.restore(); fs(c, rgb('#eeeae0'), 5)
    line(c, -80, -100, -98, -122, 10); line(c, -80, -100, -98, -122, 5, rgb('#eeeae0'))
    hx, hy = 85, -140
    for dx in (-10, 8):
        c.move_to(hx + dx, hy - 28); c.curve_to(hx + dx - 10, hy - 70, hx + dx - 40, hy - 70, hx + dx - 44, hy - 46)
        c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
        c.move_to(hx + dx, hy - 28); c.curve_to(hx + dx - 10, hy - 70, hx + dx - 40, hy - 70, hx + dx - 44, hy - 46)
        c.set_source_rgb(*rgb('#b9a27a')); c.set_line_width(5); c.stroke()
    c.arc(hx, hy, 36, 0, 2 * math.pi); fs(c, rgb('#eeeae0'), 5)
    poly(c, [(hx + 4, hy + 30), (hx + 22, hy + 30), (hx + 12, hy + 62)]); fs(c, rgb('#b9a27a'), 3)
    c.arc(hx + 14, hy - 6, 6, 0, 2 * math.pi); fill(c, INK)
    c.restore()


def car_icon(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-110, -20), (-80, -70), (60, -70), (110, -20), (120, 20), (-120, 20)]); fs(c, rgb('#c8312c'), 5, a)
    for wx in (-65, 65): c.arc(wx, 22, 26, 0, 2 * math.pi); fs(c, rgb('#2b2b33'), 5, a)
    c.restore()


def door(c, x, yb, w, h, col, num, open_k=0.0, inside=None):
    """x centre, yb bottom. open_k 0..1 swings the panel open and shows what is inside."""
    rr(c, x - w / 2 - 14, yb - h - 14, w + 28, h + 14, 6); fs(c, rgb('#3a3046'), 5)
    c.rectangle(x - w / 2, yb - h, w, h); fill(c, rgb('#0d0b14'))
    if open_k > 0 and inside: inside(c, x, yb)
    pw = w * (1 - 0.85 * ease(open_k))
    rr(c, x - w / 2, yb - h, pw, h, 4); fs(c, rgb(col), 5)
    if open_k < 0.5:
        text(c, str(num), x - w / 2 + pw / 2, yb - h / 2 + 40, 140, (1, 1, 1))
        c.arc(x - w / 2 + pw - 26, yb - h / 2 + 20, 9, 0, 2 * math.pi); fs(c, rgb('#e3b341'), 3)


def chalk(c, s, x, y, size, a=1.0, col=(0.95, 0.95, 0.9)):
    text(c, s, x, y, size, col, font='Patrick Hand', bold=False, a=a)


def caption(c, tg):
    """preview mode only: show the narrator line as a subtitle"""
    if AUDIO: return
    for i, sp, tx, _ in LINES:
        s, e = T[i]
        if s <= tg <= e:
            c.save(); screen(c)
            msg = CAPTION.get(i, tx)
            who = '' if sp == 'NAR' else sp.replace('2', '') + ': '
            words = (who + msg).split(); rows, cur = [], ''
            for wd in words:
                if text_width(c, cur + ' ' + wd, 44, 'Patrick Hand') > 1500 and cur:
                    rows.append(cur); cur = wd
                else:
                    cur = (cur + ' ' + wd).strip()
            rows.append(cur)
            y0 = 40
            c.rectangle(0, y0 - 20, W, 52 * len(rows) + 40); c.set_source_rgba(0, 0, 0, 0.55); c.fill()
            for k, r in enumerate(rows):
                text(c, r, W / 2, y0 + 30 + k * 52, 44, (1, 1, 1), font='Patrick Hand', bold=False)
            c.restore()


# ------------------------------------------------------------------ scene A: the mailroom
def mailroom(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#3b2f28'), rgb('#191311'))
    for col in range(9):
        for row in range(4):
            x = 120 + col * 190; y = 90 + row * 110
            c.rectangle(x, y, 170, 95); fs(c, rgb('#2a211c'), 4)
            if (col * 3 + row) % 4 != 0: envelope(c, x + 85, y + 60, 0.0, 0.9)
    r_ = np.random.default_rng(11)
    for k in range(26):
        x0 = r_.uniform(-200, W + 200); sp = r_.uniform(160, 320); ph = r_.uniform(0, 5)
        y = ((tg + ph) * sp) % (H + 300) - 150
        envelope(c, x0 + 40 * math.sin(tg * 1.5 + k), y, math.sin(tg * 2 + k) * 0.8, 0.8, 0.9)
    cam(c, 1.0)
    c.rectangle(-400, 760, W + 800, 600); fill(c, rgb('#2b221d'))
    line(c, 960, -300, 960, 170, 5)
    poly(c, [(900, 170), (1020, 170), (1060, 230), (860, 230)]); fs(c, rgb('#3d5a3d'), 5)
    glow(c, 960, 300, 760, rgb('#ffcf87'), 0.34 * flicker(tg))
    rr(c, 380, 650, 1160, 40, 6); fs(c, rgb('#6b4a2e'), 5)
    for lx in (420, 1480): c.rectangle(lx, 690, 26, 110); fs(c, rgb('#5a3d25'), 4)
    nlet = int(10 + 60 * smooth(t / max(1, SB1 - SA)))
    r2 = np.random.default_rng(5)
    for k in range(nlet):
        envelope(c, r2.uniform(480, 1440), 640 - r2.uniform(0, 1) ** 2 * 80 - k * 0.6, r2.uniform(-0.5, 0.5), 0.9)
    drops = [0.4, 1.6, 2.9, 4.1, T['s1'][0] - SA - 0.05, 6.5]
    pos = [(160, 860), (300, 880), (1650, 870), (1790, 860), (230, 1000), (1720, 1010)]
    for d, (px, py) in zip(drops, pos):
        k = (t - d) / 0.35
        if k > 0:
            sack(c, px, py - 200 * (1 - ease_in(min(1, k))) if k < 1 else py, 0.9, 1)
    person(c, 640, 1010, 1.0, shirt='#3d5a80', pants='#23324a', hat='cap', style='short', hair='#1b120d',
           skin='#8d5a3b', mouth=talking(tg, span('s1')), blink=blinking(tg, 0.3),
           armR=0.4 + (0.6 if T['s1'][0] - 0.3 < tg < T['s1'][1] + 0.3 else 0), mood='neutral')
    person(c, 1300, 1010, 1.0, shirt='#7a5c3e', pants='#2b2b33', style='bun', hair='#4a2c1d', glasses=True,
           skin='#e6b98f', mouth=talking(tg, span('s2')), blink=blinking(tg, 1.1), flip=True,
           mood='worried', headrot=-0.08 if tg > T['s2'][0] else 0)
    label_tag(c, 1280, 330, '10,000 LETTERS', back((tg - at('n2', 'ten')) / 0.45), size=72)
    label_tag(c, 640, 360, '~1,000 PhDs', back((tg - at('n3', 'thousand')) / 0.45), col='#9ad1d4', size=72, rot=0.1)
    dust(c, tg, 600, 200, 760, 500)
    lower_label(c, 'AUTUMN 1990', ease(t / 0.5) * (1 - smooth((t - 2.8) / 0.4)))
    screen(c); vignette(c, 0.72); caption(c, tg)


# ------------------------------------------------------------------ scene B1: the column
def desk(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#2a2622'), rgb('#120f0d'))
    cam(c, 1.0)
    vgrad(c, -400, 600, W + 800, 800, rgb('#6b4a2e'), rgb('#3e2a19'))
    glow(c, 700, 400, 900, rgb('#ffd59a'), 0.30)
    document(c, 820, 520, 900, 640, 'ASK MARILYN',
             ['Three doors. One car.', 'Two goats.', '"Is it to your advantage', 'to switch your choice?"'],
             highlight=3, hk=ease((tg - at('n4', 'printed')) / 0.7), rot=-0.03)
    calendar(c, 1520, 330, 'SEP', '9', 1.2)
    text(c, '1990', 1520, 520, 70, (0.95, 0.9, 0.8))
    rr(c, 1440, 700, 120, 140, 14); fs(c, rgb('#c8312c'), 5)
    steam(c, tg, 1500, 690)
    lower_label(c, 'PARADE MAGAZINE, 9 SEPT 1990', ease(t / 0.5) * (1 - smooth((t - 3.0) / 0.4)))
    screen(c); vignette(c, 0.75); caption(c, tg)


# ------------------------------------------------------------------ scene B2: the game show
DX = (560, 960, 1360)


def stage(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#221b45'), rgb('#0b0918'))
    for k in range(-2, 14):
        c.rectangle(-300 + k * 180, -300, 90, 1400); fill(c, rgb('#ffffff'), 0.025)
    cam(c, 1.0)
    for sx in (-1, 1):
        x0 = -400 if sx < 0 else W - 120
        c.rectangle(x0, -300, 520, 1500); fs(c, rgb('#8c1c24'), 5)
        for k in range(5): line(c, x0 + 60 + k * 90, -300, x0 + 60 + k * 90, 1200, 4, (0, 0, 0), 0.25)
    c.rectangle(-400, 780, W + 800, 600); fill(c, rgb('#2a2340'))
    for k in range(-3, 24): c.arc(k * 90, 800, 8, 0, 2 * math.pi); fill(c, rgb('#ffd27a'), 0.6 + 0.4 * math.sin(tg * 6 + k))
    for x in DX: glow(c, x, 420, 360, rgb('#fff1c4'), 0.18)
    ko = (tg - at('n5', 'opens')) / 0.6
    for n, (x, col) in enumerate(zip(DX, ('#c8312c', '#2f6fb0', '#e3b341'))):
        door(c, x, 780, 280, 440, col, n + 1, open_k=clamp(ko) if n == 2 else 0,
             inside=(lambda c_, xx, yb: goat(c_, xx - 40, yb - 10, 1.0)))
        if not (n == 2 and ko > 0) and not (n == 0 and tg > at('n5', 'you pick')):
            text(c, '?', x, 300, 90, (1, 1, 1), a=0.5 + 0.5 * math.sin(tg * 3 + n))
    kp = ease((tg - at('n5', 'you pick')) / 0.4)
    if kp > 0:
        poly(c, [(DX[0] - 40, 230 - 40 * kp), (DX[0] + 40, 230 - 40 * kp), (DX[0], 280 - 40 * kp)]); fs(c, rgb('#f4d35e'), 5, kp)
        text(c, 'YOUR PICK', DX[0], 170 - 40 * kp, 56, rgb('#f4d35e'), a=kp)
    person(c, 220, 1000, 1.05, shirt='#4f7cac', pants='#2b2b33', style='curly', hair='#1b120d', skin='#6b4430',
           mouth=talking(tg, span('s3')), blink=blinking(tg, 0.5), armR=0.3, mood='happy' if tg < T['s3'][0] else 'neutral')
    person(c, 1720, 1000, 1.05, shirt='#f2f2f2', jacket='#1f2433', tie='#c8312c', style='slick', hair='#3a2a20',
           skin='#e9c29a', blink=blinking(tg, 1.4), flip=True, armR=1.2 if at('n5', 'host') < tg < at('n5', 'a goat') else 0.2,
           mood='happy')
    label_tag(c, 960, 160, 'SWITCH?', back((tg - at('n5', 'do you')) / 0.45), col='#f4d35e', size=90, rot=0.0)
    screen(c); vignette(c, 0.7); caption(c, tg)


# ------------------------------------------------------------------ scene C: the board
def board(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#2b3a4a'), rgb('#121a22'))
    cam(c, 1.0)
    c.rectangle(-400, 820, W + 800, 600); fill(c, rgb('#2a2a30'))
    rr(c, 160, 130, 1300, 640, 10); fs(c, rgb('#6b4a2e'), 6)
    c.rectangle(185, 155, 1250, 590); fill(c, rgb('#1f3a2c'))
    glow(c, 800, 400, 700, rgb('#ffffff'), 0.06)
    bx = (430, 810, 1190)
    shut = ease((tg - at('n6', 'never reveals')) / 0.4)
    for n, x in enumerate(bx):
        a = 1 - 0.6 * shut if n == 2 else 1
        rr(c, x - 70, 260, 140, 220, 6); c.set_source_rgba(0.95, 0.95, 0.9, a); c.set_line_width(5); c.stroke()
        chalk(c, str(n + 1), x, 400, 90, a)
    if shut > 0:
        line(c, bx[2] - 80, 250, bx[2] + 80, 490, 7, rgb('#ff8a7a'), shut)
        line(c, bx[2] + 80, 250, bx[2] - 80, 490, 7, rgb('#ff8a7a'), shut)
    k1 = ease((tg - at('n6', 'first pick')) / 0.5)
    if k1 > 0:
        line(c, bx[0] - 90, 530, bx[0] + 90, 530, 5, (0.95, 0.95, 0.9), k1)
        chalk(c, '1/3', bx[0], 620, 100, k1, rgb('#f4d35e'))
    k2 = ease((tg - at('n6', 'other two')) / 0.5)
    mv = ease((tg - at('n6', 'pile onto')) / 0.9)
    if k2 > 0:
        line(c, bx[1] - 90, 530, bx[2] + 90, 530, 5, (0.95, 0.95, 0.9), k2 * (1 - mv))
        x2 = lerp((bx[1] + bx[2]) / 2, bx[1], mv)
        chalk(c, '2/3', x2, 620, 110 + 30 * mv, k2, rgb('#9ad1d4'))
        if mv > 0:
            c.arc(bx[1], 370, 140, 0, 2 * math.pi); c.set_source_rgba(*rgb('#9ad1d4'), mv); c.set_line_width(6); c.stroke()
    person(c, 1680, 1030, 1.08, shirt='#f0e6dc', jacket='#5b2a4a', style='bob', hair='#7a4a2a', skin='#efc7a2',
           blink=blinking(tg, 0.9), flip=True, armR=1.9 + 0.1 * math.sin(tg * 2), mood='happy')
    lower_label(c, 'MARILYN VOS SAVANT', ease(t / 0.5) * (1 - smooth((t - 3.0) / 0.4)))
    screen(c); vignette(c, 0.72); caption(c, tg)


# ------------------------------------------------------------------ scene D/F: cards
def card_odds(c, t, tg):
    typed_card(c, tg, [('Stay: 1 in 3.', at('n7'), at('n7', 'switching') - 0.2, 470, 130),
                       ('Switch: 2 in 3.', at('n7', 'switching'), at('n7', 'switching') + 1.0, 660, 140, rgb('#f4d35e'))])


def card_end(c, t, tg):
    typed_card(c, tg, [('So, be honest.', at('n9'), at('n9', 'would') - 0.1, 400, 100),
                       ('Would you have switched?', at('n9', 'would'), T['n9'][1], 580, 130, rgb('#f4d35e'))])
    k = ease((tg - T['n9'][1] - 0.2) / 0.6)
    if k > 0:
        for n, (x, col) in enumerate(zip((760, 960, 1160), ('#c8312c', '#2f6fb0', '#e3b341'))):
            rr(c, x - 50, 700, 100, 150, 6); fs(c, rgb(col), 4, k)
            text(c, str(n + 1), x, 800, 70, (1, 1, 1), a=k)


# ------------------------------------------------------------------ scene E: the computer room
_r = np.random.default_rng(1990)
SIM_N = 3000
_car = _r.integers(0, 3, SIM_N); _pick = _r.integers(0, 3, SIM_N)
STAY = np.cumsum(_car == _pick); SWITCH = np.cumsum(_car != _pick)


def lab(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#16252b'), rgb('#0a1114'))
    for k in range(6):
        rr(c, -200 + k * 380, 120, 220, 480, 8); fs(c, rgb('#2c3a40'), 4)
        for j in range(6):
            on = math.sin(tg * (3 + k) + j * 1.7) > 0.2
            c.arc(-140 + k * 380, 180 + j * 60, 8, 0, 2 * math.pi); fill(c, rgb('#5dff8a') if on else rgb('#1f3a2a'))
    cam(c, 1.0)
    c.rectangle(-400, 800, W + 800, 600); fill(c, rgb('#1e2427'))
    rr(c, 420, 720, 1000, 50, 6); fs(c, rgb('#5a5650'), 5)
    rr(c, 520, 220, 800, 520, 24); fs(c, rgb('#cfc6a8'), 6)
    rr(c, 570, 260, 700, 420, 16); fs(c, rgb('#0c2a18'), 5)
    glow(c, 920, 470, 650, rgb('#5dff8a'), 0.16)
    t0 = at('n8', 'a computer'); t1 = T['s5'][1] + 0.6
    n = int(clamp((tg - t0) / max(0.1, t1 - t0)) ** 1.6 * SIM_N)
    g = rgb('#7dff9e')
    text(c, 'MONTY HALL SIMULATION', 920, 320, 50, g, font='Patrick Hand', bold=False)
    text(c, 'GAMES PLAYED: %d' % n, 920, 385, 46, g, font='Patrick Hand', bold=False)
    st = int(STAY[n - 1]) if n > 0 else 0; sw = int(SWITCH[n - 1]) if n > 0 else 0
    mx = max(1, max(st, sw))
    for k_, (lab_, v, col) in enumerate((('STAY', st, '#ff8a7a'), ('SWITCH', sw, '#7dff9e'))):
        y = 470 + k_ * 100
        text(c, lab_, 600, y + 35, 46, rgb(col), font='Patrick Hand', bold=False, align='l')
        c.rectangle(780, y, 380 * v / mx, 46); fill(c, rgb(col), 0.85)
        text(c, str(v), 1240, y + 35, 46, rgb(col), font='Patrick Hand', bold=False, align='r')
    convinced = tg > T['s4'][0]
    person(c, 1560, 1040, 1.08, shirt='#e8e4da', jacket='#4a4a52', style='bald', hair='#cfc8bc', glasses=True,
           skin='#efc7a2', blink=blinking(tg, 0.4), flip=True, mood='shocked' if convinced else 'worried',
           headrot=(0.12 * math.sin(tg * 5) if (at('n8', 'refused') < tg < at('n8', 'a proof') + 0.8) else 0))
    person(c, 260, 1060, 1.0, shirt='#c8312c', pants='#2b2b33', style='long', hair='#2a1d16', skin='#7a4a30',
           mouth=talking(tg, span('s4')), blink=blinking(tg, 1.7), armR=-0.6 if convinced else 0.15)
    person(c, 1860, 1080, 0.95, shirt='#3b5b8c', pants='#2b2b33', style='short', hair='#6b4226', skin='#e6b98f',
           mouth=talking(tg, span('s5')), blink=blinking(tg, 2.3), flip=True, glasses=True)
    lower_label(c, 'PAUL ERDOS', ease((tg - at('n8', 'paul')) / 0.5) * (1 - smooth((tg - at('n8', 'paul') - 2.8) / 0.4)))
    screen(c); vignette(c, 0.72); caption(c, tg)


# ------------------------------------------------------------------ shots and scenes
def build():
    s1, s2, s3 = T['s1'], T['s2'], T['s3']
    A = [(SA, at('n2', 'ten') - 0.2, (960, 540, 1.0), (960, 520, 1.07), smooth),
         (at('n2', 'ten') - 0.2, at('n3', 'nearly'), (1230, 380, 1.45), (1250, 370, 1.55), smooth),
         (at('n3', 'nearly'), s1[0] - 0.15, (700, 420, 1.4), (680, 410, 1.5), smooth),
         (s1[0] - 0.15, s2[0] - 0.05, (660, 560, 1.75), (650, 550, 1.85), smooth),
         (s2[0] - 0.05, SB1 - 0.3, (1290, 560, 1.75), (1300, 550, 1.85), smooth),
         whip_shot(SB1 - 0.3, SB1, (1300, 550, 1.85))]
    B1 = [(SB1, at('n4', 'september') - 0.1, (960, 540, 1.0), (900, 540, 1.08), smooth),
          (at('n4', 'september') - 0.1, SB2, (1150, 470, 1.18), (1120, 480, 1.25), smooth)]
    B2 = [(SB2, at('n5', 'you pick'), (960, 520, 1.0), (960, 510, 1.06), smooth),
          (at('n5', 'you pick'), at('n5', 'the host'), (700, 450, 1.35), (720, 450, 1.42), smooth),
          (at('n5', 'the host'), at('n5', 'opens') + 0.1, (1500, 560, 1.4), (1490, 560, 1.48), smooth),
          (at('n5', 'opens') + 0.1, at('n5', 'do you'), (1340, 520, 1.6), (1330, 520, 1.72), smooth),
          (at('n5', 'do you'), s3[0] - 0.05, (960, 450, 1.05), (960, 440, 1.12), smooth),
          (s3[0] - 0.05, SC, (380, 620, 1.6), (370, 610, 1.7), smooth)]
    C = [(SC, at('n6', 'your first'), (960, 540, 1.0), (980, 530, 1.06), smooth),
         (at('n6', 'your first'), at('n6', 'the host'), (620, 430, 1.4), (640, 430, 1.48), smooth),
         (at('n6', 'the host'), SD - 0.5, (830, 450, 1.25), (820, 440, 1.32), smooth),
         zoom_shot(SD - 0.5, SD, (810, 420, 1.4))]
    Dd = [(SD, SE, (960, 540, 1.0), (960, 540, 1.06), smooth)]
    Ee = [(SE, at('n8', 'refused'), (960, 540, 1.0), (960, 530, 1.06), smooth),
          (at('n8', 'refused'), at('n8', 'a computer'), (1500, 760, 1.5), (1490, 750, 1.6), smooth),
          (at('n8', 'a computer'), T['s4'][0] - 0.05, (920, 470, 1.35), (920, 470, 1.48), smooth),
          (T['s4'][0] - 0.05, T['s5'][0] - 0.05, (420, 760, 1.45), (410, 750, 1.52), smooth),
          (T['s5'][0] - 0.05, SF, (1620, 760, 1.4), (1600, 750, 1.47), smooth)]
    F = [(SF, END, (960, 540, 1.0), (960, 540, 1.06), smooth)]
    return [Scene('mailroom', SA, SB1, mailroom, A, exit='whip'),
            Scene('desk', SB1, SB2, desk, B1),
            Scene('stage', SB2, SC, stage, B2),
            Scene('board', SC, SD, board, C, exit='zoom'),
            Scene('odds', SD, SE, card_odds, Dd, enter='fade'),
            Scene('lab', SE, SF, lab, Ee, enter='fade'),
            Scene('end', SF, END, card_end, F, enter='fade')]


SCENES = build()
E.SHAKES[:] = [(at('n2', 'ten'), 7), (at('n3', 'thousand'), 7), (at('n5', 'opens') + 0.3, 6), (at('n5', 'do you'), 8)]


def sfx_events():
    ev = [(SB1 - 0.3, 'whoosh', 1.0), (at('n2', 'ten'), 'pop', 1.0), (at('n3', 'thousand'), 'pop', 1.0),
          (at('n5', 'you pick'), 'ding', 0.8), (at('n5', 'opens') + 0.3, 'thud', 0.8), (at('n5', 'do you'), 'pop', 1.0),
          (at('n6', 'first pick'), 'tick', 1.0), (at('n6', 'other two'), 'tick', 1.0), (at('n6', 'pile onto'), 'ding', 0.7),
          (SD - 0.4, 'whoosh', 0.8), (at('n7', 'switching'), 'ding', 0.9)]
    for d in (0.4, 1.6, 2.9, 4.1, T['s1'][0] - 0.05, 6.5): ev.append((SA + d + 0.35, 'thud', 0.6))
    t0 = at('n8', 'a computer')
    for k in range(40): ev.append((t0 + k * 0.12, 'tick', 0.6))
    return ev


def stills():
    os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
    times = [1.5, at('n2', 'ten') + 0.8, T['s2'][0] + 0.4, at('n4', 'printed') + 0.8, at('n5', 'you pick') + 0.5,
             at('n5', 'do you') + 0.6, T['s3'][0] + 0.5, at('n6', 'pile onto') + 1.0, at('n7', 'switching') + 1.2,
             at('n8', 'refused') + 0.5, T['s4'][0] + 0.4, END - 0.8]
    return E.stills(SCENES, END, times, os.path.join(HERE, 'stills', 'still_{:06.2f}.png'))


def render(parts=1):
    vid = os.path.join(HERE, 'video_noaudio.mp4')
    if parts <= 1:
        E.render(SCENES, END, vid)
    else:
        cuts = [END * k / parts for k in range(parts + 1)]
        procs = [subprocess.Popen([sys.executable, __file__, 'part', str(cuts[k]), str(cuts[k + 1]), str(k)]) for k in range(parts)]
        for p in procs: p.wait()
        lst = os.path.join(HERE, 'parts.txt')
        with open(lst, 'w') as f:
            for k in range(parts): f.write("file 'part_%d.mp4'\n" % k)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
    bed = os.path.join(HERE, 'bed.wav')
    build_bed(END, sfx_events(), bed, mood='mystery', seed=501347534 % 1000, bpm=74)
    mix = os.path.join(HERE, 'final_audio.wav')
    if AUDIO:
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', bed]
        for i, *_ in LINES: cmd += ['-i', mp3(i)]
        fl = ['[0:a]volume=0.5[bed]']
        for k, (i, *_) in enumerate(LINES):
            ms = int(T[i][0] * 1000); fl.append('[%d:a]adelay=%d|%d[v%d]' % (k + 1, ms, ms, k))
        fl.append(''.join('[v%d]' % k for k in range(len(LINES))) + '[bed]amix=inputs=%d:normalize=0,alimiter=limit=0.95[out]' % (len(LINES) + 1))
        cmd += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '44100', mix]
        subprocess.run(cmd, check=True)
    else:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', bed, '-af', 'volume=0.8', mix], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', mix, '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-shortest', OUT], check=True)
    print('done:', OUT, 'duration %.1fs' % END, '(voiced)' if AUDIO else '(preview, no voice)')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'render'
    if cmd == 'voice': make_voice()
    elif cmd == 'stills': print(stills())
    elif cmd == 'part':
        a, b, k = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
        E.render(SCENES, END, os.path.join(HERE, 'part_%d.mp4' % k), a, b)
    elif cmd == 'render': render(parts=os.cpu_count() or 1)
    elif cmd == 'all':
        make_voice()
        subprocess.run([sys.executable, __file__, 'render'], check=True)
