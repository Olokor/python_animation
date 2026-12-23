"""SHORT 1 - simple regression. python short1.py all"""
from kit import *
S = Short(__file__, 1, 'Three Divided by Two Is Machine Learning', 'AI = 3 / 2 ?', """
h1 R Three divided by two. That's machine learning. I'm serious!
h2 T He's right. Watch a machine learn rent prices, with sums you did in school.
a1 N Three flats. One room costs two hundred, two rooms four hundred, three rooms five hundred. We want the best line through the dots.
a2 T First, the averages. Two rooms, and three point six seven in rent. Now, how far is each flat from the average?
a3 R Rooms: minus one, zero, plus one. Rent: minus one point six seven, plus zero point three three, plus one point three three.
a4 T Multiply each pair, and add them up.
a5 R Three!
a6 T Now square the room distances, and add those.
a7 R One, zero, one. Two!
a8 T Divide them.
a9 R Three over two. One point five!
b1 N That's the weight. Every extra room adds one hundred and fifty to the rent. And the line has to pass through the average, so it starts at zero point six seven.
c1 N This is the same answer Python gives. Fit, print, one point five.
d1 T So the famous machine learning was two sums and a division.
d2 R I feel less mysterious now.
d3 T """ + END, ('#2ec4b6', '#ffe08a', '3 / 2', 'IS AN AI?', lambda c: None), 11)
T, at = S.T, S.at; best = lambda u: D.W1 * u + D.B1
def plot(c, tg): axes(c, P, 1, 'rooms', 'rent (hundreds)'); ticks(c, P, (1, 2, 3), (2, 4, 6)); curve(c, P, best, 0, 4, CYAN, B.ap('a1', 'best line', 1) if tg < T['b1'][0] else 1); pts(c, P, D.x, D.y, YEL, 18, 1, at('a1', 'one room') if tg > T['a1'][0] else 0)
def table(c, tg):
    for j in range(3):
        for i, w, y, v, col in (('a2', None, 350, D.x[j], CH), ('a2', None, 430, D.y[j], CH), ('a3', None, 540, D.DXs[j], CYAN), ('a3', 'rent', 620, D.DYs[j], CYAN), ('a5', None, 740, D.DXs[j] * D.DYs[j], YEL), ('a7', None, 850, D.DXs[j] ** 2, GRN)): chalk(c, '%+.2f' % v if y in (540, 620) and v else '%.3g' % v, 400 + j * 150, y, 50, B.ap(i, w), col)
def big_(c, tg): frac(c, 400, 560, '3', '2', 1, 170, '1.5', B.ap('a9', 'one point'))
def code_(c, tg): code(tg, T['c1'][0], T['c1'][0] + 2.2, "from sklearn.linear_model import LinearRegression\nX = [[1], [2], [3]]      # rooms\ny = [2, 4, 5]            # rent, hundreds\nm = LinearRegression().fit(X, y)\nprint(m.coef_, m.intercept_)", ['[%.1f] %.2f' % (D.W1, D.B1)], T['c1'][1] - 1.2, c)
S.go([('h1', plot), ('a2', table), ('a8', big_), ('b1', plot), ('c1', code_)], [('a2', 'averages', 'rooms', 190, 350, 46, CH), ('a2', 'three point', 'rent', 190, 430, 46, CH), ('a2', 'two rooms', 'avg 2', 920, 350, 42, YEL), ('a2', 'three point', 'avg 3.67', 920, 430, 42, YEL), ('a2', 'how far', 'distance', 190, 580, 42, CYAN), ('a4', None, 'multiply', 190, 740, 42, YEL), ('a5', None, 'add: 3', 910, 740, 56, YEL), ('a6', None, 'square', 190, 850, 42, GRN), ('a7', 'two!', 'add: 2', 910, 850, 56, GRN),
  ('a8', None, 'DIVIDE', 540, 350, 60, YEL), ('b1', 'every extra', '1 more room = +150', 540, 850, 60, GRN), ('b1', 'it starts', 'rent = 1.5 x rooms + 0.67', 540, 950, 54, YEL), ('d1', None, 'two sums + one division', 540, 830, 56, YEL), ('d1', 'division', '= LINEAR REGRESSION', 540, 930, 64, CYAN)],
  ([('3 / 2', YEL, 190, 0), ('= MACHINE LEARNING', (1, 1, 1), 84, .4)], [('DO IT BY HAND', YEL, 110, 0)]), 'h1 a5 a7 a9 d2', board=[('a3', 'a3', (560, 580)), ('a8', 'a9', (400, 560))], sounds=[('a9', 'one point', 'chime', .8), ('c1', None, 'typing', .8)])
if __name__ == '__main__': S.main()
