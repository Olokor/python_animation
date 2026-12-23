"""dogs.py - the ten cartoon breeds. head(c, x, y, size, 'pug') draws a face about 200 px wide at size 1; sit() draws the whole dog, x, y = the ground."""
import math, numpy as np, cairo, engine as E
from engine import *
import props as PR
#            coat       ears(kind, colour)      muzzle     half width, half height
DOG = {
 'Chihuahua': dict(c='#dfa163', e=('up', '#c98748'), m='#f6e3c8', w=74, h=70, ear=1.35, eye=13),
 'pug': dict(c='#e6c795', e=('fold', '#2e2624'), m='#3a302d', w=90, h=80, ear=.8, eye=14, wr=1),
 'beagle': dict(c='#b9733a', e=('flop', '#8a4d22'), m='#ffffff', w=80, h=82, ear=1.1, blaze=1),
 'golden retriever': dict(c='#e3ac55', e=('flop', '#c88a35'), m='#f0c987', w=90, h=86, ear=1.0, fluff='#e3ac55'),
 'Labrador': dict(c='#4a4443', e=('flop', '#35302f'), m='#5f5755', w=90, h=84, ear=.82),
 'German shepherd': dict(c='#bd8546', e=('up', '#4a3a30'), m='#2f2825', w=82, h=86, ear=1.2, brow='#2f2825'),
 'husky': dict(c='#7d8a98', e=('up', '#6a7683'), m='#ffffff', w=86, h=84, ear=1.0, mask=1, iris='#4db4f0'),
 'malamute': dict(c='#55504e', e=('up', '#45403e'), m='#ffffff', w=100, h=90, ear=.82, mask=1, iris='#6b3f1d', fluff='#55504e'),
 'Rottweiler': dict(c='#2d2827', e=('fold', '#221e1d'), m='#b56a31', w=94, h=86, ear=1.0, brow='#b56a31'),
 'Samoyed': dict(c='#ffffff', e=('up', '#f3ede4'), m='#ffffff', w=92, h=84, ear=.8, fluff='#ffffff')}
def _ell(c, x, y, a, b, col, lw=5):
    c.new_path(); c.save(); c.translate(x, y); c.scale(a, b); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    if lw: fs(c, rgb(col), lw)
    else: fill(c, rgb(col))
