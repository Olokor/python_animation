"""
MACHINE LEARNING, PART 2: NEIGHBOURS, TREES AND FORESTS (The Code Artist)
FINGERPRINT: seed 778430227 | entry: a number (787 guesses at an ox show) | lens: the skeptic (the robot asks) |
structure: story beats + Q&A + live experiments | comparison worlds: laundry, a tailor's shop, a fair crowd |
skit cast: the Model (robot, asks) + the teacher (answers) | ending: open question (one genius or a crowd?)

All numbers on screen come from real scikit-learn runs on make_moons(300, noise=0.32, random_state=1).

Usage (run from this folder):
  python video.py voice     -> Edge TTS audio for every line into ./audio (skips lines already made)
  python video.py stills    -> check frames into ./stills
  python video.py render    -> renders on all cores, builds sound, mixes, writes ml_part2.mp4
  python video.py mix       -> rebuild sound + mix only (reuses video_noaudio.mp4)
  python video.py chapters  -> YouTube chapter timestamps
  python video.py all       -> voice + render
"""
import os, sys, re, platform, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
import sound as SND

AUD = os.path.join(HERE, 'audio')
OUT = os.path.join(HERE, 'ml_part2.mp4')
MONO = 'Consolas' if platform.system() == 'Windows' else 'DejaVu Sans Mono'

VOICES = {
    'NAR':     ('en-US-GuyNeural', '+4%'),
    'MODEL':   ('en-GB-RyanNeural', '+0%'),      # clearer than Part 1's child voice
    'TEACHER': ('en-NG-EzinneNeural', '+0%'),
}

# ------------------------------------------------------------------ real machine learning (runs in a second)
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

X, Y = make_moons(n_samples=300, noise=0.32, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, random_state=1)
KNN5 = KNeighborsClassifier(5).fit(Xtr, ytr)
KNN1 = KNeighborsClassifier(1).fit(Xtr, ytr)
TREE2 = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xtr, ytr)
TREE4 = DecisionTreeClassifier(max_depth=4, random_state=0).fit(Xtr, ytr)
TREEF = DecisionTreeClassifier(random_state=0).fit(Xtr, ytr)
FOREST = RandomForestClassifier(200, random_state=0).fit(Xtr, ytr)
SC = {k: (m.score(Xtr, ytr), m.score(Xte, yte)) for k, m in
      (('knn5', KNN5), ('knn1', KNN1), ('tree2', TREE2), ('tree4', TREE4), ('treef', TREEF), ('forest', FOREST))}
DEPTHS = list(range(1, 13))
CURVE = [(DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr, ytr).score(Xtr, ytr),
          DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr, ytr).score(Xte, yte)) for d in DEPTHS]
Q = np.array([0.2, 0.2])
QD, QI = KNN5.kneighbors([Q]); QD, QI = QD[0], QI[0]
XR, YR = (-1.7, 2.7), (-1.45, 1.75)
GX, GY = 64, 40
_gx = np.linspace(XR[0], XR[1], GX); _gy = np.linspace(YR[1], YR[0], GY)
_G = np.array([[x, y] for y in _gy for x in _gx])


def grid(model, nx=GX, ny=GY):
    gx = np.linspace(XR[0], XR[1], nx); gy = np.linspace(YR[1], YR[0], ny)
    g = np.array([[x, y] for y in gy for x in gx])
    return model.predict_proba(g)[:, 1].reshape(ny, nx)


GRIDS = {k: grid(m) for k, m in (('knn5', KNN5), ('knn1', KNN1), ('tree2', TREE2), ('treef', TREEF), ('forest', FOREST))}
MINI = [grid(est, 32, 20) for est in FOREST.estimators_[:6]]
pct = lambda v: '%d%%' % round(v * 100)

# ------------------------------------------------------------------ script
# (id, speaker, on-screen text, TTS text or None, gap after)
L = [
    ('ch1', 'CARD', 'Eight Hundred Guesses', None, 0),
    ('a1', 'NAR', "In 1907, the statistician Francis Galton wrote about a contest at a livestock show in Plymouth, England.",
     "In nineteen oh seven, the statistician Francis Galton wrote about a contest at a livestock show in Plymouth, England.", 0.3),
    ('a2', 'NAR', "For sixpence, anyone could guess what one ox would weigh after the butcher was done. Farmers. Butchers. People who knew nothing about cattle.", None, 0.3),
    ('a3', 'NAR', "Galton kept 787 readable tickets. He lined the guesses up from lowest to highest, and took the one in the middle.",
     "Galton kept seven hundred and eighty seven readable tickets. He lined the guesses up from lowest to highest, and took the one in the middle.", 0.3),
    ('a4', 'NAR', "He reported the middle guess as 1,207 pounds. The real weight was 1,198. Off by less than one percent.",
     "He reported the middle guess as twelve hundred and seven pounds. The real weight was eleven ninety eight. Off by less than one percent.", 0.4),
    ('k1', 'MODEL', "Wait. The crowd beat the butchers?", None, 0.2),
    ('k2', 'TEACHER', "The middle of the crowd did.", None, 0.2),
    ('k3', 'MODEL', "So many ordinary guesses can make one good answer?", None, 0.2),
    ('k4', 'TEACHER', "Keep that question. We will need it.", None, 0.4),
    ('a5', 'NAR', "That question sits under some of the strongest tools in machine learning. But first we need one good guesser, and a fair way to grade it.", None, 0.6),

    ('ch2', 'CARD', 'Two Kinds of Fruit', None, 0),
    ('b1', 'NAR', "In part one, our model drew a straight line to predict a number, the rent. Predicting a number is called regression.", None, 0.3),
    ('b2', 'NAR', "Today the answer is a category. Ripe or unripe. Spam or not spam. That is called classification.", None, 0.3),
    ('k5', 'MODEL', "What are all these dots?", None, 0.2),
    ('k6', 'TEACHER', "Three hundred fruits. Softness goes across, colour goes up. Orange means ripe. Blue means unripe.", None, 0.2),
    ('k7', 'MODEL', "Are they real fruits?", None, 0.2),
    ('k8', 'TEACHER', "No. Made up, so we can see everything.", None, 0.3),
    ('b3', 'NAR', "This toy dataset is called two moons. The groups curl around each other, so no straight line can split them cleanly.", None, 0.3),
    ('b4', 'NAR', "Before any model sees it, we hide thirty percent of the points. That is the test set. The model learns from the rest, the training set. We only grade it on points it has never seen.", None, 0.3),
    ('k9', 'MODEL', "Why hide them?", None, 0.2),
    ('k10', 'TEACHER', "If you grade on what it studied, you only measure memory.", None, 0.6),

    ('ch3', 'CARD', 'Ask the Neighbours', None, 0),
    ('c1', 'NAR', "In February 1951, two Berkeley statisticians, Evelyn Fix and Joseph Hodges, wrote a report for the US Air Force School of Aviation Medicine. Inside was one of the simplest ideas in this whole series.",
     "In February nineteen fifty one, two Berkeley statisticians, Evelyn Fix and Joseph Hodges, wrote a report for the U S Air Force School of Aviation Medicine. Inside was one of the simplest ideas in this whole series.", 0.4),
    ('c2', 'NAR', "A new fruit arrives. Find the training points closest to it. Let them vote.", None, 0.3),
    ('c3', 'NAR', "That is k nearest neighbours. K is how many neighbours get a vote. Here k is five. Four orange, one blue. Ripe.", None, 0.3),
    ('k11', 'MODEL', "When does it train?", None, 0.2),
    ('k12', 'TEACHER', "It doesn't. It stores every point, and does the work when you ask.", None, 0.3),
    ('c4', 'NAR', "Here it is in Python, with the scikit-learn library. Build it, fit it, score it on the hidden points.",
     "Here it is in Python, with the sy kit learn library. Build it, fit it, score it on the hidden points.", 0.3),
    ('c5', 'NAR', "Ninety one percent of the hidden fruits, correct.", None, 0.3),
    ('c6', 'NAR', "Now set k to one. Each new point asks only its single closest neighbour. Training score, one hundred percent. Test score falls to eighty eight. Look at the map. It wraps a little island around every noisy dot.", None, 0.3),
    ('k13', 'MODEL', "One hundred percent is bad?", None, 0.2),
    ('k14', 'TEACHER', "On the training data, it is suspicious.", None, 0.6),

    ('ch4', 'CARD', 'Twenty Questions', None, 0),
    ('d1', 'NAR', "Neighbours have a cost. To answer one question, they measure the distance to every stored point. With millions of points, that gets slow.", None, 0.3),
    ('d2', 'NAR', "So try another approach. Ask yes or no questions. Is the colour score below 0.18? If yes, is it below minus 0.05? If no, is the softness below 1.44?",
     "So try another approach. Ask yes or no questions. Is the colour score below zero point one eight? If yes, is it below minus zero point zero five? If no, is the softness below one point four four?", 0.3),
    ('d3', 'NAR', "Every question cuts the board in two. That is a decision tree. In 1984, Leo Breiman, Jerome Friedman, Richard Olshen and Charles Stone published the method behind most of today's tree libraries. They called it CART.",
     "Every question cuts the board in two. That is a decision tree. In nineteen eighty four, Leo Bry-man, Jerome Friedman, Richard Olshen and Charles Stone published the method behind most of today's tree libraries. They called it cart.", 0.3),
    ('k15', 'MODEL', "How does it choose the question?", None, 0.2),
    ('k16', 'TEACHER', "It tries many cuts and keeps the one that leaves each side the least mixed.", None, 0.3),
    ('d4', 'NAR', "One common score for mixed is Gini impurity. One minus the sum of each share squared. All one kind gives zero. Half and half gives zero point five.",
     "One common score for mixed is Jee-nee impurity. One minus the sum of each share squared. All one kind gives zero. Half and half gives zero point five.", 0.3),
    ('k17', 'MODEL', "Like laundry. Whites here, colours there.", None, 0.2),
    ('k18', 'TEACHER', "And one red sock in the whites is impurity.", None, 0.3),
    ('d5', 'NAR', "Two levels of questions score seventy nine percent on the test set. Four levels, eighty two. So what if we never stop asking?", None, 0.6),

    ('ch5', 'CARD', "The Tailor's Trap", None, 0),
    ('e1', 'NAR', "Let the tree grow with no limit. It keeps cutting until every training point sits in its own pure box, eleven levels deep. Training score, one hundred percent. Test score, eighty one. Worse than four levels.", None, 0.4),
    ('e2', 'NAR', "Picture a tailor who measures a customer while he holds his breath. The suit fits perfectly. Then he breathes out.", None, 0.2),
    ('k19', 'MODEL', "I cannot breathe in this suit!", None, 0.3),
    ('k20', 'TEACHER', "You fit the training data too well.", None, 0.3),
    ('e3', 'NAR', "That is overfitting. The model learned the noise in its training points, not the pattern. The opposite, a model too simple to catch the pattern, is underfitting. One huge free size kaftan.", None, 0.3),
    ('e4', 'NAR', "Watch both scores as the tree gets deeper. Training keeps climbing. The test score rises, peaks at four levels, then sags.", None, 0.3),
    ('e5', 'NAR', "To pick that depth without peeking at the test set, carve out a third pile, the validation set. Train on one pile. Tune on another. Grade once, at the very end.", None, 0.3),
    ('k21', 'MODEL', "Three piles of the same fruit?", None, 0.2),
    ('k22', 'TEACHER', "Three piles. One honest grade.", None, 0.6),

    ('ch6', 'CARD', 'A Forest of Guessers', None, 0),
    ('f1', 'NAR', "Back to the ox. Can many rough guessers beat one?", None, 0.3),
    ('f2', 'NAR', "In 2001, Leo Breiman published random forests. Grow hundreds of trees. Give each tree a random sample of the training points, and a random choice of features at every cut. Then let them vote.",
     "In two thousand and one, Leo Bry-man published random forests. Grow hundreds of trees. Give each tree a random sample of the training points, and a random choice of features at every cut. Then let them vote.", 0.3),
    ('f3', 'NAR', "Each tree overfits in its own direction. When they vote, many of those mistakes cancel out, like the high and low guesses at the ox show.", None, 0.3),
    ('f4', 'NAR', "Two hundred trees, same data. The test score climbs from eighty one to ninety percent.", None, 0.3),
    ('k23', 'MODEL', "So the crowd wins again.", None, 0.2),
    ('k24', 'TEACHER', "Look closer. The five neighbours scored ninety one.", None, 0.2),
    ('k25', 'MODEL', "The tiny model beat the forest?", None, 0.3),
    ('f5', 'NAR', "On this small toy set, yes. On bigger, messier tables, forests usually pull ahead. No model wins everywhere. You test.", None, 0.5),
    ('f6', 'NAR', "Crowds of models have won real money. In 2006, Netflix offered one million dollars to anyone who could beat its movie recommender by ten percent. In 2009, a team called BellKor's Pragmatic Chaos won it by blending many models together.",
     "Crowds of models have won real money. In two thousand and six, Netflix offered one million dollars to anyone who could beat its movie recommender by ten percent. In two thousand and nine, a team called Bell Core's Pragmatic Chaos won it by blending many models together.", 0.3),
    ('f7', 'NAR', "Then Netflix never put the final winning blend into service. It said the extra accuracy did not justify the engineering effort.", None, 0.3),
    ('k26', 'MODEL', "A million dollars, and they did not use it?", None, 0.2),
    ('k27', 'TEACHER', "Accuracy is not the only cost.", None, 0.6),

    ('ch7', 'CARD', 'One Genius or a Crowd?', None, 0),
    ('g1', 'NAR', "So which would you trust? One deep model that knows its training data by heart? Or a crowd of rough guessers that disagree?", None, 0.4),
    ('g2', 'NAR', "Every model today shared one weakness. We handed it the features. Softness. Colour. A person picked them.", None, 0.3),
    ('g3', 'NAR', "In part three, we build models that find their own features. Neural networks.", None, 2.2),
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


# ------------------------------------------------------------------ timeline + lip sync
AUDIO = have_audio()
T = {}
ENV = {}
_t = 0.4
for i, s, d, tt, gap in L:
    if s == 'CARD':
        dur = CARD_LEN
    else:
        dur = probe(mp3(i)) if AUDIO else len(TTS[i].split()) / 2.6 + 0.25
        ENV[i] = SND.audio_envelope(mp3(i)) if AUDIO else SND.text_envelope(TTS[i], dur)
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
            return SND.mouth_from_env(ENV[i], tg - T[i][0])
    return 0.0


def speaking(spk, tg): return any(s == spk and T[i][0] <= tg <= T[i][1] for i, s, *_ in L)


def caption(c, tg):
    if AUDIO: return
    for i, s, d, _, _ in L:
        if s != 'CARD' and T[i][0] <= tg <= T[i][1]:
            c.save(); screen(c)
            who = '' if s == 'NAR' else s + ': '
            words = (who + d).split(); rows, cur = [], ''
            for wd in words:
                if text_width(c, cur + ' ' + wd, 40, 'Patrick Hand') > 1600 and cur:
                    rows.append(cur); cur = wd
                else:
                    cur = (cur + ' ' + wd).strip()
            rows.append(cur)
            c.rectangle(0, 0, W, 48 * len(rows) + 34); c.set_source_rgba(0, 0, 0, 0.55); c.fill()
            for k, r in enumerate(rows):
                text(c, r, W / 2, 46 + k * 48, 40, (1, 1, 1), font='Patrick Hand', bold=False)
            c.restore()


def fin(c, tg, v=0.7):
    screen(c); vignette(c, v); caption(c, tg)


def fade_label(c, s, t0, hold=2.8):
    lower_label(c, s, ease((E.TNOW - t0) / 0.5) * (1 - smooth((E.TNOW - t0 - hold) / 0.4)))


def appear(tg, t0, d=0.45): return ease((tg - t0) / d)


def mix(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))


