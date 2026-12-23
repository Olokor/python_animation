"""
SHORT 3 (9:16, about 2 min): 100% ON PRACTICE, 81% ON THE EXAM (overfitting) - The Code Artist, from ML Part 2
Hook: a perfect practice score that collapses on new data.  One concept: memorising is not learning.
By hand: 210/210 and 73/90.  Visual: a tree that cuts until every fruit has its own box, the tailor gag, the depth curve.
Code: DecisionTreeClassifier with max_depth None vs 4, real scores.

Usage:  python video.py all   -> short_overfitting.mp4 + .srt     |   python video.py stills | render | mix
"""
import os, sys
os.environ['CA_VERTICAL'] = '1'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import engine as E
from engine import *
from toolkit import *
from vlesson import *

VOICES = {'NAR': ('en-US-GuyNeural', '+0%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'),
          'TEACHER': ('en-US-EmmaNeural', '-2%', '+2Hz')}

# ------------------------------------------------------------------ real machine learning
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
X, Y = make_moons(n_samples=300, noise=0.32, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, random_state=1)
TREEF = DecisionTreeClassifier(random_state=0).fit(Xtr, ytr)
TREE4 = DecisionTreeClassifier(max_depth=4, random_state=0).fit(Xtr, ytr)
TR_F, TE_F = TREEF.score(Xtr, ytr), TREEF.score(Xte, yte)
TR_4, TE_4 = TREE4.score(Xtr, ytr), TREE4.score(Xte, yte)
RIGHT_TR, RIGHT_TE = int(round(TR_F * len(Xtr))), int(round(TE_F * len(Xte)))
DEPTH = TREEF.get_depth()
DEPTHS = list(range(1, 13))
CURVE = []
for d in DEPTHS:
    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr, ytr); CURVE.append((m.score(Xtr, ytr), m.score(Xte, yte)))
BEST = DEPTHS[int(np.argmax([v[1] for v in CURVE]))]
XR, YR = (-1.7, 2.7), (-1.45, 1.75)
gx = np.linspace(XR[0], XR[1], 70); gy = np.linspace(YR[1], YR[0], 50)
GRID = TREEF.predict_proba(np.array([[x, y] for y in gy for x in gx]))[:, 1].reshape(50, 70)
pct = lambda v: '%d%%' % round(v * 100)


def tree_segments(tree, node=0, b=(XR[0], XR[1], YR[0], YR[1]), depth=0, out=None):
    out = [] if out is None else out
    t = tree.tree_
    if t.children_left[node] == -1: return out
    f, th = t.feature[node], t.threshold[node]; x0, x1, y0, y1 = b
    out.append((depth, (th, y0), (th, y1)) if f == 0 else (depth, (x0, th), (x1, th)))
    lb = (x0, th, y0, y1) if f == 0 else (x0, x1, y0, th); rb = (th, x1, y0, y1) if f == 0 else (x0, x1, th, y1)
    tree_segments(tree, t.children_left[node], lb, depth + 1, out); tree_segments(tree, t.children_right[node], rb, depth + 1, out)
    return out


SEG = sorted(tree_segments(TREEF), key=lambda s: s[0])

