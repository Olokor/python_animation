"""
thumb.py - MindScope thumbnail for "The $9.6 Billion Trader With $10,000 in the Bank".
Click-bait rules used (honest version - the video pays every one of them off):
  1. ONE huge emotional face (a shocked banker, generic - no real person)   2. ONE striking prop (the 'FAKE?' invoice)
  3. a number contrast the brain can't ignore ($9.6 BILLION crossed out -> $10,000)   4. saturated burst background, thick outlines
  5. max 4 words of text, readable at phone size   6. a question mark = curiosity gap, not an accusation
Usage: python thumb.py  -> radiant_thumbnail.png (1280x720)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cairo
import engine as E
from engine import *
from lively import P, gen, SUIT

E.TNOW = 0.35
YEL = rgb('#ffd84a'); RED = rgb('#ff3b30'); GREEN = rgb('#5ee37a')


def outlined(c, s, x, y, size, col, align='l', rot=0.0, maxw=None):
    c.save()
    c.select_font_face('Caveat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(s)
    if maxw and e.x_advance > maxw: size *= maxw / e.x_advance; c.set_font_size(size); e = c.text_extents(s)
    dx = {'l': 0, 'c': -e.x_advance / 2, 'r': -e.x_advance}[align]
    c.translate(x, y); c.rotate(rot); sw = size * 0.17
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(dx + size * 0.05, size * 0.06); c.text_path(s); c.set_source_rgba(0, 0, 0, 0.6); c.set_line_width(sw); c.stroke()
    c.move_to(dx, 0); c.text_path(s); c.set_source_rgb(*INK); c.set_line_width(sw); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    c.restore()
    return e.x_advance, dx


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080); c = cairo.Context(surf)
    # saturated burst
    c.rectangle(0, 0, 1920, 1080); c.set_source_rgb(*rgb('#1d2a6a')); c.fill()
    for i in range(20):
        a0 = i * math.pi / 10
        c.move_to(760, 700); c.arc(760, 700, 2400, a0, a0 + math.pi / 20); c.close_path(); c.set_source_rgba(*rgb('#3a56c8'), 0.55); c.fill()
    glow(c, 760, 700, 600, rgb('#ffe9a8'), 0.35)
    # the shocked banker, huge, cropped at the chest
    P(c, gen(3, **SUIT), 760, 1470, 2.8, mood='shocked', armR=0.6, armL=0.6)
    # the invoice in his raised hand, with a stamp
    c.save(); c.translate(320, 330); c.rotate(-0.08)
    rr(c, -190, -240, 380, 480, 12); c.set_source_rgb(*rgb('#f6f1e4')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    text(c, 'INVOICE', 0, -165, 66, INK)
    for j in range(5): line(c, -140, -90 + j * 50, 140 - (j % 2) * 60, -90 + j * 50, 7, rgb('#9aa8b8'))
    c.restore()
    outlined(c, 'FAKE?', 320, 470, 120, RED, align='c', rot=-0.2, maxw=330)
    # the number contrast on the right
    w, dx = outlined(c, '$9.6 BILLION', 1860, 220, 130, (1, 1, 1), align='r', maxw=720)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    pass  # no strike line: keeps $9.6 readable at phone size
    outlined(c, '$10,000', 1860, 500, 240, YEL, align='r', maxw=760)
    outlined(c, 'IN THE BANK', 1860, 640, 110, (1, 1, 1), align='r')
    vignette(c, 0.35)
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720); o = cairo.Context(out)
    o.scale(1280 / 1920, 720 / 1080); o.set_source_surface(surf, 0, 0); o.get_source().set_filter(cairo.FILTER_BEST); o.paint()
    p = os.path.join(HERE, 'radiant_thumbnail.png'); out.write_to_png(p); print('wrote', p)


if __name__ == '__main__':
    main()
