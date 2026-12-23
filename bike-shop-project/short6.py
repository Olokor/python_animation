"""SHORT 6 (9:16). python short6.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(6, __file__, [('60 DEGREES', RED, 140, 0), ('10,000 RIDES?!', YEL, 115, .3)], ('60 DEGREES', '10,000 RIDES?!', 'shocked'), 82, ('#ff7a3c', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
