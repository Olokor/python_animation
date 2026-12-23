"""SHORT 4 (9:16). python short4.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(4, __file__, ([('0 CUPS: ZZZ', CH, 96, 0), ('2: GENIUS', YEL, 110, .5), ('4: DISASTER', RED, 110, 1.0)], [('TEACH A LINE', CH, 96, 0), ('TO BEND', YEL, 130, .3)]), ('4 COFFEES?!', 'BEND THE LINE', 'shocked'), 24, ('#b5652b', '#ffd9a0'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