def head(c, x, y, s=1.0, kind='beagle', mouth=0.0, blink=None, gaze=(0, 0), tilt=0.0, crown=False):
    D = DOG[kind]; w, h = D['w'], D['h']; ek, ec = D['e']; q = D['ear']; blink = blinking(E.TNOW, x * .013 + w) if blink is None else blink
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    if D.get('fluff'):
        for k in range(16): a = k / 16 * 2 * math.pi; _ell(c, math.cos(a) * w * .98, math.sin(a) * h * .98 + 6, 24, 24, D['fluff'], 5)
    for sd in (-1, 1):
        if ek == 'up':
            PR.PG(c, [(sd * w * .28, -h * .72), (sd * w * .78, -h * (.75 + .85 * q)), (sd * w * .98, -h * .25)], ec, 5); PR.PG(c, [(sd * w * .46, -h * .8), (sd * w * .74, -h * (.62 + .72 * q)), (sd * w * .84, -h * .5)], '#f2b8b0', .1)
    _ell(c, 0, 0, w, h, D['c'])
    if D.get('mask'):
        c.save(); _ell(c, 0, 0, w - 3, h - 3, D['c'], 0); c.arc(0, 0, 1, 0, 1); c.new_path(); c.save(); c.scale(w - 3, h - 3); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
        c.new_path(); c.move_to(-w, h); c.line_to(-w, -h * .05); c.curve_to(-w * .6, -h * .75, -w * .12, -h * .55, 0, -h * .1); c.curve_to(w * .12, -h * .55, w * .6, -h * .75, w, -h * .05); c.line_to(w, h); c.close_path(); fill(c, (1, 1, 1)); c.restore()
    if D.get('blaze'): PR.PG(c, [(-14, -h * .95), (14, -h * .95), (26, h * .2), (-26, h * .2)], '#ffffff', .1)
    if ek == 'flop':
        for sd in (-1, 1):
            c.new_path(); c.move_to(sd * w * .55, -h * .86); c.curve_to(sd * w * 1.25, -h * .95, sd * w * 1.55, h * .1 * q, sd * w * 1.28, h * .72 * q); c.curve_to(sd * w * 1.05, h * .95 * q, sd * w * .82, h * .3, sd * w * .72, -h * .2); c.close_path(); fs(c, rgb(ec), 5)
    if ek == 'fold':
        for sd in (-1, 1): PR.PG(c, [(sd * w * .42, -h * .88), (sd * w * 1.12, -h * .78), (sd * w * 1.06, -h * (.1 - .25 * (1 - q)))], ec, 5)
    if D.get('wr'):
        for k in (0, 1): c.new_path(); c.arc(0, -h * .35 + k * 14, 30 - 6 * k, math.pi * 1.15, math.pi * 1.85); c.set_source_rgba(*INK, .7); c.set_line_width(4); c.stroke()
    _ell(c, 0, h * .42, w * .5, h * .42, D['m'], 4)
    for sd in (-1, 1):
        ex, ey = sd * w * .42, -h * .12
        if D.get('brow'): _ell(c, ex, ey - 27, 13, 8, D['brow'], 0)
        if blink: line(c, ex - 12, ey, ex + 12, ey, 5); continue
        r = D.get('eye', 11)
        if kind in ('Labrador', 'Rottweiler', 'husky', 'malamute', 'German shepherd', 'pug'): _ell(c, ex, ey, r + 5, r + 5, '#ffffff', 3)
        _ell(c, ex + gaze[0] * 4, ey + gaze[1] * 4, r, r, D.get('iris', '#231a16'), 0); _ell(c, ex + gaze[0] * 5, ey + gaze[1] * 5, r * .58, r * .58, '#120d0b', 0); _ell(c, ex - r * .3 + gaze[0] * 4, ey - r * .35, r * .3, r * .3, '#ffffff', 0)
    if mouth > .05: _ell(c, 0, h * .66, 17, 8 + 18 * mouth, '#7a2530', 4); _ell(c, 0, h * .66 + 10 * mouth, 11, 4 + 12 * mouth, '#f08a94', 0)
    dark = D['m'] in ('#3a302d', '#2f2825', '#5f5755'); _ell(c, 0, h * .26, 17, 12, '#0f0c0b', 3); _ell(c, -5, h * .22, 5, 3, '#ffffff', 0)
    for sd in (-1, 1): c.new_path(); c.arc(sd * 12, h * .5, 12, 0 if sd > 0 else 0, math.pi); c.set_source_rgb(*(rgb('#c9beb8') if dark else INK)); c.set_line_width(4); c.stroke()
    if crown: c.save(); c.translate(0, -h * 1.18); c.scale(.8, .8); PR.i_crown(c); c.restore()
    c.restore(); c.new_path()
def sit(c, x, y, s=1.0, kind='beagle', **kw):
    D = DOG[kind]; b = D['w'] / 88; chest = '#ffffff' if D.get('mask') or D.get('blaze') or kind == 'Samoyed' else D['m'] if kind in ('Rottweiler', 'golden retriever', 'Chihuahua') else D['c']
    c.save(); c.translate(x, y); c.scale(s, s); PR.shadow(c, 0, 0, 120 * b, .25); wag = math.sin(E.TNOW * 6 + x) * .25
    c.save(); c.translate(70 * b, -40); c.rotate(-.5 + wag); _ell(c, 40, -14, 52, 17 if not D.get('fluff') and kind != 'husky' else 27, D['c']); c.restore()
    _ell(c, 0, -80, 82 * b, 88, D['c']); _ell(c, 0, -92, 44 * b, 62, chest, 0)
    for sd in (-1, 1): _ell(c, sd * 72 * b, -24, 36, 26, D['c']); PR.R(c, sd * 30 * b - 17, -84, 34, 80, 14, D['c'], 5); _ell(c, sd * 30 * b, -8, 23, 13, chest if chest != D['c'] else D['c'], 4)
    head(c, 0, -215, 1.0, kind, **kw); c.restore()
