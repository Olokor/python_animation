"""SHORT 8 (9:16). python short8.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(8, __file__, [('YOU LIED', RED, 150, 0), ('TO ME!', YEL, 150, .3)], ('YOU LIED TO ME', 'TEST VS LIFE', 'worried'), 96, ('#5a4fcf', '#ff9ec4'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
