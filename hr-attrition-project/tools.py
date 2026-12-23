"""tools.py - small drawing tools for the chalkboard. NOTES = handwriting (line id, cue word, text, x, y, size, colour).
A note cued by the teacher is pointed at automatically; a note cued by the robot sends him to the board with chalk."""
import numpy as np, engine as E
from engine import *
from toolkit import *
from lesson import *
import motion as M, props as PR, data as D
GRN = (.5, 1, .6); GREY = (.62, .68, .66); ORG = RIPE
SH = T = at = None
def bind(show): global SH, T, at; SH, T, at = show, show.T, show.at
def ap(i, w=None, d=.45): return appear(E.TNOW, at(i, w) if w else T[i][0] + .15, d)
def big(v, n=2): return ('%.' + str(n) + 'f') % (0 if abs(v) < 1e-9 else v)
# ------------------------------------------------------------------ drawing tools
def axes(c, P, a=1.0, xl='', yl=''):
    if a <= 0: return
    x0, y0, x1, y1 = P.b; line(c, x0, y1, lerp(x0, x1, a), y1, 4, CH); line(c, x0, y1, x0, lerp(y1, y0, a), 4, CH)
    if xl: chalk(c, xl, (x0 + x1) / 2, y1 + 76, 36, a, GREY)
    if yl: chalk(c, yl, x0 - 6, y0 - 12, 34, a, GREY, 'l')
def curve(c, P, f, x0, x1, col, k=1.0, lw=7, a=1.0, n=160):
    if k <= 0: return
    c.save(); c.rectangle(P.b[0], P.b[1], P.b[2] - P.b[0], P.b[3] - P.b[1]); c.clip(); X = np.linspace(x0, x0 + (x1 - x0) * clamp(k), n); Y = np.broadcast_to(np.asarray(f(X), float), X.shape)
    for i, (u, v) in enumerate(zip(X, Y)): (c.line_to if i else c.move_to)(P.X(u), P.Y(max(min(v, 1e4), -1e4)))
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()
def pts(c, P, X, Y, col=YEL, r=12, a=1.0, t0=None, hollow=False):
    for k, (u, v) in enumerate(zip(X, Y)):
        q = a if t0 is None else a * M.spring(E.TNOW - t0 - k * .12, 2.2, 7)
        if q <= .02: continue
        c.new_path(); c.arc(P.X(u), P.Y(v), r * min(q, 1.3), 0, 2 * math.pi)
        if hollow: c.set_source_rgba(*col, a); c.set_line_width(4); c.stroke()
        else: fs(c, col, 3, min(1, a))
def gaps(c, P, X, Y, f, k, col=RED, lw=7):
    for u, v in zip(X, Y):
        if k > 0: line(c, P.X(u), P.Y(v), P.X(u), lerp(P.Y(v), P.Y(float(f(u))), clamp(k)), lw, col)
def ticks(c, P, xs=(), ys=(), a=1.0):
    for v in xs: chalk(c, '%g' % v, P.X(v), P.b[3] + 36, 34, a)
    for v in ys: chalk(c, '%g' % v, P.b[0] - 12, P.Y(v) + 11, 34, a, CH, 'r')
def frac(c, x, y, top, bot, a=1.0, size=92, res=None, ra=0.0, tc=CH, bc=CH):
    """a big fraction; res = result shown to the right with alpha ra"""
    if a <= 0: return
    chalk(c, top, x, y - 22, size, a, tc, maxw=430); line(c, x - 190, y, x + 190, y, 7, CH, a); chalk(c, bot, x, y + size * .95, size, a, bc, maxw=370)
    if res: chalk(c, '= ' + res, x + 375, y + size * .3, size, ra, YEL)
def bell(c, x, y, v, name, a=1.0, scale=15, col='#4f7fb5', ly=None):
    """a weight with a face. Its size is the real weight. Huge = panicking, small = calm"""
    if a <= .02: return
    r = 26 + scale * min(abs(v), 8); mad = clamp((abs(v) - 1.6) / 3); neg = v < -.02; c.save(); c.translate(x + math.sin(E.TNOW * 43) * 4 * mad, y - r); c.scale(a, a)
    c.new_path(); c.arc(0, -r * 1.02, r * .48, math.pi * .9, math.pi * 2.1); c.set_source_rgb(*INK); c.set_line_width(r * .36); c.stroke(); c.arc(0, -r * 1.02, r * .48, math.pi * .9, math.pi * 2.1); c.set_source_rgb(*rgb('#8d99a6')); c.set_line_width(r * .2); c.stroke()
    bc = '#c8463c' if neg else col; c.arc(0, 0, r, 0, 2 * math.pi); fs(c, rgb(bc), 5); M.shade(c, 0, 0, r); M.face(c, 0, 0, r * .72, brow=-.2 + mad, smile=.6 - 1.2 * mad, mouth=.6 * mad, blink=blinking(E.TNOW, x * .01), skin=bc); c.restore()
    chalk(c, '%s = %s' % (name, big(v, 1 if abs(v) >= 1.05 else 2)), x, ly or y + 44, 40, min(1, a), RED if neg else CH)
def bars(c, x0, base, vals, names, a=1.0, scale=60, w=62, step=108, cols=None, size=24, grow=None):
    line(c, x0 - 30, base, x0 + step * len(vals) - 20, base, 4, CH, a)
    for k, v in enumerate(vals):
        g = 1 if grow is None else M.spring(E.TNOW - grow - k * .08, 2, 7); h = v * scale * g; col = (cols[k] if cols else (ORG if v >= 0 else UNRIPE))
        if abs(h) > 1: c.rectangle(x0 + k * step, base - max(h, 0), w, abs(h)); fs(c, col, 3, a)
        if abs(v) < 1e-9: chalk(c, '0', x0 + k * step + w / 2, base - 12, 44, a * min(1, g), GRN)
        chalk(c, names[k], x0 + k * step + w / 2, base + (34 if v >= 0 else 34 + abs(h)), size, a, CH, maxw=step - 8)
