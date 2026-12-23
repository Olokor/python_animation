"""
rich.py - richer engineering graphics for the vivid cartoon style (added Dec 2026, nothing old was changed).

Ideas taken from a study of a documentary explainer (cut-away wells, one colour = one meaning, insets, receipts),
redrawn in DEV_O's own look: ink outlines, gradient light, glow and bloom.

    import rich as R

    R.PRES                                  amber = PRESSURE, in every scene, every video. Never use it for anything else
    R.strata(c, y0, y1, tg, pay=(ya, yb))   cut-away rock layers with grain, bedding lines and an oil-sand pay zone
    R.surface(c, y, tg)                     the ground line above a cut-away (soil, grass, a little sky edge)
    R.wellbore(c, x, y_top, y_bot, tg, ...) casing, cement, tubing, packer, perforations, memory gauge, flowing oil
    R.funnel(c, x, prof, ...)               the pressure funnel around a well, drawn in amber (real physics, see RES)
    R.pcurve(c, x, prof, ...)               the same pressure as a line above the rock (a profile)
    R.label(c, x, y, tx, ty, 'CASING')      thin leader-line label with a dot on the thing it names
    R.note(c, ['Depths illustrative'])      honesty notes, small and grey, bottom-left of the stage
    R.receipt(c, x, y, w, quote, src, u)    a paper clip of the real sentence from the source, underlined
    R.loupe(c, cx, cy, r, tx, ty, draw, u)  magnifier bubble with lines back to the spot it zooms into
    R.pores(c, r, tg, damage, flow)         sand grains with oil between them (draw it inside a loupe)
    R.eq(c, tokens, x, y, size, ...)        typeset formulas: fractions, subscripts, Greek drawn as shapes (no unicode)
    R.plot_horner(c, x, y, w, h, tg, ...)   animated Horner plot: points, straight line, slope triangle, p* extrapolation
    R.plot_deriv(c, x, y, w, h, tg, ...)    animated log-log pressure and derivative plot
    R.gauge_chart(c, x, y, w, h, u, ...)    pressure vs time, written in amber like a recorder pen
    R.rate_chart(c, x, y, w, h, u)          flow rate history: flow for tp, then shut in
    R.block3d(c, cx, cy, w, h, d, tg)       3D reservoir block with layered faces and wells on top

Captions: put kw={'key': 'skin'} on a beat and that word gets a highlight box in the burned-in caption.
Everything that can collide registers itself for `qa`.
"""
import math
import numpy as np
import cairo
import engine as E
from engine import W, H, INK, clamp, ease, smooth, back, lerp, rgb, rr, fs, fill, line, poly, glow, text, text_width
import lib as L
import vivid as V

PRES = '#ffb000'                  # amber = pressure
PRES_HI = '#ffd166'
OILC = '#2b2118'
STEEL = '#c7ced6'
CEMENT = '#9a9a92'
SANS = 'Arial'                    # labels and plots (Windows has Arial; the sandbox falls back to a similar sans)
SERIF = 'Georgia'                 # formulas and receipts
TAU = 2 * math.pi

# =====================================================================================
#  Example well (all numbers are a worked example, not a real well)
# =====================================================================================
RES = dict(q=500.0, B=1.2, mu=1.0, k=32.5, h=30.0, phi=0.18, ct=15e-6, rw=0.35, pi=3500.0, tp=480.0, s=8.0)

def _e1(x):
    """exponential integral E1(x) for x > 0 (vectorised)"""
    x = np.maximum(np.asarray(x, float), 1e-12)
    small = -0.5772156649 - np.log(x) + x - x ** 2 / 4 + x ** 3 / 18 - x ** 4 / 96 + x ** 5 / 600
    big = np.exp(-np.minimum(x, 700)) / x * (x * x + 2.334733 * x + 0.250621) / (x * x + 3.330657 * x + 1.681534)
    return np.where(x <= 1, small, big)

def m_slope(R_=RES): return 162.6 * R_['q'] * R_['B'] * R_['mu'] / (R_['k'] * R_['h'])

def p_at(r, t_flow, dt=0.0, R_=RES, skin=True):
    """pressure (psi) at radius r (ft) after t_flow hours of flow and then dt hours shut in (line-source solution + skin)"""
    a = 70.6 * R_['q'] * R_['B'] * R_['mu'] / (R_['k'] * R_['h'])
    c_ = 948.0 * R_['phi'] * R_['mu'] * R_['ct'] / R_['k']
    r = np.asarray(r, float)
    dp = a * _e1(c_ * r * r / max(t_flow + dt, 1e-6))
    if dt > 0: dp = dp - a * _e1(c_ * r * r / dt)
    elif skin: dp = dp + np.where(r < R_['rw'] * 6, 141.2 * R_['q'] * R_['B'] * R_['mu'] / (R_['k'] * R_['h']) * R_['s'] * (1 - np.log(np.maximum(r, R_['rw']) / R_['rw']) / math.log(6)), 0)
    return R_['pi'] - dp

def pwf_shut(R_=RES):
    m = m_slope(R_)
    return R_['pi'] - m * (math.log10(R_['k'] * R_['tp'] / (R_['phi'] * R_['mu'] * R_['ct'] * R_['rw'] ** 2)) - 3.23 + 0.87 * R_['s'])

def pws(dt, R_=RES, storage=0.15):
    """bottomhole pressure dt hours after shut-in: Horner line plus wellbore storage (afterflow) at early time"""
    dt = np.maximum(np.asarray(dt, float), 1e-4)
    line_ = R_['pi'] - m_slope(R_) * np.log10((R_['tp'] + dt) / dt)
    p0 = pwf_shut(R_)
    w = 1 - np.exp(-dt / storage)                     # afterflow: early points sit below the line
    return p0 + (line_ - p0) * w

def skin_from_test(R_=RES):
    m = m_slope(R_); p1 = R_['pi'] - m * math.log10(R_['tp'] + 1)
    return 1.151 * ((p1 - pwf_shut(R_)) / m - math.log10(R_['k'] / (R_['phi'] * R_['mu'] * R_['ct'] * R_['rw'] ** 2)) + 3.23), p1

