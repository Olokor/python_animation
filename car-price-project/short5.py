"""SHORT 5 (9:16). python short5.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(5, __file__, [('A CAR FROM', CH, 120, 0), ('THE YEAR 2060', YEL, 130, .3)], ('FROM 2060?!', 'REAL DATA', 'shocked'), 75, ('#5a4fcf', '#ff9ec4'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
