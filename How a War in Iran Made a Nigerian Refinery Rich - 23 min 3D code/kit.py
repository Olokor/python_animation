"""kit.py - characters, icons and helpers for this film. ASCII only."""
import math, cairo, wave, cv2
import numpy as np
from engine import *
from motion import *
import engine as E, motion as M
TAU = 2 * math.pi
SC = {}
def sc(pos=(), foc=None, z=1.18, snd='pop2', flat=False, hard=False):
    """register a scene. pos = where the camera leans at each event; foc = closeup per speaker; snd = sound at each event"""
    def w(f): SC[f.__name__] = dict(fn=f, pos=list(pos), foc=foc or {}, z=z, snd=snd, flat=flat, hard=hard); return f
    return w

# ------------------------------------------------------------------ shapes
def R(c, x, y, w, h, r=8, col='#ffffff', lw=5): c.new_path(); rr(c, x, y, w, h, r); fs(c, rgb(col), lw)
def C(c, x, y, r, col='#ffffff', lw=5): c.new_path(); c.arc(x, y, r, 0, TAU); fs(c, rgb(col), lw)
def EL(c, x, y, a, b, col='#ffffff', lw=5): c.new_path(); c.save(); c.translate(x, y); c.scale(1, b / a); c.arc(0, 0, a, 0, TAU); c.restore(); fs(c, rgb(col), lw)
def PG(c, p, col='#ffffff', lw=5): c.new_path(); poly(c, p); fs(c, rgb(col), lw)
def FB(c, x, y, w, h, col, a=1.0): c.new_path(); c.rectangle(x, y, w, h); fill(c, rgb(col), a)
def LN(c, *p, lw=5, col='#171515', a=1.0): c.new_path(); line(c, *p, lw, rgb(col), a)
def shadow(c, x, y, a, o=.25): c.new_path(); c.save(); c.translate(x, y); c.scale(1, .16); c.arc(0, 0, a, 0, TAU); c.restore(); fill(c, (0, 0, 0), o)
class at:
    """with at(c, x, y, s, rot): draw around 0,0"""
    def __init__(s, c, x, y, k=1.0, rot=0.0, flip=False): s.c, s.a = c, (x, y, k, rot, flip)
    def __enter__(s): x, y, k, r, f = s.a; s.c.save(); s.c.translate(x, y); s.c.rotate(r); s.c.scale(-k if f else k, k); s.c.new_path(); return s.c
    def __exit__(s, *e): s.c.restore(); s.c.new_path()
def sp(u, f=2.3, d=6.5): return max(0.0, spring(u, f, d))
def pop(c, u, x, y, fn, s=1.0, rot=0.0, *a):
    if u > 0:
        with at(c, x, y, max(.001, s * sp(u)), rot + wobble(u, .18)): fn(c, *a)
def plate(c, x, y, s, u=9, size=56, col='#f4d35e', ink=INK, rot=0.0, pad=34):
    """text plate; s may hold | for line breaks"""
    if u <= 0: return
    L = s.split('|'); w = max(text_width(c, l, size) for l in L) + pad * 2; h = size * 1.08 * len(L) + pad * .9
    with at(c, x, y, max(.001, sp(u)), rot + wobble(u, .07)):
        c.new_path(); rr(c, -w / 2 + 6, -h / 2 + 8, w, h, 14); fill(c, (0, 0, 0), .25); R(c, -w / 2, -h / 2, w, h, 14, col, 6)
        for i, l in enumerate(L): text(c, l, 0, (i - (len(L) - 1) / 2) * size * 1.08 + size * .33, size, ink)
