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
LOOKS = dict(boss=dict(skin='#e8b48c', hair='#2a1d16', style='short', beard='full', jacket=None, shirt='#3a3f52', pants='#22222a'),
    pip=dict(skin='#a86f48', hair='#1c1512', style='short', jacket=None, shirt='#3d5a6c', pants='#26303c'),
    vera=dict(skin='#f0c8a4', hair='#b5482f', style='bun', jacket='#f08a2c', shirt='#fff6e2', pants='#2d3f66', glasses=True),
    gran=dict(skin='#6f4228', hair='#d8d4cc', style='bun', jacket=None, shirt='#c8407a', pants='#5a2a6a'),
    brink=dict(skin='#f2cda8', hair='#b98a4a', style='curly', jacket=None, shirt='#f4f1ea', pants='#3a4a66'), bodt=dict(skin='#f0c8a4', hair='#b9b4aa', style='slick', jacket='#2d4a78', tie='#c8a23a', glasses=True),
    kino=dict(skin='#f0c8a0', hair='#1b1718', style='short', jacket='#4a5568', tie='#8a3030', glasses=True), judge=dict(skin='#8a5a3c', hair='#e4e2de', style='curly', jacket=None, shirt='#1b1a22', glasses=True),
    eng=dict(skin='#f2d0ac', hair='#5a3a24', style='short', jacket='#f4f6f8', shirt='#8fb8d8'), eng2=dict(skin='#c68e63', hair='#17110f', style='long', jacket='#f4f6f8', shirt='#8fb8d8'), eng3=dict(skin='#7a4a2e', hair='#17110f', style='short', jacket='#f4f6f8', shirt='#e0a63a', glasses=True),
    suit=dict(skin='#f2c9a0', hair='#2a1d16', style='slick', jacket='#34507e', tie='#b5352f'), suit2=dict(skin='#c68e63', hair='#1c1512', style='short', jacket='#4a3f6a', tie='#d8a53a'), suit3=dict(skin='#f0c8a4', hair='#8d8780', style='bob', jacket='#2f6a5a'))
TALK = ('rest', 'point', 'shrug', 'stop', 'hips', 'up')
def talkpose(q, who, base='rest'):
    """a new gesture on every line this person speaks, held, then back to base"""
    tr = [(-9, base)]
    for i, l in enumerate(q.lines):
        if l['who'] == who: tr += [(l['t0'] - .06, TALK[1 + (i * 2 + len(l['txt'])) % 5]), (l['t1'] + .15, base)]
    return pose(q.tg, tr)
def who_talks(q): return next((l['who'] for l in q.lines if l['t0'] - .1 <= q.tg < l['t1'] + .1), None)
def man(c, q, x, y, s, look, who=None, base='rest', hands=None, **k):
    k.setdefault('blink', blinking(q.tg, x * .01)); k.setdefault('mouth', q.m(who) if who else 0); L_ = dict(LOOKS[look]) if isinstance(look, str) else dict(look)
    actor(c, x, y, s, L_, hands or (talkpose(q, who, base) if who else pose(q.tg, [(-9, base)])), **k)
    if look in ('boss', 'pip'):                                         # the thieves wear a mask, nothing else gives them away
        t = k.get('turn', 0)
def thief(c, q, x, y, s, look, who, **k):
    """boss or pip: actor plus a flat cap / beanie drawn on the head"""
    t = k.get('turn', 0); man(c, q, x, y, s, look, who, **k)
    with at(c, x + (4 * s * t), y - 270 * s, s, k.get('lean', 0)):
        if look == 'boss': c.new_path(); c.arc(0, -36, 78, math.pi, 0); c.close_path(); fs(c, rgb('#23252e'), 5); R(c, -82, -54, 164, 26, 10, '#3a3d4a', 5)
        else: c.new_path(); c.arc(0, -36, 78, math.pi, 0); c.close_path(); fs(c, rgb('#d8443a'), 5); R(c, -84, -54, 168, 28, 12, '#f4e8d0', 5); C(c, 0, -120, 18, '#f4e8d0', 5)
