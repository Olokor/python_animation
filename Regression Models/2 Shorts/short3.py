"""SHORT 3 - polynomial regression and overfitting. python short3.py all"""
from kit import *
S = Short(__file__, 3, 'It Scored 10 Out of 10 Then Predicted Minus 10', '10/10... THEN -10', """
h1 R I got ten out of ten! Then they asked one more question, and I said minus ten.
h2 T The scale goes from zero to five. This is the most famous mistake in A I.
a1 N Ten people drank coffee, and we measured their focus. It goes up, and then too much coffee brings it down.
a2 T A straight line can't bend, so it misses. Let's add a squared column. Now the model can bend once.
a3 R That looks right!
a4 T But you wanted a perfect score. So you used nine bends.
a5 R It touches every single dot. Zero mistakes!
b1 N Now ask for four cups. The simple curve says about one. The perfect curve says minus ten.
b2 N It didn't learn about coffee. It memorised ten people. That's called overfitting.
c1 T So we test on thirty new people. The simple curve is off by about half a point. The perfect one is off by two point four.
c2 R Five times worse. With a perfect score!
d1 T Look inside, and you'll see the warning sign. The simple model's weights are about four, and minus one. The perfect one's go up to fifteen hundred.
d2 R I wasn't smart. I was just very, very tense.
d3 T """ + END, ('#e63946', '#ffb703', '10 / 10', 'THEN: -10', lambda c: None), 33, 'tense', 104)
T, at = S.T, S.at; PH = Plot(170, 340, 930, 800, (0, 4.4), (-11, 10.5))
def hk(c, tg): axes(c, PH, 1, 'cups', 'focus'); curve(c, PH, D.PM[9], D.px[0], 4, CYAN, clamp(tg / 3)); pts(c, PH, D.px, D.py, YEL, 14)
def ppl(c, tg):
    axes(c, PC, 1, 'cups', 'focus'); ticks(c, PC, (1, 2, 3, 4), (0, 2, 4, 6)); curve(c, PC, D.PM[1], 0, 4.2, RED, B.ap('a2', 'straight', .8), 8, 1 - .6 * B.ap('a3')); curve(c, PC, D.PM[2], 0, 4.2, GRN, B.ap('a2', 'bend once', 1), 9); curve(c, PC, D.PM[9], D.px[0], D.px[-1], CYAN, B.ap('a4', 'nine', 1.6), 9); pts(c, PC, D.px, D.py, YEL, 15, 1, T['a1'][0] + .5)
def four(c, tg):
    axes(c, PH, 1, 'cups', 'focus'); ticks(c, PH, (1, 2, 3, 4), (-10, -5, 0, 5, 10)); curve(c, PH, D.PM[2], 0, 4, GRN, 1, 8); curve(c, PH, D.PM[9], D.px[0], D.px[-1], CYAN, 1, 8); k = B.ap('b1', 'minus ten', .4); curve(c, PH, D.PM[9], D.px[-1], 4, RED, k, 12); pts(c, PH, D.px, D.py, YEL, 13)
    if k >= 1: c.new_path(); c.arc(PH.X(4), PH.Y(D.AT4), 22 + 5 * math.sin(tg * 8), 0, 7); fs(c, RED, 5)
def new(c, tg): axes(c, PC, 1, 'cups', 'focus'); curve(c, PC, D.PM[2], 0, 4.2, GRN, 1, 9); curve(c, PC, D.PM[9], D.px[0], 4, CYAN, 1, 8); pts(c, PC, D.qx, D.qy, (1, 1, 1), 12, B.ap('c1', 'thirty'), None, True)
def wt(c, tg): bars(c, 130, 640, D.PW9[1:], ['x^%d' % k for k in range(1, 10)], 1, .17, 62, 98, size=30, grow=at('d1', 'the perfect'))
S.go([('h1', hk), ('a1', ppl), ('b1', four), ('c1', new), ('d1', wt)], [('a2', 'straight', 'line: misses', 300, 880, 54, RED), ('a2', 'bend once', 'one bend: good', 740, 880, 54, GRN), ('a5', None, 'nine bends: 10 / 10', 540, 970, 62, CYAN), ('b1', 'says about', 'simple: about %.0f' % round(float(D.PM[2](4.))), 300, 930, 54, GRN), ('b1', 'minus ten', 'perfect: -10', 760, 930, 60, RED), ('b2', 'overfitting', 'OVERFITTING', 540, 1050, 90, YEL), ('c1', 'about half', 'simple: off by %.2f' % D.CURVE[1][1], 540, 880, 60, GRN), ('c1', 'two point', 'perfect: off by %.1f' % D.CURVE[8][1], 540, 970, 60, RED), ('d1', 'about four', 'simple: 4 and -1', 540, 330, 56, GRN), ('d1', 'fifteen', 'perfect: up to %s' % format(round(D.BIG9), ','), 540, 1060, 60, RED)],
  ([('10 / 10', YEL, 190, 0), ('then... MINUS 10?', (1, 1, 1), 92, .5)], [('SCALE: 0 TO 5', YEL, 120, 0)]), 'a3 a5', 'h1 c2', 'd2', sounds=[('b1', 'minus ten', 'trombone', .7), ('a4', 'nine', 'down', .6)])
if __name__ == '__main__': S.main()
