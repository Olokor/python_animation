"""SHORT 7 (9:16). python short7.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(7, __file__, ([('3 DAYS OF', CH, 96, 0), ('COUNTING PIGEONS', YEL, 100, .3)], [('HOW AI', CH, 96, 0), ('SPOTS JUNK', YEL, 130, .3)]), ('7 OUT OF 10', 'ARE JUNK?', 'shocked'), 27, ('#f2a03a', '#ffe9b8'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
