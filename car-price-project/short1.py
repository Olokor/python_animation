"""SHORT 1 (9:16). python short1.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(1, __file__, [('SAME CAR', CH, 130, 0), ('+6,700 POUNDS', YEL, 120, .3)], ('SAME CAR', '+6,700 POUNDS?', 'shocked'), 47, ('#e8503a', '#ffd166'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
