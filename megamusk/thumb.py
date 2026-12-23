"""
thumb.py - MindScope thumbnail for "Why Elon Can't Be in the Room for His Own $3.5 Trillion Merger".
Drawn with the same engine and caricature as the video.  Usage: python thumb.py  -> megamusk_thumbnail.png (1280x720)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cairo
import engine as E
from engine import *
from lively import P, GOLD
from megamusk_scenes import ELON, hallway

E.TNOW = 0.35
YEL = rgb('#ffd84a'); RED = rgb('#ff4a3a'); GREEN = rgb('#5ee37a')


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


def coin(c, x, y, r, label):
    c.arc(x, y, r, 0, 2 * math.pi); fs(c, rgb('#c9a24a'), 7)
    c.arc(x, y, r * 0.78, 0, 2 * math.pi); c.set_source_rgb(*rgb('#8a6a2a')); c.set_line_width(5); c.stroke()
    text(c, label, x, y + r * 0.22, r * 0.62, INK)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080); c = cairo.Context(surf)
    E.CAM[:] = [960, 540, 1.0, 0.0, 0.0]
    hallway(c, 0.3)
    cam(c, 1.0)
    # the door, glowing at the edges: the deal is happening inside
    glow(c, 1450, 600, 520, rgb('#fff3c4'), 0.55)
    rr(c, 1200, 260, 500, 720, 8); fs(c, rgb('#3a2a20'), 8)
    rr(c, 1220, 280, 460, 680, 6); fs(c, rgb('#6b4128'), 6)
    rr(c, 1250, 360, 400, 190, 12); fs(c, (1, 1, 1), 6)
    text(c, 'MERGER TALKS', 1450, 440, 58, INK); text(c, 'NO ELON', 1450, 515, 64, rgb('#d62f2f'))
    c.arc(1640, 700, 18, 0, 2 * math.pi); fs(c, GOLD, 4)
    # Elon, big, worried, outside
    P(c, ELON, 640, 1380, 2.1, mood='worried', armR=1.5, armL=0.2)
    outlined(c, '$3.5 TRILLION', 60, 190, 170, YEL)
    outlined(c, 'NOT IN THE ROOM', 60, 360, 140, (1, 1, 1))
    vignette(c, 0.45)
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720); o = cairo.Context(out)
    o.scale(1280 / 1920, 720 / 1080); o.set_source_surface(surf, 0, 0); o.get_source().set_filter(cairo.FILTER_BEST); o.paint()
    p = os.path.join(HERE, 'megamusk_thumbnail.png'); out.write_to_png(p); print('wrote', p)


if __name__ == '__main__':
    main()
