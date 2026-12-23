"""
vivid.py - richer, more realistic 2D look for the LinkedIn oil and gas videos.

Same engine and beat pipeline, but objects get gradient shading, soft shadows, rim light,
glow, bloom and particles instead of flat fills.
"""
import math
import numpy as np
import cairo
import engine as E
from engine import W, H, INK, clamp, ease, smooth, back, lerp, rgb, rr, poly, glow, line, text, text_width, fire
import lib as L

# ------------------------------------------------------------------ colour helpers
def mix(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))
def lighten(c, k=0.3): return mix(c, (1, 1, 1), k)
def darken(c, k=0.3): return mix(c, (0, 0, 0), k)

def gfill(c, col, y0, y1, k=0.28, a=1.0, outline=True, lw=3):
    """fill current path with a top-lit vertical gradient; thin darker outline (illustration look)"""
    col = rgb(col) if isinstance(col, str) else col
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *lighten(col, k), a); g.add_color_stop_rgba(1, *darken(col, k), a)
    c.set_source(g)
    if outline:
        c.fill_preserve(); c.set_source_rgba(*darken(col, 0.55), a); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def hfill(c, col, x0, x1, k=0.3, a=1.0, outline=True, lw=3):
    """horizontal metallic gradient (pipes, columns, tanks)"""
    col = rgb(col) if isinstance(col, str) else col
    g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgba(0, *darken(col, k), a); g.add_color_stop_rgba(0.35, *lighten(col, k + 0.15), a)
    g.add_color_stop_rgba(1, *darken(col, k + 0.1), a)
    c.set_source(g)
    if outline:
        c.fill_preserve(); c.set_source_rgba(*darken(col, 0.55), a); c.set_line_width(lw); c.stroke()
    else:
        c.fill()

def shadow(c, x, y, w, h=None, a=0.35):
    h = h or w * 0.18
    c.save(); c.translate(x, y); c.scale(1, h / w)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, w)
    g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.arc(0, 0, w, 0, 2 * math.pi); c.fill(); c.restore()

def box(c, x, y, w, h, col, r=10, k=0.25):
    rr(c, x, y, w, h, r); gfill(c, col, y, y + h, k)

# ------------------------------------------------------------------ skies and grounds
def sky(c, top, mid, bot, d=0.6, y0=-600, y1=1500):
    E.cam(c, d)
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *rgb(top)); g.add_color_stop_rgb(0.55, *rgb(mid)); g.add_color_stop_rgb(1, *rgb(bot))
    c.set_source(g); c.rectangle(-700, y0, W + 1400, y1 - y0 + 1600); c.fill()

