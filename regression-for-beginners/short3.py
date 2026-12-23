"""SHORT 3 (9:16). python short3.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(3, __file__, ([('4 ROOMS = $700', YEL, 110, 0), ('4 ROOMS = $1000', RED, 110, .4)], [('A PRICE', CH, 100, 0), ('IS A BILL', YEL, 120, .3)]), ('$700 OR $1000?', 'SAME 4 ROOMS', 'shocked'), 23, ('#ff8a3c', '#ffd166'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
