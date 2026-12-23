"""
thumbs.py - The Code Artist thumbnails, drawn with the same engine as the videos (same teacher, same robot).
Long lessons: 1280x720 PNG (drawn at 1920x1080).   Shorts covers: 1080x1920 PNG.
Usage:  python thumbs.py            -> writes every thumbnail into ./out/
        python thumbs.py p1 s3      -> only those
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import cairo
import engine as E
from engine import *
from toolkit import robot

OUT = os.path.join(HERE, 'out')
GREENB = rgb('#2f4a3a'); CHALK = (0.95, 0.95, 0.9); YEL = rgb('#ffd84a'); RED = rgb('#ff5a4a'); CYAN = rgb('#7df9ff')
E.TNOW = 0.35   # freezes the idle bob / blink at a nice pose


# ------------------------------------------------------------------ helpers
def teacher(c, x, y, s, **kw):
    person(c, x, y, s, skin='#6b4430', shirt='#2e7d5b', pants='#2b2b33', hair='#1b120d', style='bun', glasses=True, **kw)


def big(c, s, x, y, size, col=(1, 1, 1), align='l', rot=0.0, maxw=None, stroke=None, font='Caveat'):
    """thumbnail text: thick dark outline + drop shadow, shrinks to maxw."""
    c.save()
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(s)
    if maxw and e.x_advance > maxw: size *= maxw / e.x_advance; c.set_font_size(size); e = c.text_extents(s)
    dx = {'l': 0, 'c': -e.x_advance / 2, 'r': -e.x_advance}[align]
    c.translate(x, y); c.rotate(rot)
    sw = stroke if stroke else size * 0.16
    c.move_to(dx + size * 0.05, size * 0.06); c.text_path(s); c.set_source_rgba(0, 0, 0, 0.55); c.set_line_width(sw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.move_to(dx, 0); c.text_path(s); c.set_source_rgb(*INK); c.set_line_width(sw); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    c.restore()
    return size


def chip(c, s, x, y, size=70, col=YEL, rot=-0.06):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.select_font_face('Caveat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s).x_advance
    rr(c, -w / 2 - 30, -size * 0.85, w + 60, size * 1.15, 18); fs(c, col, 7)
    c.move_to(-w / 2, 0); c.set_source_rgb(*INK); c.show_text(s); c.new_path(); c.restore()


def board_bg(c, w, h, col=GREENB):
    c.rectangle(0, 0, w, h); fill(c, col)
    glow(c, w * 0.5, h * 0.4, max(w, h) * 0.7, (1, 1, 1), 0.07)
    for i in range(14):   # faint chalk smudges
        c.arc((i * 397) % w, (i * 251) % h, 60 + (i * 37) % 90, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.025)


def rays(c, x, y, col, n=18, a=0.12, r=2600):
    for i in range(n):
        a0 = i * 2 * math.pi / n
        c.move_to(x, y); c.arc(x, y, r, a0, a0 + math.pi / n); c.close_path(); fill(c, col, a)


def vig(c, w, h, a=0.55):
    g = cairo.RadialGradient(w / 2, h / 2, min(w, h) * 0.35, w / 2, h / 2, max(w, h) * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); c.set_source(g); c.paint()


def chalk_line(c, pts, lw=9, col=CHALK, a=0.95):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()


def dot(c, x, y, r, col):
    c.arc(x, y, r, 0, 2 * math.pi); fs(c, col, 4)


def arrow(c, x0, y0, x1, y1, col=YEL, lw=14):
    chalk_line(c, [(x0, y0), (x1, y1)], lw, col)
    a = math.atan2(y1 - y0, x1 - x0)
    poly(c, [(x1 + math.cos(a) * 30, y1 + math.sin(a) * 30), (x1 + math.cos(a + 2.4) * 40, y1 + math.sin(a + 2.4) * 40),
             (x1 + math.cos(a - 2.4) * 40, y1 + math.sin(a - 2.4) * 40)]); fill(c, col)


def mango(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.4)
    c.save(); c.scale(1.0, 0.78); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(-70, 0, 70, 0); g.add_color_stop_rgb(0, *rgb('#f4b03a')); g.add_color_stop_rgb(1, *rgb('#e8582e'))
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    line(c, 50, -40, 72, -70, 7); poly(c, [(70, -66), (120, -90), (95, -50)]); fs(c, rgb('#4a9a3a'), 4)
    c.restore()


def tree(c, x, y, s=1.0, col='#3f9a4a'):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -16, -90, 32, 90, 6); fs(c, rgb('#7a5230'), 4)
    for dx, dy, r in ((0, -170, 80), (-55, -120, 60), (55, -120, 60)): c.arc(dx, dy, r, 0, 2 * math.pi); fs(c, rgb(col), 5)
    c.restore()


def check(c, x, y, s=1.0, col=rgb('#4ade80')):
    chalk_line(c, [(x - 30 * s, y), (x - 8 * s, y + 24 * s), (x + 34 * s, y - 28 * s)], 14 * s, col)


def cross(c, x, y, s=1.0, col=RED):
    chalk_line(c, [(x - 40 * s, y - 40 * s), (x + 40 * s, y + 40 * s)], 16 * s, col); chalk_line(c, [(x + 40 * s, y - 40 * s), (x - 40 * s, y + 40 * s)], 16 * s, col)


def paper(c, x, y, w, h, rot=0.0, col='#f6f1e4'):
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -w / 2, -h / 2, w, h, 10); fs(c, rgb(col), 6)
    for j in range(5): line(c, -w / 2 + 30, -h / 2 + 60 + j * 40, w / 2 - 30, -h / 2 + 60 + j * 40, 3, rgb('#b8c4d4'))
    c.restore()


def bubble(c, x, y, w, h, tx, ty, s, size=56):
    rr(c, x - w / 2, y - h / 2, w, h, h / 2); fs(c, (1, 1, 1), 7)
    for j, r in enumerate((22, 14)):
        c.arc(lerp(x, tx, 0.45 + 0.3 * j), lerp(y + h / 2, ty, 0.45 + 0.3 * j) + 20, r, 0, 2 * math.pi); fs(c, (1, 1, 1), 5)
    text(c, s, x, y + size * 0.3, size, INK, maxw=w - 60)


def network(c, x0, y0, x1, y1, lit=0.6):
    cols = [3, 4, 4, 2]; pts = []
    for i, n in enumerate(cols):
        x = lerp(x0, x1, i / (len(cols) - 1))
        pts.append([(x, lerp(y0, y1, (j + 1) / (n + 1))) for j in range(n)])
    for i in range(len(pts) - 1):
        for a_ in pts[i]:
            for b_ in pts[i + 1]:
                on = ((a_[1] * 7 + b_[1] * 3) % 100) / 100 < lit
                chalk_line(c, [a_, b_], 6 if on else 3, YEL if on else CHALK, 0.95 if on else 0.4)
    for col in pts:
        for p in col: glow(c, p[0], p[1], 50, YEL, 0.25); dot(c, p[0], p[1], 26, rgb('#fff3b0'))


def save(surf, name, size):
    os.makedirs(OUT, exist_ok=True)
    src = surf; w, h = size
    if (surf.get_width(), surf.get_height()) != size:
        dst = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(dst)
        c.scale(w / surf.get_width(), h / surf.get_height()); c.set_source_surface(surf, 0, 0)
        c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); src = dst
    p = os.path.join(OUT, name); src.write_to_png(p); print('wrote', p)


def canvas(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); return s, cairo.Context(s)


# ================================================================== LONG LESSONS (16:9)
def p1():
    s, c = canvas(1920, 1080); board_bg(c, 1920, 1080)
    rays(c, 1450, 700, YEL, a=0.05)
    # chalk plot bottom-left: dots + fitted line + ball rolling down a loss hill
    rr(c, 70, 560, 760, 460, 20); fill(c, (0, 0, 0), 0.18)
    pts = [(140, 950), (220, 900), (300, 880), (380, 820), (460, 800), (540, 730), (620, 700), (700, 640), (760, 620)]
    for i, (x, y) in enumerate(pts): dot(c, x, y + ((i * 37) % 50) - 25, 15, rgb('#9ad1d4'))
    chalk_line(c, [(110, 980), (800, 600)], 12, YEL)
    teacher(c, 1180, 1330, 2.25, armR=2.2, mood='happy')
    mango(c, 1430, 520, 1.25)
    robot(c, 1660, 1300, 2.0, mood='shocked', armL=1.2, armR=1.0)
    big(c, 'HOW AI', 80, 230, 230)
    big(c, 'LEARNS', 80, 455, 230, YEL)
    chip(c, 'PART 1', 1700, 110, 64)
    vig(c, 1920, 1080, 0.5)
    save(s, 'code_artist_part1_thumb.png', (1280, 720))


def p2():
    s, c = canvas(1920, 1080); board_bg(c, 1920, 1080)
    rays(c, 1450, 760, YEL, a=0.05)
    # left: ONE sad tree, crossed out
    tree(c, 300, 940, 1.6, '#5e8f52'); cross(c, 300, 600, 1.6)
    # right: a bright forest, every tree with a check
    for i in range(9):
        x = 1060 + (i % 5) * 190 + (i // 5) * 95; y = 820 + (i // 5) * 150
        tree(c, x, y, 0.95 - (i // 5) * 0.05 * -1, ('#3f9a4a', '#4fb35a', '#2f8a40')[i % 3])
    for i in range(5): check(c, 1060 + i * 190, 520, 1.3)
    robot(c, 650, 1260, 1.75, mood='shocked', armL=1.0, armR=1.7)
    big(c, '1 TREE', 70, 230, 210)
    big(c, 'vs', 690, 230, 140, CHALK)
    big(c, 'A FOREST', 900, 230, 210, YEL)
    chip(c, 'PART 2', 1720, 380, 60)
    vig(c, 1920, 1080, 0.5)
    save(s, 'code_artist_part2_thumb.png', (1280, 720))


def p3():
    s, c = canvas(1920, 1080); board_bg(c, 1920, 1080)
    network(c, 1060, 380, 1820, 1000, lit=0.55)
    glow(c, 640, 760, 420, rgb('#7df9ff'), 0.25)
    teacher(c, 230, 1330, 2.1, armL=-0.6, armR=0.6, mood='neutral')
    robot(c, 700, 1300, 2.0, mood='happy', armL=1.3, armR=0.4)
    bubble(c, 560, 220, 600, 150, 700, 560, 'Am I conscious yet?', 64)
    big(c, 'INSIDE A', 1080, 170, 140, CHALK)
    big(c, 'NEURAL NETWORK', 1080, 320, 150, YEL, maxw=800)
    chip(c, 'PART 3', 1730, 1010, 56, rot=0.04)
    vig(c, 1920, 1080, 0.45)
    save(s, 'code_artist_part3_thumb.png', (1280, 720))


# ================================================================== SHORTS COVERS (9:16)
def short_frame(title_rows, bg=GREENB):
    s, c = canvas(1080, 1920); board_bg(c, 1080, 1920, bg)
    y = 250
    prev = None
    for txt, col, size in title_rows:
        if prev: y += prev * 0.32 + size * 0.72
        big(c, txt, 540, y, size, col, align='c', maxw=980); prev = size
    return s, c


def s1():
    s, c = short_frame([('ONE NUMBER', (1, 1, 1), 190), ('BROKE MY AI', YEL, 190)])
    xs = [100 + i * 22 for i in range(41)]
    chalk_line(c, [(x, 1190 - 0.0022 * (x - 540) ** 2) for x in xs], 12)   # a valley
    path = [(540, 1150), (900, 1030), (220, 930), (920, 800), (360, 690)]
    for a_, b_ in zip(path, path[1:]): arrow(c, *a_, *b_, col=RED, lw=10)
    dot(c, 360, 690, 34, rgb('#ffcf5a'))
    # dial turned to MAX
    c.arc(820, 1310, 110, 0, 2 * math.pi); fs(c, (1, 1, 1), 7)
    c.arc(820, 1310, 110, math.pi, 2 * math.pi); c.set_source_rgb(*RED); c.set_line_width(18); c.stroke()
    line(c, 820, 1310, 905, 1240, 12); text(c, 'MAX', 820, 1390, 54, INK)
    robot(c, 430, 1980, 1.9, mood='shocked', armL=1.6, armR=1.6)
    vig(c, 1080, 1920, 0.45)
    save(s, 'short1_learning_rate_cover.png', (1080, 1920))


def s2():
    s, c = short_frame([('THIS AI', (1, 1, 1), 200), ('LEARNS NOTHING', YEL, 170)])
    import random; R = random.Random(4)
    for i in range(22):
        x, y = R.uniform(120, 960), R.uniform(640, 1180)
        if (x - 560) ** 2 + (y - 900) ** 2 < 120 ** 2: continue
        dot(c, x, y, 20, RED if x < 540 else rgb('#4aa3ff'))
    c.arc(560, 900, 190, 0, 2 * math.pi); c.set_source_rgb(*YEL); c.set_line_width(10); c.set_dash([24, 16]); c.stroke(); c.set_dash([])
    for (x, y) in ((470, 830), (650, 980), (620, 800)): dot(c, x, y, 20, rgb('#4aa3ff')); chalk_line(c, [(560, 900), (x, y)], 5, YEL)
    dot(c, 560, 900, 30, (0.85, 0.85, 0.85)); text(c, '?', 560, 920, 52, INK)
    # beach chair + relaxed robot with shades
    poly(c, [(260, 1700), (760, 1500), (800, 1560), (330, 1760)]); fs(c, rgb('#ff8a4a'), 6)
    robot(c, 560, 1780, 1.6, mood='happy', shades=True, armL=2.6, armR=-2.6)
    paper(c, 880, 1420, 230, 290, 0.12); text(c, 'TRAINING:', 885, 1350, 44, INK); text(c, '0 min', 880, 1440, 64, RED)
    vig(c, 1080, 1920, 0.45)
    save(s, 'short2_knn_cover.png', (1080, 1920))


def s3():
    s, c = short_frame([('100%...', (1, 1, 1), 210), ('THEN 81%?', YEL, 210)])
    paper(c, 300, 900, 380, 460, -0.08); big(c, '100%', 300, 950, 150, rgb('#4ade80'), align='c', rot=-0.08)
    star(c, 410, 740, 60, 26); fs(c, YEL, 5)
    paper(c, 780, 920, 380, 460, 0.07); big(c, '81%', 780, 970, 160, RED, align='c', rot=0.07)
    text(c, 'TRAINING', 300, 1180, 50, CHALK); text(c, 'NEW DATA', 780, 1200, 50, CHALK)
    robot(c, 540, 1990, 1.9, mood='shocked', armL=1.7, armR=1.7)
    vig(c, 1080, 1920, 0.45)
    save(s, 'short3_overfitting_cover.png', (1080, 1920))


def s4():
    s, c = short_frame([('WORSE THAN A', (1, 1, 1), 170), ('COIN FLIP', YEL, 220)])
    c.arc(300, 900, 170, 0, 2 * math.pi); fs(c, rgb('#f2c14e'), 8); c.arc(300, 900, 130, 0, 2 * math.pi); c.set_source_rgb(*rgb('#b8860b')); c.set_line_width(6); c.stroke()
    text(c, '50%', 300, 940, 100, INK)
    rr(c, 560, 700, 440, 400, 20); fill(c, (0, 0, 0), 0.2)
    line(c, 600, 1040, 960, 1040, 4, CHALK); line(c, 780, 740, 780, 1060, 4, CHALK)
    chalk_line(c, [(600, 1040), (780, 1040), (960, 760)], 16, YEL); glow(c, 780, 1040, 80, YEL, 0.5)
    text(c, 'THE BEND', 780, 1150, 64, YEL)
    robot(c, 540, 1990, 1.9, mood='worried', armL=0.3, armR=1.0)
    chip(c, 'ACCURACY: 33%', 300, 1180, 50, col=RED, rot=-0.05)
    chip(c, '99%', 860, 720, 60, col=rgb('#4ade80'), rot=0.05)
    vig(c, 1080, 1920, 0.45)
    save(s, 'short4_relu_cover.png', (1080, 1920))


def s5():
    s, c = short_frame([('50 RULES.', (1, 1, 1), 210), ('ALL FAILED.', RED, 200)])
    c.save(); c.translate(380, 640); c.rotate(-0.05)
    rr(c, -230, 0, 460, 760, 10); fs(c, rgb('#f6f1e4'), 6)
    for j in range(13):
        line(c, -190, 50 + j * 54, 120 + (j * 53) % 60, 50 + j * 54, 5, rgb('#5a6a7a'))
        line(c, -200, 50 + j * 54, 160, 50 + j * 54, 7, RED)
    c.restore()
    mango(c, 820, 860, 1.6); text(c, 'RIPE?', 820, 1060, 70, YEL)
    robot(c, 540, 1990, 1.9, mood='worried', armL=1.5, armR=-0.3)
    vig(c, 1080, 1920, 0.45)
    save(s, 'short5_rules_cover.png', (1080, 1920))


def s6():
    s, c = short_frame([('YOUR SELFIE =', (1, 1, 1), 160), ('6,000,000', YEL, 230), ('NUMBERS', (1, 1, 1), 150)])
    rr(c, 300, 740, 300, 470, 40); fs(c, rgb('#1d1b2a'), 8); c.rectangle(325, 785, 250, 380); fill(c, rgb('#8fd0f0'))
    c.arc(450, 960, 70, 0, 2 * math.pi); fs(c, rgb('#c88a5a'), 5); c.arc(450, 1165, 110, math.pi, 2 * math.pi); fs(c, rgb('#e86a5a'), 5)
    for i in range(5):
        for j in range(8):
            x = 640 + i * 80; y = 750 + j * 56
            c.rectangle(x, y, 70, 48); fill(c, (0.2 + 0.15 * ((i + j) % 4), 0.4, 0.6), 0.9)
            text(c, str((37 * (i + 3 * j)) % 256), x + 35, y + 34, 28, (1, 1, 1), font='DejaVu Sans Mono', bold=True)
    robot(c, 540, 1990, 1.9, mood='shocked', armL=1.6, armR=1.6)
    vig(c, 1080, 1920, 0.45)
    save(s, 'short6_numbers_cover.png', (1080, 1920))


def s7():
    s, c = short_frame([('THE FORMULA', (1, 1, 1), 190), ('INSIDE EVERY AI', YEL, 160)])
    rays(c, 540, 880, YEL, a=0.08)
    glow(c, 540, 880, 380, YEL, 0.35)
    big(c, 'y = wx + b', 540, 930, 200, (1, 1, 1), align='c', maxw=960)
    rr(c, 330, 1030, 420, 150, 16); fs(c, rgb('#9a6a2e'), 7); rr(c, 500, 1055, 80, 60, 10); fs(c, YEL, 5)
    robot(c, 540, 1990, 1.9, mood='happy', armL=2.4, armR=-2.4)
    vig(c, 1080, 1920, 0.45)
    save(s, 'short7_formula_cover.png', (1080, 1920))


def s8():
    s, c = short_frame([('SAME MISTAKES.', (1, 1, 1), 160), ('2x WORSE?', RED, 230)])
    for k, (x, sq) in enumerate(((300, False), (780, True))):
        line(c, x - 180, 1180, x + 180, 1180, 5, CHALK)
        for j, e in enumerate((1, 2, 3)):
            bx = x - 120 + j * 110
            if sq:
                h = 60 * e * e * 0.8; c.rectangle(bx - 40, 1180 - h, 80 if j < 2 else 100, h); fs(c, RED, 5)
            else:
                h = 60 * e; c.rectangle(bx - 30, 1180 - h, 60, h); fs(c, rgb('#ffb08a'), 5)
        text(c, 'ERRORS' if not sq else 'SQUARED', x, 1260, 60, CHALK)
    big(c, 'x 2', 1000, 760, 110, YEL, align='r')
    robot(c, 540, 1990, 1.9, mood='worried', armL=1.0, armR=1.0)
    vig(c, 1080, 1920, 0.45)
    save(s, 'short8_loss_cover.png', (1080, 1920))


def s9():
    s, c = short_frame([('HOW AI LEARNS', (1, 1, 1), 170), ('IN THE DARK', YEL, 200)], bg=rgb('#141a2e'))
    for i in range(40): c.arc((i * 271) % 1080, 620 + (i * 97) % 200, 3, 0, 2 * math.pi); fill(c, (1, 1, 1), 0.6)
    Y = lambda x: 1120 - 0.0009 * (x - 780) ** 2      # a valley: lowest point (biggest y) at x = 780
    poly(c, [(x, Y(x)) for x in range(-20, 1110, 20)] + [(1100, 1920), (-20, 1920)]); fs(c, rgb('#26314e'), 6)
    for j in range(6):
        x = 120 + j * 110; y = Y(x)
        glow(c, x, y - 14, 40, CYAN, 0.6); dot(c, x, y - 14, 10, CYAN)
        if j < 5: arrow(c, x + 18, y - 30, x + 80, Y(x + 110) - 34, col=CYAN, lw=5)
    glow(c, 790, 1110, 150, YEL, 0.55); dot(c, 790, 1110, 18, YEL)
    text(c, 'LOWEST ERROR', 820, 1050 - 60, 52, YEL)
    poly(c, [(470, 1420), (760, 1110), (560, 1060)]); fill(c, rgb('#fff3b0'), 0.18)
    robot(c, 300, 1990, 1.75, mood='happy', armL=0.2, armR=1.9)
    vig(c, 1080, 1920, 0.5)
    save(s, 'short9_gradient_descent_cover.png', (1080, 1920))


ALL = dict(p1=p1, p2=p2, p3=p3, s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7, s8=s8, s9=s9)

if __name__ == '__main__':
    for k in (sys.argv[1:] or ALL):
        ALL[k]()
