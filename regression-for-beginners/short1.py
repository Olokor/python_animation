"""SHORT 1 (9:16). python short1.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(1, __file__, ([('4 ROOMS?', YEL, 150, 0), ('NOBODY KNOWS', CH, 90, .3)], [('3 DOTS', YEL, 130, 0), ('+ 1 LINE', CH, 110, .3)]), ('GUESS MY RENT', '3 DOTS, 1 LINE', 'happy'), 21, ('#2ec4b6', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
