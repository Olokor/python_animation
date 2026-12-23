"""SHORT 7 (9:16). python short7.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(7, __file__, [('454 THINGS', YEL, 140, 0), ('ONE SUITCASE', CH, 120, .3)], ('TOO MUCH JUNK', '370 THROWN OUT', 'worried'), 89, ('#2ec4b6', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
