"""SHORT 2 (9:16). python short2.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(2, __file__, [('HE PAYS YOU', CH, 130, 0), ('1,000 POUNDS?!', YEL, 120, .3)], ('HE PAYS YOU', 'TO TAKE IT?!', 'happy'), 54, ('#57b36a', '#fff0a0'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
