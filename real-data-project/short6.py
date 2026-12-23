"""SHORT 6 (9:16). python short6.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(6, __file__, ([('60 DEGREES?', RED, 140, 0), ("LET'S CYCLE!", YEL, 120, .3)], [('ONE SMALL', CH, 120, 0), ('TRICK', YEL, 150, .3)]), ('60 DEGREES?', 'AI: GO CYCLE!', 'worried'), 72, ('#ff8a3c', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
