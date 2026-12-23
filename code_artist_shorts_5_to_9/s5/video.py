"""
SHORT 5 (9:16, about 2 min): 50 RULES, ALL FAILED (rules vs examples) - The Code Artist, from ML Part 1
Hook: hand-written rules for a ripe mango keep breaking.  One concept: machine learning finds the rule from examples.
By hand: six mangoes on a softness line, try cuts at 3, 5, 7 and count mistakes (1, 0, 2).
Code: DecisionTreeClassifier(max_depth=1) learns the cut at 5.0 and calls a new mango ripe.

Usage:  python video.py all   -> short_rules.mp4 + .srt     |   python video.py stills | render | mix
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
from sklearn.tree import DecisionTreeClassifier
SOFT = [2, 3, 4, 6, 7, 8]; RIPE_Y = [0, 0, 0, 1, 1, 1]
TREE = DecisionTreeClassifier(max_depth=1).fit([[s] for s in SOFT], RIPE_Y)
CUT = float(TREE.tree_.threshold[0]); NEW_PRED = int(TREE.predict([[6.5]])[0])
mistakes = lambda cut: sum(int(s > cut) != y for s, y in zip(SOFT, RIPE_Y))

L = [
    ('h1', 'MODEL', "I wrote fifty rules to spot a ripe mango. Every single one failed!", None, 0.15),
    ('h2', 'TEACHER', "Because the smartest programs today don't follow rules. They learn them. Watch.", None, 0.3),
    ('p1', 'TEACHER', "Rule one. If it's yellow, it's ripe.", None, 0.2),
    ('k1', 'MODEL', "But some ripe mangoes stay green!", None, 0.2),
    ('p2', 'TEACHER', "Rule two. If it's soft, it's ripe.", None, 0.2),
    ('k2', 'MODEL', "But a bruised mango is soft too. Now I need a rule for my rule!", None, 0.3),
    ('p3', 'NAR', "That's the old way. A person writes the rules, and the computer follows them. Machine learning flips it. You give it examples with the answers, and it finds the rule itself.", None, 0.2),
    ('p4', 'TEACHER', "Here are six mangoes. Softness scores two, three, four, six, seven and eight. The first three are unripe. The last three are ripe.", None, 0.2),
    ('p5', 'TEACHER', "Let's find the rule the way a machine does. Guess a cut, and count the mistakes. Try ripe if softness is above three.", None, 0.2),
    ('k3', 'MODEL', "Four is above three, but four is unripe. One mistake.", None, 0.2),
    ('p6', 'TEACHER', "Now try above five.", None, 0.2),
    ('k4', 'MODEL', "Six, seven and eight are ripe. Two, three and four are not. Zero mistakes!", None, 0.2),
    ('p7', 'TEACHER', "And above seven?", None, 0.2),
    ('k5', 'MODEL', "Only eight counts as ripe, so six and seven are wrong. Two mistakes.", None, 0.3),
    ('p8', 'NAR', "Try many rules, count the mistakes, keep the best one. That's the heart of learning. In code, a decision tree does exactly this search, and finds the cut at five.", None, 0.3),
    ('p9', 'TEACHER', "Now a new mango arrives, with softness six point five. Nobody wrote a rule by hand, and the model still says ripe.", None, 0.2),
    ('k6', 'MODEL', "So I don't write rules anymore. I learn them. That sounds like a promotion!", None, 0.2),
    ('p10', 'TEACHER', "Follow for more, and watch the full lesson on The Code Artist!", None, 1.2),
]

SH = Show(HERE, L, VOICES, 'short_rules.mp4')
at, T = SH.at, SH.T
VL = VLesson(SH); sfx = SH.sfx


def during(i, pad=0.3): return T[i][0] - pad <= E.TNOW <= T[i][1] + pad


def mango(c, x, y, r, col, a=1.0, bruise=False, tick=None):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(-0.4); c.scale(1, 0.72)
    c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fs(c, col, 4, a)
    line(c, x + r * 0.5, y - r * 0.55, x + r * 0.75, y - r * 0.85, 5, rgb('#5a3d25'), a)
    if bruise: c.arc(x - r * 0.2, y + r * 0.1, r * 0.28, 0, 2 * math.pi); fill(c, rgb('#5a3a2a'), 0.8 * a)
    if tick is not None: chalk(c, 'ripe' if tick else 'unripe', x, y + r + 40, 34, a, (0.5, 1, 0.6) if tick else RED)


YELLOW, GREEN = rgb('#f2c53d'), rgb('#7cbf4a')
NL = Plot(110, 620, 970, 700, (0, 10), (0, 1))          # softness number line


def board(c, tg):
    # ---- hook: rules pile up and get crossed out
    if tg < T['p1'][0] - 0.2:
        rules = ['IF yellow -> ripe', 'IF soft -> ripe', 'IF smells sweet...', 'IF not bruised...', 'IF Tuesday...?', 'RULE 50: ???']
        for k, r in enumerate(rules):
            t0 = 0.05 + k * (at('h1', 'every single') - 0.05) / len(rules)
            a = appear(tg, t0, 0.2)
            chalk(c, r, 540, 350 + k * 110, 58, a, CH)
            kx = appear(tg, at('h1', 'failed') + k * 0.08, 0.15)
            if kx > 0: line(c, 300, 330 + k * 110, 300 + 480 * kx, 340 + k * 110, 8, RED)
        return
    # ---- rules and their exceptions
    if tg < T['p3'][0] - 0.2:
        chalk(c, 'RULE 1: yellow -> ripe', 540, 350, 56, appear(tg, T['p1'][0] + 0.3), YEL)
        mango(c, 300, 500, 70, YELLOW, appear(tg, T['p1'][0] + 0.5), tick=1)
        mango(c, 760, 500, 70, GREEN, appear(tg, at('k1', 'green')), tick=1)
        chalk(c, 'but...', 540, 510, 50, appear(tg, at('k1', 'but')), RED)
        chalk(c, 'RULE 2: soft -> ripe', 540, 730, 56, appear(tg, T['p2'][0] + 0.3), YEL)
        mango(c, 300, 880, 70, YELLOW, appear(tg, T['p2'][0] + 0.5), tick=1)
        mango(c, 760, 880, 70, YELLOW, appear(tg, at('k2', 'bruised')), bruise=True, tick=0)
        chalk(c, 'soft too!', 540, 890, 50, appear(tg, at('k2', 'soft too')), RED)
        return
    # ---- old way vs machine learning
    if tg < T['p4'][0] - 0.2:
        for k, (lab, items, out, t0, col) in enumerate((('OLD WAY', ('rules', 'data'), 'answers', at('p3', 'old way'), CH),
                                                         ('MACHINE LEARNING', ('data', 'answers'), 'RULES', at('p3', 'flips it'), YEL))):
            a = appear(tg, t0); y0 = 360 + k * 380
            chalk(c, lab, 540, y0, 58, a, col)
            for j, it in enumerate(items):
                rr(c, 110 + j * 260, y0 + 50, 220, 100, 18); fs(c, CYAN, 4, a); chalk(c, it, 220 + j * 260, y0 + 115, 46, a, INK)
            line(c, 600, y0 + 100, 700, y0 + 100, 6, CH, a); poly(c, [(700, y0 + 85), (700, y0 + 115), (725, y0 + 100)]); fill(c, CH, a)
            rr(c, 740, y0 + 50, 230, 100, 18); fs(c, (0.5, 1, 0.6) if k else YEL, 4, appear(tg, t0 + 0.6))
            chalk(c, out, 855, y0 + 115, 46, appear(tg, t0 + 0.6), INK)
        stamp(c, 540, 1060, 'FLIPPED', (tg - at('p3', 'finds the rule')) / 0.3, size=70, col='#f2a03a', rot=-0.05)
        return
    # ---- six mangoes on a number line, try cuts
    if tg < T['p8'][0] - 0.2:
        axes_a = appear(tg, T['p4'][0])
        line(c, NL.X(0), NL.b[1] + 40, NL.X(10), NL.b[1] + 40, 5, CH, axes_a)
        for v in range(0, 11): chalk(c, str(v), NL.X(v), NL.b[1] + 90, 34, axes_a, CH)
        chalk(c, 'softness', 540, NL.b[1] + 150, 40, axes_a, CYAN)
        for k, (s, yv) in enumerate(zip(SOFT, RIPE_Y)):
            a = appear(tg, at('p4', 'two, three') + k * 0.35)
            mango(c, NL.X(s), NL.b[1] - 40, 42, YELLOW if yv else GREEN, a)
            lab = appear(tg, at('p4', 'the first three') if not yv else at('p4', 'the last three'))
            chalk(c, 'ripe' if yv else 'unripe', NL.X(s), NL.b[1] - 110, 30, lab, (0.5, 1, 0.6) if yv else RED)
        cuts = [(3, at('p5', 'above three'), 'k3'), (5, at('p6', 'above five'), 'k4'), (7, at('p7', 'above seven'), 'k5')]
        cur = None
        for cut, t0, kid in cuts:
            if tg >= t0: cur = (cut, t0, kid)
        if cur:
            cut, t0, kid = cur
            kx = ease((tg - t0) / 0.5)
            prev = {3: 3, 5: 3, 7: 5}[cut]; xx = NL.X(lerp(prev, cut, kx))
            line(c, xx, NL.b[1] - 200, xx, NL.b[1] + 60, 7, RED)
            chalk(c, 'ripe if > %d' % cut, xx, NL.b[1] - 220, 40, 1, RED)
            for s, yv in zip(SOFT, RIPE_Y):
                if int(s > cut) != yv and tg > T[kid][0] + 0.3:
                    c.arc(NL.X(s), NL.b[1] - 40, 58, 0, 2 * math.pi); c.set_source_rgba(*RED, 0.9); c.set_line_width(6); c.stroke()
        rows = [(3, 'k3'), (5, 'k4'), (7, 'k5')]
        for j, (cut, kid) in enumerate(rows):
            a = appear(tg, at(kid, 'mistake'))
            m = mistakes(cut)
            chalk(c, 'cut %d:  %d mistake%s' % (cut, m, '' if m == 1 else 's'), 540, 900 + j * 70, 52, a, (0.5, 1, 0.6) if m == 0 else CH)
        return
    # ---- code
    if tg < T['p9'][0] - 0.2:
        src = ("from sklearn.tree import DecisionTreeClassifier\n"
               "X = [[2], [3], [4], [6], [7], [8]]   # softness\n"
               "y = [0, 0, 0, 1, 1, 1]               # 1 = ripe\n"
               "tree = DecisionTreeClassifier(max_depth=1).fit(X, y)\n"
               "print(tree.tree_.threshold[0])       # the cut it learned")
        code_panel(c, IX0 + 12, IY0 + 20, IX1 - IX0 - 24, 430, src, T['p8'][0], T['p8'][0] + 2.4, tg, size=28,
                   out_lines=['%.1f' % CUT], t_out=at('p8', 'finds the cut'), hl=[(3, at('p8', 'decision tree'), T['p8'][1] + 0.3)])
        chalk(c, 'try rules -> count mistakes', 540, 860, 56, appear(tg, at('p8', 'try many')), CH, maxw=900)
        chalk(c, '-> keep the best', 540, 940, 56, appear(tg, at('p8', 'keep the best')), YEL)
        return
    # ---- the new mango
    line(c, NL.X(0), NL.b[1] + 40, NL.X(10), NL.b[1] + 40, 5, CH)
    for v in range(0, 11): chalk(c, str(v), NL.X(v), NL.b[1] + 90, 34, 1, CH)
    for s, yv in zip(SOFT, RIPE_Y): mango(c, NL.X(s), NL.b[1] - 40, 42, YELLOW if yv else GREEN, 0.5)
    line(c, NL.X(CUT), NL.b[1] - 200, NL.X(CUT), NL.b[1] + 60, 7, (0.5, 1, 0.6))
    chalk(c, 'learned cut: %.1f' % CUT, NL.X(CUT), NL.b[1] - 220, 40, 1, (0.5, 1, 0.6))
    kn = appear(tg, at('p9', 'six point five'))
    if kn > 0:
        star(c, NL.X(6.5), NL.b[1] - 130, 34 * back((tg - at('p9', 'six point five')) / 0.3) + 0.1, 15); fs(c, (1, 1, 1), 4)
        chalk(c, 'new: 6.5', NL.X(6.5) + 50, NL.b[1] - 170, 40, kn, CH, 'l')
    stamp(c, 540, 380, 'RIPE' if NEW_PRED else 'UNRIPE', (tg - at('p9', 'says ripe')) / 0.25, size=100, col='#f2a03a', rot=-0.06)
    chalk(c, 'rule learned, not written', 540, 960, 58, appear(tg, at('k6', 'learn them')), YEL, maxw=900)
    stamp(c, 540, 1050, 'MACHINE LEARNING', (tg - at('p10', 'follow')) / 0.3, size=64, col='#f2a03a', rot=-0.04)


def setup():
    p = VL.point
    p('h2', 'learn them', (540, 600)); p('p1', None, (540, 350)); p('p2', None, (540, 730))
    p('p4', None, (540, 600)); p('p5', 'above three', (NL.X(3), 520)); p('p6', None, (NL.X(5), 520)); p('p7', None, (NL.X(7), 520))
    p('p9', None, (NL.X(6.5), 490))
    rb = VL.robot_board
    rb(T['k3'][0] - 0.5, T['k3'][1] + 0.2, (NL.X(4), 600)); rb(T['k4'][0] - 0.5, T['k4'][1] + 0.2, (NL.X(6), 600))
    rb(T['k5'][0] - 0.5, T['k5'][1] + 0.2, (NL.X(7), 600))
    VL.high_five(T['k4'][1] + 0.1); VL.high_five(T['p10'][1] - 0.2)


setup()


def lesson(c, t, tg):
    rk, tk = {}, {}
    for i, m in (('h1', 'angry'), ('k1', 'worried'), ('k2', 'angry'), ('k3', 'neutral'), ('k4', 'happy'), ('k5', 'neutral'), ('k6', 'happy')):
        if during(i, 0.4): rk['mood'] = m
    hk = lambda c_: (hook_banner(c_, tg, [('50 RULES', YEL, 110, 0), ('ALL FAILED', RED, 110, 0.25)], 0.05, at('h1', 'failed') + 0.6),
                     hook_banner(c_, tg, [('DON\'T WRITE RULES.', CH, 80, 0), ('LEARN THEM.', (0.5, 1, 0.6), 110, 0.3)],
                                 at('h2', "don't"), T['h2'][1] + 0.3))
    classroom_v(c, tg, board, VL.people(tg, rk, tk))
    VL.fin(c, tg, '50 RULES. ALL FAILED.', hook=hk)


SCENES = build_scenes(SH, [('h1', lesson, 'lesson', 'room',
                             lambda a, b: [k for k in VL.camera(a, b) if k[0] > T['h1'][1]] + [(a, 540, 960, 1.0)])])
E.SHAKES[:] = [(at('h1', 'failed'), 18), (at('k2', 'rule for my rule'), 10)]


def plan_sfx():
    s = sfx
    for k in range(6): s(0.05 + k * (at('h1', 'every single') - 0.05) / 6, 'chalk', 0.5)
    for k in range(6): s(at('h1', 'failed') + k * 0.08, 'scratch', 0.4)
    s(at('h1', 'failed'), 'trombone', 0.6); s(at('h2', "don't"), 'whoosh', 0.7)
    for a_, b_, _ in VL.board: s(a_ + 0.4, 'chalk', 0.5)
    for h in VL.fives: s(h, 'clap', 0.9)
    s(T['p1'][0] + 0.3, 'chalk'); s(at('k1', 'green'), 'buzz', 0.5); s(T['p2'][0] + 0.3, 'chalk'); s(at('k2', 'bruised'), 'buzz', 0.5)
    s(at('p3', 'old way'), 'sweep', 0.6); s(at('p3', 'flips it'), 'swish'); s(at('p3', 'finds the rule'), 'thud', 0.6)
    for k in range(6): s(at('p4', 'two, three') + k * 0.35, 'pop', 0.5)
    for w0, kid in (('p5', 'k3'), ('p6', 'k4'), ('p7', 'k5')): s(at(w0, 'above'), 'slide', 0.5)
    s(at('k3', 'mistake'), 'buzz', 0.5); s(at('k4', 'zero mistakes'), 'chime'); s(at('k5', 'two mistakes'), 'buzz', 0.5)
    for k in range(3): s(T['p8'][0] + k * 0.8, 'typing')
    s(at('p8', 'finds the cut'), 'ding')
    s(at('p9', 'six point five'), 'pop'); s(at('p9', 'says ripe'), 'thud')
    s(T['k6'][1] + 0.1, 'rimshot', 0.5); s(T['p10'][0], 'thud', 0.6)


plan_sfx()


def stills_times():
    return [0.4, at('h1', 'failed') + 0.4, at('h2', 'learn them') + 0.3, at('k1', 'green') + 0.5, at('k2', 'soft too') + 0.5,
            at('p3', 'finds the rule') + 0.6, at('p4', 'last three') + 1.0, at('k3', 'mistake') + 0.4, at('k4', 'zero mistakes') + 0.4,
            at('k5', 'two mistakes') + 0.4, at('p8', 'finds the cut') + 0.8, at('p9', 'says ripe') + 0.5, T['k6'][0] + 0.5, T['p10'][1] - 0.1]


if __name__ == '__main__':
    SH.main(os.path.abspath(__file__), SCENES, stills_times, dict(mood='warm', seed=35, bpm=96))
