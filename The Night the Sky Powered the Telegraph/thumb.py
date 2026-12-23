"""thumbnail: python thumb.py -> 'The Night the Sky Powered the Telegraph - thumbnail.png' (1280x720)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo, math
import engine as E
from engine import *
from toolkit import *
import video as V
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
vgrad(c, 0, 0, W, H, rgb('#160a2a'), rgb('#4a0f2a'))
V.aurora(c, -200, -100, W + 400, 900, 3.0, 2.2, 9)
E.TNOW = 3.0
person(c, 620, 1250, 2.4, mood='shocked', armL=0.3, armR=2.3, **V.BOSTON_OP,
       prop=lambda c_, hx, hy: V.battery(c_, hx + 20, hy + 40, 1.0))
V.sparks(c, 1000, 930, 2.0, 1.0, 5)
def outlined(s_, x, y, size, col):
    c.save(); c.select_font_face('Caveat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(s_); c.move_to(x - e.x_advance / 2 + 8, y + 8); c.text_path(s_); c.set_source_rgba(0, 0, 0, 0.6); c.fill()
    c.move_to(x - e.x_advance / 2, y); c.text_path(s_); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill(); c.restore()
outlined('NO BATTERY.', 1380, 380, 165, (1, 1, 1))
outlined('STILL ON?', 1380, 590, 175, YEL)
s.write_to_png('/tmp/thumb_full.png')
from PIL import Image
Image.open('/tmp/thumb_full.png').convert('RGB').resize((1280, 720)).save(os.path.join(HERE, V.TITLE + ' - thumbnail.png'))
