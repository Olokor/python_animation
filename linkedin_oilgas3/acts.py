"""
acts.py - acted-out scene kit for the Africa oil and gas story videos (vivid style).

Rule from DEV_O's feedback: every line is ACTED OUT. Characters move, valves turn, ships sail,
barrels roll. Numbers live on props (tags, gauges, counters), never as floating text panels.
"""
import math
import numpy as np
import cairo
import engine as E
from engine import W, H, INK, clamp, ease, smooth, back, lerp, rgb, rr, poly, glow, line, text, fire, steam
import lib as L
from lib import T, P, tag, stamp, top_label, lab_alpha, blinking, WHITE, YEL
import vivid as V

AMBER, CYAN, PINK, LIME, OIL = '#ffb703', '#4cc9f0', '#ff4d6d', '#80ffdb', '#1b1b1b'

def walk_x(k, x0, x1, t0=0.0, t1=1.0):
    return lerp(x0, x1, smooth((k - t0) / max(0.01, t1 - t0)))

def walking(k, t0, t1): return 1.0 if t0 < k < t1 else 0.0

# =====================================================================================
#  Sets
# =====================================================================================
def day_sky(c, tg, top='#4ea8de', mid='#90e0ef', bot='#caf0f8'):
    V.sky(c, top, mid, bot, 0.55); V.sun(c, 860, 470, 80) if hasattr(V, 'sun') else None
    E.cam(c, 0.55); glow(c, 860, 470, 300, rgb('#fff3b0'), 0.5); c.arc(860, 470, 80, 0, 2 * math.pi)
    V.gfill(c, '#fff3b0', 390, 550, 0.1, outline=False)
    V.clouds(c, tg, 560, a=0.7, seed=3)

def sunset_sky(c, tg):
    V.sky(c, '#3a0ca3', '#f72585', '#ffb703', 0.55)
    E.cam(c, 0.55); glow(c, 540, 900, 520, rgb('#ffd166'), 0.5)
    c.arc(540, 930, 120, 0, 2 * math.pi); V.gfill(c, '#ffe8a3', 810, 1050, 0.1, outline=False)
    V.clouds(c, tg, 620, col=(1, 0.75, 0.8), a=0.35, seed=8)

def night_sky(c, tg):
    V.sky(c, '#03071e', '#10002b', '#3c096c', 0.55); V.stars(c, tg, seed=5, y1=900); V.moon(c, 850, 460, 55)

def delta_ground(c, tg, y=1020):
    """Niger Delta: creek water, mangroves, red earth bank"""
    E.cam(c, 0.75)
    for i in range(9):                                       # distant mangrove line
        x = -200 + i * 170
        for j in range(3):
            c.arc(x + j * 50, y - 60 - (j % 2) * 25, 60, 0, 2 * math.pi)
        V.gfill(c, '#2d6a4f', y - 140, y, 0.2, outline=False)
    V.sea(c, y, tg, '#52796f', '#354f52', d=0.75, glint='#d8f3dc')
    E.cam(c, 1.0)
    c.move_to(-700, 1130); c.curve_to(200, 1080, 700, 1110, W + 700, 1090); c.line_to(W + 700, 2600)
    c.line_to(-700, 2600); c.close_path(); V.gfill(c, '#9c6644', 1090, 1500, 0.18, outline=False)

