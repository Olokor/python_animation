"""SHORT 1 (9:16). python short1.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(1, __file__, ([('22 RIDES?', RED, 150, 0), ('NORMAL: 4,500', CH, 90, .3)], [('BROKEN', RED, 130, 0), ('OR TRUE?', YEL, 130, .3)]), ('22 RIDES?!', 'DELETE IT?', 'shocked'), 37, ('#3b6ea5', '#9ad1d4'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
