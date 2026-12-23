"""
SHORT 9 (9:16, about 2 min): HOW AI FINDS ITS WAY IN THE DARK (gradient descent) - The Code Artist, from ML Part 1
Hook: lost on a mountain in a blackout.  One concept: feel the slope (gradient), step downhill, repeat.
By hand: loss 0.67 at w=1, nudge to 1.01 -> 0.63, gradient -3.33, new w = 1 - 0.1 x (-3.33) = 1.33, b -> 1.13, loss 0.09.
Code: the gradient descent loop; after 200 steps w 1.5, b 0.67, loss 0.056 (all computed below).

Usage:  python video.py all   -> short_gradient.mp4 + .srt     |   python video.py stills | render | mix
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

# ------------------------------------------------------------------ the real numbers
x = np.array([1, 2, 3.]); y = np.array([2, 4, 5.])
LOSS = lambda w, b: float(np.mean((w * x + b - y) ** 2))
L0, LN = LOSS(1, 1), LOSS(1.01, 1)
e = x + 1 - y; GW, GB = float(2 * np.mean(e * x)), float(2 * np.mean(e))
W1, B1 = 1 - 0.1 * GW, 1 - 0.1 * GB; L1 = LOSS(W1, B1)
w, b, PATH = 1.0, 1.0, [(1.0, 1.0, L0)]
for s in range(200):
    e = w * x + b - y; w -= 0.1 * 2 * np.mean(e * x); b -= 0.1 * 2 * np.mean(e); PATH.append((w, b, LOSS(w, b)))
WF, BF, LF = PATH[-1]

L = [
    ('h1', 'MODEL', "I'm on a mountain. In a blackout. I can't see a thing. How do I get down?!", None, 0.15),
    ('h2', 'TEACHER', "Feel the ground with your foot, and step downhill. That's exactly how every A I learns. Watch.", None, 0.3),
    ('p1', 'NAR', "Here the mountain is the loss: how wrong our rent model is. Right now, with w equal to one, the loss is zero point six seven. We want the bottom.", None, 0.2),
    ('p2', 'TEACHER', "Step one: feel the slope. Nudge w a tiny bit, from one to one point zero one, and check the loss again.", None, 0.2),
    ('k1', 'MODEL', "Zero point six three. It went down!", None, 0.2),
    ('p3', 'TEACHER', "So making w bigger goes downhill. The exact slope is called the gradient. Here, it's minus three point three three.", None, 0.2),
    ('k2', 'MODEL', "Minus means the loss falls when w rises. So w should go up.", None, 0.2),
    ('p4', 'TEACHER', "Step two: take a step. New w is w, minus learning rate times gradient. Use a learning rate of zero point one.", None, 0.2),
    ('k3', 'MODEL', "One, minus zero point one times minus three point three three. One point three three!", None, 0.2),
    ('p5', 'NAR', "Do the same for b, and it moves from one to one point one three. Now check the loss.", None, 0.2),
    ('k4', 'MODEL', "From zero point six seven... to zero point zero nine! In one step!", None, 0.3),
    ('p6', 'NAR', "Repeat: feel the slope, step downhill. After two hundred steps, w settles at one point five, b at zero point six seven, and the loss at zero point zero five six. The bottom of the valley.", None, 0.2),
    ('p7', 'NAR', "That loop is called gradient descent. In code, it's a few lines inside a for loop.", None, 0.3),
    ('p8', 'TEACHER', "Every A I you've used was trained by some version of this loop. Feel the slope, step downhill, repeat.", None, 0.2),
    ('k5', 'MODEL', "Feel, step, repeat. I could do this in the dark. Literally.", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_gradient.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


# loss as a function of w (b fixed at 1 for the picture), a valley drawn on the board
PV = Plot(130, 330, 960, 700, (0.4, 2.4), (0, 1.6))
lw = lambda w_: LOSS(w_, 1.0)


def valley(c, a=1.0):
    axes(c, PV, a, 'w', 'loss')
    c.save(); c.rectangle(PV.b[0], PV.b[1] - 10, PV.b[2] - PV.b[0], PV.b[3] - PV.b[1] + 10); c.clip()
    c.move_to(PV.X(0.4), PV.Y(lw(0.4)))
    for k in range(1, 121):
        w_ = 0.4 + 2.0 * k / 120; c.line_to(PV.X(w_), PV.Y(lw(w_)))
    c.set_source_rgba(*CYAN, a); c.set_line_width(6); c.stroke(); c.restore()


def walker(c, w_, a=1.0):
    """a tiny robot-ball standing on the curve"""
    px, py = PV.X(w_), PV.Y(lw(w_))
    c.arc(px, py - 20, 20, 0, 2 * math.pi); fs(c, RED, 4, a)
    c.arc(px - 6, py - 24, 3, 0, 2 * math.pi); fill(c, INK, a); c.arc(px + 6, py - 24, 3, 0, 2 * math.pi); fill(c, INK, a)


def board(c, tg):
    # ---- hook: pitch-black mountain, a torch circle, a foot feeling the ground
    if tg < T['p1'][0] - 0.2:
        c.rectangle(IX0, IY0, IX1 - IX0, IY1 - IY0); fill(c, (0.02, 0.03, 0.05))
        pts = [(IX0, 900), (260, 560), (420, 700), (600, 420), (820, 820), (IX1, 1000), (IX1, IY1), (IX0, IY1)]
        k = appear(tg, at('h2', 'feel'))
        poly(c, pts); fill(c, rgb('#1d2a3a'), 0.25 + 0.5 * k)
        sx, sy = 600 + 60 * clamp((tg - at('h2', 'step downhill')) / 1.0), 420 + 120 * clamp((tg - at('h2', 'step downhill')) / 1.0)
        glow(c, sx, sy, 160, (1, 0.95, 0.7), 0.35 * (0.5 + 0.5 * k))
        c.arc(sx, sy - 30, 26, 0, 2 * math.pi); fs(c, RED, 4)
        c.arc(sx - 7, sy - 34, 4, 0, 2 * math.pi); fill(c, (1, 1, 1)); c.arc(sx + 7, sy - 34, 4, 0, 2 * math.pi); fill(c, (1, 1, 1))
        chalk(c, '?', sx + 40, sy - 70, 80, 1 - k, YEL)
        if k > 0:
            line(c, sx + 40, sy + 30, sx + 130, sy + 110, 7, YEL, k)
            poly(c, [(sx + 140, sy + 120), (sx + 110, sy + 115), (sx + 132, sy + 92)]); fill(c, YEL, k)
            chalk(c, 'downhill', sx + 120, sy + 180, 50, k, YEL)
        return
    if tg < T['p7'][0] - 0.2:
        valley(c, appear(tg, T['p1'][0]))
        wpos = 1.0
        if tg > at('k3', 'one point three three'): wpos = lerp(1.0, W1, ease((tg - at('k3', 'one point three three')) / 0.6))
        if tg > T['p6'][0]:
            k = clamp((tg - T['p6'][0]) / 4.0); n = int(200 * k)
            wpos = PATH[min(n, 200)][0]
            for j in range(0, n, 12): c.arc(PV.X(PATH[j][0]), PV.Y(lw(PATH[j][0])) - 20, 6, 0, 2 * math.pi); fill(c, YEL, 0.5)
        walker(c, wpos)
        if tg < T['p6'][0] - 0.2:
            chalk(c, 'w = 1:  loss %.2f' % L0, 540, 770, 56, appear(tg, at('p1', 'zero point six seven')), CH)
            chalk(c, 'w = 1.01:  loss %.2f' % LN, 540, 840, 56, appear(tg, at('k1', 'zero point six three')), (0.5, 1, 0.6))
            if tg < T['p4'][0] - 0.2:
                chalk(c, 'gradient = %.2f' % GW, 540, 930, 62, appear(tg, at('p3', 'gradient')), YEL)
                chalk(c, 'minus -> make w bigger', 540, 1020, 52, appear(tg, at('k2', 'w should go up')), CYAN, maxw=900)
                ka = appear(tg, at('p2', 'nudge'))
                if ka > 0 and tg < T['p4'][0]:
                    line(c, PV.X(1.0), PV.Y(lw(1.0)) - 60, PV.X(1.15), PV.Y(lw(1.15)) - 60, 6, YEL, ka)
            else:
                board_clear(c, IX0, 880, IX1, IY1)
                chalk(c, 'new w = w - lr x gradient', 540, 930, 54, appear(tg, at('p4', 'new w')), CH, maxw=900)
                chalk(c, '= 1 - 0.1 x (%.2f) = %.2f' % (GW, W1), 540, 1000, 54, appear(tg, at('k3', 'one, minus')), YEL, maxw=900)
                chalk(c, 'b: 1 -> %.2f' % B1, 300, 1070, 48, appear(tg, at('p5', 'do the same')), CYAN)
                chalk(c, 'loss %.2f -> %.2f' % (L0, L1), 740, 1070, 48, appear(tg, at('k4', 'zero point zero nine')), (0.5, 1, 0.6))
        else:
            chalk(c, 'step %d' % min(200, int(200 * clamp((tg - T['p6'][0]) / 4.0))), 540, 790, 56, 1, CH)
            chalk(c, 'w %.2f   b %.2f' % (WF, BF), 540, 900, 60, appear(tg, at('p6', 'w settles')), YEL)
            chalk(c, 'loss %.3f' % LF, 540, 990, 62, appear(tg, at('p6', 'zero point zero five six')), (0.5, 1, 0.6))
            stamp(c, 540, 1070, 'BOTTOM', (tg - at('p6', 'bottom of')) / 0.25, size=70, col='#f2a03a', rot=-0.05)
        return
    if tg < T['p8'][0] - 0.2:
        src = ("import numpy as np\n"
               "x = np.array([1, 2, 3]); y = np.array([2, 4, 5])\n"
               "w, b, lr = 1.0, 1.0, 0.1\n"
               "for step in range(200):\n"
               "    err = w * x + b - y\n"
               "    w -= lr * 2 * np.mean(err * x)    # gradient for w\n"
               "    b -= lr * 2 * np.mean(err)        # gradient for b\n"
               "print(round(w, 2), round(b, 2))")
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 560, src, T['p7'][0], T['p7'][0] + 2.6, tg, size=27,
                   out_lines=['%.2f %.2f' % (WF, BF)], t_out=at('p7', 'for loop'), hl=[(5, at('p7', 'gradient descent'), T['p7'][1] + 0.3)])
        chalk(c, 'feel the slope -> step -> repeat', 540, 960, 52, appear(tg, at('p7', 'a few lines')), YEL, maxw=900)
        return
    for k, (nm, w0) in enumerate((('FEEL THE SLOPE', 'feel the slope'), ('STEP DOWNHILL', 'step downhill'), ('REPEAT', 'repeat'))):
        a = appear(tg, at('p8', w0)); rr(c, 190, 360 + k * 170, 700, 120, 20); fs(c, (YEL, CYAN, (0.5, 1, 0.6))[k], 4, a)
        chalk(c, nm, 540, 440 + k * 170, 58, a, INK)
    stamp(c, 540, 1010, 'GRADIENT DESCENT', (tg - at('p10', 'follow')) / 0.3, size=66, col='#f2a03a', rot=-0.04)


def setup():
    p = VL.point
    p('h2', 'downhill', (700, 560)); p('p2', None, (PV.X(1.0), PV.Y(lw(1.0)))); p('p2', 'check', (540, 840)); p('p3', 'gradient', (540, 930))
    p('p4', None, (540, 930)); p('p8', None, (540, 420)); p('p8', 'step downhill', (540, 590)); p('p8', 'repeat.', (540, 760))
    rb = VL.robot_board
    rb(T['k1'][0] - 0.5, T['k1'][1] + 0.2, (540, 850)); rb(T['k3'][0] - 0.5, T['k3'][1] + 0.2, (540, 1000))
    rb(T['k4'][0] - 0.5, T['k4'][1] + 0.2, (740, 1070))
    VL.high_five(T['k4'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'worried'), ('k1', 'happy'), ('k2', 'neutral'), ('k3', 'happy'), ('k4', 'shocked'), ('k5', 'happy')):
        if during(i, 0.4): rk['mood'] = m
    if during('h1', 0.2): rk['shades'] = False
    hk = lambda c_: (hook_banner(c_, tg, [('LOST IN THE DARK', CH, 90, 0), ('HOW DO YOU GET DOWN?', YEL, 80, 0.3)], 0.05, T['h1'][1] + 0.2, y=1000),
                     hook_banner(c_, tg, [('THIS IS HOW', CH, 84, 0), ('EVERY AI LEARNS', YEL, 96, 0.25)], at('h2', 'exactly'), T['h2'][1] + 0.3, y=1000))
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, 'HOW AI LEARNS IN THE DARK', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)])])
E.SHAKES[:] = [(at('h1', 'blackout'), 10), (at('k4', 'zero point zero nine'), 10)]


def plan_sfx():
    s = sfx
    s(0.05, 'groan', 0.4); s(at('h1', 'blackout'), 'thud', 0.7); s(at('h1', 'how do i'), 'whistle', 0.4)
    s(at('h2', 'feel'), 'rustle', 0.6); s(at('h2', 'step downhill'), 'slide', 0.6); s(at('h2', 'exactly'), 'whoosh', 0.7)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    s(T['p1'][0] + 0.2, 'sweep', 0.6); s(at('p2', 'nudge'), 'tick'); s(at('k1', 'went down'), 'ding')
    s(at('p3', 'gradient'), 'chalk'); s(at('k3', 'one point three three'), 'slide', 0.6)
    s(at('k4', 'zero point zero nine'), 'chime'); s(at('k4', 'zero point zero nine') + 0.05, 'applause', 0.35)
    for k in range(16): s(T['p6'][0] + k * 0.25, 'tick', 0.4)
    s(at('p6', 'bottom of'), 'thud', 0.7)
    for k in range(3): s(T['p7'][0] + k * 0.8, 'typing')
    for w0 in ('feel the slope', 'step downhill', 'repeat'): s(at('p8', w0), 'pop', 0.6)
    s(T['k5'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.4, T['h1'][1] - 0.3, at('h2', 'step downhill') + 0.8, at('p1', 'zero point six seven') + 0.8, at('k1', 'went down') + 0.4,
            at('k2', 'go up') + 0.5, at('k3', 'one point three three') + 0.8, at('k4', 'zero point zero nine') + 0.5, at('p6', 'bottom of') + 0.6,
            at('p7', 'for loop') + 0.6, at('p8', 'repeat.') + 0.5, T['k5'][0] + 0.5, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=39, bpm=92))
