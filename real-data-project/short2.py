"""SHORT 2 (9:16). python short2.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(2, __file__, ([('IT NEVER LOOKS', CH, 110, 0), ('AT ANYTHING', YEL, 130, .3)], [('THE LAZY', YEL, 130, 0), ('GUESSER', CH, 130, .3)]), ('THE LAZY AI', 'BEATS YOURS?', 'happy'), 44, ('#8a5fc0', '#ffd166'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