def bigtext(c, s, x, y, size, col='#ffffff', a=1.0, out=12):
    c.new_path(); c.select_font_face('Caveat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w = c.text_extents(s).x_advance
    if E.text is not _TX: E.text(c, s, x, y, size, rgb(col), a=.001 + .999 * (a > .3))
    c.new_path(); c.move_to(x - w / 2, y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(.05, .04, .06, a); c.set_line_width(out * 2); c.stroke_preserve(); c.set_source_rgba(*rgb(col), a); c.fill()
_TX = E.text
def cloud(c, x, y, s=1, a=.9, col='#ffffff'):
    for dx, dy, r in ((-60, 0, 42), (-10, -22, 58), (50, -4, 46), (0, 14, 50)): c.new_path(); c.arc(x + dx * s, y + dy * s, r * s, 0, TAU); fill(c, rgb(col), a)
def sky(c, top, bot, sun=None, t=0, clouds=0):
    cam(c, .5); vgrad(c, -700, -500, W + 1400, H + 1000, rgb(top), rgb(bot))
    if sun: glow(c, sun[0], sun[1], 560, rgb('#fff2c4'), .7); c.new_path(); c.arc(sun[0], sun[1], 95, 0, TAU); fill(c, rgb('#fff6dc'))
    for i in range(clouds): cloud(c, (i * 530 + t * (9 + i * 3)) % 2500 - 250, 130 + (i * 97) % 230, .9 + .3 * (i % 3))
def room(c, wall='#e9d7b4', floor='#9b6b48', y=800, stripe='#d9c498', wood=True):
    cam(c, .75); FB(c, -600, -500, W + 1200, 2000, wall)
    for i in range(-3, 14): LN(c, i * 175, -500, i * 175, y, lw=3, col=stripe)
    FB(c, -600, y - 34, W + 1200, 34, '#ffffff', .35); cam(c, 1); c.new_path(); c.rectangle(-600, y, W + 1200, 900); fs(c, rgb(floor), 7)
    if wood:
        for i in range(1, 5): LN(c, -600, y + i * i * 16, W + 600, y + i * i * 16, lw=2, a=.18)
def window(c, x, y, w, h, night=False, seed=1):
    R(c, x - 14, y - 14, w + 28, h + 28, 8, '#fbf7ee', 6); c.save(); c.new_path(); c.rectangle(x, y, w, h); c.clip(); vgrad(c, x, y, w, h, rgb('#1b2748' if night else '#7fbde6'), rgb('#3d4a7a' if night else '#d9eef7'))
    for i in range(int(w / 70) + 1): hh = h * (.35 + .13 * ((i * 7 + seed) % 4)); c.new_path(); c.rectangle(x + i * 72 - 10, y + h - hh, 62, hh); fs(c, rgb(('#2a3558', '#34406a')[i % 2] if night else ('#8ba5bb', '#a8bccb')[i % 2]), 4); city_windows(c, x + i * 72 - 10, y + h - hh, 62, hh, i + seed, '#ffd27a' if night else '#eef5f8', .8)
    c.restore(); c.new_path(); c.rectangle(x, y, w, h); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); LN(c, x + w / 2, y, x + w / 2, y + h, lw=7); LN(c, x, y + h / 2, x + w, y + h / 2, lw=7)
def plant(c, x, y, s=1):
    with at(c, x, y, s):
        for a in (-1.0, -.5, 0, .5, 1.0): c.save(); c.translate(0, -70); c.rotate(a + .03 * math.sin(E.TNOW * 1.4 + a)); c.new_path(); c.move_to(0, 0); c.curve_to(-34, -60, -20, -130, 0, -160); c.curve_to(20, -130, 34, -60, 0, 0); fs(c, rgb('#4b8b5a'), 4); c.restore()
        PG(c, [(-44, -78), (44, -78), (32, 0), (-32, 0)], '#c9683f', 5)
def finish(c, v=.4): screen(c); vignette(c, v)

# ------------------------------------------------------------------ the cast
LOOKS = dict(ada=dict(skin='#7a4a2e', hair='#17110f', style='bun', jacket='#e2a032', shirt='#fff6e2', pants='#2d3f66'),
    ollila=dict(skin='#f0c8a4', hair='#b9b4aa', style='slick', jacket='#2d4a78', tie='#c8a23a', glasses=True), balsillie=dict(skin='#efc39a', hair='#3a2a20', style='slick', jacket='#30343c', tie='#b5352f'),
    laz=dict(skin='#f2cda8', hair='#e4e2de', style='slick', jacket='#23262e', shirt='#8fb0d0'), elop=dict(skin='#f2c9a0', hair='#6b4a30', style='short', jacket='#39506e', shirt='#f4f1ea', glasses=True),
    jobs=dict(skin='#f0c8a4', hair='#8d8780', style='short', jacket=None, shirt='#17171b', pants='#3f5f8f', glasses=True, beard='stubble'), eng=dict(skin='#f2d0ac', hair='#b0703a', style='curly', jacket=None, shirt='#4b8b5a'),
    g=dict(skin='#8a5a3c', hair='#1c1512', style='short', jacket='#34507e', tie='#d8a53a'), m=dict(skin='#f0c49c', hair='#4a3020', style='bob', jacket='#7a3f5f', shirt='#fff6ea'),
    boy=dict(skin='#6a4028', hair='#17110f', style='short', jacket=None, shirt='#3f8f6a'), girl=dict(skin='#8a5a3c', hair='#17110f', style='long', jacket=None, shirt='#d8487a', pants='#3a2a50'),
    heins=dict(skin='#f2cda8', hair='#c9a36a', style='short', jacket='#4a4f58', glasses=True), man2=dict(skin='#f2c9a0', hair='#2a1d16', style='bald', jacket='#5a5f68', tie='#3b6ea5'), lady=dict(skin='#c68e63', hair='#2a1a14', style='long', jacket='#3f6f7f'))
TALK = ('rest', 'point', 'shrug', 'stop', 'hips', 'up')
def talkpose(q, who, base='rest'):
    """a new gesture on every line this person speaks, held, then back to base"""
    tr = [(-9, base)]
    for i, l in enumerate(q.lines):
        if l['who'] == who: tr += [(l['t0'] - .06, TALK[1 + (i * 2 + len(l['txt'])) % 5]), (l['t1'] + .15, base)]
    return pose(q.tg, tr)
def who_talks(q): return next((l['who'] for l in q.lines if l['t0'] - .1 <= q.tg < l['t1'] + .1), None)
def man(c, q, x, y, s, look, who=None, base='rest', hands=None, **k):
    k.setdefault('blink', blinking(q.tg, x * .01)); k.setdefault('mouth', q.m(who) if who else 0)
    actor(c, x, y, s, LOOKS[look] if isinstance(look, str) else look, hands or (talkpose(q, who, base) if who else pose(q.tg, [(-9, base)])), **k)

def _limbs(c, w, sh, hands, col, t, walk, glove='#fbf7ee', front=True):
    for i, sd in enumerate((-1, 1)): hx, hy = hands[i]; limb(c, sd * (w + 2), sh, hx, hy, -sd if hy > sh - 60 else sd, 66, 17, col, glove, 17)
def _legs(c, t, walk, dx=40, y=-60, col='#33333d'):
    for sd in (-1, 1):
        k = math.sin(t * 9 + sd) * walk; limb(c, sd * dx, y, sd * (dx + 4) + k * 38, -6, -sd, 34, 16, col); EL(c, sd * (dx + 9) + k * 38, -6, 23, 12, '#1b1a20', 4)
PH = dict(rest=((-138, -110), (138, -110)), up=((-165, -330), (165, -330)), point=((-138, -110), (215, -245)), shrug=((-200, -235), (200, -235)), stop=((-138, -110), (185, -300)), hips=((-118, -135), (118, -135)), wave=((-138, -110), (190, -330)), think=((-60, -120), (66, -175)), fear=((-70, -250), (70, -250)))
def phands(q, who, base='rest', act=True):
    tr = [(-9, PH[base])]
    if act:
        for i, l in enumerate(q.lines):
            if l['who'] == who: tr += [(l['t0'] - .06, PH[TALK[1 + (i * 2 + len(l['txt'])) % 5]]), (l['t1'] + .15, PH[base])]
    return pose(q.tg, tr)
def _mood(q, who, f):
    """listener looks at the speaker, reacts; speaker looks out"""
    s = who_talks(q); f.setdefault('mouth', q.m(who)); f.setdefault('blink', blinking(q.tg, {'K': .3, 'Y': 1.9, 'X': 2.7}.get(who, 1)))
    if 'gaze' not in f: f['gaze'] = (0, 0) if s in (None, who) else ({'K': -.9, 'Y': .9, 'A': 0, 'N': 0, 'X': .9}.get(s, 0), -.15 if s != 'N' else -.5)
    return f
def brick(c, q, x, y, s=1.0, hands=None, walk=0, squash=0, lean=0, legs=True, scar=None, **f):
    """the Nokia-style phone: a stout blue bar with a green screen for a face"""
    f = _mood(q, 'K', f); t = E.TNOW; hands = hands or phands(q, 'K'); scar = q.st.get('K', 0) if scar is None else scar
    with at(c, x, y, s):
        shadow(c, 0, 0, 120) if legs else None
        if legs: _legs(c, t, walk)
        c.translate(0, -42); c.rotate(lean + (.03 * math.sin(t * 9) if f['mouth'] > .1 else 0)); c.scale(1 + squash * .5 + .005 * math.sin(t * 2.3), 1 - squash - .006 * math.sin(t * 2.3)); w, h = 98, 330
        R(c, 40, -h - 44, 34, 60, 10, '#26406e', 6); c.new_path(); c.move_to(-w + 10, -h); c.curve_to(-w * .3, -h - 22, w * .3, -h - 22, w - 10, -h); c.curve_to(w + 12, -h + 60, w + 4, -90, w - 12, -16); c.curve_to(w * .4, 14, -w * .4, 14, -w + 12, -16); c.curve_to(-w - 4, -90, -w - 12, -h + 60, -w + 10, -h); c.close_path()
        c.set_source_rgb(*rgb('#3a66ad')); c.fill_preserve(); shade(c, 0, -h * .55, 170, .3); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        R(c, -80, -h + 18, 160, 146, 22, '#1e2c4c', 5); sc_ = '#bfe07e' if not f.pop('off', 0) else '#56663f'; R(c, -70, -h + 28, 140, 126, 14, sc_, 4); f.setdefault('skin', sc_); face(c, 0, -h + 92, 56, **f)
        for r in range(4):
            for k in range(3): c.new_path(); c.save(); c.translate(-50 + k * 50, -142 + r * 33 + abs(k - 1) * -4); c.scale(1, .6); c.arc(0, 0, 18, 0, TAU); c.restore(); fs(c, rgb('#dfe7f2'), 4)
        if scar:
            with at(c, 62, -h + 4, 1, .5): R(c, -34, -12, 68, 24, 10, '#e9b98a', 4); R(c, -10, -12, 20, 24, 2, '#f6d7b4', 3)
        if scar > 1:
            LN(c, 90, -190, 128, -150, lw=4)
            with at(c, 134, -120, 1, .2 + .06 * math.sin(t * 2)): R(c, -44, -30, 88, 62, 8, '#f4d35e', 5); text(c, 'SOLD', 0, 14, 42, rgb('#b5281f'))
        _limbs(c, w, -175, hands, '#3a66ad', t, walk)
def berry(c, q, x, y, s=1.0, hands=None, walk=0, squash=0, lean=0, legs=True, led=None, scar=None, **f):
    """the BlackBerry-style phone: wide, dark, a full keyboard and one red light"""
    f = _mood(q, 'Y', f); t = E.TNOW; hands = hands or phands(q, 'Y'); led = q.st.get('led', 1) if led is None else led; scar = q.st.get('Y', 0) if scar is None else scar
    with at(c, x, y, s):
        shadow(c, 0, 0, 130)
        if legs: _legs(c, t, walk, 46, col='#4b3b66')
        c.translate(0, -42); c.rotate(lean + (.03 * math.sin(t * 8) if f['mouth'] > .1 else 0)); c.scale(1 + squash * .5 + .005 * math.sin(t * 2.1 + 1), 1 - squash - .006 * math.sin(t * 2.1 + 1)); w, h = 116, 300
        c.new_path(); rr(c, -w, -h, 2 * w, h + 8, 40); c.set_source_rgb(*rgb('#3d3554')); c.fill_preserve(); shade(c, 0, -h * .55, 170, .3); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.new_path(); rr(c, -w + 9, -h + 9, 2 * w - 18, h - 10, 32); c.set_source_rgb(*rgb('#a89cc4')); c.set_line_width(4); c.stroke()
        sc_ = '#e8dcf8' if not f.pop('off', 0) else '#6a6478'; R(c, -90, -h + 38, 180, 124, 10, sc_, 5); f.setdefault('skin', sc_); face(c, 0, -h + 101, 58, **f)
        on = led * (1 if (t * 1.1) % 1 < .35 else .12); C(c, 78, -h + 22, 8, '#ff3b30' if on > .5 else '#5a1c1c', 3)
        if on > .5: glow(c, 78, -h + 22, 60, (1, .2, .15), .75)
        C(c, 0, -116, 11, '#e8e4f2', 4)
        for r in range(4):
            for k in range(9 - (r == 3)): R(c, -92 + k * 20.7 + (r == 3) * 10, -94 + r * 22 - abs(k - 4) * 1.6, 16, 15, 4, '#15131c', 2); FB(c, -88 + k * 20.7 + (r == 3) * 10, -90 + r * 22 - abs(k - 4) * 1.6, 8, 4, '#cfc6e2', .8)
        if scar:
            with at(c, -86, -h + 10, 1, -.6): R(c, -32, -11, 64, 22, 10, '#e9b98a', 4)
        _limbs(c, w, -170, hands, '#57497a', t, walk)
def slab(c, q, x, y, s=1.0, hands=None, walk=0, squash=0, lean=0, legs=True, **f):
    """the glass newcomer: all screen, very pleased with itself"""
    f = _mood(q, 'X', f); t = E.TNOW; hands = hands or phands(q, 'X'); f.setdefault('smile', .9); f.setdefault('lid', .22)
    with at(c, x, y, s):
        shadow(c, 0, 0, 105)
        if legs: _legs(c, t, walk, 34, col='#c9ced6')
        c.translate(0, -42); c.rotate(lean); c.scale(1 + squash * .5, 1 - squash + .006 * math.sin(t * 2)); w, h = 92, 330
        R(c, -w, -h, 2 * w, h + 6, 34, '#17181d', 7); c.new_path(); rr(c, -w + 12, -h + 14, 2 * w - 24, h - 22, 24); g = cairo.LinearGradient(-w, -h, w, 0)
        for o, k in ((0, '#ff9a6b'), (.5, '#e0609a'), (1, '#5a6fe0')): g.add_color_stop_rgb(o, *rgb(k))
        c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.new_path(); poly(c, [(-w + 26, -h + 22), (-w + 78, -h + 22), (-w + 22, -60), (-w + 16, -60)]); fill(c, (1, 1, 1), .22)
        f.setdefault('skin', '#e57a92'); face(c, 0, -h + 130, 62, **f)
        _limbs(c, w, -170, hands, '#d7dbe2', t, walk)
HERO = dict(K=brick, Y=berry, X=slab)
def mini(kind):
    """simple icon version of a phone, about 150 px tall, centred"""
    def f(c):
        if kind == 'K': R(c, -32, -70, 64, 140, 16, '#3a66ad', 5); R(c, 10, -88, 14, 24, 5, '#26406e', 4); R(c, -23, -56, 46, 44, 6, '#bfe07e', 4); [C(c, -18 + k * 18, 6 + r * 18, 6, '#dfe7f2', 2.5) for r in range(4) for k in range(3)]
        elif kind == 'Y': R(c, -44, -66, 88, 132, 18, '#3d3554', 5); R(c, -34, -52, 68, 52, 5, '#e8dcf8', 4); C(c, 30, -59, 4, '#ff3b30', 2); [R(c, -36 + k * 12.6, 12 + r * 13, 9, 9, 2, '#cfc6e2', 1.5) for r in range(3) for k in range(6)]
        else: R(c, -34, -70, 68, 140, 14, '#17181d', 5); R(c, -27, -61, 54, 122, 9, '#e0709a' if kind == 'X' else '#4fae8a', 3); [R(c, -19 + k * 15, -48 + r * 18, 10, 10, 3, ('#ffffff', '#ffd84d', '#9fe0ff')[(r + k) % 3], 1.5) for r in range(4) for k in range(3)]
    return f

# ------------------------------------------------------------------ icons, all centred, about 150 px
def i_roll(c): R(c, -20, -10, 84, 70, 4, '#fdfbf4', 5); EL(c, -10, -10, 50, 46, '#ffffff', 5); EL(c, -10, -10, 18, 16, '#c9a36a', 4)
def i_boot(c): c.new_path(); c.move_to(-40, -75); c.line_to(18, -75); c.line_to(22, 10); c.curve_to(50, 14, 78, 26, 78, 56); c.line_to(-42, 56); c.close_path(); fs(c, rgb('#3f8f5a'), 6); R(c, -46, 54, 130, 18, 6, '#26302a', 5); R(c, -44, -84, 68, 18, 6, '#e8c14a', 5)
def i_tyre(c): C(c, 0, 0, 72, '#26262c', 6); C(c, 0, 0, 40, '#c9ced6', 5); [LN(c, math.cos(a) * 12, math.sin(a) * 12, math.cos(a) * 38, math.sin(a) * 38, lw=6) for a in np.arange(5) * TAU / 5 + E.TNOW]; C(c, 0, 0, 12, '#7a808a', 4)
def i_cable(c):
    for r in (66, 50, 34): c.new_path(); c.arc(0, 0, r, 0, TAU); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke(); c.new_path(); c.arc(0, 0, r, 0, TAU); c.set_source_rgb(*rgb('#d8642f')); c.set_line_width(9); c.stroke()
    LN(c, 60, 24, 96, 72, lw=15); LN(c, 60, 24, 96, 72, lw=8, col='#d8642f')
def i_tv(c): LN(c, -20, -60, -50, -96, lw=6); LN(c, 20, -60, 50, -96, lw=6); R(c, -84, -62, 168, 124, 16, '#a5653a', 6); R(c, -70, -48, 108, 96, 18, '#9fc6d8', 5); C(c, 60, -22, 10, '#e8d7a8', 4); C(c, 60, 12, 10, '#e8d7a8', 4)
def i_mail(c): R(c, -70, -46, 140, 92, 8, '#fffdf4', 5); c.new_path(); c.move_to(-68, -42); c.line_to(0, 14); c.line_to(68, -42); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); C(c, 54, -42, 17, '#e0463a', 4)
def i_coin(c): C(c, 0, 0, 52, '#f0c04a', 6); c.new_path(); c.arc(0, 0, 40, 0, TAU); c.set_source_rgba(*INK, .5); c.set_line_width(3); c.stroke(); text(c, '$', 0, 22, 66, INK)
def i_cash(c): [R(c, -70 + k * 4, -24 - k * 13, 140, 60, 5, '#79b471', 4) for k in range(4)]; C(c, 12, -34, 17, '#d9edcf', 3)
def i_house(c): R(c, -56, -24, 112, 88, 4, '#f3dcae', 5); PG(c, [(-76, -20), (0, -86), (76, -20)], '#b5452f', 6); R(c, -14, 14, 30, 50, 3, '#6b4526', 4); R(c, 26, -6, 22, 22, 2, '#9fd0e8', 3)
def i_crown(c): PG(c, [(-62, 40), (-70, -36), (-32, 0), (0, -58), (32, 0), (70, -36), (62, 40)], '#f0c04a', 6); [C(c, x, y, 9, '#e0463a', 3) for x, y in ((-70, -40), (0, -62), (70, -40))]
def i_watch(c): R(c, -24, -84, 48, 168, 12, '#3a3f4a', 5); R(c, -40, -42, 80, 84, 20, '#17181d', 5); text(c, '9:41', 0, 12, 34, (1, 1, 1))
def i_photo(c): R(c, -62, -66, 124, 136, 5, '#ffffff', 5); FB(c, -50, -54, 100, 84, '#8ecbea'); PG(c, [(-50, 30), (-14, -18), (14, 12), (28, -4), (50, 30)], '#4b8b5a', 3); C(c, 26, -32, 12, '#ffd84d', 2)
def i_chat(c): R(c, -74, -56, 120, 66, 22, '#ffffff', 5); R(c, -38, 2, 114, 60, 22, '#8fe08a', 5); [C(c, -42 + k * 26, -23, 6, '#8a8f98', 0.1) for k in range(3)]; LN(c, 30, 34, 38, 42, lw=5, col='#2b7fd0'); LN(c, 38, 42, 56, 22, lw=5, col='#2b7fd0')
def i_card(c): R(c, -78, -48, 156, 98, 12, '#3b5fc0', 5); FB(c, -76, -26, 152, 20, '#17181d'); R(c, -60, 8, 36, 24, 5, '#f0c04a', 3)
def i_family(c): [(C(c, x, y - 26, 21 * k, s, 4), PG(c, [(x - 25 * k, y + 52), (x - 18 * k, y - 4), (x + 18 * k, y - 4), (x + 25 * k, y + 52)], q, 4)) for x, y, k, s, q in ((-44, 0, 1, '#8a5a3c', '#3b6ea5'), (42, 0, 1, '#7a4a2e', '#d8487a'), (0, 20, .75, '#8a5a3c', '#e0a63a'))]
def i_chip(c): [(LN(c, -70, k, 70, k, lw=7, col='#c9a23a'), LN(c, k, -70, k, 70, lw=7, col='#c9a23a')) for k in (-34, -11, 11, 34)]; R(c, -50, -50, 100, 100, 8, '#26302a', 5); text(c, 'RAM', 0, 14, 42, (.8, 1, .85))
def i_torch(c): R(c, -18, -8, 36, 88, 8, '#4a505c', 5); PG(c, [(-18, -8), (18, -8), (34, -50), (-34, -50)], '#d9dee6', 5); glow(c, 0, -70, 110, rgb('#fff0a0'), .8)
def i_lock(c): c.new_path(); c.arc(0, -14, 32, math.pi, 0); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke(); c.new_path(); c.arc(0, -14, 32, math.pi, 0); c.set_source_rgb(*rgb('#c9ced6')); c.set_line_width(12); c.stroke(); R(c, -50, -14, 100, 78, 12, '#f0c04a', 6); C(c, 0, 20, 11, '#33261a', 2)
def i_lunch(c): R(c, -60, -30, 120, 76, 12, '#e0564a', 6); R(c, -26, -50, 52, 22, 10, '#8a2f28', 5); R(c, -60, -8, 120, 12, 2, '#f4d35e', 4)
def i_ward(c): R(c, -110, -190, 220, 360, 8, '#a5683a', 7); LN(c, 0, -186, 0, 166, lw=6); C(c, -16, 0, 8, '#f0c04a', 3); C(c, 16, 0, 8, '#f0c04a', 3); R(c, -122, -206, 244, 24, 6, '#7d4c28', 6)
def i_memo(c): R(c, -56, -74, 112, 148, 5, '#fffdf2', 5); [LN(c, -38, -44 + k * 22, 38 - (k % 3) * 14, -44 + k * 22, lw=4, a=.6) for k in range(6)]
def i_server(c): [(R(c, -60, -90 + k * 46, 120, 40, 5, '#39414f', 5), [C(c, -42 + j * 18, -70 + k * 46, 5, ('#58e08a', '#ffd84d')[(j + k + int(E.TNOW * 5)) % 2], 1) for j in range(3)]) for k in range(4)]
def i_film(c): R(c, -80, -56, 160, 112, 8, '#26262c', 5); [(R(c, -72 + k * 24, -50, 14, 12, 2, '#f4efe0', 1), R(c, -72 + k * 24, 38, 14, 12, 2, '#f4efe0', 1)) for k in range(6)]; FB(c, -72, -30, 144, 60, '#d8487a'); PG(c, [(-16, -20), (22, 0), (-16, 20)], '#ffffff', 3)
def i_bus(c): R(c, -90, -50, 180, 84, 12, '#f2c12e', 6); FB(c, -88, -6, 176, 10, '#26262c'); [R(c, -78 + k * 40, -40, 32, 28, 4, '#bfe0f0', 4) for k in range(4)]; [C(c, x, 36, 18, '#26262c', 5) for x in (-50, 50)]
def i_truck(c): R(c, -96, -60, 120, 92, 5, '#f2f0ea', 5); R(c, 28, -34, 62, 66, 10, '#c8463c', 5); R(c, 52, -24, 30, 26, 4, '#cfe4f2', 4); [C(c, x, 36, 17, '#26262c', 5) for x in (-62, -20, 60)]
def i_shield(c): c.new_path(); c.move_to(0, -80); c.curve_to(30, -58, 56, -54, 66, -54); c.curve_to(66, 20, 40, 60, 0, 84); c.curve_to(-40, 60, -66, 20, -66, -54); c.curve_to(-56, -54, -30, -58, 0, -80); fs(c, rgb('#3f7fb0'), 6); LN(c, -24, 4, -4, 26, lw=12, col='#ffffff'); LN(c, -4, 26, 32, -22, lw=12, col='#ffffff')
def i_bag(c): PG(c, [(-58, -34), (58, -34), (68, 74), (-68, 74)], '#e86a4a', 6); c.new_path(); c.arc(0, -34, 28, math.pi, 0); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
def i_mast(c, u=0):
    PG(c, [(-46, 130), (-8, -120), (8, -120), (46, 130)], '#d9dee6', 5); [LN(c, -46 + k * 9.5 * 1.0, 130 - k * 62, 46 - (k + 1) * 9.5, 130 - (k + 1) * 62, lw=4) for k in range(4)]; [R(c, x, -126, 16, 56, 4, '#f4f4f4', 4) for x in (-32, 16)]; C(c, 0, -136, 9, '#ff3b30' if (E.TNOW * 1.3) % 1 < .5 else '#7a1f1a', 3)
    for k in range(3): r = 40 + ((E.TNOW * 70 + k * 45) % 135); c.new_path(); c.arc(0, -110, r, -.9, .9); c.set_source_rgba(1, 1, 1, max(0, 1 - r / 170)); c.set_line_width(7); c.stroke(); c.new_path(); c.arc(0, -110, r, math.pi - .9, math.pi + .9); c.stroke()
