"""SHORT 3 (9:16). python short3.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(3, __file__, [('SAME WEATHER', CH, 120, 0), ('+3,500 RIDES?', YEL, 125, .3)], ('SAME WEATHER', '+3,500 RIDES?', 'shocked'), 61, ('#57b36a', '#fff0a0'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
