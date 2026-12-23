"""
MACHINE LEARNING, PART 3 (v3): HOW A NEURAL NETWORK WORKS, STEP BY STEP (The Code Artist)
FINGERPRINT: seed 90418 | entry: one neuron at a party | lens: the beginner (the robot does every step by hand) |
structure: by hand on the board -> the same thing in code, building up one operation at a time |
comparison worlds: a party invite, a nightclub bouncer, a football replay | running gag: "Am I conscious yet?"

Teaches: neuron, dot product (@), matrix x vector, a layer as a weight matrix, shapes, why straight lines fail
(nonlinearity), ReLU, a forward pass by hand, guess-check-nudge, transpose, backprop with W.T, the full loop.
Every number on screen is computed in this file.

Usage:
  python video.py audition  -> sample teacher voices into ./audition
  python video.py all       -> voices + render + sound -> ml_part3.mp4 (+ ml_part3.srt subtitles)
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
    'NAR':     ('en-US-GuyNeural', '+0%', '+0Hz'),
    'MODEL':   ('en-GB-RyanNeural', '-6%', '+0Hz'),       # slower so every word is clear
    'TEACHER': ('en-US-EmmaNeural', '-2%', '+2Hz'),
}
TEACHER_CANDIDATES = [('en-US-EmmaNeural', '-2%', '+2Hz'), ('en-US-AvaNeural', '-2%', '+2Hz'),
                      ('en-US-AriaNeural', '-4%', '+0Hz'), ('en-US-JennyNeural', '-2%', '+2Hz'),
                      ('en-GB-LibbyNeural', '-4%', '+0Hz'), ('en-AU-NatashaNeural', '-4%', '+0Hz')]

# ------------------------------------------------------------------ the real maths shown on screen
from sklearn.datasets import make_circles
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

sigmoid = lambda z: 1 / (1 + np.exp(-z))
f2 = lambda v: '%.2f' % v
pct = lambda v: '%d%%' % round(v * 100)

# one neuron at a party
PX, PW, PB = np.array([1, 1]), np.array([3, -2]), -0.5
# four people at once
TX = np.array([[1, 0], [0, 1], [1, 1], [0, 0]]); TZ = TX @ PW; TZB = TZ + PB
# two neurons = weight matrix (each column is a neuron)
LW = np.array([[3, -1], [-2, 4]]); LZ1 = PX @ LW; LZ4 = TX @ LW
# no bend: two layers collapse into one
CW1 = np.array([[2, -1], [1, 3]]); CW2 = np.array([[1], [2]]); CX = np.array([1, 2])
C_TWO = int(((CX @ CW1) @ CW2)[0]); C_ONE = int((CX @ (CW1 @ CW2))[0])

# ring data: straight line vs network without bend vs network with ReLU
X, Y = make_circles(n_samples=300, noise=0.1, factor=0.45, random_state=3)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, random_state=3)
LOGR = LogisticRegression().fit(Xtr, ytr); LINE_TEST = LOGR.score(Xte, yte)


def train(X, y, hidden=8, epochs=3000, lr=0.5, seed=0, bend=True, snaps=()):
    rng = np.random.default_rng(seed)
    W1 = rng.normal(0, 1, (2, hidden)); b1 = np.zeros(hidden)
    W2 = rng.normal(0, 1, (hidden, 1)); b2 = np.zeros(1)
    y = y.reshape(-1, 1); hist = []; keep = {}
    for ep in range(epochs + 1):
        z = X @ W1 + b1
        h = np.maximum(0, z) if bend else z                 # ReLU bend (or none)
        p = sigmoid(h @ W2 + b2)
        hist.append(float(-np.mean(y * np.log(p + 1e-9) + (1 - y) * np.log(1 - p + 1e-9))))
        if ep in snaps: keep[ep] = (W1.copy(), b1.copy(), W2.copy(), b2.copy())
        d2 = (p - y) / len(X)                               # blame at the output
        d1 = (d2 @ W2.T) * ((z > 0) if bend else 1)          # blame passed back
        W2 -= lr * h.T @ d2; b2 -= lr * d2.sum(0); W1 -= lr * X.T @ d1; b1 -= lr * d1.sum(0)
    return (W1, b1, W2, b2), hist, keep


def predict(P, X, bend=True):
    W1, b1, W2, b2 = P; z = X @ W1 + b1
    return sigmoid((np.maximum(0, z) if bend else z) @ W2 + b2).ravel()


def grid(f, xr, yr, nx=60, ny=44):
    gx = np.linspace(xr[0], xr[1], nx); gy = np.linspace(yr[1], yr[0], ny)
    return f(np.array([[x, y] for y in gy for x in gx])).reshape(ny, nx)


RR = (-1.5, 1.5)
FLAT, _, _ = train(Xtr, ytr, seed=0, lr=1.0, bend=False)
FLAT_TEST = float(((predict(FLAT, Xte, False) > 0.5) == yte).mean())
SNAPS = [0, 50, 300, 3000]
BENT, LOSS, KEEP = train(Xtr, ytr, seed=0, lr=0.5, bend=True, snaps=SNAPS)
BENT_TEST = float(((predict(BENT, Xte) > 0.5) == yte).mean())
G_LINE = grid(lambda g: LOGR.predict_proba(g)[:, 1], RR, RR)
G_FLAT = grid(lambda g: predict(FLAT, g, False), RR, RR)
G_SNAP = {ep: grid(lambda g, P=KEEP[ep]: predict(P, g), RR, RR) for ep in SNAPS}

# a tiny network by hand (step bend: above zero -> 1, else 0)
HW1 = np.array([[1, -1], [1, -1]]); Hb1 = np.array([-0.5, 1.5]); HW2 = np.array([1, 1]); Hb2 = -1.5
step = lambda z: (z > 0).astype(int)
HX = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
HH = step(HX @ HW1 + Hb1); HOUT = step(HH @ HW2 + Hb2)

# guess, check, nudge (one sigmoid neuron, all weights start at zero)
G_W = np.zeros(2); G_B = 0.0; G_X = np.array([1, 1]); G_Y = 1
G_P = float(sigmoid(G_X @ G_W + G_B)); G_E = G_P - G_Y; G_W2 = G_W - 1.0 * G_E * G_X; G_B2 = G_B - G_E
AX = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float); AY = np.array([0, 0, 0, 1])
_w = np.zeros(2); _b = 0.0
for _ in range(1000):
    _p = sigmoid(AX @ _w + _b); _e = _p - AY; _w -= AX.T @ _e / 4; _b -= _e.mean()
AND_W, AND_B = _w.copy(), _b
# transpose example: the party table, answers, errors, X.T @ error
TY = np.array([1, 0, 1, 0]); TP = sigmoid(TZB); TE = TP - TY; TG = TX.T @ TE

# one backprop step on a real untrained ReLU network (seed 2), facts (yes, no), answer 1
_r = np.random.default_rng(2); BW1 = _r.normal(0, 1, (2, 2)); BW2 = _r.normal(0, 1, (2, 1))
BX = np.array([1., 0.]); BZ = BX @ BW1; BH = np.maximum(0, BZ); BP = float(sigmoid(BH @ BW2)[0])
BD2 = BP - 1.0; BRAW = BD2 * BW2.ravel(); BD1 = BRAW * (BZ > 0)

# ------------------------------------------------------------------ script
L = [
    ('ch1', 'CARD', 'One Neuron', None, 0),
    ('a1', 'NAR', "A neural network is built from one simple part, copied thousands of times: an artificial neuron. Today, our teacher shows the robot how it works, one small step at a time.", None, 0.3),
    ('k1', 'MODEL', "Small steps. I like small steps.", None, 0.3),
    ('a2', 'TEACHER', "A neuron is a tiny decision maker. Let's make it decide something. Should you go to a party tonight?", None, 0.2),
    ('k2', 'MODEL', "Always yes!", None, 0.2),
    ('a3', 'TEACHER', "Not so fast. First it needs facts, written as numbers. Is your best friend going? Yes, so we write one. Is it raining? Yes, also one.", None, 0.3),
    ('a4', 'TEACHER', "Next, each fact gets a weight. A weight says how much that fact matters. Your friend going matters a lot, so plus three. Rain is bad news, so minus two.", None, 0.2),
    ('k3', 'MODEL', "So a big weight means I care a lot. And a minus weight pushes me to stay home?", None, 0.2),
    ('a5', 'TEACHER', "Exactly! Now multiply each fact by its weight. One times three?", None, 0.2),
    ('k4', 'MODEL', "Three.", None, 0.2),
    ('a6', 'TEACHER', "One times minus two?", None, 0.2),
    ('k5', 'MODEL', "Minus two.", None, 0.2),
    ('a7', 'TEACHER', "Now add them up.", None, 0.2),
    ('k6', 'MODEL', "Three plus minus two. That's one!", None, 0.2),
    ('a8', 'TEACHER', "Last, add the bias. That's your mood about parties, before any facts. Yours is minus a half.", None, 0.2),
    ('k7', 'MODEL', "One minus a half. Zero point five.", None, 0.2),
    ('a9', 'TEACHER', "Is it above zero?", None, 0.2),
    ('k8', 'MODEL', "Yes! So I go!", None, 0.4),
    ('a10', 'NAR', "That's all a neuron does. Multiply each input by its weight. Add everything up. Add the bias. Then decide.", None, 0.6),

    ('ch2', 'CARD', 'The At Sign', None, 0),
    ('b1', 'NAR', "In Python, the NumPy library does that whole multiply and add with one symbol: the at sign. Here is the same neuron in code.", None, 0.3),
    ('b2', 'TEACHER', "x is the list of facts. w is the list of weights, in the same order. The at sign pairs them up, first with first, second with second. It multiplies each pair, then adds the results.", None, 0.2),
    ('k9', 'MODEL', "One times three, plus one times minus two. One. Then plus the bias. Zero point five!", None, 0.3),
    ('b3', 'NAR', "This pair up, multiply and add move is called a dot product. It is the most common operation in deep learning. Every neuron does it, every time.", None, 0.2),
    ('k10', 'MODEL', "Wait. Do the two lists have to be the same length?", None, 0.2),
    ('b4', 'TEACHER', "Yes! Every fact needs exactly one weight. Two facts, two weights.", None, 0.6),

    ('ch3', 'CARD', 'Many People at Once', None, 0),
    ('c1', 'TEACHER', "Now, four different people want to use the same neuron. Each person has their own facts.", None, 0.2),
    ('c2', 'NAR', "Stack their facts into a table, one row per person. Each row has two numbers: friend going, and raining. In maths, a table of numbers is called a matrix.", None, 0.3),
    ('c3', 'TEACHER', "Now do the same dot product with each row. Start with row one.", None, 0.2),
    ('k11', 'MODEL', "Row one. One times three, plus zero times minus two. Three!", None, 0.2),
    ('c4', 'TEACHER', "Row two.", None, 0.2),
    ('k12', 'MODEL', "Zero times three, plus one times minus two. Minus two.", None, 0.2),
    ('c5', 'NAR', "Row three gives one. Row four, no friend and no rain, gives zero. Add the bias to each, and you get four answers, one per person.", None, 0.3),
    ('c6', 'NAR', "In code, that is one line: capital X, at, small w. The at sign slides the weights down the table, row by row. That is why we use matrices. One instruction handles every example at once, and computers are very fast at it.", None, 0.2),
    ('k13', 'MODEL', "Four parties decided in one go. I'm very efficient.", None, 0.6),

    ('ch4', 'CARD', 'Many Neurons at Once', None, 0),
    ('d1', 'TEACHER', "One neuron makes one decision. A layer has many neurons, each with its own weights. Let's add a second neuron that cares about different things.", None, 0.2),
    ('d2', 'NAR', "Neuron one has weights three and minus two. Neuron two has weights minus one and four. Write each neuron's weights as a column, and put the columns side by side. Now the weights are a matrix too: two rows, two columns.", None, 0.3),
    ('d3', 'TEACHER', "Same move as before. The facts go across. Each column goes down. Multiply the pairs and add.", None, 0.2),
    ('k14', 'MODEL', "Facts with column one: three, minus two. That's one. Facts with column two: minus one, plus four. That's three!", None, 0.2),
    ('d4', 'NAR', "One person in, two neurons, two answers. Each column is one neuron, and each answer is that neuron's score.", None, 0.3),
    ('d5', 'TEACHER', "Here is the rule that keeps it working. The number of facts in a row must match the number of weights in each column.", None, 0.2),
    ('k15', 'MODEL', "Two facts, two weights. The shapes have to match!", None, 0.2),
    ('d6', 'NAR', "Four people with two facts each is a four by two matrix. Times a two by two weight matrix, and the inside twos match. You get four by two: four people, two neuron scores each. If the inside numbers don't match, NumPy stops with an error, so checking shapes is the first thing to do when your code breaks.", None, 0.6),

    ('ch5', 'CARD', 'Straight Lines Are Not Enough', None, 0),
    ('e1', 'TEACHER', "So far, every neuron only multiplies and adds. On a graph, that always makes a straight line.", None, 0.2),
    ('e2', 'NAR', "Here is data where a straight line is useless. Blue dots in the middle, orange dots in a ring around them. Real data is often curved and messy like this.", None, 0.2),
    ('k16', 'MODEL', "I'll draw a line. Hmm. This way? That way? No line works!", None, 0.2),
    ('e3', 'NAR', "We trained a straight line model on it anyway. It got only a third of the test points right. Worse than guessing, because no straight line can cut a circle.", None, 0.3),
    ('k17', 'MODEL', "Then I'll stack more layers!", None, 0.2),
    ('e4', 'TEACHER', "Try it. But with only multiply and add.", None, 0.2),
    ('e5', 'NAR', "A network with eight hidden neurons and no bend scored twenty nine percent. Still a straight line. Here's why. Multiply by one weight matrix, then by another, and it gives exactly the same answer as multiplying by one combined matrix. Fourteen, and fourteen. Stacking straight lines just makes another straight line.", None, 0.2),
    ('k18', 'MODEL', "So all those layers were useless?", None, 0.2),
    ('e6', 'TEACHER', "Not once every neuron gets a bend. A bend makes the network nonlinear, and that's what lets it curve.", None, 0.6),

    ('ch6', 'CARD', 'The Bend', None, 0),
    ('f1', 'TEACHER', "The most popular bend is called ReLU. If a number is negative, turn it into zero. If it is positive, leave it alone.",
     "The most popular bend is called relu. If a number is negative, turn it into zero. If it is positive, leave it alone.", 0.2),
    ('k19', 'MODEL', "Like a nightclub bouncer! Negative numbers stay outside.", None, 0.2),
    ('f2', 'TEACHER', "Ha! Exactly. In code, it's just the maximum of zero and the score.", None, 0.3),
    ('f3', 'NAR', "Watch what bends can do. One ReLU is a flat line with one corner. Add a few of them, each with a corner in a different place, and you can build a curve. Many neurons, many corners, any shape you need. That is nonlinearity.", None, 0.3),
    ('f4', 'NAR', "Same network, same ring data, now with a ReLU on every hidden neuron. One hundred percent of the test points right. The boundary wraps around the middle.", None, 0.2),
    ('k20', 'MODEL', "From a third to a hundred percent. Just by bending!", None, 0.2),
    ('f5', 'TEACHER', "That's the secret ingredient. No bend, no curves.", None, 0.6),

    ('ch7', 'CARD', 'A Network by Hand', None, 0),
    ('g1', 'TEACHER', "Let's run a whole tiny network by hand. New party rule: you go only if exactly one of your two friends goes.", None, 0.2),
    ('k21', 'MODEL', "Why not both?", None, 0.2),
    ('g2', 'TEACHER', "They just broke up.", None, 0.2),
    ('k22', 'MODEL', "Oh. Awkward.", None, 0.3),
    ('g3', 'NAR', "One neuron cannot learn this rule. It needs a hidden layer with two neurons. To keep the hand maths easy, we use the simplest bend: if the score is above zero, output one. Otherwise, zero.", None, 0.2),
    ('g4', 'TEACHER', "Hidden neuron one has weights one and one, and bias minus a half. It means at least one friend goes. Hidden neuron two has weights minus one and minus one, and bias one and a half. It means not both.", None, 0.2),
    ('g5', 'TEACHER', "Try friend A yes, friend B no. So the facts are one and zero.", None, 0.2),
    ('k23', 'MODEL', "Neuron one: one plus zero, minus a half. Zero point five, above zero, so one. Neuron two: minus one, minus zero, plus one and a half. Zero point five. Also one.", None, 0.2),
    ('g6', 'TEACHER', "The output neuron has weights one and one, and bias minus one and a half. It only fires when both hidden neurons are on.", None, 0.2),
    ('k24', 'MODEL', "One plus one, minus one and a half. Zero point five. It fires. I go!", None, 0.2),
    ('g7', 'TEACHER', "Now both friends go. One and one.", None, 0.2),
    ('k25', 'MODEL', "Neuron one: two minus a half, so one. Neuron two: minus two plus one and a half. Minus a half, so zero. Output: one plus zero, minus one and a half. Below zero. I stay home.", None, 0.3),
    ('g8', 'NAR', "That's a forward pass. The facts flow forward, layer by layer, and each layer does the same three things: multiply, add, bend. In code, each layer is one line. Run all four cases, and out comes zero, one, one, zero. Exactly the rule.", None, 0.6),

    ('ch8', 'CARD', 'Guess, Check, Nudge', None, 0),
    ('h1', 'MODEL', "But you chose all those weights. How does a network find them by itself?", None, 0.2),
    ('h2', 'TEACHER', "It guesses, checks how wrong it was, and nudges every weight a little. Then does it again, and again.", None, 0.2),
    ('h3', 'NAR', "To nudge smoothly, training uses a soft squash called the sigmoid. It turns any score into a probability between zero and one. Take one neuron with every weight at zero. The facts are one and one. The right answer is yes, one.", None, 0.2),
    ('h4', 'TEACHER', "All weights are zero, so the score is zero. And the sigmoid of zero is zero point five. A fifty fifty guess.", None, 0.2),
    ('k26', 'MODEL', "Error is guess minus answer. Zero point five minus one. Minus a half.", None, 0.2),
    ('h5', 'TEACHER', "Now the nudge. Each weight changes by the learning rate, times the error, times its own input. And we subtract it, so we move against the error.", None, 0.2),
    ('k27', 'MODEL', "Weight one: zero, minus one times minus a half times one. Plus a half! Weight two, the same. And the bias goes up by a half too.", None, 0.2),
    ('h6', 'NAR', "Now the next guess for one and one is higher. Repeat this for every example, a thousand times, and the weights settle. A neuron learning the AND rule ends with both weights at seven point four, and a bias of minus eleven.", None, 0.3),
    ('h7', 'NAR', "In code, the nudge for every weight and every example is one line, using X dot T. T means transpose. It flips the table, so rows become columns. Now each row holds one fact, across all the examples. The at sign multiplies each fact by its example's error and adds them up. One total nudge per weight.", None, 0.2),
    ('k28', 'MODEL', "Flip the table, so each weight sees all of its own inputs. Got it!", None, 0.6),

    ('ch9', 'CARD', 'Passing the Blame Back', None, 0),
    ('i1', 'MODEL', "With a hidden layer, how do the hidden neurons know their error? They never see the answer.", None, 0.2),
    ('i2', 'TEACHER', "Like a football coach after a goal. Rewind the video, and share the blame backwards, along the same passes that led to the goal.", None, 0.3),
    ('k29', 'MODEL', "Why am I always the goalkeeper?", None, 0.3),
    ('i3', 'NAR', "Here is a real untrained network. The facts are yes and no. The answer is one. It guesses fifty eight percent. The blame at the output is the guess minus the answer: minus zero point four two.", None, 0.2),
    ('i4', 'TEACHER', "Now send that blame back down each wire. Each hidden neuron gets the output's blame, times the weight on its wire.", None, 0.2),
    ('k30', 'MODEL', "Wire one is one point eight. Minus zero point four two times one point eight. Minus zero point seven five!", None, 0.2),
    ('i5', 'TEACHER', "And neuron two? Check its ReLU. Its score was negative, so it was switched off.", None, 0.2),
    ('k31', 'MODEL', "Switched off means it didn't affect the guess. So zero blame!", None, 0.2),
    ('i6', 'NAR', "That's backpropagation. In code, the blame comes back through W2 dot T: the same weights, transposed, so the blame flows from the output back to each hidden neuron. Then the ReLU check zeroes the blame for any neuron that was off.", None, 0.2),
    ('k32', 'MODEL', "Forward uses the weights. Backward uses them flipped. Same wires, opposite direction.", None, 0.6),

    ('ch10', 'CARD', 'Watch It Learn', None, 0),
    ('j1', 'NAR', "Here is the full training loop, and now you know every line. Forward through the hidden layer with a bend. Forward through the output. Measure the blame. Send it back. Nudge the weights. Repeat three thousand times.", None, 0.2),
    ('j2', 'NAR', "On the ring data, watch the boundary. Round zero, a random guess. Round fifty, a blob. Round three hundred, a circle forms. By three thousand, every test point is right.", None, 0.2),
    ('k33', 'MODEL', "I learned a circle!", None, 0.2),
    ('j3', 'TEACHER', "And nobody ever told you the word circle.", None, 0.6),

    ('ch11', 'CARD', 'Layers or Bends?', None, 0),
    ('m1', 'NAR', "So here is a question. If stacking straight lines only gives a straight line, is the real hero of deep learning the layers, or the bends?", None, 0.3),
    ('m2', 'NAR', "In part four, we teach networks to see pictures, with sliding filters called convolutions.", None, 0.3),
    ('k34', 'MODEL', "Am I conscious yet?", None, 0.2),
    ('k35', 'TEACHER', "No. But you can do a forward pass by hand!", None, 0.2),
    ('k36', 'MODEL', "I'll take it.", None, 2.0),
]

SH = Show(HERE, L, VOICES, 'ml_part3.mp4', part_label='MACHINE LEARNING  |  PART 3')
at, T, SPK = SH.at, SH.T, SH.SPK
teacher, model = teacher_fn(SH), model_fn(SH)
sfx, speaking = SH.sfx, SH.speaking


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


def after(i, word=None): return E.TNOW >= at(i, word)


# ------------------------------------------------------------------ props and cast
def pointer(c, hx, hy):
    line(c, hx, hy, hx + 150, hy - 120, 8, rgb('#6b4a2e')); c.arc(hx + 150, hy - 120, 7, 0, 2 * math.pi); fill(c, (1, 1, 1))


def chalk_stick(c, hx, hy): rr(c, hx - 6, hy - 26, 12, 30, 4); fs(c, (1, 1, 1), 3)


def party_hat(c, x, y, a=1.0):
    poly(c, [(x - 40, y), (x + 40, y), (x, y - 100)]); fs(c, rgb('#ff4fa0'), 4, a)
    for k in range(3): c.arc(x - 20 + k * 20, y - 30 - k * 20, 6, 0, 2 * math.pi); fill(c, YEL, a)


def battery(c, x, y, level, a=1.0, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -70, -36, 140, 72, 10); fs(c, (0.95, 0.95, 0.95), 5, a); rr(c, 70, -14, 14, 28, 4); fill(c, INK, a)
    c.rectangle(-60, -26, 120 * level, 52); fill(c, rgb('#3cc45a') if level > 0.5 else YEL, a)
    text(c, '%d%%' % round(level * 100), 0, 16, 44, INK, a=a); c.restore()


def burst_stars(c, x, y, k):
    if k <= 0 or k >= 1: return
    for j in range(8):
        ang = j * math.pi / 4; r = 30 + 90 * ease(k)
        star(c, x + math.cos(ang) * r, y + math.sin(ang) * r, 14 * (1 - k) + 2, 6 * (1 - k) + 1); fs(c, YEL, 2, 1 - k)


def broken_heart(c, x, y, s, k):
    for side in (-1, 1):
        c.save(); c.translate(x + side * (14 + 30 * k), y); c.scale(s, s)
        c.move_to(0, -20); c.curve_to(side * 10, -60, side * 70, -50, side * 60, 0); c.line_to(0, 60); c.close_path(); fs(c, rgb('#e84a5f'), 4)
        c.restore()


AT_BOARD, HIGH5 = [], []


def robot_x(tg):
    x = 1780.0
    for a, b in AT_BOARD:
        k = min(smooth((tg - a) / 0.8), 1 - smooth((tg - b) / 0.8))
        x = lerp(x, 1330.0, max(0.0, k))
    return x


def walking(tg): return any(abs(tg - a) < 0.8 or abs(tg - b) < 0.8 for a, b in AT_BOARD)


def cast(c, tg, rk=None, tk=None):
    rx = robot_x(tg); at_board = rx < 1500
    h5 = [h for h in HIGH5 if -0.5 < tg - h < 0.9]
    tkw = dict(flip=True, prop=pointer if (speaking('TEACHER', tg) and not h5) else None)
    rkw = dict(flip=True, walk=1.0 if walking(tg) else 0.0)
    if at_board:
        tx = 1790
        rkw['armR'] = 2.2 + 0.2 * math.sin(tg * 6) if speaking('MODEL', tg) else 1.0
        rkw['prop'] = chalk_stick
    else:
        tx = 1520
    if h5: tkw['armL'] = 2.7; rkw['armL'] = 2.7; tkw['prop'] = None
    tkw.update(tk or {}); rkw.update(rk or {})
    teacher(c, tx, 1020, 1.0, **tkw)
    model(c, rx, 1020, 0.95, **rkw)
    for h in h5: burst_stars(c, (tx + rx) / 2, 640, (tg - h) / 0.8)
    return rx


# ------------------------------------------------------------------ board helpers
def mat(c, x, y, M, cs=80, a=1.0, hl_row=None, hl_col=None, col=CH, label=None, fmt=None, done=None, cell_col=None):
    """matrix drawn as a grid of chalk numbers. hl_row/hl_col highlight a row/column. done: how many cells to show."""
    if a <= 0: return
    M = np.atleast_2d(M); nr, nc = M.shape
    for r in range(nr):
        for q in range(nc):
            if done is not None and r * nc + q >= done: continue
            x0, y0 = x + q * cs, y + r * cs
            hi = (hl_row == r) or (hl_col == q)
            c.rectangle(x0, y0, cs - 6, cs - 6)
            fill(c, (cell_col or YEL) if hi else rgb('#2c4a3a'), (0.45 if hi else 1.0) * a)
            c.rectangle(x0, y0, cs - 6, cs - 6); c.set_source_rgba(*CH, 0.5 * a); c.set_line_width(2); c.stroke()
            v = M[r, q]; s = fmt(v) if fmt else (('%g' % v) if abs(v - round(v)) > 1e-9 else '%d' % round(v))
            chalk(c, s, x0 + (cs - 6) / 2, y0 + cs * 0.62, cs * 0.42, a, col, maxw=cs - 14)
    if label: chalk(c, label, x + nc * cs / 2 - 3, y - 18, 34, a, CYAN)


def op(c, s, x, y, a=1.0, size=60): chalk(c, s, x, y, size, a, YEL)


def code(c, tg, src, t0, t1, out, t_out, hl, y0=135, h=565, size=34):
    code_panel(c, 175, y0, 1205, h, src, t0, t1, tg, size=size, out_lines=out, t_out=t_out, hl=hl)


def plot_ring(c, P, tg, g=None, k_map=1.0, t_dots=-99):
    axes(c, P, 1.0)
    if g is not None: decision_map(c, P, g, k_map, 0.36)
    dots(c, P, Xtr, ytr, tg, t_dots, 1.2, r=6)


# ------------------------------------------------------------------ chapter boards
def b_intro(c, tg):
    a = appear(tg, T['a1'][0] + 0.5)
    c.arc(560, 400, 110, 0, 2 * math.pi); fs(c, YEL, 5, a)
    for k in range(3): line(c, 250, 280 + k * 120, 450, 400, 6, CH, a)
    line(c, 670, 400, 860, 400, 6, CH, a); poly(c, [(860, 380), (900, 400), (860, 420)]); fill(c, CH, a)
    chalk(c, 'neuron', 560, 415, 50, a, INK)
    chalk(c, 'a tiny decision maker', 560, 620, 50, appear(tg, T['a2'][0]), YEL)
    chalk(c, 'party tonight?', 1020, 410, 50, appear(tg, at('a2', 'should you')), CYAN)


def b_party(c, tg):
    rows = [('best friend going?', at('a3', 'is your best'), at('a3', 'so we write'), '+3', at('a4', 'plus three')),
            ('raining?', at('a3', 'is it raining'), at('a3', 'also one'), '-2', at('a4', 'minus two'))]
    for k, (nm, t0, tv, w, tw) in enumerate(rows):
        y = 220 + k * 150
        a = appear(tg, t0)
        chalk(c, nm, 200, y, 42, a, CH, 'l', maxw=330)
        rr(c, 560, y - 48, 90, 70, 10); fs(c, rgb('#2c4a3a'), 3, appear(tg, tv)); chalk(c, '1', 605, y, 50, appear(tg, tv), YEL)
        chalk(c, 'weight', 720, y - 60, 30, appear(tg, at('a4', 'each fact gets')), CYAN)
        rr(c, 680, y - 48, 90, 70, 10); fs(c, rgb('#2c4a3a'), 3, appear(tg, tw)); chalk(c, w, 725, y, 46, appear(tg, tw), YEL if w[0] == '+' else RED)
    work = [('1 x 3 = 3', T['k4'][0]), ('1 x (-2) = -2', T['k5'][0]), ('3 + (-2) = 1', at('k6', 'three plus')),
            ('1 - 0.5 = 0.5', at('k7', 'one minus')), ('0.5 > 0  ->  GO!', at('k8', 'yes'))]
    for k, (s, t0) in enumerate(work):
        chalk(c, s, 860, 200 + k * 80, 50, appear(tg, t0), YEL if k == 4 else CH, 'l', maxw=360)
    chalk(c, 'bias (mood): -0.5', 400, 560, 44, appear(tg, at('a8', 'add the bias')), CYAN)
    chalk(c, 'score = x1*w1 + x2*w2 + b', 660, 670, 52, appear(tg, T['a10'][0] + 0.5), YEL, maxw=900)


SRC_1 = ("import numpy as np\n"
         "x = np.array([1, 1])      # facts: friend going, raining\n"
         "w = np.array([3, -2])     # weights: how much each fact matters\n"
         "b = -0.5                  # bias: mood about parties\n"
         "score = x @ w + b         # multiply pairs, add, add bias\n"
         "print(score, score > 0)")


def b_dot(c, tg):
    t0 = T['b1'][0] + 0.8
    code(c, tg, SRC_1, t0, t0 + 3.5, ['0.5 True'], at('k9', 'zero point five'),
         [(1, at('b2', 'x is'), at('b2', 'w is')), (2, at('b2', 'w is'), at('b2', 'the at sign')), (4, at('b2', 'the at sign'), T['b3'][0])],
         y0=130, h=330, size=28)
    if tg > T['b2'][0]:
        mat(c, 280, 520, [PX], 90, appear(tg, at('b2', 'x is')), label='x')
        mat(c, 640, 520, [PW], 90, appear(tg, at('b2', 'w is')), label='w')
        kp = appear(tg, at('b2', 'pairs them up'))
        for q in range(2):
            line(c, 280 + q * 90 + 42, 610, 640 + q * 90 + 42, 610, 4, YEL if q == 0 else CYAN, kp)
        chalk(c, '1x3 + 1x(-2) = 1', 1040, 570, 46, appear(tg, at('k9', 'one times')), YEL, maxw=330)
        chalk(c, '+ (-0.5) = 0.5', 1040, 640, 46, appear(tg, at('k9', 'then plus')), YEL, maxw=330)
    chalk(c, 'DOT PRODUCT', 1050, 500, 44, appear(tg, at('b3', 'dot product')), CYAN)
    if tg > T['k10'][0]:
        chalk(c, '2 facts  <->  2 weights', 640, 690, 44, appear(tg, T['b4'][0]), (0.5, 1, 0.6))


def b_table(c, tg):
    if tg < T['c6'][0] - 0.2:
        ka = appear(tg, at('c2', 'stack'))
        names = ['person 1', 'person 2', 'person 3', 'person 4']
        for r in range(4): chalk(c, names[r], 230, 250 + r * 90, 30, ka, CH, 'c')
        hr = None
        if during('k11', 0.2) or (T['c3'][0] < tg < T['c4'][0]): hr = 0
        if during('k12', 0.2) or (T['c4'][0] < tg < T['k12'][0]): hr = 1
        if T['c5'][0] < tg < at('c5', 'row four'): hr = 2
        if at('c5', 'row four') <= tg < at('c5', 'add the bias'): hr = 3
        mat(c, 300, 200, TX, 90, ka, hl_row=hr, label='X: facts (4 people)')
        op(c, '@', 520, 420, ka)
        mat(c, 580, 290, TZ[None, :0].reshape(0, 1) if False else PW.reshape(2, 1), 90, ka, hl_col=0 if hr is not None else None, label='w')
        op(c, '=', 720, 420, ka)
        shown = 0
        for r, t_ in enumerate((at('k11', 'three!'), T['k12'][1] - 0.4, at('c5', 'row three'), at('c5', 'row four'))):
            if tg > t_: shown = r + 1
        if shown: mat(c, 780, 200, TZ.reshape(4, 1), 90, 1.0, done=shown, label='scores')
        kb = appear(tg, at('c5', 'add the bias'))
        if kb > 0:
            op(c, '- 0.5', 960, 420, kb, 46)
            mat(c, 1060, 200, TZB.reshape(4, 1), 90, kb, label='+ bias')
        chalk(c, 'matrix = a table of numbers', 640, 690, 44, appear(tg, at('c2', 'called a matrix')), CYAN)
        return
    src = ("X = np.array([[1, 0],    # person 1\n"
           "              [0, 1],    # person 2\n"
           "              [1, 1],    # person 3\n"
           "              [0, 0]])   # person 4\n"
           "scores = X @ w + b       # every row at once\n"
           "print(scores)")
    code(c, tg, src, T['c6'][0], T['c6'][0] + 3.5, ['[ %s ]' % '  '.join(f2(v) for v in TZB)], at('c6', 'slides the weights'),
         [(4, at('c6', 'capital x'), T['c6'][1])], size=34)


def b_layer(c, tg):
    if tg < T['d6'][0] - 0.2:
        ka = appear(tg, at('d2', 'neuron one has'))
        mat(c, 220, 300, [PX], 100, appear(tg, T['d3'][0]), label='facts')
        op(c, '@', 470, 360, appear(tg, T['d3'][0]))
        hc = 0 if (at('k14', 'column one') <= tg < at('k14', 'column two')) else (1 if at('k14', 'column two') <= tg < T['d5'][0] else None)
        mat(c, 540, 250, LW, 100, ka, hl_col=hc, label='W: one column per neuron')
        chalk(c, 'neuron 1', 590, 490, 30, appear(tg, at('d2', 'write each')), YEL); chalk(c, 'neuron 2', 690, 490, 30, appear(tg, at('d2', 'write each')), YEL)
        op(c, '=', 800, 360, appear(tg, at('k14', 'column one')))
        done = (1 if tg > at('k14', "that's one") else 0) + (1 if tg > at('k14', "that's three") else 0)
        if done: mat(c, 860, 300, [LZ1], 100, 1.0, done=done, label='2 scores')
        if tg > T['d5'][0]:
            chalk(c, '(1 x 2)  @  (2 x 2)  ->  (1 x 2)', 660, 640, 50, appear(tg, T['d5'][0]), CH)
            kk = appear(tg, at('d5', 'must match'))
            for x in (470, 590):
                c.arc(x, 625, 34, 0, 2 * math.pi); c.set_source_rgba(*(0.5, 1, 0.6), kk); c.set_line_width(5); c.stroke()
        return
    src = ("W = np.array([[ 3, -1],     # column 1 = neuron 1\n"
           "              [-2,  4]])    # column 2 = neuron 2\n"
           "scores = X @ W              # (4,2) @ (2,2) -> (4,2)\n"
           "print(scores.shape)\n"
           "print(scores)\n"
           "# X @ np.ones((3, 2))  -> ValueError: shapes don't line up")
    out = ['(4, 2)'] + ['[%s]' % ' '.join('%3d' % v for v in row) for row in LZ4]
    code(c, tg, src, T['d6'][0], T['d6'][0] + 4.0, out, at('d6', 'you get four'),
         [(2, at('d6', 'four people'), at('d6', 'if the inside')), (5, at('d6', 'if the inside'), T['d6'][1])], size=32)


P_RING = Plot(220, 150, 760, 690, RR, RR)


def b_line(c, tg):
    if tg < T['e5'][0]:
        if tg > T['e2'][0]:
            plot_ring(c, P_RING, tg, G_LINE if tg > at('e3', 'we trained') else None, clamp((tg - at('e3', 'we trained')) / 1.0), T['e2'][0])
            if during('k16', 0.1):
                k = tg - T['k16'][0]; ang = k * 2.4
                dx, dy = math.cos(ang), math.sin(ang)
                line(c, P_RING.X(-dx * 2), P_RING.Y(-dy * 2), P_RING.X(dx * 2), P_RING.Y(dy * 2), 6, CYAN)
            stamp(c, 1000, 420, pct(LINE_TEST), (tg - at('e3', 'only a third')) / 0.25, size=110)
            chalk(c, 'straight line model', 1000, 250, 44, appear(tg, at('e3', 'we trained')), CH)
        else:
            k = appear(tg, T['e1'][0] + 0.5)
            P = Plot(260, 200, 760, 640, (-2, 2), (-2, 2)); axes(c, P, k)
            line(c, P.X(-2), P.Y(-1.2), P.X(-2 + 4 * k), P.Y(-1.2 + 2.4 * k), 6, CYAN)
            chalk(c, 'multiply + add = straight line', 1000, 420, 44, appear(tg, at('e1', 'straight line')), YEL, maxw=420)
        return
    plot_ring(c, P_RING, tg, G_FLAT, clamp((tg - T['e5'][0]) / 1.0))
    stamp(c, 1000, 260, pct(FLAT_TEST), (tg - at('e5', 'twenty nine')) / 0.25, size=100)
    kc = appear(tg, at('e5', "here's why"))
    if kc > 0:
        chalk(c, '(x @ W1) @ W2  =  %d' % C_TWO, 1010, 430, 44, kc, CH)
        chalk(c, 'x @ (W1 @ W2)  =  %d' % C_ONE, 1010, 500, 44, appear(tg, at('e5', 'combined matrix')), CH)
        chalk(c, 'SAME: still a line', 1010, 590, 48, appear(tg, at('e5', 'fourteen, and')), RED)
    chalk(c, 'NONLINEAR = can bend', 1010, 680, 46, appear(tg, at('e6', 'nonlinear')), (0.5, 1, 0.6))


def b_bend(c, tg):
    if tg < T['f4'][0]:
        P = Plot(230, 200, 720, 620, (-3, 3), (-1, 3))
        axes(c, P, 1.0)
        kr = clamp((tg - T['f1'][0] - 0.5) / 1.4)
        if kr > 0 and tg < T['f3'][0]:
            xs = np.linspace(-3, -3 + 6 * kr, 50)
            c.move_to(P.X(xs[0]), P.Y(max(0, xs[0])))
            for x in xs[1:]: c.line_to(P.X(x), P.Y(max(0, x)))
            c.set_source_rgb(*YEL); c.set_line_width(7); c.stroke()
            kb = appear(tg, at('f1', 'negative'))
            line(c, P.X(0) - 8, P.Y(0), P.X(0) - 8, P.Y(0) - 120 * kb, 8, rgb('#c9a227'), kb)
        chalk(c, 'ReLU', 470, 175, 56, appear(tg, T['f1'][0] + 0.3), YEL)
        chalk(c, 'negative -> 0', 1000, 300, 46, appear(tg, at('f1', 'negative')), RED)
        chalk(c, 'positive -> unchanged', 1000, 380, 46, appear(tg, at('f1', 'positive')), (0.5, 1, 0.6), maxw=430)
        chalk(c, 'np.maximum(0, score)', 1000, 470, 42, appear(tg, at('f2', 'maximum')), CYAN, maxw=430)
        if tg > T['f3'][0]:
            parts = [(-1.5, 0.8, rgb('#5aa9e6')), (0.0, -1.6, rgb('#ff8a7a')), (1.2, 1.4, rgb('#7dff9e'))]
            xs = np.linspace(-3, 3, 60)
            tot = np.zeros_like(xs) + 0.6
            for j, (corner, slope, col) in enumerate(parts):
                kk = appear(tg, at('f3', 'add a few') + j * 0.5)
                if kk <= 0: continue
                ys = slope * np.maximum(0, xs - corner) * 0.5 + 0.0
                c.move_to(P.X(xs[0]), P.Y(ys[0] * 0.6 + 0.2))
                for x, y in zip(xs, ys): c.line_to(P.X(x), P.Y(y * 0.6 + 0.2))
                c.set_source_rgba(*col, 0.7 * kk); c.set_line_width(4); c.stroke()
                tot = tot + ys * kk
            kt = appear(tg, at('f3', 'build a curve'))
            if kt > 0:
                c.move_to(P.X(xs[0]), P.Y(tot[0]))
                for x, y in zip(xs, tot): c.line_to(P.X(x), P.Y(y))
                c.set_source_rgba(*YEL, kt); c.set_line_width(8); c.stroke()
                chalk(c, 'bends added up = a curve', 1000, 600, 46, kt, YEL, maxw=430)
        return
    plot_ring(c, P_RING, tg, G_SNAP[3000], clamp((tg - T['f4'][0] - 0.5) / 1.0))
    label_tag(c, 1000, 330, 'WITH ReLU: ' + pct(BENT_TEST), back((tg - at('f4', 'one hundred')) / 0.45), size=60, rot=0)
    chalk(c, 'line %s  ->  bend %s' % (pct(LINE_TEST), pct(BENT_TEST)), 1000, 520, 48, appear(tg, T['k20'][0]), YEL)


def b_hand(c, tg):
    if tg < T['g3'][0]:
        chalk(c, 'GO only if exactly one friend goes', 700, 220, 50, appear(tg, at('g1', 'new party')), YEL, maxw=1000)
        broken_heart(c, 700, 460, 1.6, appear(tg, at('g2', 'broke up')))
        return
    if tg > T['g8'][0] - 0.2:
        src = ("x  = np.array([[0,0], [0,1], [1,0], [1,1]])   # all four cases\n"
               "W1 = np.array([[1, -1], [1, -1]]);  b1 = np.array([-0.5, 1.5])\n"
               "W2 = np.array([1, 1]);              b2 = -1.5\n"
               "step = lambda z: (z > 0) * 1                 # the simple bend\n"
               "h   = step(x @ W1 + b1)    # hidden layer: multiply, add, bend\n"
               "out = step(h @ W2 + b2)    # output layer: multiply, add, bend\n"
               "print(out)")
        code(c, tg, src, T['g8'][0], T['g8'][0] + 4.0, ['[%s]' % ' '.join(str(v) for v in HOUT)], at('g8', 'run all four'),
             [(4, at('g8', 'each layer is'), at('g8', 'run all four')), (5, at('g8', 'each layer is') + 0.6, at('g8', 'run all four'))], size=28)
        return
    N = {'A': (250, 290), 'B': (250, 540), 'h1': (560, 250), 'h2': (560, 580), 'out': (900, 415)}
    ka = appear(tg, T['g3'][0] + 0.5)
    wires = [('A', 'h1', '1'), ('B', 'h1', '1'), ('A', 'h2', '-1'), ('B', 'h2', '-1'), ('h1', 'out', '1'), ('h2', 'out', '1')]
    for a_, b_, wv in wires:
        x0, y0 = N[a_]; x1, y1 = N[b_]
        line(c, x0, y0, x1, y1, 4, CH, 0.6 * ka)
        kw = appear(tg, at('g4', 'hidden neuron one') if b_ == 'h1' else (at('g4', 'hidden neuron two') if b_ == 'h2' else at('g6', 'weights one')))
        chalk(c, wv, lerp(x0, x1, 0.32), lerp(y0, y1, 0.32) - 12, 34, kw, YEL)
    case = (1, 0) if tg < T['g7'][0] else (1, 1)
    hv = step(np.array(case) @ HW1 + Hb1); ov = int(step(np.array([hv @ HW2 + Hb2]))[0])
    show = {'A': tg > T['g5'][0], 'B': tg > T['g5'][0], 'h1': tg > at('k23', 'so one') or tg > at('k25', 'so one'),
            'h2': tg > at('k23', 'also one') or tg > at('k25', 'so zero'), 'out': tg > at('k24', 'it fires') or tg > at('k25', 'below zero')}
    if T['g7'][0] < tg < at('k25', 'neuron one'): show = {'A': True, 'B': True, 'h1': False, 'h2': False, 'out': False}
    vals = {'A': case[0], 'B': case[1], 'h1': hv[0], 'h2': hv[1], 'out': ov}
    for nm, (x, y) in N.items():
        col = CYAN if nm in 'AB' else (YEL if nm[0] == 'h' else RIPE)
        c.arc(x, y, 52, 0, 2 * math.pi); fs(c, col, 4, ka)
        chalk(c, str(vals[nm]) if show[nm] else nm, x, y + 14, 40, ka, INK)
    chalk(c, 'at least one', 560, 170, 34, appear(tg, at('g4', 'at least one')), YEL)
    chalk(c, 'b = -0.5', 560, 335, 30, appear(tg, at('g4', 'bias minus a half')), CYAN)
    chalk(c, 'b = 1.5', 560, 665, 30, appear(tg, at('g4', 'one and a half')), CYAN)
    chalk(c, 'not both', 560, 710, 34, appear(tg, at('g4', 'not both')), YEL)
    chalk(c, 'b = -1.5', 900, 510, 30, appear(tg, at('g6', 'bias minus')), CYAN)
    chalk(c, 'bend: > 0 -> 1, else 0', 1060, 200, 36, appear(tg, at('g3', 'simplest bend')), (0.5, 1, 0.6), maxw=300)
    if show['out']:
        label_tag(c, 1060, 420, 'GO!' if ov else 'STAY', back((tg - (at('k24', 'it fires') if ov else at('k25', 'below zero'))) / 0.45),
                  col='#f4d35e' if ov else '#9ad1d4', size=60, rot=0.05)


def b_nudge(c, tg):
    if tg < T['h6'][0]:
        if tg < T['h3'][0]:
            chalk(c, 'guess  ->  check  ->  nudge  ->  repeat', 680, 420, 56, appear(tg, T['h2'][0] + 0.5), YEL, maxw=1000)
            return
        P = Plot(220, 220, 560, 520, (-6, 6), (0, 1))
        axes(c, P, appear(tg, at('h3', 'sigmoid')))
        ks = clamp((tg - at('h3', 'sigmoid')) / 1.2)
        if ks > 0:
            xs = np.linspace(-6, -6 + 12 * ks, 50); c.move_to(P.X(xs[0]), P.Y(sigmoid(xs[0])))
            for x in xs[1:]: c.line_to(P.X(x), P.Y(sigmoid(x)))
            c.set_source_rgb(*YEL); c.set_line_width(6); c.stroke()
        chalk(c, 'sigmoid: score -> 0..1', 390, 590, 38, ks, YEL)
        rows = [('w = [0, 0], b = 0', at('h3', 'every weight at zero')), ('facts = [1, 1], answer = 1', at('h3', 'the facts are')),
                ('score = 0  ->  guess = 0.5', at('h4', 'sigmoid of zero')), ('error = 0.5 - 1 = -0.5', at('k26', 'error is')),
                ('w = w - lr x error x input', at('h5', 'each weight changes')), ('w = [0.5, 0.5], b = 0.5', at('k27', 'plus a half'))]
        for k, (s, t0) in enumerate(rows):
            chalk(c, s, 640, 220 + k * 82, 44, appear(tg, t0), YEL if k in (3, 5) else CH, 'l', maxw=580)
        return
    if tg < T['h7'][0]:
        chalk(c, 'after 1000 rounds (AND rule):', 680, 300, 52, appear(tg, at('h6', 'a neuron learning')), CH)
        chalk(c, 'w = [%.1f, %.1f]    b = %.1f' % (AND_W[0], AND_W[1], AND_B), 680, 420, 60, appear(tg, at('h6', 'seven point four')), YEL)
        chalk(c, 'next guess for [1,1] goes up', 680, 560, 44, appear(tg, T['h6'][0] + 0.3), (0.5, 1, 0.6))
        return
    # transpose: flip the 4x2 table into 2x4, then multiply by the errors
    kf = clamp((tg - at('h7', 'it flips')) / 1.4)
    cs = 80; x0, y0 = 230, 200
    for r in range(4):
        for q in range(2):
            sx, sy = x0 + q * cs, y0 + r * cs
            ex, ey = x0 + r * cs, y0 + q * cs
            x, y = lerp(sx, ex, ease(kf)), lerp(sy, ey, ease(kf))
            col = YEL if q == 0 else CYAN
            c.rectangle(x, y, cs - 6, cs - 6); fill(c, col, 0.35); c.rectangle(x, y, cs - 6, cs - 6); c.set_source_rgba(*CH, 0.6); c.set_line_width(2); c.stroke()
            chalk(c, str(TX[r, q]), x + (cs - 6) / 2, y + cs * 0.62, 34)
    chalk(c, 'X' if kf < 0.5 else 'X.T', x0 + 160 if kf < 0.5 else x0 + 160, y0 - 20, 40, 1, CYAN)
    chalk(c, 'friend-going row', 560, 248, 30, appear(tg, at('h7', 'each row holds')), YEL, 'l')
    chalk(c, 'raining row', 560, 328, 30, appear(tg, at('h7', 'each row holds')), CYAN, 'l')
    ke = appear(tg, at('h7', 'multiplies each fact'))
    if ke > 0:
        op(c, '@', 570, 520, ke)
        mat(c, 620, 400, TE.reshape(4, 1), 70, ke, fmt=f2, label='errors')
        op(c, '=', 740, 520, ke)
        mat(c, 790, 470, TG.reshape(2, 1), 80, appear(tg, at('h7', 'one total nudge')), fmt=f2, label='nudge per weight')
    src = "w -= lr * X.T @ error / len(X)"
    code_panel(c, 960, 160, 420, 110, src, at('h7', 'is one line'), at('h7', 'is one line') + 1.0, tg, size=26, title='')


def b_blame(c, tg):
    if tg > T['i6'][0] - 0.2:
        src = ("d_out = p - y                # blame at the output\n"
               "d_hid = d_out @ W2.T         # back down each wire\n"
               "d_hid = d_hid * (z1 > 0)     # ReLU off -> no blame\n"
               "W2 -= lr * h.T @ d_out       # nudge output weights\n"
               "W1 -= lr * X.T @ d_hid       # nudge hidden weights")
        code(c, tg, src, T['i6'][0], T['i6'][0] + 4.0, [], None,
             [(1, at('i6', 'w2 dot t'), at('i6', 'then the relu')), (2, at('i6', 'then the relu'), T['i6'][1] + 0.3)], size=30)
        return
    N = {'A': (240, 300, '1'), 'B': (240, 560, '0'), 'h1': (560, 300, f2(BH[0])), 'h2': (560, 560, 'off'), 'out': (880, 430, pct(BP))}
    for a_, b_ in (('A', 'h1'), ('A', 'h2'), ('B', 'h1'), ('B', 'h2'), ('h1', 'out'), ('h2', 'out')):
        line(c, *N[a_][:2], *N[b_][:2], 4, CH, 0.6)
    chalk(c, 'w = %.1f' % BW2[0, 0], 720, 340, 34, appear(tg, at('k30', 'wire one')), YEL)
    chalk(c, 'w = %.2f' % BW2[1, 0], 720, 540, 34, appear(tg, at('k30', 'wire one')), YEL)
    for nm, (x, y, v) in N.items():
        c.arc(x, y, 54, 0, 2 * math.pi); fs(c, CYAN if nm in 'AB' else (YEL if nm[0] == 'h' else RIPE), 4)
        chalk(c, v if tg > T['i3'][0] + 0.5 else nm, x, y + 12, 34, 1, INK)
    chalk(c, 'answer: 1', 1160, 300, 46, appear(tg, at('i3', 'the answer is')), CH)
    kb = appear(tg, at('i3', 'the blame at'))
    if kb > 0:
        chalk(c, 'blame = %.2f - 1 = %.2f' % (BP, BD2), 1160, 400, 40, kb, RED, maxw=300)
        c.arc(880, 430, 70, 0, 2 * math.pi); c.set_source_rgba(*RED, kb); c.set_line_width(6); c.stroke()
    k1 = appear(tg, at('k30', 'minus zero point four two'))
    if k1 > 0:
        line(c, 820, 410, lerp(820, 620, k1), lerp(410, 300, k1), 8, RED)
        chalk(c, '%.2f x %.1f = %.2f' % (BD2, BW2[0, 0], BD1[0]), 560, 200, 40, k1, RED)
    k2 = appear(tg, at('i5', 'switched off'))
    if k2 > 0:
        line(c, 520, 520, 600, 600, 8, RED, k2); line(c, 600, 520, 520, 600, 8, RED, k2)
        chalk(c, 'score was negative -> ReLU = 0', 560, 680, 34, k2, CYAN)
        chalk(c, 'blame = 0', 1160, 560, 46, appear(tg, at('k31', 'zero blame')), (0.5, 1, 0.6))


SRC_LOOP = ("for step in range(3000):\n"
            "    z1 = X @ W1 + b1\n"
            "    h  = np.maximum(0, z1)          # hidden layer + bend\n"
            "    p  = sigmoid(h @ W2 + b2)       # output\n"
            "    d_out = p - y                   # blame at the output\n"
            "    d_hid = (d_out @ W2.T) * (z1 > 0)   # blame sent back\n"
            "    W2 -= lr * h.T @ d_out          # nudge\n"
            "    W1 -= lr * X.T @ d_hid          # nudge")


def b_learn(c, tg):
    if tg < T['j2'][0] - 0.2:
        j = T['j1']
        hl = [(1, at('j1', 'forward through the hidden'), at('j1', 'forward through the output')), (2, at('j1', 'forward through the hidden'), at('j1', 'forward through the output')),
              (3, at('j1', 'forward through the output'), at('j1', 'measure')), (4, at('j1', 'measure'), at('j1', 'send it')),
              (5, at('j1', 'send it'), at('j1', 'nudge the')), (6, at('j1', 'nudge the'), j[1] + 0.3), (7, at('j1', 'nudge the'), j[1] + 0.3)]
        code(c, tg, SRC_LOOP, j[0], j[0] + 3.0, [], None, hl, size=30)
        return
    eps = [(0, T['j2'][0]), (50, at('j2', 'round fifty')), (300, at('j2', 'round three hundred')), (3000, at('j2', 'by three thousand'))]
    ep = 0
    for e_, t_ in eps:
        if tg >= t_: ep = e_
    plot_ring(c, P_RING, tg, G_SNAP[ep], 1.0)
    chalk(c, 'round %d' % ep, 1010, 230, 60, 1, YEL)
    Pl = Plot(860, 300, 1220, 560, (0, 3000), (0, 0.8))
    kl = clamp((tg - T['j2'][0]) / max(0.1, at('j2', 'by three thousand') + 1 - T['j2'][0]))
    axes(c, Pl, 1.0); chalk(c, 'loss', 890, 290, 34)
    n = max(2, int(3000 * kl))
    c.move_to(Pl.X(0), Pl.Y(min(0.8, LOSS[0])))
    for e_ in range(0, n, 20): c.line_to(Pl.X(e_), Pl.Y(min(0.8, LOSS[e_])))
    c.set_source_rgb(*RED); c.set_line_width(5); c.stroke()
    label_tag(c, 1040, 650, 'TEST ' + pct(BENT_TEST), back((tg - at('j2', 'every test point')) / 0.45), size=56, rot=0)


def b_end(c, tg):
    if tg < T['m2'][0]:
        a = appear(tg, at('m1', 'the layers'))
        for k in range(3): rr(c, 260 + k * 60, 300 + k * 40, 300, 200, 10); fs(c, rgb('#2c4a3a'), 4, a)
        chalk(c, 'LAYERS?', 420, 640, 56, a, CYAN)
        b = appear(tg, at('m1', 'the bends'))
        P = Plot(860, 280, 1200, 560, (-3, 3), (-1, 3))
        if b > 0:
            xs = np.linspace(-3, 3, 40); c.move_to(P.X(xs[0]), P.Y(0))
            for x in xs: c.line_to(P.X(x), P.Y(max(0, x)))
            c.set_source_rgba(*YEL, b); c.set_line_width(8); c.stroke()
        chalk(c, 'BENDS?', 1030, 640, 56, b, YEL)
        chalk(c, 'VS', 700, 430, 70, b, YEL)
        return
    rng = np.random.default_rng(3)
    for i in range(10):
        for j in range(8): c.rectangle(240 + i * 50, 220 + j * 50, 48, 48); fill(c, tuple(rng.uniform(0.2, 0.9, 3)))
    k = clamp((tg - at('m2', 'pictures')) / 3.0)
    fx = 240 + int(k * 7) * 50; fy = 220 + int((k * 7 * 3) % 5) * 50
    c.rectangle(fx, fy, 150, 150); c.set_source_rgb(*YEL); c.set_line_width(7); c.stroke()
    chalk(c, 'PART 4: networks that see', 1000, 400, 56, appear(tg, at('m2', 'part four')), YEL, maxw=560)


CHAPTERS = [('ch1', None), ('ch2', b_dot), ('ch3', b_table), ('ch4', b_layer), ('ch5', b_line), ('ch6', b_bend),
            ('ch7', b_hand), ('ch8', b_nudge), ('ch9', b_blame), ('ch10', b_learn), ('ch11', b_end)]


def board_content(c, tg):
    fn = None
    for cid, f in CHAPTERS:
        if tg >= T[cid][0]: fn = f
    if fn is None: fn = b_intro if tg < T['a2'][0] - 0.2 else b_party
    fn(c, tg)


# ------------------------------------------------------------------ scenes
def lesson(c, t, tg):
    snow_on = False

    def people(c):
        rk, tk = {}, {}
        for i, mood in (('k2', 'happy'), ('k8', 'happy'), ('k9', 'happy'), ('k13', 'happy'), ('k15', 'happy'), ('k16', 'angry'),
                        ('k18', 'worried'), ('k19', 'happy'), ('k20', 'happy'), ('k22', 'shocked'), ('k24', 'happy'), ('k28', 'happy'),
                        ('k31', 'happy'), ('k33', 'happy'), ('k36', 'happy')):
            if during(i, 0.4): rk['mood'] = mood
        if during('k16'): rk['armL'] = 0.3 + 1.5 * abs(math.sin(tg * 9))
        if T['k19'][0] < tg < T['ch7'][0]: rk['shades'] = True
        rx = cast(c, tg, rk, tk)
        if T['k8'][0] < tg < T['a10'][1] + 0.5: party_hat(c, rx, 1020 - 0.95 * 392, 1)
        if tg > T['k36'][0] - 0.6: battery(c, rx, 560, 1.0 if tg > T['k35'][1] else 0.45, 1.0, 0.9)
    classroom(c, tg, board_content, people)
    SH.fin(c, tg)


def football(c, t, tg):
    cam(c, 0.6)
    vgrad(c, -400, -300, W + 800, H + 600, rgb('#1a2a4a'), rgb('#3a5a7a'))
    for k in range(-2, 14):
        for j in range(4): c.arc(-200 + k * 170 + (j % 2) * 80, 200 + j * 70, 22, 0, 2 * math.pi); fill(c, (rgb('#c8312c'), rgb('#f2f2f2'), rgb('#2f6fb0'))[(k + j) % 3], 0.7)
    cam(c, 1.0)
    vgrad(c, -400, 560, W + 800, 900, rgb('#3d9a46'), rgb('#2a7a34'))
    rr(c, 1440, 380, 420, 260, 4); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    for k in range(9): line(c, 1450 + k * 46, 390, 1450 + k * 46, 635, 2, (1, 1, 1), 0.4)
    t_rew = at('i2', 'rewind')
    path = [(300, 900), (760, 820), (1180, 760), (1690, 520)]
    tb = clamp((tg - T['i2'][0]) / 0.9) if tg < t_rew else 1 - clamp((tg - t_rew) / 2.0)
    seg = min(2, int(tb * 3)); fr = tb * 3 - seg
    c.arc(lerp(path[seg][0], path[seg + 1][0], fr), lerp(path[seg][1], path[seg + 1][1], fr), 18, 0, 2 * math.pi); fs(c, (1, 1, 1), 4)
    for k, (x, y) in enumerate(((320, 1000), (780, 960))):
        person(c, x, y, 0.85, skin=('#e6b98f', '#8d5a3b')[k], shirt='#f2f2f2', style=('short', 'curly')[k], hair='#2a1d16', blink=blinking(tg, k))
    model(c, 1640, 1010, 0.95, flip=True, mood='shocked' if tg > T['i2'][0] + 0.6 else 'neutral', armL=2.4, armR=2.4 - 2 * clamp((tg - T['i2'][0]) / 0.6))
    teacher(c, 1040, 1080, 1.0, flip=True, armR=1.4, prop=None)
    rr(c, 1080, 760, 120, 80, 8); fs(c, (0.1, 0.1, 0.12), 4)
    if tg > t_rew: text(c, '<<', 1140, 815, 44, rgb('#7df9ff'))
    label_tag(c, 960, 200, 'REWIND', back((tg - t_rew) / 0.45), size=70, rot=0)
    SH.fin(c, tg, 0.6)


# ------------------------------------------------------------------ robot moves, high fives, camera
AT_BOARD[:] = [(T['k3'][0] - 0.6, T['a10'][0] - 0.2), (T['k11'][0] - 0.8, T['c5'][0]), (T['k14'][0] - 0.8, T['d4'][0]),
               (T['k16'][0] - 0.8, T['e3'][0]), (T['k23'][0] - 0.8, T['g8'][0] - 0.3), (T['k26'][0] - 0.8, T['h6'][0] - 0.3),
               (T['k30'][0] - 0.8, T['i6'][0] - 0.3)]
HIGH5[:] = [T['k8'][1] - 0.1, T['k20'][1], T['k24'][1] - 0.1, T['k28'][1], T['k33'][1], T['k36'][1] - 0.1]

ROBO_HOME = (1780, 640, 1.6); TEACH_HOME = (1520, 650, 1.6); BOARDV = (770, 420, 1.18); WIDE = (960, 520, 1.0)


def keys_lesson(a, b):
    ks = []
    for i, sp, *_ in L:
        s0 = T[i][0]
        if sp == 'CARD' or s0 < a - 0.01 or s0 >= b: continue
        rx = robot_x(s0 + 0.6)
        if sp == 'NAR': ks.append((s0 - 0.08,) + BOARDV)
        elif rx < 1500: ks.append((s0 - 0.08,) + ((900, 470, 1.08) if sp == 'MODEL' else (1000, 500, 1.05)))
        else: ks.append((s0 - 0.08,) + (ROBO_HOME if sp == 'MODEL' else TEACH_HOME))
    return ks


PLAN = [('ch1', SH.card('ch1'), 'card', None, None), ('a1', lesson, 'l1', 'room', keys_lesson)]
for cid, first in (('ch2', 'b1'), ('ch3', 'c1'), ('ch4', 'd1'), ('ch5', 'e1'), ('ch6', 'f1'), ('ch7', 'g1'), ('ch8', 'h1'), ('ch9', 'i1')):
    PLAN += [(cid, SH.card(cid), 'card', None, None), (first, lesson, 'l' + cid, 'room', keys_lesson)]
PLAN += [('i2', football, 'football', 'stadium', lambda a, b: [(a, 960, 540, 1.0), (at('i2', 'rewind'), 1400, 640, 1.2), (T['k29'][0] - 0.08, 1640, 660, 1.6)]),
         ('i3', lesson, 'l9b', 'room', keys_lesson),
         ('ch10', SH.card('ch10'), 'card', None, None), ('j1', lesson, 'l10', 'room', keys_lesson),
         ('ch11', SH.card('ch11'), 'card', None, None), ('m1', lesson, 'l11', 'room', keys_lesson)]
SCENES = build_scenes(SH, PLAN)
E.SHAKES[:] = [(at('e3', 'only a third'), 22), (at('e5', 'twenty nine'), 18), (at('k8', 'yes'), 6)]


def plan_sfx():
    s = sfx
    for a_, b_ in AT_BOARD:
        for k in range(4): s(a_ + k * 0.2, 'tick', 0.4); s(b_ + k * 0.2, 'tick', 0.4)
    for h in HIGH5: s(h, 'clap', 0.9)
    s(T['a2'][0] + 0.5, 'chalk')
    for w in ('is your best', 'is it raining'): s(at('a3', w), 'chalk', 0.7)
    for w in ('plus three', 'minus two'): s(at('a4', w), 'pop', 0.7)
    for i in ('k4', 'k5', 'k6', 'k7'): s(T[i][0] + 0.1, 'chalk', 0.6)
    s(at('k8', 'yes'), 'chime'); s(T['k8'][0] + 0.4, 'horn')
    for t0, n in ((T['b1'][0] + 0.8, 4), (T['c6'][0], 4), (T['d6'][0], 4), (T['g8'][0], 4), (T['i6'][0], 4), (T['j1'][0], 3)):
        for k in range(n): s(t0 + k, 'typing')
    s(at('k9', 'zero point five'), 'ding'); s(at('b3', 'dot product'), 'pop')
    for i in ('k11', 'k12'): s(T[i][1] - 0.3, 'plink')
    s(at('c5', 'row three'), 'plink'); s(at('c5', 'row four'), 'plink'); s(at('c5', 'add the bias'), 'sweep', 0.5)
    s(at('k14', "that's one"), 'plink'); s(at('k14', "that's three"), 'plink_hi'); s(at('d5', 'must match'), 'ding')
    s(at('d6', 'error'), 'buzz', 0.5)
    s(T['e2'][0], 'sweep', 0.5)
    for k in range(4): s(T['k16'][0] + k * 0.5, 'swish', 0.5)
    s(at('e3', 'only a third'), 'thud'); s(at('e3', 'only a third') + 0.3, 'trombone', 0.8)
    s(at('e5', 'twenty nine'), 'thud'); s(at('e5', 'fourteen, and'), 'pop')
    s(T['f1'][0] + 0.5, 'chalk'); s(at('f1', 'negative'), 'thud', 0.4); s(at('k19', 'bouncer'), 'slide', 0.7)
    for j in range(3): s(at('f3', 'add a few') + j * 0.5, 'snip', 0.5)
    s(at('f3', 'build a curve'), 'chime', 0.6); s(at('f4', 'one hundred'), 'chime'); s(T['k20'][0], 'applause', 0.6)
    s(at('g2', 'broke up') - 0.05, 'scratch'); s(T['k22'][1] + 0.1, 'rimshot', 0.6)
    for w in ('so one', 'also one'): s(at('k23', w), 'plink')
    s(at('k24', 'it fires'), 'chime'); s(at('k25', 'below zero'), 'buzz', 0.6); s(at('g8', 'run all four') + 0.5, 'ding')
    s(at('h4', 'sigmoid of zero'), 'plink'); s(at('k26', 'error is'), 'chalk'); s(at('k27', 'plus a half'), 'chime', 0.6)
    s(at('h6', 'seven point four'), 'pop'); s(at('h7', 'it flips'), 'whoosh', 0.7); s(at('h7', 'one total nudge'), 'ding')
    s(T['i2'][0] + 0.1, 'whistle', 0.8); s(T['i2'][0] + 0.8, 'swish'); s(T['i2'][0] + 1.1, 'groan'); s(at('i2', 'rewind'), 'scratch', 0.6)
    s(T['k29'][1] + 0.1, 'rimshot', 0.5)
    s(at('i3', 'the blame at'), 'buzz', 0.5); s(at('k30', 'minus zero point four two'), 'whoosh', 0.5); s(at('i5', 'switched off'), 'thud', 0.5)
    for w in ('round fifty', 'round three hundred', 'by three thousand'): s(at('j2', w), 'sweep', 0.6)
    s(at('j2', 'every test point'), 'chime'); s(T['k33'][0], 'applause', 0.6)
    s(at('m1', 'the layers'), 'pop'); s(at('m1', 'the bends'), 'pop')
    s(T['k36'][0], 'chime'); s(T['k36'][0] + 0.3, 'slide', 0.6)


plan_sfx()


def stills_times():
    return [T['a1'][0] + 3, at('a4', 'minus two') + 0.5, at('k8', 'yes') + 0.5, at('b2', 'pairs them up') + 0.8, T['k9'][1],
            T['k11'][1], at('c5', 'add the bias') + 1.0, at('c6', 'slides the weights') + 1.5, T['k14'][1], at('d5', 'must match') + 0.5,
            at('d6', 'you get four') + 1.0, T['k16'][0] + 1.0, at('e3', 'only a third') + 0.6, at('e5', 'fourteen, and') + 0.6,
            at('f1', 'positive') + 0.6, at('f3', 'build a curve') + 1.0, at('f4', 'one hundred') + 0.6, at('g4', 'not both') + 0.6,
            at('k23', 'also one') + 0.6, at('k25', 'below zero') + 0.6, at('g8', 'run all four') + 1.0, at('k27', 'plus a half') + 0.6,
            at('h7', 'one total nudge') + 0.8, at('i2', 'rewind') + 1.2, at('k30', 'minus zero point four two') + 1.0, at('k31', 'zero blame') + 0.5,
            at('i6', 'then the relu') + 0.5, at('j1', 'send it') + 0.5, at('j2', 'every test point') + 0.6, T['k36'][1]]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=418, bpm=96),
            audition_args=('TEACHER', TEACHER_CANDIDATES))