def app(c, k=0, s=1.0):
    col = ('#e0564a', '#3b82c4', '#4fae6a', '#f0b23a', '#8a5fc0', '#2fb0a8', '#e0709a')[k % 7]; R(c, -34 * s, -34 * s, 68 * s, 68 * s, 16 * s, col, 4)
    c.save(); c.scale(s, s); k %= 5
    if k == 0: R(c, -18, -12, 36, 26, 6, '#ffffff', 2)
    elif k == 1: C(c, 0, 0, 16, '#ffffff', 2)
    elif k == 2: PG(c, [(-11, -15), (16, 0), (-11, 15)], '#ffffff', 2)
    elif k == 3: PG(c, [(0, -18), (16, 14), (-16, 14)], '#ffffff', 2)
    else: [R(c, -15 + j * 11, 12 - 10 * (j + 1), 8, 10 * (j + 1), 1, '#ffffff', 1.5) for j in range(3)]
    c.restore()
ICON = dict(roll=i_roll, boot=i_boot, tyre=i_tyre, cable=i_cable, tv=i_tv, mail=i_mail, coin=i_coin, cash=i_cash, house=i_house, crown=i_crown, watch=i_watch, photo=i_photo, chat=i_chat, card=i_card, family=i_family, chip=i_chip,
            torch=i_torch, lock=i_lock, lunch=i_lunch, wardrobe=i_ward, memo=i_memo, server=i_server, film=i_film, bus=i_bus, truck=i_truck, shield=i_shield, bag=i_bag, mast=i_mast, oldphone=mini('K'), berry=mini('Y'), slab=mini('X'), droid=mini('D'))