def wellhead(c, x, y, s=1.0, tg=0.0, open_=0.0, locked=False, turning=0.0):
    """Christmas-tree wellhead: stacked valves, a big handwheel, flowline. open_ 0..1 flow"""
    c.save(); c.translate(x, y); c.scale(s, s)
    V.shadow(c, 0, 4, 120, 18)
    rr(c, -70, -40, 140, 40, 6); V.gfill(c, '#6c757d', -40, 0, 0.2)
    for i, (w, h) in enumerate(((80, 70), (60, 60), (70, 60), (50, 50))):
        yy = -40 - sum(hh for _, hh in ((80, 70), (60, 60), (70, 60), (50, 50))[:i + 1])
        rr(c, -w / 2, yy, w, h, 8); V.hfill(c, '#e63946' if i in (1, 3) else '#adb5bd', -w / 2, w / 2)
    rr(c, 30, -180, 190, 34, 12); V.hfill(c, '#adb5bd', 30, 220)      # flowline arm
    c.save(); c.translate(0, -275); c.rotate(turning * 6.0)              # handwheel
    c.arc(0, 0, 56, 0, 2 * math.pi); c.set_source_rgb(*rgb('#d00000')); c.set_line_width(12); c.stroke()
    for q in range(4):
        a = q * math.pi / 2; line(c, 0, 0, math.cos(a) * 56, math.sin(a) * 56, 7, rgb('#d00000'))
    c.arc(0, 0, 12, 0, 2 * math.pi); V.gfill(c, '#6c757d', -12, 12, 0.2); c.restore()
    if locked:
        line(c, -60, -290, 60, -250, 10, rgb('#495057')); line(c, -60, -250, 60, -290, 10, rgb('#495057'))
        rr(c, -26, -250, 52, 46, 8); V.gfill(c, '#ffb703', -250, -204, 0.25)
        c.arc(0, -252, 18, math.pi, 2 * math.pi); c.set_source_rgb(*rgb('#495057')); c.set_line_width(8); c.stroke()
    if open_ > 0:
        for q in range(int(10 * open_)):
            ph = (tg * 1.5 + q / 10) % 1
            c.arc(230 + ph * 220, -163 + 30 * ph * ph, 12, 0, 2 * math.pi)
            c.set_source_rgba(0.08, 0.08, 0.08, 0.9); c.fill()
    c.restore()

