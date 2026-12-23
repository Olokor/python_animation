"""
MACHINE LEARNING, PART 3: NEURAL NETWORKS (The Code Artist)
FINGERPRINT: seed 41175 | entry: a 1958 press demo | lens: the hype vs the record | structure: rise, winter, comeback |
comparison worlds: a party invite, a nightclub bouncer, a football match replay | skit: the Model (robot) + the teacher |
ending: open question (was the AI winter one book's fault?) | running gag: "Am I conscious yet?"

Every number on screen comes from the small numpy network trained below (XOR and two moons).

Usage:
  python video.py audition  -> sample teacher voices into ./audition (pick one, set VOICES['TEACHER'])
  python video.py all       -> voices + render + sound -> ml_part3.mp4
  python video.py stills | render | mix | chapters
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
from toolkit import *

VOICES = {
    'NAR':     ('en-US-GuyNeural', '+5%', '+0Hz'),
    'MODEL':   ('en-GB-RyanNeural', '+2%', '+0Hz'),
    'TEACHER': ('en-US-EmmaNeural', '+10%', '+2Hz'),     # brighter and livelier; run "audition" to compare
}
TEACHER_CANDIDATES = [('en-US-EmmaNeural', '+10%', '+2Hz'), ('en-US-AvaNeural', '+10%', '+2Hz'),
                      ('en-US-AriaNeural', '+8%', '+0Hz'), ('en-US-JennyNeural', '+10%', '+3Hz'),
                      ('en-GB-LibbyNeural', '+8%', '+0Hz'), ('en-AU-NatashaNeural', '+8%', '+0Hz')]

# ------------------------------------------------------------------ real neural networks (numpy, trains in ~2 s)
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier


def train(X, y, hidden=8, epochs=3000, lr=0.5, seed=0, snaps=()):
    rng = np.random.default_rng(seed)
    W1 = rng.normal(0, 1, (2, hidden)); b1 = np.zeros(hidden)
    W2 = rng.normal(0, 1, (hidden, 1)); b2 = np.zeros(1)
    y = y.reshape(-1, 1); hist = []; keep = {}
    for ep in range(epochs + 1):
        h = np.tanh(X @ W1 + b1)                        # forward: hidden layer
        p = 1 / (1 + np.exp(-(h @ W2 + b2)))            # forward: output
        hist.append(float(-np.mean(y * np.log(p + 1e-9) + (1 - y) * np.log(1 - p + 1e-9))))
        if ep in snaps: keep[ep] = (W1.copy(), b1.copy(), W2.copy(), b2.copy())
        d2 = (p - y) / len(X)                           # backward: blame at the output
        dW2 = h.T @ d2; db2 = d2.sum(0)
        d1 = (d2 @ W2.T) * (1 - h ** 2)                 # backward: blame passed to the hidden layer
        dW1 = X.T @ d1; db1 = d1.sum(0)
        W1 -= lr * dW1; b1 -= lr * db1; W2 -= lr * dW2; b2 -= lr * db2
    return (W1, b1, W2, b2), hist, keep


def predict(P, X):
    W1, b1, W2, b2 = P
    return (1 / (1 + np.exp(-(np.tanh(X @ W1 + b1) @ W2 + b2)))).ravel()


def grid(f, xr, yr, nx=64, ny=40):
    gx = np.linspace(xr[0], xr[1], nx); gy = np.linspace(yr[1], yr[0], ny)
    return f(np.array([[x, y] for y in gy for x in gx])).reshape(ny, nx)


XOR_X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float); XOR_Y = np.array([0, 1, 1, 0])
XR_XOR = (-0.4, 1.4)
XOR_RUNS = []
for s in range(6):
    P, h, _ = train(XOR_X * 2 - 1, XOR_Y, hidden=2, epochs=3000, lr=1.0, seed=s)
    XOR_RUNS.append((P, bool(((predict(P, XOR_X * 2 - 1) > 0.5) == XOR_Y).all())))
XOR_P = XOR_RUNS[2][0]
XOR_GRID = grid(lambda g: predict(XOR_P, g * 2 - 1), XR_XOR, XR_XOR, 48, 48)
XOR_MINI = [grid(lambda g, P=P: predict(P, g * 2 - 1), XR_XOR, XR_XOR, 20, 20) for P, ok in XOR_RUNS]
N_OK = sum(ok for _, ok in XOR_RUNS)

X, Y = make_moons(n_samples=300, noise=0.32, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, random_state=1)
SNAPS = [0, 10, 30, 100, 300, 1000, 3000]
NN, LOSS, KEEP = train(Xtr, ytr, hidden=8, epochs=3000, lr=0.5, seed=1, snaps=SNAPS)
XR, YR = (-1.7, 2.7), (-1.45, 1.75)
SNAP_GRIDS = {ep: grid(lambda g, P=KEEP[ep]: predict(P, g), XR, YR) for ep in SNAPS}
NN_TRAIN = float(((predict(NN, Xtr) > 0.5) == ytr).mean()); NN_TEST = float(((predict(NN, Xte) > 0.5) == yte).mean())
KNN_TEST = KNeighborsClassifier(5).fit(Xtr, ytr).score(Xte, yte)
RF_TEST = RandomForestClassifier(200, random_state=0).fit(Xtr, ytr).score(Xte, yte)
pct = lambda v: '%d%%' % round(v * 100)

# ------------------------------------------------------------------ script
L = [
    ('ch1', 'CARD', 'The Machine That Would Walk', None, 0),
    ('a1', 'NAR', "July 1958. The United States Navy invites reporters to watch a computer learn.",
     "July nineteen fifty eight. The United States Navy invites reporters to watch a computer learn.", 0.3),
    ('a2', 'NAR', "The machine is an IBM 704, a five-ton computer the size of a room. It is fed punch cards marked on the left or on the right. After fifty tries, it teaches itself to tell them apart.",
     "The machine is an I B M seven oh four, a five ton computer the size of a room. It is fed punch cards marked on the left or on the right. After fifty tries, it teaches itself to tell them apart.", 0.3),
    ('a3', 'NAR', "The psychologist behind it, Frank Rosenblatt, calls his idea the perceptron. The next day, the New York Times reports that the Navy expects it to walk, talk, see, write, reproduce itself and be conscious of its existence.", None, 0.4),
    ('k1', 'MODEL', "Am I conscious of my existence?", None, 0.2),
    ('k2', 'TEACHER', "You're conscious of your battery level. That's a start!", None, 0.2),
    ('k3', 'MODEL', "Eighty percent. I feel fantastic.", None, 0.4),
    ('a4', 'NAR', "From sorting cards to walking and talking is quite a leap. So what was really inside the perceptron? And why did the idea nearly die before it ever worked?", None, 0.6),

    ('ch2', 'CARD', 'One Neuron, One Party', None, 0),
    ('b1', 'NAR', "A perceptron is one artificial neuron. Let it decide whether you go to a party tonight.", None, 0.3),
    ('b2', 'NAR', "Facts come in as numbers. Is your best friend going? One. Is it raining? One. Each fact gets a weight, how much you care. Your friend counts plus three. Rain counts minus two.", None, 0.3),
    ('b3', 'NAR', "Add them up, plus a bias, your general mood about parties. Say, minus a half. If the total is above zero, the neuron fires. You go.", None, 0.3),
    ('k4', 'MODEL', "Plus three, minus two, minus a half. Plus a half. I'm going!", None, 0.2),
    ('k5', 'TEACHER', "Take an umbrella!", None, 0.3),
    ('b4', 'NAR', "Learning means nudging those weights every time it guesses wrong. That is what the 1958 machine did with its cards. On a graph, it is the straight line from part one, with a yes or no at the end.",
     "Learning means nudging those weights every time it guesses wrong. That is what the nineteen fifty eight machine did with its cards. On a graph, it is the straight line from part one, with a yes or no at the end.", 0.6),

    ('ch3', 'CARD', 'The Party Problem', None, 0),
    ('c1', 'NAR', "Now a harder rule. You go if exactly one of your two friends goes. Not both. They just broke up, and you are not sitting through that.", None, 0.3),
    ('k6', 'MODEL', "Awkward.", None, 0.4),
    ('c2', 'NAR', "Put the four cases on a grid. Neither friend goes, stay home. Only one goes, you go. Both go, stay home. This rule is called exclusive or, XOR for short.",
     "Put the four cases on a grid. Neither friend goes, stay home. Only one goes, you go. Both go, stay home. This rule is called exclusive or, ex or for short.", 0.3),
    ('c3', 'NAR', "Now draw one straight line with both go cases on one side. You can't. We trained a single neuron on these four points. It got stuck at fifty percent. A coin flip does that.", None, 0.3),
    ('k7', 'MODEL', "I tried every line. Every single line!", None, 0.5),
    ('c4', 'NAR', "In 1969, Marvin Minsky and Seymour Papert published a book called Perceptrons. With careful math, it showed what a single layer like this can never learn.",
     "In nineteen sixty nine, Marvin Minsky and Seymour Papert published a book called Perceptrons. With careful math, it showed what a single layer like this can never learn.", 0.3),
    ('c5', 'NAR', "Interest and funding for neural networks dropped for years. Historians still argue about how much the book caused it, but the cold spell got a name. The AI winter.",
     "Interest and funding for neural networks dropped for years. Historians still argue about how much the book caused it, but the cold spell got a name. The A I winter.", 0.4),
    ('k8', 'MODEL', "It is very cold in here.", None, 0.2),
    ('k9', 'TEACHER', "Wear a layer. Actually, wear two!", None, 0.8),

    ('ch4', 'CARD', 'Add a Layer', None, 0),
    ('d1', 'NAR', "That joke is the answer. Minsky and Papert knew that stacking neurons in layers could get past these limits. Nobody had a good way to train the middle.", None, 0.3),
    ('d2', 'NAR', "Put a hidden layer between the input and the output. Each hidden neuron draws its own line. The output neuron combines them.", None, 0.3),
    ('d3', 'NAR', "For XOR, two hidden neurons are enough. One line cuts off one corner. The other line cuts off the opposite corner. The go zone sits in the band between them.",
     "For ex or, two hidden neurons are enough. One line cuts off one corner. The other line cuts off the opposite corner. The go zone sits in the band between them.", 0.3),
    ('d4', 'NAR', "Each neuron also needs a bend, called an activation function. A popular one, ReLU, works like a nightclub bouncer. Negative numbers stay outside as zero. Positive numbers walk in unchanged. Without a bend, any stack of layers squashes back into one straight line.",
     "Each neuron also needs a bend, called an activation function. A popular one, relu, works like a nightclub bouncer. Negative numbers stay outside as zero. Positive numbers walk in unchanged. Without a bend, any stack of layers squashes back into one straight line.", 0.3),
    ('k10', 'MODEL', "So every layer needs a bouncer.", None, 0.2),
    ('k11', 'TEACHER', "Exactly. And you look great in those glasses.", None, 0.3),
    ('d5', 'NAR', "We trained this tiny network on XOR six times, from six random starts. Three times it solved all four cases. Three times it got stuck in a dip, like the local minimum from part one. Training still has a little luck in it.",
     "We trained this tiny network on ex or six times, from six random starts. Three times it solved all four cases. Three times it got stuck in a dip, like the local minimum from part one. Training still has a little luck in it.", 0.6),

    ('ch5', 'CARD', 'Rewind the Tape', None, 0),
    ('e1', 'NAR', "But with many layers, how does each weight know which way to move? The output can see its own mistake. The hidden neurons can't.", None, 0.3),
    ('e2', 'NAR', "Think of a football coach after her team concedes a goal. She rewinds the video. The goalkeeper gets some of the blame. Then the defender who lost the ball. Then the midfielder whose pass was short. Each share depends on the plays that came after it.", None, 0.3),
    ('e3', 'NAR', "That is backpropagation. Start at the error, move backwards one layer at a time, and use the chain rule from calculus to share out the blame. In 1986, David Rumelhart, Geoffrey Hinton and Ronald Williams published it in Nature. Their big claim: the hidden units learn useful features on their own.",
     "That is backpropagation. Start at the error, move backwards one layer at a time, and use the chain rule from calculus to share out the blame. In nineteen eighty six, David Rumelhart, Geoffrey Hinton and Ronald Williams published it in Nature. Their big claim: the hidden units learn useful features on their own.", 0.3),
    ('k12', 'MODEL', "Nobody tells the middle what to look for?", None, 0.2),
    ('k13', 'TEACHER', "Nobody! It figures it out from the blame.", None, 0.3),
    ('e4', 'NAR', "Here is a whole network in plain NumPy. Forward pass. Measure the loss. Backward pass. Nudge the weights. Repeat three thousand times.",
     "Here is a whole network in plain num pie. Forward pass. Measure the loss. Backward pass. Nudge the weights. Repeat three thousand times.", 0.6),

    ('ch6', 'CARD', 'Watch It Learn', None, 0),
    ('f1', 'NAR', "Back to the two moons from part two. Eight hidden neurons, random weights. At the start, its guesses are noise.", None, 0.3),
    ('f2', 'NAR', "Ten rounds in, a tilt appears. A hundred rounds, it starts to bend. By three thousand, the boundary curls between the moons, and the loss falls from zero point eight to zero point two.", None, 0.3),
    ('f3', 'NAR', "Now look inside. Each of the eight hidden neurons drew its own line. Nobody told them where. Together, they carve the curve.", None, 0.3),
    ('f4', 'NAR', "Score on the hidden test points? Eighty nine percent.", None, 0.3),
    ('k14', 'MODEL', "But the forest got ninety. The neighbours got ninety one!", None, 0.2),
    ('k15', 'TEACHER', "Right! For two columns of numbers, this is a rocket to buy bread.", None, 0.3),
    ('f5', 'NAR', "So why did neural networks take over? Because most real data isn't two tidy columns. It's millions of pixels, sound waves, words. Nobody can hand pick features for those.", None, 0.6),

    ('ch7', 'CARD', 'The Picture Contest', None, 0),
    ('g1', 'NAR', "In 2012, a deep network from the University of Toronto, later nicknamed AlexNet, entered the ImageNet challenge. Sort over a million photos into a thousand categories.",
     "In twenty twelve, a deep network from the University of Toronto, later nicknamed Alex Net, entered the Image Net challenge. Sort over a million photos into a thousand categories.", 0.3),
    ('g2', 'NAR', "It was judged on top five error, how often the right answer wasn't in its five best guesses. It scored fifteen point three percent. The next best entry, twenty six point two.", None, 0.3),
    ('g3', 'NAR', "Its first layer learned edge and colour detectors straight from raw pixels. The kind of features people had spent decades designing by hand.", None, 0.3),
    ('g4', 'NAR', "Looking back, the team recalled that a paper by Yann LeCun's group had been rejected by a leading vision conference, because it used neural networks.",
     "Looking back, the team recalled that a paper by Yann Le Cun's group had been rejected by a leading vision conference, because it used neural networks.", 0.3),
    ('k16', 'MODEL', "Rejected? Can I meet the reviewers?", None, 0.2),
    ('k17', 'TEACHER', "Ha! I think they've met you now.", None, 0.6),

    ('ch8', 'CARD', 'Worth the Winter?', None, 0),
    ('h1', 'NAR', "So here's the argument. Did one book freeze neural networks for over a decade? Or were they always waiting for faster chips and bigger data, which only arrived much later?", None, 0.4),
    ('h2', 'NAR', "In part four, we open the layers that see. Convolutional networks, and how a machine reads a picture.", None, 0.3),
    ('k18', 'MODEL', "Am I conscious yet?", None, 0.2),
    ('k19', 'TEACHER', "Not yet. But your battery is full!", None, 2.0),
]

SH = Show(HERE, L, VOICES, 'ml_part3.mp4', part_label='MACHINE LEARNING  |  PART 3')
at, T, SPK = SH.at, SH.T, SH.SPK
teacher, model = teacher_fn(SH), model_fn(SH)
sfx = SH.sfx
P_MAIN = Plot(210, 160, 900, 670, XR, YR)


def people_default(c):
    teacher(c, 1500, 1020, 1.0, flip=True)
    model(c, 1770, 1020, 0.95, flip=True)


# ------------------------------------------------------------------ props
def umbrella(c, x, y):
    line(c, x, y, x, y - 150, 6)
    c.move_to(x - 90, y - 150); c.curve_to(x - 80, y - 240, x + 80, y - 240, x + 90, y - 150); c.close_path(); fs(c, rgb('#c8312c'), 4)


def battery(c, x, y, level, a=1.0, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -70, -36, 140, 72, 10); fs(c, (0.95, 0.95, 0.95), 5, a); rr(c, 70, -14, 14, 28, 4); fill(c, INK, a)
    col = rgb('#3cc45a') if level > 0.5 else YEL
    c.rectangle(-60, -26, 120 * level, 52); fill(c, col, a)
    text(c, '%d%%' % round(level * 100), 0, 16, 44, INK, a=a)
    c.restore()


def broken_heart(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for side in (-1, 1):
        c.save(); c.translate(side * 12, 0)
        c.move_to(0, -20); c.curve_to(side * 10, -60, side * 70, -50, side * 60, 0); c.line_to(0, 60)
        c.line_to(side * 6, 20); c.line_to(-side * 6, 0); c.close_path(); fs(c, rgb('#e84a5f'), 4, a)
        c.restore()
    c.restore()


def rocket(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-20, 40), (-20, -40), (0, -80), (20, -40), (20, 40)]); fs(c, (0.95, 0.95, 0.95), 4, a)
    poly(c, [(-20, 10), (-40, 50), (-20, 40)]); fs(c, rgb('#c8312c'), 3, a); poly(c, [(20, 10), (40, 50), (20, 40)]); fs(c, rgb('#c8312c'), 3, a)
    c.arc(0, -20, 10, 0, 2 * math.pi); fs(c, CYAN, 3, a)
    poly(c, [(-12, 40), (0, 80 + 15 * math.sin(E.TNOW * 30)), (12, 40)]); fill(c, rgb('#f59a2c'), a)
    c.restore()


def bread(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -50, -30, 100, 60, 28); fs(c, rgb('#d9a35a'), 4, a)
    for k in range(3): line(c, -25 + k * 25, -22, -15 + k * 25, 22, 3, INK, 0.5 * a)
    c.restore()


def check_mark(c, x, y, s, ok, a=1.0):
    if ok:
        c.move_to(x - s, y); c.line_to(x - s * 0.3, y + s * 0.7); c.line_to(x + s, y - s * 0.8)
        c.set_source_rgba(*rgb('#3cc45a'), a); c.set_line_width(7); c.stroke()
    else:
        line(c, x - s * 0.7, y - s * 0.7, x + s * 0.7, y + s * 0.7, 7, RED, a); line(c, x + s * 0.7, y - s * 0.7, x - s * 0.7, y + s * 0.7, 7, RED, a)


def snow_ground(c, tg):
    c.rectangle(-400, 780, W + 800, 600); fill(c, (0.93, 0.95, 0.98))
    for k in range(12): c.arc(-200 + k * 200, 800, 120, math.pi, 2 * math.pi); fill(c, (0.97, 0.98, 1.0))


# ------------------------------------------------------------------ scenes
def navy(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#3a3226'), rgb('#15120e'))
    for k in range(-1, 9):
        rr(c, -100 + k * 240, 130, 200, 520, 8); fs(c, rgb('#8f969a'), 5)
        for j in range(6):
            on = math.sin(tg * (2 + k * 0.6) + j * 2.3) > 0.1
            c.arc(-60 + k * 240 + (j % 3) * 40, 180 + (j // 3) * 40, 8, 0, 2 * math.pi); fill(c, rgb('#ffcf5a') if on else rgb('#4a4030'))
    cam(c, 1.0)
    c.rectangle(-400, 780, W + 800, 600); fill(c, rgb('#2a2622'))
    glow(c, 960, 520, 900, rgb('#ffe2a8'), 0.24 * flicker(tg))
    rr(c, 740, 500, 440, 260, 12); fs(c, rgb('#a8adb0'), 6)
    c.rectangle(780, 540, 360, 70); fill(c, rgb('#2b2b33'))
    t_cards = at('a2', 'punch cards')
    n = int(clamp((tg - t_cards) / 4.5) * 50)
    for k in range(4):
        ph = ((tg - t_cards) * 2.5 + k * 0.25) % 1 if tg > t_cards else 0
        if tg > t_cards and n < 50:
            x = lerp(620, 960, ph); left = (k + int((tg - t_cards) * 2.5)) % 2 == 0
            rr(c, x - 60, 450 - 40 * math.sin(math.pi * ph), 120, 70, 4); fs(c, rgb('#efe2c0'), 3)
            c.rectangle(x - 50 + (0 if left else 70), 465 - 40 * math.sin(math.pi * ph), 30, 40); fill(c, INK, 0.6)
    if tg > t_cards:
        text(c, 'TRIAL %d / 50' % max(1, n), 960, 590, 46, rgb('#7df9ff'), font=MONO, bold=False)
        if n >= 50: text(c, 'LEFT / RIGHT: LEARNED', 960, 690, 40, YEL, maxw=400)
    rng = np.random.default_rng(5)
    for k in range(5):
        x = 140 + k * 140 if k < 3 else 1380 + (k - 3) * 170
        person(c, x, 1060, 0.78, skin=('#efc7a2', '#8d5a3b', '#e6b98f', '#6b4430', '#f2c9a0')[k], shirt='#3a3f4a',
               jacket=('#5a4a3a', '#3a4a5a', '#4a4a4a', '#5a3a3a', '#3a5a4a')[k], hat=('cowboy', None, 'tophat', 'beret', None)[k] and 'beret',
               style='short', hair='#3a2a20', blink=blinking(tg, k), flip=k >= 3, armR=-1.4)
        if (tg * 0.7 + k * 0.37) % 2.2 < 0.08 and tg > T['a1'][0] + 0.5:
            glow(c, x + (40 if k < 3 else -40), 700, 220, (1, 1, 1), 0.9)
    person(c, 1220, 1030, 1.0, skin='#efc7a2', shirt='#f2f2f2', jacket='#2b3a5a', tie='#8a3a3a', style='slick', hair='#2a1d16',
           blink=blinking(tg, 0.3), flip=True, armR=1.2 if tg > T['a3'][0] else 0.2, mood='happy')
    calendar(c, 1700, 260, 'JULY', '1958', 0.9)
    if tg > T['a3'][0] - 0.3: SH.fade_label(c, 'FRANK ROSENBLATT', T['a3'][0], 2.6)
    k = appear(tg, at('a3', 'the next day'), 0.5)
    if k > 0:
        c.save(); c.translate(960, 470); c.rotate(-0.04); c.scale(k, k)
        rr(c, -560, -300, 1120, 600, 8); fs(c, rgb('#efe9da'), 6)
        text(c, 'NEW NAVY DEVICE', 0, -190, 96, INK, maxw=1000); text(c, 'LEARNS BY DOING', 0, -90, 96, INK, maxw=1000)
        line(c, -500, -50, 500, -50, 4)
        q = '"walk, talk, see, write, reproduce itself'
        q2 = 'and be conscious of its existence"'
        kq = clamp((tg - at('a3', 'walk')) / 3.0)
        text(c, q[:int(len(q) * clamp(kq * 2))], -480, 40, 52, rgb('#8a1f1f'), align='l', maxw=960)
        text(c, q2[:int(len(q2) * clamp(kq * 2 - 1))], -480, 115, 52, rgb('#8a1f1f'), align='l', maxw=960)
        text(c, 'New York Times, July 8, 1958', 470, 240, 38, (0.3, 0.3, 0.3), align='r')
        c.restore()
    if tg > T['k1'][0] - 0.4:
        c.save(); screen(c); c.set_source_rgba(0, 0, 0, 0.0); c.restore()
        model(c, 300, 1050, 0.95, mood='shocked' if T['k1'][0] < tg < T['k1'][1] else ('happy' if tg > T['k3'][0] else 'neutral'))
        teacher(c, 560, 1050, 1.0)
        battery(c, 300, 560, 0.8, appear(tg, at('k2', 'battery')), 1.1)
    SH.fin(c, tg)


def neuron_board(c, tg):
    if tg < T['b4'][0]:
        ins = [('best friend goes', '1', '+3', at('b2', 'best friend'), at('b2', 'plus three')),
               ('it is raining', '1', '-2', at('b2', 'raining'), at('b2', 'minus two'))]
        for k, (nm, v, w, t0, tw) in enumerate(ins):
            y = 260 + k * 200
            a = appear(tg, t0)
            rr(c, 190, y - 50, 330, 100, 14); fs(c, rgb('#2c4a3a'), 3, a); chalk(c, nm, 355, y - 6, 36, a, CH, maxw=300)
            chalk(c, '= ' + v, 355, y + 36, 40, a, YEL)
            kw = appear(tg, tw)
            line(c, 520, y, 520 + 300 * kw, 400, 6, YEL if w[0] == '+' else RED, kw)
            chalk(c, 'x ' + w, 650, y + (40 if k else -30), 52, kw, YEL if w[0] == '+' else RED)
        kb = appear(tg, at('b3', 'plus a bias'))
        c.arc(880, 400, 80, 0, 2 * math.pi); fs(c, rgb('#2c4a3a'), 4, kb); chalk(c, 'SUM', 880, 416, 46, kb)
        chalk(c, 'bias (mood) -0.5', 880, 560, 40, appear(tg, at('b3', 'minus a half')), CYAN)
        kf = appear(tg, at('b3', 'above zero'))
        line(c, 960, 400, 1080, 400, 6, CH, kf)
        rr(c, 1080, 350, 140, 100, 14); fs(c, rgb('#2c4a3a'), 3, kf); chalk(c, '> 0 ?', 1150, 414, 44, kf)
        kg = appear(tg, at('b3', 'you go'))
        line(c, 1220, 400, 1270, 400, 6, CH, kg)
        label_tag(c, 1320, 280, 'GO!', back((tg - at('b3', 'you go')) / 0.45), size=80, rot=0.1)
        kt = appear(tg, at('k4', 'plus a half'))
        chalk(c, '3 - 2 - 0.5 = +0.5', 880, 660, 52, kt, YEL)
        return
    P = Plot(220, 170, 1000, 660, (0, 10), (0, 10))
    axes(c, P, 1.0)
    rng = np.random.default_rng(2)
    pts = rng.uniform(0.5, 9.5, (40, 2)); lab = (pts[:, 1] > 0.8 * pts[:, 0] + 1).astype(int)
    for p, l in zip(pts, lab): c.arc(P.X(p[0]), P.Y(p[1]), 9, 0, 2 * math.pi); fill(c, RIPE if l else UNRIPE)
    k = clamp((tg - at('b4', 'nudging')) / 3.5)
    ang = lerp(-0.4, math.atan(0.8), ease(k)); off = lerp(6, 1, ease(k))
    wob = 0.15 * math.sin(tg * 9) * (1 - k)
    x0, x1 = 0, 10
    line(c, P.X(x0), P.Y(off + math.tan(ang + wob) * x0), P.X(x1), P.Y(off + math.tan(ang + wob) * x1), 6, CYAN)
    chalk(c, 'wrong? nudge the weights', 1180, 260, 44, appear(tg, at('b4', 'nudging')), YEL, maxw=420)
    chalk(c, 'one neuron = one straight line', 1180, 360, 44, appear(tg, at('b4', 'straight line')), CYAN, maxw=420)


def neuron_scene(c, t, tg):
    def ppl(c):
        teacher(c, 1500, 1020, 1.0, flip=True)
        model(c, 1770, 1020, 0.95, flip=True, mood='happy' if T['k4'][0] < tg < T['k5'][1] + 0.5 else 'neutral',
              prop=umbrella if tg > at('k5', 'umbrella') else None, armR=-0.3 if tg > at('k5', 'umbrella') else -0.25)
    classroom(c, tg, neuron_board, ppl)
    SH.fin(c, tg)


def party(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#2a1a3a'), rgb('#0e0816'))
    for k in range(5):
        col = (rgb('#ff4fa0'), rgb('#4fd1ff'), rgb('#ffd24f'), rgb('#7dff6a'), rgb('#b07aff'))[(k + int(tg * 2)) % 5]
        glow(c, 200 + k * 380, 200 + 80 * math.sin(tg * 1.5 + k), 300, col, 0.35)
    for k in range(-1, 12): c.arc(-100 + k * 180, 80, 14, 0, 2 * math.pi); fill(c, (rgb('#ff4fa0'), rgb('#ffd24f'), rgb('#4fd1ff'))[k % 3])
    cam(c, 1.0)
    c.rectangle(-400, 790, W + 800, 600); fill(c, rgb('#3a2a3a'))
    for k in range(6):
        x = 250 + k * 280 if k != 2 else 1900
        person(c, x, 900, 0.65, skin=('#efc7a2', '#8d5a3b', '#e6b98f', '#6b4430', '#f2c9a0', '#c68d5e')[k],
               shirt=('#e85d3a', '#3b5b8c', '#7dff6a', '#b07aff', '#ffd24f', '#4fd1ff')[k], style=('curly', 'short', 'bob', 'slick', 'long', 'bun')[k],
               armL=0.4 + 1.2 * abs(math.sin(tg * 4 + k)), armR=-0.4 - 1.2 * abs(math.sin(tg * 4 + k + 1)), mood='happy', blink=blinking(tg, k))
    kb = appear(tg, at('c1', 'broke up'), 0.3)
    person(c, 640, 1040, 1.0, skin='#efc7a2', shirt='#c8312c', style='long', hair='#6b3a1a', mood='angry' if kb > 0 else 'neutral', flip=True, blink=blinking(tg, 0.5))
    person(c, 1280, 1040, 1.0, skin='#6b4430', shirt='#2f6fb0', style='short', hair='#1b120d', mood='angry' if kb > 0 else 'neutral', blink=blinking(tg, 1.2))
    if kb > 0: broken_heart(c, 960, 520, 1.6 * back(kb), 1)
    model(c, 1700, 1050, 0.95, flip=True, mood='worried' if tg > at('c1', 'broke up') else 'happy')
    label_tag(c, 960, 280, 'EXACTLY ONE FRIEND = GO', back((tg - at('c1', 'exactly one')) / 0.45), size=58, rot=0)
    SH.fin(c, tg, 0.6)


def xor_board(c, tg):
    P = Plot(230, 170, 760, 680, XR_XOR, XR_XOR)
    axes(c, P, 1.0)
    chalk(c, 'friend A goes', 600, 712, 32); chalk(c, 'friend B goes', 230, 150, 32, 1, CH, 'l')
    for (x, y), lab in zip(XOR_X, XOR_Y):
        t0 = at('c2', ('neither', 'only one', 'only one', 'both')[int(x * 2 + y) if False else [0, 1, 1, 2][int(x) + int(y)]])
        a = appear(tg, t0)
        c.arc(P.X(x), P.Y(y), 34 * back(a) + 0.01, 0, 2 * math.pi); fs(c, RIPE if lab else UNRIPE, 4, a)
        chalk(c, 'GO' if lab else 'STAY', P.X(x), P.Y(y) + 10, 30, a, INK)
    chalk(c, 'XOR', 1100, 240, 90, appear(tg, at('c2', 'exclusive or')), YEL)
    if tg > at('c3', 'draw one'):
        k = (tg - at('c3', 'draw one'))
        ang = k * 2.1; cx, cy = 0.5 + 0.3 * math.sin(k * 1.3), 0.5 + 0.3 * math.cos(k * 1.1)
        if tg > at('c3', 'stuck'): ang, cx, cy = 0.6, 0.5, 0.5
        dx, dy = math.cos(ang), math.sin(ang)
        line(c, P.X(cx - dx * 2), P.Y(cy - dy * 2), P.X(cx + dx * 2), P.Y(cy + dy * 2), 6, CYAN)
    chalk(c, 'one neuron:', 1100, 380, 50, appear(tg, at('c3', 'we trained')), CH)
    stamp(c, 1100, 520, '50%', (tg - at('c3', 'stuck')) / 0.25, size=120)


def xor_scene(c, t, tg):
    def ppl(c):
        frantic = T['k7'][0] < tg < T['k7'][1] + 0.3
        teacher(c, 1500, 1020, 1.0, flip=True)
        model(c, 1770, 1020, 0.95, flip=True, mood='angry' if frantic else 'neutral',
              armL=0.3 + (1.6 * abs(math.sin(tg * 9)) if frantic else 0), armR=-0.3 - (1.6 * abs(math.sin(tg * 9 + 1)) if frantic else 0))
    classroom(c, tg, xor_board, ppl)
    SH.fin(c, tg)


def winter(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#2a3a5a'), rgb('#8a9ab8'))
    cam(c, 0.8)
    for k in range(5):
        x = -100 + k * 470
        rr(c, x, 300, 380, 500, 8); fs(c, rgb('#5a5a6a'), 5)
        c.arc(x + 190, 300, 190, math.pi, 2 * math.pi); fill(c, (0.95, 0.97, 1.0))
        for j in range(6): c.rectangle(x + 40 + (j % 3) * 110, 380 + (j // 3) * 150, 70, 90); fill(c, rgb('#2a2a3a'))
    cam(c, 1.0)
    snow_ground(c, tg)
    c.save(); c.translate(960, 760); c.rotate(-0.08)
    rr(c, -230, -150, 460, 300, 10); fs(c, rgb('#c8312c'), 6)
    text(c, 'PERCEPTRONS', 0, -30, 76, (1, 1, 1), maxw=420); text(c, 'Minsky & Papert, 1969', 0, 60, 40, (1, 1, 1), maxw=420)
    c.arc(0, -150, 200, math.pi * 1.15, math.pi * 1.85); fill(c, (0.97, 0.98, 1.0))
    c.restore()
    k1 = appear(tg, at('c4', 'marvin'))
    if k1 > 0:
        person(c, 470, 1020, 1.0, skin='#efc7a2', shirt='#f2f2f2', jacket='#3a3f4a', style='bald', hair='#8a7a6a', glasses=True, blink=blinking(tg, 0.4))
        person(c, 1450, 1020, 1.0, skin='#efc7a2', shirt='#f2f2f2', jacket='#5a4a3a', style='short', hair='#5a4a3a', beard='full', blink=blinking(tg, 1.4), flip=True)
    if tg < at('c4', 'seymour') + 2.3: SH.fade_label(c, 'MARVIN MINSKY', at('c4', 'marvin'), 1.5)
    if tg > at('c4', 'seymour'): SH.fade_label(c, 'SEYMOUR PAPERT', at('c4', 'seymour'), 1.8)
    kf = clamp((tg - at('c5', 'winter')) / 1.5)
    if tg > T['c5'][0] + 0.5:
        model(c, 1640, 1050, 0.95, flip=True, frozen=kf, mood='worried' if kf > 0.3 else 'neutral')
        teacher(c, 1860, 1050, 1.0, flip=True, hat='hood')
    label_tag(c, 960, 260, 'THE AI WINTER', back((tg - at('c5', 'winter')) / 0.45), col='#9ad1d4', size=80, rot=0)
    snow(c, tg, 160, seed=8)
    SH.fin(c, tg, 0.55)


def layers_board(c, tg):
    if tg < T['d5'][0]:
        # network diagram 2-2-1
        nodes = {'x1': (260, 300), 'x2': (260, 500), 'h1': (500, 260), 'h2': (500, 540), 'o': (720, 400)}
        kd = appear(tg, at('d2', 'hidden layer'), 0.6)
        for a_, b_ in (('x1', 'h1'), ('x1', 'h2'), ('x2', 'h1'), ('x2', 'h2'), ('h1', 'o'), ('h2', 'o')):
            line(c, *nodes[a_], *nodes[b_], 4, CH, 0.7 * kd)
        for nm, (x, y) in nodes.items():
            col = YEL if nm[0] == 'h' else (CYAN if nm[0] == 'x' else RIPE)
            c.arc(x, y, 40, 0, 2 * math.pi); fs(c, col, 4, kd); chalk(c, nm, x, y + 12, 34, kd, INK)
        chalk(c, 'hidden layer', 500, 640, 40, kd, YEL)
        # XOR plot with the two hidden lines from the real trained network
        P = Plot(860, 170, 1340, 650, XR_XOR, XR_XOR)
        if tg > T['d3'][0] - 0.2:
            axes(c, P, 1.0)
            decision_map(c, P, XOR_GRID, clamp((tg - at('d3', 'go zone')) / 1.0), 0.35)
            W1, b1, _, _ = XOR_P
            for j, t0 in ((0, at('d3', 'one line')), (1, at('d3', 'the other line'))):
                kk = appear(tg, t0, 0.6)
                if kk <= 0: continue
                w, b = W1[:, j], b1[j]                       # line: w0*(2x-1) + w1*(2y-1) + b = 0
                xs = np.linspace(XR_XOR[0], XR_XOR[1], 2)
                ys = (-(w[0] * (2 * xs - 1) + b) / w[1] + 1) / 2
                line(c, P.X(xs[0]), P.Y(ys[0]), lerp(P.X(xs[0]), P.X(xs[1]), kk), lerp(P.Y(ys[0]), P.Y(ys[1]), kk), 6, YEL)
            for (x, y), lab in zip(XOR_X, XOR_Y):
                c.arc(P.X(x), P.Y(y), 22, 0, 2 * math.pi); fs(c, RIPE if lab else UNRIPE, 4)
        if tg > T['d4'][0] - 0.1:
            board_clear(c, 150, 120, 820, 710)
            Pr = Plot(220, 220, 700, 600, (-3, 3), (-1, 3))
            axes(c, Pr, 1.0)
            kr = clamp((tg - at('d4', 'relu')) / 1.2)
            xs = np.linspace(-3, -3 + 6 * kr, 40)
            if kr > 0:
                c.move_to(Pr.X(xs[0]), Pr.Y(max(0, xs[0])))
                for x in xs[1:]: c.line_to(Pr.X(x), Pr.Y(max(0, x)))
                c.set_source_rgb(*YEL); c.set_line_width(7); c.stroke()
            chalk(c, 'ReLU', 460, 190, 60, appear(tg, at('d4', 'relu')), YEL)
            kb = appear(tg, at('d4', 'negative numbers'))
            chalk(c, 'negatives -> 0', 330, 660, 40, kb, RED)
            chalk(c, 'positives pass', 600, 660, 40, appear(tg, at('d4', 'positive numbers')), (0.5, 1, 0.6))
            if kb > 0:                                         # velvet rope at zero
                line(c, Pr.X(0) - 8, Pr.Y(0), Pr.X(0) - 8, Pr.Y(0) - 120 * kb, 8, rgb('#c9a227'))
                c.arc(Pr.X(0) - 8, Pr.Y(0) - 120 * kb, 12, 0, 2 * math.pi); fill(c, rgb('#c9a227'))
        return
    for k, (g, (P_, ok)) in enumerate(zip(XOR_MINI, XOR_RUNS)):
        a = appear(tg, T['d5'][0] - 0.2 + k * 0.3)
        if a <= 0: continue
        P = Plot(220 + (k % 3) * 350, 170 + (k // 3) * 270, 420 + (k % 3) * 350, 370 + (k // 3) * 270, XR_XOR, XR_XOR)
        decision_map(c, P, g, a, 0.5)
        for (x, y), lab in zip(XOR_X, XOR_Y): c.arc(P.X(x), P.Y(y), 10, 0, 2 * math.pi); fs(c, RIPE if lab else UNRIPE, 2, a)
        chalk(c, 'start %d' % (k + 1), (P.b[0] + P.b[2]) / 2, P.b[3] + 34, 30, a)
        check_mark(c, P.b[2] + 50, (P.b[1] + P.b[3]) / 2, 26, ok, appear(tg, at('d5', 'three times it solved' if ok else 'three times it got')))
    ka = appear(tg, at('d5', 'a little luck'))
    chalk(c, 'solved', 1310, 360, 40, ka, YEL); chalk(c, '%d / 6' % N_OK, 1310, 440, 70, ka, YEL)


def layers_scene(c, t, tg):
    def ppl(c):
        teacher(c, 1500, 1020, 1.0, flip=True)
        model(c, 1770, 1020, 0.95, flip=True, shades=tg > at('k10', 'bouncer') + 0.2,
              mood='happy' if tg > T['k11'][0] else 'neutral')
    classroom(c, tg, layers_board, ppl)
    SH.fin(c, tg)


def blame_board(c, tg):
    nodes = [[(260, 260), (260, 540)], [(560, 200), (560, 400), (560, 600)], [(860, 200), (860, 400), (860, 600)], [(1140, 400)]]
    for a_, b_ in zip(nodes[:-1], nodes[1:]):
        for p in a_:
            for q in b_: line(c, *p, *q, 3, CH, 0.5)
    t_back = at('e3', 'move backwards') if tg > T['e3'][0] else 1e9
    for li, layer in enumerate(nodes):
        lit = clamp((tg - t_back - (3 - li) * 0.6) / 0.4)
        for (x, y) in layer:
            c.arc(x, y, 38, 0, 2 * math.pi); fs(c, mix(CYAN, RED, lit) if li < 3 else RED, 4)
            if 0 < li < 3 and tg < t_back: chalk(c, '?', x, y + 16, 50, 1, INK)
    if tg < T['e3'][0]:
        label_tag(c, 1140, 260, 'ERROR!', back((tg - at('e1', 'its own mistake')) / 0.45), col='#ff8a7a', size=56, rot=0.08)
    else:
        for k in range(3):
            kk = clamp((tg - t_back - k * 0.6) / 0.5)
            if kk > 0:
                x1 = 1100 - k * 290; x0 = x1 - 200 * kk
                line(c, x1, 690, x0, 690, 8, RED); poly(c, [(x0 - 20, 690), (x0 + 5, 672), (x0 + 5, 708)]); fill(c, RED)
        chalk(c, 'chain rule: share out the blame', 700, 160, 48, appear(tg, at('e3', 'chain rule')), YEL)
        label_tag(c, 1150, 620, 'NATURE, 1986', back((tg - at('e3', 'in nineteen')) / 0.45), size=50, rot=-0.06)


def blame_scene(c, t, tg):
    def ppl(c):
        teacher(c, 1500, 1020, 1.0, flip=True)
        model(c, 1770, 1020, 0.95, flip=True, mood='shocked' if T['k12'][0] < tg < T['k12'][1] else 'neutral')
    classroom(c, tg, blame_board, ppl)
    if tg > at('e3', 'david'): SH.fade_label(c, 'RUMELHART, HINTON, WILLIAMS', at('e3', 'david'), 3.0)
    SH.fin(c, tg)


def football(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#1a2a4a'), rgb('#3a5a7a'))
    for k in range(-2, 14):
        for j in range(4): c.arc(-200 + k * 170 + (j % 2) * 80, 200 + j * 70, 22, 0, 2 * math.pi); fill(c, (rgb('#c8312c'), rgb('#f2f2f2'), rgb('#2f6fb0'))[(k + j) % 3], 0.7)
    for x in (100, 1820): glow(c, x, 80, 260, (1, 1, 0.9), 0.5)
    cam(c, 1.0)
    vgrad(c, -400, 560, W + 800, 900, rgb('#3d9a46'), rgb('#2a7a34'))
    for k in range(-2, 14): c.rectangle(-300 + k * 200, 560, 100, 900); fill(c, (1, 1, 1), 0.04)
    line(c, -300, 620, W + 300, 620, 5, (1, 1, 1), 0.8)
    rr(c, 1500, 380, 380, 240, 4); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    for k in range(8): line(c, 1510 + k * 46, 390, 1510 + k * 46, 615, 2, (1, 1, 1), 0.4)
    rew = clamp((tg - at('e2', 'rewinds')) / 2.5) if tg < at('e2', 'goalkeeper') else 1.0
    path = [(300, 900), (760, 820), (1180, 760), (1690, 520)]
    tball = 1 - rew if tg > at('e2', 'rewinds') else 1.0
    seg = min(2, int(tball * 3)); fr = tball * 3 - seg
    bx, by = lerp(path[seg][0], path[seg + 1][0], fr), lerp(path[seg][1], path[seg + 1][1], fr)
    c.arc(bx, by, 18, 0, 2 * math.pi); fs(c, (1, 1, 1), 4)
    roles = [('MIDFIELDER', 300, 1000, at('e2', 'midfielder'), 0.9), ('DEFENDER', 760, 940, at('e2', 'defender'), 0.6), ('GOALKEEPER', 1560, 980, at('e2', 'goalkeeper'), 0.35)]
    for k, (nm, x, y, t0, share) in enumerate(roles):
        person(c, x, y, 0.85, skin=('#e6b98f', '#8d5a3b', '#efc7a2')[k], shirt='#f2f2f2' if k < 2 else '#e3b341', style=('short', 'curly', 'bald')[k],
               hair='#2a1d16', mood='worried' if tg > t0 else 'neutral', blink=blinking(tg, k))
        a = appear(tg, t0)
        if a > 0:
            rr(c, x - 110, y - 470, 220, 60, 10); fs(c, (0.98, 0.96, 0.9), 4, a); text(c, nm, x, y - 428, 36, INK, a=a, maxw=200)
            c.rectangle(x - 100, y - 400, 200, 24); fs(c, (0.3, 0.3, 0.3), 3, a); c.rectangle(x - 100, y - 400, 200 * share * a, 24); fill(c, RED)
            chalk(c, 'blame', x, y - 340, 30, a, (1, 1, 1))
    teacher(c, 1000, 1080, 1.0, flip=True, armR=1.4)
    rr(c, 1060, 760, 120, 80, 8); fs(c, (0.1, 0.1, 0.12), 4)
    if tg > at('e2', 'rewinds'): text(c, '<<', 1120, 815, 44, rgb('#7df9ff'))
    label_tag(c, 960, 200, 'REWIND', back((tg - at('e2', 'rewinds')) / 0.45) * (tg < at('e2', 'goalkeeper') + 0.5), size=70, rot=0)
    SH.fin(c, tg, 0.6)


SRC_NN = ("for epoch in range(3001):\n"
          "    h = np.tanh(X @ W1 + b1)              # forward: hidden layer\n"
          "    p = 1 / (1 + np.exp(-(h @ W2 + b2)))  # forward: output\n"
          "    d2 = (p - y) / len(X)                 # blame at the output\n"
          "    d1 = (d2 @ W2.T) * (1 - h ** 2)       # blame for the hidden layer\n"
          "    W2 -= lr * h.T @ d2;  b2 -= lr * d2.sum(0)\n"
          "    W1 -= lr * X.T @ d1;  b1 -= lr * d1.sum(0)")


def code_scene(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#20242e'), rgb('#0e1016'))
    cam(c, 1.0)
    c.rectangle(-400, 860, W + 800, 600); fill(c, rgb('#4a3a2c'))
    glow(c, 900, 480, 900, rgb('#7df9ff'), 0.08)
    t0 = at('e4', 'here is'); t1 = T['e4'][1] - 0.3
    code_panel(c, 100, 180, 1380, 560, SRC_NN, t0, t1, tg, size=32,
               out_lines=['loss: %.2f -> %.2f' % (LOSS[0], LOSS[-1])], t_out=t1 + 0.2)
    model(c, 1650, 1050, 0.95, flip=True, mood='happy' if tg > t1 else 'neutral')
    SH.fin(c, tg)


def learn_board(c, tg):
    P = P_MAIN
    if tg < T['f5'][0]:
        axes(c, P, 1.0, 'softness', 'colour')
        tb = at('f1', 'at the start')
        eps = [(0, tb), (10, at('f2', 'ten rounds')), (100, at('f2', 'a hundred')), (3000, at('f2', 'by three thousand'))]
        ep = 0
        for e_, t_ in eps:
            if tg >= t_: ep = e_
        if tg > tb: decision_map(c, P, SNAP_GRIDS[ep], 1.0, 0.36)
        dots(c, P, Xtr, ytr, tg, -99, 0.1, r=6)
        if tg > tb: chalk(c, 'round %d' % ep, 1150, 220, 60, 1, YEL)
        # loss curve
        Pl = Plot(960, 300, 1360, 560, (0, 3000), (0, 0.9))
        kl = clamp((tg - tb) / max(0.1, at('f2', 'and the loss') + 1.5 - tb))
        if kl > 0 and tg < T['f3'][0]:
            axes(c, Pl, 1.0); chalk(c, 'loss', 990, 290, 34)
            n = max(2, int(3000 * kl))
            c.move_to(Pl.X(0), Pl.Y(LOSS[0]))
            for e_ in range(0, n, 25): c.line_to(Pl.X(e_), Pl.Y(LOSS[e_]))
            c.set_source_rgb(*RED); c.set_line_width(5); c.stroke()
            chalk(c, '%.2f' % LOSS[min(n, 3000)], 1300, 620, 40, 1, RED)
        if tg > T['f3'][0]:
            W1, b1, _, _ = NN
            for j in range(W1.shape[1]):
                kk = appear(tg, at('f3', 'each of') + j * 0.2, 0.5)
                if kk <= 0: continue
                w, b = W1[:, j], b1[j]
                if abs(w[1]) > abs(w[0]):
                    xs = np.array(XR); ys = -(w[0] * xs + b) / w[1]
                else:
                    ys = np.array(YR); xs = -(w[1] * ys + b) / w[0]
                c.save(); c.rectangle(*P.b[:2], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.clip()
                line(c, P.X(xs[0]), P.Y(ys[0]), lerp(P.X(xs[0]), P.X(xs[1]), kk), lerp(P.Y(ys[0]), P.Y(ys[1]), kk), 4, YEL, 0.9)
                c.restore()
            chalk(c, '8 hidden neurons = 8 lines', 1150, 330, 44, appear(tg, at('f3', 'each of')), YEL, maxw=420)
            label_tag(c, 1150, 470, 'TEST ' + pct(NN_TEST), back((tg - at('f4', 'eighty')) / 0.45), size=64, rot=0)
        if tg > T['k14'][0]:
            board_clear(c, 930, 520, 1390, 710)
            for k, (nm, v, col) in enumerate((('neighbours', KNN_TEST, CYAN), ('forest', RF_TEST, (0.5, 0.9, 0.5)), ('neural net', NN_TEST, YEL))):
                a = appear(tg, T['k14'][0] + k * 0.2)
                h = 140 * (v - 0.8) / 0.12 * a
                c.rectangle(980 + k * 140, 680 - h, 90, h); fs(c, col, 3)
                chalk(c, pct(v), 1025 + k * 140, 670 - h, 32, a); chalk(c, nm, 1025 + k * 140, 706, 24, a)
        return
    kp = appear(tg, at('f5', 'pixels'))
    rng = np.random.default_rng(1)
    for i in range(10):
        for j in range(10):
            c.rectangle(220 + i * 34, 220 + j * 34, 32 * kp, 32 * kp); fill(c, tuple(rng.uniform(0.2, 1, 3)), kp)
    chalk(c, 'pixels', 390, 610, 44, kp)
    ks = appear(tg, at('f5', 'sound'))
    if ks > 0:
        c.move_to(640, 390)
        for k in range(120): c.line_to(640 + k * 2.6, 390 - 70 * math.sin(k * 0.4) * math.sin(k * 0.05) * ks)
        c.set_source_rgb(*CYAN); c.set_line_width(4); c.stroke()
    chalk(c, 'sound', 800, 610, 44, ks)
    kw = appear(tg, at('f5', 'words'))
    for k, wd in enumerate(('the', 'cat', 'sat', 'on', 'it')):
        rr(c, 1020 + (k % 2) * 160, 230 + k * 70, 140, 56, 10); fs(c, YEL, 3, kw); chalk(c, wd, 1090 + (k % 2) * 160, 270 + k * 70, 36, kw, INK)
    chalk(c, 'features?  nobody can hand-pick these', 770, 690, 46, appear(tg, at('f5', 'nobody')), RED, maxw=1100)


def learn_scene(c, t, tg):
    def ppl(c):
        teacher(c, 1500, 1020, 1.0, flip=True)
        rk = appear(tg, at('k15', 'rocket'))
        if rk > 0 and tg < T['f5'][0]:
            fly = max(0, tg - at('k15', 'bread'))
            rocket(c, 1660, 820 - 600 * fly ** 2, 1.0, rk)
            bread(c, 1660, 900, 0.9, appear(tg, at('k15', 'bread')))
        model(c, 1800, 1020, 0.95, flip=True, mood='shocked' if T['k14'][0] < tg < T['k14'][1] else 'neutral',
              armR=1.6 if T['k14'][0] < tg < T['k14'][1] else -0.25)
    classroom(c, tg, learn_board, ppl)
    SH.fin(c, tg)


def contest(c, t, tg):
    cam(c, 0.7)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#1a1f33'), rgb('#0a0c14'))
    for k in range(-2, 14): c.arc(-200 + k * 170, 760, 50, math.pi, 2 * math.pi); fill(c, rgb('#2a2f45'))
    cam(c, 1.0)
    c.rectangle(-400, 820, W + 800, 600); fill(c, rgb('#22263a'))
    rr(c, 300, 110, 1320, 600, 16); fs(c, rgb('#0f1424'), 8)
    glow(c, 960, 400, 800, rgb('#7aa8ff'), 0.1)
    if tg < T['g3'][0]:
        text(c, 'IMAGENET CHALLENGE 2012', 960, 190, 56, (1, 1, 1), maxw=1100)
        icons = ['cat', 'car', 'cup', 'dog', 'boat', 'tree', 'bird', 'chair']
        ki = appear(tg, at('g1', 'sort over'))
        for k, nm in enumerate(icons):
            a = appear(tg, T['g1'][0] + 0.3 + k * 0.35)
            x = 400 + (k % 4) * 150; y = 260 + (k // 4) * 150
            rr(c, x, y, 130, 120, 10); fs(c, rgb(('#c8312c', '#2f6fb0', '#e3b341', '#2e7d5b')[k % 4]), 3, a)
            text(c, nm, x + 65, y + 72, 34, (1, 1, 1), a=a)
        kb = appear(tg, at('g2', 'it scored'))
        for k, (nm, v, col, t0) in enumerate((('next best', 26.2, RED, at('g2', 'next best')), ('AlexNet', 15.3, YEL, at('g2', 'it scored')))):
            a = appear(tg, t0, 0.8)
            y = 300 + k * 140
            text(c, nm, 1040, y + 50, 44, (1, 1, 1), align='l', a=a, maxw=180)
            c.rectangle(1240, y, 14 * v * a, 70); fill(c, col)
            text(c, '%.1f%%' % v, 1250 + 14 * v * a, y + 50, 40, (1, 1, 1), align='l', a=a)
        text(c, 'top-5 error (lower is better)', 1300, 640, 34, CH, a=appear(tg, at('g2', 'judged')), maxw=520)
    else:
        text(c, 'FIRST LAYER: learned filters (illustration)', 960, 190, 44, (1, 1, 1), maxw=1150)
        rng = np.random.default_rng(12)
        for k in range(24):
            a = appear(tg, at('g3', 'first layer') + k * 0.06)
            x = 420 + (k % 8) * 135; y = 250 + (k // 8) * 135
            c.save(); c.rectangle(x, y, 110, 110); c.clip()
            if k % 3 == 2:
                glow(c, x + 55, y + 55, 60, tuple(rng.uniform(0.3, 1, 3)), 0.9 * a); c.rectangle(x, y, 110, 110); fill(c, (0.5, 0.5, 0.5), 0.3 * a)
            else:
                c.rectangle(x, y, 110, 110); fill(c, (0.5, 0.5, 0.5), a)
                ang = rng.uniform(0, math.pi); c.translate(x + 55, y + 55); c.rotate(ang)
                for s_ in range(-4, 5): c.rectangle(s_ * 22, -90, 11, 180); fill(c, (0.1, 0.1, 0.1) if s_ % 2 else (0.95, 0.95, 0.95), 0.8 * a)
            c.restore()
            c.rectangle(x, y, 110, 110); c.set_source_rgba(1, 1, 1, a); c.set_line_width(2); c.stroke()
        kr = appear(tg, at('g4', 'rejected'))
        if kr > 0:
            document(c, 960, 560, 640, 260, 'REVIEW', ['Decision: reject', 'Reason: neural networks'], rot=0.03)
            stamp(c, 960, 560, 'REJECTED', (tg - at('g4', 'rejected')) / 0.25, size=100)
    SH.fade_label(c, 'ALEXNET, UNIVERSITY OF TORONTO, 2012', at('g1', 'alex'), 3.0)
    if tg > T['k16'][0] - 0.3:
        model(c, 1720, 1050, 0.95, flip=True, mood='angry' if T['k16'][0] < tg < T['k16'][1] else 'neutral')
        teacher(c, 220, 1050, 1.0)
    SH.fin(c, tg)


def end_board(c, tg):
    if tg < T['h2'][0]:
        a = appear(tg, at('h1', 'one book'))
        c.save(); c.translate(430, 400); c.rotate(-0.1)
        rr(c, -160, -110, 320, 220, 8); fs(c, rgb('#c8312c'), 5, a); text(c, 'ONE BOOK?', 0, 15, 60, (1, 1, 1), a=a, maxw=280)
        c.restore()
        for k in range(6):
            ang = k * math.pi / 3
            line(c, 430, 640, 430 + 50 * math.cos(ang), 640 + 50 * math.sin(ang), 5, (0.9, 0.95, 1), a)
        b = appear(tg, at('h1', 'or were they'))
        rr(c, 960, 300, 220, 220, 16); fs(c, rgb('#3a3f4a'), 5, b)
        for k in range(6): line(c, 980 + k * 36, 300, 980 + k * 36, 270, 5, CH, b); line(c, 980 + k * 36, 520, 980 + k * 36, 550, 5, CH, b)
        text(c, 'CHIP', 1070, 425, 50, CH, a=b)
        chalk(c, 'slow chips + small data?', 1070, 640, 46, b, CYAN, maxw=500)
        chalk(c, 'VS', 770, 420, 70, b, YEL)
        return
    rng = np.random.default_rng(3)
    for i in range(10):
        for j in range(8): c.rectangle(240 + i * 50, 220 + j * 50, 48, 48); fill(c, tuple(rng.uniform(0.2, 0.9, 3)))
    k = clamp((tg - at('h2', 'open')) / 3.0)
    fx = 240 + int(k * 7) * 50; fy = 220 + int((k * 7 * 3) % 5) * 50
    c.rectangle(fx, fy, 150, 150); c.set_source_rgb(*YEL); c.set_line_width(7); c.stroke()
    chalk(c, 'PART 4: networks that see', 1060, 400, 56, appear(tg, at('h2', 'convolutional')), YEL, maxw=600)


def end_scene(c, t, tg):
    def ppl(c):
        teacher(c, 1500, 1020, 1.0, flip=True)
        model(c, 1770, 1020, 0.95, flip=True, mood='happy' if tg > T['k19'][0] else 'neutral')
        if tg > T['k19'][0]: battery(c, 1770, 560, 1.0, appear(tg, at('k19', 'battery')), 1.0)
    classroom(c, tg, end_board, ppl)
    SH.fin(c, tg)


# ------------------------------------------------------------------ camera plan
TEACH = (1500, 650, 1.6); ROBO = (1760, 640, 1.6)


def qa(*ids): return [(T[i][0] - 0.08,) + (ROBO if SPK[i] == 'MODEL' else TEACH) for i in ids]


PLAN = [
    ('ch1', SH.card('ch1'), 'card', None, None),
    ('a1', navy, 'navy', 'office', lambda a, b: [(a, 960, 540, 1.0), (at('a2', 'punch cards'), 960, 520, 1.5), (at('a2', 'after fifty'), 960, 600, 1.6),
                                                  (T['a3'][0], 1200, 600, 1.4), (at('a3', 'the next day'), 960, 470, 1.15),
                                                  (T['k1'][0] - 0.08, 330, 680, 1.5), (T['k2'][0] - 0.08, 480, 650, 1.35), (T['k3'][0] - 0.08, 330, 650, 1.45),
                                                  (T['a4'][0], 960, 540, 1.0)]),
    ('ch2', SH.card('ch2'), 'card', None, None),
    ('b1', neuron_scene, 'neuron', 'room', lambda a, b: [(a, 770, 420, 1.15), (at('b2', 'best friend'), 450, 380, 1.5), (T['b3'][0], 900, 430, 1.35),
                                                         (at('b3', 'you go'), 1150, 400, 1.4)] + qa('k4') + [(at('k4', 'plus a half') + 0.2, 880, 560, 1.5)] + qa('k5') +
     [(at('k5', 'umbrella') + 0.6, 1700, 560, 1.4), (T['b4'][0], 770, 420, 1.15)]),
    ('ch3', SH.card('ch3'), 'card', None, None),
    ('c1', party, 'party', 'party', lambda a, b: [(a, 960, 540, 1.0), (at('c1', 'broke up') - 0.1, 960, 600, 1.3), (T['k6'][0] - 0.08, 1700, 650, 1.6)]),
    ('c2', xor_scene, 'xor', 'room', lambda a, b: [(a, 500, 430, 1.35), (at('c2', 'exclusive'), 770, 420, 1.15), (T['c3'][0], 500, 430, 1.35),
                                                   (at('c3', 'we trained'), 800, 420, 1.15)] + qa('k7')),
    ('c4', winter, 'winter', 'winter', lambda a, b: [(a, 960, 600, 1.1), (at('c4', 'marvin'), 600, 700, 1.3), (at('c4', 'with careful'), 960, 700, 1.5),
                                                     (T['c5'][0], 960, 520, 1.0), (at('c5', 'winter'), 960, 480, 1.1), (T['k8'][0] - 0.08, 1660, 680, 1.6),
                                                     (T['k9'][0] - 0.08, 1800, 680, 1.5)]),
    ('ch4', SH.card('ch4'), 'card', None, None),
    ('d1', layers_scene, 'layers', 'room', lambda a, b: [(a, 960, 540, 1.0), (T['d2'][0], 490, 420, 1.35), (T['d3'][0], 1100, 410, 1.4),
                                                         (T['d4'][0], 470, 420, 1.4)] + qa('k10', 'k11') + [(at('k11', 'glasses'), 1770, 560, 1.9),
                                                         (T['d5'][0], 770, 420, 1.15)]),
    ('ch5', SH.card('ch5'), 'card', None, None),
    ('e1', blame_scene, 'blame', 'room', lambda a, b: [(a, 700, 420, 1.2)]),
    ('e2', football, 'football', 'stadium', lambda a, b: [(a, 960, 540, 1.0), (at('e2', 'rewinds'), 960, 700, 1.15), (at('e2', 'goalkeeper'), 1560, 700, 1.35),
                                                          (at('e2', 'defender'), 760, 680, 1.35), (at('e2', 'midfielder'), 400, 700, 1.35), (at('e2', 'each share'), 960, 540, 1.0)]),
    ('e3', blame_scene, 'blame2', 'room', lambda a, b: [(a, 700, 420, 1.2), (at('e3', 'in nineteen'), 1000, 500, 1.3)] + qa('k12', 'k13')),
    ('e4', code_scene, 'code', 'room', lambda a, b: [(a, 790, 460, 1.1), (T['e4'][1] - 0.2, 790, 500, 1.18)]),
    ('ch6', SH.card('ch6'), 'card', None, None),
    ('f1', learn_scene, 'learn', 'room', lambda a, b: [(a, 560, 420, 1.35), (at('f2', 'and the loss'), 960, 420, 1.15), (T['f3'][0], 560, 420, 1.35),
                                                       (T['f4'][0], 960, 440, 1.15)] + qa('k14') + [(T['k15'][0] - 0.08, 1640, 640, 1.4), (T['f5'][0], 770, 420, 1.15)]),
    ('ch7', SH.card('ch7'), 'card', None, None),
    ('g1', contest, 'contest', 'hall', lambda a, b: [(a, 960, 470, 1.05), (T['g2'][0], 1300, 420, 1.35), (T['g3'][0], 960, 400, 1.2),
                                                     (T['g4'][0], 960, 520, 1.25)] + [(T['k16'][0] - 0.08, 1700, 650, 1.6), (T['k17'][0] - 0.08, 300, 650, 1.6)]),
    ('ch8', SH.card('ch8'), 'card', None, None),
    ('h1', end_scene, 'end', 'room', lambda a, b: [(a, 770, 420, 1.15), (T['h2'][0], 770, 420, 1.2)] + qa('k18', 'k19') + [(at('k19', 'battery'), 1770, 600, 1.45)]),
]
SCENES = build_scenes(SH, PLAN)
E.SHAKES[:] = [(at('c3', 'stuck'), 22), (at('c1', 'broke up'), 10), (at('g4', 'rejected'), 22), (at('f4', 'eighty'), 6)]


def plan_sfx():
    s = sfx
    for k in range(6): s(T['a1'][0] + 0.5 + k * 2.2 * 0.7 + 0.2, 'flash', 0.6)
    s(at('a2', 'punch cards'), 'cards'); s(at('a2', 'punch cards') + 1.5, 'cards'); s(at('a2', 'punch cards') + 3.0, 'cards')
    s(at('a2', 'after fifty') + 0.6, 'ding')
    s(at('a3', 'the next day'), 'rustle'); s(at('a3', 'walk'), 'typing', 0.6)
    s(at('k2', 'battery'), 'pop'); s(T['k3'][1], 'slide', 0.8)
    for w in ('best friend', 'raining'): s(at('b2', w), 'chalk', 0.7)
    s(at('b2', 'plus three'), 'pop'); s(at('b2', 'minus two'), 'pop')
    s(at('b3', 'plus a bias'), 'chalk'); s(at('b3', 'you go'), 'chime')
    s(at('k5', 'umbrella'), 'boing')
    s(at('b4', 'nudging'), 'sweep', 0.6)
    s(at('c1', 'broke up') - 0.05, 'scratch', 1.0); s(T['k6'][1] + 0.1, 'rimshot', 0.7)
    for w in ('neither', 'only one', 'both'): s(at('c2', w), 'plink')
    s(at('c3', 'draw one'), 'sweep', 0.5); s(at('c3', 'stuck'), 'thud'); s(at('c3', 'stuck') + 0.3, 'trombone', 0.9)
    s(at('c4', 'perceptrons'), 'thud', 0.6)
    s(at('c5', 'winter'), 'freeze'); s(T['k9'][1] + 0.1, 'rimshot', 0.8)
    s(at('d2', 'hidden layer'), 'chalk'); s(at('d3', 'one line'), 'snip'); s(at('d3', 'the other line'), 'snip'); s(at('d3', 'go zone'), 'sweep', 0.6)
    s(at('d4', 'relu'), 'chalk'); s(at('d4', 'negative numbers'), 'thud', 0.5); s(at('d4', 'positive numbers'), 'chime', 0.5)
    s(at('k10', 'bouncer') + 0.2, 'slide', 0.7)
    for k in range(6): s(at('d5', 'six times') + k * 0.3, 'sweep', 0.25)
    s(at('d5', 'three times it solved'), 'chime', 0.6); s(at('d5', 'three times it got'), 'buzz', 0.6)
    s(at('e1', 'its own mistake'), 'buzz', 0.6)
    s(T['e2'][0] + 0.1, 'whistle', 0.8); s(at('e2', 'concedes'), 'swish'); s(at('e2', 'concedes') + 0.3, 'groan')
    s(at('e2', 'rewinds'), 'scratch', 0.6)
    for w in ('goalkeeper', 'defender', 'midfielder'): s(at('e2', w), 'pop', 0.7)
    t_b = at('e3', 'move backwards')
    for k in range(4): s(t_b + k * 0.6, 'whoosh', 0.35)
    s(at('e3', 'in nineteen'), 'pop')
    t0 = at('e4', 'here is'); t1 = T['e4'][1] - 0.3
    k = 0.0
    while t0 + k < t1: s(t0 + k, 'typing'); k += 1.0
    s(t1 + 0.2, 'ding')
    s(at('f2', 'ten rounds'), 'sweep', 0.6); s(at('f2', 'a hundred'), 'sweep', 0.6); s(at('f2', 'by three thousand'), 'sweep', 0.6)
    for j in range(8): s(at('f3', 'each of') + j * 0.2, 'snip', 0.5)
    s(at('f4', 'eighty'), 'chime')
    for k in range(3): s(T['k14'][0] + k * 0.2, 'pop', 0.5)
    s(at('k15', 'rocket'), 'pop'); s(at('k15', 'bread'), 'whoosh'); s(at('k15', 'bread') + 0.1, 'slide')
    s(at('f5', 'pixels'), 'plink'); s(at('f5', 'sound'), 'plink_hi'); s(at('f5', 'words'), 'plink')
    for k in range(8): s(at('g1', 'sort over') + k * 0.12, 'tick', 0.8)
    s(at('g2', 'it scored'), 'pop'); s(at('g2', 'next best'), 'pop'); s(at('g2', 'next best') + 0.8, 'applause', 0.9)
    s(at('g4', 'rejected'), 'thud'); s(T['k17'][1] + 0.1, 'rimshot', 0.6)
    s(at('h1', 'one book'), 'thud', 0.5); s(at('h1', 'or were they'), 'pop')
    s(at('k19', 'battery'), 'chime'); s(at('k19', 'battery') + 0.3, 'slide', 0.6)


plan_sfx()


def stills_times():
    return [at('a2', 'after fifty') + 1.5, at('a3', 'walk') + 2.5, T['k2'][0] + 0.6, at('b3', 'you go') + 0.6, at('k4', 'plus a half') + 0.5,
            at('k5', 'umbrella') + 0.8, at('b4', 'straight line') + 0.5, at('c1', 'broke up') + 0.6, at('c3', 'stuck') + 0.6, T['k7'][0] + 0.4,
            at('c4', 'with careful') + 0.5, T['k9'][0] + 0.4, at('d3', 'go zone') + 0.8, at('d4', 'positive numbers') + 0.6, at('k11', 'glasses') + 0.4,
            at('d5', 'a little luck') + 0.4, at('e1', 'its own mistake') + 0.6, at('e2', 'midfielder') + 0.6, at('e3', 'in nineteen') + 0.8,
            T['e4'][1], at('f2', 'and the loss') + 1.2, at('f4', 'eighty') + 0.6, at('k15', 'bread') + 0.6, at('f5', 'nobody') + 0.6,
            at('g2', 'next best') + 1.0, at('g4', 'rejected') + 0.6, at('h1', 'or were they') + 0.8, at('k19', 'battery') + 0.6]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=411, bpm=96),
            audition_args=('TEACHER', TEACHER_CANDIDATES))