def chalk(c, s, x, y, size=52, a=1.0, col=(0.95, 0.95, 0.9), align='c'):
    if a <= 0: return
    text(c, s, x, y, size, col, font='Patrick Hand', bold=False, a=a, align=align)
    c.new_path()


YEL = rgb('#f4d35e'); CYAN = rgb('#9ad1d4'); RED = rgb('#ff8a7a'); CH = (0.95, 0.95, 0.9)
RIPE = rgb('#f2a03a'); UNRIPE = rgb('#5aa9e6'); GREENB = rgb('#1f3a2c')

# ------------------------------------------------------------------ sound plan (filled while drawing is planned)
SFX = []          # (t, kind, gain)
AMBI = []         # (t0, t1, kind, gain)


def sfx(t, kind, g=1.0): SFX.append((t, kind, g))


# ------------------------------------------------------------------ characters
def robot(c, x, y, s=1.0, mouth=0.0, blink=False, armL=0.25, armR=-0.25, mood='neutral', flip=False, walk=0.0,
          body='#8fb8c9', suit=0.0, kaftan=0.0, burst_k=-1.0):
    """House-style robot. Mouth is a little equaliser driven by the voice loudness (real lip sync)."""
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
        line(c, sx, sy, ex, ey, 15); line(c, sx, sy, ex, ey, 8, rgb('#2b2f3a') if suit > 0 and burst_k < 0 else rgb('#5d7f8c'))
        c.arc(ex, ey, 12, 0, 2 * math.pi); fs(c, rgb(body), 4)
    rr(c, -58, -215, 116, 150, 26); fs(c, rgb(body), 5)
    rr(c, -30, -185, 60, 40, 8); fs(c, rgb('#1b2b33'), 3)
    c.arc(0, -165, 8, 0, 2 * math.pi); fill(c, rgb('#ffcf5a') if math.sin(E.TNOW * 4) > 0 else rgb('#7a5c1a'))
    if suit > 0 and burst_k < 0:                                   # tight suit
        rr(c, -54, -212, 108, 146, 20); fs(c, rgb('#2b2f3a'), 5)
        poly(c, [(-20, -212), (0, -160), (20, -212)]); fs(c, (0.95, 0.95, 0.95), 3)
        for k in range(3): c.arc(0, -150 + k * 26, 6, 0, 2 * math.pi); fs(c, rgb('#e3b341'), 2)
        line(c, -54, -140, 54, -140, 3, (1, 1, 1), 0.15)
    if burst_k >= 0:                                               # suit after it bursts: torn rags
        poly(c, [(-60, -214), (-30, -214), (-38, -150), (-64, -120)]); fs(c, rgb('#2b2f3a'), 4)
        poly(c, [(60, -214), (30, -214), (38, -150), (64, -120)]); fs(c, rgb('#2b2f3a'), 4)
    if kaftan > 0:
        k = ease(kaftan)
        poly(c, [(-70, -215), (70, -215), (150 * k + 70 * (1 - k), -10), (-150 * k - 70 * (1 - k), -10)]); fs(c, rgb('#2e7d5b'), 5)
        for j in range(5): line(c, -120 * k + j * 60 * k, -150, -110 * k + j * 55 * k, -30, 8, YEL, 0.8 * k)
    line(c, 0, -215, 0, -232, 12)
    hy = -300
    tilt = 0.04 * math.sin(E.TNOW * 1.4 + x * 0.01) + (0.05 * math.sin(E.TNOW * 7) if mouth > 0.1 else 0)
    c.save(); c.translate(0, hy + 60); c.rotate(tilt); c.translate(0, -(hy + 60))
    line(c, 0, hy - 64, 0, hy - 104, 5)
    c.arc(0, hy - 108, 12, 0, 2 * math.pi); fs(c, rgb('#ff6b5a') if (E.TNOW * 1.5) % 1 < 0.6 else rgb('#7a2a22'), 4)
    rr(c, -86, hy - 66, 172, 136, 34); fs(c, rgb('#b9d6e2'), 5)
    rr(c, -66, hy - 48, 132, 100, 20); fill(c, rgb('#16252c'))
    eye = rgb('#7df9ff')
    for dx in (-28, 28):
        if blink:
            line(c, dx - 10, hy - 8, dx + 10, hy - 8, 6, eye)
        elif mood == 'happy':
            c.arc(dx, hy - 6, 11, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*eye); c.set_line_width(6); c.stroke()
        else:
            h = 32 if mood == 'shocked' else 24
            rr(c, dx - 9, hy - 8 - h / 2, 18, h, 8); fill(c, eye)
        if mood == 'worried':
            line(c, dx - 14, hy - 34 + (5 if dx < 0 else -5), dx + 14, hy - 34 - (5 if dx < 0 else -5), 4, eye)
    # equaliser mouth: bars follow the voice loudness
    if mouth > 0.04 or mood == 'shocked':
        m = max(mouth, 0.7 if mood == 'shocked' else 0)
        for j, wgt in enumerate((0.55, 0.85, 1.0, 0.85, 0.55)):
            hh = 4 + 30 * m * wgt * (0.8 + 0.2 * math.sin(E.TNOW * 40 + j * 1.7))
            rr(c, -30 + j * 13, hy + 30 - hh / 2, 8, hh, 3); fill(c, eye)
    else:
        line(c, -18, hy + 30, 18, hy + 30, 5, eye)
    c.restore(); c.restore()


def model(c, x, y, s=1.0, **kw):
    kw.setdefault('mouth', talk('MODEL', E.TNOW)); kw.setdefault('blink', blinking(E.TNOW, 0.6))
    robot(c, x, y, s, **kw)