L = [
    ('h1', 'MODEL', "One hundred percent on every practice question! And on the real exam... eighty one?!", None, 0.15),
    ('h2', 'TEACHER', "Because you didn't learn. You memorised. And every A I can make this mistake.", None, 0.3),
    ('p1', 'NAR', "This model is a decision tree. It sorts fruits with yes or no questions. Is the colour below this line? Is the softness past that one?", None, 0.2),
    ('p2', 'TEACHER', "With no limit, it keeps asking questions until every single practice fruit sits in its own little box.", None, 0.2),
    ('p3', 'NAR', "Eleven levels of questions. Even the weird, noisy fruits get a box of their own.", None, 0.2),
    ('p4', 'TEACHER', "Now grade it. On the two hundred and ten practice fruits, how many are right?", None, 0.2),
    ('k1', 'MODEL', "Two hundred and ten out of two hundred and ten. One hundred percent!", None, 0.2),
    ('p5', 'TEACHER', "And on ninety new fruits it has never seen?", None, 0.2),
    ('k2', 'MODEL', "Seventy three out of ninety. That's... eighty one percent.", None, 0.3),
    ('p6', 'TEACHER', "That gap is overfitting. Like a tailor who measures you while you hold your breath.", None, 0.2),
    ('k3', 'MODEL', "Perfect fit! Now breathe out... I can't breathe!", None, 0.4),
    ('p7', 'NAR', "Watch both scores as we allow more questions. The practice score keeps climbing. The new fruit score peaks at four levels, then falls.", None, 0.2),
    ('p8', 'NAR', "In code, one setting fixes it. Max depth equals four. Eighty two percent on new fruit. Better than the know it all tree.", None, 0.3),
    ('p9', 'TEACHER', "So never trust a score on data the model has already seen. Always test on data it hasn't.", None, 0.2),
    ('k5', 'MODEL', "But how do I pick the depth, without peeking at the test?", None, 0.2),
    ('p9b', 'TEACHER', "Keep a third pile, the validation set. Tune on that, and use the test only once, at the very end.", None, 0.3),
    ('k4', 'MODEL', "Note to self. Stop memorising. Start understanding.", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_overfitting.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


P = Plot(130, 320, 990, 820, XR, YR)


def report_card(c, tg, x, y, lab, val, t0, col):
    a = appear(tg, t0)
    if a <= 0: return
    rr(c, x - 200, y - 90, 400, 180, 20); fs(c, (0.96, 0.95, 0.9), 5, a)
    chalk(c, lab, x, y - 35, 40, a, INK)
    text(c, val, x, y + 60, 90, col, a=a)


def board(c, tg):
    # ---- hook: two report cards
    if tg < T['p1'][0] - 0.2:
        report_card(c, tg, 540, 480, 'PRACTICE', '100%', 0.0, rgb('#2e9d4b'))
        report_card(c, tg, 540, 820, 'REAL EXAM', '81%', at('h1', 'real exam'), rgb('#d62f2f'))
        k = appear(tg, at('h1', 'eighty'))
        if k > 0:
            line(c, 540, 590, 540, 700, 10, RED, k)
            poly(c, [(510, 690), (570, 690), (540, 730)]); fill(c, RED, k)
        return
    # ---- the tree cutting up the board
    if tg < T['p4'][0] - 0.2:
        axes(c, P, 1.0, 'softness', 'colour')
        dots(c, P, Xtr, ytr, tg, T['p1'][0], 1.5, r=7)
        t0, t1 = at('p1', 'is the colour'), at('p3', 'eleven')
        t2 = at('p3', 'noisy')
        n0 = 2
        kq1 = appear(tg, at('p1', 'is the colour')); kq2 = appear(tg, at('p1', 'is the softness'))
        n = 0
        if tg > at('p2', 'keeps asking'):
            n = n0 + int((len(SEG) - n0) * clamp((tg - at('p2', 'keeps asking')) / max(0.5, t2 - at('p2', 'keeps asking'))))
        for j, (dep, p0, p1) in enumerate(SEG[:max(n, 2)]):
            a = 1.0 if j >= 2 else (kq1 if j == 0 else kq2)
            line(c, P.X(p0[0]), P.Y(p0[1]), P.X(p1[0]), P.Y(p1[1]), max(2, 7 - dep * 0.6), YEL if dep < 2 else CH, 0.85 * a)
        decision_map(c, P, GRID, clamp((tg - t2) / 1.0))
        if tg > t2: dots(c, P, Xtr, ytr, tg, -99, 0.1, r=7)
        chalk(c, 'questions deep: %d' % (max(1, int(DEPTH * clamp((tg - at('p2', 'keeps asking')) / max(0.5, t1 - at('p2', 'keeps asking'))))) if tg > at('p2', 'keeps asking') else 1),
              540, 900, 56, appear(tg, T['p1'][0] + 1), YEL)
        kb = appear(tg, at('p3', 'weird'))
        for (xx, yy) in ((1.75, 0.65), (-0.2, -0.2), (0.95, 0.25)):
            c.arc(P.X(xx), P.Y(yy), 34, 0, 2 * math.pi); c.set_source_rgba(*RED, kb); c.set_line_width(5); c.stroke()
        chalk(c, 'every noisy dot gets its own box', 540, 1000, 44, kb, RED, maxw=900)
        return
    # ---- grading by hand
    if tg < T['p7'][0] - 0.2:
        chalk(c, 'practice fruits', 540, 360, 54, appear(tg, T['p4'][0] + 0.3), CH)
        chalk(c, '%d / %d = %.2f' % (RIGHT_TR, len(Xtr), TR_F), 540, 460, 80, appear(tg, at('k1', 'two hundred')), YEL)
        chalk(c, pct(TR_F), 540, 570, 90, appear(tg, at('k1', 'one hundred')), (0.5, 1, 0.6))
        chalk(c, 'NEW fruits', 540, 700, 54, appear(tg, at('p5', 'ninety new')), CH)
        chalk(c, '%d / %d = %.2f' % (RIGHT_TE, len(Xte), TE_F), 540, 800, 80, appear(tg, at('k2', 'seventy')), YEL)
        chalk(c, pct(TE_F), 540, 910, 90, appear(tg, at('k2', 'eighty')), RED)
        label_tag(c, 540, 1040, 'OVERFITTING', back((tg - at('p6', 'overfitting')) / 0.35), col='#ff8a7a', size=80, rot=-0.04)
        return
    # ---- the depth curve
    if tg < T['p8'][0] - 0.2:
        Pc = Plot(170, 340, 960, 850, (0.5, 12.5), (0.70, 1.02))
        axes(c, Pc, 1.0, 'questions deep', 'score')
        for d in (1, 4, 8, 12): chalk(c, str(d), Pc.X(d), 890, 36)
        for v in (0.7, 0.8, 0.9, 1.0): chalk(c, pct(v), 150, Pc.Y(v) + 12, 32, 1, CH, 'r')
        k = clamp((tg - at('p7', 'watch')) / 3.5); n = 1 + int((len(DEPTHS) - 1) * k)
        for j, col in ((0, YEL), (1, CYAN)):
            c.move_to(Pc.X(DEPTHS[0]), Pc.Y(CURVE[0][j]))
            for d, v in zip(DEPTHS[1:n], CURVE[1:n]): c.line_to(Pc.X(d), Pc.Y(v[j]))
            c.set_source_rgb(*col); c.set_line_width(7); c.stroke()
            for d, v in zip(DEPTHS[:n], CURVE[:n]): c.arc(Pc.X(d), Pc.Y(v[j]), 8, 0, 2 * math.pi); fill(c, col)
        chalk(c, 'practice', 760, 400, 48, appear(tg, at('p7', 'practice score')), YEL)
        chalk(c, 'new fruit', 760, 760, 48, appear(tg, at('p7', 'new fruit')), CYAN)
        kp = appear(tg, at('p7', 'peaks'))
        if kp > 0:
            c.arc(Pc.X(BEST), Pc.Y(CURVE[BEST - 1][1]), 28, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, kp); c.set_line_width(6); c.stroke()
            chalk(c, 'best: %d deep' % BEST, 540, 1010, 60, kp, YEL)
        return
    # ---- code
    if tg < T['p9'][0] - 0.2:
        src = ("from sklearn.tree import DecisionTreeClassifier\n"
               "for depth in [None, 4]:          # no limit vs limit\n"
               "    tree = DecisionTreeClassifier(max_depth=depth)\n"
               "    tree.fit(X_train, y_train)\n"
               "    print(depth, tree.score(X_train, y_train),\n"
               "          tree.score(X_test, y_test))")
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 470, src, T['p8'][0], T['p8'][0] + 2.4, tg, size=28,
                   out_lines=['None %.3f %.3f' % (TR_F, TE_F), '4 %.3f %.3f' % (TR_4, TE_4)], t_out=at('p8', 'max depth'),
                   hl=[(1, at('p8', 'max depth'), T['p8'][1] + 0.3)])
        chalk(c, 'no limit: new fruit %s' % pct(TE_F), 540, 860, 56, appear(tg, at('p8', 'max depth')), RED, maxw=900)
        chalk(c, 'depth 4: new fruit %s' % pct(TE_4), 540, 960, 56, appear(tg, at('p8', 'eighty two')), (0.5, 1, 0.6), maxw=900)
        return
    # ---- takeaway
    chalk(c, 'seen data:', 300, 420, 60, appear(tg, at('p9', 'already seen')), CH)
    chalk(c, 'memory test', 720, 420, 60, appear(tg, at('p9', 'already seen')), RED)
    chalk(c, 'unseen data:', 300, 560, 60, appear(tg, at('p9', "hasn't")), CH)
    chalk(c, 'real test', 720, 560, 60, appear(tg, at('p9', "hasn't")), (0.5, 1, 0.6))
    x = 100
    for nm, frac, col, w0 in (('TRAIN', 0.6, YEL, 'third pile'), ('VALID', 0.2, CYAN, 'validation'), ('TEST', 0.2, RED, 'test only')):
        a = appear(tg, at('p9b', w0)); w = 880 * frac
        if a > 0: c.rectangle(x, 650, w * a, 110); fs(c, col, 4); chalk(c, nm, x + w / 2, 722, 44, a, INK)
        x += w
    chalk(c, 'memorise  ->  understand', 540, 850, 66, appear(tg, at('k4', 'start')), YEL, maxw=900)
    stamp(c, 540, 990, 'OVERFITTING', (tg - at('p10', 'follow')) / 0.3, size=80, col='#f2a03a', rot=-0.04)


def suit(c, tg):
    """tight suit on the robot during the tailor gag; buttons fly off at 'breathe out'"""
    if not (T['p6'][0] + 1.0 < tg < T['k3'][1] + 1.6): return
    k = appear(tg, at('p6', 'tailor'))
    burst = tg - (at('k3', 'breathe out') + 0.5)
    s = RS; rx = RX; top = FEET - 212 * s
    if burst < 0:
        c.save(); c.translate(rx, top); c.scale(k, k); c.translate(-rx, -top)
        rr(c, rx - 54 * s, top, 108 * s, 146 * s, 20); fs(c, rgb('#2b2f3a'), 5)
        poly(c, [(rx - 20 * s, top), (rx, top + 52 * s), (rx + 20 * s, top)]); fs(c, (0.95, 0.95, 0.95), 3)
        for j in range(3): c.arc(rx, top + 62 * s + j * 28 * s, 7, 0, 2 * math.pi); fs(c, rgb('#e3b341'), 2)
        c.restore()
        line(c, TX + 60, FEET - 230, rx - 60, FEET - 200, 8, rgb('#e3b341'), k)
    else:
        poly(c, [(rx - 62 * s, top), (rx - 32 * s, top), (rx - 40 * s, top + 64 * s), (rx - 66 * s, top + 94 * s)]); fs(c, rgb('#2b2f3a'), 4)
        poly(c, [(rx + 62 * s, top), (rx + 32 * s, top), (rx + 40 * s, top + 64 * s), (rx + 66 * s, top + 94 * s)]); fs(c, rgb('#2b2f3a'), 4)
        if burst < 1.6:
            rng = np.random.default_rng(9)
            for j in range(6):
                vx, vy = rng.uniform(-700, 700), rng.uniform(-900, -400)
                x = rx + vx * burst; y = top + 80 + vy * burst + 1400 * burst * burst
                if y < FEET: c.arc(x, y, 12, 0, 2 * math.pi); fs(c, rgb('#e3b341'), 3)
            label_tag(c, rx - 80, FEET - 560, 'POP!', back(burst / 0.3) * (1 - smooth((burst - 1.2) / 0.3)), col='#ff8a7a', size=110, rot=0.1)


def setup():
    p = VL.point
    p('h2', 'memorised', (540, 820))
    p('p2', None, (540, 560)); p('p4', None, (540, 360)); p('p5', None, (540, 700)); p('p6', 'overfitting', (540, 1040))
    p('p9', None, (720, 420)); p('p9', 'always test', (720, 560)); p('p9b', None, (540, 700))
    rb = VL.robot_board
    rb(T['k1'][0] - 0.5, T['k1'][1] + 0.2, (540, 470)); rb(T['k2'][0] - 0.5, T['k2'][1] + 0.2, (540, 810))
    VL.high_five(T['k4'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('k1', 'happy'), ('k2', 'shocked'), ('k3', 'happy'), ('k4', 'happy'), ('k5', 'worried')):
        if during(i, 0.4): rk['mood'] = m
    if during('h1', 0.2): rk['mood'] = 'happy' if tg < at('h1', 'real exam') else 'shocked'
    if during('h1', 0.2) and tg < at('h1', 'real exam'): rk['armL'] = 2.5
    if T['k3'][0] < tg < T['k3'][1] + 1.0 and tg > at('k3', 'breathe out') + 0.5: rk.update(mood='shocked', armL=1.4)
    if T['p6'][0] + 1.0 < tg < at('k3', 'breathe out') + 0.5: tk['armR'] = 1.5
    hk = lambda c_: (hook_banner(c_, tg, [('100% PRACTICE', (0.5, 1, 0.6), 96, 0), ('81% REAL EXAM', RED, 96, 0.4)], at('h1', 'eighty'), T['h1'][1] + 0.2),
                     hook_banner(c_, tg, [('IT', YEL, 90, 0), ('MEMORISED', RED, 120, 0.15)], at('h2', 'memorised'), T['h2'][1] + 0.3))
    people = VL.people(tg, rk, tk)
    classroom_v(c, tg, board, lambda c_: (people(c_), suit(c_, tg)))
    VL.fin(c, tg, '100% THEN 81%?!', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)]
                             + [(T['k3'][0] - 0.1, 700, 1450, 1.35), (T['p7'][0] - 0.1, 540, 960, 1.0)])])
