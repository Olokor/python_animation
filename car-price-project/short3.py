"""SHORT 3 (9:16). python short3.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(3, __file__, [('BEST CLUE EVER', CH, 115, 0), ('+11 POUNDS', YEL, 140, .3)], ('GREAT CLUE', 'WORTH 11 POUNDS', 'worried'), 61, ('#4a90d9', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
