"""SHORT 6 (9:16). python short6.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(6, __file__, [('3,000 POUNDS', YEL, 130, 0), ('TOO CHEAP?', CH, 130, .3)], ('TOO CHEAP?', 'WOULD YOU BUY?', 'worried'), 82, ('#2ec4b6', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