WHERE = dict(B=-.95, P=.95, V=.8, N=0, M=0, T=0)
PH = dict(rest=((-330, -70), (330, -70)), up=((-360, -330), (360, -330)), shrug=((-390, -210), (390, -210)), stop=((-330, -70), (385, -290)), fear=((-120, -215), (120, -215)), hips=((-300, -100), (300, -100)), point=((-330, -70), (410, -200)), bye=((-330, -70), (370, -350)))
def box(c, q, x, y, s=1.0, hands=None, lock=None, on=0.0, squash=0, lean=0, legs=True, **f):
    """the machine: a long pale cabinet with a teal stripe, pipes, a porthole that glows violet when it works, and a face"""
    t = E.TNOW; lock = q.st.get('lock', 0) if lock is None else lock; sp_ = who_talks(q)
    f.setdefault('mouth', q.m('M')); f.setdefault('blink', blinking(q.tg, 1.3)); f.setdefault('gaze', (WHERE.get(sp_, 0), .1) if sp_ not in (None, 'M') else (0, 0)); f.setdefault('lid', .3); f.setdefault('smile', -.1)
    hands = hands or pose_box(q)
    with at(c, x, y, s):
        shadow(c, 0, 0, 330); c.rotate(lean); c.scale(1 + squash * .4 + .003 * math.sin(t * 2), 1 - squash - .005 * math.sin(t * 2)); w, h = 280, 300
        for i, sd in enumerate((-1, 1)): limb(c, sd * (w - 6), -150, hands[i][0], hands[i][1], -sd, 62, 18, '#b9c6ce', '#fbf7ee', 18)
        for k in (-190, 0, 190): R(c, k - 34, -34, 68, 34, 6, '#3a4049', 6)
        R(c, -210, -h - 64, 150, 60, 10, '#9fb0ba', 6); R(c, 40, -h - 84, 64, 76, 10, '#9fb0ba', 6); R(c, 130, -h - 52, 110, 46, 10, '#c9d4da', 6)
        c.new_path(); c.move_to(-135, -h - 64); c.curve_to(-135, -h - 120, 72, -h - 130, 72, -h - 84); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke(); c.new_path(); c.move_to(-135, -h - 64); c.curve_to(-135, -h - 120, 72, -h - 130, 72, -h - 84); c.set_source_rgb(*rgb('#e8b23c')); c.set_line_width(13); c.stroke()
        c.new_path(); rr(c, -w, -h, 2 * w, h - 26, 26); c.set_source_rgb(*rgb('#eef2f2')); c.fill_preserve(); shade(c, 0, -h * .5, 340, .22); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        FB(c, -w + 4, -74, 2 * w - 8, 22, '#2f9c95'); LN(c, -w + 4, -74, w - 4, -74, lw=4); LN(c, -w + 4, -52, w - 4, -52, lw=4)
        LN(c, -148, -h + 4, -148, -76, lw=4, a=.6); LN(c, 148, -h + 4, 148, -76, lw=4, a=.6)
        for k in range(5): R(c, -250, -258 + k * 30, 74, 14, 6, '#8fa0aa', 3)
        C(c, 214, -190, 48, '#c9d4da', 6); C(c, 214, -190, 34, '#b06cff' if on > .5 else '#39314f', 5)
        if on > 0: glow(c, 214, -190, 190, rgb('#b06cff'), .75 * on * (.8 + .2 * math.sin(t * 40)))
        [C(c, 190 + k * 24, -112, 7, (('#58e08a', '#ffd84d', '#ff5a4a')[k] if on else '#59636b') if not lock else '#ff3b30' if k == int(t * 3) % 3 else '#5a1c1c', 3) for k in range(3)]
        f.setdefault('skin', '#eef2f2'); face(c, 0, -190, 96, **f)
        if lock:
            for yy, a in ((-62, .05), (-62, -.05)):
                for k in range(19): EL(c, -270 + k * 30, yy + (k - 9) * 30 * a, 17, 10, '#aeb6bf', 4)
            with at(c, 0, -44, .62, .04 * math.sin(t * 1.5)): i_lock(c)
