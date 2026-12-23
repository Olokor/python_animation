"""story.py - the two full-screen story scenes in chapter 1.
flat:   a tenant in a rented apartment tries to pay the landlord, the transfer is declined, the landlord is furious (T01-01, T01-02)
bankpc: inside the bank, a computer scans millions of past transfers and learns what fraud looks like (T01-04)
"""
import math
import engine as E
from engine import *
import motion as M, props as PR
SH = None
def bind(show): global SH; SH = show
def cue(i, w=None): return E.TNOW - (SH.at(i, w) if w else SH.T[i][0]) if i in SH.T else -9
def u0(x): return max(0.0, x)
TEN = dict(skin='#5a3a26', shirt='#e08a3a', pants='#2b3a55', hair='#14100c', style='short')
LORD = dict(skin='#7a4a2e', shirt='#f2efe6', pants='#3a2f2a', hair='#d9d4cc', style='bald', beard='full')
def phone_ui(c, x, y, s, sent, declined):
    c.save(); c.translate(x, y); c.scale(s, s)
    PR.R(c, -150, -270, 300, 540, 40, '#1d2029', 8); PR.R(c, -128, -228, 256, 450, 16, '#eef4ff', 4)
    text(c, 'Transfer', 0, -170, 40, INK); text(c, 'to: Landlord (Mr. Ade)', 0, -122, 26, (.3, .35, .4))
    text(c, 'N350,000', 0, -40, 64, (.1, .45, .25), bold=True); text(c, 'Rent - new apartment', 0, 6, 26, (.35, .35, .4))
    if declined > 0:
        k = M.spring(declined, 2.4, 6) if declined < 1.5 else 1; c.save(); c.translate(0, 110); c.scale(k, k)
        PR.R(c, -118, -54, 236, 108, 14, '#d9473a', 5); text(c, 'DECLINED', 0, 14, 48, (1, 1, 1), bold=True); c.restore()
        text(c, 'suspicious activity', 0, 200, 28, (.78, .2, .2))
    elif sent > 0:
        n = int(E.TNOW * 6) % 4; text(c, 'sending' + '.' * n, 0, 120, 40, (.2, .35, .6))
    else:
        PR.R(c, -96, 70, 192, 84, 40, '#3a8f5a', 5); text(c, 'SEND', 0, 128, 44, (1, 1, 1), bold=True)
    c.restore()
def flat(c, t, tg):
    """the rented apartment"""
    PR.room(c, wall='#d9c7a3', floor='#8a5e3e', y=820); PR.window(c, 120, 210, 300, 260); PR.plant(c, 400, 820, 1.1)
    PR.R(c, 480, 640, 470, 150, 30, '#5b7fa6', 6); PR.R(c, 460, 600, 90, 200, 30, '#4e6f93', 6); PR.R(c, 880, 600, 90, 200, 30, '#4e6f93', 6)      # sofa
    for k, (x, y) in enumerate(((150, 760), (250, 790), (190, 700))): PR.R(c, x, y - 60, 110, 70 if k != 2 else 60, 4, '#c9a06a', 5); line(c, x + 10, y - 30, x + 100, y - 30, 3, (.5, .35, .2))   # moving boxes: just moved in
    # door on the right; the landlord arrives when "landlord" is said
    PR.R(c, 1440, 280, 300, 540, 6, '#5a3a24', 8); a_in = clamp(u0(cue('T01-01', 'landlord')) / .8)
    if a_in > 0:
        c.save(); c.rectangle(1450, 290, 280, 530); c.clip(); PR.FB(c, 1450, 290, 280, 530, '#2b2420'); c.restore()
        dv = cue('T01-02', 'declined'); mad = dv > 0; fury = clamp(dv / 1.0) if mad else 0
        shake = 6 * math.sin(E.TNOW * 40) * fury; x = lerp(1820, 1590, M.inout(a_in)) + shake
        arm = (1.9 + .5 * math.sin(E.TNOW * 14)) if mad else (1.25 if cue('T01-01', 'expecting') > 0 else .2)
        person(c, x, 815, 1.15, mood='angry' if mad else 'neutral', armL=.2 if not mad else 1.6 + .4 * math.sin(E.TNOW * 11), armR=arm, flip=True, blink=blinking(E.TNOW, 1.2), mouth=.6 * abs(math.sin(E.TNOW * 9)) if mad else 0, **LORD)
        if mad:
            steam(c, E.TNOW, x - 20, 360, 1.2); steam(c, E.TNOW + .4, x + 25, 350, 1.0)
            if dv > .35: PR.plate(c, 1600, 205, 'WHERE IS MY MONEY?!', dv - .35, 40, '#ff8a7a', rot=-.04)
        elif cue('T01-01', 'expecting') > 0: PR.plate(c, 1600, 215, 'My rent, please.', cue('T01-01', 'expecting'), 34, '#fff3c4', rot=-.04)
    # the tenant, phone in hand
    dv = cue('T01-02', 'declined'); worried = dv > 0
    person(c, 720, 815, 1.05, mood='worried' if worried else ('happy' if cue('T01-01', 'yeah') > 0 else 'neutral'), armR=1.0, armL=.3 if not worried else 2.4, blink=blinking(E.TNOW, 2.3), **TEN)
    PR.R(c, 780, 520, 34, 60, 6, '#1d2029', 4)
    # big phone screen, pops in when the amount is said
    up = cue('T01-01', '350')
    if up > 0:
        k = M.spring(up, 2.2, 6.5) if up < 1.6 else 1; PR.LN(c, 810, 520, 950, 470, lw=4, col='#ffffff', a=.6 * min(1, k))
        phone_ui(c, 1060, 430, .78 * min(1.08, k), cue('T01-01', 'for rent') > 0, dv)
    SH.fin(c, tg, .45)
