"""SHORT 2 - multiple regression. python short2.py all"""
from kit import *
S = Short(__file__, 2, 'This AI Prices a Flat in One Line of Maths', 'PRICE IT IN 5 SECONDS', """
h1 R Four rooms, eight kilometres out. Seven hundred a month. I never saw the flat!
h2 T And he used two multiplications. Here's the trick.
a1 N Rent depends on more than rooms. Distance from the centre matters too. So the model takes two clues, and gives each one a weight.
a2 T From four real examples, it learned these. Two for rooms. Minus zero point five for distance. And a starting price of three.
a3 R Why is one of them negative?
a4 T You tell me. What happens to rent when you move further out?
a5 R It drops! Every extra kilometre takes fifty off.
b1 T Now price it. Four rooms, eight kilometres.
b2 R Two times four is eight. Minus zero point five times eight is minus four. Plus three. Seven!
b3 N Multiply the matching pairs, then add. That's called a dot product. The same move runs inside every chatbot, only with billions of weights.
c1 N In Python, it's the same model as before. You just give the table one more column.
d1 T One trap. The weight for rooms means one more room, while everything else stays the same.
d2 R So I can't swap the city and blame the kitchen.
d3 T """ + END, ('#4361ee', '#9bf6ff', '700', 'NEVER SAW IT', lambda c: None), 22, 'mystery', 96)
T, at = S.T, S.at
def tab(c, tg): mat(c, 300, 350, np.c_[D.XM, D.YM], 150, B.ap('a1') if tg > T['a1'][0] else 1); [chalk(c, q, 372 + j * 150, 325, 40, 1, CYAN) for j, q in enumerate(('rooms', 'km', 'rent'))]
def dot(c, tg): k = 1 if tg > at('b2', 'minus zero') else 0; mat(c, 130, 400, [[4, 8]], 180, 1, hl_col=k if tg > T['b2'][0] else None, label='the flat: rooms, km'); mat(c, 590, 400, [[2, -.5]], 180, 1, hl_col=k if tg > T['b2'][0] else None, label='the weights')
def code_(c, tg): code(tg, T['c1'][0], T['c1'][0] + 2.4, "X = [[1, 2], [2, 6], [3, 2], [4, 8]]   # rooms, km\ny = [4, 4, 8, 7]\nm = LinearRegression().fit(X, y)\nprint(m.coef_, m.intercept_)\nprint(m.predict([[4, 8]]))", [B.f2(D.MM.coef_) + ' %.1f' % D.MM.intercept_, B.f2(D.MM.predict([[4, 8]]))], T['c1'][1] - 1.2, c)
def same(c, tg):
    for j, n in enumerate((2, 3)):
        x = 310 + j * 440
        for k in range(n): PR.R(c, x - 100, 640 - k * 92, 200, 82, 8, '#f3dcae', 6)
        PR.PG(c, [(x - 130, 640 - (n - 1) * 92), (x, 540 - (n - 1) * 92), (x + 130, 640 - (n - 1) * 92)], '#b5452f', 6); chalk(c, '%d rooms, 3 km' % n, x, 790, 52)
S.go([('h1', tab), ('a2', tab), ('b1', dot), ('c1', code_), ('d1', same)], [('a2', 'two for', 'rooms: 2', 280, 1030, 58, GRN), ('a2', 'minus', 'km: -0.5', 560, 1030, 58, RED), ('a2', 'starting', '+ 3', 820, 1030, 58, YEL), ('b2', None, '2 x 4 = 8', 290, 700, 62, CH), ('b2', 'minus zero', '-0.5 x 8 = -4', 730, 700, 62, RED), ('b2', 'plus three', '+ 3', 300, 800, 62, YEL), ('b2', 'seven!', '= 7   (700 a month)', 660, 800, 70, GRN), ('b3', 'dot product', 'DOT PRODUCT', 540, 960, 90, CYAN), ('d1', 'one more', 'one more room: +200', 540, 900, 60, GRN), ('d1', 'everything', 'everything else the same', 540, 990, 58, YEL)],
  ([('700 A MONTH', YEL, 130, 0), ('never saw the flat', (1, 1, 1), 84, .4)], [('2 MULTIPLICATIONS', YEL, 100, 0)]), 'h1 a5 b2 d2', sounds=[('b2', 'seven!', 'register', .8), ('c1', None, 'typing', .8)])
if __name__ == '__main__': S.main()