def pose_box(q):
    tr = [(-9, PH['rest'])]; n = ('shrug', 'stop', 'point', 'hips')
    for i, l in enumerate(q.lines):
        if l['who'] == 'M': tr += [(l['t0'] - .06, PH[n[(i + len(l['txt'])) % 4]]), (l['t1'] + .15, PH['rest'])]
    return pose(q.tg, tr)
def baby(c, q, x, y, s=1.0, drip=True, **f):
    """the same machine in 1984: small, green, big eyes, leaking oil"""
    t = E.TNOW; f.setdefault('blink', blinking(q.tg, 2.1)); f.setdefault('brow', -.6); f.setdefault('smile', .3)
    with at(c, x, y, s):
        if drip: EL(c, 10, 4, 190, 24, '#2a2118', 4); EL(c, -40, 0, 60, 7, '#5a4a38', .1)
        else: shadow(c, 0, 0, 140)
        for k in (-80, 80): R(c, k - 20, -30, 40, 30, 5, '#3a4049', 6)
        c.translate(0, 3 * math.sin(t * 22)); R(c, -56, -262, 34, 60, 8, '#8fa0aa', 5); R(c, 24, -286, 40, 80, 8, '#e8b23c', 5); R(c, -122, -210, 244, 186, 22, '#78b8a4', 7); FB(c, -118, -58, 236, 14, '#f4efe0'); f.setdefault('skin', '#78b8a4'); face(c, 0, -132, 70, **f)
        if drip:
            for k, xx in enumerate((-104, -30, 46, 108)):
                p = (t * .7 + k * .27) % 1; yy = -44 + 44 * p * p; EL(c, xx, yy, 7, 11, '#2a2118', 2)
                c.new_path(); rr(c, xx - 8, -66, 16, 22 + 10 * math.sin(t * 2 + k), 8); fill(c, rgb('#2a2118'))
def drop(c, x, y, s=1.0, sx=1.0, rot=0, **f):
    """a drop of melted tin with a face"""
    with at(c, x, y, s, rot):
        c.scale(sx, 1 / sx); glow(c, 0, 0, 190, rgb('#dfe9ff'), .35); c.new_path(); c.arc(0, 0, 100, 0, TAU); c.set_source_rgb(*rgb('#c3ccd6')); c.fill_preserve(); shade(c, 0, 0, 100, .3); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.new_path(); c.save(); c.translate(-48, -56); c.rotate(-.7); c.scale(1, .45); c.arc(0, 0, 24, 0, TAU); c.restore(); fill(c, (1, 1, 1), .8); f.setdefault('skin', '#c3ccd6'); face(c, 4, 8, 74, **f)
def bucket(c, x, y, s=1.0, fillc=None):
    with at(c, x, y, s):
        shadow(c, 0, 0, 62); c.new_path(); c.arc(0, -92, 56, math.pi, 0); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        PG(c, [(-58, -96), (58, -96), (44, 0), (-44, 0)], '#a9b4bd', 6); EL(c, 0, -96, 58, 14, fillc or '#5d6872', 5); LN(c, -53, -62, 53, -62, lw=4, a=.5); text(c, '1984', 0, -22, 36, INK)
def bulb(c, x, y, s, on=1.0, col='#ffe27a'):
    with at(c, x, y, s):
        if on > 0: glow(c, 0, 0, 260, rgb(col), .75 * on)
        C(c, 0, 0, 62, col if on > .05 else '#8a8f98', 6); R(c, -28, 54, 56, 46, 8, '#9aa2ad', 5); LN(c, -26, 70, 26, 70, lw=4); LN(c, -26, 84, 26, 84, lw=4); LN(c, -16, 50, -12, 4, lw=4); LN(c, 16, 50, 12, 4, lw=4); LN(c, -12, 4, 12, 4, lw=4)
