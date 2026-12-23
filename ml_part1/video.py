"""
MACHINE LEARNING, PART 1: FROM A CHECKERBOARD TO GRADIENT DESCENT (The Code Artist)
FINGERPRINT: seed 814496648 | entry: an object (a checkerboard) | lens: the Model itself |
structure: four dates (1805, 1847, 1959, 2014) | comparison worlds: market notebook, kitchen stew, a hill in a power cut |
skit cast: the Model (robot) + a tired teacher | ending: open question (old math, new name?)

Usage (run from this folder):
  python video.py voice     -> Edge TTS audio for every line into ./audio (skips lines already made)
  python video.py stills    -> check frames into ./stills
  python video.py render    -> renders on all cores, mixes voices + music, writes ml_part1.mp4
  python video.py all       -> voice + render
With no audio, durations are estimated and narration shows as captions (preview mode).
"""
import os, sys, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *

AUD = os.path.join(HERE, 'audio')
OUT = os.path.join(HERE, 'ml_part1.mp4')

VOICES = {
    'NAR':     ('en-US-GuyNeural', '+4%'),
    'MODEL':   ('en-US-AnaNeural', '+6%'),
    'TEACHER': ('en-NG-EzinneNeural', '+0%'),
}

# (id, speaker, on-screen text, text sent to TTS or None if same, gap after)
# id starting with 'ch' = chapter title card (no audio)
L = [
    ('ch1', 'CARD', 'The Checkerboard', None, 0),
    ('a1', 'NAR', "In 1959, an engineer at IBM published a paper about checkers.",
     "In nineteen fifty nine, an engineer at I B M published a paper about checkers.", 0.3),
    ('a2', 'NAR', "His program ran on the IBM 701, a computer that filled a room.",
     "His program ran on the I B M seven oh one, a computer that filled a room.", 0.3),
    ('a3', 'NAR', "Arthur Samuel never typed in the best moves. He let the program replay games from an expert's guide to checkers, and adjust itself, game after game.", None, 0.35),
    ('a4', 'NAR', "In 1962, it played a public game against a checkers champion named Robert Nealey. And it won.",
     "In nineteen sixty two, it played a public game against a checkers champion named Robert Neely. And it won.", 0.4),
    ('k1', 'MODEL', "I taught myself checkers.", None, 0.2),
    ('k2', 'TEACHER', "You read a book of other people's games.", None, 0.2),
    ('k3', 'MODEL', "I taught myself to read the book.", None, 0.5),
    ('a5', 'NAR', "In that same paper, Samuel gave the idea a name. Machine learning. So how does a machine get better at something nobody explained to it?", None, 0.6),

    ('ch2', 'CARD', 'Rules or Examples', None, 0),
    ('b1', 'NAR', "Normal programming is a recipe. You write every step. If the oven is hot, put the bread in.", None, 0.3),
    ('b2', 'NAR', "Now write the recipe for spotting a ripe mango. Yellow? Some ripe ones stay green. Soft? So is a bruised one.", None, 0.3),
    ('b3', 'NAR', "The rules never end. So machine learning flips the deal. You stop writing rules. You show examples, thousands of them, each with the right answer attached, and the program works out the rules.", None, 0.4),
    ('k4', 'TEACHER', "Ripe or not?", None, 0.2),
    ('k5', 'MODEL', "I have seen four thousand mangoes. Ripe.", None, 0.2),
    ('k6', 'TEACHER', "It is a pawpaw.", None, 0.5),
    ('b4', 'NAR', "Where does this fit? Artificial intelligence is any machine doing something that looks smart. Machine learning is the part that learns from data. Deep learning, coming in part three, is machine learning with very large neural networks.", None, 0.6),

    ('ch3', 'CARD', "A Landlord's Notebook", None, 0),
    ('c1', 'NAR', "Learning starts with data, and data is a table. Picture a landlord's notebook in Lagos. Each row is one flat. One row is called a sample.", None, 0.3),
    ('c2', 'NAR', "Each column describes it. Size. Number of rooms. Distance to the bus stop. Those columns are features.", None, 0.3),
    ('c3', 'NAR', "The column you want to predict, the rent, is the label.", None, 0.3),
    ('c4', 'NAR', "Real notebooks are messy. A blank here. Three thousand square metres for a one room flat there. Someone typed an extra zero. Cleaning this up eats a big part of a data scientist's week.", None, 0.4),
    ('k7', 'MODEL', "Three thousand square metres. A palace!", None, 0.2),
    ('k8', 'TEACHER', "It is a typo.", None, 0.2),
    ('k9', 'MODEL', "A typo palace.", None, 0.6),

    ('ch4', 'CARD', 'Everything Becomes Numbers', None, 0),
    ('d1', 'NAR', "A computer can't read a mango, a flat or a voice. It reads numbers. So everything gets converted.", None, 0.3),
    ('d2', 'NAR', "A photo is a grid of tiny squares called pixels. Each pixel is three numbers, red, green and blue, each from 0 to 255.",
     "A photo is a grid of tiny squares called pixels. Each pixel is three numbers, red, green and blue, each from zero to two hundred and fifty five.", 0.3),
    ('d3', 'NAR', "An area like Ikeja or Lekki becomes a row of switches, one per area. The right one is on. The rest are off. That's called one-hot encoding.",
     "An area like Ee-kay-jah or Lekki becomes a row of switches, one per area. The right one is on. The rest are off. That's called one hot encoding.", 0.3),
    ('d4', 'NAR', "One number is a scalar. A list of numbers is a vector. A grid is a matrix. Stack grids, and you have a tensor.", None, 0.3),
    ('d5', 'NAR', "So every flat becomes a list of numbers, which is a point in space. Two features, a dot on a graph. Fifty features, a dot in fifty dimensions. Learning means finding the pattern in where the dots land.", None, 0.4),
    ('k10', 'MODEL', "I can see in fifty dimensions.", None, 0.2),
    ('k11', 'TEACHER', "Can you?", None, 0.2),
    ('k12', 'MODEL', "No. I just multiply.", None, 0.6),

    ('ch5', 'CARD', 'A Line and Its Mistakes', None, 0),
    ('e1', 'NAR', "Now we need something that learns from the dots. That's the model. A model is a function. Numbers go in, a guess comes out.", None, 0.3),
    ('e2', 'NAR', "The simplest one is a straight line. Rent equals w times size, plus b. W is the weight, the slope. B is the bias, where the line starts.", None, 0.3),
    ('e3', 'NAR', "W and b are the parameters. Think of them as the salt and pepper in a pot of stew. Training means adjusting them until it tastes right.", None, 0.3),
    ('e4', 'NAR', "So how do we taste a line? We measure how wrong it is. For each flat, take the guess minus the real rent. Square it, so a miss below can't cancel a miss above, and big misses hurt more. Then average them all. That's the mean squared error, our loss.", None, 0.4),
    ('e5', 'NAR', "This idea is older than the light bulb. In 1805, Adrien-Marie Legendre printed it in an appendix to a book about the orbits of comets. He called it least squares.",
     "This idea is older than the light bulb. In eighteen oh five, Adrian Marie Luh-zhahn-druh printed it in an appendix to a book about the orbits of comets. He called it least squares.", 0.3),
    ('e6', 'NAR', "In 1809, Carl Friedrich Gauss wrote that he had been using it since 1795. Legendre was offended. Historians still argue over who got there first.",
     "In eighteen oh nine, Carl Friedrich Gauss wrote that he had been using it since seventeen ninety five. Luh-zhahn-druh was offended. Historians still argue over who got there first.", 0.4),
    ('k13', 'MODEL', "I invented squaring my mistakes.", None, 0.2),
    ('k14', 'TEACHER', "Join the queue. Behind two Europeans and a comet.", None, 0.6),

    ('ch6', 'CARD', 'A Hill in a Power Cut', None, 0),
    ('f1', 'NAR', "With two parameters, you could try every combination. Modern models have billions. Trying them all would never finish.", None, 0.3),
    ('f2', 'NAR', "So picture the loss as a hill. Every spot on it is one choice of w and b. The height is how wrong you are. The best model sits at the bottom.", None, 0.3),
    ('f3', 'NAR', "Then the light goes off. Power cut. You can't see the valley. You can only feel which way the ground tilts under your feet.", None, 0.3),
    ('f4', 'NAR', "That tilt is the gradient, and it points uphill. So you step the other way. Feel again. Step again. That's gradient descent. Augustin-Louis Cauchy described it in a three page note in 1847.",
     "That tilt is the gradient, and it points uphill. So you step the other way. Feel again. Step again. That's gradient descent. Augustin Louis Koh-shee described it in a three page note in eighteen forty seven.", 0.4),
    ('k15', 'MODEL', "Is this the bottom?", None, 0.2),
    ('k16', 'TEACHER', "Feel the floor.", None, 0.2),
    ('k17', 'MODEL', "It tilts. Not the bottom.", None, 0.5),
    ('f5', 'NAR', "The size of each step is the learning rate. Too small, and you're still on the hill next week. Too big, and you leap over the valley and land higher than you started. Push it far enough and the numbers blow up into NaN. Not a number.",
     "The size of each step is the learning rate. Too small, and you're still on the hill next week. Too big, and you leap over the valley and land higher than you started. Push it far enough and the numbers blow up into nan. Not a number.", 0.3),
    ('f6', 'NAR', "And some dips feel like the bottom but aren't. Those are local minima.", None, 0.6),
    ('f7', 'NAR', "Back to the stew. You don't drink the whole pot to check the salt. You taste a spoonful. Training does the same. It measures the slope on a small random handful of rows, a mini-batch. That's stochastic gradient descent. One trip through every row is an epoch.",
     "Back to the stew. You don't drink the whole pot to check the salt. You taste a spoonful. Training does the same. It measures the slope on a small random handful of rows, a mini batch. That's stochastic gradient descent. One trip through every row is an epoch.", 0.3),
    ('f8', 'NAR', "In 2014, Diederik Kingma and Jimmy Ba published Adam. It gives every parameter its own step size, and remembers which way it was already moving. Today it's a common default.",
     "In twenty fourteen, Dee-duh-rick Kingma and Jimmy Ba published Adam. It gives every parameter its own step size, and remembers which way it was already moving. Today it's a common default.", 0.3),
    ('f9', 'NAR', "Learning rate, batch size, number of epochs. The model doesn't learn those. You set them. They're called hyperparameters.", None, 0.4),
    ('k18', 'TEACHER', "Learning rate?", None, 0.2),
    ('k19', 'MODEL', "One thousand!", None, 0.5),
    ('k20', 'TEACHER', "Zero point zero zero one.", None, 0.2),
    ('k21', 'MODEL', "Boring. But it works.", None, 0.6),

    ('ch7', 'CARD', 'Old Math, New Name?', None, 0),
    ('g1', 'NAR', "Look at what we built. A loss from 1805. A way down the hill from 1847. A name from 1959.",
     "Look at what we built. A loss from eighteen oh five. A way down the hill from eighteen forty seven. A name from nineteen fifty nine.", 0.4),
    ('g2', 'NAR', "So is machine learning something new? Or old math that finally met fast enough computers?", None, 0.5),
    ('g3', 'NAR', "Keep that question in your pocket, because our straight line has a problem. Give it data that curves, like rent that jumps near the water, and no w and b can fit it.", None, 0.4),
    ('k22', 'MODEL', "It won't bend.", None, 0.2),
    ('k23', 'TEACHER', "Lines don't bend.", None, 0.5),
    ('g4', 'NAR', "In part two, we stop drawing lines. Trees, neighbours, forests. And the trap that catches every model that studies too hard.", None, 2.2),
]
DISP = {i: d for i, _, d, _, _ in L}
TTS = {i: (t or d) for i, _, d, t, _ in L}
SPK = {i: s for i, s, _, _, _ in L}
CARD_LEN = 1.6