# =====================================================================================
#  Small helpers
# =====================================================================================
def sans(c, s, x, y, size, col=(1, 1, 1), align='l', a=1.0, bold=True, kind='label', outline=None, spacing=0.0):
    """clean sans text (labels, plots). spacing = extra letter spacing in px. Registers for QA unless kind=None"""
    c.select_font_face(SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(s).x_advance + spacing * max(0, len(s) - 1)
    x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    def put():
        if not spacing: c.move_to(x0, y); c.text_path(s); return
        px = x0
        for ch in s: c.move_to(px, y); c.text_path(ch); px += c.text_extents(ch).x_advance + spacing
    if outline:
        c.new_path(); put(); c.set_source_rgba(*outline[0], a); c.set_line_width(outline[1]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.new_path(); put(); c.set_source_rgba(*col, a); c.fill()
    if kind: L.reg(c, x0, y - size * .78, w, size * .98, kind)
    return w

def _grain(seed, n, x0, x1, y0, y1):
    r = np.random.default_rng(seed)
    return np.stack([r.uniform(x0, x1, n), r.uniform(y0, y1, n), r.uniform(1.2, 3.6, n), r.uniform(0, 1, n)], 1)

_GR = {}
def grain(c, key, x0, y0, x1, y1, dens=1.0, light=(1, 1, 1), dark=(0, 0, 0), a=0.22):
    """speckled rock texture, cached per key"""
    n = int((x1 - x0) * (y1 - y0) / 900 * dens)
    k_ = (key, int(x0), int(y0), int(x1), int(y1), n)
    if k_ not in _GR: _GR[k_] = _grain(hash(key) % 9999, n, x0, x1, y0, y1)
    for x, y, r_, t in _GR[k_]:
        c.rectangle(x, y, r_, r_ * .8); c.set_source_rgba(*(light if t > .5 else dark), a * (.4 + .6 * t)); c.fill()

# =====================================================================================
#  Earth cut-away
# =====================================================================================
LAYERS = [('#8a6f55', 'clay'), ('#a68b6a', 'sand'), ('#6f6a64', 'shale'), ('#8c8274', 'silt'),
          ('#5d5853', 'shale'), ('#7d7368', 'silt'), ('#57524d', 'shale')]

def surface(c, y, tg, col='#6b8f4e', soil='#7a5a3c', x0=-700, x1=W + 700):
    """the ground line on top of a cut-away"""
    c.rectangle(x0, y - 8, x1 - x0, 46); V.gfill(c, soil, y - 8, y + 38, .2, outline=False)
    c.new_path(); c.move_to(x0, y)
    for x in range(int(x0), int(x1) + 30, 30): c.line_to(x, y - 6 - 5 * math.sin(x * .05))
    c.line_to(x1, y + 6); c.line_to(x0, y + 6); c.close_path(); V.gfill(c, col, y - 14, y + 6, .25, outline=False)
    line(c, x0, y + 38, x1, y + 38, 4, INK, .6)

def strata(c, y0, y1, tg, pay=None, x0=-700, x1=W + 700, seed=1, cap=None, oil=1.0, tilt=0.0):
    """layered rock from y0 to y1. pay=(ya, yb) puts an oil-bearing sandstone there with a shale cap above it.
    tilt bends the layers a little (radians-ish)."""
    r = np.random.default_rng(seed); y = y0; i = 0
    bands = []
    while y < y1:
        hgt = r.uniform(60, 150)
        col, kind = LAYERS[i % len(LAYERS)]
        bands.append((y, min(y1, y + hgt), col, kind)); y += hgt; i += 1
    def edge(yy, ph):
        return [(x, yy + 9 * math.sin(x * .004 + ph) + tilt * (x - 540)) for x in range(int(x0), int(x1) + 60, 60)]
    for n, (ya, yb, col, kind) in enumerate(bands):
        top, bot = edge(ya, n), edge(yb, n + 1)
        c.new_path(); poly(c, top + bot[::-1]); V.gfill(c, col, ya, yb, .18, outline=False)
        c.save(); poly(c, top + bot[::-1]); c.clip()
        grain(c, ('st', seed, n), x0, ya - 20, x1, yb + 20, 1.1 if kind != 'shale' else .6)
        if kind == 'shale':                                           # fine bedding lines
            for q in range(1, 5):
                yy = lerp(ya, yb, q / 5)
                c.new_path(); [c.line_to(x, yy + 5 * math.sin(x * .007 + q + n) + tilt * (x - 540)) for x in range(int(x0), int(x1), 50)]
                c.set_source_rgba(0, 0, 0, .16); c.set_line_width(2); c.stroke()
        c.restore()
        c.new_path(); [c.line_to(*p) for p in top]; c.set_source_rgba(0, 0, 0, .35); c.set_line_width(3); c.stroke()
    if pay:
        ya, yb = pay
        c.new_path(); c.rectangle(x0, ya - 40, x1 - x0, 40); V.gfill(c, '#4a4643', ya - 40, ya, .15, outline=False)   # cap rock
        c.save(); c.rectangle(x0, ya - 40, x1 - x0, 40); c.clip(); grain(c, ('cap', seed), x0, ya - 40, x1, ya, .5); c.restore()
        c.new_path(); c.rectangle(x0, ya, x1 - x0, yb - ya); V.gfill(c, '#b8925e', ya, yb, .2, outline=False)
        c.save(); c.rectangle(x0, ya, x1 - x0, yb - ya); c.clip()
        grain(c, ('pay', seed), x0, ya, x1, yb, 2.2, light=(1, .95, .8), dark=(.25, .15, .05), a=.35)
        if oil > 0:                                                   # oil in the pores: dark stain that breathes a little
            c.rectangle(x0, ya, x1 - x0, yb - ya); c.set_source_rgba(.17, .12, .07, .42 * oil); c.fill()
        c.restore()
        line(c, x0, ya, x1, ya, 4, INK, .7); line(c, x0, yb, x1, yb, 4, INK, .7)

# =====================================================================================
#  Pressure in amber
# =====================================================================================
def logr(d, scale=40.0, R_=RES):
    """pixel distance from the well -> radius in feet. Not to scale on purpose (say so with R.note):
    stretched near the well so the funnel shows, squeezed far away (40 px -> 1.4 ft, 200 px -> 35 ft, 540 px -> 300 ft)"""
    return R_['rw'] + (np.abs(d) / scale) ** 2.2

def funnel(c, xw, ya, yb, t_flow, dt=0.0, x0=-80, x1=W + 80, R_=RES, scale=40.0, a=1.0, skin=True):
    """amber glow inside the pay zone: bright where pressure is high, dark near a flowing well.
    The well is at xw. t_flow = hours of flow, dt = hours since shut-in"""
    xs = np.arange(x0, x1 + 1, 6.0)
    p = p_at(logr(xs - xw, scale, R_), t_flow, dt, R_, skin)
    lo, hi = pwf_shut(R_) - 60, R_['pi']
    v = np.clip((p - lo) / (hi - lo), 0, 1)
    g = cairo.LinearGradient(x0, 0, x1, 0)
    col, colh = rgb(PRES), rgb(PRES_HI)
    for x, q in zip(xs[::3], v[::3]):
        g.add_color_stop_rgba((x - x0) / (x1 - x0), *V.mix(col, colh, q), a * (.08 + .62 * q ** 1.6))
    c.new_path(); c.rectangle(x0, ya, x1 - x0, yb - ya); c.set_source(g); c.fill()
    return p

def pcurve(c, xw, ybase, yscale, t_flow, dt=0.0, x0=40, x1=W - 40, R_=RES, scale=40.0, a=1.0, lw=9, fillit=True, skin=True):
    """pressure profile line: y = ybase - (p - pwf_low) * yscale. Draws a soft amber fill under it"""
    xs = np.arange(x0, x1 + 1, 6.0)
    p = p_at(logr(xs - xw, scale, R_), t_flow, dt, R_, skin)
    lo = pwf_shut(R_) - 60
    ys = ybase - (p - lo) * yscale
    pts = list(zip(xs, ys))
    if fillit:
        c.new_path(); poly(c, pts + [(x1, ybase), (x0, ybase)])
        g = cairo.LinearGradient(0, ybase - (R_['pi'] - lo) * yscale, 0, ybase)
        g.add_color_stop_rgba(0, *rgb(PRES), .45 * a); g.add_color_stop_rgba(1, *rgb(PRES), .05 * a); c.set_source(g); c.fill()
    glow(c, xw, ybase - 40, 160, rgb(PRES), .15 * a)
    c.new_path(); [c.line_to(*q) for q in pts]; c.set_source_rgba(*INK, a); c.set_line_width(lw + 8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.new_path(); [c.line_to(*q) for q in pts]; c.set_source_rgba(*rgb(PRES), a); c.set_line_width(lw); c.stroke()
    return pts

def ring(c, x, y, r, u, col=PRES, lw=6):
    """one expanding pressure ring (u 0..1)"""
    if u <= 0 or u >= 1: return
    c.new_path(); c.save(); c.translate(x, y); c.scale(1, .32); c.arc(0, 0, max(1, r * u), 0, TAU); c.restore()
    c.set_source_rgba(*rgb(col), .8 * (1 - u)); c.set_line_width(lw); c.stroke()

# =====================================================================================
#  The well itself
# =====================================================================================
def wellbore(c, x, y_top, y_bot, tg, pay=None, flow=0.0, gauge=True, perf=True, packer=True, w=70, gauge_led=True,
             fluid=None, oilcol=OILC):
    """vertical well in cut-away. pay=(ya, yb) puts perforations there. flow 0..1 moves oil up the tubing.
    fluid = level (y) of a liquid column in the tubing (for 'the well keeps filling after shut-in')"""
    # cement sheath
    c.new_path(); c.rectangle(x - w, y_top, 2 * w, y_bot - y_top); V.hfill(c, CEMENT, x - w, x + w, .15, outline=False)
    c.save(); c.rectangle(x - w, y_top, 2 * w, y_bot - y_top); c.clip(); grain(c, ('cem', int(x)), x - w, y_top, x + w, y_bot, 2.5, a=.35); c.restore()
    # casing (steel walls) and the space inside
    cw = w * .62
    c.new_path(); c.rectangle(x - cw, y_top, 2 * cw, y_bot - y_top); V.hfill(c, STEEL, x - cw, x + cw, .35, outline=True, lw=4)
    c.new_path(); c.rectangle(x - cw + 9, y_top, 2 * cw - 18, y_bot - y_top); c.set_source_rgb(.16, .17, .19); c.fill()
    # tubing
    tw = w * .26
    c.new_path(); c.rectangle(x - tw, y_top, 2 * tw, y_bot - y_top - 60); V.hfill(c, '#aeb6c0', x - tw, x + tw, .35, lw=3)
    c.new_path(); c.rectangle(x - tw + 6, y_top, 2 * tw - 12, y_bot - y_top - 60); c.set_source_rgb(.10, .10, .11); c.fill()
    if fluid is not None:
        yy = min(max(fluid, y_top), y_bot - 60)
        c.new_path(); c.rectangle(x - tw + 6, yy, 2 * tw - 12, y_bot - 60 - yy); c.set_source_rgba(*rgb('#3a2a1a'), 1); c.fill()
        line(c, x - tw + 6, yy, x + tw - 6, yy, 3, rgb(PRES_HI), .9)
    if flow > 0:
        for q in range(14):
            ph = (tg * .9 + q / 14) % 1; yy = lerp(y_bot - 70, y_top, ph)
            c.new_path(); c.save(); c.translate(x + 3 * math.sin(q * 2.1), yy); c.scale(1, 1.6); c.arc(0, 0, tw * .42, 0, TAU); c.restore()
            c.set_source_rgba(*V.lighten(rgb(oilcol), .25), .95 * flow); c.fill()
    if pay and perf:
        ya, yb = pay
        for q in range(5):
            yy = lerp(ya + 18, yb - 18, q / 4)
            for sd in (-1, 1):
                c.new_path(); c.move_to(x + sd * cw, yy - 7); c.line_to(x + sd * (w + 46), yy - 3); c.line_to(x + sd * (w + 52), yy)
                c.line_to(x + sd * (w + 46), yy + 3); c.line_to(x + sd * cw, yy + 7); c.close_path(); c.set_source_rgb(.09, .08, .07); c.fill()
                if flow > 0:
                    ph = (tg * 1.4 + q * .23) % 1
                    c.new_path(); c.arc(x + sd * lerp(w + 40, cw, ph), yy, 6, 0, TAU); c.set_source_rgba(.75, .55, .25, .9 * flow); c.fill()
    if packer and pay:
        ya = pay[0] - 46
        c.new_path(); rr(c, x - cw + 8, ya, 2 * cw - 16, 30, 6); V.gfill(c, '#5c6770', ya, ya + 30, .25, lw=3)
        c.new_path(); c.rectangle(x - tw, ya - 4, 2 * tw, 38); V.hfill(c, '#aeb6c0', x - tw, x + tw, .35, lw=2)
    if gauge:
        gy = y_bot - 52
        c.new_path(); rr(c, x - tw * .9, gy, tw * 1.8, 44, 10); V.hfill(c, '#e9c46a', x - tw, x + tw, .3, lw=3)
        if gauge_led and (tg * 2) % 1 < .5:
            glow(c, x, gy + 22, 30, rgb('#7cff6b'), .8); c.new_path(); c.arc(x, gy + 22, 5, 0, TAU); c.set_source_rgb(.5, 1, .45); c.fill()
    line(c, x - w, y_bot, x + w, y_bot, 4, INK, .7)

def valve_top(c, x, y, s, tg, shut, turning=0.0):
    """small wellhead on top of a cut-away well. shut 0..1"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for i, (ww, hh, col) in enumerate(((120, 46, '#8d99a6'), (84, 60, '#c1121f'), (96, 54, '#8d99a6'), (70, 50, '#c1121f'))):
        yy = -sum(q[1] for q in ((120, 46, 0), (84, 60, 0), (96, 54, 0), (70, 50, 0))[:i + 1])
        c.new_path(); rr(c, -ww / 2, yy, ww, hh, 8); V.hfill(c, col, -ww / 2, ww / 2, .3, lw=4)
    c.new_path(); rr(c, 40, -150, 220, 34, 10); V.hfill(c, '#adb5bd', 40, 260, .3, lw=4)
    c.save(); c.translate(0, -250); c.rotate(turning * 7)
    c.new_path(); c.arc(0, 0, 52, 0, TAU); c.set_source_rgb(*rgb('#d00000')); c.set_line_width(12); c.stroke()
    for q in range(4): a = q * math.pi / 2; line(c, 0, 0, math.cos(a) * 52, math.sin(a) * 52, 7, rgb('#d00000'))
    c.restore()
    if shut < 1:
        for q in range(8):
            ph = (tg * 1.6 + q / 8) % 1
            c.new_path(); c.arc(270 + ph * 200, -133 + 40 * ph * ph, 11, 0, TAU); c.set_source_rgba(.08, .07, .06, .9 * (1 - shut)); c.fill()
    c.restore()

# =====================================================================================
#  Labels, notes, receipts, insets
# =====================================================================================
def label(c, x, y, tx, ty, s, u=1.0, size=40, col=(1, 1, 1), dot=PRES, align=None):
    """leader-line label: text at (x, y), thin line to the target (tx, ty) with a dot. u 0..1 draws it in"""
    if u <= 0.02: return
    a = clamp(u * 2)
    align = align or ('r' if x > tx + 40 else 'l')
    c.new_path(); c.arc(tx, ty, 9, 0, TAU); c.set_source_rgba(*INK, a); c.fill()
    c.new_path(); c.arc(tx, ty, 6, 0, TAU); c.set_source_rgba(*rgb(dot), a); c.fill()
    ex = lerp(tx, x, ease(u)); ey = lerp(ty, y - size * .32, ease(u))
    line(c, tx, ty, ex, ey, 7, INK, a * .8); line(c, tx, ty, ex, ey, 3, col, a)
    if u > .5:
        tx_ = x + (12 if align == 'l' else -12)
        sans(c, s, tx_, y, size, col, align=align, a=clamp((u - .5) * 3), outline=(INK, 9), spacing=2)

def note(c, lines_, a=1.0, x=60, y=1262, size=26):
    """honesty notes: what is drawn bigger than true, what is not to scale. Bottom-left of the stage"""
    if a <= 0 or not lines_: return
    c.save(); c.identity_matrix()
    c.select_font_face(SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    wmax = max(c.text_extents(s).x_advance for s in lines_)
    n = len(lines_); top = y - (n - 1) * (size + 8) - size
    c.new_path(); rr(c, x - 14, top - 10, wmax + 28, n * (size + 8) + 14, 10); c.set_source_rgba(0, 0, 0, .45 * a); c.fill()
    for i, s in enumerate(reversed(lines_)):
        sans(c, s, x, y - i * (size + 8), size, (.95, .95, .92), a=.95 * a, bold=False, kind='note')
    c.restore()

def _wrap_serif(c, s, size, maxw):
    c.select_font_face(SERIF, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    out, cur = [], ''
    for w_ in s.split():
        t = (cur + ' ' + w_).strip()
        if c.text_extents(t).x_advance <= maxw or not cur: cur = t
        else: out.append(cur); cur = w_
    if cur: out.append(cur)
    return out

def receipt(c, x, y, w, quote, src, u=1.0, before='', after='', size=34, rot=-0.015):
    """paper clip of a source: the quoted words in dark ink, underlined (keep quotes under 15 words), faded words
    before/after (optional, also from the source), and the source name under the paper. x, y = top-left. u 0..1 slides it in"""
    if u <= 0.02: return
    k = ease(u); a = clamp(u * 2.5)
    c.save(); c.translate(x + (1 - k) * -60, y); c.rotate(rot)
    words = ([('f', s) for s in before.split()] + [('q', s) for s in quote.split()] + [('f', s) for s in after.split()])
    c.select_font_face(SERIF, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    rows, cur, cw = [], [], 0; sp = c.text_extents(' ').x_advance
    for kind, s in words:
        ww = c.text_extents(s).x_advance
        if cur and cw + sp + ww > w - 50: rows.append(cur); cur, cw = [], 0
        cur.append((kind, s, ww)); cw += (sp if cw else 0) + ww
    if cur: rows.append(cur)
    hgt = len(rows) * size * 1.35 + 40
    V.shadow(c, w / 2, hgt + 8, w / 2, 14, .35 * a)
    c.new_path(); c.rectangle(0, 0, w, hgt); c.set_source_rgba(*rgb('#f3eee0'), a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for i, row in enumerate(rows):
        px = 25; py = 25 + size + i * size * 1.35 - size * .2
        for kind, s, ww in row:
            col = (.1, .1, .1) if kind == 'q' else (.55, .55, .52)
            c.move_to(px, py); c.text_path(s); c.set_source_rgba(*col, a); c.fill()
            if kind == 'q':
                line(c, px - 2, py + 7, px + ww + sp * .5, py + 7, 3, (.1, .1, .1), a)
            px += ww + sp
    L.reg(c, 0, 0, w, hgt, 'tag')
    c.restore()
    if src:
        c.save(); c.translate(x + (1 - k) * -60, y)
        sans(c, src, 4, hgt + 46, 28, (.95, .95, .9), a=a, bold=True, kind='note', outline=(INK, 6))
        c.restore()
    return hgt

def loupe(c, cx, cy, r, tx, ty, draw, u=1.0, ring_col='#e9ecef'):
    """magnifier: a round window at (cx, cy) showing draw(c) (drawn around 0,0, radius r), with lines to (tx, ty)"""
    if u <= 0.02: return
    k = max(.03, back(u) if u < 1 else 1.0); a = clamp(u * 3)
    small = 16
    for sd in (-1, 1):                                          # two tangent-ish lines to the target
        ang = math.atan2(ty - cy, tx - cx) + sd * math.pi / 2
        line(c, cx + math.cos(ang) * r * k, cy + math.sin(ang) * r * k, tx + math.cos(ang) * small, ty + math.sin(ang) * small, 3, (1, 1, 1), .7 * a)
    c.new_path(); c.arc(tx, ty, small, 0, TAU); c.set_source_rgba(1, 1, 1, .9 * a); c.set_line_width(4); c.stroke()
    c.save(); c.translate(cx, cy); c.scale(k, k)
    V.shadow(c, 0, r + 14, r * .9, 16, .4)
    c.new_path(); c.arc(0, 0, r, 0, TAU); c.save(); c.clip(); draw(c); c.restore()
    g = cairo.RadialGradient(-r * .4, -r * .5, r * .05, 0, 0, r)
    g.add_color_stop_rgba(0, 1, 1, 1, .22); g.add_color_stop_rgba(.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0, .3)
    c.new_path(); c.arc(0, 0, r, 0, TAU); c.set_source(g); c.fill()
    c.new_path(); c.arc(0, 0, r, 0, TAU); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke()
    c.new_path(); c.arc(0, 0, r, 0, TAU); c.set_source_rgb(*rgb(ring_col)); c.set_line_width(10); c.stroke()
    L.reg(c, -r, -r, 2 * r, 2 * r, 'plot')
    c.restore()

_PO = {}
def pores(c, r, tg, damage=0.0, flow=0.0, oil=1.0, seed=4):
    """pore-scale view: sand grains, oil between them, mud and fines plugging the gaps when damage > 0.
    Draw inside loupe(): coordinates around 0,0, radius r"""
    if seed not in _PO:
        g = np.random.default_rng(seed); pts = []
        for _ in range(900):
            x, y = g.uniform(-1.2, 1.2, 2); rad = g.uniform(.11, .2)
            if all((x - a) ** 2 + (y - b) ** 2 > (rad + rb) ** 2 * .82 for a, b, rb in pts): pts.append((x, y, rad))
        fines = g.uniform(-1.2, 1.2, (220, 2))
        _PO[seed] = (pts, fines)
    pts, fines = _PO[seed]
    c.new_path(); c.rectangle(-r, -r, 2 * r, 2 * r)
    c.set_source_rgb(*V.mix(rgb('#d9c7a0'), rgb('#2a1c10'), .78 * oil)); c.fill()
    if flow > 0:                                                # oil moving through the gaps towards the well (left)
        for q in range(40):
            ph = (tg * .35 * flow + q / 40) % 1
            yy = (q * 37 % 100) / 50 - 1
            c.new_path(); c.arc((1 - 2 * ph) * r * 1.1, yy * r, r * .03, 0, TAU); c.set_source_rgba(.95, .7, .3, .55 * flow); c.fill()
    for x, y, rad in pts:
        gx, gy, gr = x * r, y * r, rad * r
        gg = cairo.RadialGradient(gx - gr * .35, gy - gr * .4, gr * .1, gx, gy, gr)
        gg.add_color_stop_rgb(0, .98, .92, .78); gg.add_color_stop_rgb(.7, .82, .7, .5); gg.add_color_stop_rgb(1, .55, .44, .3)
        c.new_path(); c.arc(gx, gy, gr, 0, TAU); c.set_source(gg); c.fill_preserve(); c.set_source_rgba(*INK, .8); c.set_line_width(2.5); c.stroke()
    if damage > 0:
        n = int(len(fines) * damage)
        for (x, y) in fines[:n]:
            c.new_path(); c.arc(x * r, y * r, r * .035, 0, TAU); c.set_source_rgba(.36, .3, .26, .95); c.fill()
        c.new_path(); c.rectangle(-r, -r, 2 * r, 2 * r); c.set_source_rgba(.33, .28, .24, .35 * damage); c.fill()

# =====================================================================================
#  Formulas (Greek letters drawn as shapes, so the code stays ASCII)
# =====================================================================================
def _font(c, size, italic=True):
    c.select_font_face(SERIF, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def _greek(c, name, x, y, size, draw=True):
    """returns width. y = baseline"""
    s = size
    if name == 'D':                                             # capital Delta
        w = s * .66
        if draw:
            c.new_path(); c.move_to(x + w * .05, y); c.line_to(x + w * .5, y - s * .7); c.line_to(x + w * .95, y); c.close_path()
            c.set_line_width(s * .075); c.set_line_join(cairo.LINE_JOIN_MITER); c.stroke()
        return w + s * .06
    if name == 'mu':
        w = s * .52
        if draw:
            c.set_line_width(s * .07); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.move_to(x + s * .1, y - s * .46); c.line_to(x + s * .02, y + s * .22); c.stroke()
            c.new_path(); c.move_to(x + s * .1, y - s * .46); c.curve_to(x + s * .04, y - s * .05, x + s * .1, y + s * .02, x + s * .22, y + s * .02)
            c.curve_to(x + s * .34, y + s * .02, x + s * .4, y - s * .1, x + s * .44, y - s * .46); c.stroke()
            c.new_path(); c.move_to(x + s * .44, y - s * .46); c.curve_to(x + s * .4, y - s * .1, x + s * .42, y, x + s * .52, y - s * .03); c.stroke()
        return w + s * .05
    if name == 'phi':
        w = s * .58
        if draw:
            c.set_line_width(s * .07); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.save(); c.translate(x + w / 2, y - s * .25); c.scale(1, .82); c.arc(0, 0, s * .24, 0, TAU); c.restore(); c.stroke()
            c.new_path(); c.move_to(x + w / 2 + s * .04, y - s * .74); c.line_to(x + w / 2 - s * .04, y + s * .22); c.stroke()
        return w + s * .05
    return 0

def _measure(c, toks, size):
    """-> (width, ascent, descent)"""
    W_, A, D = 0.0, size * .72, size * .22
    for t in toks:
        w, a, d = _tok(c, t, 0, 0, size, None)
        W_ += w; A = max(A, a); D = max(D, d)
    return W_, A, D

def _tok(c, t, x, y, size, col, a_=1.0):
    """measure (col=None) or draw one token at baseline y. returns (w, ascent, descent)"""
    draw = col is not None
    if isinstance(t, str):
        italic = not (t.strip() in ('log', 'ln', '=', '+', '-', 'x', '(', ')', '/') or t.strip().replace('.', '').replace(',', '').isdigit() or t.startswith(' '))
        _font(c, size, italic and t.isalpha())
        w = c.text_extents(t).x_advance
        if draw: c.move_to(x, y); c.text_path(t); c.set_source_rgba(*col, a_); c.fill()
        return w, size * .72, size * .22
    kind = t[0]
    if kind == 'g':
        if draw: c.set_source_rgba(*col, a_)
        return _greek(c, t[1], x, y, size, draw), size * .72, size * .22
    if kind in ('sub', 'sup'):
        s2 = size * .6; w, a, d = _measure(c, t[1], s2); dy = size * .28 if kind == 'sub' else -size * .42
        if draw:
            px = x
            for q in t[1]: px += _tok(c, q, px, y + dy, s2, col, a_)[0]
        return w + size * .04, (size * .72 if kind == 'sub' else size * .42 + a), (size * .28 + d if kind == 'sub' else size * .22)
    if kind == 'frac':
        s2 = size * .86
        wn, an, dn = _measure(c, t[1], s2); wd, ad, dd = _measure(c, t[2], s2); w = max(wn, wd) + size * .3
        bar = y - size * .3
        if draw:
            px = x + (w - wn) / 2
            for q in t[1]: px += _tok(c, q, px, bar - dn - size * .14, s2, col, a_)[0]
            px = x + (w - wd) / 2
            for q in t[2]: px += _tok(c, q, px, bar + ad + size * .12, s2, col, a_)[0]
            line(c, x + size * .06, bar, x + w - size * .06, bar, max(2, size * .06), col, a_)
        return w + size * .12, size * .3 + dn + an + size * .14, -size * .3 + ad + dd + size * .12 + size * .3
    if kind == 'col':
        w, a, d = _measure(c, t[2], size)
        if draw:
            px = x
            for q in t[2]: px += _tok(c, q, px, y, size, rgb(t[1]) if isinstance(t[1], str) else t[1], a_)[0]
        return w, a, d
    if kind == 'box':
        w, a, d = _measure(c, t[1], size); pad = size * .16
        if draw:
            c.new_path(); rr(c, x - pad * .5, y - a - pad, w + pad, a + d + pad * 2, size * .14)
            c.set_source_rgba(*rgb(PRES), .28 * a_); c.fill_preserve(); c.set_source_rgba(*rgb(PRES), a_); c.set_line_width(4); c.stroke()
            px = x
            for q in t[1]: px += _tok(c, q, px, y, size, col, a_)[0]
        return w + pad * .4, a + pad, d + pad
    return 0, 0, 0

def eq(c, toks, x, y, size=72, col=(1, 1, 1), align='c', u=1.0, plate=True, kind='text'):
    """typeset a formula. toks: 'text', ('g','mu'|'phi'|'D'), ('sub',[...]), ('sup',[...]), ('frac',[num],[den]),
    ('col','#hex',[...]), ('box',[...]) amber box around a term. y = baseline. u 0..1 fades and lifts it in"""
    if u <= 0.02: return
    w, a, d = _measure(c, toks, size)
    x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    y_ = y + (1 - ease(u)) * 30; al = clamp(u * 2)
    if plate:
        pad = size * .35
        c.new_path(); rr(c, x0 - pad, y_ - a - pad * .8, w + 2 * pad, a + d + pad * 1.6, 22)
        c.set_source_rgba(.04, .05, .08, .72 * al); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .22 * al); c.set_line_width(3); c.stroke()
        if kind: L.reg(c, x0 - pad, y_ - a - pad * .8, w + 2 * pad, a + d + pad * 1.6, kind)
    elif kind: L.reg(c, x0, y_ - a, w, a + d, kind)
    px = x0
    for t in toks: px += _tok(c, t, px, y_, size, col, al)[0]
    return w

def num(c, s, x, y, size, col=PRES, u=1.0, align='c'):
    """a result number that pops in (amber by default)"""
    if u <= 0.02: return
    k = max(.03, back(u)); c.save(); c.translate(x, y); c.scale(k, k)
    sans(c, s, 0, 0, size, rgb(col) if isinstance(col, str) else col, align=align, outline=(INK, 12), kind='text')
    c.restore()

# =====================================================================================
#  Plots
# =====================================================================================
def _axes(c, x, y, w, h, a=1.0, bg=True):
    if bg:
        V.shadow(c, x + w / 2, y + h + 20, w / 2, 18, .35 * a)
        c.new_path(); rr(c, x - 30, y - 30, w + 60, h + 100, 22); c.set_source_rgba(.06, .07, .1, .88 * a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    line(c, x, y + h, x + w, y + h, 4, (1, 1, 1), .8 * a); line(c, x, y, x, y + h, 4, (1, 1, 1), .8 * a)
    L.reg(c, x - 30, y - 30, w + 60, h + 100, 'plot')

def plot_horner(c, x, y, w, h, tg, pts=1.0, fit=0.0, extrap=0.0, slope=0.0, afterflow=0.0, mark=None, p_lo=1950, p_hi=3600,
                R_=RES, a=1.0):
    """Horner plot: pressure (up) vs log Horner time (tp+dt)/dt from 10^5 at the left to 1 at the right.
    pts 0..1 how many points are in, fit 0..1 draws the line, extrap 0..1 runs it to ratio 1 (p*),
    slope 0..1 the one-cycle triangle, afterflow 0..1 shades the early bent points, mark = list of ('p1hr' | 'pwf' | 'pstar', u)"""
    _axes(c, x, y, w, h, a)
    X = lambda hr: x + w * (1 - math.log10(hr) / 5.0)                 # hr = Horner ratio, 1e5 .. 1
    Y = lambda p: y + h * (1 - (p - p_lo) / (p_hi - p_lo))
    for dec in range(6):
        xx = X(10 ** dec); line(c, xx, y, xx, y + h, 2, (1, 1, 1), .14 * a)
        sans(c, '1' if dec == 0 else '10' + ('' if dec == 1 else ''), xx, y + h + 46, 28, (.85, .85, .85), align='c', a=a, kind=None, bold=False)
        if dec > 1: sans(c, str(dec), xx + 15 + 8 * (dec > 9), y + h + 30, 18, (.85, .85, .85), align='l', a=a, kind=None, bold=False)
        for mm in range(2, 10) if dec < 5 else ():
            xm = X(mm * 10 ** dec); line(c, xm, y + h - 10, xm, y + h, 2, (1, 1, 1), .3 * a)
    for p in range(2000, int(p_hi) + 1, 500):
        yy = Y(p); line(c, x, yy, x + w, yy, 2, (1, 1, 1), .12 * a)
        sans(c, str(p), x - 12, yy + 9, 26, (.85, .85, .85), align='r', a=a, kind=None, bold=False)
    sans(c, '(tp + dt) / dt', x + w / 2, y + h + 92, 30, (1, 1, 1), align='c', a=a, kind=None)
    sans(c, 'psi', x + 8, y - 4, 26, (1, 1, 1), a=a, kind=None)
    dts = np.logspace(-2.3, 2.3, 46)
    hrs = (R_['tp'] + dts) / dts; ps = pws(dts, R_)
    if afterflow > 0:
        xa = X((R_['tp'] + .9) / .9)
        c.new_path(); c.rectangle(xa, y, x + w - xa if False else 0, 0)
        c.new_path(); c.rectangle(x, y, xa - x, h); c.set_source_rgba(.5, .55, .7, .2 * afterflow * a); c.fill()
    n = int(len(dts) * clamp(pts))
    for i in range(n):
        xx, yy = X(hrs[i]), Y(ps[i])
        if xx < x or xx > x + w: continue
        early = dts[i] < .9
        c.new_path(); c.arc(xx, yy, 9, 0, TAU); c.set_source_rgba(*INK, a); c.fill()
        c.new_path(); c.arc(xx, yy, 6, 0, TAU)
        c.set_source_rgba(*(rgb('#9fb3d9') if (early and afterflow > .5) else rgb(PRES)), a); c.fill()
    m = m_slope(R_)
    pline = lambda hr: R_['pi'] - m * math.log10(hr)
    if fit > 0:
        h0, h1 = 10 ** 2.9, 10 ** (2.9 - 2.6 * ease(fit))
        line(c, X(h0), Y(pline(h0)), X(h1), Y(pline(h1)), 10, INK, a); line(c, X(h0), Y(pline(h0)), X(h1), Y(pline(h1)), 5, (1, 1, 1), a)
    if extrap > 0:
        h0 = 10 ** .3; h1 = 10 ** (.3 - .3 * ease(extrap))
        c.save(); c.set_dash([14, 10]); line(c, X(h0), Y(pline(h0)), X(h1), Y(pline(h1)), 5, (1, 1, 1), a); c.restore()
    if slope > 0:
        hA, hB = 1e3, 1e2
        xa, xb, ya, yb = X(hA), X(hB), Y(pline(hA)), Y(pline(hB))
        u = ease(slope)
        line(c, xa, ya, lerp(xa, xb, u), ya, 5, rgb('#80ffdb'), a)
        if u > .5: line(c, xb, ya, xb, lerp(ya, yb, (u - .5) * 2), 5, rgb('#80ffdb'), a)
        if u > .9:
            sans(c, '1 cycle', (xa + xb) / 2, ya + 40, 28, rgb('#80ffdb'), align='c', a=a, kind=None, outline=(INK, 6))
            sans(c, 'm = %d' % round(m), xb + 16, (ya + yb) / 2 + 10, 34, rgb('#80ffdb'), align='l', a=a, kind=None, outline=(INK, 7))
    sk, p1 = skin_from_test(R_)
    for what, u in (mark or []):
        if u <= 0: continue
        if what == 'p1hr':
            hr = R_['tp'] + 1; xx, yy = X(hr), Y(pline(hr))
            c.save(); c.set_dash([8, 8]); line(c, xx, yy, xx, y + h, 3, (1, 1, 1), .8 * a * clamp(u * 2)); c.restore()
            c.new_path(); c.arc(xx, yy, 14, 0, TAU); c.set_source_rgba(*rgb('#80ffdb'), a); c.set_line_width(5); c.stroke()
            sans(c, 'p1hr = %d' % round(p1), xx - 18, yy - 30, 30, rgb('#80ffdb'), align='r', a=a * clamp(u * 2), kind='text', outline=(INK, 7))
        if what == 'pwf':
            yy = Y(pwf_shut(R_)); xx = x + w * .02
            c.save(); c.set_dash([8, 8]); line(c, x, yy, x + w * .5, yy, 3, rgb('#ff8fa3'), a * clamp(u * 2)); c.restore()
            sans(c, 'pwf = %d' % round(pwf_shut(R_)), x + 20, yy - 14, 30, rgb('#ff8fa3'), a=a * clamp(u * 2), kind='text', outline=(INK, 7))
        if what == 'pstar':
            xx, yy = X(1.0), Y(R_['pi'])
            glow(c, xx, yy, 60, rgb(PRES), .5 * u * a)
            c.new_path(); c.arc(xx, yy, 13, 0, TAU); c.set_source_rgba(*rgb(PRES_HI), a); c.fill()
            sans(c, 'p* = %s' % '{:,}'.format(int(R_['pi'])), xx - 20, yy - 30, 32, rgb(PRES_HI), align='r', a=a * clamp(u * 2), kind='text', outline=(INK, 7))
    return X, Y

def plot_deriv(c, x, y, w, h, tg, pts=1.0, deriv=1.0, flat=0.0, R_=RES, a=1.0):
    """log-log plot: pressure change (white) and its Bourdet derivative (amber) vs shut-in time"""
    _axes(c, x, y, w, h, a)
    X = lambda t: x + w * (math.log10(t) + 2.5) / 5.0               # 10^-2.5 .. 10^2.5 h
    Y = lambda v: y + h * (1 - (math.log10(max(v, 1e-3)) - 0.0) / 3.6)   # 1 .. ~4000 psi
    for d in range(-2, 3):
        xx = X(10 ** d); line(c, xx, y, xx, y + h, 2, (1, 1, 1), .14 * a)
        sans(c, ('%g' % 10 ** d), xx, y + h + 46, 26, (.85, .85, .85), align='c', a=a, kind=None, bold=False)
    for d in range(0, 4):
        yy = Y(10 ** d); line(c, x, yy, x + w, yy, 2, (1, 1, 1), .12 * a)
        sans(c, ('%g' % 10 ** d), x - 12, yy + 9, 26, (.85, .85, .85), align='r', a=a, kind=None, bold=False)
    sans(c, 'shut-in time, hours', x + w / 2, y + h + 92, 30, (1, 1, 1), align='c', a=a, kind=None)
    sans(c, 'psi', x + 8, y - 4, 26, (1, 1, 1), a=a, kind=None)
    dts = np.logspace(-2.4, 2.4, 60)
    dp = pws(dts, R_) - pwf_shut(R_)
    te = R_['tp'] * dts / (R_['tp'] + dts)                          # Agarwal equivalent time for the derivative
    lt = np.log(te); der = np.gradient(dp, lt)
    der = np.convolve(np.pad(der, 2, mode='edge'), np.ones(5) / 5, 'valid')
    n = int(len(dts) * clamp(pts)); nd = int(len(dts) * clamp(deriv))
    for i in range(n):
        xx, yy = X(dts[i]), Y(dp[i])
        c.new_path(); c.arc(xx, yy, 7, 0, TAU); c.set_source_rgba(1, 1, 1, .9 * a); c.fill()
    for i in range(min(nd, len(dts))):
        if der[i] <= 1: continue
        xx, yy = X(dts[i]), Y(der[i])
        c.new_path(); c.arc(xx, yy, 7, 0, TAU); c.set_source_rgba(*rgb(PRES), a); c.fill()
    if flat > 0:
        lv = m_slope(R_) / 2.303
        x0 = X(2.0); x1 = lerp(x0, X(200), ease(flat))
        c.save(); c.set_dash([12, 9]); line(c, x0, Y(lv), x1, Y(lv), 5, rgb('#80ffdb'), a); c.restore()
    return X, Y

def gauge_chart(c, x, y, w, h, u, shut_at=0.45, R_=RES, a=1.0, title='BOTTOMHOLE PRESSURE', pen=True):
    """pressure vs time as a recorder trace: falling while the well flows, climbing after shut-in. u 0..1 = how much is written"""
    _axes(c, x, y, w, h, a)
    sans(c, title, x + 10, y - 2 + 30, 30, (1, 1, 1), a=a, kind=None, spacing=2)
    xs = np.linspace(0, 1, 160)
    def P(f):
        if f < shut_at:
            t = 10 ** lerp(-3.5, math.log10(R_['tp']), f / shut_at)
            return float(p_at(R_['rw'], t, 0, R_))
        dt = ((f - shut_at) / (1 - shut_at)) ** 2.2 * 60 + 1e-3
        return float(pws(dt, R_))
    lo, hi = pwf_shut(R_) - 150, R_['pi'] + 80
    pts = [(x + w * f, y + h * (1 - (P(f) - lo) / (hi - lo))) for f in xs if f <= u]
    xsh = x + w * shut_at
    c.save(); c.set_dash([10, 10]); line(c, xsh, y + 40, xsh, y + h, 3, (1, 1, 1), .5 * a); c.restore()
    sans(c, 'FLOWING', x + w * shut_at / 2, y + h + 46, 28, (.85, .85, .85), align='c', a=a, kind=None)
    sans(c, 'SHUT IN', x + w * (1 + shut_at) / 2, y + h + 46, 28, rgb(PRES_HI), align='c', a=a, kind=None)
    if len(pts) > 1:
        c.new_path(); [c.line_to(*p) for p in pts]; c.set_source_rgba(*INK, a); c.set_line_width(13); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        c.new_path(); [c.line_to(*p) for p in pts]; c.set_source_rgba(*rgb(PRES), a); c.set_line_width(6); c.stroke()
        if pen and u < 1:
            px, py = pts[-1]; glow(c, px, py, 40, rgb(PRES_HI), .7 * a); c.new_path(); c.arc(px, py, 9, 0, TAU); c.set_source_rgba(1, 1, 1, a); c.fill()
    return pts

def rate_chart(c, x, y, w, h, u, shut_at=0.62, a=1.0):
    """flow rate: a flat step for tp hours, then zero"""
    _axes(c, x, y, w, h, a)
    sans(c, 'FLOW RATE', x + 10, y + 28, 30, (1, 1, 1), a=a, kind=None, spacing=2)
    top = y + h * .3; xs = x + w * shut_at
    xe = x + w * clamp(u)
    pts = [(x, y + h), (x, top), (min(xe, xs), top)]
    if xe > xs: pts += [(xs, y + h), (xe, y + h)]
    c.new_path(); [c.line_to(*p) for p in pts]; c.set_source_rgba(*INK, a); c.set_line_width(13); c.stroke()
    c.new_path(); [c.line_to(*p) for p in pts]; c.set_source_rgba(*rgb('#4cc9f0'), a); c.set_line_width(6); c.stroke()
    if u > shut_at * .5:
        line(c, x + 6, y + h + 34, xs - 6, y + h + 34, 3, (1, 1, 1), .7 * a)
        sans(c, 'tp = 480 h', (x + xs) / 2, y + h + 70, 30, (1, 1, 1), align='c', a=a, kind=None)
    if u > shut_at + .05:
        line(c, xs + 6, y + h + 34, x + w - 6, y + h + 34, 3, rgb(PRES_HI), .7 * a)
        sans(c, 'dt', (xs + x + w) / 2, y + h + 70, 30, rgb(PRES_HI), align='c', a=a, kind=None)
    sans(c, '500 b/d', x + 20, top - 18, 30, rgb('#4cc9f0'), a=a, kind=None)

# =====================================================================================
#  3D reservoir block
# =====================================================================================
def block3d(c, cx, cy, w, h, d, tg, wells=(), pay=(.55, .72), yaw=.5, flow=0.0, glow_pay=0.0):
    """oblique 3D block of rock: front face with layers, side face, top with small wells.
    pay = fraction band of the height that holds oil. wells = list of x fractions along the top"""
    dx, dy = d * math.cos(yaw), -d * math.sin(yaw)
    x0, y0 = cx - w / 2 - dx / 2, cy - h / 2 - dy / 2
    def front_band(f0, f1, col):
        c.new_path(); c.rectangle(x0, y0 + h * f0, w, h * (f1 - f0)); V.gfill(c, col, y0 + h * f0, y0 + h * f1, .15, outline=False)
    def side_band(f0, f1, col):
        c.new_path(); poly(c, [(x0 + w, y0 + h * f0), (x0 + w + dx, y0 + h * f0 + dy), (x0 + w + dx, y0 + h * f1 + dy), (x0 + w, y0 + h * f1)])
        fill(c, V.darken(rgb(col), .28))
    r = np.random.default_rng(3); f = 0.0; bands = []
    while f < 1:
        g = r.uniform(.06, .13); bands.append((f, min(1, f + g))); f += g
    for i, (f0, f1) in enumerate(bands):
        col = LAYERS[i % len(LAYERS)][0]
        if f0 >= pay[0] - .01 and f1 <= pay[1] + .05 and f0 < pay[1]: col = '#9c7a4c'
        front_band(f0, f1, col); side_band(f0, f1, col)
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); grain(c, ('blk', int(w)), x0, y0, x0 + w, y0 + h, .9); c.restore()
    ya, yb = y0 + h * pay[0], y0 + h * pay[1]
    c.new_path(); c.rectangle(x0, ya, w, yb - ya); c.set_source_rgba(.18, .12, .07, .45); c.fill()
    if glow_pay > 0:
        c.new_path(); c.rectangle(x0, ya, w, yb - ya); c.set_source_rgba(*rgb(PRES), .35 * glow_pay); c.fill()
    c.new_path(); poly(c, [(x0, y0), (x0 + w, y0), (x0 + w + dx, y0 + dy), (x0 + dx, y0 + dy)]); V.gfill(c, '#6f8f52', y0 + dy, y0, .2, outline=False)
    for q in (poly(c, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]),): pass
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.new_path(); poly(c, [(x0 + w, y0), (x0 + w + dx, y0 + dy), (x0 + w + dx, y0 + h + dy), (x0 + w, y0 + h)]); c.set_line_width(5); c.stroke()
    c.new_path(); poly(c, [(x0, y0), (x0 + w, y0), (x0 + w + dx, y0 + dy), (x0 + dx, y0 + dy)]); c.stroke()
    for wf in wells:                                                  # wells cut into the front face so you see them go down
        wx = x0 + w * wf; wy = y0 + dy * .45; wxx = wx + dx * .45
        line(c, wxx, wy, wxx, yb - 6, 12, INK); line(c, wxx, wy, wxx, yb - 6, 6, rgb(STEEL))
        c.new_path(); rr(c, wxx - 14, wy - 38, 28, 38, 5); V.hfill(c, '#c1121f', wxx - 14, wxx + 14, .3, lw=3)
        if flow > 0:
            for q in range(6):
                ph = (tg * .8 + q / 6 + wf) % 1
                c.new_path(); c.arc(wxx, lerp(yb - 10, wy, ph), 5, 0, TAU); c.set_source_rgba(.95, .7, .3, .9 * flow); c.fill()
    return (x0, y0, w, h, dx, dy, ya, yb)

# =====================================================================================
#  Caption keyword box (opt-in per beat: kw={'key': 'skin'})
# =====================================================================================
_draw_caption_old = L.draw_caption

def draw_caption_key(c, b, tg):
    _draw_caption_old(c, b, tg)
    key = (b.kw or {}).get('key') if b else None
    if not key or not L.CAPTIONS[0] or b.card or not b.cap or tg > b.vend + 0.08 or tg < b.start: return
    c.identity_matrix()
    chunks = L.caption_chunks(c, b.cap)
    span = max(0.2, b.vend - b.start); total = sum(len(s) for s in chunks); acc, cur = 0, chunks[-1]
    for s in chunks:
        if tg - b.start < span * (acc + len(s)) / total: cur = s; break
        acc += len(s)
    size = 66
    lines_ = L._wrap(c, cur.split(), size, 930)
    hgt = len(lines_) * 80 + 40
    y0 = L.CAP_TOP + (L.CAP_BOT - L.CAP_TOP - hgt) / 2
    for i, s in enumerate(lines_):
        words = s.split()
        clean = [w_.strip('.,?!:;').lower() for w_ in words]
        if key.lower() not in clean: continue
        j = clean.index(key.lower())
        full = E.text_width(c, s, size, L.CAP_FONT); x0 = 540 - full / 2
        pre = E.text_width(c, ' '.join(words[:j]) + (' ' if j else ''), size, L.CAP_FONT) if j else 0
        ww = E.text_width(c, words[j].strip('.,?!:;'), size, L.CAP_FONT)
        bx, by, bw, bh = x0 + pre - 10, y0 + 82 + i * 80 - 58, ww + 20, 74
        pulse = .5 + .5 * clamp((tg - b.start) / .3)
        c.new_path(); rr(c, bx, by, bw, bh, 10); c.set_source_rgba(.18, .45, 1, .25 * pulse); c.fill_preserve()
        c.set_source_rgba(.35, .6, 1, pulse); c.set_line_width(4); c.stroke()
        for hx, hy in ((bx, by), (bx + bw, by + bh)):
            c.new_path(); c.arc(hx, hy, 8, 0, TAU); c.set_source_rgba(.35, .6, 1, pulse); c.fill()
            c.new_path(); c.arc(hx, hy, 4, 0, TAU); c.set_source_rgba(1, 1, 1, pulse); c.fill()
        E.text(c, words[j].strip('.,?!:;'), x0 + pre + ww / 2, y0 + 82 + i * 80, size, (1, 1, 1), font=L.CAP_FONT)
        break

L.draw_caption = draw_caption_key