def crate(c, x, y, s=1.0, n=''):
    with at(c, x, y, s): R(c, -70, -120, 140, 120, 4, '#c08a4e', 6); LN(c, -64, -114, 64, -6, lw=10, col='#8d5f30'); LN(c, 64, -114, -64, -6, lw=10, col='#8d5f30'); R(c, -32, -78, 64, 40, 4, '#f4ead0', 4) if n else None; text(c, n, 0, -46, 36, INK) if n else None
def beam(c, pts, k, col='#b06cff', lw=22):
    """light that grows along a path, k 0..1"""
    D = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; left = sum(D) * clamp(k); P = [pts[0]]
    for a, b, d in zip(pts, pts[1:], D):
        if left <= 0: break
        u = min(1, left / d); P.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u))); left -= d
    if len(P) < 2: return pts[0]
    for w, cc, al in ((lw * 2.6, col, .28), (lw, col, .85), (lw * .35, '#ffffff', 1)): c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*rgb(cc), al); c.set_line_width(w); c.stroke()
    return P[-1]

# ------------------------------------------------------------------ icons, all centred, about 150 px
def i_roll(c): R(c, -20, -10, 84, 70, 4, '#fdfbf4', 5); EL(c, -10, -10, 50, 46, '#ffffff', 5); EL(c, -10, -10, 18, 16, '#c9a36a', 4)
def i_boot(c): c.new_path(); c.move_to(-40, -75); c.line_to(18, -75); c.line_to(22, 10); c.curve_to(50, 14, 78, 26, 78, 56); c.line_to(-42, 56); c.close_path(); fs(c, rgb('#3f8f5a'), 6); R(c, -46, 54, 130, 18, 6, '#26302a', 5); R(c, -44, -84, 68, 18, 6, '#e8c14a', 5)
def i_tyre(c): C(c, 0, 0, 72, '#26262c', 6); C(c, 0, 0, 40, '#c9ced6', 5); [LN(c, math.cos(a) * 12, math.sin(a) * 12, math.cos(a) * 38, math.sin(a) * 38, lw=6) for a in np.arange(5) * TAU / 5 + E.TNOW]; C(c, 0, 0, 12, '#7a808a', 4)
def i_cable(c):
    for r in (66, 50, 34): c.new_path(); c.arc(0, 0, r, 0, TAU); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke(); c.new_path(); c.arc(0, 0, r, 0, TAU); c.set_source_rgb(*rgb('#d8642f')); c.set_line_width(9); c.stroke()
    LN(c, 60, 24, 96, 72, lw=15); LN(c, 60, 24, 96, 72, lw=8, col='#d8642f')