def barrel(c, x, y, s=1.0, col='#1d3557', label=None, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    V.shadow(c, 0, 2, 60, 10)
    rr(c, -45, -120, 90, 120, 14); V.hfill(c, col, -45, 45)
    for yy in (-95, -60, -25): line(c, -45, yy, 45, yy, 5, V.darken(rgb(col), 0.4))
    c.save(); c.translate(0, -120); c.scale(1, 0.28); c.arc(0, 0, 45, 0, 2 * math.pi); c.restore()
    V.gfill(c, V.lighten(rgb(col), 0.2), -133, -107, 0.1)
    if label: text(c, label, 0, -50, 34, WHITE)
    c.restore()

def fence_gate(c, x0, x1, y, h=260, locked=True, tg=0.0):
    for i in range(int((x1 - x0) / 60) + 1):
        xx = x0 + i * 60
        line(c, xx, y, xx, y - h, 6, rgb('#6c757d'))
    for q in range(1, 9):
        line(c, x0, y - q * h / 9, x1, y - q * h / 9 + 18, 2, rgb('#adb5bd'), 0.8)
    line(c, x0, y - h, x1, y - h, 8, rgb('#495057'))
    if locked:
        mx = (x0 + x1) / 2
        for q in range(7):
            c.arc(mx - 90 + q * 30, y - h / 2 + 8 * math.sin(q), 16, 0, 2 * math.pi)
            c.set_source_rgb(*rgb('#868e96')); c.set_line_width(7); c.stroke()
        rr(c, mx - 40, y - h / 2 + 10, 80, 70, 10); V.gfill(c, '#ffb703', y - h / 2 + 10, y - h / 2 + 80, 0.25)
        c.arc(mx, y - h / 2 + 10, 26, math.pi, 2 * math.pi); c.set_source_rgb(*rgb('#495057')); c.set_line_width(10); c.stroke()

def reservoir(c, tg, flow=0.0, valve_open=0.0, oil_level=0.6):
    """cut-away: surface, rock layers, oil-filled sand, wellbore with a valve"""
    c.rectangle(-700, 700, W + 1400, 1800)
    V.gfill(c, '#bc6c25', 700, 900, 0.1, outline=False)
    layers = [('#dda15e', 760), ('#a98467', 860), ('#6c584c', 980), ('#3d2c1e', 1120)]
    for col, yy in layers:
        c.move_to(-700, yy)
        for xx in range(-700, W + 800, 100): c.line_to(xx, yy + 18 * math.sin(xx * 0.01))
        c.line_to(W + 700, 2600); c.line_to(-700, 2600); c.close_path(); V.gfill(c, col, yy, yy + 300, 0.15, outline=False)
    # oil sand pocket (dome trap)
    c.move_to(-100, 1180); c.curve_to(200, 900, 880, 900, 1180, 1180); c.close_path()
    V.gfill(c, '#2b2118', 950, 1180, 0.2)
    for i in range(60):
        r_ = np.random.default_rng(i)
        px, py = r_.uniform(80, 1000), r_.uniform(1000, 1170)
        if (px - 540) ** 2 / 500 ** 2 + (py - 1180) ** 2 / 240 ** 2 < 1:
            c.arc(px + 3 * math.sin(tg * 2 + i), py, 6, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.75, 0.2, 0.55); c.fill()
    # wellbore
    rr(c, 520, 680, 40, 380, 6); V.hfill(c, '#adb5bd', 520, 560)
    if flow > 0:
        for q in range(10):
            ph = (tg * 1.2 + q / 10) % 1
            c.arc(540, 1050 - ph * 360, 10, 0, 2 * math.pi); c.set_source_rgba(0.1, 0.1, 0.1, 0.9 * flow); c.fill()
    # surface valve
    c.save(); c.translate(540, 660); c.rotate(valve_open * 6)
    c.arc(0, 0, 50, 0, 2 * math.pi); c.set_source_rgb(*rgb('#d00000')); c.set_line_width(12); c.stroke()
    for q in range(4): a = q * math.pi / 2; line(c, 0, 0, math.cos(a) * 50, math.sin(a) * 50, 7, rgb('#d00000'))
    c.restore()

def fpso(c, x, y, s=1.0, tg=0.0, hum=0.0):
    """FPSO: long tanker hull with process modules, flare boom and helideck"""
    c.save(); c.translate(x, y + 5 * math.sin(tg * 1.2)); c.scale(s, s)
    V.shadow(c, 0, 40, 520, 40, 0.3)
    poly(c, [(-520, -60), (520, -60), (560, -110), (550, 30), (-500, 30)]); V.gfill(c, '#264653', -110, 30, 0.2)
    poly(c, [(-500, 30), (550, 30), (520, 60), (-480, 60)]); V.gfill(c, '#c1121f', 30, 60, 0.15)
    for i in range(6):                                          # process modules
        xx = -420 + i * 140
        V.box(c, xx, -170, 120, 110, ['#e9c46a', '#f4a261', '#adb5bd'][i % 3], 6)
        for q in range(3): line(c, xx + 10, -150 + q * 30, xx + 110, -150 + q * 30, 3, (0.3, 0.3, 0.35), 0.6)
    V.box(c, 380, -330, 140, 270, '#f8f9fa', 8)                 # accommodation
    for q in range(5): rr(c, 395, -310 + q * 48, 110, 22, 4); V.gfill(c, '#4cc9f0', -310 + q * 48, -288 + q * 48, 0.1)
    c.save(); c.translate(450, -350); c.scale(1, 0.3); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore()
    V.gfill(c, '#2a9d8f', -374, -326, 0.15)
    line(c, -470, -60, -560, -420, 14); line(c, -470, -60, -560, -420, 7, rgb('#adb5bd'))   # flare boom
    fire(c, tg, -560, -420, 0.35)
    if hum > 0:
        for q in range(3):
            ph = (tg * 0.8 + q / 3) % 1
            c.arc(0, -200, 200 + ph * 500, math.pi * 1.1, math.pi * 1.9)
            c.set_source_rgba(1, 1, 1, 0.35 * (1 - ph) * hum); c.set_line_width(5); c.stroke()
    c.restore()

def seabed_tieback(c, tg, k=1.0, depth_label=None):
    """under the sea: FPSO risers down to the seabed, a new well tied back with a glowing flowline"""
    c.rectangle(-700, 600, W + 1400, 1800)
    V.gfill(c, '#0077b6', 600, 1400, 0.0, outline=False)
    g = cairo.LinearGradient(0, 600, 0, 1400); g.add_color_stop_rgba(0, 0, 0.45, 0.7, 1); g.add_color_stop_rgba(1, 0.01, 0.07, 0.2, 1)
    c.set_source(g); c.rectangle(-700, 600, W + 1400, 1800); c.fill()
    for i in range(20):                                          # particles
        r_ = np.random.default_rng(i)
        c.arc((r_.uniform(0, W) + tg * 10) % W, (r_.uniform(650, 1250) - tg * 20) % 700 + 600, 3, 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, 0.3); c.fill()
    c.move_to(-700, 1220); c.curve_to(300, 1180, 700, 1250, W + 700, 1200); c.line_to(W + 700, 2600); c.line_to(-700, 2600)
    c.close_path(); V.gfill(c, '#6c584c', 1180, 1500, 0.2, outline=False)
    for xx in (180, 260):                                        # risers from the FPSO
        c.move_to(xx, 600); c.curve_to(xx + 40, 900, xx - 60, 1050, xx + 20, 1200)
        c.set_source_rgb(*rgb('#ffb703')); c.set_line_width(8); c.stroke()
    V.box(c, 140, 1170, 160, 50, '#adb5bd', 6)                   # existing manifold
    V.box(c, 820, 1170, 120, 50, '#e9c46a', 6)                   # new well (Bonga North)
    kk = smooth(k)
    if kk > 0:
        c.move_to(300, 1200); c.curve_to(450, 1240, 650, 1180, 300 + 520 * kk, 1200)
        c.set_source_rgb(*rgb(LIME)); c.set_line_width(10); c.stroke()
        glow(c, 300 + 520 * kk, 1200, 60, rgb(LIME), 0.5)
    if depth_label:
        line(c, 1000, 600, 1000, 1180, 5, rgb('#ffffff'), 0.7)
        T(c, depth_label, 1000, 900, 54, WHITE, outline=(INK, 8))

def rig_row(c, tg, n=10, active=5, y=1150):
    for i in range(n):
        x = 60 + i * 104
        on = i < active
        poly(c, [(x - 40, y), (x, y - 260), (x + 40, y)]); c.set_source_rgb(*(rgb('#343a40') if on else rgb('#868e96')))
        c.set_line_width(7); c.stroke()
        for q in range(4): line(c, x - 34 + q * 8, y - 50 - q * 55, x + 34 - q * 8, y - 50 - q * 55, 3,
                                rgb('#343a40') if on else rgb('#adb5bd'))
        if on:
            glow(c, x, y - 270, 40, rgb('#ffd166'), 0.5 + 0.3 * math.sin(tg * 5 + i))
        else:
            for q in range(3):                                   # cobweb
                c.arc(x, y - 200, 14 + q * 10, math.pi * 1.1, math.pi * 1.9); c.set_source_rgba(1, 1, 1, 0.4)
                c.set_line_width(1.5); c.stroke()

def market_stall(c, tg, locked=True):
    V.box(c, 160, 640, 760, 560, '#d4a373', 10)
    poly(c, [(120, 660), (960, 660), (900, 520), (180, 520)])
    for i in range(8):
        poly(c, [(180 + i * 90, 520), (270 + i * 90, 520), (260 + i * 105 * 0.9, 660), (120 + i * 105, 660)])
        V.gfill(c, '#e63946' if i % 2 else '#f1faee', 520, 660, 0.1)
    for i in range(6):                                           # rice sacks inside
        V.box(c, 210 + (i % 3) * 230, 760 + (i // 3) * 170, 190, 150, '#f8f1e5', 30)
        text(c, 'RICE', 305 + (i % 3) * 230, 850 + (i // 3) * 170, 44, rgb('#6c584c'))
    if locked:
        for q in range(12): line(c, 180, 700 + q * 40, 900, 700 + q * 40, 6, rgb('#adb5bd'), 0.85)
        rr(c, 500, 1050, 80, 70, 10); V.gfill(c, '#ffb703', 1050, 1120, 0.25)
        c.arc(540, 1050, 28, math.pi, 2 * math.pi); c.set_source_rgb(*rgb('#495057')); c.set_line_width(10); c.stroke()

def office(c, tg, wall='#e9ecef', night=False):
    E.cam(c, 0.7)
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#2b2d42' if night else wall, 0, 1200, 0.1, outline=False)
    V.box(c, 600, 380, 380, 380, '#1d3557' if night else '#a8dadc', 10)
    if not night: V.far_city(c, 760, tg, seed=4, col='#457b9d', h0=80, h1=300, lights='#f1faee')
    else: V.far_city(c, 760, tg, seed=4, col='#0b132b', h0=80, h1=300)
    E.cam(c, 1.0)
    c.rectangle(-700, 1160, W + 1400, 1400); V.gfill(c, '#6d597a', 1160, 1500, 0.15, outline=False)
    V.box(c, 80, 1000, 920, 70, '#8d6e63', 12)

def pile_of_files(c, x, y, n):
    for i in range(n):
        rr(c, x - 70 + (i % 2) * 6, y - i * 22, 140, 20, 4); V.gfill(c, '#f1faee' if i % 3 else '#ffd166', y - i * 22, y - i * 22 + 20, 0.1)

def refinery_rusty(c, x, base, s, tg, rust=1.0, lights=0.0, crane=0.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    V.shadow(c, 0, 6, 520, 40)
    for tx, tw in ((-380, 170), (-190, 130), (300, 180)):
        rr(c, tx - tw / 2, -150, tw, 150, 10); V.hfill(c, '#adb5bd', tx - tw / 2, tx + tw / 2)
    for cx_, hh, ww in ((-40, 560, 70), (60, 470, 60), (150, 390, 52)):
        rr(c, cx_ - ww / 2, -hh, ww, hh, ww / 2); V.hfill(c, '#ced4da', cx_ - ww / 2, cx_ + ww / 2)
        for q in range(4): line(c, cx_ - ww / 2, -hh + 90 + q * 95, cx_ + ww / 2, -hh + 90 + q * 95, 4, (0.3, 0.3, 0.35))
        if lights > 0:
            glow(c, cx_ + ww / 2, -hh + 40, 40, rgb('#ff5a3c'), 0.6 * lights)
            c.arc(cx_ + ww / 2, -hh + 40, 7, 0, 2 * math.pi); c.set_source_rgba(1, 0.35, 0.24, lights); c.fill()
    if rust > 0:                                                  # rust stains and cobwebs
        r_ = np.random.default_rng(3)
        for i in range(26):
            px, py = r_.uniform(-460, 400), r_.uniform(-520, -20)
            c.save(); c.translate(px, py); c.scale(1, 2.2); c.arc(0, 0, r_.uniform(6, 16), 0, 2 * math.pi); c.restore()
            c.set_source_rgba(0.62, 0.27, 0.07, 0.55 * rust); c.fill()
        for (wx, wy) in ((-75, -560), (25, -470)):
            for q in range(4):
                c.arc(wx, wy, 12 + q * 12, 0, math.pi / 2); c.set_source_rgba(1, 1, 1, 0.5 * rust); c.set_line_width(1.5); c.stroke()
    line(c, 420, 0, 420, -600, 14); line(c, 420, 0, 420, -600, 7, rgb('#ced4da'))
    if lights > 0.5: fire(c, tg, 420, -600, 0.4)
    if crane > 0:                                                 # crane swings in
        line(c, -620, 0, -620, -720, 18); line(c, -620, 0, -620, -720, 9, rgb('#ffb703'))
        a = -0.2 + 0.25 * math.sin(tg * 0.8)
        c.save(); c.translate(-620, -700); c.rotate(a * crane)
        line(c, -60, 0, 460, 0, 16); line(c, -60, 0, 460, 0, 8, rgb('#ffb703'))
        line(c, 400, 0, 400, 160 + 60 * math.sin(tg), 3)
        V.box(c, 360, 160 + 60 * math.sin(tg), 80, 60, '#e63946', 6); c.restore()
    c.restore()

def signing_table(c, tg, k):
    V.box(c, 120, 980, 840, 90, '#6d4c41', 12)
    for x, col in ((250, '#008751'), (830, '#de2910')):
        line(c, x, 980, x, 760, 6, rgb('#adb5bd'))
        poly(c, [(x, 760), (x + 90 + 6 * math.sin(tg * 3), 772), (x + 90 + 6 * math.sin(tg * 3 + 1), 830), (x, 818)])
        V.gfill(c, col, 760, 830, 0.15, lw=2)
    rr(c, 440, 950, 200, 26, 4); V.gfill(c, '#f8f9fa', 950, 976, 0.05)
    for i in range(5):                                         # camera flashes
        if math.sin(tg * 9 + i * 2.1) > 0.9: glow(c, 100 + i * 220, 560, 120, (1, 1, 1), 0.8)

def football(c, tg, k):
    c.rectangle(-700, 600, W + 1400, 1800); V.gfill(c, '#2d6a4f', 600, 1400, 0.1, outline=False)
    for q in range(8): c.rectangle(-700, 600 + q * 100, W + 1400, 50); c.set_source_rgba(1, 1, 1, 0.05); c.fill()
    line(c, -100, 900, W + 100, 900, 5, WHITE, 0.7); c.arc(540, 900, 140, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(5); c.stroke()
    V.box(c, 80, 420, 400, 160, '#111111', 10)
    T(c, 'HOME 0 - 3 AWAY', 280, 520, 54, rgb('#ffb703'))

def farm(c, tg, k, grown=0.0):
    c.rectangle(-700, 900, W + 1400, 1800); V.gfill(c, '#99582a', 900, 1400, 0.15, outline=False)
    for r_ in range(5):
        y = 960 + r_ * 70
        line(c, -100, y, W + 100, y, 10, rgb('#6f4518'), 0.7)
        for q in range(9):
            x = 50 + q * 120 + (r_ % 2) * 55
            h = 10 + 70 * grown
            line(c, x, y, x, y - h, 6, rgb('#2d6a4f'))
            if grown > 0.6:
                c.arc(x, y - h - 10, 14, 0, 2 * math.pi); V.gfill(c, '#ffd166', y - h - 24, y - h + 4, 0.2, lw=2)

def africa_outline(c, col='#40916c', hi=None):
    """stylised Africa (cartoon). hi: list of (name, x, y) markers to pulse"""
    pts = [(300, 330), (430, 300), (560, 320), (640, 360), (700, 380), (760, 450), (860, 560), (900, 600),
           (840, 640), (800, 720), (780, 820), (760, 930), (700, 1040), (640, 1130), (580, 1190), (520, 1200),
           (480, 1120), (450, 1000), (420, 900), (390, 820), (330, 780), (260, 760), (200, 700), (160, 600),
           (170, 480), (220, 400)]
    c.move_to(*pts[0])
    for i in range(1, len(pts)):
        a, b = pts[i - 1], pts[i]; c.curve_to(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, b[0], b[1])
    c.close_path(); V.gfill(c, col, 300, 1200, 0.2)

def east_africa(c, tg, ships=0.0, tz_lights=False):
    """zoomed coast: Tanzania (north) and Mozambique (south), Indian Ocean to the east"""
    V.sea(c, -700, tg, '#0a4f7a', '#062a43', d=1.0)
    E.cam(c, 1.0)
    for name, pts, col in (('TANZANIA', [(-300, 300), (620, 300), (660, 480), (600, 640), (640, 760), (-300, 760)], '#52b788'),
                           ('MOZAMBIQUE', [(-300, 780), (650, 780), (700, 900), (640, 1040), (560, 1200), (470, 1400), (-300, 1400)], '#95d5b2')):
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); V.gfill(c, col, pts[0][1], pts[-1][1], 0.15)
    line(c, -300, 770, 660, 770, 4, (1, 1, 1), 0.6)
    T(c, 'TANZANIA', 240, 560, 66, WHITE, outline=(INK, 8), kind='label')
    T(c, 'MOZAMBIQUE', 260, 1000, 66, WHITE, outline=(INK, 8), kind='label')
    c.arc(660, 830, 14, 0, 2 * math.pi); c.set_source_rgb(*rgb(AMBER)); c.fill()     # Rovuma basin / Afungi
    glow(c, 660, 830, 80, rgb(AMBER), 0.5)
    if tz_lights:
        c.arc(630, 500, 12, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    if ships > 0:
        for i in range(3):
            ph = (tg * 0.06 + i / 3) % 1
            V.lng_carrier(c, 720 + ph * 600, 860 + i * 80, 0.18, tg + i)

def thermometer(c, x, y, h, v, label=None):
    rr(c, x - 26, y - h, 52, h, 26); V.gfill(c, '#f8f9fa', y - h, y, 0.1)
    c.arc(x, y + 20, 44, 0, 2 * math.pi); V.gfill(c, '#e63946', y - 24, y + 64, 0.2)
    hh = (h - 30) * clamp(v)
    rr(c, x - 12, y - hh, 24, hh + 10, 12); V.gfill(c, '#e63946', y - hh, y, 0.2, outline=False)
    if label: T(c, label, x, y - h - 30, 60, WHITE, outline=(INK, 8))

def heated_pipe(c, tg, heat=1.0, flow=1.0, y=900):
    """cut-away of a buried heated pipeline: insulation, heat-trace cables, waxy oil moving"""
    c.rectangle(-700, y - 260, W + 1400, 600); V.gfill(c, '#9c6644', y - 260, y + 340, 0.15, outline=False)
    rr(c, -200, y - 130, W + 400, 260, 130); V.gfill(c, '#ffd166', y - 130, y + 130, 0.1)      # insulation
    rr(c, -200, y - 95, W + 400, 190, 95); V.hfill(c, '#adb5bd', -200, W + 200)                # steel wall
    rr(c, -200, y - 75, W + 400, 150, 75); V.gfill(c, '#3a2a1a', y - 75, y + 75, 0.15, outline=False)
    for q in range(14):
        xx = (q * 110 + tg * 120 * flow) % (W + 220) - 110
        c.save(); c.translate(xx, y); c.scale(1.6, 1); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.95, 0.7, 0.3, 0.35); c.fill()
    for yy in (y - 112, y + 112):                                  # glowing heat-trace cables
        line(c, -200, yy, W + 200, yy, 8, rgb('#ff4d6d'), 0.3 + 0.7 * heat)
        if heat > 0: glow(c, (tg * 300) % W, yy, 80, rgb('#ff4d6d'), 0.4 * heat)

def polish_tin(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.35); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore(); V.gfill(c, '#1b1b1b', -38, 38, 0.2)
    rr(c, -110, 0, 220, 70, 10); V.gfill(c, '#c1121f', 0, 70, 0.2)
    c.save(); c.translate(0, 0); c.scale(1, 0.33); c.arc(0, 0, 96, 0, 2 * math.pi); c.restore(); V.gfill(c, '#2b2118', -32, 32, 0.15, outline=False)
    text(c, 'WAX', 0, 50, 46, WHITE); c.restore()

def phone_chat(c, x, y, s, lines_, k, tg):
    """group-chat phone. lines_ = [(sender_side, text)] revealed with k; last can be 'typing'"""
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -230, -420, 460, 840, 50); V.gfill(c, '#14213d', -420, 420, 0.2)
    rr(c, -205, -380, 410, 760, 30); c.set_source_rgb(*rgb('#e5e5e5')); c.fill()
    rr(c, -205, -380, 410, 80, 30); c.set_source_rgb(*rgb('#2a9d8f')); c.fill()
    text(c, 'FIRST OIL TEAM', 0, -325, 40, WHITE)
    n = int(len(lines_) * clamp(k / 0.8) + 0.999)
    for i, (side, s_) in enumerate(lines_[:n]):
        yy = -260 + i * 110
        xx = -190 if side == 'l' else -10
        rr(c, xx, yy, 200, 80, 18); c.set_source_rgb(*rgb('#ffffff' if side == 'l' else '#b7e4c7')); c.fill()
        if s_ == '...':
            for q in range(3):
                c.arc(xx + 60 + q * 40, yy + 40, 10 + 3 * math.sin(tg * 8 + q), 0, 2 * math.pi); c.set_source_rgb(0.5, 0.5, 0.5); c.fill()
        else:
            text(c, s_, xx + 100, yy + 52, 34, INK)
    c.restore()

def battery(c, x, y, w, h, v, col='#e63946'):
    rr(c, x, y, w, h, 18); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    rr(c, x + w, y + h * 0.3, 24, h * 0.4, 6); c.set_source_rgb(1, 1, 1); c.fill()
    rr(c, x + 14, y + 14, max(6, (w - 28) * clamp(v)), h - 28, 10); V.gfill(c, col, y, y + h, 0.2, outline=False)

def control_room(c, tg, alarm=False):
    c.identity_matrix(); E.cam(c, 0.85)
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#0b132b', 0, 1300, 0.1, outline=False)
    for i in range(3):
        for j in range(2):
            x, y = 90 + i * 320, 380 + j * 230
            rr(c, x, y, 290, 200, 10); V.gfill(c, '#1c2541', y, y + 200, 0.2)
            for q in range(5):
                yy = y + 40 + q * 30
                line(c, x + 20, yy, x + 20 + 250 * (0.3 + 0.7 * abs(math.sin(tg * 0.7 + q + i + j))), yy, 6,
                     rgb(PINK if alarm and q == 0 else LIME), 0.8)
    E.cam(c, 1.0)
    c.rectangle(-700, 1150, W + 1400, 1400); V.gfill(c, '#1d1d2c', 1150, 1500, 0.1, outline=False)
    V.box(c, 60, 1010, 960, 80, '#2b2d42', 12)

def wedding(c, tg, k):
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#ffe5ec', 0, 1300, 0.1, outline=False)
    for i in range(14):
        x = 40 + i * 80
        c.arc(x, 380 + 25 * math.sin(i), 26, 0, 2 * math.pi); V.gfill(c, ['#ffafcc', '#bde0fe', '#ffc8dd'][i % 3], 354, 406, 0.1, lw=2)
    line(c, -100, 380, W + 100, 380, 3, (0.5, 0.5, 0.5))
    c.rectangle(-700, 1150, W + 1400, 1400); V.gfill(c, '#cdb4db', 1150, 1500, 0.1, outline=False)

def garden(c, tg, k, bloom=0.0):
    c.rectangle(-700, 1000, W + 1400, 1400); V.gfill(c, '#6a994e', 1000, 1400, 0.15, outline=False)
    for i in range(5):
        x = 150 + i * 200; h = 80 + 200 * bloom * (1 if i % 2 == 0 else 0.4)
        line(c, x, 1060, x, 1060 - h, 8, rgb('#386641'))
        if bloom > 0.4 and i % 2 == 0:
            for q in range(6):
                a = q / 6 * 2 * math.pi
                c.arc(x + math.cos(a) * 26, 1060 - h + math.sin(a) * 26, 20, 0, 2 * math.pi)
            V.gfill(c, '#ff70a6', 1060 - h - 46, 1060 - h + 46, 0.15, lw=2)
            c.arc(x, 1060 - h, 16, 0, 2 * math.pi); V.gfill(c, '#ffd670', 1060 - h - 16, 1060 - h + 16, 0.1, lw=2)

def waiting_room(c, tg, k):
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#d8f3dc', 0, 1300, 0.1, outline=False)
    V.box(c, 300, 380, 480, 170, '#1b263b', 12)
    num = 'NOW: 2019' if k < 0.5 else 'NEXT: 2030?'
    T(c, num, 540, 495, 76, rgb('#ff4d6d'))
    c.rectangle(-700, 1150, W + 1400, 1400); V.gfill(c, '#adb5bd', 1150, 1500, 0.1, outline=False)
    for i in range(5): V.box(c, 40 + i * 210, 1030, 180, 40, '#457b9d', 10)

def weather_board(c, tg, k):
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#14213d', 0, 1300, 0.1, outline=False)
    V.box(c, 100, 400, 880, 620, '#219ebc', 18)
    for i, (lab, icon, yy) in enumerate((('NOW: GAS', 'rain', 520), ('LATER: DEEPWATER', 'sun', 820))):
        T(c, lab, 620, yy + 20, 62, WHITE, outline=(INK, 8))
        if icon == 'sun':
            glow(c, 230, yy, 90, rgb('#ffd166'), 0.6); c.arc(230, yy, 55, 0, 2 * math.pi); V.gfill(c, '#ffd166', yy - 55, yy + 55, 0.1)
        else:
            for q in range(3): c.arc(200 + q * 50, yy - 10, 45, 0, 2 * math.pi)
            V.gfill(c, '#e9ecef', yy - 55, yy + 35, 0.1)
            for q in range(5):
                ph = (tg * 1.5 + q / 5) % 1
                line(c, 170 + q * 28, yy + 40 + ph * 60, 160 + q * 28, yy + 70 + ph * 60, 5, rgb('#90e0ef'))
    c.rectangle(-700, 1150, W + 1400, 1400); V.gfill(c, '#0b132b', 1150, 1500, 0.1, outline=False)

def dinner(c, tg, k):
    c.rectangle(-700, -700, W + 1400, H + 1400); V.gfill(c, '#f6bd60', 0, 1300, 0.1, outline=False)
    glow(c, 540, 700, 500, rgb('#ffcf87'), 0.35)
    c.rectangle(-700, 1150, W + 1400, 1400); V.gfill(c, '#84a59d', 1150, 1500, 0.1, outline=False)

def dinner_table(c, tg, k):
    V.box(c, 250, 1040, 580, 70, '#8d5524', 14)
    for i, x in enumerate((370, 540, 710)):                      # pots in the middle of the table
        V.box(c, x - 65, 950, 130, 90, '#495057', 26)
        if i < 2: steam(c, tg, x, 940)
    stamp(c, 710, 860, 'NEW', (k - 0.5) / 0.08, size=56, col='#2a9d8f')

def podium_doc(c, tg, k, lines_, hi):
    V.box(c, 340, 820, 400, 400, '#6d4c41', 14)
    c.save(); c.translate(540, 650); c.rotate(-0.03)
    rr(c, -330, -230, 660, 440, 10); V.gfill(c, '#fffcf2', -230, 210, 0.05)
    text(c, 'SPEECH - LAGOS', 0, -160, 50, INK)
    for i, s in enumerate(lines_):
        yy = -80 + i * 70
        if i == hi:
            hk = smooth((k - 0.2) / 0.4)
            c.rectangle(-300, yy - 44, 600 * hk, 58); c.set_source_rgba(1, 0.9, 0.2, 0.7); c.fill()
        text(c, s, -300, yy, 42, INK, align='l')
    c.restore()
