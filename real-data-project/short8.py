"""SHORT 8 (9:16). python short8.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(8, __file__, ([('TEST: PASSED', CH, 120, 0), ('FUTURE: UH OH', RED, 120, .3)], [('TOO EASY', YEL, 150, 0)]), ('IT PASSED...', 'THEN THIS', 'shocked'), 86, ('#5a4fcf', '#ff9ec4'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