def i_tv(c): LN(c, -20, -60, -50, -96, lw=6); LN(c, 20, -60, 50, -96, lw=6); R(c, -84, -62, 168, 124, 16, '#a5653a', 6); R(c, -70, -48, 108, 96, 18, '#9fc6d8', 5); C(c, 60, -22, 10, '#e8d7a8', 4); C(c, 60, 12, 10, '#e8d7a8', 4)
def i_mail(c): R(c, -70, -46, 140, 92, 8, '#fffdf4', 5); c.new_path(); c.move_to(-68, -42); c.line_to(0, 14); c.line_to(68, -42); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); C(c, 54, -42, 17, '#e0463a', 4)
def i_coin(c): C(c, 0, 0, 52, '#f0c04a', 6); c.new_path(); c.arc(0, 0, 40, 0, TAU); c.set_source_rgba(*INK, .5); c.set_line_width(3); c.stroke(); star(c, 0, 0, 30, 13); fill(c, rgb('#b5822a'))
def i_cash(c): [R(c, -70 + k * 4, -24 - k * 13, 140, 60, 5, '#79b471', 4) for k in range(4)]; C(c, 12, -34, 17, '#d9edcf', 3)
def i_house(c): R(c, -56, -24, 112, 88, 4, '#f3dcae', 5); PG(c, [(-76, -20), (0, -86), (76, -20)], '#b5452f', 6); R(c, -14, 14, 30, 50, 3, '#6b4526', 4); R(c, 26, -6, 22, 22, 2, '#9fd0e8', 3)
def i_crown(c): PG(c, [(-62, 40), (-70, -36), (-32, 0), (0, -58), (32, 0), (70, -36), (62, 40)], '#f0c04a', 6); [C(c, x, y, 9, '#e0463a', 3) for x, y in ((-70, -40), (0, -62), (70, -40))]
def i_watch(c): R(c, -24, -84, 48, 168, 12, '#3a3f4a', 5); R(c, -40, -42, 80, 84, 20, '#17181d', 5); text(c, '9:41', 0, 12, 34, (1, 1, 1))
def i_photo(c): R(c, -62, -66, 124, 136, 5, '#ffffff', 5); FB(c, -50, -54, 100, 84, '#8ecbea'); PG(c, [(-50, 30), (-14, -18), (14, 12), (28, -4), (50, 30)], '#4b8b5a', 3); C(c, 26, -32, 12, '#ffd84d', 2)
def i_chat(c): R(c, -74, -56, 120, 66, 22, '#ffffff', 5); R(c, -38, 2, 114, 60, 22, '#8fe08a', 5); [C(c, -42 + k * 26, -23, 6, '#8a8f98', 0.1) for k in range(3)]; LN(c, 30, 34, 38, 42, lw=5, col='#2b7fd0'); LN(c, 38, 42, 56, 22, lw=5, col='#2b7fd0')
def i_card(c): R(c, -78, -48, 156, 98, 12, '#3b5fc0', 5); FB(c, -76, -26, 152, 20, '#17181d'); R(c, -60, 8, 36, 24, 5, '#f0c04a', 3)
def i_family(c): [(C(c, x, y - 26, 21 * k, s, 4), PG(c, [(x - 25 * k, y + 52), (x - 18 * k, y - 4), (x + 18 * k, y - 4), (x + 25 * k, y + 52)], q, 4)) for x, y, k, s, q in ((-44, 0, 1, '#8a5a3c', '#3b6ea5'), (42, 0, 1, '#7a4a2e', '#d8487a'), (0, 20, .75, '#8a5a3c', '#e0a63a'))]
def i_chip(c): [(LN(c, -70, k, 70, k, lw=7, col='#c9a23a'), LN(c, k, -70, k, 70, lw=7, col='#c9a23a')) for k in (-34, -11, 11, 34)]; R(c, -50, -50, 100, 100, 8, '#26302a', 5); C(c, 0, 0, 22, '#58e08a', 4)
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
def i_usb(c): R(c, -34, -40, 68, 110, 12, '#3a4a66', 6); R(c, -22, -82, 44, 44, 3, '#d9dee6', 5); FB(c, -12, -72, 9, 12, '#3a3f4a'); FB(c, 4, -72, 9, 12, '#3a3f4a'); C(c, 0, 30, 10, '#58e08a', 3)
def i_badge(c): LN(c, -20, -110, 0, -66, lw=8, col='#c8463c'); LN(c, 20, -110, 0, -66, lw=8, col='#c8463c'); R(c, -58, -66, 116, 140, 10, '#fffdf4', 6); C(c, 0, -16, 30, '#d8b08a', 4); R(c, -36, -26, 72, 18, 8, '#1b1a20', 2); text(c, 'NAME: ???', 0, 52, 26, INK)
def i_flask(c): PG(c, [(-16, -76), (16, -76), (16, -20), (64, 64), (-64, 64), (-16, -20)], '#dff0f4', 6); PG(c, [(-38, 20), (38, 20), (58, 60), (-58, 60)], '#b06cff', 3); R(c, -24, -88, 48, 14, 5, '#9aa2ad', 4)
def i_phone(c): R(c, -44, -84, 88, 168, 16, '#17181d', 6); R(c, -34, -70, 68, 140, 8, '#6fb8f0', 3); [R(c, -26 + k * 20, -56 + r * 24, 13, 13, 4, ('#ffffff', '#ffd84d', '#e0709a')[(r + k) % 3], 1.5) for r in range(4) for k in range(3)]
def i_robot(c): R(c, -54, -50, 108, 92, 20, '#b9d6e2', 5); R(c, -40, -36, 80, 62, 12, '#16252c', 3); [R(c, x - 7, -22, 14, 20, 6, '#7df9ff', .1) for x in (-18, 18)]; LN(c, -14, 12, 14, 12, lw=5, col='#7df9ff'); LN(c, 0, -50, 0, -74, lw=5); C(c, 0, -80, 8, '#ff5a4a', 4)
def i_rice(c): [(c.save(), c.translate(x, y), c.rotate(a), EL(c, 0, 0, 22, 9, '#fffaf0', 3), c.restore()) for x, y, a in ((-30, 10, .4), (10, -8, -.5), (34, 18, .9), (-6, 30, 0), (-36, -20, -.9), (24, -34, .2))]
def i_tomato(c): C(c, 0, 8, 52, '#e0402f', 6); star(c, 0, -38, 26, 10); fs(c, rgb('#4b8b3a'), 4)
def i_pepper(c): c.new_path(); c.move_to(-34, -30); c.curve_to(10, -60, 50, -20, 30, 70); c.curve_to(10, 30, -40, 30, -34, -30); fs(c, rgb('#e8452c'), 6); LN(c, -20, -38, -38, -68, lw=10, col='#4b8b3a')
ICON = dict(usb=i_usb, badge=i_badge, flask=i_flask, phone=i_phone, robot=i_robot, rice=i_rice, tomato=i_tomato, pepper=i_pepper, roll=i_roll, boot=i_boot, tyre=i_tyre, cable=i_cable, tv=i_tv, mail=i_mail, coin=i_coin, cash=i_cash, house=i_house, crown=i_crown, watch=i_watch, photo=i_photo, chat=i_chat, card=i_card, family=i_family, chip=i_chip,
            torch=i_torch, lock=i_lock, lunch=i_lunch, wardrobe=i_ward, memo=i_memo, server=i_server, film=i_film, bus=i_bus, truck=i_truck, shield=i_shield, bag=i_bag, mast=i_mast)

# ------------------------------------------------------------------ rough country outlines (lon, lat), drawn centred in a box
NG = [(2.7, 6.4), (2.7, 7.9), (3.6, 9.8), (3.6, 11.7), (4.1, 13.5), (5.4, 13.9), (7, 13), (9, 12.8), (10.5, 13.4), (12.3, 13.1), (13.6, 13.7), (14.2, 12.4), (14.6, 11.5), (13.3, 10.1), (12.9, 8.6), (11.8, 7.1), (11.1, 6.6), (9.8, 6.8), (8.9, 5.7), (8.5, 4.8), (7.1, 4.4), (6.1, 4.3), (5.4, 5.1), (4.4, 6.3), (3.4, 6.4)]
def country(P, w, kx=1.0):
    X = [p[0] * kx for p in P]; Y = [-p[1] for p in P]; mx, my = (min(X) + max(X)) / 2, (min(Y) + max(Y)) / 2; k = w / (max(X) - min(X)); return [((x - mx) * k, (y - my) * k) for x, y in zip(X, Y)], (lambda lon, lat: ((lon * kx - mx) * k, (-lat - my) * k))