def teacher(c, x, y, s=1.0, **kw):
    kw.setdefault('mouth', talk('TEACHER', E.TNOW)); kw.setdefault('blink', blinking(E.TNOW, 1.9))
    kw.setdefault('armR', 1.1 if speaking('TEACHER', E.TNOW) else 0.2)
    person(c, x, y, s, skin='#6b4430', shirt='#2e7d5b', pants='#2b2b33', hair='#1b120d', style='bun', glasses=True, **kw)


# ------------------------------------------------------------------ board teaching tools
class Plot:
    def __init__(self, x0, y0, x1, y1, xr=XR, yr=YR): self.b, self.xr, self.yr = (x0, y0, x1, y1), xr, yr
    def X(self, x): return self.b[0] + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.b[2] - self.b[0])
    def Y(self, y): return self.b[3] - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.b[3] - self.b[1])


P_MAIN = Plot(210, 160, 900, 670)


def axes(c, P, a=1.0, xl='softness', yl='colour'):
    if a <= 0: return
    x0, y0, x1, y1 = P.b
    line(c, x0, y1, x0 + (x1 - x0) * a, y1, 4, CH); line(c, x0, y1, x0, y1 - (y1 - y0) * a, 4, CH)
    chalk(c, xl, x1 - 40, y1 + 44, 36, a); chalk(c, yl, x0 - 6, y0 - 14, 36, a, CH, 'l')


def points(c, P, tg, t0, which='all', dur=2.0, r=7, dim_test=False, a=1.0):
    """dots pop in over dur seconds from t0. which: all | train | test"""
    sets = []
    if which in ('all', 'train'): sets.append((Xtr, ytr, False))
    if which in ('all', 'test'): sets.append((Xte, yte, True))
    n_all = sum(len(s[0]) for s in sets); k = 0
    for Xs, ys, is_test in sets:
        for p, lab in zip(Xs, ys):
            kk = clamp((tg - t0) * n_all / dur - k); k += 1
            if kk <= 0: continue
            col = RIPE if lab == 1 else UNRIPE
            c.arc(P.X(p[0]), P.Y(p[1]), r * (0.6 + 0.4 * back(kk)), 0, 2 * math.pi)
            if is_test and dim_test:
                c.set_source_rgba(*col, 0.9 * a); c.set_line_width(3); c.stroke()
            else:
                fill(c, col, a)


def decision_map(c, P, g, k, a=0.32):
    """paint a model's predictions as coloured cells, sweeping left to right as k goes 0..1."""
    if k <= 0: return
    ny, nx = g.shape
    cw, chh = (P.b[2] - P.b[0]) / nx, (P.b[3] - P.b[1]) / ny
    cols = int(math.ceil(nx * clamp(k)))
    for j in range(ny):
        for i in range(cols):
            p = g[j, i]
            col = RIPE if p >= 0.5 else UNRIPE
            c.rectangle(P.b[0] + i * cw, P.b[1] + j * chh, cw + 0.6, chh + 0.6)
            fill(c, col, a * (0.45 + 0.55 * abs(p - 0.5) * 2))


def star_pt(c, x, y, r, a=1.0):
    star(c, x, y, r, r * 0.45); fs(c, (1, 1, 1), 4, a)


def tree_segments(tree, node=0, b=(XR[0], XR[1], YR[0], YR[1]), depth=0, out=None):
    out = [] if out is None else out
    t = tree.tree_
    if t.children_left[node] == -1: return out
    f, th = t.feature[node], t.threshold[node]
    x0, x1, y0, y1 = b
    if f == 0: out.append((depth, (th, y0), (th, y1)))
    else: out.append((depth, (x0, th), (x1, th)))
    lb = (x0, th, y0, y1) if f == 0 else (x0, x1, y0, th)
    rb = (th, x1, y0, y1) if f == 0 else (x0, x1, th, y1)
    tree_segments(tree, t.children_left[node], lb, depth + 1, out)
    tree_segments(tree, t.children_right[node], rb, depth + 1, out)
    return out


SEG2 = tree_segments(TREE2)
SEGF = tree_segments(TREEF)

PY_KW = set('from import for in def return print None True False and or not if else as'.split())