def mp3(i): return os.path.join(AUD, i + '.mp3')


def voiced(): return [i for i, s, *_ in L if s != 'CARD']


def have_audio(): return all(os.path.exists(mp3(i)) and os.path.getsize(mp3(i)) > 0 for i in voiced())


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def make_voice():
    import asyncio, edge_tts
    os.makedirs(AUD, exist_ok=True)

    async def go():
        for i in voiced():
            if os.path.exists(mp3(i)) and os.path.getsize(mp3(i)) > 0:
                print('skip', i); continue
            v, rate = VOICES[SPK[i]]
            for attempt in range(3):
                try:
                    await edge_tts.Communicate(TTS[i], v, rate=rate).save(mp3(i))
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
_t = 0.4
for i, s, d, tt, gap in L:
    if s == 'CARD':
        dur = CARD_LEN
    else:
        dur = probe(mp3(i)) if AUDIO else len(TTS[i].split()) / 2.6 + 0.25
    T[i] = (_t, _t + dur)
    _t += dur + gap
END = _t


def at(i, word=None, frac=0.0):
    s, e = T[i]
    if word:
        k = TTS[i].lower().find(word.lower())
        if k < 0: raise ValueError('word %r not in line %s' % (word, i))
        frac = k / len(TTS[i])
    return s + (e - s) * frac


def talk(spk, tg):
    for i, s, *_ in L:
        if s == spk and T[i][0] <= tg <= T[i][1]:
            return talking(tg, T[i])
    return 0.0


def speaking(spk, tg): return talk(spk, tg) > 0 or any(s == spk and T[i][0] <= tg <= T[i][1] for i, s, *_ in L)


def caption(c, tg):
    if AUDIO: return
    for i, s, d, _, _ in L:
        if s != 'CARD' and T[i][0] <= tg <= T[i][1]:
            c.save(); screen(c)
            who = '' if s == 'NAR' else s + ': '
            words = (who + d).split(); rows, cur = [], ''
            for wd in words:
                if text_width(c, cur + ' ' + wd, 42, 'Patrick Hand') > 1600 and cur:
                    rows.append(cur); cur = wd
                else:
                    cur = (cur + ' ' + wd).strip()
            rows.append(cur)
            c.rectangle(0, 0, W, 50 * len(rows) + 36); c.set_source_rgba(0, 0, 0, 0.55); c.fill()
            for k, r in enumerate(rows):
                text(c, r, W / 2, 48 + k * 50, 42, (1, 1, 1), font='Patrick Hand', bold=False)
            c.restore()


def fin(c, tg, v=0.72):
    screen(c); vignette(c, v); caption(c, tg)


def fade_label(c, s, t0, hold=2.8):
    lower_label(c, s, ease((E.TNOW - t0) / 0.5) * (1 - smooth((E.TNOW - t0 - hold) / 0.4)))


def chalk(c, s, x, y, size=56, a=1.0, col=(0.95, 0.95, 0.9), align='c'):
    if a <= 0: return
    text(c, s, x, y, size, col, font='Patrick Hand', bold=False, a=a, align=align)


def appear(tg, t0, d=0.45): return ease((tg - t0) / d)


def mix(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))


YEL = rgb('#f4d35e'); CYAN = rgb('#9ad1d4'); RED = rgb('#ff8a7a'); CH = (0.95, 0.95, 0.9)


