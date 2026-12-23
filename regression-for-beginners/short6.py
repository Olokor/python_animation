"""SHORT 6 (9:16). python short6.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(6, __file__, ([('0 MISTAKES', YEL, 120, 0), ('STILL CRAZY', RED, 120, .3)], [('THE CURE:', CH, 96, 0), ('ONE SMALL FEE', YEL, 110, .3)]), ('$56,037 FINE', 'FOR A CRAZY AI', 'worried'), 26, ('#3a86c8', '#bfe3f2'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
