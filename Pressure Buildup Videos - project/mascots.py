"""
mascots.py - the subject of the story as a character. A barrel, a gas flame and an oil drop with faces, arms and weight.
Give the mascot a voice in EP.voices and let the thing the news is about react to the news.

    barrel_guy(c, x, y, s, hands, walk=, squash=, lean=, **face)   x, y = between the feet. s=1 is about 345 px tall
    flame_guy(c, x, y, s, tg, power=1.0, **face)                   power 0..1 = how hard the gas is burning
    drop_guy(c, x, y, s, **face)
face keywords (motion.face): gaze=(x, y) -1..1, brow (-1 worried .. 1 angry), smile (-1..1), mouth 0..1, lid (0..1 sleepy), blink, turn.
hands = ((lx, ly), (rx, ry)) measured from the feet; animate them with M.pose(tg, [(time, hands), ...]).
Every face registers itself, so `qa` keeps tags and captions off it.
"""
import math
import cairo
import engine as E
from engine import INK, rgb, rr, fs, fill, line, poly, glow
import lib as L
import motion as M

REST = ((-150, -110), (150, -110)); UP = ((-190, -330), (190, -330)); SHRUG = ((-205, -300), (205, -300)); POINT = ((-150, -110), (215, -250)); WAVE = ((-150, -110), (170, -330))

def _legs(c, walk, col):
    for sd in (-1, 1):
        q = math.sin(E.TNOW * 9 + sd) * walk; M.limb(c, sd * 45, -70, sd * 48 + q * 40, -6, -sd, 40, 17, col)
        c.new_path(); c.save(); c.translate(sd * 52 + q * 40, -6); c.scale(1, .5); c.arc(0, 0, 25, 0, 7); c.restore(); fs(c, (.14, .13, .14), 4)
def _floor(c): c.new_path(); c.save(); c.scale(1, .15); c.arc(0, 0, 130, 0, 7); c.restore(); fill(c, (0, 0, 0), .28)
def _arms(c, hands, w, col):
    for i, sd in enumerate((-1, 1)): hx, hy = hands[i]; M.limb(c, sd * (w + 4), -165, hx, hy + 55, -sd if hy > -230 else sd, 75, 19, col, '#fbf7ee', 19)

def barrel_guy(c, x, y, s=1.0, hands=None, walk=0.0, squash=0.0, lean=0.0, legs=True, col='#e8623a', label=None, **f):
    t = E.TNOW; base = rgb(col); dk = tuple(v * .58 for v in base); lt = tuple(min(1, v * 1.12 + .06) for v in base)
    c.new_path(); c.save(); c.translate(x, y); c.scale(s, s); _floor(c)
    if legs: _legs(c, walk, '#e8e4da')
    c.translate(0, -55); c.rotate(lean); c.scale(1 + squash * .5 + .006 * math.sin(t * 2.4), 1 - squash - .006 * math.sin(t * 2.4)); w, h = 108, 285
    c.move_to(-w, -h); c.curve_to(-w - 12, -h * .66, -w - 12, -h * .33, -w, 0); c.curve_to(-w * .5, 26, w * .5, 26, w, 0); c.curve_to(w + 12, -h * .33, w + 12, -h * .66, w, -h); c.close_path()
    g = cairo.LinearGradient(-w, 0, w, 0)
    for o, q in ((0, dk), (.25, base), (.45, lt), (1, dk)): g.add_color_stop_rgb(o, *q)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for yy in (-h * .80, -h * .14):
        for lw, k in ((17, INK), (8, tuple(v * .86 for v in base))):
            c.move_to(-w - 7, yy); c.curve_to(-w * .5, yy + 24, w * .5, yy + 24, w + 7, yy); c.set_source_rgb(*k); c.set_line_width(lw); c.stroke()
    c.save(); c.translate(0, -h); c.scale(1, .2); c.arc(0, 0, w, 0, 7); c.restore(); fs(c, lt, 6)
    c.save(); c.translate(38, -h - 2); c.scale(1, .4); c.arc(0, 0, 17, 0, 7); c.restore(); fs(c, (.2, .18, .18), 4)
    f.setdefault('skin', col); M.face(c, 0, -h * .5, 84, **f); L.face_box(c, 0, -h * .5, 84)
    if label: L.T(c, label, 0, 4, 40, (1, 1, 1), kind=None)
    _arms(c, hands or REST, w, lt); c.restore(); c.new_path()

def flame_guy(c, x, y, s=1.0, tg=0.0, power=1.0, hands=None, squash=0.0, **f):
    """natural gas. Blue when it burns clean; power makes it taller"""
    p = .55 + .45 * power; c.new_path(); c.save(); c.translate(x, y); c.scale(s, s); _floor(c); glow(c, 0, -170, 330 * p, rgb('#4cc9f0'), .45); _legs(c, 0, '#e8e4da')
    c.translate(0, -50); c.scale(1 + squash * .5, 1 - squash)
    for q, (col, k) in enumerate((('#1f6fd1', 1.0), ('#3fa9f5', .80), ('#a6e3ff', .56))):
        w = 118 * k; h = (330 * p + 14 * math.sin(tg * 11 + q)) * k; b = 10 * math.sin(tg * 7 + q * 2)
        c.move_to(0, 8); c.curve_to(-w * 1.3, 8, -w * 1.25, -h * .45, -w * .42 + b, -h * .66); c.curve_to(-w * .2, -h * .74, -w * .05 + b, -h * .85, b * 1.6, -h)
        c.curve_to(w * .2 + b, -h * .8, w * .6, -h * .72, w * .62, -h * .55); c.curve_to(w * 1.3, -h * .35, w * 1.15, 8, 0, 8); c.close_path()
        c.set_source_rgb(*rgb(col)); c.fill_preserve() if q == 0 else c.fill()
        if q == 0: c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    f.setdefault('skin', '#a6e3ff'); M.face(c, 0, -105, 66, **f); L.face_box(c, 0, -105, 66); _arms(c, hands or REST, 100, '#3fa9f5'); c.restore(); c.new_path()

def drop_guy(c, x, y, s=1.0, hands=None, walk=0.0, squash=0.0, col='#2b2a33', **f):
    """crude oil"""
    c.new_path(); c.save(); c.translate(x, y); c.scale(s, s); _floor(c); _legs(c, walk, '#e8e4da'); c.translate(0, -50); c.scale(1 + squash * .5, 1 - squash)
    c.move_to(0, -330); c.curve_to(30, -230, 118, -170, 118, -95); c.curve_to(118, -20, 60, 12, 0, 12); c.curve_to(-60, 12, -118, -20, -118, -95); c.curve_to(-118, -170, -30, -230, 0, -330); c.close_path()
    g = cairo.RadialGradient(-40, -150, 10, 0, -110, 190); q = rgb(col); g.add_color_stop_rgb(0, *(min(1, v * .75 + .30) for v in q)); g.add_color_stop_rgb(.35, *q); g.add_color_stop_rgb(1, *(v * (.35 if sum(q) < 1 else .62) for v in q))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    f.setdefault('skin', '#4a4856'); M.face(c, 0, -100, 74, **f); L.face_box(c, 0, -100, 74); _arms(c, hands or REST, 100, '#4a4856' if sum(rgb(col)) < 1 else col); c.restore(); c.new_path()
