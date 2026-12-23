"""
props.py - ready-made props for cartoon scenes: plates, pop-ins, sets and about 35 icons. Shared by the three video skills. ASCII only.
    import props as PR        PR.plate(c, x, y, 'TEXT', seconds_since_the_word)      PR.pop(c, u, x, y, PR.ICON['coin'], 1.2)
u is always "seconds since the thing should appear" (for example tg - at('line', 'word')); nothing is drawn before 0.
"""
import math, cairo
import numpy as np
from engine import *
from motion import *
import engine as E, motion as M
TAU = 2 * math.pi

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

def mini(kind):
    """simple generic phones, about 150 px tall: K = button phone, Y = keyboard phone, X / D = glass phones"""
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
            torch=i_torch, lock=i_lock, lunch=i_lunch, wardrobe=i_ward, memo=i_memo, server=i_server, film=i_film, bus=i_bus, truck=i_truck, shield=i_shield, bag=i_bag, mast=i_mast, button_phone=mini('K'), keyboard_phone=mini('Y'), smartphone=mini('X'), smartphone2=mini('D'))

def i_barrel(c, col='#e8623a'):
    R(c, -46, -62, 92, 124, 12, col, 6); EL(c, 0, -62, 46, 13, '#f39468', 5); [LN(c, -48, y, 48, y, lw=7) for y in (-26, 26)]
def i_flame(c): c.save(); c.translate(0, 70); c.scale(1.0, 1.0); fire(c, E.TNOW, 0, 0, .85); c.restore()
def i_robot(c): R(c, -54, -50, 108, 92, 20, '#b9d6e2', 5); R(c, -40, -36, 80, 62, 12, '#16252c', 3); [R(c, x - 7, -22, 14, 20, 6, '#7df9ff', .1) for x in (-18, 18)]; LN(c, -14, 12, 14, 12, lw=5, col='#7df9ff'); LN(c, 0, -50, 0, -74, lw=5); C(c, 0, -78, 8, '#ff6b5a', 4)
def i_brain(c):
    for a in range(7): C(c, math.cos(a * TAU / 7) * 46, math.sin(a * TAU / 7) * 34, 30, '#f0a0a8', 5)
    EL(c, 0, 0, 60, 46, '#f0a0a8', .1); LN(c, 0, -44, 0, 40, lw=4, a=.6)
ICON.update(barrel=i_barrel, flame=i_flame, robot=i_robot, brain=i_brain)

# ------------------------------------------------------------------ rough country outlines (lon, lat), drawn centred in a box
NG = [(2.7, 6.4), (2.7, 7.9), (3.6, 9.8), (3.6, 11.7), (4.1, 13.5), (5.4, 13.9), (7, 13), (9, 12.8), (10.5, 13.4), (12.3, 13.1), (13.6, 13.7), (14.2, 12.4), (14.6, 11.5), (13.3, 10.1), (12.9, 8.6), (11.8, 7.1), (11.1, 6.6), (9.8, 6.8), (8.9, 5.7), (8.5, 4.8), (7.1, 4.4), (6.1, 4.3), (5.4, 5.1), (4.4, 6.3), (3.4, 6.4)]
FI = [(20.6, 69.1), (21.5, 69.3), (23.7, 68.7), (25.7, 69.1), (27.9, 70.1), (29.3, 69.6), (28.5, 68.2), (30, 67.7), (29.1, 66.9), (30.1, 65.7), (29.7, 64.4), (31.6, 62.9), (27.8, 60.5), (24.9, 60.1), (22.9, 59.8), (21.4, 60.9), (21.3, 61.9), (21.1, 62.9), (23, 63.8), (25.3, 65), (24.2, 65.8), (23.7, 67.4)]
def country(P, w, kx=1.0):
    X = [p[0] * kx for p in P]; Y = [-p[1] for p in P]; mx, my = (min(X) + max(X)) / 2, (min(Y) + max(Y)) / 2; k = w / (max(X) - min(X)); return [((x - mx) * k, (y - my) * k) for x, y in zip(X, Y)], (lambda lon, lat: ((lon * kx - mx) * k, (-lat - my) * k))
