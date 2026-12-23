"""SHORT 5 (9:16). python short5.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(5, __file__, ([('0 MISTAKES', YEL, 130, 0), ('PERFECT AI!', CH, 110, .3)], [('-10', RED, 190, 0), ('OUT OF 5?!', YEL, 110, .3)]), ('PERFECT... -10?', 'IT MEMORISED!', 'shocked'), 25, ('#ef476f', '#ffd166'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