# ------------------------------------------------------------------ rough country outlines (lon, lat), drawn centred in a box
NG = [(2.7, 6.4), (2.7, 7.9), (3.6, 9.8), (3.6, 11.7), (4.1, 13.5), (5.4, 13.9), (7, 13), (9, 12.8), (10.5, 13.4), (12.3, 13.1), (13.6, 13.7), (14.2, 12.4), (14.6, 11.5), (13.3, 10.1), (12.9, 8.6), (11.8, 7.1), (11.1, 6.6), (9.8, 6.8), (8.9, 5.7), (8.5, 4.8), (7.1, 4.4), (6.1, 4.3), (5.4, 5.1), (4.4, 6.3), (3.4, 6.4)]
FI = [(20.6, 69.1), (21.5, 69.3), (23.7, 68.7), (25.7, 69.1), (27.9, 70.1), (29.3, 69.6), (28.5, 68.2), (30, 67.7), (29.1, 66.9), (30.1, 65.7), (29.7, 64.4), (31.6, 62.9), (27.8, 60.5), (24.9, 60.1), (22.9, 59.8), (21.4, 60.9), (21.3, 61.9), (21.1, 62.9), (23, 63.8), (25.3, 65), (24.2, 65.8), (23.7, 67.4)]
def country(P, w, kx=1.0):
    X = [p[0] * kx for p in P]; Y = [-p[1] for p in P]; mx, my = (min(X) + max(X)) / 2, (min(Y) + max(Y)) / 2; k = w / (max(X) - min(X)); return [((x - mx) * k, (y - my) * k) for x, y in zip(X, Y)], (lambda lon, lat: ((lon * kx - mx) * k, (-lat - my) * k))