def stars(c, tg, n=90, seed=3, y1=900):
    r_ = np.random.default_rng(seed)
    xs, ys, ss = r_.uniform(-300, W + 300, n), r_.uniform(-200, y1, n), r_.uniform(1, 3.2, n)
    for i in range(n):
        a = 0.45 + 0.45 * math.sin(tg * (1 + i % 5) + i)
        c.arc(xs[i], ys[i], ss[i], 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()

def clouds(c, tg, y, col=(1, 1, 1), a=0.55, seed=2, speed=12, n=5):
    r_ = np.random.default_rng(seed)
    for i in range(n):
        x = (r_.uniform(-400, W + 400) + tg * speed * (0.6 + i * 0.15)) % (W + 800) - 400
        yy = y + r_.uniform(-80, 80); s = r_.uniform(0.7, 1.4)
        for j in range(5):
            c.arc(x + j * 55 * s, yy - (25 if j in (1, 2, 3) else 0) * s, (45 + (j % 2) * 20) * s, 0, 2 * math.pi)
        c.set_source_rgba(*col, a); c.fill()

def moon(c, x, y, r=70):
    glow(c, x, y, r * 4, (0.75, 0.85, 1), 0.25)
    c.arc(x, y, r, 0, 2 * math.pi); gfill(c, '#eef3ff', y - r, y + r, 0.1, outline=False)

def ground(c, y, col, d=1.0, haze=None):
    E.cam(c, d)
    c.rectangle(-700, y, W + 1400, H + 900); gfill(c, col, y, y + 700, 0.18, outline=False)
    if haze:
        g = cairo.LinearGradient(0, y - 120, 0, y + 40)
        g.add_color_stop_rgba(0, *rgb(haze), 0); g.add_color_stop_rgba(1, *rgb(haze), 0.55)
        c.set_source(g); c.rectangle(-700, y - 120, W + 1400, 160); c.fill()

def rays(c, x, y, tg, col='#9fd8ff', n=7, a=0.10, spread=0.9, length=1600):
    for i in range(n):
        ang = math.pi / 2 + (i - n / 2) * spread / n + 0.03 * math.sin(tg * 0.7 + i)
        w = 0.05 + 0.02 * (i % 3)
        poly(c, [(x, y), (x + math.cos(ang - w) * length, y + math.sin(ang - w) * length),
                 (x + math.cos(ang + w) * length, y + math.sin(ang + w) * length)])
        c.set_source_rgba(*rgb(col), a); c.fill()

def far_city(c, base, tg, seed=7, col='#16213e', h0=120, h1=420, lights='#ffd27a'):
    r_ = np.random.default_rng(seed); x = -600
    while x < W + 600:
        w = int(r_.integers(60, 150)); h = int(r_.integers(h0, h1))
        c.rectangle(x, base - h, w, h); gfill(c, col, base - h, base, 0.12, outline=False)
        for yy in range(int(base - h + 20), int(base - 20), 34):
            for xx in range(int(x + 12), int(x + w - 18), 26):
                if (xx * 13 + yy * 7 + seed) % 7 < 2:
                    c.rectangle(xx, yy, 10, 14); c.set_source_rgba(*rgb(lights), 0.6 + 0.3 * math.sin(tg + xx)); c.fill()
        x += w + int(r_.integers(6, 30))

# ------------------------------------------------------------------ industrial objects
def datacenter(c, x, base, s=1.0, tg=0.0, w=900, glowcol='#4cc9f0'):
    """long low hall, louvres, rooftop chillers with spinning fans, LED strip, lit doors"""
    c.save(); c.translate(x, base); c.scale(s, s)
    shadow(c, 0, 6, w * 0.6, 40)
    hh = 300
    rr(c, -w / 2, -hh, w, hh, 8); gfill(c, '#d8dee9', -hh, 0, 0.18)
    rr(c, -w / 2, -hh - 26, w, 30, 6); gfill(c, '#7f8c9f', -hh - 26, -hh, 0.2)
    for i in range(int(w / 60)):                               # louvres
        xx = -w / 2 + 30 + i * 60
        for q in range(6): line(c, xx, -hh + 40 + q * 20, xx + 34, -hh + 40 + q * 20, 3, (0.55, 0.6, 0.68))
    c.rectangle(-w / 2 + 10, -hh + 170, w - 20, 10)            # LED strip
    c.set_source_rgba(*rgb(glowcol), 0.9); c.fill()
    glow(c, 0, -hh + 175, w * 0.55, rgb(glowcol), 0.18)
    for i in range(3):                                         # doors
        dx = -w / 2 + 140 + i * (w - 280) / 2
        rr(c, dx - 40, -110, 80, 110, 4); gfill(c, '#2b3a55', -110, 0, 0.2)
        glow(c, dx, -55, 90, rgb('#9be7ff'), 0.25)
    for i in range(int(w / 150)):                              # chillers + fans
        cx = -w / 2 + 80 + i * 150
        rr(c, cx - 55, -hh - 90, 110, 64, 6); gfill(c, '#b7c0cc', -hh - 90, -hh - 26, 0.25)
        c.save(); c.translate(cx, -hh - 58); c.scale(1, 0.32)
        c.arc(0, 0, 44, 0, 2 * math.pi); gfill(c, '#3b4252', -44, 44, 0.2, outline=False)
        for b_ in range(4):
            a = tg * 9 + b_ * math.pi / 2
            line(c, 0, 0, math.cos(a) * 40, math.sin(a) * 40, 7, (0.75, 0.78, 0.82))
        c.restore()
        for q in range(2):                                     # heat shimmer
            ph = (tg * 0.5 + i * 0.3 + q * 0.5) % 1
            c.arc(cx + 14 * math.sin(tg * 2 + i), -hh - 110 - ph * 160, 20 + ph * 30, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.12 * (1 - ph)); c.fill()
    for i in range(int(w / 40)):                               # blinking status LEDs
        on = math.sin(tg * (3 + i % 4) + i * 1.7) > 0.3
        c.arc(-w / 2 + 25 + i * 40, -hh + 205, 5, 0, 2 * math.pi)
        c.set_source_rgba(*((0.3, 1, 0.5) if i % 5 else (1, 0.3, 0.3)), 0.95 if on else 0.25); c.fill()
    c.restore()

def gas_plant(c, x, base, s=1.0, tg=0.0, running=1.0):
    """combined-cycle plant: turbine hall, two HRSG stacks with steam, transformer yard"""
    c.save(); c.translate(x, base); c.scale(s, s)
    shadow(c, 0, 6, 380, 40)
    rr(c, -320, -230, 400, 230, 8); gfill(c, '#c9d3dd', -230, 0, 0.2)        # turbine hall
    for q in range(5): rr(c, -300 + q * 76, -200, 52, 70, 4); gfill(c, '#ffd27a' if running > 0.5 else '#55606e', -200, -130, 0.15)
    for i, hx in enumerate((120, 230)):                                       # HRSG + stack
        rr(c, hx - 50, -320, 100, 320, 6); gfill(c, '#8d99ae', -320, 0, 0.25)
        rr(c, hx - 22, -560, 44, 260, 6); hfill(c, '#adb5bd', hx - 22, hx + 22)
        rr(c, hx - 22, -530, 44, 18, 2); gfill(c, '#e63946', -530, -512, 0.1)
        for q in range(6):                                                    # steam
            ph = (tg * 0.35 + q / 6 + i * 0.1) % 1
            r_ = 30 + ph * 110
            c.arc(hx + 30 * math.sin(tg * 0.8 + q) + ph * 120, -580 - ph * 420, r_, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.42 * (1 - ph) * running); c.fill()
    for q in range(3):                                                        # transformers
        rr(c, -300 + q * 90, -60, 70, 60, 4); gfill(c, '#6c757d', -60, 0, 0.2)
        for k in range(3): line(c, -290 + q * 90 + k * 22, -60, -290 + q * 90 + k * 22, -95, 4, (0.3, 0.3, 0.35))
    c.restore()

def pipeline(c, pts, tg, col='#9aa5b1', r=22, flow='#ffb703', speed=180, dots=True):
    """thick metallic pipe along a polyline, with glowing gas pellets flowing inside"""
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def path():
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
    path(); c.set_source_rgb(*darken(rgb(col), 0.6)); c.set_line_width(r * 2 + 6); c.stroke()
    path(); c.set_source_rgb(*rgb(col)); c.set_line_width(r * 2); c.stroke()
    path(); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(r * 0.5); c.stroke()
    if not dots: return
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    lens = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs]; tot = sum(lens)
    for q in range(int(tot / 70)):
        d = (q * 70 + tg * speed) % tot
        for (a, b), ln in zip(segs, lens):
            if d <= ln:
                k = d / ln; px, py = lerp(a[0], b[0], k), lerp(a[1], b[1], k)
                glow(c, px, py, r * 1.6, rgb(flow), 0.5)
                c.arc(px, py, r * 0.38, 0, 2 * math.pi); c.set_source_rgb(*lighten(rgb(flow), 0.4)); c.fill()
                break
            d -= ln