def card(c, x, y, w, kind, u=9, label=None, bg='#9fd0e8', rot=0.0, **kw):
    """a photo of a dog; u = seconds since it landed"""
    if u <= 0: return
    h = w * 1.12
    with PR.at(c, x, y, max(.001, PR.sp(u)), rot + PR.wobble(u, .06)): PR.R(c, -w / 2, -h / 2, w, h, 8, '#fffdf6', 5); PR.FB(c, -w * .44, -h * .45, w * .88, w * .83, bg); head(c, 0, -h * .5 + w * .52, w / 290, kind, **kw); text(c, label or kind, 0, h * .46, w * .13, INK, font='Patrick Hand', bold=False, maxw=w * .9)
def flower(c, x, y, s=1.0, face=False):
    c.save(); c.translate(x, y); c.scale(s, s); line(c, 0, 0, 0, 190, 16); line(c, 0, 0, 0, 190, 9, rgb('#4f9b55')); c.new_path(); c.move_to(0, 130); c.curve_to(50, 60, 100, 80, 110, 70); c.curve_to(100, 130, 50, 150, 0, 130); fs(c, rgb('#5fb366'), 4)
    for k in range(10): a = k / 10 * 2 * math.pi + .05 * math.sin(E.TNOW * 2); c.save(); c.rotate(a); _ell(c, 66, 0, 46, 21, '#f2708f', 4); c.restore()
    _ell(c, 0, 0, 38, 38, '#f5c542', 5); c.restore(); c.new_path()
# ------------------------------------------------------------------ the same dog as real numbers: what a computer gets, and what an edge window does to it
def pixels(kind='beagle', n=160, shift=0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, n, n); c = cairo.Context(s); c.set_source_rgb(.62, .82, .91); c.paint(); t, E.TNOW = E.TNOW, 1.0; head(c, n / 2 + shift, n * .55, n / 270, kind, blink=False); E.TNOW = t; s.flush()
    return np.ndarray((n, n, 4), np.uint8, s.get_data())[:, :, 2::-1].copy()                     # red, green, blue
def edges(img):
    g = img.mean(2); gx = np.zeros_like(g); gy = np.zeros_like(g)
    for k in (-1, 0, 1): gx[1:-1, 1:-1] += g[1 + k:g.shape[0] - 1 + k, 2:] - g[1 + k:g.shape[0] - 1 + k, :-2]; gy[1:-1, 1:-1] += g[2:, 1 + k:g.shape[1] - 1 + k] - g[:-2, 1 + k:g.shape[1] - 1 + k]
    return np.clip((np.abs(gx) + np.abs(gy)) / 3, 0, 255).astype(np.uint8)
_keep = {}
def picture(c, name, arr, x, y, w, smooth_=False):
    """paint a numpy picture (grey or colour) as a w wide square"""
    if name not in _keep:
        a = np.atleast_3d(arr); a = np.repeat(a, 3, 2) if a.shape[2] == 1 else a; b = np.full(a.shape[:2] + (4,), 255, np.uint8); b[:, :, :3] = a[:, :, ::-1]; _keep[name] = (cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]), b)
    s = _keep[name][0]; c.save(); c.translate(x, y); c.scale(w / s.get_width(), w / s.get_width()); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR if smooth_ else cairo.FILTER_NEAREST); c.paint(); c.restore()
