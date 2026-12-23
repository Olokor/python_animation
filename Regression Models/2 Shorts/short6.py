"""SHORT 6 - Elastic Net, and the one fraction behind all of them. python short6.py all"""
from kit import *
S = Short(__file__, 6, 'Four Famous AI Models in One Fraction', '4 MODELS, 1 FRACTION', """
h1 R Four famous models. Four scary names. One tiny fraction!
h2 T Three over two. Change it in one place, and you get a different model. Watch.
a1 N Three over two is normal regression. It's the best weight for our three flats. One point five.
a2 T Add one to the bottom, and that's Ridge. It shrinks the weight.
a3 R Three over three. One.
a4 T Take one off the top instead, and that's Lasso. It can push a weight all the way to zero.
a5 R Two over two. One again!
a6 T Do both, and you get the Elastic Net.
a7 R Two over three. Zero point six seven!
b1 N Why would you want both? Because of twins. Two clues that say nearly the same thing, like size in metres, and size in feet.
b2 T Lasso keeps one twin, and drops the other.
b3 R That's cold.
b4 T Elastic Net keeps both, and shares the work. Zero point eight six each.
c1 N So remember it like this. Overlapping clues: Ridge. Mostly junk: Lasso. Junk and twins: Elastic Net.
d1 T And if you can remember three over two, you can remember all four.
d2 R It was one model, wearing hats.
d3 T """ + END, ('#7b2cbf', '#ffc8dd', '4 MODELS', '1 FRACTION', lambda c: None), 66, 'mystery', 102)
T, at = S.T, S.at
BOX = [('NORMAL', '3', '2', '1.5', ('a1', None), ('a1', 'one point'), CH, CH), ('RIDGE', '3', '2 + 1', '1', ('a2', None), ('a3', 'one.'), CH, CYAN), ('LASSO', '3 - 1', '2', '1', ('a4', None), ('a5', 'one again'), ORG, CH), ('ELASTIC NET', '3 - 1', '2 + 1', '0.67', ('a6', None), ('a7', 'zero'), ORG, CYAN)]
def four(c, tg):
    for k, (nm, tp, bt, r, t0, t1, tc, bc) in enumerate(BOX):
        a = 1 if tg > T['d1'][0] - .3 else B.ap(*t0); b = 1 if tg > T['d1'][0] - .3 else B.ap(*t1); x, y = 290 + (k % 2) * 490, 340 + (k // 2) * 400; chalk(c, nm, x, y, 56, a, YEL); chalk(c, tp, x - 40, y + 120, 92, a, tc); line(c, x - 150, y + 146, x + 70, y + 146, 7, CH, a); chalk(c, bt, x - 40, y + 240, 92, a, bc); chalk(c, '= ' + r, x + 150, y + 170, 62, b, GRN)
def intro(c, tg): frac(c, 540, 560, '3', '2', 1, 220)
def tw(c, tg):
    k = B.ap('b2', 'drops', .6); m = B.ap('b4', 'shares', .6); e = D.ER; v = [lerp(lerp(e[j], D.EL[j], k), D.EE[j], m) for j in (0, 1)]; bell(c, 320, 800, v[0], 'twin 1', 1, 60); bell(c, 760, 800, v[1], 'twin 2', 1, 60, '#3f8f6a')
def pick(c, tg):
    for k, (q, w, n, w2, col) in enumerate((('clues overlap', 'overlapping', 'RIDGE', 'ridge', '#9ad1d4'), ('mostly junk', 'mostly', 'LASSO', 'lasso', '#f2a03a'), ('junk and twins', 'junk and', 'ELASTIC NET', 'elastic', '#8fe0a0'))): chalk(c, q, 540, 360 + k * 250, 62, B.ap('c1', w)); PR.plate(c, 540, 440 + k * 250, n, tg - at('c1', w2), 78, col)
S.go([('h1', intro), ('a1', four), ('b1', tw), ('c1', pick), ('d1', four)], [('b1', 'twins', 'THE TWINS', 540, 360, 80, YEL), ('b2', None, 'Lasso: one stays', 540, 950, 60, ORG), ('b4', None, 'Elastic Net: both stay', 540, 1040, 62, GRN)],
  ([('4 FAMOUS MODELS', YEL, 120, 0), ('1 TINY FRACTION', (1, 1, 1), 110, .5)], [('START: 3 / 2', YEL, 130, 0)]), 'h1 a3 a5 a7 d2', '', 'b3', board=[('a3', 'a3', (780, 560)), ('a5', 'a5', (440, 900)), ('a7', 'a7', (780, 900))], sounds=[('a3', 'one.', 'ding', .7), ('a5', 'one again', 'ding', .7), ('a7', 'zero', 'chime', .8), ('b2', 'drops', 'boing', .7), ('b4', 'shares', 'pop2', .8)])
if __name__ == '__main__': S.main()