def code_panel(c, x, y, w, h, src, t0, t1, tg, size=30, out_lines=(), t_out=None, title='python'):
    """dark editor panel; src is typed from t0 to t1; out_lines appear at t_out."""
    rr(c, x, y, w, h, 14); fs(c, rgb('#141821'), 5)
    rr(c, x, y, w, 46, 14); fill(c, rgb('#232a36'))
    for k, col in enumerate(('#ff5f56', '#ffbd2e', '#27c93f')): c.arc(x + 26 + k * 26, y + 23, 8, 0, 2 * math.pi); fill(c, rgb(col))
    text(c, title, x + w / 2, y + 32, 26, (0.7, 0.75, 0.8), font=MONO, bold=False)
    nshow = int(len(src) * clamp((tg - t0) / max(0.01, t1 - t0)))
    shown = src[:nshow]
    lh = size * 1.32; cy = y + 46 + lh
    c.select_font_face(MONO, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    for row in shown.split('\n'):
        cx = x + 24
        for tok in re.findall(r"#.*|'[^']*'?|\d+\.?\d*|\w+|\s+|.", row):
            if tok.startswith('#'): col = (0.5, 0.6, 0.55)
            elif tok.startswith("'"): col = rgb('#c3e88d')
            elif re.fullmatch(r'\d+\.?\d*', tok): col = rgb('#f78c6c')
            elif tok in PY_KW: col = rgb('#c792ea')
            elif re.fullmatch(r'[A-Z]\w+', tok): col = rgb('#ffcb6b')
            else: col = (0.88, 0.9, 0.92)
            c.move_to(cx, cy); c.set_source_rgb(*col); c.show_text(tok)
            cx += c.text_extents(tok).x_advance if tok.strip() else c.text_extents('a' * len(tok)).x_advance
        cy += lh
    if nshow < len(src) and int(tg * 2.5) % 2 == 0:
        c.rectangle(x + 24, cy - lh - size * 0.8, 3, size); fill(c, (1, 1, 1))
    if t_out is not None and tg > t_out:
        cy += lh * 0.3
        for k, ol in enumerate(out_lines):
            if tg > t_out + k * 0.3:
                c.move_to(x + 24, cy); c.set_source_rgb(*rgb('#7df9ff')); c.show_text(ol); cy += lh
    c.new_path()


# ------------------------------------------------------------------ sets
def card(cid):
    def draw(c, t, tg):
        title_card(c, tg, DISP[cid], T[cid][0])
        k = ease((tg - T[cid][0] - 0.2) / 0.5)
        if k > 0: text(c, 'MACHINE LEARNING  |  PART 2', W / 2, H / 2 - 110, 46, YEL, a=k)
    return draw


def classroom(c, tg, content, model_kw=None, teacher_kw=None, show=True):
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
    c.rectangle(145, 115, 1250, 600); fill(c, GREENB)
    glow(c, 770, 400, 700, (1, 1, 1), 0.05)
    content(c, tg)
    glow(c, 1650, 300, 600, rgb('#ffb77a'), 0.14)
    dust(c, tg, 1450, 150, 450, 600, n=18, seed=5)
    if show:
        teacher(c, 1500, 1020, 1.0, flip=True, **(teacher_kw or {}))
        model(c, 1770, 1020, 0.95, flip=True, **(model_kw or {}))


# ---- fair (Galton)
def ox_horns(c, x, y, s, tg):
    bob = abs(math.sin(tg * 2.0 + x * 0.01)) * 3
    hx, hy, hr = x + 187.5 * s, y + (-285 - bob) * s, 78 * s
    for d in (-1, 1):
        c.new_path(); c.move_to(hx + d * 0.35 * hr, hy - 0.8 * hr)
        c.curve_to(hx + d * 0.6 * hr, hy - 1.5 * hr, hx + d * 1.2 * hr, hy - 1.4 * hr, hx + d * 1.25 * hr, hy - 1.9 * hr)
        c.set_source_rgb(*INK); c.set_line_width(20 * s); c.stroke()
        c.move_to(hx + d * 0.35 * hr, hy - 0.8 * hr)
        c.curve_to(hx + d * 0.6 * hr, hy - 1.5 * hr, hx + d * 1.2 * hr, hy - 1.4 * hr, hx + d * 1.25 * hr, hy - 1.9 * hr)
        c.set_source_rgb(0.95, 0.92, 0.82); c.set_line_width(11 * s); c.stroke()


def fair(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#f2b880'), rgb('#e98a5a'))
    glow(c, 1500, 200, 500, rgb('#fff1c4'), 0.5)
    for k in range(-2, 12):
        c.move_to(-300 + k * 220, 620); c.curve_to(-250 + k * 220, 420, -100 + k * 220, 420, -40 + k * 220, 620); fill(c, rgb('#7a9a5a'))
    cam(c, 0.8)
    for k in range(3):
        x = 80 + k * 640
        poly(c, [(x, 560), (x + 250, 300), (x + 500, 560)]); fs(c, rgb('#f3ead2'), 5)
        for j in range(5): poly(c, [(x + 250, 300), (x + 50 + j * 100, 560), (x + 100 + j * 100, 560)]); fill(c, rgb('#c8312c'), 0.8)
    rng = np.random.default_rng(3)
    for k in range(11):
        person(c, -50 + k * 190, 760, 0.62, skin=('#efc7a2', '#8d5a3b', '#e6b98f', '#6b4430')[k % 4],
               shirt=('#7a5c3e', '#3b5b8c', '#556b3a', '#8a3a3a')[k % 4], style=('short', 'bald', 'curly', 'slick')[k % 4],
               hat=('cowboy', None, 'beret', None, 'tophat')[k % 5], hair='#3a2a20', blink=blinking(tg, k * 0.7), flip=k % 2 == 0,
               armR=0.3 + 0.4 * math.sin(tg * 2 + k))
    cam(c, 1.0)
    c.rectangle(-400, 790, W + 800, 600); fill(c, rgb('#8a7a4a'))
    for k in range(9): line(c, -100 + k * 260, 900, -40 + k * 260, 880, 6, rgb('#6a5a32'))
    animal(c, 900, 960, 1.15, kind='cow', col='#8a5a3a', col2='#c9a27a', blink=blinking(tg, 0.4), mouth=0.6 if at('a2') < tg < at('a2') + 1.2 else 0)
    ox_horns(c, 900, 960, 1.15, tg)
    rr(c, 280, 560, 300, 120, 8); fs(c, rgb('#c9a27a'), 5)
    line(c, 330, 680, 330, 820, 10); line(c, 530, 680, 530, 820, 10)
    text(c, 'GUESS THE WEIGHT', 430, 610, 38, INK); text(c, '6d a ticket', 430, 660, 40, rgb('#c8312c'))
    rr(c, 1240, 760, 160, 120, 8); fs(c, rgb('#6b4a2e'), 5); text(c, 'TICKETS', 1320, 830, 34, (1, 1, 1))
    t_tk = at('a2', 'farmers')
    for k in range(10):
        tt = (tg - t_tk - k * 0.25)
        if 0 < tt < 1.0:
            sx, sy = 1000 + k * 30, 700; ex, ey = 1320, 770
            kk = ease_in(tt); xx, yy = lerp(sx, ex, kk), lerp(sy, ey, kk) - math.sin(math.pi * kk) * 160
            rr(c, xx - 22, yy - 14, 44, 28, 4); fs(c, (0.98, 0.96, 0.9), 3)
    person(c, 160, 1030, 1.05, skin='#efc7a2', shirt='#f2ede0', jacket='#2b2b33', style='bald', hair='#e8e4dc', beard='full',
           blink=blinking(tg, 0.2), armR=0.6, mood='neutral')
    t_line = at('a3', 'he lined')
    kl = appear(tg, t_line, 0.6)
    if kl > 0:
        c.save(); screen(c)
        rr(c, 260, 150, 1400, 130, 14); c.set_source_rgba(0.05, 0.05, 0.08, 0.75 * kl); c.fill()
        n = 25
        for k in range(n):
            ks = clamp((tg - t_line) * 10 - k * 0.6)
            if ks <= 0: continue
            x = 300 + k * 54; mid = k == n // 2
            hi = mid and tg > at('a3', 'took the one')
            rr(c, x, 180 - (20 if hi else 0) * ease(ks), 44, 70, 5); fs(c, YEL if hi else (0.97, 0.95, 0.9), 3)
            line(c, x + 8, 205, x + 36, 205, 3, INK, 0.5); line(c, x + 8, 222, x + 30, 222, 3, INK, 0.5)
        text(c, 'lowest', 300, 280, 30, CH, align='l', a=kl); text(c, 'highest', 1640, 280, 30, CH, align='r', a=kl)
        c.restore()
    label_tag(c, 900, 420, 'MIDDLE GUESS: 1,207 lb', back((tg - at('a4', 'middle guess')) / 0.45), size=58)
    label_tag(c, 1450, 500, 'REAL: 1,198 lb', back((tg - at('a4', 'real weight')) / 0.45), col='#9ad1d4', size=58, rot=0.08)
    stamp(c, 1150, 640, 'OFF BY 0.8%', (tg - at('a4', 'off by')) / 0.25, size=96, col='#2e7d5b')
    fade_label(c, 'FRANCIS GALTON', T['a1'][0] + 0.3)
    if tg > T['a2'][0]: fade_label(c, 'PLYMOUTH, ENGLAND', T['a2'][0] + 0.3, 2.4)
    if tg > T['k1'][0] - 0.4:
        model(c, 1560, 1040, 0.92, flip=True, mood='shocked' if T['k1'][0] < tg < T['k1'][1] else 'neutral')
        teacher(c, 1800, 1040, 1.0, flip=True)
    if tg > T['a5'][0]:
        chalk(c, 'many guesses -> one good answer?', 960, 420, 60, appear(tg, at('a5', 'that question')), YEL)
    fin(c, tg, 0.6)


# ---- data board
def data_board(c, tg):
    if tg < T['k5'][0] - 0.2:                               # regression vs classification
        k1 = appear(tg, T['b1'][0])
        P = Plot(220, 200, 700, 600, (0, 10), (0, 10))
        axes(c, P, k1, 'size', 'rent')
        for k in range(8): c.arc(P.X(1 + k), P.Y(1.5 + k * 0.9 + (k % 3 - 1) * 0.5), 8, 0, 2 * math.pi); fill(c, YEL, k1)
        line(c, P.X(0.5), P.Y(1.2), P.X(0.5 + 8.5 * appear(tg, at('b1', 'straight line'), 0.8)), P.Y(1.2 + 7.65 * appear(tg, at('b1', 'straight line'), 0.8)), 5, CYAN, k1)
        chalk(c, 'REGRESSION -> a number', 460, 680, 46, appear(tg, at('b1', 'regression')), CYAN)
        k2 = appear(tg, T['b2'][0])
        chalk(c, 'CLASSIFICATION -> a category', 1060, 230, 46, k2, YEL)
        for j, (nm, col, t0) in enumerate((('ripe', RIPE, at('b2', 'ripe')), ('unripe', UNRIPE, at('b2', 'unripe')),
                                            ('spam', RED, at('b2', 'spam')), ('not spam', CYAN, at('b2', 'not spam')))):
            a = appear(tg, t0)
            rr(c, 900 + (j % 2) * 260, 320 + (j // 2) * 140, 220, 90, 14); fs(c, col, 4, a)
            chalk(c, nm, 1010 + (j % 2) * 260, 378 + (j // 2) * 140, 46, a, INK)
        return
    t_pts = T['k6'][0]
    axes(c, P_MAIN, appear(tg, t_pts - 0.3))
    points(c, P_MAIN, tg, t_pts, 'all', 2.4)
    kl = appear(tg, at('k6', 'orange'))
    if kl > 0:
        c.arc(980, 260, 14, 0, 2 * math.pi); fill(c, RIPE, kl); chalk(c, 'ripe', 1010, 272, 44, kl, CH, 'l')
        c.arc(980, 330, 14, 0, 2 * math.pi); fill(c, UNRIPE, appear(tg, at('k6', 'blue'))); chalk(c, 'unripe', 1010, 342, 44, appear(tg, at('k6', 'blue')), CH, 'l')
    chalk(c, 'TOY DATA: two moons', 1160, 450, 44, appear(tg, at('b3', 'two moons')), YEL)
    kw = appear(tg, at('b3', 'no straight line'), 0.7)
    if kw > 0:
        sl = 0.35 * math.sin(tg * 2.2)
        line(c, P_MAIN.X(-1.6), P_MAIN.Y(0.2 - 1.6 * sl), P_MAIN.X(-1.6 + 4.2 * kw), P_MAIN.Y(0.2 + (4.2 * kw - 1.6) * sl), 6, RED)


def data_scene(c, t, tg):
    classroom(c, tg, data_board, model_kw={'armR': 1.5 if speaking('MODEL', tg) else -0.25,
                                           'mood': 'shocked' if T['k5'][0] < tg < T['k5'][1] else 'neutral'})
    fin(c, tg)


SRC_SPLIT = ("from sklearn.datasets import make_moons\n"
             "from sklearn.model_selection import train_test_split\n\n"
             "X, y = make_moons(n_samples=300, noise=0.32, random_state=1)\n"
             "X_train, X_test, y_train, y_test = train_test_split(\n"
             "    X, y, test_size=0.3, random_state=1)\n"
             "print(len(X_train), len(X_test))")


def desk_set(c, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#20242e'), rgb('#0e1016'))
    for k in range(-1, 8): rr(c, -100 + k * 300, 100, 220, 300, 8); fs(c, rgb('#2a2f3a'), 4)
    cam(c, 1.0)
    c.rectangle(-400, 860, W + 800, 600); fill(c, rgb('#4a3a2c'))
    glow(c, 900, 480, 900, rgb('#7df9ff'), 0.08)


def split_scene(c, t, tg):
    desk_set(c, tg)
    t0 = at('b4', 'we hide')
    code_panel(c, 120, 300, 1280, 500, SRC_SPLIT, t0, t0 + 5.5, tg, size=30,
               out_lines=['%d %d' % (len(Xtr), len(Xte))], t_out=t0 + 5.8)
    kb = appear(tg, at('b4', 'that is the test'))
    if kb > 0:
        c.rectangle(200, 150, 1100 * 0.7 * kb, 90); fs(c, YEL, 4)
        c.rectangle(200 + 770 * kb, 150, 330 * kb, 90); fs(c, RED, 4)
        text(c, 'TRAIN 70%  (210)', 200 + 385, 210, 44, INK, a=kb)
        text(c, 'TEST 30%  (90)', 200 + 770 + 165, 210, 40, INK, a=appear(tg, at('b4', 'that is the test') + 0.4))
    model(c, 1560, 1050, 0.95, flip=True, armR=-1.2 if speaking('MODEL', tg) else -0.2, mood='worried' if speaking('MODEL', tg) else 'neutral')
    teacher(c, 1790, 1050, 1.0, flip=True)
    fin(c, tg)


# ---- Fix and Hodges, 1951
def office51(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#4a4436'), rgb('#1e1a14'))
    rr(c, 1200, 120, 500, 380, 8); fs(c, rgb('#3a3226'), 6)
    vgrad(c, 1215, 135, 470, 350, rgb('#9cc3e0'), rgb('#e9d9b0'))
    for k in range(4): c.arc(1300 + k * 110, 470, 60, math.pi, 2 * math.pi); fill(c, rgb('#6a8a5a'))
    calendar(c, 700, 260, 'FEB', '1951', 1.0)
    cam(c, 1.0)
    c.rectangle(-400, 780, W + 800, 600); fill(c, rgb('#3a2e22'))
    rr(c, 420, 640, 1080, 50, 6); fs(c, rgb('#6b4a2e'), 5)
    glow(c, 960, 560, 700, rgb('#ffd59a'), 0.25)
    rr(c, 820, 520, 260, 120, 14); fs(c, rgb('#2b2b33'), 5)
    for k in range(3):
        for j in range(8): c.arc(855 + j * 27, 560 + k * 26, 9, 0, 2 * math.pi); fs(c, (0.9, 0.9, 0.85), 2)
    document(c, 1250, 520, 380, 300, 'DISCRIMINATORY', ['ANALYSIS', 'USAF School of', 'Aviation Medicine'], rot=0.04)
    person(c, 560, 1010, 1.0, skin='#efc7a2', shirt='#7a5c8a', style='bob', hair='#6b5a4a', glasses=True, blink=blinking(tg, 0.3), armR=-0.8)
    person(c, 1680, 1010, 1.0, skin='#efc7a2', shirt='#f2f2f2', jacket='#3a4a5a', tie='#8a3a3a', style='short', hair='#3a2a20',
           blink=blinking(tg, 1.1), flip=True, armR=-0.6)
    if tg < at('c1', 'joseph') + 2.6: fade_label(c, 'EVELYN FIX', at('c1', 'evelyn'), 1.6)
    if tg > at('c1', 'joseph'): fade_label(c, 'JOSEPH HODGES', at('c1', 'joseph'), 1.8)
    label_tag(c, 1250, 300, 'REPORT, 1951', back((tg - at('c1', 'wrote a report')) / 0.45), size=56)
    fin(c, tg)


# ---- k nearest neighbours board
def knn_board(c, tg):
    axes(c, P_MAIN)
    points(c, P_MAIN, tg, -99, 'train', 0.1)
    qa = appear(tg, at('c2', 'a new fruit'))
    qx, qy = P_MAIN.X(Q[0]), P_MAIN.Y(Q[1])
    star_pt(c, qx, qy, 20 * qa + 0.01, qa)
    kr = clamp((tg - at('c2', 'find')) / 1.6)
    if kr > 0:
        rmax = (P_MAIN.X(QD[-1]) - P_MAIN.X(0)) * 1.08
        c.arc(qx, qy, rmax * ease(kr), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(4); c.stroke()
    for k, i in enumerate(QI):
        kk = appear(tg, at('c2', 'let them vote') + k * 0.25, 0.3)
        if kk <= 0: continue
        p = Xtr[i]; col = RIPE if ytr[i] == 1 else UNRIPE
        line(c, qx, qy, P_MAIN.X(p[0]), P_MAIN.Y(p[1]), 4, col, kk)
        c.arc(P_MAIN.X(p[0]), P_MAIN.Y(p[1]), 13, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, kk); c.set_line_width(4); c.stroke()
    kt = appear(tg, at('c3', 'here k is five'))
    if kt > 0:
        chalk(c, 'k = 5', 1150, 230, 70, kt, YEL)
        nr = int(sum(ytr[QI] == 1)); nu = 5 - nr
        for k in range(5):
            a = appear(tg, at('c3', 'four orange') + k * 0.22, 0.25)
            ripe = k < nr
            c.arc(990 + k * 70, 340, 24, 0, 2 * math.pi); fill(c, RIPE if ripe else UNRIPE, a)
        chalk(c, 'ripe %d   unripe %d' % (nr, nu), 1150, 440, 52, appear(tg, at('c3', 'one blue')), CH)
        stamp(c, 1150, 570, 'RIPE', (tg - at('c3', 'ripe.')) / 0.25, size=96, col='#f2a03a', rot=-0.1)


def knn_scene(c, t, tg):
    classroom(c, tg, knn_board, model_kw={'armR': 1.5 if speaking('MODEL', tg) else -0.25})
    fin(c, tg)


SRC_KNN = ("from sklearn.neighbors import KNeighborsClassifier\n\n"
           "knn = KNeighborsClassifier(n_neighbors=5)\n"
           "knn.fit(X_train, y_train)\n"
           "print(knn.score(X_test, y_test))")


def code_knn_scene(c, t, tg):
    desk_set(c, tg)
    t0 = at('c4', 'build it') - 0.4
    code_panel(c, 120, 220, 1280, 420, SRC_KNN, t0, t0 + 4.0, tg, size=34, out_lines=['%.3f' % SC['knn5'][1]], t_out=T['c5'][0] + 0.1)
    label_tag(c, 760, 760, 'TEST: ' + pct(SC['knn5'][1]), back((tg - at('c5', 'ninety')) / 0.45), size=80, rot=0.0)
    model(c, 1560, 1050, 0.95, flip=True, mood='happy' if tg > T['c5'][0] else 'neutral')
    teacher(c, 1790, 1050, 1.0, flip=True)
    fin(c, tg)


def knn1_board(c, tg):
    Pa = Plot(180, 190, 740, 610); Pb = Plot(800, 190, 1360, 610)
    for P, g, lab, sc, t0 in ((Pa, GRIDS['knn5'], 'k = 5', SC['knn5'], T['c6'][0]), (Pb, GRIDS['knn1'], 'k = 1', SC['knn1'], at('c6', 'set k to one'))):
        a = appear(tg, t0 - 0.3)
        axes(c, P, a, '', '')
        decision_map(c, P, g, clamp((tg - t0) / 1.4))
        points(c, P, tg, -99, 'train', 0.1, r=5, a=a)
        chalk(c, lab, (P.b[0] + P.b[2]) / 2, 165, 50, a, YEL)
        chalk(c, 'train %s   test %s' % (pct(sc[0]), pct(sc[1])), (P.b[0] + P.b[2]) / 2, 680, 42,
              appear(tg, at('c6', 'training score') if lab == 'k = 1' else t0 + 0.5), CH)
    ki = appear(tg, at('c6', 'little island'))
    if ki > 0:
        for (xx, yy) in ((1.75, 0.65), (-0.2, -0.2), (0.95, 0.25)):
            c.arc(Pb.X(xx), Pb.Y(yy), 34, 0, 2 * math.pi); c.set_source_rgba(*RED, ki); c.set_line_width(5); c.stroke()


def knn1_scene(c, t, tg):
    classroom(c, tg, knn1_board, model_kw={'mood': 'shocked' if T['k13'][0] < tg < T['k13'][1] else 'neutral'})
    fin(c, tg)


# ---- decision tree board
def tree_board(c, tg):
    axes(c, P_MAIN)
    if tg < T['d2'][0]:                                   # distance lines: the cost of neighbours
        points(c, P_MAIN, tg, -99, 'train', 0.1)
        qx, qy = P_MAIN.X(Q[0]), P_MAIN.Y(Q[1])
        n = int(len(Xtr) * clamp((tg - at('d1', 'measure')) / 2.5))
        for p in Xtr[:n]: line(c, qx, qy, P_MAIN.X(p[0]), P_MAIN.Y(p[1]), 1.5, CH, 0.35)
        star_pt(c, qx, qy, 18)
        chalk(c, 'distances: %d' % n, 1150, 300, 56, appear(tg, at('d1', 'measure')), YEL)
        chalk(c, 'millions of points = slow', 1150, 420, 46, appear(tg, at('d1', 'millions')), RED)
        return
    show_map = tg > at('d5', 'two levels')
    if show_map: decision_map(c, P_MAIN, GRIDS['tree2'], clamp((tg - at('d5', 'two levels')) / 1.2))
    points(c, P_MAIN, tg, -99, 'train', 0.1)
    qs = [at('d2', 'is the colour'), at('d2', 'if yes'), at('d2', 'if no')]
    for k, (dep, p0, p1) in enumerate(SEG2):
        kk = clamp((tg - qs[k]) / 0.8)
        if kk <= 0: continue
        x0, y0, x1, y1 = P_MAIN.X(p0[0]), P_MAIN.Y(p0[1]), P_MAIN.X(p1[0]), P_MAIN.Y(p1[1])
        line(c, x0, y0, lerp(x0, x1, ease(kk)), lerp(y0, y1, ease(kk)), 7 if dep == 0 else 5, YEL if dep == 0 else CYAN)
    # tree diagram
    t2 = TREE2.tree_
    pos = {0: (1150, 200), 1: (1010, 340), 4: (1290, 340), 2: (950, 490), 3: (1070, 490), 5: (1230, 490), 6: (1350, 490)}
    labs = {0: 'colour < 0.18?', 1: 'colour < -0.05?', 4: 'softness < 1.44?'}
    tshow = {0: qs[0], 1: qs[1], 4: qs[2], 2: qs[1] + 0.6, 3: qs[1] + 0.8, 5: qs[2] + 0.6, 6: qs[2] + 0.8}
    for nd, (px, py) in pos.items():
        a = appear(tg, tshow[nd])
        if a <= 0: continue
        par = {1: 0, 4: 0, 2: 1, 3: 1, 5: 4, 6: 4}.get(nd)
        if par is not None: line(c, pos[par][0], pos[par][1] + 26, px, py - 26, 3, CH, a)
        if nd in labs:
            w = 230 if nd else 250
            rr(c, px - w / 2, py - 28, w, 56, 12); fs(c, rgb('#2c4a3a'), 3, a); chalk(c, labs[nd], px, py + 12, 32, a)
        else:
            v = t2.value[nd].ravel(); ripe = v[1] >= v[0]
            rr(c, px - 56, py - 26, 112, 52, 12); fs(c, RIPE if ripe else UNRIPE, 3, a)
            chalk(c, 'ripe' if ripe else 'unripe', px, py + 10, 30, a, INK)
    kc = appear(tg, at('d3', 'in nineteen'))
    if kc > 0: label_tag(c, 1150, 620, 'CART, 1984', back((tg - at('d3', 'in nineteen')) / 0.45), size=60, rot=-0.05)
    if T['k15'][0] < tg < T['d5'][0]:
        c.save(); c.rectangle(940, 560, 440, 150); fill(c, GREENB); c.restore()
        kg = appear(tg, T['d4'][0])
        chalk(c, 'Gini = 1 - sum(p^2)', 1160, 600, 42, kg, YEL)
        for j, (cols, val, t0) in enumerate(((['o'] * 6, '0', at('d4', 'all one kind')), (['o', 'b'] * 3, '0.5', at('d4', 'half and half')))):
            a = appear(tg, t0)
            for k, cc in enumerate(cols): c.arc(990 + j * 230 + (k % 3) * 34, 640 + (k // 3) * 34, 13, 0, 2 * math.pi); fill(c, RIPE if cc == 'o' else UNRIPE, a)
            chalk(c, '= ' + val, 1120 + j * 230, 670, 40, a, CH)
    if tg > T['d5'][0]:
        c.save(); c.rectangle(940, 560, 440, 150); fill(c, GREENB); c.restore()
        chalk(c, 'depth 2: test %s' % pct(SC['tree2'][1]), 1160, 610, 44, appear(tg, at('d5', 'two levels')), CH)
        chalk(c, 'depth 4: test %s' % pct(SC['tree4'][1]), 1160, 670, 44, appear(tg, at('d5', 'four levels')), YEL)


def tree_scene(c, t, tg):
    classroom(c, tg, tree_board, model_kw={'armR': 1.6 if speaking('MODEL', tg) else -0.25,
                                           'mood': 'happy' if T['k17'][0] < tg < T['k17'][1] + 0.3 else 'neutral'})
    fin(c, tg)


# ---- overfitting
def deep_board(c, tg):
    axes(c, P_MAIN)
    n = len(SEGF); t0 = at('e1', 'keeps cutting'); t1 = at('e1', 'eleven')
    k = clamp((tg - t0) / max(0.1, t1 - t0))
    for j, (dep, p0, p1) in enumerate(SEGF[:int(n * k)]):
        line(c, P_MAIN.X(p0[0]), P_MAIN.Y(p0[1]), P_MAIN.X(p1[0]), P_MAIN.Y(p1[1]), max(1.5, 6 - dep * 0.5), YEL if dep < 2 else CH, 0.8)
    decision_map(c, P_MAIN, GRIDS['treef'], clamp((tg - t1) / 1.0))
    points(c, P_MAIN, tg, -99, 'train', 0.1)
    chalk(c, 'depth %d' % max(1, int(TREEF.get_depth() * k)), 1150, 240, 64, appear(tg, t0), YEL)
    label_tag(c, 1150, 400, 'TRAIN ' + pct(SC['treef'][0]), back((tg - at('e1', 'training score')) / 0.45), size=64, rot=-0.06)
    label_tag(c, 1150, 560, 'TEST ' + pct(SC['treef'][1]), back((tg - at('e1', 'test score')) / 0.45), col='#ff8a7a', size=64, rot=0.05)


def deep_scene(c, t, tg):
    classroom(c, tg, deep_board, model_kw={'mood': 'worried' if tg > at('e1', 'test score') else 'neutral'})
    fin(c, tg)


def tailor(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#5a3a3a'), rgb('#22141a'))
    for k in range(-1, 9):
        for j in range(3):
            rr(c, -100 + k * 230, 140 + j * 150, 200, 110, 50); fs(c, rgb(('#c8312c', '#2f6fb0', '#e3b341', '#2e7d5b', '#7a5c8a')[(k + j) % 5]), 4)
    cam(c, 1.0)
    c.rectangle(-400, 820, W + 800, 600); fill(c, rgb('#4a2e24'))
    rr(c, 1150, 300, 260, 520, 20); fs(c, rgb('#c9c3b6'), 6); c.rectangle(1172, 322, 216, 476); fill(c, rgb('#9fb8c4'), 0.6)
    glow(c, 900, 500, 800, rgb('#ffd59a'), 0.22)
    t_b = at('e2', 'breathes out') + 0.6
    burst = tg - t_b
    kaf = (tg - at('e3', 'kaftan')) / 0.8
    model(c, 860, 1000, 1.1, suit=1.0, burst_k=burst if burst >= 0 and kaf <= 0 else -1.0, kaftan=kaf if kaf > 0 else 0,
          mood='shocked' if 0 <= burst < 2.5 else ('happy' if kaf > 0 else 'neutral'),
          armL=0.3 + (1.2 if 0 <= burst < 1.5 else 0), armR=-0.3 - (1.2 if 0 <= burst < 1.5 else 0))
    if 0 <= burst < 1.6 and kaf <= 0:
        rng = np.random.default_rng(9)
        for k in range(6):
            vx, vy = rng.uniform(-700, 700), rng.uniform(-900, -400)
            x = 860 + vx * burst; y = 800 + vy * burst + 1400 * burst * burst
            if y < 1000:
                c.arc(x, y, 12, 0, 2 * math.pi); fs(c, rgb('#e3b341'), 3)
        label_tag(c, 860, 380, 'POP!', back(burst / 0.3) * (1 - smooth((burst - 1.2) / 0.3)), col='#ff8a7a', size=110, rot=0.1)
    teacher(c, 380, 1020, 1.05, armR=1.5 if tg < t_b else 0.4)
    if tg < t_b:
        line(c, 470, 830, 760, 790, 8, rgb('#e3b341'))
        for k in range(8): line(c, 480 + k * 36, 828 - k * 5, 480 + k * 36, 812 - k * 5, 3, INK)
    label_tag(c, 1280, 260, 'OVERFITTING', back((tg - at('e3', 'overfitting')) / 0.45) * (tg < at('e3', 'the opposite')), size=64)
    label_tag(c, 1280, 260, 'UNDERFITTING', back((tg - at('e3', 'underfitting')) / 0.45), col='#9ad1d4', size=64)
    fin(c, tg)


def curve_board(c, tg):
    if tg < T['e5'][0]:
        P = Plot(230, 170, 1000, 640, (0.5, 12.5), (0.70, 1.02))
        axes(c, P, 1.0, 'tree depth', 'accuracy')
        for d in (1, 4, 8): chalk(c, str(d), P.X(d), 680, 34)
        for v in (0.7, 0.8, 0.9, 1.0): chalk(c, pct(v), 200, P.Y(v) + 10, 30, 1, CH, 'r')
        k = clamp((tg - at('e4', 'watch')) / 3.5)
        n = 1 + int((len(DEPTHS) - 1) * k)
        for j, col in ((0, YEL), (1, CYAN)):
            c.move_to(P.X(DEPTHS[0]), P.Y(CURVE[0][j]))
            for d, v in zip(DEPTHS[1:n], CURVE[1:n]): c.line_to(P.X(d), P.Y(v[j]))
            c.set_source_rgb(*col); c.set_line_width(6); c.stroke()
            for d, v in zip(DEPTHS[:n], CURVE[:n]): c.arc(P.X(d), P.Y(v[j]), 8, 0, 2 * math.pi); fill(c, col)
        chalk(c, 'train', 1120, 240, 48, appear(tg, at('e4', 'training keeps')), YEL)
        chalk(c, 'test', 1120, 320, 48, appear(tg, at('e4', 'the test score')), CYAN)
        kp = appear(tg, at('e4', 'peaks'))
        if kp > 0:
            c.arc(P.X(4), P.Y(CURVE[3][1]), 26, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, kp); c.set_line_width(5); c.stroke()
            chalk(c, 'best: depth 4', P.X(4) + 40, P.Y(CURVE[3][1]) + 70, 44, kp, YEL, 'l')
        return
    rows = (('TRAIN', 0.6, YEL, at('e5', 'train on')), ('VALIDATION', 0.2, CYAN, at('e5', 'tune on')), ('TEST', 0.2, RED, at('e5', 'grade once')))
    x = 220
    for nm, frac, col, t0 in rows:
        a = appear(tg, t0)
        w = 1100 * frac
        if a > 0:
            c.rectangle(x, 330, w * a, 140); fs(c, col, 4)
            chalk(c, nm, x + w / 2, 415, 44 if frac > 0.3 else 34, a, INK)
        x += w
    chalk(c, 'learn          tune          grade once', 770, 560, 46, appear(tg, at('e5', 'grade once') + 0.4), CH)


def curve_scene(c, t, tg):
    classroom(c, tg, curve_board, model_kw={'armR': 1.5 if speaking('MODEL', tg) else -0.25})
    fin(c, tg)


# ---- forest
def cartoon_tree(c, x, y, s, vote=None, k_vote=0.0, sway=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(sway)
    c.rectangle(-14, -120, 28, 120); fs(c, rgb('#6b4a2e'), 4)
    for (dx, dy, r) in ((0, -200, 80), (-55, -150, 60), (55, -150, 60)):
        c.arc(dx, dy, r, 0, 2 * math.pi); fs(c, rgb('#3d7a3a'), 5)
    c.arc(-20, -170, 8, 0, 2 * math.pi); fill(c, INK); c.arc(20, -170, 8, 0, 2 * math.pi); fill(c, INK)
    if vote is not None and k_vote > 0:
        line(c, 70, -120, 90, -300 * k_vote, 6)
        rr(c, 40, -300 * k_vote - 60, 100, 60, 8); fs(c, RIPE if vote else UNRIPE, 4)
        text(c, 'R' if vote else 'U', 90, -300 * k_vote - 15, 44, INK)
    c.restore()


def forest(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#9ad1e6'), rgb('#e8f2d8'))
    glow(c, 1600, 160, 300, rgb('#fff6c4'), 0.6)
    cam(c, 0.8)
    for k in range(-2, 13): c.arc(-200 + k * 200, 760, 220, math.pi, 2 * math.pi); fill(c, rgb('#7aa85a'))
    cam(c, 1.0)
    c.rectangle(-400, 800, W + 800, 600); fill(c, rgb('#5a8a3a'))
    rng = np.random.default_rng(4)
    votes = [1 if v > 0.27 else 0 for v in rng.uniform(0, 1, 14)]
    for k in range(14):
        x = 80 + k * 135 + (k % 2) * 40; y = 860 + (k % 3) * 40
        cartoon_tree(c, x, y, 0.75 + 0.1 * (k % 3), votes[k], appear(tg, at('f2', 'let them vote') + k * 0.08, 0.3),
                     0.03 * math.sin(tg * 1.4 + k))
    kv = appear(tg, at('f3', 'cancel'))
    if kv > 0:
        rr(c, 660, 140, 600, 140, 18); fs(c, (0.98, 0.96, 0.9), 5, kv)
        text(c, 'RIPE %d  vs  UNRIPE %d' % (sum(votes), 14 - sum(votes)), 960, 230, 60, INK, a=kv)
    if T['f1'][0] - 0.2 < tg < T['f2'][0] + 1.5:
        label_tag(c, 960, 300, "GALTON'S OX?", back((tg - T['f1'][0]) / 0.45), size=64)
    if tg > at('f2', 'in two thousand'): fade_label(c, 'LEO BREIMAN, RANDOM FORESTS, 2001', at('f2', 'in two thousand'), 3.0)
    fin(c, tg, 0.55)


def forest_board(c, tg):
    if tg < T['f5'][0]:
        for k, g in enumerate(MINI):
            a = appear(tg, T['f4'][0] - 0.3 + k * 0.25)
            P = Plot(190 + (k % 3) * 200, 170 + (k // 3) * 200, 370 + (k % 3) * 200, 330 + (k // 3) * 200)
            if a > 0:
                decision_map(c, P, g, a, 0.45)
                c.rectangle(*P.b[:2], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.set_source_rgba(*CH, a); c.set_line_width(2); c.stroke()
                chalk(c, 'tree %d' % (k + 1), (P.b[0] + P.b[2]) / 2, P.b[3] + 32, 28, a)
        chalk(c, '+ 194 more', 490, 640, 40, appear(tg, T['f4'][0] + 1.6), CH)
        P = Plot(860, 170, 1370, 560)
        decision_map(c, P, GRIDS['forest'], clamp((tg - at('f4', 'same data')) / 1.0))
        points(c, P, tg, at('f4', 'same data'), 'test', 0.8, r=6)
        chalk(c, 'vote of 200 trees', 1115, 610, 40, appear(tg, at('f4', 'same data')), YEL)
        label_tag(c, 1115, 680, 'TEST ' + pct(SC['forest'][1]), back((tg - at('f4', 'ninety')) / 0.45), size=58, rot=0)
        if tg > T['k24'][0]:
            c.save(); c.rectangle(150, 150, 650, 560); fill(c, GREENB); c.restore()
            bars = [('5 neighbours', SC['knn5'][1], CYAN), ('deep tree', SC['treef'][1], RED), ('tree depth 4', SC['tree4'][1], CH), ('forest', SC['forest'][1], YEL)]
            for k, (nm, v, col) in enumerate(bars):
                a = appear(tg, T['k24'][0] + k * 0.2)
                h = 400 * (v - 0.6) / 0.4 * a
                c.rectangle(200 + k * 150, 640 - h, 100, h); fs(c, col, 4)
                chalk(c, pct(v), 250 + k * 150, 625 - h, 38, a)
                chalk(c, nm, 250 + k * 150, 690, 26, a)
        return
    src = ("forest = RandomForestClassifier(\n    n_estimators=200, random_state=0)\n"
           "forest.fit(X_train, y_train)\nforest.score(X_test, y_test)")
    code_panel(c, 190, 160, 1160, 400, src, T['f5'][0] - 0.2, T['f5'][0] + 3.5, tg, size=36,
               out_lines=['%.3f' % SC['forest'][1]], t_out=T['f5'][0] + 3.8)
    chalk(c, 'no model wins everywhere: test it', 770, 650, 52, appear(tg, at('f5', 'no model')), YEL)


def forest_board_scene(c, t, tg):
    classroom(c, tg, forest_board, model_kw={'mood': 'shocked' if T['k25'][0] < tg < T['k25'][1] + 0.3 else ('happy' if T['k23'][0] < tg < T['k23'][1] else 'neutral'),
                                             'armR': 1.6 if speaking('MODEL', tg) else -0.25})
    fin(c, tg)


def living(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#2a2440'), rgb('#120f1c'))
    for k in range(-1, 9): c.rectangle(-100 + k * 240, -300, 6, 1600); fill(c, (1, 1, 1), 0.03)
    cam(c, 1.0)
    c.rectangle(-400, 800, W + 800, 600); fill(c, rgb('#3a2a2a'))
    rr(c, 560, 170, 800, 470, 16); fs(c, rgb('#16161c'), 8)
    c.rectangle(590, 200, 740, 410); fill(c, rgb('#1c2440'))
    glow(c, 960, 400, 700, rgb('#7aa8ff'), 0.15)
    for k in range(8):
        x = 620 + (k % 4) * 178; y = 230 + (k // 4) * 190
        rr(c, x, y, 160, 160, 10); fs(c, rgb(('#c8312c', '#2f6fb0', '#e3b341', '#2e7d5b', '#7a5c8a', '#f28c28', '#5aa9e6', '#9ad1d4')[k]), 3)
        for s_ in range(5):
            star(c, x + 30 + s_ * 25, y + 135, 10, 4); fs(c, YEL if s_ < 3 + k % 3 else (0.3, 0.3, 0.3), 1.5)
    rr(c, 260, 760, 1400, 160, 40); fs(c, rgb('#7a3b2e'), 6)
    model(c, 1650, 1030, 0.95, flip=True, mood='shocked' if T['k26'][0] < tg < T['k26'][1] else 'neutral')
    teacher(c, 1860, 1040, 1.0, flip=True)
    label_tag(c, 760, 130, '2006: BEAT IT BY 10%', back((tg - at('f6', 'in two thousand and six')) / 0.45), size=54)
    kch = appear(tg, at('f6', 'one million'), 0.5)
    if kch > 0:
        c.save(); c.translate(1150, 700); c.rotate(-0.05); c.scale(kch, kch)
        rr(c, -330, -110, 660, 220, 10); fs(c, rgb('#e8f0d8'), 5)
        text(c, 'PAY  $1,000,000', -300, -30, 58, INK, align='l')
        text(c, "BellKor's Pragmatic Chaos", -300, 50, 42, rgb('#2e5a3a'), align='l', a=appear(tg, at('f6', 'bell core')))
        c.restore()
    label_tag(c, 1250, 130, '2009: WON BY BLENDING', back((tg - at('f6', 'in two thousand and nine')) / 0.45), col='#9ad1d4', size=54, rot=0.06)
    stamp(c, 1150, 690, 'BLEND NOT USED', (tg - at('f7', 'never')) / 0.25, size=90)
    fade_label(c, 'THE NETFLIX PRIZE, 2006-2009', T['f6'][0] + 0.2, 3.0)
    fin(c, tg)


def end_board(c, tg):
    if tg < T['g2'][0]:
        a = appear(tg, at('g1', 'one deep'))
        cartoon_tree(c, 450, 640, 1.6, None)
        chalk(c, 'ONE GENIUS?', 450, 200, 60, a, YEL)
        b = appear(tg, at('g1', 'or a crowd'))
        if b > 0:
            for k in range(9): cartoon_tree(c, 900 + (k % 3) * 160, 420 + (k // 3) * 110, 0.45, None)
        chalk(c, 'A CROWD?', 1060, 200, 60, b, CYAN)
        return
    ka = appear(tg, at('g2', 'we handed'))
    chalk(c, 'features picked by a person:', 770, 220, 50, ka, CH)
    for k, (nm, t0) in enumerate((('softness', at('g2', 'softness')), ('colour', at('g2', 'colour')))):
        a = appear(tg, t0)
        rr(c, 360 + k * 420, 290, 320, 90, 16); fs(c, YEL, 4, a); chalk(c, nm, 520 + k * 420, 350, 50, a, INK)
    kn = appear(tg, at('g3', 'find their own'), 0.8)
    if kn > 0:
        lay = [(470, 3), (770, 4), (1070, 2)]
        pts_ = [[(x, 520 + (j - (n - 1) / 2) * 60) for j in range(n)] for x, n in lay]
        for a_, b_ in zip(pts_[:-1], pts_[1:]):
            for p in a_:
                for q in b_: line(c, p[0], p[1], q[0], q[1], 2, CH, 0.5 * kn)
        for col in pts_:
            for p in col: c.arc(p[0], p[1], 18, 0, 2 * math.pi); fs(c, CYAN, 3, kn)
        chalk(c, 'PART 3: neural networks', 770, 700, 50, appear(tg, at('g3', 'neural')), YEL)


def end_scene(c, t, tg):
    classroom(c, tg, end_board)
    fin(c, tg)


# ------------------------------------------------------------------ assemble
def shots(keys, end, drift=1.05):
    out = []
    for k, (t0, cx, cy, z) in enumerate(keys):
        t1 = keys[k + 1][0] if k + 1 < len(keys) else end
        out.append((t0, t1, (cx, cy, z), (cx + 8, cy - 6, z * drift), smooth))
    return out


def S(i, lead=0.3): return T[i][0] - lead


TEACH = (1500, 650, 1.6); ROBO = (1760, 640, 1.6); BOARD = (770, 420, 1.2); WIDE = (960, 540, 1.0)


def qa(*ids):
    """camera keys that cut to whoever speaks on each Q&A line"""
    return [(T[i][0] - 0.08,) + (ROBO if SPK[i] == 'MODEL' else TEACH) for i in ids]


PLAN = [
    ('ch1', card('ch1'), 'card', None, []),
    ('a1', fair, 'fair', 'crowd', lambda a, b: [(a, 960, 540, 1.0), (T['a2'][0], 900, 700, 1.3), (at('a2', 'farmers'), 1100, 600, 1.2),
                                                 (T['a3'][0], 300, 650, 1.5), (at('a3', 'he lined'), 960, 300, 1.25), (T['a4'][0], 1100, 480, 1.15),
                                                 (at('a4', 'off by'), 1150, 600, 1.4)] + qa('k1', 'k2', 'k3', 'k4') + [(T['a5'][0], 960, 480, 1.05)]),
    ('ch2', card('ch2'), 'card', None, []),
    ('b1', data_scene, 'data', 'room', lambda a, b: [(a, 470, 420, 1.35), (T['b2'][0], 1060, 400, 1.35)] + qa('k5') +
     [(T['k6'][0] - 0.1, 620, 420, 1.3)] + qa('k7', 'k8') + [(T['b3'][0], 770, 420, 1.2)]),
    ('b4', split_scene, 'split', 'room', lambda a, b: [(a, 760, 380, 1.15), (at('b4', 'that is the test'), 700, 300, 1.4),
                                                       (at('b4', 'that is the test') + 2.5, 760, 520, 1.25)] +
     [(T['k9'][0] - 0.08, 1560, 700, 1.6), (T['k10'][0] - 0.08, 1780, 700, 1.6)]),
    ('ch3', card('ch3'), 'card', None, []),
    ('c1', office51, 'office', 'office', lambda a, b: [(a, 960, 540, 1.0), (at('c1', 'evelyn'), 600, 650, 1.5), (at('c1', 'joseph'), 1650, 650, 1.5),
                                                       (at('c1', 'wrote a report'), 1200, 480, 1.4), (at('c1', 'inside'), 960, 500, 1.1)]),
    ('c2', knn_scene, 'knn', 'room', lambda a, b: [(a, 560, 420, 1.4), (T['c3'][0], 770, 420, 1.15), (at('c3', 'here k is five'), 1100, 420, 1.35)] +
     qa('k11', 'k12')),
    ('c4', code_knn_scene, 'codeknn', 'room', lambda a, b: [(a, 760, 430, 1.15), (T['c5'][0], 760, 560, 1.25)]),
    ('c6', knn1_scene, 'knn1', 'room', lambda a, b: [(a, 770, 420, 1.15), (at('c6', 'look at the map'), 1080, 400, 1.5)] + qa('k13', 'k14')),
    ('ch4', card('ch4'), 'card', None, []),
    ('d1', tree_scene, 'tree', 'room', lambda a, b: [(a, 770, 420, 1.15), (T['d2'][0], 560, 420, 1.4), (at('d2', 'if yes'), 1150, 360, 1.5),
                                                     (T['d3'][0], 770, 420, 1.15), (at('d3', 'in nineteen'), 1150, 560, 1.4)] +
     qa('k15', 'k16') + [(T['d4'][0], 1160, 640, 1.7)] + qa('k17', 'k18') + [(T['d5'][0], 770, 420, 1.15)]),
    ('ch5', card('ch5'), 'card', None, []),
    ('e1', deep_scene, 'deep', 'room', lambda a, b: [(a, 560, 420, 1.35), (at('e1', 'training score'), 960, 460, 1.1)]),
    ('e2', tailor, 'tailor', 'shop', lambda a, b: [(a, 960, 540, 1.0), (at('e2', 'holds his breath'), 650, 600, 1.35),
                                                   (at('e2', 'breathes out'), 860, 620, 1.4), (T['k19'][0] - 0.08, 860, 640, 1.55), (T['k20'][0] - 0.08, 420, 650, 1.6),
                                                   (T['e3'][0], 960, 540, 1.05), (at('e3', 'kaftan'), 860, 640, 1.35)]),
    ('e4', curve_scene, 'curve', 'room', lambda a, b: [(a, 620, 410, 1.3), (at('e4', 'peaks'), 470, 360, 1.6), (T['e5'][0], 770, 420, 1.15)] + qa('k21', 'k22')),
    ('ch6', card('ch6'), 'card', None, []),
    ('f1', forest, 'forest', 'forest', lambda a, b: [(a, 960, 540, 1.0), (T['f2'][0], 700, 640, 1.3), (at('f2', 'let them vote'), 960, 560, 1.0),
                                                     (T['f3'][0], 960, 300, 1.25)]),
    ('f4', forest_board_scene, 'fboard', 'room', lambda a, b: [(a, 480, 420, 1.35), (at('f4', 'same data'), 1110, 420, 1.4)] + qa('k23', 'k24') +
     [(T['k24'][1] + 0.1, 480, 430, 1.4), (T['k25'][0] - 0.08,) + ROBO, (T['f5'][0], 770, 420, 1.15)]),
    ('f6', living, 'living', 'living', lambda a, b: [(a, 960, 450, 1.0), (at('f6', 'one million'), 1150, 650, 1.35), (at('f6', 'in two thousand and nine'), 1100, 420, 1.15),
                                                     (T['f7'][0], 1150, 650, 1.3)] + [(T['k26'][0] - 0.08, 1660, 680, 1.6), (T['k27'][0] - 0.08, 1850, 680, 1.6)]),
    ('ch7', card('ch7'), 'card', None, []),
    ('g1', end_scene, 'end', 'room', lambda a, b: [(a, 770, 420, 1.15), (T['g2'][0], 770, 420, 1.2), (at('g3', 'find their own'), 770, 520, 1.25)]),
]


def build():
    starts = [(0.0 if k == 0 else (T[i][0] if SPK[i] == 'CARD' else S(i))) for k, (i, *_) in enumerate(PLAN)]
    sc = []
    for k, (i, fn, kind, amb, keyf) in enumerate(PLAN):
        a = starts[k]; b = starts[k + 1] if k + 1 < len(PLAN) else END
        keys = keyf(a, b) if keyf else [(a, 960, 540, 1.0)]
        keys = sorted([kk for kk in keys if a - 0.01 <= kk[0] < b], key=lambda kk: kk[0])
        if not keys or keys[0][0] > a + 0.01: keys = [(a,) + (keys[0][1:] if keys else (960, 540, 1.0))] + keys
        enter = 'fade' if kind != 'card' and k > 0 and PLAN[k - 1][2] == 'card' else 'cut'
        sc.append(Scene(kind, a, b, fn, shots(keys, b, 1.0 if kind == 'card' else 1.05), enter=enter))
        if amb: AMBI.append((a, b, amb, 1.0))
    return sc


SCENES = build()
E.SHAKES[:] = [(at('a4', 'off by'), 22), (at('e2', 'breathes out') + 0.6, 28), (at('f7', 'never'), 22),
               (at('c3', 'ripe.'), 18), (at('d3', 'in nineteen'), 8)]


def plan_sfx():
    SFX.clear()
    for i, s, *_ in L:
        if s == 'CARD': sfx(T[i][0], 'whoosh', 0.6)
    sfx(at('a2') + 0.1, 'moo', 0.9)
    for k in range(10): sfx(at('a2', 'farmers') + k * 0.25 + 0.95, 'rustle', 0.5)
    for k in range(13): sfx(at('a3', 'he lined') + k * 0.06 * 2, 'plink', 0.35)
    sfx(at('a3', 'took the one'), 'ding', 0.8)
    sfx(at('a4', 'middle guess'), 'pop'); sfx(at('a4', 'real weight'), 'pop'); sfx(at('a4', 'off by'), 'thud'); sfx(at('a4', 'off by') + 0.1, 'chime', 0.8)
    sfx(at('b1', 'straight line'), 'chalk'); sfx(at('b1', 'regression'), 'chalk', 0.8); sfx(T['b2'][0], 'chalk')
    for w in ('ripe', 'unripe', 'spam', 'not spam'): sfx(at('b2', w), 'pop', 0.6)
    for k in range(24): sfx(T['k6'][0] + k * 0.1, 'plink_hi' if k % 2 else 'plink', 0.25)
    sfx(at('b3', 'two moons'), 'chalk', 0.7); sfx(at('b3', 'no straight line'), 'buzz', 0.7)
    t0 = at('b4', 'we hide'); sfx(t0, 'typing'); sfx(t0 + 1.0, 'typing'); sfx(t0 + 2.0, 'typing'); sfx(t0 + 3.0, 'typing'); sfx(t0 + 4.0, 'typing')
    sfx(at('b4', 'that is the test'), 'pop'); sfx(t0 + 5.8, 'ding', 0.7)
    sfx(at('c1', 'wrote a report'), 'pop')
    sfx(at('c2', 'a new fruit'), 'plink_hi'); sfx(at('c2', 'find'), 'sweep', 0.7)
    for k in range(5): sfx(at('c2', 'let them vote') + k * 0.25, 'plink_hi' if ytr[QI[k]] else 'plink_lo', 0.7)
    for k in range(5): sfx(at('c3', 'four orange') + k * 0.22, 'tick', 1.0)
    sfx(at('c3', 'ripe.'), 'thud')
    t0 = at('c4', 'build it') - 0.4
    for k in range(4): sfx(t0 + k, 'typing')
    sfx(T['c5'][0] + 0.1, 'ding', 0.6); sfx(at('c5', 'ninety'), 'chime')
    sfx(T['c6'][0], 'sweep'); sfx(at('c6', 'set k to one'), 'sweep'); sfx(at('c6', 'falls to'), 'buzz', 0.6)
    sfx(at('c6', 'little island'), 'pop', 0.7)
    for k in range(16): sfx(at('d1', 'measure') + k * 0.15, 'tick', 0.6)
    for w in ('is the colour', 'if yes', 'if no'): sfx(at('d2', w), 'snip'); sfx(at('d2', w) + 0.1, 'chalk', 0.6)
    sfx(at('d3', 'in nineteen'), 'pop')
    sfx(T['d4'][0], 'chalk'); sfx(at('d4', 'all one kind'), 'plink'); sfx(at('d4', 'half and half'), 'plink_lo')
    sfx(at('d5', 'two levels'), 'sweep'); sfx(at('d5', 'four levels'), 'chime', 0.6)
    t0 = at('e1', 'keeps cutting')
    for k in range(14): sfx(t0 + k * (at('e1', 'eleven') - t0) / 14, 'snip', 0.5)
    sfx(at('e1', 'training score'), 'pop'); sfx(at('e1', 'test score'), 'buzz')
    t_b = at('e2', 'breathes out') + 0.6
    sfx(t_b, 'burst'); sfx(t_b + 0.05, 'buttons')
    sfx(at('e3', 'overfitting'), 'pop'); sfx(at('e3', 'underfitting'), 'pop'); sfx(at('e3', 'kaftan'), 'whoosh', 0.7)
    for k in range(12): sfx(at('e4', 'watch') + k * 3.5 / 11, 'plink', 0.3)
    sfx(at('e4', 'peaks'), 'ding')
    for w in ('train on', 'tune on', 'grade once'): sfx(at('e5', w), 'thud', 0.5)
    sfx(at('f1'), 'moo', 0.6)
    for k in range(14): sfx(at('f2', 'let them vote') + k * 0.08, 'pop', 0.35)
    sfx(at('f3', 'cancel'), 'ding')
    for k in range(6): sfx(T['f4'][0] - 0.3 + k * 0.25, 'sweep', 0.4)
    sfx(at('f4', 'same data'), 'sweep'); sfx(at('f4', 'ninety'), 'chime')
    for k in range(4): sfx(T['k24'][0] + k * 0.2, 'pop', 0.5)
    for k in range(3): sfx(T['f5'][0] + k, 'typing')
    sfx(at('f6', 'in two thousand and six'), 'pop'); sfx(at('f6', 'one million'), 'cash'); sfx(at('f6', 'in two thousand and nine'), 'pop')
    sfx(at('f7', 'never'), 'thud')
    sfx(at('g1', 'or a crowd'), 'pop'); sfx(at('g2', 'softness'), 'pop'); sfx(at('g2', 'colour'), 'pop'); sfx(at('g3', 'find their own'), 'sweep')


def stills(times=None):
    os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
    if times is None:
        times = [at('a2', 'farmers') + 0.6, at('a3', 'took the one') + 0.4, at('a4', 'off by') + 0.6, T['k1'][0] + 0.3,
                 at('b2', 'not spam') + 0.5, at('k6', 'blue') + 1, at('b3', 'no straight line') + 0.6, at('b4', 'that is the test') + 3,
                 at('c1', 'joseph') + 0.5, at('c3', 'ripe.') + 0.5, T['k12'][0] + 0.5, T['c5'][0] + 1.0,
                 at('c6', 'little island') + 0.6, at('d1', 'millions') + 0.6, at('d3', 'in nineteen') + 0.6, at('d4', 'half and half') + 0.6,
                 at('e1', 'test score') + 0.6, at('e2', 'breathes out') + 0.9, at('e3', 'kaftan') + 1.0, at('e4', 'peaks') + 0.6,
                 at('e5', 'grade once') + 0.6, at('f3', 'cancel') + 0.5, at('f4', 'ninety') + 0.5, T['k24'][1] + 0.3,
                 T['f5'][0] + 4.5, at('f7', 'never') + 0.6, at('g1', 'or a crowd') + 0.6, at('g3', 'neural') + 0.6]
    return E.stills(SCENES, END, times, os.path.join(HERE, 'stills', 'still_{:07.2f}.png'))


def build_audio():
    plan_sfx()
    bed = os.path.join(HERE, 'bed.wav')
    SND.build_soundtrack(END, SFX, AMBI, bed, mood='warm', seed=778, bpm=92, music_gain=0.5)
    mixp = os.path.join(HERE, 'final_audio.wav')
    if AUDIO:
        ids = voiced()
        fl = ['[0:a]volume=0.5[bed]']
        for k, i in enumerate(ids):
            ms = int(T[i][0] * 1000); fl.append('[%d:a]adelay=%d|%d[v%d]' % (k + 1, ms, ms, k))
        fl.append(''.join('[v%d]' % k for k in range(len(ids))) + '[bed]amix=inputs=%d:normalize=0,alimiter=limit=0.95[out]' % (len(ids) + 1))
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', bed]
        for i in ids: cmd += ['-i', mp3(i)]
        cmd += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '44100', mixp]
        subprocess.run(cmd, check=True)
    else:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', bed, '-af', 'volume=0.9', mixp], check=True)
    vid = os.path.join(HERE, 'video_noaudio.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', mixp, '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-shortest', OUT], check=True)
    print('done:', OUT, 'duration %.1fs' % END, '(voiced)' if AUDIO else '(preview, no voice)')


def render(parts=1):
    vid = os.path.join(HERE, 'video_noaudio.mp4')
    cuts = [END * k / parts for k in range(parts + 1)]
    procs = [subprocess.Popen([sys.executable, os.path.abspath(__file__), 'part', str(cuts[k]), str(cuts[k + 1]), str(k)]) for k in range(parts)]
    for p in procs: p.wait()
    lst = os.path.join(HERE, 'parts.txt')
    with open(lst, 'w') as f:
        for k in range(parts): f.write("file 'part_%d.mp4'\n" % k)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
    build_audio()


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
    elif cmd == 'mix': build_audio()
    elif cmd == 'render': render(parts=os.cpu_count() or 1)
    elif cmd == 'all':
        make_voice()
        subprocess.run([sys.executable, os.path.abspath(__file__), 'render'], check=True)
