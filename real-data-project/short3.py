"""SHORT 3 (9:16). python short3.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(3, __file__, ([('SAME 20 DEGREES', CH, 110, 0), ('+3,500 RIDES?', YEL, 130, .3)], [('FIND THE', CH, 120, 0), ('MISSING CLUE', YEL, 120, .3)]), ('+3,500 RIDES', 'SAME 20 DEGREES', 'shocked'), 51, ('#2ec4b6', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