def turbine(c, x, y, r, tg, speed=6.0, col='#c0c7d0'):
    """front view of a gas turbine compressor stage: casing, spinning blades, hub"""
    c.arc(x, y, r * 1.12, 0, 2 * math.pi); gfill(c, '#495057', y - r, y + r, 0.25)
    c.arc(x, y, r, 0, 2 * math.pi); gfill(c, '#1b1f24', y - r, y + r, 0.1, outline=False)
    n = 22
    for i in range(n):
        a = tg * speed + i * 2 * math.pi / n
        c.save(); c.translate(x, y); c.rotate(a)
        poly(c, [(r * 0.25, -10), (r * 0.96, -26), (r * 0.96, 8), (r * 0.25, 12)])
        hfill(c, col, r * 0.25, r * 0.96, 0.25, lw=2); c.restore()
    c.arc(x, y, r * 0.26, 0, 2 * math.pi); gfill(c, '#adb5bd', y - r * 0.26, y + r * 0.26, 0.3)
    glow(c, x, y, r * 1.3, rgb('#ff9f1c'), 0.12)

def lng_carrier(c, x, y, s=1.0, tg=0.0, flip=False):
    """Moss-type LNG carrier: dark hull, red waterline, four spherical tanks, bridge aft"""
    c.save(); c.translate(x, y + 6 * math.sin(tg * 1.6)); c.scale(-s if flip else s, s)
    shadow(c, 0, 30, 420, 30, 0.25)
    poly(c, [(-430, -40), (400, -40), (450, -90), (440, 10), (-410, 10)])
    gfill(c, '#22303f', -90, 10, 0.2)
    poly(c, [(-410, 10), (440, 10), (420, 40), (-395, 40)]); gfill(c, '#c1121f', 10, 40, 0.15)
    for i in range(4):
        cx = -280 + i * 165
        c.arc(cx, -95, 72, math.pi, 2 * math.pi); c.close_path(); gfill(c, '#f1f3f5', -167, -95, 0.2)
        rr(c, cx - 80, -100, 160, 60, 6); gfill(c, '#adb5bd', -100, -40, 0.2)
    rr(c, 330, -200, 90, 160, 6); gfill(c, '#f8f9fa', -200, -40, 0.15)
    for q in range(3): rr(c, 342, -185 + q * 40, 66, 18, 3); gfill(c, '#4cc9f0', -185 + q * 40, -167 + q * 40, 0.1)
    rr(c, 360, -250, 30, 50, 4); gfill(c, '#e63946', -250, -200, 0.15)
    c.restore()

