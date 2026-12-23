"""
SHORT 1 (9:16, about 2 min): WHY MY ERROR EXPLODED - the learning rate (The Code Artist, from ML Part 1)
Hook: the error goes from 9 to 147,456 in seven steps.  One concept: learning rate = step size.
By hand: error = (w - 3)^2, slope = 2(w - 3), new w = w - lr x slope, with lr 0.1 and lr 1.5.
Code: the same five-line loop, real printed output.  Takeaway: too small crawls, too big explodes.

Usage:  python video.py all        -> short_learning_rate.mp4 + .srt
        python video.py stills | render | mix | audition
"""
import os, sys
os.environ['CA_VERTICAL'] = '1'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import *
from toolkit import *
from vlesson import *

VOICES = {'NAR': ('en-US-GuyNeural', '+0%', '+0Hz'), 'MODEL': ('en-GB-RyanNeural', '-6%', '+0Hz'),
          'TEACHER': ('en-US-EmmaNeural', '-2%', '+2Hz')}
TEACHER_CANDIDATES = [('en-US-EmmaNeural', '-2%', '+2Hz'), ('en-US-AvaNeural', '-2%', '+2Hz')]


# ------------------------------------------------------------------ the real numbers
def run(lr, n=7):
    w, out = 0.0, []
    for s in range(n):
        slope = 2 * (w - 3); w = w - lr * slope; out.append((s + 1, w, (w - 3) ** 2))
    return out


R01, R15, R001 = run(0.1), run(1.5), run(0.001)
err = lambda w: (w - 3) ** 2
fmt = lambda v: ('%g' % round(v, 2)) if abs(v) < 1000 else '{:,}'.format(int(round(v)))

