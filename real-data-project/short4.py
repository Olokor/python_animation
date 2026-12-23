"""SHORT 4 (9:16). python short4.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(4, __file__, ([('RAIN =', CH, 140, 0), ('3 x SUNSHINE?', YEL, 120, .3)], [('WE TOLD IT SO', YEL, 120, 0)]), ('RAIN = 3 x SUN', 'SAYS THE AI', 'worried'), 58, ('#4a90d9', '#ffe08a'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
