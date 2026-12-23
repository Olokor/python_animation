"""
SHORT 11 (9:16, about 2 min): k = 1 - WHY 100% IS SUSPICIOUS - The Code Artist, from ML Part 2
Open/closed loop test.
  L1 MAIN   "100% and the teacher is not clapping. Why?"        opens h1, closes p10
  L2 MICRO  "Which k wins on new data: 1, 5 or 15?"             opens p2, closes p8
  L3 MICRO  "Why can k = 1 never be wrong on practice data?"    opens p4, closes p5
  L4 SERIES "Pick k without peeking at the test"                opens p12, closes in Short 10
Real numbers (computed below): k=1 train 100% test 79/90; k=5 82/90; k=15 80/90.

Usage:  python video.py all   -> k1 Why 100 Percent Is Suspicious.mp4 + .srt  |  python video.py stills | render | mix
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
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

VOICES = {'NAR': ('en-US-GuyNeural', '+0%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'),
          'TEACHER': ('en-US-EmmaNeural', '-2%', '+2Hz')}

# ------------------------------------------------------------------ the real numbers
X, y = make_moons(300, noise=0.32, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=1)
KS = (1, 5, 15)
MODELS = {k: KNeighborsClassifier(k).fit(Xtr, ytr) for k in KS}
TRAIN = {k: MODELS[k].score(Xtr, ytr) for k in KS}
TEST = {k: MODELS[k].score(Xte, yte) for k in KS}
RIGHT = {k: int(round(TEST[k] * len(yte))) for k in KS}
NTEST = len(yte)
assert TRAIN[1] == 1.0 and RIGHT[1] == 79 and RIGHT[5] == 82 and RIGHT[15] == 80, (TRAIN, RIGHT)
BEST = max(KS, key=lambda k: RIGHT[k]); WORST = min(KS, key=lambda k: RIGHT[k])

# query point for the "copy the nearest neighbour" demo, and the practice point used in the puzzle
Q = np.array([0.35, 0.05])
NEAR = int(np.argmin(((Xtr - Q) ** 2).sum(1)))
PZ = int(np.argmin(((Xtr - np.array([1.6, -0.3])) ** 2).sum(1)))


def grid(model, P, nx=54, ny=34):
    xs = np.linspace(P.xr[0], P.xr[1], nx); ys = np.linspace(P.yr[1], P.yr[0], ny)
    gx, gy = np.meshgrid(xs, ys)
    return model.predict_proba(np.c_[gx.ravel(), gy.ravel()])[:, 1].reshape(ny, nx)


L = [
    ('h1', 'MODEL', "I scored 100%! Perfect! Zero mistakes!", "I scored one hundred percent! Perfect! Zero mistakes!", 0.15),
    ('h2', 'TEACHER', "100%. On the practice questions. Sit down.", "One hundred percent. On the practice questions. Sit down.", 0.15),
    ('h3', 'MODEL', "Why is nobody clapping?", None, 0.3),
    ('p1', 'NAR', "Our model finds the closest neighbour and copies its colour. That is k = 1. One neighbour.",
     "Our model finds the closest neighbour and copies its colour. That is k equals one. One neighbour.", 0.2),
    ('p2', 'TEACHER', "Let's try k = 1, 5 and 15. Guess which one wins on new points.",
     "Let's try k equals one, five and fifteen. Guess which one wins on new points.", 0.2),
    ('k1', 'MODEL', "One! It got 100%!", "One! It got one hundred percent!", 0.2),
    ('p3', 'TEACHER', "Hold on to that guess. We'll check it soon.", None, 0.2),
    ('k2', 'MODEL', "Wait. Did I study, or did I just memorise?", None, 0.3),
    ('p4', 'TEACHER', "Here's a puzzle. On practice data, k = 1 can never be wrong. Why?",
     "Here's a puzzle. On practice data, k equals one can never be wrong. Why?", 0.2),
    ('k3', 'MODEL', "Because I'm a genius?", None, 0.3),
    ('p5', 'TEACHER', "Because the nearest neighbour of every practice point is... itself. Distance zero.", None, 0.2),
    ('p6', 'NAR', "So 100% on practice proves nothing. It just looked up its own answer.",
     "So one hundred percent on practice proves nothing. It just looked up its own answer.", 0.3),
    ('p7', 'TEACHER', "Now the real exam. 90 new points it has never seen.",
     "Now the real exam. Ninety new points it has never seen.", 0.2),
    ('p8', 'NAR', "k = 1: 79 out of 90. k = 5: 82. k = 15: 80.",
     "k equals one: seventy-nine out of ninety. k equals five: eighty-two. k equals fifteen: eighty.", 0.2),
    ('k4', 'MODEL', "My 100% hero... came last?", "My one hundred percent hero... came last?", 0.3),
    ('p9', 'NAR', "In code: three values of k, each scored on practice and on the exam.", None, 0.3),
    ('p10', 'TEACHER', "That's why I wasn't clapping. Perfect on practice usually means it memorised the noise.", None, 0.2),
    ('k5', 'MODEL', "So I was the kid who memorised the answer sheet.", None, 0.3),
    ('p11', 'NAR', "A good model does a bit worse on practice, and better on the real thing.", None, 0.3),
    ('p12', 'TEACHER', "But we cheated too. We used the exam to choose k. There's a way to choose without peeking.", None, 0.2),
    ('k6', 'MODEL', "Show me!", None, 0.2),
    ('p13', 'TEACHER', "Next short. Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'k1 Why 100 Percent Is Suspicious.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


PV = Plot(110, 300, 970, 860)                           # moons plot on the board
G1, G5 = grid(MODELS[1], PV), grid(MODELS[5], PV)
PL = Plot(90, 520, 520, 860); PR = Plot(560, 520, 990, 860)   # two small maps for the callback
G1s, G5s = grid(MODELS[1], PL, 40, 26), grid(MODELS[5], PR, 40, 26)
CARDX = {1: 240, 5: 540, 15: 840}


def k_cards(c, tg, y=990):
    a = appear(tg, at('p2', 'one, five'))
    for k in KS:
        aa = appear(tg, at('p2', {1: 'one, five', 5: 'five and', 15: 'fifteen'}[k]))
        x = CARDX[k]
        lift = 0
        if k == 1 and tg > at('k1', 'one!'):
            lift = -20 * ease((tg - at('k1', 'one!')) / 0.3)
            glow(c, x, y + lift, 150, YEL, 0.35 * aa)
        rr(c, x - 110, y - 60 + lift, 220, 120, 18); fs(c, (YEL if k == 1 and tg > at('k1', 'one!') else CH), 4, aa)
        chalk(c, 'k = %d' % k, x, y + 22 + lift, 64, aa, INK)
    if a > 0 and tg > at('p3', 'hold on'):
        chalk(c, 'your guess?', 540, 1085, 40, appear(tg, at('p3', 'hold on')), YEL)


def hundred(c, tg, y=520, size=230, a=1.0, col=YEL, x=540):
    chalk(c, '100%', x, y, size, a, col)


def board(c, tg):
    # ---- A. hook: the scoreboard
    if tg < T['p1'][0] - 0.2:
        chalk(c, 'PRACTICE SCORE', 540, 360, 66, appear(tg, 0.05), CH)
        hundred(c, tg, 560, 260 * (0.6 + 0.4 * back((tg - 0.15) / 0.4)))
        chalk(c, 'mistakes: 0', 540, 690, 60, appear(tg, at('h1', 'zero mistakes')), (0.5, 1, 0.6))
        # confetti falls while the robot celebrates, then lies flat on the floor of the board
        for j in range(26):
            x0 = 90 + (j * 137) % 900; ph = (j * 0.37) % 1
            yy = 300 + min(760, (tg * 380 + ph * 700) % 1300) if tg < T['h2'][0] else 1080 - (j % 4) * 6
            star(c, x0 + 14 * math.sin(tg * 3 + j), yy, 14, 6); fs(c, (YEL, CYAN, RIPE, RED)[j % 4], 2)
        ka = appear(tg, at('h2', 'practice questions'))
        if ka > 0:
            rr(c, 250, 760, 580, 90, 16); c.set_source_rgba(0.6, 0.1, 0.1, 0.85 * ka); c.fill()
            chalk(c, 'only on PRACTICE', 540, 822, 58, ka, (1, 1, 1))
        return
    # ---- B. what k = 1 does, and the guess
    if tg < T['p4'][0] - 0.2:
        axes(c, PV, appear(tg, T['p1'][0]))
        dots(c, PV, Xtr, ytr, tg, T['p1'][0], 1.6, r=8)
        kq = appear(tg, at('p1', 'closest'))
        if kq > 0:
            n = Xtr[NEAR]
            line(c, PV.X(Q[0]), PV.Y(Q[1]), PV.X(n[0]), PV.Y(n[1]), 5, YEL, kq)
            c.arc(PV.X(n[0]), PV.Y(n[1]), 22, 0, 2 * math.pi); c.set_source_rgba(*YEL, kq); c.set_line_width(4); c.stroke()
            col = RIPE if ytr[NEAR] == 1 else UNRIPE
            star_pt(c, PV.X(Q[0]), PV.Y(Q[1]), 26, kq)
            kc = appear(tg, at('p1', 'copies'))
            if kc > 0: star(c, PV.X(Q[0]), PV.Y(Q[1]), 20, 9); fill(c, col, kc)
        if tg < T['p2'][0] - 0.1:
            chalk(c, 'k = 1  ->  copy the nearest', 540, 990, 56, appear(tg, at('p1', 'that is k')), YEL, maxw=900)
        else:
            k_cards(c, tg)
        return
    # ---- C. the puzzle: every practice point's nearest neighbour is itself
    if tg < T['p7'][0] - 0.2:
        axes(c, PV, 1)
        kmap = appear(tg, at('p6', 'looked up'), 1.2)
        decision_map(c, PV, G1, kmap, a=0.3)
        dots(c, PV, Xtr, ytr, tg, -10, 1, r=8)
        p = Xtr[PZ]; px, py = PV.X(p[0]), PV.Y(p[1])
        if tg < T['p6'][0]:
            kz = appear(tg, T['p4'][0] + 0.3)
            r = lerp(170, 16, ease((tg - at('p5', 'itself')) / 0.9)) if tg > at('p5', 'itself') else 170
            c.arc(px, py, r, 0, 2 * math.pi); c.set_source_rgba(*YEL, kz); c.set_line_width(6); c.stroke()
            chalk(c, '?', px + 110, py - 120, 90, kz * (1 - appear(tg, at('p5', 'itself'))), YEL)
            chalk(c, 'k = 1 on practice data: never wrong. Why?', 540, 960, 46, kz, CH, maxw=930)
            chalk(c, 'nearest neighbour = ITSELF', 540, 1030, 54, appear(tg, at('p5', 'itself')), YEL, maxw=930)
            chalk(c, 'distance = 0', 540, 1090, 48, appear(tg, at('p5', 'distance zero')), (0.5, 1, 0.6))
        else:
            chalk(c, '100% on practice = looked up its own answer', 540, 990, 46, appear(tg, T['p6'][0] + 0.2), YEL, maxw=930)
            chalk(c, 'k = 1 map: islands around every dot', 540, 1065, 40, kmap, CH, maxw=930)
        return
    # ---- D. the real exam, and the scoreboard of three
    if tg < T['p9'][0] - 0.2:
        if tg < T['p8'][0] - 0.1:
            axes(c, PV, 1)
            dots(c, PV, Xtr, ytr, tg, -10, 1, r=6, a=0.25)
            dots(c, PV, Xte, yte, tg, at('p7', 'ninety'), 1.5, r=10, hollow=True)
            chalk(c, '%d new points, never seen' % NTEST, 540, 1000, 56, appear(tg, at('p7', 'ninety')), YEL)
            return
        chalk(c, 'REAL EXAM  (out of %d)' % NTEST, 540, 350, 60, 1, CH)
        base = 1040; hmax = 430
        for k in KS:
            kk = ease((tg - at('p8', {1: 'k equals one', 5: 'k equals five', 15: 'k equals fifteen'}[k])) / 0.6)
            x = CARDX[k]
            h = hmax * (RIGHT[k] - 70) / 15.0 * kk
            col = (0.5, 1, 0.6) if k == BEST and tg > T['p8'][1] - 0.3 else (RED if k == WORST and tg > T['k4'][0] else CYAN)
            rr(c, x - 95, base - h, 190, max(h, 1), 10); fs(c, col, 4, min(1, kk * 3))
            if kk > 0.9: chalk(c, '%d' % RIGHT[k], x, base - h - 22, 70, 1, CH)
            chalk(c, 'k = %d' % k, x, base + 58, 52, min(1, kk * 3) if kk > 0 else 0, YEL)
            if k == WORST and tg > T['k4'][0]:
                ka = appear(tg, at('k4', 'came last'))
                for (x0, y0, x1, y1) in ((x - 40, base - h + 10, x + 5, base - h + 120), (x + 5, base - h + 120, x - 25, base - h + 220)):
                    line(c, x0, y0, x1, y1, 6, INK, ka)
                chalk(c, 'LAST', x, base - h - 110, 58, ka, RED)
        stamp(c, CARDX[BEST], 500, 'WINNER', (tg - (T['p8'][1] - 0.3)) / 0.25, size=60, col='#3fb96a', rot=-0.08)
        chalk(c, 'practice: 100%', CARDX[1], 470, 38, appear(tg, T['k4'][0]), RED)
        return
    # ---- E. the code, real output
    if tg < T['p10'][0] - 0.2:
        src = ("from sklearn.neighbors import KNeighborsClassifier\n"
               "for k in [1, 5, 15]:\n"
               "    knn = KNeighborsClassifier(k).fit(X_train, y_train)\n"
               "    print(k, knn.score(X_train, y_train),\n"
               "             knn.score(X_test, y_test))")
        out = ['%d  %.3f  %.3f' % (k, TRAIN[k], TEST[k]) for k in KS]
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 560, src, T['p9'][0], T['p9'][0] + 2.4, tg, size=27,
                   out_lines=['k  practice  exam'] + out, t_out=at('p9', 'scored'), hl=[(3, at('p9', 'practice'), T['p9'][1] + 0.4)])
        chalk(c, 'k = 1: perfect practice, worst exam', 540, 960, 50, appear(tg, at('p9', 'exam')), YEL, maxw=930)
        return
    # ---- F. close the main loop: the 100% from the hook comes back, stamped
    if tg < T['p11'][0] - 0.2:
        hundred(c, tg, 450, 170, x=320)
        stamp(c, 760, 400, 'OVERFIT', (tg - at('p10', 'memorised')) / 0.25, size=80, col='#d62f2f', rot=-0.12)
        ka = appear(tg, T['p10'][0] + 0.5)
        if ka > 0:
            decision_map(c, PL, G1s, ka, a=0.5); decision_map(c, PR, G5s, ka, a=0.5)
            dots(c, PL, Xtr, ytr, tg, -10, 1, r=4); dots(c, PR, Xtr, ytr, tg, -10, 1, r=4)
            chalk(c, 'k = 1: memorised noise', 305, 920, 40, ka, RED)
            chalk(c, 'k = 5: learned the shape', 775, 920, 40, ka, (0.5, 1, 0.6))
        chalk(c, 'answer-sheet kid', 540, 1040, 52, appear(tg, at('k5', 'answer sheet')), YEL)
        return
    # ---- G. takeaway, then open the next loop
    if tg < T['p12'][0] - 0.2:
        chalk(c, 'GOOD MODEL', 540, 420, 80, appear(tg, T['p11'][0]), YEL)
        chalk(c, 'a bit worse on practice', 540, 580, 58, appear(tg, at('p11', 'a bit worse')), CH)
        chalk(c, 'better on the real thing', 540, 700, 58, appear(tg, at('p11', 'better on')), (0.5, 1, 0.6))
        return
    chalk(c, 'We used the exam to choose k', 540, 420, 54, appear(tg, at('p12', 'used the exam')), CH, maxw=930)
    chalk(c, '(that is peeking!)', 540, 500, 46, appear(tg, at('p12', 'used the exam') + 0.6), RED)
    chalk(c, 'pick k WITHOUT the exam?', 540, 680, 66, appear(tg, at('p12', 'without peeking')), YEL, maxw=930)
    chalk(c, '?', 540, 860, 160, appear(tg, at('k6', 'show')), YEL)
    stamp(c, 540, 1030, 'k = 1', (tg - at('p13', 'follow')) / 0.3, size=66, col='#f2a03a', rot=-0.04)


def setup():
    p = VL.point
    p('h2', 'practice', (540, 805)); p('p2', 'one, five', (CARDX[1], 990)); p('p2', 'fifteen', (CARDX[15], 990))
    p('p4', 'puzzle', (PV.X(Xtr[PZ][0]), PV.Y(Xtr[PZ][1])))
    p('p7', 'ninety', (540, 600)); p('p10', 'memorised', (305, 700))
    p('p12', 'without', (540, 680))
    rb = VL.robot_board
    rb(T['k1'][0] - 0.4, T['k1'][1] + 0.3, (CARDX[1], 990))
    rb(at('p5', 'itself') - 0.3, T['p5'][1] + 0.2, (PV.X(Xtr[PZ][0]), PV.Y(Xtr[PZ][1])))
    VL.high_five(T['p11'][1] + 0.1); VL.high_five(T['p13'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'happy'), ('h3', 'worried'), ('k1', 'happy'), ('k2', 'worried'), ('k3', 'happy'),
                 ('k4', 'shocked'), ('k5', 'worried'), ('k6', 'happy')):
        if during(i, 0.4): rk['mood'] = m
    if during('h1', 0.2): rk['armL'] = 2.6; rk['armR'] = 2.6
    hk = lambda c_: (hook_banner(c_, tg, [('I SCORED 100%', CH, 96, 0), ('SO WHY IS IT BAD?', YEL, 80, 0.3)],
                                 0.05, T['h1'][1] + 0.1, y=1000),
                     hook_banner(c_, tg, [('100% ON PRACTICE', CH, 84, 0), ('PROVES NOTHING?', YEL, 90, 0.25)],
                                 at('h2', 'practice'), T['h3'][1] + 0.2, y=1000))
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, '100% = BAD NEWS?', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h3'][1] and abs(k[0] - T['k4'][0]) > 0.2]
                             + [(a, 540, 960, 1.0), (T['k4'][0] - 0.08, 540, 960, 1.0)])])
E.SHAKES[:] = [(at('k1', 'one!'), 8), (at('k4', 'came last'), 12), (at('p10', 'memorised'), 10)]


def plan_sfx():
    s = sfx
    s(0.05, 'applause', 0.5); s(0.1, 'horn', 0.4); s(at('h2', 'sit down'), 'scratch', 0.6); s(T['h3'][1], 'groan', 0.4)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    s(T['p1'][0] + 0.2, 'sweep', 0.6); s(at('p1', 'closest'), 'plink', 0.6); s(at('p1', 'copies'), 'pop', 0.6)
    for w0 in ('one, five', 'five and', 'fifteen'): s(at('p2', w0), 'cards', 0.6)
    s(at('k1', 'one!'), 'thud', 0.7)
    s(T['p4'][0] + 0.3, 'whoosh', 0.6); s(T['k3'][1] + 0.05, 'trombone', 0.5)
    s(at('p5', 'itself'), 'ding'); s(at('p6', 'looked up'), 'sweep', 0.5)
    s(at('p7', 'ninety'), 'buzz', 0.5)
    for w0 in ('k equals one', 'k equals five', 'k equals fifteen'): s(at('p8', w0), 'slide', 0.6)
    s(T['p8'][1] - 0.3, 'chime'); s(at('k4', 'came last'), 'burst', 0.7)
    for k in range(3): s(T['p9'][0] + k * 0.8, 'typing')
    s(at('p10', 'memorised'), 'thud', 0.8); s(T['k5'][1] + 0.1, 'rimshot', 0.5)
    s(at('p12', 'without peeking'), 'whoosh', 0.6); s(at('p13', 'follow'), 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.4, T['h1'][1] - 0.3, T['h3'][0] + 0.3, at('p1', 'copies') + 0.6, at('k1', 'one!') + 0.6,
            at('p4', 'never') + 0.5, at('p5', 'distance') + 0.6, T['p6'][1] - 0.3, at('p7', 'ninety') + 1.2,
            T['p8'][1] + 0.1, at('k4', 'came last') + 0.4, T['p9'][1] - 0.2, at('p10', 'memorised') + 0.6,
            T['p11'][1] - 0.2, at('p12', 'without') + 0.8, T['p13'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=47, bpm=96))