L = [
    ('h1', 'MODEL', "Nine. Thirty six. A hundred and forty four. A hundred and forty seven THOUSAND?!", None, 0.15),
    ('h2', 'TEACHER', "One tiny number did that. Change it, and the same code learns perfectly. Watch.", None, 0.3),
    ('p1', 'NAR', "Here's a tiny model with one number to learn, called w. Its error is w minus three, squared. The best w is three, where the error is zero. The bottom of this valley.", None, 0.2),
    ('p2', 'TEACHER', "To learn, you check the slope, and step downhill. The learning rate decides how big each step is.", None, 0.2),
    ('p3', 'TEACHER', "Start at w equals zero. What's the slope?", None, 0.2),
    ('k1', 'MODEL', "Two times, zero minus three. Minus six.", None, 0.2),
    ('p4', 'TEACHER', "Now a small step. Learning rate zero point one. New w is w, minus learning rate times slope.", None, 0.2),
    ('k2', 'MODEL', "Zero, minus zero point one times minus six. Zero point six! And the error drops from nine to five point seven six.", None, 0.2),
    ('p5', 'NAR', "Repeat, and w creeps toward three. The error shrinks every single step.", None, 0.3),
    ('p6', 'TEACHER', "Now a giant learning rate. One point five.", None, 0.2),
    ('k3', 'MODEL', "Zero, minus one point five times minus six. Nine?! I jumped right over the valley!", None, 0.2),
    ('p7', 'TEACHER', "And at nine, the slope is twelve. So your next step is eighteen, backwards.", None, 0.2),
    ('k4', 'MODEL', "Minus nine. Error one hundred and forty four. I'm bouncing higher and higher!", None, 0.3),
    ('p8', 'NAR', "Every jump overshoots further. That's the explosion. In code, it's the same loop. Only the learning rate changes.", None, 0.3),
    ('p9', 'NAR', "Too small, and learning crawls. Too big, and it explodes. So try a few values, like zero point one, zero point zero one, and zero point zero zero one. Keep the one where the error falls steadily.", None, 0.3),
    ('k5', 'MODEL', "Bigger steps are not always faster. Noted.", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_learning_rate.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


# the hook counter follows the robot's words: 9, 36, 144, then races to 147,456
STEP_T = [at('h1', 'nine'), at('h1', 'thirty'), at('h1', 'a hundred and forty four')]
STEP_T += [lerp(STEP_T[2], at('h1', 'thousand'), k / 5) for k in range(1, 5)] + [at('h1', 'thousand')]
BOOM = STEP_T[-1] + 0.15


def hook_step(tg): return sum(1 for t_ in STEP_T[1:] if tg >= t_)


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


# small valley (lr 0.1) and wide valley (lr 1.5), both drawn in the top half of the board
PS = Plot(140, 330, 960, 690, (-1, 7), (0, 10))
PW = Plot(140, 330, 960, 690, (-50, 32), (0, 620))


def valley(c, P, a=1.0, lab=True):
    axes(c, P, a, 'w', 'error')
    x0, x1 = P.xr; n = 160
    c.save(); c.rectangle(P.b[0], P.b[1] - 10, P.b[2] - P.b[0], P.b[3] - P.b[1] + 10); c.clip()
    c.move_to(P.X(x0), P.Y(err(x0)))
    for k in range(1, n + 1):
        w = x0 + (x1 - x0) * k / n; c.line_to(P.X(w), P.Y(err(w)))
    c.set_source_rgba(*CYAN, a); c.set_line_width(6); c.stroke(); c.restore()
    if lab:
        c.arc(P.X(3), P.Y(0), 10, 0, 2 * math.pi); fill(c, (0.5, 1, 0.6), a)


def ball(c, P, w, a=1.0, col=None):
    y = min(err(w), P.yr[1]); c.arc(P.X(w), P.Y(y) - 18, 18, 0, 2 * math.pi); fs(c, col or RED, 4, a)


def hop(c, P, w0, w1, k, col=None):
    """ball flying along an arc from w0 to w1, k 0..1"""
    k = ease(k); w = lerp(w0, w1, k)
    y0, y1 = min(err(w0), P.yr[1]), min(err(w1), P.yr[1])
    yy = lerp(y0, y1, k) + (P.yr[1] - P.yr[0]) * 0.25 * math.sin(math.pi * k)
    c.arc(P.X(w), P.Y(yy) - 18, 18, 0, 2 * math.pi); fs(c, col or RED, 4)


def board(c, tg):
    # ---- A: the hook counter
    if tg < T['p1'][0] - 0.2:
        n = hook_step(tg)
        chalk(c, 'error', 540, 400, 70, 1, CH)
        v = 9 if n == 0 else R15[n - 1][2]
        col = mix(CH, RED, clamp(n / 7))
        c.save(); c.translate(540, 600); c.scale(1 + 0.08 * math.sin(tg * 30) * clamp(n / 7), 1); c.translate(-540, -600)
        chalk(c, fmt(v), 540, 600, 150 + 6 * n, 1, col, maxw=880); c.restore()
        chalk(c, 'step %d of 7' % n, 540, 720, 54, 1, YEL)
        label_tag(c, 540, 930, 'BOOM!', back((tg - BOOM) / 0.35), col='#ff8a7a', size=110, rot=-0.08)
        return
    # ---- B: the valley
    if tg < T['p6'][0] - 0.2:
        valley(c, PS, appear(tg, T['p1'][0]))
        chalk(c, 'error = (w - 3)^2', 540, 790, 62, appear(tg, at('p1', 'its error')), YEL)
        chalk(c, 'best: w = 3, error 0', PS.X(3), 735, 40, appear(tg, at('p1', 'the best')), (0.5, 1, 0.6))
        if tg < T['p3'][0] - 0.2:
            kd = appear(tg, at('p2', 'step downhill'))
            if kd > 0:
                ball(c, PS, 0.2, kd)
                line(c, PS.X(0.5), PS.Y(err(0.5)) - 40, PS.X(1.6), PS.Y(err(1.6)) - 40, 7, YEL, kd)
                poly(c, [(PS.X(1.6) + 10, PS.Y(err(1.6)) - 28), (PS.X(1.6) - 26, PS.Y(err(1.6)) - 30), (PS.X(1.6) - 6, PS.Y(err(1.6)) - 62)]); fill(c, YEL, kd)
            chalk(c, 'learning rate = step size', 540, 900, 60, appear(tg, at('p2', 'the learning rate')), CH, maxw=900)
            return
        # C: lr 0.1 by hand
        chalk(c, 'slope = 2 x (w - 3)', 540, 850, 56, appear(tg, at('p3', 'slope')), CH)
        chalk(c, '= 2 x (0 - 3) = -6', 540, 920, 56, appear(tg, at('k1', 'two times')), YEL)
        if tg > T['p4'][0] - 0.2:
            board_clear(c, IX0, 820, IX1, 950)
            chalk(c, 'new w = w - lr x slope', 540, 850, 56, appear(tg, at('p4', 'new w')), CH)
            chalk(c, 'lr = 0.1', 880, 420, 50, appear(tg, at('p4', 'learning rate zero')), YEL)
            chalk(c, '= 0 - 0.1 x (-6) = 0.6', 540, 920, 56, appear(tg, at('k2', 'zero, minus')), YEL)
            chalk(c, 'error: 9 -> 5.76', 540, 1000, 56, appear(tg, at('k2', 'error drops')), (0.5, 1, 0.6))
        ws = [0.0] + [r[1] for r in R01]
        ts = [at('k2', 'zero point six')] + [at('p5', 'repeat') + 0.45 * k for k in range(1, 7)]
        shown = 0.0
        for j, t_ in enumerate(ts):
            if tg >= t_: shown = j
        j = int(shown)
        if j + 1 <= 7 and tg >= ts[j] and tg < ts[j] + 0.4:
            for q in range(j + 1): ball(c, PS, ws[q], 0.35, YEL)
            hop(c, PS, ws[j], ws[j + 1], (tg - ts[j]) / 0.4)
        else:
            last = j + 1 if tg >= ts[0] + 0.4 else 0
            for q in range(last): ball(c, PS, ws[q], 0.35, YEL)
            ball(c, PS, ws[last])
        if tg > T['p5'][0]:
            board_clear(c, IX0, 1030, IX1, 1100)
            chalk(c, 'w: ' + ', '.join('%.2f' % r[1] for r in R01[:min(7, j)]), 540, 1075, 40, appear(tg, at('p5', 'repeat')), CYAN, maxw=900)
        return
    # ---- D: lr 1.5 by hand
    if tg < T['p8'][0] - 0.2:
        valley(c, PW, 1.0)
        chalk(c, 'lr = 1.5', 860, 420, 56, appear(tg, at('p6', 'one point five')), RED)
        chalk(c, '= 0 - 1.5 x (-6) = 9', 540, 830, 56, appear(tg, at('k3', 'zero, minus')), YEL)
        chalk(c, 'error 36', 540, 895, 50, appear(tg, at('k3', 'nine')), RED)
        chalk(c, 'slope at 9 = 2 x 6 = 12', 540, 960, 50, appear(tg, at('p7', 'slope is twelve')), CH)
        chalk(c, 'step = 1.5 x 12 = 18', 540, 1020, 50, appear(tg, at('p7', 'eighteen')), CH)
        chalk(c, 'w = 9 - 18 = -9   error 144', 540, 1080, 50, appear(tg, at('k4', 'minus nine')), RED, maxw=900)
        ws = [0, 9, -9, 27, -45]
        ts = [at('k3', 'nine'), at('k4', 'minus nine'), at('k4', 'bouncing'), at('k4', 'higher and higher')]
        j = sum(1 for t_ in ts if tg >= t_)
        for q in range(j): ball(c, PW, ws[q], 0.35, YEL)
        if j > 0 and tg < ts[j - 1] + 0.5: hop(c, PW, ws[j - 1], ws[j], (tg - ts[j - 1]) / 0.5)
        else: ball(c, PW, ws[j])
        if j >= 4: chalk(c, '-45: off the board!', 420, 420, 42, appear(tg, ts[3] + 0.4), RED)
        return
    # ---- E: the code
    if tg < T['p9'][0] - 0.2:
        src = ("w = 0.0\n"
               "lr = 0.1        # then try 1.5\n"
               "for step in range(7):\n"
               "    slope = 2 * (w - 3)\n"
               "    w = w - lr * slope\n"
               "    print(step + 1, round(w, 2), round((w - 3) ** 2, 2))")
        code_panel(c, IX0 + 12, IY0 + 12, IX1 - IX0 - 24, 360, src, T['p8'][0] + 0.2, T['p8'][0] + 2.6, tg, size=30, title='python',
                   hl=[(1, at('p8', 'only the learning'), T['p8'][1] + 0.4)])
        for col_i, (lab, rows, colr, t0) in enumerate((('lr = 0.1', R01, (0.5, 1, 0.6), at('p8', 'in code')),
                                                       ('lr = 1.5', R15, RED, at('p8', 'only the learning')))):
            x = 300 + col_i * 480
            chalk(c, lab, x, 700, 50, appear(tg, t0), colr)
            for k, (s, w, e) in enumerate(rows):
                chalk(c, '%d   %s   %s' % (s, fmt(w), fmt(e)), x, 760 + k * 48, 38, appear(tg, t0 + 0.25 * k, 0.2), CH, maxw=440)
        return
    # ---- F: too small / just right / too big
    panels = (('too small', R001, 'crawls', CYAN, at('p9', 'too small')),
              ('just right', R01, 'learns', (0.5, 1, 0.6), at('p9', 'too big') + 1.3),
              ('too big', R15, 'explodes', RED, at('p9', 'too big')))
    for k, (nm, rows, verdict, colr, t0) in enumerate(panels):
        a = appear(tg, t0)
        if a <= 0: continue
        x0 = 90 + k * 310; P = Plot(x0 + 20, 380, x0 + 260, 640, (0, 7), (0, 10))
        axes(c, P, a)
        es = [9] + [r[2] for r in rows]
        kk = clamp((tg - t0) / 1.2); n = min(7, 1 + int(7 * kk))
        c.move_to(P.X(0), P.Y(min(10.5, es[0])))
        for s in range(1, n + 1): c.line_to(P.X(s), P.Y(min(10.5, es[s])))
        c.set_source_rgba(*colr, a); c.set_line_width(6); c.stroke()
        chalk(c, nm, x0 + 140, 350, 42, a, colr)
        chalk(c, verdict, x0 + 140, 700, 46, appear(tg, t0 + 1.0), colr)
    chalk(c, 'error vs step', 540, 760, 40, appear(tg, T['p9'][0]), CH)
    chalk(c, 'try: 0.1   0.01   0.001', 540, 850, 60, appear(tg, at('p9', 'try a few')), YEL, maxw=900)
    chalk(c, 'keep the one that falls steadily', 540, 930, 48, appear(tg, at('p9', 'keep the one')), CH, maxw=900)
    stamp(c, 540, 1040, 'LEARNING RATE', (tg - T['p10'][0]) / 0.3, size=70, col='#f2a03a', rot=-0.05)


# ------------------------------------------------------------------ who points where
def setup():
    p = VL.point
    p('h2', 'one tiny', (540, 600))
    p('p2', 'slope', (PS.X(0.4), PS.Y(err(0.4)))); p('p2', 'the learning rate', (540, 900))
    p('p3', None, (PS.X(0), PS.Y(9))); p('p3', 'slope', (540, 850))
    p('p4', None, (880, 420)); p('p4', 'new w', (540, 850))
    p('p6', None, (860, 420)); p('p7', None, (PW.X(9), PW.Y(36))); p('p7', 'eighteen', (540, 1020))
    p('p10', None, (540, 1050))
    rb = VL.robot_board
    rb(T['k1'][0] - 0.5, T['k1'][1] + 0.2, (540, 920)); rb(T['k2'][0] - 0.5, T['k2'][1] + 0.2, (540, 960))
    rb(T['k3'][0] - 0.5, T['k3'][1] + 0.2, (540, 840)); rb(T['k4'][0] - 0.5, T['k4'][1] + 0.2, (540, 1080))
    VL.high_five(T['k2'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'shocked'), ('k1', 'happy'), ('k2', 'happy'), ('k3', 'shocked'), ('k4', 'shocked'), ('k5', 'happy')):
        if during(i, 0.4): rk['mood'] = m
    if during('h1', 0.2): rk.update(armL=2.4, armR=-2.4 if VL.board_k(tg)[0] < 0.3 else rk.get('armR', -0.25))
    if during('h2', 0.2): tk['mood'] = 'happy'
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, 'ONE NUMBER BROKE MY AI', hook=lambda c_: hook_banner(c_, tg, [('ONE NUMBER', YEL, 110, 0), ('DID THIS', RED, 110, 0.2)], T['h2'][0], T['h2'][1] - 0.6))


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)])])
E.SHAKES[:] = [(BOOM, 28), (at('k3', 'nine'), 10), (at('k4', 'higher and higher'), 14)]


