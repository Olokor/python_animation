"""SHORT 2 (9:16). python short2.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(2, __file__, ([('200 ... 100 ... 67', YEL, 110, 0), ('WRONG EVERY TIME', CH, 84, .3)], [('THIS IS HOW', CH, 84, 0), ('MACHINES LEARN', YEL, 104, .3)]), ('200 -> 100 -> 67', 'HOW AI LEARNS', 'happy'), 22, ('#4361ee', '#9ad1d4'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