def sea(c, y, tg, top='#1d4e89', bot='#0b2545', d=1.0, glint='#9fd8ff'):
    E.cam(c, d)
    c.rectangle(-700, y, W + 1400, H + 900); gfill(c, top, y, y + 900, 0.0, outline=False)
    g = cairo.LinearGradient(0, y, 0, y + 900)
    g.add_color_stop_rgba(0, *rgb(top), 1); g.add_color_stop_rgba(1, *rgb(bot), 1)
    c.set_source(g); c.rectangle(-700, y, W + 1400, H + 900); c.fill()
    for k in range(14):
        yy = y + 18 + k * k * 4.5; ph = tg * (0.5 + k * 0.04)
        for j in range(-3, 14):
            xx = j * 120 + (ph * 70 + k * 41) % 120
            line(c, xx, yy, xx + 40 + k * 3, yy, 2 + k * 0.25, lighten(rgb(top), 0.35), 0.35)
    for j in range(8):
        xx = (j * 157 + tg * 40) % (W + 200) - 100
        c.arc(xx, y + 30 + (j % 3) * 18, 3, 0, 2 * math.pi); c.set_source_rgba(*rgb(glint), 0.8); c.fill()

def server_aisle(c, tg, col='#4cc9f0', vx=540, vy=780):
    """one-point perspective data hall aisle: racks both sides with LEDs, cold-aisle glow"""
    c.rectangle(-700, -700, W + 1400, H + 1400); gfill(c, '#0b132b', 0, H, 0.1, outline=False)
    poly(c, [(-300, 1500), (vx - 40, vy + 40), (vx + 40, vy + 40), (W + 300, 1500)])
    gfill(c, '#1c2541', vy, 1500, 0.15, outline=False)
    for side in (-1, 1):
        for i in range(9):
            t0 = i / 9; t1 = (i + 0.85) / 9
            def P(t, yy):                       # perspective map along the aisle
                xs = vx + side * lerp(560, 50, t)
                ys = lerp(yy, vy + (yy - 960) * 0.06, t)
                return xs, ys
            a, b_, cc, d = P(t0, 420), P(t1, 420), P(t1, 1350), P(t0, 1350)
            poly(c, [a, b_, cc, d]); gfill(c, '#1f2a44', a[1], d[1], 0.25, lw=2)
            for q in range(8):
                yy = lerp(500, 1300, q / 8)
                p0, p1 = P(t0 + 0.08, yy), P(t1 - 0.08, yy)
                on = math.sin(tg * (2 + q) + i * 1.3 + side) > -0.2
                line(c, p0[0], p0[1], p1[0], p1[1], max(1.5, 5 * (1 - t0)),
                     rgb(col) if (q + i) % 4 else rgb('#80ffdb'), 0.9 if on else 0.25)
    glow(c, vx, vy, 520, rgb(col), 0.22)
    c.rectangle(-700, -700, W + 1400, 420 + 700); gfill(c, '#0d1b2a', -700, 420, 0.1, outline=False)
    for i in range(5):
        line(c, vx - 300 + i * 150, 330, vx - 300 + i * 150, 420, 6, (0.4, 0.5, 0.6))
        rr(c, vx - 340 + i * 150, 330, 80, 14, 4); c.set_source_rgba(0.85, 0.95, 1, 0.9); c.fill()

def gpu(c, x, y, s, tg, heat=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 380, rgb('#ff6b35'), 0.25 * heat)
    rr(c, -220, -150, 440, 300, 22); gfill(c, '#2b2d42', -150, 150, 0.25)
    for i in range(14):
        line(c, -200 + i * 30, 150, -200 + i * 30, 185, 6, rgb('#d4a373'))
    rr(c, -130, -90, 260, 180, 14); gfill(c, '#8d99ae', -90, 90, 0.35)
    rr(c, -90, -55, 180, 110, 8); gfill(c, '#1b263b', -55, 55, 0.2)
    text(c, 'GPU', 0, 22, 70, rgb('#80ffdb'))
    for q in range(4):
        ph = (tg * 0.9 + q / 4) % 1
        c.arc(-120 + q * 80 + 10 * math.sin(tg * 3 + q), -170 - ph * 180, 16 + 26 * ph, 0, 2 * math.pi)
        c.set_source_rgba(1, 0.6, 0.3, 0.35 * (1 - ph) * heat); c.fill()
    c.restore()