def plan_sfx():
    s = sfx
    for k in range(1, 8): s(STEP_T[k], 'plink_hi', 0.4 + 0.08 * k)
    s(BOOM, 'burst'); s(BOOM + 0.1, 'trombone', 0.5); s(T['h2'][0], 'whoosh', 0.7)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    s(T['p1'][0] + 0.2, 'sweep', 0.6); s(at('p1', 'the best'), 'ding', 0.6)
    s(at('p2', 'step downhill'), 'slide', 0.6)
    s(at('k1', 'minus six'), 'ding'); s(at('k2', 'zero point six'), 'boing', 0.6); s(at('k2', 'error drops'), 'chime')
    for k in range(1, 7): s(at('p5', 'repeat') + 0.45 * k, 'plink', 0.4)
    s(at('k3', 'nine'), 'boing'); s(at('k4', 'minus nine'), 'boing'); s(at('k4', 'bouncing'), 'boing'); s(at('k4', 'higher and higher'), 'burst', 0.6)
    for k in range(3): s(T['p8'][0] + 0.2 + k * 0.8, 'typing')
    for k in range(7): s(at('p8', 'only the learning') + 0.25 * k, 'tick', 0.5 + 0.07 * k)
    s(at('p9', 'too small'), 'pop'); s(at('p9', 'too big'), 'burst', 0.5); s(at('p9', 'too big') + 1.3, 'chime', 0.6)
    s(T['k5'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [at('h1', 'thirty') + 0.3, BOOM + 0.4, T['h2'][0] + 0.8, at('h2', 'watch') + 0.3, at('p1', 'the best') + 1.0, at('p2', 'step downhill') + 0.8,
            at('k1', 'minus six') + 0.4, at('k2', 'error drops') + 0.8, at('p5', 'repeat') + 3.3, at('k3', 'nine') + 0.3, at('p7', 'eighteen') + 0.4,
            at('k4', 'higher and higher') + 1.2, at('p8', 'only the learning') + 2.0, at('p9', 'too big') + 1.5, at('p9', 'keep the one') + 1.0,
            T['k5'][0] + 0.5, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=31, bpm=100),
            audition_args=('TEACHER', TEACHER_CANDIDATES))