# ------------------------------------------------------------------ the Model (robot) and the teacher
def robot(c, x, y, s=1.0, mouth=0.0, blink=False, armL=0.25, armR=-0.25, mood='neutral', flip=False, walk=0.0, body='#8fb8c9'):
    """House-style robot mascot. x,y = feet. s=1 -> about 390 px tall."""
    c.save(); c.translate(x, y)
    if flip: c.scale(-1, 1)
    c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0), 0.25)
    bob = abs(math.sin(E.TNOW * 2.3 + x * 0.01)) * 5 + abs(math.sin(E.TNOW * 9)) * 10 * walk
    c.translate(0, -bob)
    sw = math.sin(E.TNOW * 9) * 0.35 * walk
    for k, dx in enumerate((-22, 22)):
        fx = dx + (sw if k else -sw) * 50
        line(c, dx, -70, fx, -14, 16); line(c, dx, -70, fx, -14, 9, rgb('#5d7f8c'))
        rr(c, fx - 22, -20, 44, 20, 8); fs(c, rgb('#5d7f8c'), 4)
    for side, ang in ((-1, armL), (1, armR)):
        sx, sy = side * 58, -180
        ex, ey = sx + side * math.sin(ang) * 80, sy + math.cos(ang) * 80
        line(c, sx, sy, ex, ey, 15); line(c, sx, sy, ex, ey, 8, rgb('#5d7f8c'))
        c.arc(ex, ey, 12, 0, 2 * math.pi); fs(c, rgb(body), 4)
    rr(c, -58, -215, 116, 150, 26); fs(c, rgb(body), 5)
    rr(c, -30, -185, 60, 40, 8); fs(c, rgb('#1b2b33'), 3)
    c.arc(0, -165, 8, 0, 2 * math.pi); fill(c, rgb('#ffcf5a') if math.sin(E.TNOW * 4) > 0 else rgb('#7a5c1a'))
    line(c, 0, -215, 0, -232, 12)
    hy = -300
    tilt = 0.04 * math.sin(E.TNOW * 1.4 + x * 0.01) + (0.06 * math.sin(E.TNOW * 8) if mouth > 0.08 else 0)
    c.save(); c.translate(0, hy + 60); c.rotate(tilt); c.translate(0, -(hy + 60))
    line(c, 0, hy - 64, 0, hy - 104, 5)
    c.arc(0, hy - 108, 12, 0, 2 * math.pi); fs(c, rgb('#ff6b5a') if (E.TNOW * 1.5) % 1 < 0.6 else rgb('#7a2a22'), 4)
    rr(c, -86, hy - 66, 172, 136, 34); fs(c, rgb('#b9d6e2'), 5)
    rr(c, -66, hy - 48, 132, 100, 20); fill(c, rgb('#16252c'))
    eye = rgb('#7df9ff')
    for dx in (-28, 28):
        if blink or mood == 'happy':
            if mood == 'happy' and not blink:
                c.arc(dx, hy - 4, 11, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*eye); c.set_line_width(6); c.stroke()
            else:
                line(c, dx - 10, hy - 4, dx + 10, hy - 4, 6, eye)
        else:
            h = 26 if mood != 'shocked' else 32
            rr(c, dx - 9, hy - 4 - h / 2, 18, h, 8); fill(c, eye)
        if mood == 'worried':
            line(c, dx - 14, hy - 30 + (4 if dx < 0 else -4) * -1, dx + 14, hy - 30 - (4 if dx < 0 else -4) * -1, 4, eye)
    if mouth > 0.08 or mood == 'shocked':
        mo = max(mouth, 0.8 if mood == 'shocked' else 0)
        c.save(); c.translate(0, hy + 30); c.scale(1, 0.3 + 0.7 * mo); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore(); fill(c, eye)
    else:
        line(c, -16, hy + 30, 16, hy + 30, 5, eye)
    c.restore(); c.restore()


def model(c, x, y, s=1.0, **kw):
    kw.setdefault('mouth', talk('MODEL', E.TNOW)); kw.setdefault('blink', blinking(E.TNOW, 0.6))
    robot(c, x, y, s, **kw)


def teacher(c, x, y, s=1.0, **kw):
    kw.setdefault('mouth', talk('TEACHER', E.TNOW)); kw.setdefault('blink', blinking(E.TNOW, 1.9))
    person(c, x, y, s, skin='#6b4430', shirt='#2e7d5b', pants='#2b2b33', hair='#1b120d', style='bun',
           glasses=True, **kw)


# ------------------------------------------------------------------ cards
def chapter(cid):
    def draw(c, t, tg):
        title_card(c, tg, DISP[cid], T[cid][0])
        k = ease((tg - T[cid][0] - 0.2) / 0.5)
        if k > 0: text(c, 'MACHINE LEARNING  |  PART 1', W / 2, H / 2 - 110, 46, YEL, a=k)
    return draw


# ------------------------------------------------------------------ set: IBM computer room, 1959
def board8(c, x, y, sz, tg, k_jump=0.0):
    for r in range(8):
        for q in range(8):
            c.rectangle(x + q * sz, y + r * sz, sz, sz); fill(c, rgb('#d9c59a') if (r + q) % 2 == 0 else rgb('#4a2f22'))
    c.rectangle(x, y, sz * 8, sz * 8); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for r in range(8):
        for q in range(8):
            if (r + q) % 2 == 1 and (r < 3 or r > 4):
                px, py = x + q * sz + sz / 2, y + r * sz + sz / 2
                if r == 5 and q == 2 and k_jump > 0:
                    px += sz * 2 * ease(k_jump); py -= sz * 2 * ease(k_jump) + math.sin(math.pi * clamp(k_jump)) * sz
                if r == 2 and q == 3 and k_jump > 0.6: continue
                c.arc(px, py, sz * 0.38, 0, 2 * math.pi); fs(c, rgb('#c8312c') if r > 4 else rgb('#1d1d22'), 3)