ROWS = [('N12,500', 'Ikeja', 'Yaba'), ('N4,000', 'Aba', 'Owerri'), ('N250,000', 'Abuja', 'Kano'), ('N9,800', 'Benin', 'Warri'), ('N61,000', 'Lekki', 'Ajah'),
        ('N3,500', 'Enugu', 'Nsukka'), ('N780,000', 'Ibadan', 'Lagos'), ('N15,000', 'Jos', 'Bauchi'), ('N47,250', 'Kaduna', 'Zaria'), ('N1,200', 'Uyo', 'Calabar')]
def bankpc(c, t, tg):
    """inside the bank: a computer reading millions of old transfers"""
    vgrad(c, 0, 0, W, H, rgb('#0f1a2b'), rgb('#1c2c44'))
    for k in range(6):
        for side in (0, 1):
            c.save(); c.translate(120 + side * 1680, 230 + k * 120); c.scale(1.1, .9); PR.i_server(c); c.restore()
    PR.R(c, 380, 120, 1160, 760, 26, '#26303e', 8); PR.R(c, 410, 150, 1100, 700, 12, '#0c1420', 4); PR.R(c, 900, 880, 120, 70, 6, '#26303e', 6); PR.R(c, 780, 940, 360, 26, 8, '#26303e', 6)
    u = u0(cue('T01-04')); speed = 3 + 25 * clamp(u0(cue('T01-04', 'millions')) / 2.5)
    n = int(1_284_000 + 320_000 * u * (1 + u * .9)) if u > 0 else 1_284_000
    text(c, 'PAST TRANSFERS CHECKED', 960, 205, 34, (.6, .8, 1)); text(c, '{:,}'.format(n), 960, 268, 64, (.55, 1, .7), font='Patrick Hand')
    c.save(); c.rectangle(430, 300, 1060, 520); c.clip()
    off = (E.TNOW * speed * 52) % 52; show_mark = cue('T01-04', 'some honest') > 0
    for r in range(-1, 12):
        idx = int(E.TNOW * speed) - r; y = 320 + r * 52 + off; amt, a, b = ROWS[idx % len(ROWS)]; fraud = idx % 13 == 0
        if fraud and show_mark: PR.FB(c, 440, y - 34, 1040, 46, '#5a1e22', .8)
        text(c, '#%07d' % (abs(idx) * 7919 % 9999991), 520, y, 26, (.6, .7, .8), font='Patrick Hand')
        text(c, amt, 760, y, 28, (.92, .95, 1), font='Patrick Hand'); text(c, '%s -> %s' % (a, b), 1010, y, 26, (.75, .82, .9), font='Patrick Hand')
        if show_mark: text(c, 'FRAUD' if fraud else 'honest', 1340, y, 28, (1, .45, .4) if fraud else (.5, .95, .6), font='Patrick Hand')
    c.restore()
    sy = 300 + (E.TNOW * 260) % 520; c.rectangle(430, sy - 3, 1060, 6); fill(c, (.5, .9, 1), .5); glow(c, 960, sy, 300, (.4, .8, 1), .12)
    lk = cue('T01-04', 'learned')
    if lk > 0:
        PR.plate(c, 960, 72, 'LEARNING: what fraud looks like', lk, 40, '#7df9ff')
    SH.fin(c, tg, .5)
