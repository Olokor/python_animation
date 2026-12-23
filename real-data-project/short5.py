"""SHORT 5 (9:16). python short5.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(5, __file__, ([('0 MISTAKES', PG.GRN, 150, 0)], [('SOMETHING IS', CH, 110, 0), ('VERY WRONG', RED, 130, .3)]), ('0 MISTAKES', 'BIG PROBLEM', 'shocked'), 65, ('#e8503a', '#ffd166'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
