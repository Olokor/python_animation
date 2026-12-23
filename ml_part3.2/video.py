"""
MACHINE LEARNING, PART 3 (REMAKE): HOW A NEURAL NETWORK WORKS (The Code Artist)
FINGERPRINT: seed 90417 | entry: one neuron at a party | lens: the learner (the robot does the maths) |
structure: concept -> board -> code, eight times | comparison worlds: a party invite, a nightclub bouncer, a football replay |
skit: the Model (robot, tries things at the board) + the teacher (guides, corrects, high-fives) | running gag: "Am I conscious yet?"

Teaching first, very little history. Every number on screen comes from the numpy code in this file.

Usage:
  python video.py audition  -> sample teacher voices into ./audition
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
    'TEACHER': ('en-US-EmmaNeural', '+10%', '+2Hz'),
}
TEACHER_CANDIDATES = [('en-US-EmmaNeural', '+10%', '+2Hz'), ('en-US-AvaNeural', '+10%', '+2Hz'),
                      ('en-US-AriaNeural', '+8%', '+0Hz'), ('en-US-JennyNeural', '+10%', '+3Hz'),
                      ('en-GB-LibbyNeural', '+8%', '+0Hz'), ('en-AU-NatashaNeural', '+8%', '+0Hz')]

# ------------------------------------------------------------------ the real maths shown in the video
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier

sigmoid = lambda z: 1 / (1 + np.exp(-z))

# 1) one neuron at a party
PX, PW, PB = np.array([1, 1]), np.array([3, -2]), -0.5
PZ = float(PX @ PW + PB)

# 2) one sigmoid neuron learning AND
AX = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float); AY = np.array([0, 0, 0, 1])
AND_SNAP = {}
_w = np.zeros(2); _b = 0.0
for ep in range(1001):
    _p = sigmoid(AX @ _w + _b)
    if ep in (0, 10, 100, 1000): AND_SNAP[ep] = (_w.copy(), _b, _p.copy())
    _e = _p - AY; _w -= 1.0 * AX.T @ _e / 4; _b -= 1.0 * _e.mean()

# 3) two layers with no bend collapse into one
CW1 = np.array([[2, -1], [1, 3]]); CW2 = np.array([[1], [2]]); CX = np.array([1, 2])
C_TWO = int(((CX @ CW1) @ CW2)[0]); C_ONE = int((CX @ (CW1 @ CW2))[0])


def train(X, y, hidden=8, epochs=3000, lr=0.5, seed=0, snaps=()):
    rng = np.random.default_rng(seed)
    W1 = rng.normal(0, 1, (2, hidden)); b1 = np.zeros(hidden)
    W2 = rng.normal(0, 1, (hidden, 1)); b2 = np.zeros(1)
    y = y.reshape(-1, 1); hist = []; keep = {}
    for ep in range(epochs + 1):
        h = np.tanh(X @ W1 + b1)
        p = sigmoid(h @ W2 + b2)
        hist.append(float(-np.mean(y * np.log(p + 1e-9) + (1 - y) * np.log(1 - p + 1e-9))))
        if ep in snaps: keep[ep] = (W1.copy(), b1.copy(), W2.copy(), b2.copy())
        d2 = (p - y) / len(X)
        d1 = (d2 @ W2.T) * (1 - h ** 2)
        W2 -= lr * h.T @ d2; b2 -= lr * d2.sum(0); W1 -= lr * X.T @ d1; b1 -= lr * d1.sum(0)
    return (W1, b1, W2, b2), hist, keep


def predict(P, X):
    W1, b1, W2, b2 = P
    return sigmoid(np.tanh(X @ W1 + b1) @ W2 + b2).ravel()


def grid(f, xr, yr, nx=64, ny=40):
    gx = np.linspace(xr[0], xr[1], nx); gy = np.linspace(yr[1], yr[0], ny)
    return f(np.array([[x, y] for y in gy for x in gx])).reshape(ny, nx)


# 4) XOR with a hidden layer (no = -1, yes = +1)
XX = np.array([[-1, -1], [-1, 1], [1, -1], [1, 1]], float); XY = np.array([0, 1, 1, 0])
XOR_P, _, _ = train(XX, XY, hidden=2, epochs=3000, lr=1.0, seed=2)
XW1, Xb1, XW2, Xb2 = XOR_P
XH = np.tanh(XX @ XW1 + Xb1); XOUT = predict(XOR_P, XX)
XRN = (-1.6, 1.6)
XOR_GRID = grid(lambda g: predict(XOR_P, g), XRN, XRN, 48, 48)

# 5) one backprop step on the untrained XOR network, input (yes, no), answer 1
_r = np.random.default_rng(2); BW1 = _r.normal(0, 1, (2, 2)); BW2 = _r.normal(0, 1, (2, 1))
BX = np.array([1., -1.]); BH = np.tanh(BX @ BW1); BP = float(sigmoid(BH @ BW2)[0])
BD2 = BP - 1.0; BD1 = BD2 * BW2.ravel() * (1 - BH ** 2)

# 6) two moons
X, Y = make_moons(n_samples=300, noise=0.32, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, random_state=1)
SNAPS = [0, 10, 100, 3000]
NN, LOSS, KEEP = train(Xtr, ytr, hidden=8, epochs=3000, lr=0.5, seed=1, snaps=SNAPS)
XR, YR = (-1.7, 2.7), (-1.45, 1.75)
SNAP_GRIDS = {ep: grid(lambda g, P=KEEP[ep]: predict(P, g), XR, YR) for ep in SNAPS}
NN_TEST = float(((predict(NN, Xte) > 0.5) == yte).mean())
KNN_TEST = KNeighborsClassifier(5).fit(Xtr, ytr).score(Xte, yte)
RF_TEST = RandomForestClassifier(200, random_state=0).fit(Xtr, ytr).score(Xte, yte)
pct = lambda v: '%d%%' % round(v * 100)
f2 = lambda v: ('%.2f' % v)

# ------------------------------------------------------------------ script
L = [
    ('ch1', 'CARD', 'One Neuron', None, 0),
    ('a1', 'NAR', "In 1958, a newspaper said a new learning machine would one day walk, talk, and be conscious of its existence. Inside was a single artificial neuron. So what does one neuron actually do?",
     "In nineteen fifty eight, a newspaper said a new learning machine would one day walk, talk, and be conscious of its existence. Inside was a single artificial neuron. So what does one neuron actually do?", 0.3),
    ('k1', 'MODEL', "I would like to be conscious, please.", None, 0.2),
    ('k2', 'TEACHER', "Let's start with one neuron. Come to the board!", None, 0.3),
    ('a2', 'TEACHER', "A neuron takes numbers in. Will your best friend be at the party? Yes, that's a one. Is it raining? Also a one.", None, 0.2),
    ('k3', 'MODEL', "Two ones. Got it.", None, 0.2),
    ('a3', 'TEACHER', "Each input gets a weight, how much it matters to you. Friend, plus three. Rain, minus two. Now multiply and add.", None, 0.2),
    ('k4', 'MODEL', "Three times one, plus minus two times one. That's one!", None, 0.2),
    ('a4', 'TEACHER', "Now add the bias, your mood about parties in general. Minus a half.", None, 0.2),
    ('k5', 'MODEL', "One minus a half. Zero point five.", None, 0.2),
    ('a5', 'TEACHER', "Above zero, so the neuron fires. You go!", None, 0.2),
    ('k6', 'MODEL', "I'm going to a party!", None, 0.5),
    ('a6', 'NAR', "In code, the whole neuron is one line. x holds the inputs. w holds the weights. The at sign multiplies each pair and adds them up. Add the bias, and check if it's above zero. Zero point five. True. Go.", None, 0.6),

    ('ch2', 'CARD', 'How a Neuron Learns', None, 0),
    ('k7', 'MODEL', "But who chose plus three and minus two?", None, 0.2),
    ('b1', 'TEACHER', "In real life, nobody. The neuron learns them. Watch.", None, 0.3),
    ('b2', 'NAR', "A simple job. Say yes only when both inputs are yes. That's called AND. Start every weight at zero. Then swap the hard yes or no for a smooth squash called the sigmoid, so the output is a probability between zero and one.", None, 0.3),
    ('b3', 'NAR', "With zero weights, it says fifty percent to everything. It knows nothing yet.", None, 0.2),
    ('k8', 'MODEL', "Fifty percent. I'm keeping my options open.", None, 0.3),
    ('b4', 'NAR', "Each round, measure how wrong every guess is: the guess minus the answer. Then move each weight a little against its share of that error. That's gradient descent from part one, on a single neuron.", None, 0.3),
    ('b5', 'NAR', "After ten rounds, both weights are about a half. After a hundred, about three. After a thousand, seven point four, with a bias of minus eleven. Now it says ninety seven percent for yes and yes, and two percent or less for the rest.", None, 0.3),
    ('k9', 'TEACHER', "See? It found its own weights.", None, 0.2),
    ('k10', 'MODEL', "I did that? I did that!", None, 0.3),
    ('b6', 'NAR', "Here is the learning loop. Line one makes the guesses. Line two measures the error. Lines three and four nudge the weights and the bias. Repeat a thousand times.", None, 0.6),

    ('ch3', 'CARD', 'The Wall', None, 0),
    ('c1', 'TEACHER', "New rule. You go only if exactly one of your two friends goes.", None, 0.2),
    ('k11', 'MODEL', "Why not both?", None, 0.2),
    ('c2', 'TEACHER', "They just broke up.", None, 0.2),
    ('k12', 'MODEL', "Oh. Awkward.", None, 0.3),
    ('c3', 'NAR', "On a grid, the two go cases sit in opposite corners. One neuron can only draw one straight line, and no straight line puts both go corners on the same side. This rule is called XOR. Train a single neuron on it, and it gets stuck at fifty percent.",
     "On a grid, the two go cases sit in opposite corners. One neuron can only draw one straight line, and no straight line puts both go corners on the same side. This rule is called ex or. Train a single neuron on it, and it gets stuck at fifty percent.", 0.2),
    ('k13', 'MODEL', "Let me try. This way. No, this way! Every single line!", None, 0.3),
    ('c4', 'NAR', "In 1969, a famous book proved this limit, and money for neural networks dried up for years. People called it the AI winter.",
     "In nineteen sixty nine, a famous book proved this limit, and money for neural networks dried up for years. People called it the A I winter.", 0.2),
    ('k14', 'MODEL', "Why is it snowing in here?", None, 0.2),
    ('k15', 'TEACHER', "Don't worry. The fix is simple. Add a layer!", None, 0.6),

    ('ch4', 'CARD', 'Add a Layer', None, 0),
    ('d1', 'TEACHER', "Put two neurons in the middle. That's a hidden layer. Each one draws its own line, and a third neuron combines them.", None, 0.3),
    ('d2', 'NAR', "We trained exactly that on the four party cases. Here are its real numbers. We write no as minus one, and yes as plus one.", None, 0.3),
    ('d3', 'NAR', "Hidden neuron one switches on when at least one friend goes. Hidden neuron two stays on unless both of them go.", None, 0.3),
    ('d4', 'NAR', "The output fires only when both hidden neurons are on. At least one, but not both. That's XOR.",
     "The output fires only when both hidden neurons are on. At least one, but not both. That's ex or.", 0.2),
    ('k16', 'MODEL', "So they split the job!", None, 0.2),
    ('k17', 'TEACHER', "Exactly. Each hidden neuron learned one simple idea, all by itself.", None, 0.3),
    ('d5', 'NAR', "Here's the forward pass in code, for friend A yes, friend B no. Line two runs the hidden layer: both neurons land at zero point nine eight. Line three runs the output: one hundred percent. Go.", None, 0.6),

    ('ch5', 'CARD', 'Why Every Layer Needs a Bend', None, 0),
    ('k18', 'MODEL', "Why the tanh? Can't we just multiply and add?", None, 0.2),
    ('e1', 'TEACHER', "Try it. Two layers, no bend.", None, 0.2),
    ('e2', 'NAR', "Push the input through the first weights, then the second, and you get fourteen. Now multiply the two weight matrices together first, and use them as one layer. Also fourteen. Without a bend, any stack of layers is just one straight line in disguise.", None, 0.3),
    ('e3', 'TEACHER', "So every layer needs a bend. A popular one is ReLU. It works like a nightclub bouncer.",
     "So every layer needs a bend. A popular one is relu. It works like a nightclub bouncer.", 0.2),
    ('k19', 'MODEL', "Negative numbers?", None, 0.2),
    ('e4', 'TEACHER', "Stay outside, as zero.", None, 0.2),
    ('k20', 'MODEL', "Positive numbers?", None, 0.2),
    ('e5', 'TEACHER', "Walk straight in, unchanged.", None, 0.2),
    ('k21', 'MODEL', "Then I'm the bouncer now.", None, 0.6),

    ('ch6', 'CARD', 'Who Gets the Blame?', None, 0),
    ('k22', 'MODEL', "How does a hidden neuron know it messed up? It never sees the answer.", None, 0.2),
    ('f1', 'TEACHER', "Like a football team after a goal. The coach rewinds the video and shares out the blame, starting with the last touch.", None, 0.3),
    ('k23', 'MODEL', "Why am I the goalkeeper?", None, 0.3),
    ('f2', 'NAR', "That's backpropagation, and it uses the chain rule. Take the untrained network, with one friend going. It says eighty nine percent. The answer is one. The blame at the output is the guess minus the answer: minus zero point one one.", None, 0.3),
    ('f3', 'NAR', "Each hidden neuron gets blame in proportion to its weight into the output, scaled by how much its bend can still move. Neuron one gets minus zero point one four. Neuron two is already near its limit, so it gets almost none.", None, 0.2),
    ('k24', 'MODEL', "Neuron two is off the hook!", None, 0.2),
    ('k25', 'TEACHER', "This round, yes. Every round, the blame is shared again.", None, 0.3),
    ('f4', 'NAR', "In code, two lines pass the blame back, and two lines nudge the weights. Repeat thousands of times, and the hidden neurons end up learning useful features on their own.", None, 0.6),

    ('ch7', 'CARD', 'Watch It Learn', None, 0),
    ('g1', 'NAR', "Now the two moons from part two. Eight hidden neurons, random start.", None, 0.2),
    ('k26', 'MODEL', "Round zero. It's just guessing!", None, 0.2),
    ('g2', 'NAR', "Ten rounds, a tilt. A hundred, it starts to bend. By three thousand, it curls between the moons, and the loss falls from zero point eight to zero point two.", None, 0.2),
    ('k27', 'TEACHER', "And look inside. Eight hidden neurons, eight lines. Together they carve the curve.", None, 0.3),
    ('g3', 'NAR', "Test score: eighty nine percent.", None, 0.2),
    ('k28', 'MODEL', "But the forest got ninety. The neighbours got ninety one!", None, 0.2),
    ('k29', 'TEACHER', "Right! On two columns of numbers, a neural network is a rocket to buy bread.", None, 0.2),
    ('k30', 'MODEL', "So when do I need the rocket?", None, 0.2),
    ('g4', 'TEACHER', "Pixels, sound and words. Data where nobody can pick the features by hand.", None, 0.6),

    ('ch8', 'CARD', 'Rocket or Bicycle?', None, 0),
    ('h1', 'NAR', "So, for your next project: reach for a neural network first, or try a simple forest and only upgrade when it falls short?", None, 0.4),
    ('h2', 'NAR', "In part four: networks that see. How a sliding filter turns pixels into features.", None, 0.3),
    ('k31', 'MODEL', "Am I conscious yet?", None, 0.2),
    ('k32', 'TEACHER', "No. But you just learned XOR!", "No. But you just learned ex or!", 0.2),
    ('k33', 'MODEL', "I'll take it.", None, 2.0),
]

SH = Show(HERE, L, VOICES, 'ml_part3.mp4', part_label='MACHINE LEARNING  |  PART 3')
at, T, SPK = SH.at, SH.T, SH.SPK
teacher, model = teacher_fn(SH), model_fn(SH)
sfx = SH.sfx
speaking = SH.speaking


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


# ------------------------------------------------------------------ props and the interacting cast
def pointer(c, hx, hy):
    line(c, hx, hy, hx + 150, hy - 120, 8, rgb('#6b4a2e')); c.arc(hx + 150, hy - 120, 7, 0, 2 * math.pi); fill(c, (1, 1, 1))


def chalk_stick(c, hx, hy):
    rr(c, hx - 6, hy - 26, 12, 30, 4); fs(c, (1, 1, 1), 3)


def umbrella(c, x, y):
    line(c, x, y, x, y - 150, 6)
    c.move_to(x - 90, y - 150); c.curve_to(x - 80, y - 240, x + 80, y - 240, x + 90, y - 150); c.close_path(); fs(c, rgb('#c8312c'), 4)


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


# Where the robot stands: walks to the board for "board" spans, back home otherwise
AT_BOARD = []       # (t0, t1) filled after the script timeline exists
HIGH5 = []          # times of high fives


def robot_x(tg):
    x = 1780.0
    for a, b in AT_BOARD:
        k = min(smooth((tg - a) / 0.8), 1 - smooth((tg - b) / 0.8))
        x = lerp(x, 1330.0, max(0.0, k))
    return x


def walking(tg):
    return any(abs(tg - a) < 0.8 or abs(tg - b) < 0.8 for a, b in AT_BOARD)


def cast(c, tg, robot_kw=None, teacher_kw=None, teach_x=1520):
    """teacher and robot together, with pointer, chalk, high fives"""
    rx = robot_x(tg)
    at_board = rx < 1500
    h5 = [h for h in HIGH5 if -0.5 < tg - h < 0.9]
    tk = dict(flip=True, prop=pointer if (speaking('TEACHER', tg) and not h5) else None)
    rk = dict(flip=True, walk=1.0 if walking(tg) else 0.0)
    if at_board:
        tx = 1790; tk['flip'] = True
        rk['armR'] = 2.2 + 0.2 * math.sin(tg * 6) if speaking('MODEL', tg) else 1.0
        rk['prop'] = chalk_stick
    else:
        tx = teach_x
    if h5:
        tk['armL'] = 2.7; rk['armL'] = 2.7; tk['prop'] = None
    tk.update(teacher_kw or {}); rk.update(robot_kw or {})
    teacher(c, tx, 1020, 1.0, **tk)
    model(c, rx, 1020, 0.95, **rk)
    for h in h5:
        burst_stars(c, (tx + rx) / 2, 640, (tg - h) / 0.8)


# ------------------------------------------------------------------ board segments
SRC_NEURON = ("import numpy as np\n"
              "x = np.array([1, 1])     # friend going, raining\n"
              "w = np.array([3, -2])    # how much each one matters\n"
              "b = -0.5                 # mood about parties\n"
              "z = x @ w + b            # multiply, add, add bias\n"
              "print(z, z > 0)")
SRC_LEARN = ("p = 1 / (1 + np.exp(-(X @ w + b)))   # 1. guesses (sigmoid)\n"
             "error = p - y                        # 2. how wrong\n"
             "w -= lr * X.T @ error / len(X)       # 3. nudge weights\n"
             "b -= lr * error.mean()               # 4. nudge bias")
SRC_FWD = ("x = np.array([1, -1])          # friend A yes, friend B no\n"
           "h = np.tanh(x @ W1 + b1)       # hidden layer (2 neurons)\n"
           "p = sigmoid(h @ W2 + b2)       # output neuron\n"
           "print(h.round(2), p.round(2))")
SRC_FLAT = ("W1 = np.array([[2, -1], [1, 3]])\n"
            "W2 = np.array([[1], [2]])\n"
            "x  = np.array([1, 2])\n"
            "print((x @ W1) @ W2)    # two layers, no bend\n"
            "print(x @ (W1 @ W2))    # one merged layer")
SRC_BACK = ("d2 = p - y                         # blame at the output\n"
            "d1 = (d2 @ W2.T) * (1 - h ** 2)    # blame passed back\n"
            "W2 -= lr * h.T @ d2                # nudge output weights\n"
            "W1 -= lr * X.T @ d1                # nudge hidden weights")

BOARD = (160, 130, 1380, 705)


def code_on_board(c, tg, src, t0, t1, out, t_out, hl, size=34):
    code_panel(c, 175, 135, 1205, 565, src, t0, t1, tg, size=size, out_lines=out, t_out=t_out, hl=hl)


def seg_intro(c, tg):
    k = appear(tg, T['a1'][0] + 0.3)
    document(c, 560, 380, 720, 420, 'NEW NAVY DEVICE', ['LEARNS BY DOING', '"...walk, talk, see, write..."', 'July 8, 1958'], rot=-0.03)
    c.arc(1110, 420, 90, 0, 2 * math.pi); fs(c, YEL, 5, appear(tg, at('a1', 'single artificial')))
    chalk(c, '1 neuron', 1110, 560, 48, appear(tg, at('a1', 'single artificial')), YEL)


def seg_neuron(c, tg):
    ins = [('best friend going', '1', '+3', T['a2'][0], at('a3', 'friend, plus')), ('raining', '1', '-2', at('a2', 'raining'), at('a3', 'rain, minus'))]
    for k, (nm, v, w, t0, tw) in enumerate(ins):
        y = 250 + k * 210; a = appear(tg, t0)
        rr(c, 190, y - 50, 300, 100, 14); fs(c, rgb('#2c4a3a'), 3, a); chalk(c, nm, 340, y - 6, 34, a, CH, maxw=270)
        chalk(c, '= ' + v, 340, y + 36, 40, appear(tg, at('a2', 'yes') if k == 0 else at('a2', 'also')), YEL)
        kw = appear(tg, tw)
        line(c, 490, y, 490 + 290 * kw, 360, 6, YEL if w[0] == '+' else RED, kw)
        chalk(c, 'x ' + w, 620, y + (44 if k else -26), 52, kw, YEL if w[0] == '+' else RED)
    ks = appear(tg, at('a3', 'multiply'))
    c.arc(850, 360, 75, 0, 2 * math.pi); fs(c, rgb('#2c4a3a'), 4, ks); chalk(c, 'SUM', 850, 376, 44, ks)
    chalk(c, 'bias -0.5', 850, 500, 42, appear(tg, at('a4', 'minus a half')), CYAN)
    kf = appear(tg, at('a5', 'above zero'))
    line(c, 925, 360, 1000, 360, 6, CH, kf); rr(c, 1000, 315, 130, 90, 14); fs(c, rgb('#2c4a3a'), 3, kf); chalk(c, '> 0 ?', 1065, 375, 42, kf)
    label_tag(c, 1230, 260, 'GO!', back((tg - at('a5', 'you go')) / 0.45), size=72, rot=0.1)
    chalk(c, '3x1 + (-2)x1 = 1', 520, 640, 50, appear(tg, at('k4', 'three times')), YEL)
    chalk(c, '1 - 0.5 = 0.5', 980, 640, 50, appear(tg, at('k5', 'one minus')), YEL)


def seg_and(c, tg):
    eps = [(0, T['b3'][0]), (10, at('b5', 'after ten')), (100, at('b5', 'after a hundred')), (1000, at('b5', 'after a thousand'))]
    ep = 0
    for e_, t_ in eps:
        if tg >= t_: ep = e_
    w, b, p = AND_SNAP[ep]
    ka = appear(tg, at('b2', 'say yes'))
    chalk(c, 'AND', 300, 190, 60, ka, YEL)
    for r_, (inp, yy) in enumerate(zip(AX.astype(int), AY)):
        y = 270 + r_ * 100; a = appear(tg, at('b2', 'say yes') + r_ * 0.2)
        chalk(c, '%d  %d' % tuple(inp), 260, y + 14, 44, a); chalk(c, '-> %d' % yy, 380, y + 14, 44, a, RIPE if yy else UNRIPE)
        if tg > T['b3'][0]:
            c.rectangle(480, y - 22, 360, 44); c.set_source_rgba(*CH, 0.5); c.set_line_width(2); c.stroke()
            c.rectangle(480, y - 22, 360 * p[r_], 44); fill(c, RIPE if yy else UNRIPE, 0.9)
            chalk(c, pct(p[r_]), 900, y + 14, 40)
    chalk(c, 'sigmoid squash -> probability', 670, 680, 40, appear(tg, at('b2', 'sigmoid')), CYAN, maxw=700)
    if tg > T['b4'][0]:
        chalk(c, 'round', 1080, 230, 38); chalk(c, 'w1', 1180, 230, 38); chalk(c, 'w2', 1250, 230, 38); chalk(c, 'b', 1320, 230, 38)
        for j, (e_, t_) in enumerate(eps):
            if tg < max(t_, T['b4'][0]): continue
            ww, bb, _ = AND_SNAP[e_]
            col = YEL if e_ == ep else CH
            chalk(c, str(e_), 1080, 300 + j * 70, 38, 1, col); chalk(c, '%.1f' % ww[0], 1180, 300 + j * 70, 38, 1, col)
            chalk(c, '%.1f' % ww[1], 1250, 300 + j * 70, 38, 1, col); chalk(c, '%.1f' % bb, 1320, 300 + j * 70, 38, 1, col)
        chalk(c, 'error = guess - answer', 1200, 620, 38, appear(tg, at('b4', 'the guess minus')), RED, maxw=330)


def seg_xor(c, tg):
    P = Plot(240, 180, 720, 660, XRN, XRN)
    axes(c, P, 1.0)
    chalk(c, 'friend A', 680, 700, 32); chalk(c, 'friend B', 240, 160, 32, 1, CH, 'l')
    for (x, y), lab in zip(XX, XY):
        a = appear(tg, at('c3', 'on a grid') + (0 if lab else 0.4))
        c.arc(P.X(x), P.Y(y), 34 * back(a) + 0.01, 0, 2 * math.pi); fs(c, RIPE if lab else UNRIPE, 4, a)
        chalk(c, 'GO' if lab else 'STAY', P.X(x), P.Y(y) + 10, 28, a, INK)
    if T['c1'][0] < tg < T['c3'][0]:
        broken = appear(tg, at('c2', 'broke up'))
        chalk(c, 'exactly one friend -> GO', 1050, 260, 48, appear(tg, T['c1'][0] + 0.5), YEL, maxw=560)
        for side in (-1, 1):
            c.save(); c.translate(1050 + side * (14 + 30 * broken), 460)
            c.move_to(0, -20); c.curve_to(side * 10, -60, side * 70, -50, side * 60, 0); c.line_to(0, 60); c.close_path(); fs(c, rgb('#e84a5f'), 4)
            c.restore()
    if tg > at('c3', 'one neuron can'):
        k = tg - at('c3', 'one neuron can'); fast = 3.0 if during('k13') else 1.0
        ang = k * 1.6 * fast; cx_, cy_ = 0.4 * math.sin(k * 1.3 * fast), 0.4 * math.cos(k * 1.1 * fast)
        if tg > at('c3', 'stuck') and not during('k13'): ang, cx_, cy_ = 0.6, 0.0, 0.0
        dx, dy = math.cos(ang), math.sin(ang)
        line(c, P.X(cx_ - dx * 3), P.Y(cy_ - dy * 3), P.X(cx_ + dx * 3), P.Y(cy_ + dy * 3), 6, CYAN)
        chalk(c, 'XOR', 1050, 260, 80, appear(tg, at('c3', 'ex or')), YEL)
        stamp(c, 1050, 470, '50%', (tg - at('c3', 'stuck')) / 0.25, size=120)
    if tg > T['c4'][0]:
        label_tag(c, 1050, 640, 'AI WINTER', back((tg - at('c4', 'winter')) / 0.45), col='#9ad1d4', size=56, rot=0)


def seg_layer(c, tg):
    nodes = {'A': (260, 290), 'B': (260, 520), 'h1': (520, 260), 'h2': (520, 550), 'out': (790, 405)}
    kd = appear(tg, T['d1'][0] + 0.5, 0.6)
    for a_, b_ in (('A', 'h1'), ('A', 'h2'), ('B', 'h1'), ('B', 'h2'), ('h1', 'out'), ('h2', 'out')):
        line(c, *nodes[a_], *nodes[b_], 4, CH, 0.7 * kd)
    show_vals = tg > at('d5', 'line two') and tg < T['ch5'][0]
    vals = {'A': '+1', 'B': '-1', 'h1': f2(XH[2][0]), 'h2': f2(XH[2][1]), 'out': '%.0f%%' % (XOUT[2] * 100)}
    for nm, (x, y) in nodes.items():
        col = YEL if nm[0] == 'h' else (CYAN if nm in 'AB' else RIPE)
        c.arc(x, y, 46, 0, 2 * math.pi); fs(c, col, 4, kd)
        chalk(c, vals[nm] if show_vals and (nm in 'AB' or nm[0] == 'h' and tg > at('d5', 'both neurons') or nm == 'out' and tg > at('d5', 'one hundred')) else nm, x, y + 12, 30, kd, INK)
    chalk(c, 'at least one', 520, 180, 36, appear(tg, at('d3', 'at least one')), YEL)
    chalk(c, 'not both', 520, 645, 36, appear(tg, at('d3', 'unless both')), YEL)
    chalk(c, 'both on = XOR', 790, 510, 36, appear(tg, at('d4', 'both hidden')), RIPE)
    if T['d2'][0] < tg < T['d5'][0]:
        P = Plot(900, 170, 1360, 630, XRN, XRN)
        axes(c, P, 1.0)
        decision_map(c, P, XOR_GRID, clamp((tg - at('d4', 'the output')) / 1.0), 0.35)
        for j, t0 in ((0, at('d3', 'hidden neuron one')), (1, at('d3', 'hidden neuron two'))):
            kk = appear(tg, t0, 0.6)
            if kk <= 0: continue
            w, b = XW1[:, j], Xb1[j]
            xs = np.array(XRN); ys = -(w[0] * xs + b) / w[1]
            c.save(); c.rectangle(*P.b[:2], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.clip()
            line(c, P.X(xs[0]), P.Y(ys[0]), lerp(P.X(xs[0]), P.X(xs[1]), kk), lerp(P.Y(ys[0]), P.Y(ys[1]), kk), 6, YEL)
            c.restore()
        for (x, y), lab in zip(XX, XY): c.arc(P.X(x), P.Y(y), 20, 0, 2 * math.pi); fs(c, RIPE if lab else UNRIPE, 4)
        chalk(c, 'no = -1, yes = +1', 1130, 680, 34, appear(tg, at('d2', 'we write')), CH)


def seg_flat(c, tg):
    if tg < T['e3'][0]:
        t0 = T['e1'][0] + 0.2
        code_on_board(c, tg, SRC_FLAT, t0, t0 + 3.0, ['[%d]' % C_TWO, '[%d]' % C_ONE], at('e2', 'and you get'),
                      [(3, at('e2', 'push the input'), at('e2', 'now multiply')), (4, at('e2', 'now multiply'), at('e2', 'without a bend'))], size=36)
        label_tag(c, 1150, 560, 'SAME!', back((tg - at('e2', 'also fourteen')) / 0.45), size=72, rot=0.08)
        return
    P = Plot(230, 230, 760, 620, (-3, 3), (-1, 3))
    axes(c, P, 1.0)
    kr = clamp((tg - at('e3', 'relu')) / 1.2)
    if kr > 0:
        xs = np.linspace(-3, -3 + 6 * kr, 40)
        c.move_to(P.X(xs[0]), P.Y(max(0, xs[0])))
        for x in xs[1:]: c.line_to(P.X(x), P.Y(max(0, x)))
        c.set_source_rgb(*YEL); c.set_line_width(7); c.stroke()
    chalk(c, 'ReLU(z) = max(0, z)', 500, 200, 50, appear(tg, at('e3', 'relu')), YEL)
    chalk(c, 'negatives -> 0', 1050, 330, 48, appear(tg, T['e4'][0]), RED)
    chalk(c, 'positives pass', 1050, 430, 48, appear(tg, T['e5'][0]), (0.5, 1, 0.6))
    kb = appear(tg, T['e4'][0])
    if kb > 0:
        line(c, P.X(0) - 8, P.Y(0), P.X(0) - 8, P.Y(0) - 120 * kb, 8, rgb('#c9a227'))
        c.arc(P.X(0) - 8, P.Y(0) - 120 * kb, 12, 0, 2 * math.pi); fill(c, rgb('#c9a227'))
    chalk(c, 'np.maximum(0, z)', 1050, 560, 42, appear(tg, T['e5'][1]), CYAN)


def seg_blame(c, tg):
    if tg > T['f4'][0] - 0.2:
        t0 = T['f4'][0]
        code_on_board(c, tg, SRC_BACK, t0, t0 + 3.0, [], None,
                      [(0, at('f4', 'two lines pass'), at('f4', 'and two lines')), (1, at('f4', 'two lines pass') + 0.4, at('f4', 'and two lines')),
                       (2, at('f4', 'and two lines'), at('f4', 'repeat')), (3, at('f4', 'and two lines') + 0.4, at('f4', 'repeat'))], size=36)
        return
    nodes = {'A': (260, 290, '+1'), 'B': (260, 520, '-1'), 'h1': (560, 290, f2(BH[0])), 'h2': (560, 520, f2(BH[1])), 'out': (870, 405, '%d%%' % round(BP * 100))}
    for a_, b_ in (('A', 'h1'), ('A', 'h2'), ('B', 'h1'), ('B', 'h2'), ('h1', 'out'), ('h2', 'out')):
        line(c, *nodes[a_][:2], *nodes[b_][:2], 4, CH, 0.6)
    for nm, (x, y, v) in nodes.items():
        c.arc(x, y, 50, 0, 2 * math.pi); fs(c, YEL if nm[0] == 'h' else (CYAN if nm in 'AB' else RIPE), 4)
        chalk(c, v if tg > T['f2'][0] else nm, x, y + 12, 30, 1, INK)
    chalk(c, 'answer: 1', 1100, 330, 46, appear(tg, at('f2', 'the answer is')), CH)
    kb = appear(tg, at('f2', 'the blame at'))
    if kb > 0:
        chalk(c, 'blame = %.2f - 1 = %.2f' % (BP, BD2), 1110, 470, 42, kb, RED, maxw=420)
        c.arc(870, 405, 66, 0, 2 * math.pi); c.set_source_rgba(*RED, kb); c.set_line_width(6); c.stroke()
    for j, (t0, y) in enumerate(((at('f3', 'neuron one gets'), 290), (at('f3', 'neuron two'), 520))):
        k = appear(tg, t0)
        if k <= 0: continue
        line(c, 800, 405, lerp(800, 630, k), lerp(405, y, k), 8, RED)
        chalk(c, '%.2f' % BD1[j], 640, y - 70 if j == 0 else y + 100, 44, k, RED)
    chalk(c, 'chain rule', 1100, 220, 52, appear(tg, at('f2', 'chain rule')), YEL)
    chalk(c, 'near its limit', 560, 690, 36, appear(tg, at('f3', 'near its limit')), CYAN)


def seg_learn(c, tg):
    P = Plot(210, 160, 900, 670, XR, YR)
    if tg < T['g4'][0]:
        axes(c, P, 1.0, 'softness', 'colour')
        eps = [(0, T['g1'][0] + 1.5), (10, at('g2', 'ten rounds')), (100, at('g2', 'a hundred')), (3000, at('g2', 'by three thousand'))]
        ep = 0
        for e_, t_ in eps:
            if tg >= t_: ep = e_
        if tg > eps[0][1]: decision_map(c, P, SNAP_GRIDS[ep], 1.0, 0.36)
        dots(c, P, Xtr, ytr, tg, T['g1'][0], 1.0, r=6)
        if tg > eps[0][1]: chalk(c, 'round %d' % ep, 1150, 220, 60, 1, YEL)
        Pl = Plot(960, 300, 1360, 560, (0, 3000), (0, 0.9))
        kl = clamp((tg - eps[1][1]) / max(0.1, at('g2', 'and the loss') + 1.5 - eps[1][1]))
        if kl > 0 and tg < T['k27'][0]:
            axes(c, Pl, 1.0); chalk(c, 'loss', 990, 290, 34)
            n = max(2, int(3000 * kl))
            c.move_to(Pl.X(0), Pl.Y(LOSS[0]))
            for e_ in range(0, n, 25): c.line_to(Pl.X(e_), Pl.Y(LOSS[e_]))
            c.set_source_rgb(*RED); c.set_line_width(5); c.stroke()
            chalk(c, '%.2f' % LOSS[min(n, 3000)], 1300, 620, 40, 1, RED)
        if tg > T['k27'][0]:
            W1, b1, _, _ = NN
            for j in range(W1.shape[1]):
                kk = appear(tg, at('k27', 'eight hidden') + j * 0.2, 0.5)
                if kk <= 0: continue
                w, b = W1[:, j], b1[j]
                if abs(w[1]) > abs(w[0]): xs = np.array(XR); ys = -(w[0] * xs + b) / w[1]
                else: ys = np.array(YR); xs = -(w[1] * ys + b) / w[0]
                c.save(); c.rectangle(*P.b[:2], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.clip()
                line(c, P.X(xs[0]), P.Y(ys[0]), lerp(P.X(xs[0]), P.X(xs[1]), kk), lerp(P.Y(ys[0]), P.Y(ys[1]), kk), 4, YEL, 0.9)
                c.restore()
            chalk(c, '8 neurons = 8 lines', 1150, 330, 46, appear(tg, at('k27', 'eight hidden')), YEL)
            label_tag(c, 1150, 470, 'TEST ' + pct(NN_TEST), back((tg - at('g3', 'eighty')) / 0.45), size=64, rot=0)
        if tg > T['k28'][0]:
            board_clear(c, 930, 520, 1390, 710)
            for k, (nm, v, col) in enumerate((('neighbours', KNN_TEST, CYAN), ('forest', RF_TEST, (0.5, 0.9, 0.5)), ('neural net', NN_TEST, YEL))):
                a = appear(tg, T['k28'][0] + k * 0.2)
                h = 140 * (v - 0.8) / 0.12 * a
                c.rectangle(980 + k * 140, 680 - h, 90, h); fs(c, col, 3)
                chalk(c, pct(v), 1025 + k * 140, 670 - h, 32, a); chalk(c, nm, 1025 + k * 140, 706, 24, a)
        return
    kp = appear(tg, at('g4', 'pixels'))
    rng = np.random.default_rng(1)
    for i in range(10):
        for j in range(10): c.rectangle(220 + i * 34, 220 + j * 34, 32 * kp, 32 * kp); fill(c, tuple(rng.uniform(0.2, 1, 3)), kp)
    chalk(c, 'pixels', 390, 610, 44, kp)
    ks = appear(tg, at('g4', 'sound'))
    if ks > 0:
        c.move_to(640, 390)
        for k in range(120): c.line_to(640 + k * 2.6, 390 - 70 * math.sin(k * 0.4) * math.sin(k * 0.05) * ks)
        c.set_source_rgb(*CYAN); c.set_line_width(4); c.stroke()
    chalk(c, 'sound', 800, 610, 44, ks)
    kw = appear(tg, at('g4', 'words'))
    for k, wd in enumerate(('the', 'cat', 'sat', 'on', 'it')):
        rr(c, 1020 + (k % 2) * 160, 230 + k * 70, 140, 56, 10); fs(c, YEL, 3, kw); chalk(c, wd, 1090 + (k % 2) * 160, 270 + k * 70, 36, kw, INK)


def seg_end(c, tg):
    if tg < T['h2'][0]:
        a = appear(tg, at('h1', 'neural network'))
        rocket_x = 470
        c.save(); c.translate(rocket_x, 430); c.scale(2.2, 2.2); c.restore()
        rocket(c, 470, 430, 2.2, a)
        chalk(c, 'neural network first?', 470, 650, 48, a, YEL)
        b = appear(tg, at('h1', 'simple forest'))
        for k in range(3):
            x = 950 + k * 140
            c.rectangle(x - 12, 480, 24, 90); fs(c, rgb('#6b4a2e'), 3, b)
            c.arc(x, 440, 60, 0, 2 * math.pi); fs(c, rgb('#3d7a3a'), 4, b)
        chalk(c, 'forest first?', 1090, 650, 48, b, CYAN)
        chalk(c, 'VS', 770, 430, 70, b, YEL)
        return
    rng = np.random.default_rng(3)
    for i in range(10):
        for j in range(8): c.rectangle(240 + i * 50, 220 + j * 50, 48, 48); fill(c, tuple(rng.uniform(0.2, 0.9, 3)))
    k = clamp((tg - at('h2', 'networks that see')) / 3.0)
    fx = 240 + int(k * 7) * 50; fy = 220 + int((k * 7 * 3) % 5) * 50
    c.rectangle(fx, fy, 150, 150); c.set_source_rgb(*YEL); c.set_line_width(7); c.stroke()
    chalk(c, 'PART 4: networks that see', 1060, 400, 56, appear(tg, at('h2', 'part four')), YEL, maxw=600)


def segment(tg):
    if tg < T['ch2'][0]:
        if tg < T['a2'][0] - 0.2: return seg_intro
        if tg < T['a6'][0] - 0.2: return seg_neuron
        return lambda c, tg: code_on_board(c, tg, SRC_NEURON, T['a6'][0], T['a6'][0] + 3.0, ['%.1f True' % PZ], at('a6', 'zero point five'),
                                           [(1, at('a6', 'x holds'), at('a6', 'w holds')), (2, at('a6', 'w holds'), at('a6', 'the at sign')),
                                            (4, at('a6', 'the at sign'), at('a6', 'zero point five'))])
    if tg < T['ch3'][0]:
        if tg < T['b6'][0] - 0.2: return seg_and
        return lambda c, tg: code_on_board(c, tg, SRC_LEARN, T['b6'][0], T['b6'][0] + 3.0, [], None,
                                           [(0, at('b6', 'line one'), at('b6', 'line two')), (1, at('b6', 'line two'), at('b6', 'lines three')),
                                            (2, at('b6', 'lines three'), at('b6', 'repeat')), (3, at('b6', 'lines three') + 0.4, at('b6', 'repeat'))])
    if tg < T['ch4'][0]: return seg_xor
    if tg < T['ch5'][0]:
        if tg < T['d5'][0] - 0.2: return seg_layer
        return lambda c, tg: code_on_board(c, tg, SRC_FWD, T['d5'][0], T['d5'][0] + 2.8,
                                           ['[%s %s] [%.0f.]' % (f2(XH[2][0]), f2(XH[2][1]), XOUT[2])], at('d5', 'both neurons'),
                                           [(0, at('d5', 'friend a'), at('d5', 'line two')), (1, at('d5', 'line two'), at('d5', 'line three')),
                                            (2, at('d5', 'line three'), T['d5'][1] + 0.3)], size=34)
    if tg < T['ch6'][0]: return seg_flat
    if tg < T['ch7'][0]: return seg_blame
    if tg < T['ch8'][0]: return seg_learn
    return seg_end


def board_content(c, tg): segment(tg)(c, tg)


# ------------------------------------------------------------------ scenes
def lesson(c, t, tg):
    snowing = T['c4'][0] < tg < T['ch4'][0]

    def people(c):
        rk = {}
        if during('k6', 0.6): rk['mood'] = 'happy'
        if T['k6'][0] < tg < T['a6'][0] + 1.0: party_hat(c, robot_x(tg) - 0, 1020 - 0.95 * 395, 1)
        if during('k8'): rk['mood'] = 'happy'
        if during('k10', 0.5): rk['mood'] = 'happy'
        if during('k11') or during('k12', 0.5): rk['mood'] = 'shocked' if during('k12', 0.5) else 'neutral'
        if during('k13'): rk.update(mood='angry', armL=0.3 + 1.5 * abs(math.sin(tg * 9)))
        if snowing: rk['frozen'] = clamp((tg - at('c4', 'winter')) / 1.2)
        if during('k16', 0.5): rk['mood'] = 'happy'
        if tg > at('k21', 'bouncer') - 0.2 and tg < T['ch6'][0]: rk['shades'] = True
        if during('k24', 0.5): rk['mood'] = 'happy'
        if during('k28'): rk['mood'] = 'shocked'
        if tg > at('k32', 'learned') and tg > T['ch8'][0]: rk['mood'] = 'happy'
        tk = {}
        if snowing: tk['hat'] = 'hood'
        cast(c, tg, rk, tk)
        if T['k29'][0] < tg < T['g4'][0]:
            fly = max(0, tg - at('k29', 'bread'))
            rocket(c, 1660, 900 - 700 * fly ** 2, 0.9, appear(tg, at('k29', 'rocket')))
            bread(c, 1600, 960, 0.8, appear(tg, at('k29', 'bread')))
        if tg > T['k33'][0] - 0.5: battery(c, robot_x(tg), 560, 0.45 if tg < T['k33'][0] else 1.0, 1.0, 0.9)
    classroom(c, tg, board_content, people)
    if snowing:
        cam(c, 1.0); snow(c, tg, 140, seed=8)
    if T['a1'][0] < tg < T['a2'][0]: SH.fade_label(c, 'NEW YORK TIMES, JULY 1958', T['a1'][0] + 0.3, 2.6)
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
    rr(c, 1440, 380, 420, 260, 4); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    for k in range(9): line(c, 1450 + k * 46, 390, 1450 + k * 46, 635, 2, (1, 1, 1), 0.4)
    t_goal = T['f1'][0] + 0.6; t_rew = at('f1', 'rewinds')
    path = [(300, 900), (760, 820), (1180, 760), (1690, 520)]
    if tg < t_rew: tb = clamp((tg - T['f1'][0]) / 0.9)
    else: tb = 1 - clamp((tg - t_rew) / 2.0)
    seg = min(2, int(tb * 3)); fr = tb * 3 - seg
    bx, by = lerp(path[seg][0], path[seg + 1][0], fr), lerp(path[seg][1], path[seg + 1][1], fr)
    c.arc(bx, by, 18, 0, 2 * math.pi); fs(c, (1, 1, 1), 4)
    for k, (nm, x, y, share, t0) in enumerate((('MIDFIELD', 320, 1000, 0.35, at('f1', 'starting with') + 1.2), ('DEFENDER', 780, 960, 0.6, at('f1', 'starting with') + 0.6))):
        person(c, x, y, 0.85, skin=('#e6b98f', '#8d5a3b')[k], shirt='#f2f2f2', style=('short', 'curly')[k], hair='#2a1d16', blink=blinking(tg, k))
        a = appear(tg, t0)
        if a > 0:
            c.rectangle(x - 100, y - 400, 200, 24); fs(c, (0.3, 0.3, 0.3), 3, a); c.rectangle(x - 100, y - 400, 200 * share * a, 24); fill(c, RED)
            chalk(c, nm + ' blame', x, y - 420, 30, a, (1, 1, 1))
    k_gk = appear(tg, at('f1', 'starting with'))
    model(c, 1640, 1010, 0.95, flip=True, mood='shocked' if tg > t_goal else 'neutral', armL=2.4, armR=2.4 - 2 * clamp((tg - T['f1'][0]) / 0.6))
    if k_gk > 0:
        c.rectangle(1540, 600, 200, 24); fs(c, (0.3, 0.3, 0.3), 3, k_gk); c.rectangle(1540, 600, 200 * 0.9 * k_gk, 24); fill(c, RED)
        chalk(c, 'KEEPER blame', 1640, 580, 30, k_gk, (1, 1, 1))
    teacher(c, 1040, 1080, 1.0, flip=True, armR=1.4, prop=None)
    rr(c, 1080, 760, 120, 80, 8); fs(c, (0.1, 0.1, 0.12), 4)
    if tg > t_rew: text(c, '<<', 1140, 815, 44, rgb('#7df9ff'))
    label_tag(c, 960, 200, 'REWIND', back((tg - t_rew) / 0.45), size=70, rot=0)
    SH.fin(c, tg, 0.6)


# ------------------------------------------------------------------ timeline of robot moves and high fives
AT_BOARD[:] = [(T['k2'][1] - 0.3, T['a6'][0] - 0.2), (T['k13'][0] - 0.9, T['k13'][1] + 0.3)]
HIGH5[:] = [T['k6'][1] - 0.2, T['k10'][1] - 0.1, at('k17', 'all by itself'), T['k33'][1] - 0.1]

# ------------------------------------------------------------------ camera
TEACH = (1520, 650, 1.6); ROBO = (1780, 640, 1.6); BOARDV = (770, 420, 1.18); DUO = (1640, 640, 1.35)


def who(i):
    if SPK[i] == 'MODEL': return (ROBO[0] if robot_x(T[i][0] + 0.5) > 1500 else 1400, 600, 1.45)
    return TEACH if robot_x(T[i][0] + 0.5) > 1500 else (1600, 620, 1.35)


def keys_lesson(a, b):
    ks = []
    for i, sp, *_ in L:
        s0, s1 = T[i]
        if sp == 'CARD' or s0 < a - 0.01 or s0 >= b: continue
        if sp == 'NAR': ks.append((s0 - 0.08,) + BOARDV)
        else:
            board_line = i in ('a2', 'a3', 'a4', 'a5', 'k4', 'k5', 'd1', 'k13', 'e3', 'e4', 'e5', 'k27', 'g4')
            ks.append((s0 - 0.08,) + ((960, 520, 1.0) if board_line else who(i)))
    return ks


PLAN = [
    ('ch1', SH.card('ch1'), 'card', None, None),
    ('a1', lesson, 'l1', 'room', keys_lesson),
    ('ch2', SH.card('ch2'), 'card', None, None),
    ('k7', lesson, 'l2', 'room', keys_lesson),
    ('ch3', SH.card('ch3'), 'card', None, None),
    ('c1', lesson, 'l3', 'room', keys_lesson),
    ('ch4', SH.card('ch4'), 'card', None, None),
    ('d1', lesson, 'l4', 'room', keys_lesson),
    ('ch5', SH.card('ch5'), 'card', None, None),
    ('k18', lesson, 'l5', 'room', keys_lesson),
    ('ch6', SH.card('ch6'), 'card', None, None),
    ('k22', lesson, 'l6', 'room', keys_lesson),
    ('f1', football, 'football', 'stadium', lambda a, b: [(a, 960, 540, 1.0), (at('f1', 'starting with'), 1600, 640, 1.4), (T['k23'][0] - 0.08, 1640, 660, 1.6)]),
    ('f2', lesson, 'l6b', 'room', keys_lesson),
    ('ch7', SH.card('ch7'), 'card', None, None),
    ('g1', lesson, 'l7', 'room', keys_lesson),
    ('ch8', SH.card('ch8'), 'card', None, None),
    ('h1', lesson, 'l8', 'room', keys_lesson),
]
SCENES = build_scenes(SH, PLAN)
E.SHAKES[:] = [(at('c3', 'stuck'), 22), (at('a5', 'you go'), 8), (at('e2', 'also fourteen'), 8), (at('g3', 'eighty'), 6)]


def plan_sfx():
    s = sfx
    s(T['a1'][0] + 0.3, 'rustle')
    for i in ('k2',): s(T[i][1] - 0.3, 'whoosh', 0.4)
    for a_, b_ in AT_BOARD:
        for k in range(4): s(a_ + k * 0.2, 'tick', 0.5); s(b_ + k * 0.2, 'tick', 0.5)
    s(T['a2'][0] + 0.5, 'chalk'); s(at('a2', 'raining'), 'chalk')
    s(at('a3', 'friend, plus'), 'pop'); s(at('a3', 'rain, minus'), 'pop')
    s(at('k4', 'three times'), 'chalk'); s(at('k5', 'one minus'), 'chalk'); s(at('a5', 'you go'), 'chime')
    s(T['k6'][0] + 0.3, 'horn')
    for h in HIGH5: s(h, 'clap', 0.9)
    s(T['a6'][0], 'typing'); s(T['a6'][0] + 1, 'typing'); s(T['a6'][0] + 2, 'typing'); s(at('a6', 'zero point five'), 'ding')
    s(at('b2', 'say yes'), 'chalk'); s(at('b2', 'sigmoid'), 'chalk', 0.7)
    for w in ('after ten', 'after a hundred', 'after a thousand'): s(at('b5', w), 'sweep', 0.6)
    s(at('b5', 'ninety seven'), 'chime')
    for k in range(3): s(T['b6'][0] + k, 'typing')
    s(at('c2', 'broke up') - 0.05, 'scratch'); s(T['k12'][1] + 0.1, 'rimshot', 0.6)
    s(at('c3', 'stuck'), 'thud'); s(at('c3', 'stuck') + 0.3, 'trombone', 0.9)
    for k in range(5): s(T['k13'][0] + k * 0.5, 'swish', 0.5)
    s(at('c4', 'winter'), 'freeze'); s(T['k15'][1], 'slide', 0.6)
    s(T['d1'][0] + 0.5, 'chalk'); s(at('d3', 'hidden neuron one'), 'snip'); s(at('d3', 'hidden neuron two'), 'snip')
    s(at('d4', 'the output'), 'sweep', 0.6); s(at('d4', "that's ex or"), 'chime')
    for k in range(3): s(T['d5'][0] + k, 'typing')
    s(at('d5', 'both neurons'), 'ding'); s(at('d5', 'one hundred'), 'ding')
    for k in range(3): s(T['e1'][0] + 0.2 + k, 'typing')
    s(at('e2', 'and you get'), 'ding'); s(at('e2', 'also fourteen'), 'pop')
    s(at('e3', 'relu'), 'chalk'); s(T['e4'][0], 'thud', 0.5); s(T['e5'][0], 'chime', 0.5); s(at('k21', 'bouncer'), 'slide', 0.7)
    s(T['f1'][0] + 0.1, 'whistle', 0.8); s(T['f1'][0] + 0.8, 'swish'); s(T['f1'][0] + 1.1, 'groan')
    s(at('f1', 'rewinds'), 'scratch', 0.6); s(T['k23'][1] + 0.1, 'rimshot', 0.5)
    s(at('f2', 'the blame at'), 'buzz', 0.5); s(at('f3', 'neuron one gets'), 'whoosh', 0.5); s(at('f3', 'neuron two'), 'whoosh', 0.3)
    for k in range(3): s(T['f4'][0] + k, 'typing')
    s(T['g1'][0], 'sweep', 0.5)
    for w in ('ten rounds', 'a hundred', 'by three thousand'): s(at('g2', w), 'sweep', 0.6)
    for j in range(8): s(at('k27', 'eight hidden') + j * 0.2, 'snip', 0.5)
    s(at('g3', 'eighty'), 'chime')
    for k in range(3): s(T['k28'][0] + k * 0.2, 'pop', 0.5)
    s(at('k29', 'rocket'), 'pop'); s(at('k29', 'bread'), 'whoosh'); s(at('k29', 'bread') + 0.1, 'slide')
    s(at('g4', 'pixels'), 'plink'); s(at('g4', 'sound'), 'plink_hi'); s(at('g4', 'words'), 'plink')
    s(at('h1', 'neural network'), 'pop'); s(at('h1', 'simple forest'), 'pop')
    s(T['k33'][0], 'chime'); s(T['k33'][0] + 0.3, 'slide', 0.6)


plan_sfx()


def stills_times():
    return [T['a1'][0] + 3, at('a3', 'multiply') + 0.5, at('k5', 'one minus') + 0.6, T['k6'][1], at('a6', 'zero point five') + 0.5,
            at('b5', 'after a thousand') + 1.0, T['k10'][1], at('b6', 'lines three') + 0.3, at('c2', 'broke up') + 0.4, at('c3', 'stuck') + 0.6,
            T['k13'][0] + 0.8, T['k14'][0] + 0.4, at('d3', 'unless both') + 0.6, at('d4', "that's ex or") + 0.3, at('k17', 'all by itself') + 0.2,
            at('d5', 'one hundred') + 0.5, at('e2', 'also fourteen') + 0.5, T['e5'][1], T['k21'][1], at('f1', 'rewinds') + 1.2,
            at('f2', 'the blame at') + 1.0, at('f3', 'neuron two') + 0.8, at('f4', 'and two lines') + 0.3, at('g2', 'and the loss') + 1.2,
            at('k27', 'eight hidden') + 2.0, at('k29', 'bread') + 0.6, at('h1', 'simple forest') + 0.6, T['k33'][1]]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=417, bpm=96),
            audition_args=('TEACHER', TEACHER_CANDIDATES))