E.SHAKES[:] = [(at('h1', 'eighty'), 20), (at('k3', 'breathe out') + 0.5, 26)]


def plan_sfx():
    s = sfx
    s(0.1, 'pop'); s(at('h1', 'one hundred'), 'chime', 0.7); s(at('h1', 'real exam'), 'pop')
    s(at('h1', 'eighty'), 'trombone', 0.7); s(at('h1', 'eighty') + 0.05, 'buzz', 0.6); s(at('h2', 'memorised'), 'whoosh', 0.7)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    s(at('p1', 'is the colour'), 'snip'); s(at('p1', 'is the softness'), 'snip')
    t0 = at('p2', 'keeps asking'); t1 = at('p3', 'noisy')
    for k in range(16): s(t0 + k * (t1 - t0) / 16, 'snip', 0.35)
    s(at('p3', 'weird'), 'pop', 0.6)
    s(at('k1', 'one hundred'), 'chime'); s(at('k2', 'eighty'), 'buzz', 0.7); s(at('p6', 'overfitting'), 'pop')
    s(at('p6', 'tailor'), 'swish', 0.6); b = at('k3', 'breathe out') + 0.5; s(b, 'burst'); s(b + 0.05, 'buttons')
    for k in range(12): s(at('p7', 'watch') + k * 3.5 / 11, 'plink', 0.3)
    s(at('p7', 'peaks'), 'ding')
    for k in range(3): s(T['p8'][0] + k * 0.8, 'typing')
    s(at('p8', 'eighty two'), 'chime')
    s(at('p9', 'already seen'), 'pop', 0.6); s(at('p9', "hasn't"), 'pop', 0.6)
    s(T['k4'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.4, at('h1', 'eighty') + 0.5, at('h2', 'memorised') + 0.6, at('p1', 'is the softness') + 0.8, at('p3', 'weird') + 0.8,
            at('k1', 'one hundred') + 0.5, at('k2', 'eighty') + 0.6, at('p6', 'tailor') + 1.0, at('k3', 'breathe out') + 0.9,
            at('p7', 'peaks') + 0.8, at('p8', 'eighty two') + 0.8, at('p9', "hasn't") + 0.6, T['k4'][0] + 0.8, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=33, bpm=96))
