"""SHORT 4 (9:16). python short4.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(4, __file__, [('RAIN =', CH, 140, 0), ('3 X SUNSHINE?!', YEL, 120, .3)], ('RAIN = 3 SUNS', 'YOU ARE FIRED', 'shocked'), 68, ('#4a90d9', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
