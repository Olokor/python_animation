"""SHORT 7 (9:16). python short7.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(7, __file__, ([('454 CLUES', YEL, 150, 0), ('IT GOT WORSE', RED, 110, .3)], [('THROW OUT', CH, 120, 0), ('THE JUNK', YEL, 140, .3)]), ('454 CLUES', 'WORSE AI?!', 'shocked'), 79, ('#57b36a', '#fff0a0'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