def house(c, x, y, s, col, lit=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -40, -60, 80, 60, 4); gfill(c, col, -60, 0, 0.2, lw=2)
    poly(c, [(-50, -58), (0, -100), (50, -58)]); gfill(c, '#6d3b2b', -100, -58, 0.2, lw=2)
    rr(c, -14, -44, 28, 24, 3); c.set_source_rgba(1, 0.85, 0.45, lit); c.fill()
    c.restore()

def gauge(c, x, y, r, v, label, col='#ffb703'):
    """semicircle gauge 0..1"""
    c.arc(x, y, r, math.pi, 2 * math.pi); c.set_source_rgb(0.15, 0.18, 0.24); c.set_line_width(36); c.stroke()
    c.arc(x, y, r, math.pi, math.pi + math.pi * clamp(v)); c.set_source_rgb(*rgb(col)); c.set_line_width(36); c.stroke()
    a = math.pi + math.pi * clamp(v)
    line(c, x, y, x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, 10, (1, 1, 1))
    c.arc(x, y, 16, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    L.T(c, label, x, y + 80, 64, (1, 1, 1), outline=(INK, 8))

def neon_text(c, s, x, y, size, col='#4cc9f0', a=1.0, kind='text'):
    for w_, al in ((22, 0.10), (12, 0.18), (5, 0.35)):
        c.select_font_face('Caveat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
        e = c.text_extents(s); c.move_to(x - e.x_advance / 2, y); c.text_path(s)
        c.set_source_rgba(*rgb(col), al * a); c.set_line_width(w_); c.stroke()
    L.T(c, s, x, y, size, lighten(rgb(col), 0.55), a=a, kind=kind)

def glass_panel(c, x, y, w, h, a=0.55, r=22, col='#0b132b'):
    rr(c, x, y, w, h, r); c.set_source_rgba(*rgb(col), a); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(3); c.stroke()

def bars(c, x0, base, items, k, maxv, h=520, bw=150, gap=60, glowon=True):
    """gradient bars with value labels: items=[(label, value, colour, text)]"""
    for i, (lab, v, col, s) in enumerate(items):
        kk = ease(k * len(items) - i * 0.7)
        x = x0 + i * (bw + gap); bh = h * v / maxv * kk
        if glowon and bh > 0: glow(c, x + bw / 2, base - bh, bw * 1.3, rgb(col), 0.22)
        rr(c, x, base - bh, bw, max(1, bh), 12); gfill(c, col, base - bh, base, 0.3)
        if kk > 0.9: L.T(c, s, x + bw / 2, base - bh - 28, 64, (1, 1, 1), outline=(INK, 8))
        L.T(c, lab, x + bw / 2, base + 62, 54, (1, 1, 1), outline=(INK, 8))

# ------------------------------------------------------------------ bloom post-process
def bloom(surf, strength=0.55, scale=8, threshold=0.62):
    """cheap bloom: downscale, keep only the bright parts, upscale with bilinear smoothing, screen on top"""
    sw, sh = W // scale, H // scale
    small = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh)
    cs = cairo.Context(small); cs.scale(1 / scale, 1 / scale)
    cs.set_source_surface(surf, 0, 0); cs.get_source().set_filter(cairo.FILTER_GOOD); cs.paint()
    small.flush()
    buf = np.ndarray((sh, small.get_stride() // 4, 4), np.uint8, small.get_data())[:, :sw, :]
    f = buf[..., :3].astype(np.float32) / 255
    lum = f.max(axis=2, keepdims=True)
    keep = np.clip((lum - threshold) / (1 - threshold), 0, 1)
    buf[..., :3] = (f * keep * 255).astype(np.uint8)
    small.mark_dirty()
    blur = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw // 2, sh // 2)    # extra softening pass
    cb = cairo.Context(blur); cb.scale(0.5, 0.5); cb.set_source_surface(small, 0, 0); cb.paint()
    c = cairo.Context(surf)
    for sc_, src, al in ((scale, small, strength * 0.6), (scale * 2, blur, strength)):
        c.save(); c.scale(sc_, sc_); c.set_source_surface(src, 0, 0)
        c.get_source().set_filter(cairo.FILTER_BILINEAR)
        c.set_operator(cairo.OPERATOR_SCREEN); c.paint_with_alpha(al); c.restore()
    surf.flush()