def ibm(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#2a3442'), rgb('#11161d'))
    for k in range(-1, 9):
        x = -100 + k * 250
        rr(c, x, 140, 200, 560, 8); fs(c, rgb('#9aa3a8'), 5)
        for j in range(5):
            on = math.sin(tg * (2 + k * 0.7) + j * 2.1) > 0.1
            c.arc(x + 40 + j * 30, 190, 8, 0, 2 * math.pi); fill(c, rgb('#ffcf5a') if on else rgb('#4a4030'))
        for j in range(2):
            cx_, cy_ = x + 100, 330 + j * 170
            c.arc(cx_, cy_, 62, 0, 2 * math.pi); fs(c, rgb('#2b2b33'), 5)
            for sp in range(3):
                a = tg * (1.5 + j) + sp * 2.09
                line(c, cx_, cy_, cx_ + math.cos(a) * 50, cy_ + math.sin(a) * 50, 5, (0.8, 0.8, 0.8))
    cam(c, 1.0)
    c.rectangle(-400, 760, W + 800, 600); fill(c, rgb('#262a2f'))
    glow(c, 960, 520, 820, rgb('#ffe2a8'), 0.26 * flicker(tg))
    rr(c, 560, 690, 900, 50, 6); fs(c, rgb('#6b5a44'), 5)
    for lx in (600, 1380): c.rectangle(lx, 740, 28, 100); fs(c, rgb('#5a4a36'), 4)
    board8(c, 820, 470, 27, tg, k_jump=(tg - at('a4', 'and it won')) / 0.8)
    person(c, 520, 1010, 1.05, skin='#efc7a2', shirt='#f2f2f2', jacket='#3a3f4a', tie='#2f6fb0', style='slick',
           hair='#6b6b6b', glasses=True, blink=blinking(tg, 0.2), flip=False, armR=-0.9, mood='neutral')
    if tg > T['k1'][0] - 0.3:
        model(c, 1520, 1010, 0.95, flip=True, mood='happy' if tg < T['k2'][0] else 'neutral')
        teacher(c, 1790, 1010, 1.0, flip=True)
    calendar(c, 1600, 300, 'IBM', '1959', 1.0)
    label_tag(c, 1000, 330, 'IBM 701', back((tg - at('a2', 'seven')) / 0.45), size=70)
    label_tag(c, 1150, 300, '1962: vs ROBERT NEALEY', back((tg - at('a4', 'public')) / 0.45), col='#9ad1d4', size=60)
    stamp(c, 1000, 620, 'WON', (tg - at('a4', 'and it won') - 0.2) / 0.25, size=120)
    t0 = at('a5', 'machine learning')
    k = appear(tg, t0, 0.6)
    if k > 0: label_tag(c, 960, 210, '"MACHINE LEARNING"', k, rot=0.0, size=80)
    if T['a3'][0] - 0.2 < tg: fade_label(c, 'ARTHUR SAMUEL, IBM', T['a3'][0])
    fin(c, tg)


# ------------------------------------------------------------------ set: the classroom (board changes per chapter)
def classroom_set(c, tg, content, show_teacher=True, show_model=True, model_kw=None, teacher_kw=None):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#3a3a46'), rgb('#191920'))
    rr(c, 1500, 120, 340, 380, 10); fs(c, rgb('#5a4a3a'), 6)
    vgrad(c, 1515, 135, 310, 350, rgb('#f29a5c'), rgb('#7a3c5a'))
    for k in range(5):
        hh = 60 + (k * 37) % 90
        c.rectangle(1520 + k * 62, 485 - hh, 50, hh); fill(c, rgb('#2a1f2a'))
    line(c, 1670, 135, 1670, 485, 6, rgb('#5a4a3a')); line(c, 1515, 310, 1825, 310, 6, rgb('#5a4a3a'))
    cam(c, 1.0)
    c.rectangle(-400, 790, W + 800, 600); fill(c, rgb('#3a2e26'))
    rr(c, 120, 90, 1300, 650, 10); fs(c, rgb('#6b4a2e'), 6)
    c.rectangle(145, 115, 1250, 600); fill(c, rgb('#1f3a2c'))
    glow(c, 770, 400, 700, (1, 1, 1), 0.05)
    content(c, tg)
    glow(c, 1650, 300, 600, rgb('#ffb77a'), 0.14)
    if show_teacher: teacher(c, 1500, 1020, 1.0, flip=True, **(teacher_kw or {}))
    if show_model: model(c, 1770, 1020, 0.95, flip=True, **(model_kw or {}))


def rules_board(c, tg):
    if tg < at('b4'):
        chalk(c, 'RULES?', 330, 200, 70, appear(tg, at('b2', 'write')))
        rows = [('IF yellow -> ripe', at('b2', 'yellow')), ('...some ripe ones stay green', at('b2', 'some ripe')),
                ('IF soft -> ripe', at('b2', 'soft')), ('...so is a bruised one', at('b2', 'so is'))]
        for k, (s, t0) in enumerate(rows):
            chalk(c, s, 200, 290 + k * 70, 50, appear(tg, t0), RED if k % 2 else CH, 'l')
        kx = appear(tg, at('b3', 'never end'))
        if kx > 0:
            line(c, 190, 260, 760, 560, 8, RED, kx); line(c, 760, 260, 190, 560, 8, RED, kx)
        ke = appear(tg, at('b3', 'show examples'))
        if ke > 0:
            chalk(c, 'EXAMPLES', 1060, 200, 70, ke)
            n = int(clamp((tg - at('b3', 'show examples')) / 2.5) * 24)
            for k in range(n):
                x = 860 + (k % 6) * 80; y = 270 + (k // 6) * 95
                ripe = (k * 7) % 3 != 0
                c.save(); c.translate(x, y); c.rotate(0.4); c.scale(1, 0.75); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore()
                fs(c, rgb('#f2b632') if ripe else rgb('#7cb342'), 3)
                chalk(c, 'R' if ripe else 'N', x + 32, y + 30, 30, 1, YEL if ripe else CYAN)
        kp = appear(tg, at('k6'))
        if kp > 0:
            c.save(); c.translate(1150, 640); c.scale(1.3, 0.8); c.arc(0, 0, 50, 0, 2 * math.pi); c.restore(); fs(c, rgb('#f28c28'), 4, kp)
            chalk(c, 'PAWPAW', 1150, 715, 40, kp, YEL)
    else:
        k1, k2, k3 = appear(tg, at('b4', 'artificial'), 0.6), appear(tg, at('b4', 'machine learning is'), 0.6), appear(tg, at('b4', 'deep learning'), 0.6)
        for k, (r, lab, col, yy) in enumerate(((270, 'ARTIFICIAL INTELLIGENCE', CH, 200), (185, 'MACHINE LEARNING', CYAN, 330),
                                                (95, 'DEEP LEARNING', YEL, 440))):
            kk = (k1, k2, k3)[k]
            if kk <= 0: continue
            c.arc(770, 440, r * kk, 0, 2 * math.pi); c.set_source_rgba(*col, kk); c.set_line_width(6); c.stroke()
            chalk(c, lab, 770, yy, 46 if k else 50, kk, col)
        chalk(c, '(part 3)', 770, 500, 36, k3, YEL)


def rules_scene(c, t, tg):
    classroom_set(c, tg, rules_board,
                  model_kw={'mood': 'shocked' if T['k6'][0] < tg < T['k6'][1] + 1.0 else 'neutral', 'armR': -1.0 if speaking('MODEL', tg) else -0.25},
                  teacher_kw={'armR': 1.3 if T['k4'][0] - 0.2 < tg < T['k6'][1] + 0.4 else 0.2})
    fin(c, tg)


# ------------------------------------------------------------------ set: the landlord's notebook
ROWS = [('45', '1', '0.3', '900k'), ('80', '2', '1.1', '1.6m'), ('', '3', '0.7', '2.4m'), ('3000', '1', '0.4', '850k'), ('120', '3', '2.0', '2.9m')]


def notebook(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#3a2c22'), rgb('#140e0b'))
    cam(c, 1.0)
    vgrad(c, -400, 640, W + 800, 800, rgb('#7a5532'), rgb('#3e2a19'))
    glow(c, 820, 420, 900, rgb('#ffd59a'), 0.28)
    c.save(); c.translate(800, 470); c.rotate(-0.02)
    rr(c, -600, -360, 1200, 720, 10); fs(c, rgb('#f3ead2'), 6)
    for k in range(12): line(c, -560, -250 + k * 55, 560, -250 + k * 55, 2, rgb('#9ab4d6'), 0.6)
    line(c, -440, -340, -440, 340, 3, rgb('#e08a8a'))
    text(c, 'TOY NUMBERS', 420, -300, 40, rgb('#c8312c'))
    heads = ['SIZE m2', 'ROOMS', 'TO BUS km', 'RENT']
    cols = [-330, -60, 200, 440]
    for k, h in enumerate(heads):
        text(c, h, cols[k], -220, 52, rgb('#c8312c') if k == 3 else INK)
    for r, row in enumerate(ROWS):
        y = -130 + r * 95
        for k, v in enumerate(row):
            text(c, v if v else '?', cols[k], y, 54, rgb('#c8312c') if (not v) else INK, a=1)
    ks = appear(tg, at('c1', 'one row'))
    if ks > 0:
        rr(c, -520, -175, 1080 * ks, 60, 10); c.set_source_rgba(*YEL, 0.45); c.fill()
        text(c, 'SAMPLE', -540, -128, 46, rgb('#8a6d00'), align='r', a=ks)
    kf = appear(tg, at('c2', 'those columns'))
    if kf > 0:
        rr(c, -470, -265, 790 * kf, 560, 14); c.set_source_rgba(*rgb('#2f6fb0'), 1); c.set_line_width(7); c.stroke()
        text(c, 'FEATURES', -80, 340, 54, rgb('#2f6fb0'), a=kf)
    kl = appear(tg, at('c3', 'label'))
    if kl > 0:
        rr(c, 350, -265, 180, 560, 14); c.set_source_rgba(*rgb('#c8312c'), kl); c.set_line_width(7); c.stroke()
        text(c, 'LABEL', 440, 340, 54, rgb('#c8312c'), a=kl)
    kb = appear(tg, at('c4', 'a blank'))
    if kb > 0: c.arc(-330, 60, 50, 0, 2 * math.pi); c.set_source_rgba(*rgb('#c8312c'), kb); c.set_line_width(6); c.stroke()
    kt = appear(tg, at('c4', 'three thousand'))
    if kt > 0: c.arc(-330, 155, 75, 0, 2 * math.pi); c.set_source_rgba(*rgb('#c8312c'), kt); c.set_line_width(6); c.stroke()
    c.restore()
    if tg > T['k7'][0] - 0.3:
        model(c, 1560, 1040, 0.95, flip=True, mood='happy' if tg < T['k8'][0] else 'neutral', armR=-1.2 if speaking('MODEL', tg) else -0.3)
        teacher(c, 1800, 1040, 1.0, flip=True)
    if tg < T['c1'][0] + 3.5: fade_label(c, 'LAGOS', T['c1'][0] + 0.5)
    fin(c, tg)


# ------------------------------------------------------------------ set: numbers board
def numbers_board(c, tg):
    if tg < at('d4'):
        kp = appear(tg, at('d2', 'photo'))
        r_ = np.random.default_rng(3)
        for q in range(7):
            for r in range(7):
                if kp <= 0: break
                col = (r_.uniform(0.2, 1), r_.uniform(0.2, 0.9), r_.uniform(0.1, 0.6))
                c.rectangle(210 + q * 60, 200 + r * 60, 56 * kp, 56 * kp); fill(c, col, kp)
        kz = appear(tg, at('d2', 'each pixel'))
        if kz > 0:
            c.rectangle(210 + 3 * 60, 200 + 3 * 60, 56, 56); c.set_source_rgba(1, 1, 1, kz); c.set_line_width(6); c.stroke()
            chalk(c, 'R 242   G 140   B 40', 420, 680, 50, kz, YEL)
        ko = appear(tg, at('d3', 'area'))
        if ko > 0:
            for k, nm in enumerate(('IKEJA', 'LEKKI', 'YABA', 'SURULERE')):
                y = 230 + k * 105
                chalk(c, nm, 930, y + 15, 46, ko, CH, 'l')
                on = k == 1 and tg > at('d3', 'right one')
                rr(c, 1200, y - 30, 70, 60, 10); fs(c, YEL if on else rgb('#2a4a3a'), 4, ko)
                chalk(c, '1' if on else '0', 1235, y + 15, 46, ko, INK if on else CH)
            chalk(c, 'ONE-HOT', 1090, 680, 50, appear(tg, at('d3', 'one hot')), CYAN)
    elif tg < at('d5'):
        labs = (('scalar', at('d4', 'scalar')), ('vector', at('d4', 'vector')), ('matrix', at('d4', 'matrix')), ('tensor', at('d4', 'tensor')))
        for k, (nm, t0) in enumerate(labs):
            a = appear(tg, t0)
            if a <= 0: continue
            x0 = 240 + k * 290
            if k == 0: rr(c, x0 + 60, 360, 60, 60, 6); fs(c, YEL, 4, a)
            if k == 1:
                for j in range(4): rr(c, x0 + 60, 250 + j * 62, 60, 58, 6); fs(c, YEL, 4, a)
            if k >= 2:
                lay = 1 if k == 2 else 3
                for z in range(lay - 1, -1, -1):
                    for q in range(3):
                        for j in range(3):
                            rr(c, x0 + 20 + q * 50 + z * 22, 280 + j * 50 - z * 22, 46, 46, 5); fs(c, YEL if z == 0 else CYAN, 3, a)
            chalk(c, nm, x0 + 90, 560, 54, a)
    else:
        a = appear(tg, at('d5', 'two features'))
        line(c, 260, 640, 1300, 640, 5, CH, a); line(c, 260, 640, 260, 180, 5, CH, a)
        chalk(c, 'size', 1250, 690, 40, a); chalk(c, 'rooms', 230, 160, 40, a)
        r_ = np.random.default_rng(9)
        n = int(clamp((tg - at('d5', 'two features')) / 2.0) * 40)
        for k in range(n):
            x = r_.uniform(300, 1260); y = 600 - (x - 300) * 0.35 - r_.normal(0, 50)
            c.arc(x, y, 10, 0, 2 * math.pi); fill(c, YEL)
        chalk(c, '50 features = a dot in 50 dimensions', 780, 230, 46, appear(tg, at('d5', 'fifty features')), CYAN)


def numbers_scene(c, t, tg):
    classroom_set(c, tg, numbers_board, model_kw={'mood': 'happy' if T['k10'][0] < tg < T['k11'][1] else 'neutral',
                                                   'armR': 2.4 if T['k10'][0] < tg < T['k10'][1] else -0.25})
    if tg < at('d1', 'it reads') + 2:
        for k, nm in enumerate(('MANGO', 'FLAT', 'VOICE')):
            a = appear(tg, at('d1', nm.lower())) * (1 - smooth((tg - at('d1', 'it reads') - 0.6) / 0.4))
            label_tag(c, 430 + k * 340, 420, nm + ' -> 0101', a, rot=0.05 * (k - 1), size=54)
    fin(c, tg)


# ------------------------------------------------------------------ set: line board
PTS = [(300 + k * 85, 600 - (k * 85) * 0.36 + ((k * 37) % 7 - 3) * 18) for k in range(11)]


def line_board(c, tg):
    a = appear(tg, at('e1'))
    line(c, 240, 650, 1330, 650, 5, CH, a); line(c, 240, 650, 240, 170, 5, CH, a)
    chalk(c, 'size', 1280, 700, 40, a); chalk(c, 'rent', 210, 150, 40, a)
    for x, y in PTS: c.arc(x, y, 11, 0, 2 * math.pi); fill(c, YEL, a)
    kl = appear(tg, at('e2', 'straight line'), 0.8)
    wob = 0.0
    if T['e3'][0] < tg < T['e3'][1] + 0.5: wob = 0.12 * math.sin((tg - T['e3'][0]) * 3)
    slope = -0.36 + wob; b0 = 600 + (0 if tg > at('e3', 'until') else 60 * math.sin(tg * 2) * (T['e3'][0] < tg))
    if kl > 0:
        x1 = lerp(260, 1310, kl)
        line(c, 260, b0 - 0 * slope + (260 - 300) * slope, x1, b0 + (x1 - 300) * slope, 6, CYAN)
    chalk(c, 'rent = w x size + b', 300, 230, 60, align='l', a=1) if False else chalk(c, 'rent = w x size + b', 560, 230, 60, appear(tg, at('e2', 'rent equals')), CH)
    chalk(c, 'w = slope', 420, 310, 46, appear(tg, at('e2', 'is the weight')), CYAN)
    chalk(c, 'b = start', 420, 370, 46, appear(tg, at('e2', 'is the bias')), CYAN)
    kr = appear(tg, at('e4', 'for each flat'), 0.6)
    ks = appear(tg, at('e4', 'square it'), 0.6)
    if kr > 0:
        for x, y in PTS:
            yl = b0 + (x - 300) * slope
            line(c, x, y, x, lerp(y, yl, kr), 4, RED)
            if ks > 0:
                d = abs(yl - y) * ks
                c.rectangle(x, min(y, yl), d, abs(yl - y) * ks); c.set_source_rgba(*RED, 0.3 * ks); c.fill()
    chalk(c, 'loss = average of (guess - real)^2', 1000, 175, 44, appear(tg, at('e4', 'average them')), YEL)


def line_scene(c, t, tg):
    classroom_set(c, tg, line_board, model_kw={'mood': 'happy' if T['k13'][0] < tg < T['k13'][1] + 0.3 else 'neutral'})
    if T['e3'][0] - 0.2 < tg < T['e3'][1] + 0.5:
        k = appear(tg, at('e3', 'salt'))
        c.save(); c.translate(1100, 470)
        for j, (nm, col) in enumerate((('SALT = w', '#f2f2f2'), ('PEPPER = b', '#3a2a20'))):
            rr(c, -60 + j * 180, -60, 90, 130, 18); fs(c, rgb(col), 5, k)
            text(c, nm, -15 + j * 180, 120, 40, YEL, a=k)
        c.restore()
    fin(c, tg)


# ------------------------------------------------------------------ set: 1805 study (comets)
def study(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#141a33'), rgb('#06070f'))
    r_ = np.random.default_rng(2)
    for k in range(90):
        c.arc(r_.uniform(-300, W + 300), r_.uniform(-200, 600), r_.uniform(1, 3), 0, 2 * math.pi); fill(c, (1, 1, 1), 0.4 + 0.4 * math.sin(tg * 2 + k))
    cam(c, 0.8)
    rr(c, 1050, 120, 640, 460, 14); fs(c, rgb('#2a1f18'), 8)
    vgrad(c, 1070, 140, 600, 420, rgb('#18204a'), rgb('#0a0d22'))
    cxm = 1200 + (tg % 12) * 18
    glow(c, cxm, 300, 90, rgb('#cfe8ff'), 0.6)
    for k in range(10): line(c, cxm - k * 14, 300 - k * 6, cxm - k * 14 - 30, 300 - k * 6 - 12, 6 - k * 0.5, (0.8, 0.9, 1), 0.5 - k * 0.04)
    cam(c, 1.0)
    vgrad(c, -400, 700, W + 800, 700, rgb('#4a3424'), rgb('#22160e'))
    fire(c, tg, 520, 640, 0.35)
    rr(c, 495, 640, 50, 70, 6); fs(c, rgb('#efe6cf'), 4)
    c.save(); c.translate(860, 650); c.rotate(-0.04)
    rr(c, -230, -60, 460, 120, 8); fs(c, rgb('#7a2a22'), 5)
    text(c, 'ORBITES DES COMETES', 0, -4, 40, rgb('#f3ead2'))
    text(c, '1805 - appendix', 0, 44, 34, rgb('#f4d35e'))
    c.restore()
    person(c, 1450, 1030, 1.05, skin='#efc7a2', shirt='#f2ede0', jacket='#2b3a5a', style='curly', hair='#e8e4dc',
           blink=blinking(tg, 0.4), flip=True, mood='happy' if tg < T['e6'][0] else 'worried', armR=0.8)
    kg = appear(tg, at('e6', 'carl'), 0.6)
    if kg > 0:
        person(c, 2200 - 450 * kg, 1030, 1.0, skin='#efc7a2', shirt='#f2ede0', jacket='#3b2a2a', style='short', hair='#d8d2c8',
               hat='beret', blink=blinking(tg, 1.2), flip=True, walk=1 if kg < 1 else 0, mood='neutral')
    label_tag(c, 700, 250, 'LEAST SQUARES, 1805', back((tg - at('e5', 'least squares')) / 0.45), size=60)
    label_tag(c, 1650, 260, 'SINCE 1795?', back((tg - at('e6', 'since')) / 0.45), col='#9ad1d4', size=60)
    stamp(c, 1200, 470, 'DISPUTED', (tg - at('e6', 'historians')) / 0.25, size=110)
    fade_label(c, 'ADRIEN-MARIE LEGENDRE', at('e5', 'adrian'))
    if tg > at('e6', 'carl'): fade_label(c, 'CARL FRIEDRICH GAUSS', at('e6', 'carl'))
    if tg > T['k13'][0] - 0.3:
        model(c, 260, 1040, 0.9, mood='happy' if tg < T['k14'][0] else 'neutral', armR=-2.4 if speaking('MODEL', tg) else -0.2)
    fin(c, tg)


def skit_line_scene(c, t, tg):
    """MODEL + TEACHER close skit in the classroom (k13-k14)."""
    classroom_set(c, tg, lambda c_, t_: line_board(c_, t_))
    fin(c, tg)


# ------------------------------------------------------------------ set: the hill in a power cut
def Lf(u):            # loss curve over u in [0,1]: a local dip and a deep valley
    return 0.55 * (u - 0.68) ** 2 * 6 - 0.3 * math.exp(-((u - 0.25) / 0.05) ** 2) + 0.08


def Lp(u, h=1e-4): return (Lf(u + h) - Lf(u - h)) / (2 * h)


def hx(u): return 100 + u * 1720


def hy(v): return 960 - v * 480


def gd_path(u0, lr, n):
    p = [u0]
    for _ in range(n): p.append(clamp(p[-1] - lr * Lp(p[-1])))
    return p


PATH_OK = gd_path(0.05 + 0.0, 0.0, 1)


def hill(c, t, tg):
    dark = appear(tg, at('f3', 'light goes off'), 0.15)
    cam(c, 0.6)
    vgrad(c, -400, -300, W + 800, H + 600, mix(rgb('#2a3a66'), rgb('#070a16'), dark), rgb('#05060c'))
    r_ = np.random.default_rng(4)
    for k in range(120):
        c.arc(r_.uniform(-300, W + 300), r_.uniform(-200, 500), r_.uniform(1, 3), 0, 2 * math.pi); fill(c, (1, 1, 1), (0.2 + 0.6 * dark) * (0.5 + 0.5 * math.sin(tg * 2 + k)))
    cam(c, 0.8)
    for k in range(7):
        x = -100 + k * 330; h = 120 + (k * 53) % 110
        c.rectangle(x, 560 - h, 200, h + 200); fs(c, rgb('#1d1f2a'), 4)
        for j in range(3):
            c.rectangle(x + 30 + j * 55, 600 - h, 30, 36); fill(c, rgb('#ffd27a'), 0.8 * (1 - dark))
    cam(c, 1.0)
    c.move_to(hx(-0.2), H + 400)
    for k in range(121):
        u = -0.1 + k / 100; c.line_to(hx(u), hy(Lf(u)))
    c.line_to(hx(1.1), H + 400); c.close_path()
    fs(c, mix(rgb('#3d6b3a'), rgb('#1b2a1d'), dark), 6)
    # phases
    t_desc0, t_desc1 = at('f4', 'so you step'), at('f4', 'augustin')
    t_big = at('f5', 'too big'); t_nan = at('f5', 'push it'); t_loc = at('f6')
    if tg < t_big:
        p = gd_path(0.9, 0.035, 14)
        k = clamp((tg - t_desc0) / max(0.1, t_desc1 - t_desc0)) * (len(p) - 1)
        j = int(k); fr = k - j
        u = p[min(j, len(p) - 1)] if j >= len(p) - 1 else lerp(p[j], p[j + 1], ease(fr))
        if tg < t_desc0: u = 0.9
        trail = p[:j + 1]
        stepping = 1.0 if (t_desc0 < tg < t_desc1) else 0.0
    elif tg < t_loc:
        p = [0.6, 0.88, 0.42, 0.95, 0.12, 0.98]
        k = clamp((tg - t_big) / max(0.1, t_nan - t_big)) * (len(p) - 1)
        j = int(k); fr = k - j
        u = p[-1] if j >= len(p) - 1 else lerp(p[j], p[j + 1], ease(fr))
        trail = []; stepping = 0.0
    else:
        u = 0.262; trail = []; stepping = 0.0
    for q in trail: c.arc(hx(q), hy(Lf(q)) - 6, 9, 0, 2 * math.pi); fill(c, YEL, 0.8)
    ang = math.atan(-Lp(u) * 480 / 1720)
    c.save(); c.translate(hx(u), hy(Lf(u)) + 4); c.rotate(ang * 0.6)
    model(c, 0, 0, 0.55, walk=stepping, mood='worried' if dark > 0.5 else 'neutral')
    c.restore()
    if tg > at('f4', 'tilt') and tg < t_big:
        gx, gy = hx(u), hy(Lf(u)) - 260
        d = -1 if Lp(u) > 0 else 1
        line(c, gx, gy, gx - d * 120, gy - 50, 7, RED); chalk(c, 'gradient (uphill)', gx - d * 120, gy - 70, 40, 1, RED)
        if tg > at('f4', 'step the other'):
            line(c, gx, gy + 40, gx + d * 120, gy + 90, 7, CYAN); chalk(c, 'step', gx + d * 150, gy + 120, 40, 1, CYAN)
    label_tag(c, 960, 160, 'POWER CUT', back((tg - at('f3', 'power cut')) / 0.45) * (1 - smooth((tg - at('f3', 'power cut') - 2.5) / 0.3)), size=70)
    label_tag(c, 1550, 220, 'CAUCHY, 1847', back((tg - at('f4', 'augustin')) / 0.45) * (tg < t_big), col='#9ad1d4', size=60)
    label_tag(c, 1450, 220, 'NaN', back((tg - t_nan) / 0.45) * (tg < t_loc), col='#ff8a7a', size=110)
    if tg >= t_loc:
        c.arc(hx(0.262), hy(Lf(0.262)) - 40, 110, 0, 2 * math.pi); c.set_source_rgba(*YEL, 0.9); c.set_line_width(6); c.stroke()
        chalk(c, 'LOCAL MINIMUM', hx(0.262), hy(Lf(0.262)) - 300, 56, appear(tg, t_loc), YEL)
        chalk(c, 'real bottom', hx(0.68), hy(Lf(0.68)) - 60, 46, appear(tg, t_loc + 1.0), CYAN)
    if T['k15'][0] - 0.3 < tg < T['k17'][1] + 0.4:
        teacher(c, 1750, 1060, 0.9, flip=True)
    if tg < at('f2', 'every spot') + 3 and tg > at('f2', 'picture'):
        chalk(c, 'height = loss', 380, 260, 56, appear(tg, at('f2', 'height')), YEL)
    fin(c, tg)


# ------------------------------------------------------------------ set: kitchen
def kitchen(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#4a3a2c'), rgb('#1f1610'))
    for k in range(-2, 12):
        for j in range(5): c.rectangle(-300 + k * 180, 60 + j * 120, 172, 112); fill(c, rgb('#5a4632'), 0.5)
    cam(c, 1.0)
    c.rectangle(-400, 700, W + 800, 700); fs(c, rgb('#3a3f48'), 6)
    rr(c, 540, 690, 820, 60, 8); fs(c, rgb('#2a2e35'), 5)
    glow(c, 950, 640, 200, rgb('#ff7a3c'), 0.45 + 0.1 * math.sin(tg * 15))
    boil = appear(tg, at('k19'), 0.3) * (1 - appear(tg, at('k20'), 0.5))
    c.move_to(760, 470); c.line_to(1140, 470); c.line_to(1110, 690); c.line_to(790, 690); c.close_path(); fs(c, rgb('#8a8f99'), 6)
    rr(c, 740, 455, 420, 30, 12); fs(c, rgb('#a3a8b2'), 5)
    steam(c, tg, 950, 440, 1 + 2 * boil)
    if boil > 0:
        for k in range(8):
            yy = 470 - ((tg * 300 + k * 40) % 200)
            c.arc(780 + k * 50, yy, 18, 0, 2 * math.pi); fill(c, rgb('#c45a2a'), boil * 0.8)
    knobs = [('LR', at('f9', 'learning rate')), ('BATCH', at('f9', 'batch')), ('EPOCHS', at('f9', 'epochs'))]
    for k, (nm, t0) in enumerate(knobs):
        x = 700 + k * 250; y = 880
        a = 0.2
        if nm == 'LR':
            a = 0.2 + 2.6 * appear(tg, at('k19'), 0.3) - 2.7 * appear(tg, at('k20'), 0.4)
        c.arc(x, y, 60, 0, 2 * math.pi); fs(c, rgb('#d8d8d8'), 5)
        line(c, x, y, x + math.cos(a - math.pi / 2) * 48, y + math.sin(a - math.pi / 2) * 48, 8, INK)
        chalk(c, nm, x, y + 110, 44, appear(tg, t0), YEL)
    kspoon = appear(tg, at('f7', 'spoonful'))
    if kspoon > 0 and tg < at('f8'):
        dip = math.sin(clamp((tg - at('f7', 'spoonful')) / 1.2) * math.pi)
        sx, sy = 1260 - 100 * dip, 380 + 140 * dip
        line(c, sx, sy, sx + 220, sy - 160, 14); line(c, sx, sy, sx + 220, sy - 160, 7, rgb('#c9c3b6'))
        c.save(); c.translate(sx, sy); c.scale(1, 0.6); c.arc(0, 0, 36, 0, 2 * math.pi); c.restore(); fs(c, rgb('#c9c3b6'), 5)
        label_tag(c, 1450, 300, 'MINI-BATCH', back((tg - at('f7', 'mini batch')) / 0.45), size=64)
        label_tag(c, 560, 300, 'WHOLE POT = 1 EPOCH', back((tg - at('f7', 'one trip')) / 0.45), col='#9ad1d4', size=56)
    label_tag(c, 960, 230, 'ADAM, 2014', back((tg - at('f8', 'adam')) / 0.45) * (tg < at('f9')), size=80)
    if T['f8'][0] < tg < T['f9'][0]:
        chalk(c, 'Kingma and Ba', 960, 330, 50, appear(tg, at('f8', 'kingma')), YEL)
    label_tag(c, 960, 230, 'HYPERPARAMETERS', back((tg - at('f9', 'hyperparameters')) / 0.45), col='#9ad1d4', size=72)
    label_tag(c, 1180, 420, 'NaN', back((tg - at('k19') - 0.4) / 0.45) * (1 - appear(tg, at('k20'), 0.3)), col='#ff8a7a', size=90)
    teacher(c, 360, 1060, 1.05, armR=-1.0 if T['k18'][0] < tg < T['k20'][1] else 0.2)
    model(c, 1600, 1060, 0.95, flip=True, mood='happy' if T['k19'][0] < tg < T['k19'][1] + 0.4 else ('shocked' if T['k19'][1] + 0.4 < tg < T['k20'][1] else 'neutral'))
    fin(c, tg)


# ------------------------------------------------------------------ set: ending (curve vs line)
def end_board(c, tg):
    a = 1.0
    line(c, 240, 650, 1330, 650, 5, CH, a); line(c, 240, 650, 240, 170, 5, CH, a)
    if tg < at('g3'):
        rows = (('1805  least squares', at('g1', 'a loss')), ('1847  gradient descent', at('g1', 'a way')), ('1959  "machine learning"', at('g1', 'a name')))
        for k, (s, t0) in enumerate(rows): chalk(c, s, 300, 260 + k * 110, 66, appear(tg, t0), YEL, 'l')
        chalk(c, 'new idea?  or old math + fast computers?', 780, 620, 50, appear(tg, at('g2', 'or old')), CYAN)
        return
    ka = appear(tg, at('g3', 'data that curves'), 0.8)
    for k in range(16):
        x = 300 + k * 65; xx = (x - 300) / 980
        y = 600 - 120 * xx - 380 * max(0, xx - 0.6) ** 2 * 6 * 0.5
        if k / 16 < ka: c.arc(x, y, 11, 0, 2 * math.pi); fill(c, YEL)
    kl = appear(tg, at('g3', 'no w and b'), 0.6)
    if kl > 0:
        sl = -0.25 - 0.1 * math.sin(tg * 2.5)
        line(c, 260, 610, 1320, 610 + 1060 * sl, 6, CYAN, kl)
    chalk(c, 'near the water', 1150, 220, 44, appear(tg, at('g3', 'near the water')), YEL)


def end_scene(c, t, tg):
    classroom_set(c, tg, end_board, model_kw={'armR': 1.6 + 0.3 * math.sin(tg * 6) if T['k22'][0] < tg < T['k22'][1] + 0.3 else -0.25,
                                              'mood': 'worried' if T['k22'][0] < tg < T['k23'][1] + 1 else 'neutral'})
    fin(c, tg)


def outro(c, t, tg):
    typed_card(c, tg, [('Part 2: trees, neighbours, forests', at('g4'), at('g4', 'and the trap') - 0.3, 470, 90),
                       ('and the trap of studying too hard', at('g4', 'and the trap'), T['g4'][1], 620, 100, YEL)])
    caption(c, tg)


# ------------------------------------------------------------------ assemble scenes and shots
def shots(keys, end, drift=1.05):
    """keys: [(t, cx, cy, z)] -> hard cut at each t, slow push-in until next."""
    out = []
    for k, (t0, cx, cy, z) in enumerate(keys):
        t1 = keys[k + 1][0] if k + 1 < len(keys) else end
        out.append((t0, t1, (cx, cy, z), (cx + 8, cy - 6, z * drift), smooth))
    return out


def S(i, lead=0.3): return T[i][0] - lead


def build():
    sc = []
    bounds = []
    chs = [i for i, s, *_ in L if s == 'CARD']
    # scene starts
    plan = [
        ('ch1', chapter('ch1'), 'card'),
        ('a1', ibm, 'ibm'),
        ('ch2', chapter('ch2'), 'card'),
        ('b1', rules_scene, 'rules'),
        ('ch3', chapter('ch3'), 'card'),
        ('c1', notebook, 'note'),
        ('ch4', chapter('ch4'), 'card'),
        ('d1', numbers_scene, 'nums'),
        ('ch5', chapter('ch5'), 'card'),
        ('e1', line_scene, 'line'),
        ('e5', study, 'study'),
        ('k13', study, 'study2'),
        ('ch6', chapter('ch6'), 'card'),
        ('f1', hill, 'hill'),
        ('f7', kitchen, 'kitchen'),
        ('ch7', chapter('ch7'), 'card'),
        ('g1', end_scene, 'end'),
        ('g4', outro, 'outro'),
    ]
    starts = [(0.0 if k == 0 else (T[i][0] if SPK[i] == 'CARD' else S(i))) for k, (i, _, _) in enumerate(plan)]
    for k, (i, fn, kind) in enumerate(plan):
        a = starts[k]; b = starts[k + 1] if k + 1 < len(plan) else END
        keys = SHOTS.get(kind, lambda a, b: [(a, 960, 540, 1.0)])(a, b)
        enter = 'fade' if kind != 'card' and k > 0 and plan[k - 1][2] == 'card' else 'cut'
        sc.append(Scene(kind, a, b, fn, shots(keys, b, 1.0 if kind == 'card' else 1.05), enter=enter))
    return sc


SHOTS = {
    'card': lambda a, b: [(a, 960, 540, 1.0)],
    'ibm': lambda a, b: [(a, 960, 540, 1.0), (at('a2', 'seven') - 0.2, 1000, 450, 1.35), (T['a3'][0] - 0.1, 600, 600, 1.45),
                         (at('a3', 'adjust'), 930, 560, 1.7), (T['a4'][0], 1060, 450, 1.25), (at('a4', 'and it won') - 0.1, 930, 560, 1.6),
                         (T['k1'][0] - 0.1, 1580, 640, 1.55), (T['k2'][0] - 0.05, 1760, 640, 1.6), (T['k3'][0] - 0.05, 1600, 640, 1.65),
                         (T['a5'][0], 960, 500, 1.05), (at('a5', 'so how'), 930, 560, 1.5)],
    'rules': lambda a, b: [(a, 960, 540, 1.0), (T['b2'][0], 620, 400, 1.4), (at('b3', 'show examples'), 1060, 420, 1.45),
                           (T['k4'][0] - 0.1, 1560, 640, 1.5), (T['k5'][0] - 0.05, 1760, 640, 1.6), (T['k6'][0] - 0.05, 1300, 600, 1.3),
                           (T['b4'][0], 780, 430, 1.25), (at('b4', 'deep learning'), 960, 540, 1.0)],
    'note': lambda a, b: [(a, 900, 500, 1.0), (at('c1', 'one row'), 700, 380, 1.4), (T['c2'][0], 750, 500, 1.15),
                          (T['c3'][0], 1180, 500, 1.4), (T['c4'][0], 600, 560, 1.4), (T['k7'][0] - 0.1, 1600, 650, 1.5),
                          (T['k8'][0] - 0.05, 1780, 650, 1.6), (T['k9'][0] - 0.05, 1600, 650, 1.7)],
    'nums': lambda a, b: [(a, 960, 540, 1.0), (T['d2'][0], 500, 420, 1.35), (T['d3'][0], 1100, 430, 1.4),
                          (T['d4'][0], 770, 420, 1.2), (T['d5'][0], 780, 420, 1.15), (T['k10'][0] - 0.1, 1700, 640, 1.55),
                          (T['k11'][0] - 0.05, 1520, 640, 1.6), (T['k12'][0] - 0.05, 1740, 640, 1.65)],
    'line': lambda a, b: [(a, 960, 540, 1.0), (T['e2'][0], 780, 400, 1.25), (T['e3'][0], 960, 480, 1.1),
                          (T['e4'][0], 780, 420, 1.3), (at('e4', 'square it'), 640, 480, 1.6), (at('e4', 'average them'), 780, 470, 1.2)],
    'study': lambda a, b: [(a, 960, 540, 1.0), (at('e5', 'appendix'), 860, 620, 1.6), (at('e5', 'least squares') - 0.2, 900, 460, 1.2),
                           (T['e6'][0], 1600, 640, 1.35), (at('e6', 'historians'), 1200, 520, 1.25)],
    'study2': lambda a, b: [(a, 380, 680, 1.55), (T['k14'][0] - 0.05, 1500, 600, 1.3)],
    'hill': lambda a, b: [(a, 960, 520, 1.0), (T['f3'][0], 960, 540, 1.08), (T['f4'][0], 1700, 450, 1.5),
                          (at('f4', 'so you step'), 1500, 600, 1.25), (T['k15'][0] - 0.1, 1700, 640, 1.6), (T['k16'][0] - 0.05, 1750, 700, 1.6),
                          (T['k17'][0] - 0.05, 1600, 640, 1.6), (T['f5'][0], 1300, 560, 1.15), (at('f5', 'too big'), 960, 520, 1.0),
                          (T['f6'][0], 700, 560, 1.4)],
    'kitchen': lambda a, b: [(a, 960, 540, 1.0), (at('f7', 'spoonful'), 1150, 450, 1.4), (at('f7', 'one trip'), 960, 520, 1.1),
                             (T['f8'][0], 960, 400, 1.3), (T['f9'][0], 950, 760, 1.35), (T['k18'][0] - 0.1, 420, 640, 1.6),
                             (T['k19'][0] - 0.05, 1600, 660, 1.55), (at('k19') + 0.6, 960, 560, 1.2), (T['k20'][0], 420, 640, 1.6),
                             (T['k21'][0] - 0.05, 1600, 660, 1.6)],
    'end': lambda a, b: [(a, 780, 430, 1.15), (T['g2'][0], 780, 520, 1.25), (T['g3'][0], 960, 540, 1.0),
                         (at('g3', 'data that curves'), 780, 420, 1.25), (T['k22'][0] - 0.1, 1700, 640, 1.55), (T['k23'][0] - 0.05, 1520, 640, 1.6)],
    'outro': lambda a, b: [(a, 960, 540, 1.0)],
}

SCENES = build()
E.SHAKES[:] = [(at('a4', 'and it won') + 0.2, 25), (at('e6', 'historians'), 22), (at('f5', 'push it'), 12), (at('k19') + 0.4, 10)]


def sfx_events():
    ev = []
    for i, s, *_ in L:
        if s == 'CARD': ev.append((T[i][0], 'whoosh', 0.6))
    for t_, kind in ((at('a2', 'seven'), 'pop'), (at('a4', 'public'), 'pop'), (at('a4', 'and it won') + 0.2, 'thud'),
                     (at('a5', 'machine learning'), 'ding'), (at('b3', 'never end'), 'thud'), (at('k6'), 'pop'),
                     (at('c1', 'one row'), 'tick'), (at('c2', 'those columns'), 'tick'), (at('c3', 'label'), 'tick'),
                     (at('c4', 'three thousand'), 'pop'), (at('d3', 'right one'), 'ding'), (at('e2', 'rent equals'), 'tick'),
                     (at('e5', 'least squares'), 'pop'), (at('e6', 'since'), 'pop'), (at('e6', 'historians'), 'thud'),
                     (at('f3', 'light goes off'), 'thud'), (at('f4', 'augustin'), 'pop'), (at('f5', 'push it'), 'pop'),
                     (at('f6'), 'ding'), (at('f7', 'mini batch'), 'pop'), (at('f8', 'adam'), 'pop'),
                     (at('f9', 'hyperparameters'), 'pop'), (at('k19') + 0.4, 'thud'), (at('g3', 'no w and b'), 'thud')):
        ev.append((t_, kind, 0.9))
    p_t0, p_t1 = at('f4', 'so you step'), at('f4', 'augustin')
    for k in range(14): ev.append((p_t0 + (p_t1 - p_t0) * k / 14, 'tick', 0.7))
    return ev


def stills(times=None):
    os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
    if times is None:
        times = [at('a3', 'adjust'), at('a4', 'and it won') + 0.8, T['k2'][0] + 0.3, at('b3', 'show examples') + 2.0, T['k6'][0] + 0.3,
                 at('b4', 'deep learning') + 1.0, at('c3', 'label') + 0.8, T['k7'][0] + 0.3, at('d2', 'each pixel') + 0.8,
                 at('d3', 'one hot') + 0.6, at('d4', 'tensor') + 0.8, at('d5', 'fifty features') + 1.0, at('e2', 'is the bias') + 0.6,
                 at('e4', 'average them') + 0.8, at('e6', 'historians') + 0.6, T['k13'][0] + 0.3, at('f4', 'step the other') + 0.6,
                 at('f5', 'push it') + 0.6, at('f6') + 1.2, at('f7', 'mini batch') + 0.5, T['k19'][0] + 0.6, at('g2', 'or old') + 1,
                 at('g3', 'no w and b') + 0.8, END - 1.0]
    return E.stills(SCENES, END, times, os.path.join(HERE, 'stills', 'still_{:07.2f}.png'))


def render(parts=1):
    vid = os.path.join(HERE, 'video_noaudio.mp4')
    cuts = [END * k / parts for k in range(parts + 1)]
    procs = [subprocess.Popen([sys.executable, os.path.abspath(__file__), 'part', str(cuts[k]), str(cuts[k + 1]), str(k)]) for k in range(parts)]
    for p in procs: p.wait()
    lst = os.path.join(HERE, 'parts.txt')
    with open(lst, 'w') as f:
        for k in range(parts): f.write("file 'part_%d.mp4'\n" % k)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
    bed = os.path.join(HERE, 'bed.wav')
    build_bed(END, sfx_events(), bed, mood='warm', seed=814, bpm=86)
    mix = os.path.join(HERE, 'final_audio.wav')
    if AUDIO:
        ids = voiced()
        script = os.path.join(HERE, 'mix_filter.txt')
        fl = ['[0:a]volume=0.45[bed]']
        for k, i in enumerate(ids):
            ms = int(T[i][0] * 1000); fl.append('[%d:a]adelay=%d|%d[v%d]' % (k + 1, ms, ms, k))
        fl.append(''.join('[v%d]' % k for k in range(len(ids))) + '[bed]amix=inputs=%d:normalize=0,alimiter=limit=0.95[out]' % (len(ids) + 1))
        with open(script, 'w') as f: f.write(';\n'.join(fl))
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', bed]
        for i in ids: cmd += ['-i', mp3(i)]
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
    elif cmd == 'stills': print(len(stills()), 'stills, END %.1f' % END)
    elif cmd == 'chapters':
        for i, sp, d, *_ in L:
            if sp == 'CARD': print('%d:%02d %s' % (int(T[i][0]) // 60, int(T[i][0]) % 60, d))
    elif cmd == 'part':
        a, b, k = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
        E.render(SCENES, END, os.path.join(HERE, 'part_%d.mp4' % k), a, b)
    elif cmd == 'render': render(parts=os.cpu_count() or 1)
    elif cmd == 'all':
        make_voice()
        subprocess.run([sys.executable, os.path.abspath(__file__), 'render'], check=True)
