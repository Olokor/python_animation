"""SHORT 5 - Lasso. python short5.py all"""
from kit import *
S = Short(__file__, 5, 'This AI Deleted Seven of My Ten Clues', 'LASSO REGRESSION', """
h1 R It deleted seven of my ten clues. And then it got better!
h2 T That's the Lasso. The only model here brave enough to say: this is junk.
a1 N We want to predict rent from ten clues. Rooms, distance and floor matter. The rest is junk, like a lucky number, or the pigeons on the roof.
a2 R I counted those pigeons for three days.
b1 T Normal regression gives every clue a weight, even the pigeons. It thinks the weekday is worth half a point!
b2 T Now switch on Lasso.
b3 R Seven perfect zeros! Goodbye, pigeons.
c1 T How does it reach zero? The normal best weight is three over two. Lasso takes lambda off the top.
c2 R Lambda equals one. Two over two. One.
c3 T Lambda equals three.
c4 R Three minus three. Zero! It's gone!
c5 N Ridge divides, and dividing never reaches zero. Lasso subtracts, and subtracting does. That's the whole secret.
d1 N On four hundred new flats, the average mistake falls from two point zero, to one point seven. With seven clues fewer.
d2 R So I worked less, and scored more. Finally, a role model.
d3 T """ + END, ('#bc6c25', '#ffe8a3', '7 OF 10', 'DELETED!', lambda c: None), 55, 'warm', 108)
T, at = S.T, S.at
def clues(c, tg):
    for k, nm in enumerate(D.NAMES):
        junk = k > 2; u = tg - .1 - k * .08; x, y = 300 + (k % 2) * 480, 370 + (k // 2) * 140; PR.plate(c, x, y, nm, u, 58, '#8fe0a0' if not junk else '#d9d4c4')
        g = tg > 1.2 + k * .15 if tg < T['a1'][0] else tg > at('a1', 'the rest') + (k - 3) * .15
        if junk and g: line(c, x - 170, y + 30, x + 170, y - 30, 12, RED)
def wts(c, tg):
    two = tg > T['b2'][0] + .6; v = D.M10['lasso' if two else 'plain'].coef_; bars(c, 110, 700, v, D.NAMES, 1, 88, 58, 91, [GRN if k < 3 else RED for k in range(10)], 25, T['b2'][0] + .6 if two else T['b1'][0] + .3); chalk(c, 'LASSO' if two else 'NORMAL', 700, 360, 80, 1, ORG if two else YEL)
def fr(c, tg):
    q = ('3', '1.5', ('c1', 'three over')) if tg < at('c1', 'lasso') else ('3 - lambda', None, None) if tg < T['c2'][0] else ('3 - 1', '1', ('c2', 'one.')) if tg < T['c3'][0] else ('3 - 3', '0' if tg > T['c4'][0] else None, ('c4', 'zero!')); frac(c, 360, 560, q[0], '2', 1, 130, q[1], B.ap(*q[2]) if q[1] else 0, tc=ORG if q[0] != '3' else CH)
S.go([('h1', clues), ('b1', wts), ('c1', fr), ('d1', wts)], [('b1', 'weekday', 'weekday: %.1f ?!' % D.M10['plain'].coef_[8], 720, 460, 56, RED), ('b3', None, '7 perfect zeros', 700, 460, 62, GRN), ('c1', 'top', 'LASSO: take from the top', 540, 350, 60, ORG), ('c5', None, 'dividing: never 0', 540, 880, 58, CYAN), ('c5', 'lasso subtracts', 'subtracting: 0', 540, 970, 70, GRN), ('d1', 'two point', 'normal: off by %.1f' % D.ERR10['plain'], 540, 980, 58, RED), ('d1', 'one point', 'Lasso: off by %.1f' % D.ERR10['lasso'], 540, 1060, 62, GRN)],
  ([('7 OF 10 CLUES', YEL, 130, 0), ('DELETED', RED, 130, .5)], [('AND IT GOT BETTER', YEL, 100, 0)]), 'b3 d2 c2', 'h1 c4', 'a2', board=[('c1', 'c4', (360, 500))], gone={('b1', 'weekday'): 'b2'}, sounds=[('b2', None, 'whip', .9), ('b3', None, 'chime', .7), ('c4', 'zero!', 'boom', .6)])
if __name__ == '__main__': S.main()
