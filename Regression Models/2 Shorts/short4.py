"""SHORT 4 - Ridge. python short4.py all"""
from kit import *
S = Short(__file__, 4, 'This AI Needed a Leash', 'RIDGE REGRESSION', """
h1 R My weights went to one thousand, five hundred and one. Somebody stop me!
h2 T Easy. We'll put you on a leash. It's called Ridge.
a1 N A weight says how strongly a model reacts to a clue. Wild models have huge weights, and huge weights give crazy answers.
a2 T So we add a price. The further a weight goes from zero, the more it costs. Like a stretchy leash on a dog.
a3 R How do I work that out?
b1 T Normally, the best weight for our three flats is three over two. One point five. Ridge adds a number to the bottom. We call it lambda.
b2 R Lambda equals one. Three over three. One!
b3 T Lambda equals four?
b4 R Three over six. Zero point five.
b5 T Lambda equals one thousand?
b6 R Three over one thousand and two. Zero point zero zero three. Tiny, but not zero!
c1 N Now the wild model. Same ten dots, same nine bends. With a little Ridge, its mistake on new people drops from two point four, to about a half.
c2 R I'm calm. I'm so calm.
d1 T Ridge doesn't remove clues. It just teaches all of them to lower their voice.
d2 R I'll keep the leash. It's my colour.
d3 T """ + END, ('#2d6a4f', '#b7e4c7', '1,501 ?!', 'GET A LEASH', lambda c: None), 44, 'warm', 98)
T, at = S.T, S.at
def wild(c, tg): v = M.keys(tg, [(0, 1.5), (2.5, 7.8)]); bell(c, 540, 880, v if tg < T['a1'][0] else 7.8, 'w', 1, 26, ly=3000); chalk(c, 'w = %s' % format(int(M.keys(tg, [(0, 4), (2.5, 1501)])), ','), 540, 1010, 90, 1, RED)
def leash(c, tg):
    x = M.keys(tg, [(T['a2'][0], 420), (at('a2', 'further'), 420), (at('a2', 'the more'), 860, M.inout), (at('a2', 'like a'), 860), (at('a2', 'like a') + .6, 480, M.inout)]); s = (x - 380) / 500; line(c, 170, 480, 170, 800, 14, CH); chalk(c, 'zero', 170, 870, 50); c.new_path()
    for i in range(201): u = i / 200; (c.line_to if i else c.move_to)(lerp(170, x - 70, u), 680 + 24 * math.sin(u * math.pi * 14) * (1.1 - clamp(s)))
    c.set_source_rgb(*mix(GRN, RED, clamp(s))); c.set_line_width(9); c.stroke(); animal(c, x + 30, 800, .62, 'dog', walk=1); chalk(c, 'cost = lambda x w^2', 540, 1000, 66, B.ap('a2', 'costs'), YEL)
STEPS = [('b1', None, '2', '1.5', 'one point five'), ('b1', 'ridge adds', '2 + lambda', None, None), ('b2', None, '2 + 1', '1', 'one!'), ('b3', None, '2 + 4', None, None), ('b4', None, '2 + 4', '0.5', 'zero'), ('b5', None, '2 + 1000', None, None), ('b6', None, '2 + 1000', '0.003', 'zero point')]
def fr(c, tg):
    q = STEPS[0]
    for z in STEPS:
        if tg >= (at(z[0], z[1]) if z[1] else T[z[0]][0]): q = z
    frac(c, 360, 560, '3', q[2], 1, 130 if len(q[2]) < 8 else 104, q[3], B.ap(q[0], q[4]) if q[3] else 0, bc=ORG if q[2] != '2' else CH)
def calm(c, tg): axes(c, PC, 1, 'cups', 'focus'); curve(c, PC, D.PM[9], D.px[0], 4, RED, 1, 6, 1 - .5 * B.ap('c1', 'ridge')); curve(c, PC, D.PR9, 0, 4.2, GRN, B.ap('c1', 'ridge', 1.4), 11); pts(c, PC, D.px, D.py, YEL, 14)
S.go([('h1', wild), ('a2', leash), ('b1', fr), ('c1', calm)], [('b1', 'bottom', 'RIDGE: add to the bottom', 540, 350, 60, CYAN), ('b6', 'tiny', 'small, but never 0', 540, 930, 70, GRN), ('c1', 'from two', 'off by %.1f -> %.1f' % (D.CURVE[8][1], D.RERR), 540, 900, 76, YEL), ('d1', None, 'keeps every clue', 540, 990, 56, CH), ('d1', 'lower', 'turns them all down', 540, 1060, 56, CYAN)],
  ([('w = 1,501', RED, 170, 0), ('somebody stop me!', (1, 1, 1), 88, .5)], [('PUT IT ON A LEASH', YEL, 100, 0)]), 'b2 b4 c2 d2', 'h1 b6', 'a3', board=[('b1', 'b6', (360, 620))], sounds=[('h1', 'one thousand', 'riser', .7), ('a2', 'the more', 'ratchet', .7), ('b2', 'one!', 'ding', .7), ('c1', 'ridge', 'swoosh', .7)])
if __name__ == '__main__': S.main()
