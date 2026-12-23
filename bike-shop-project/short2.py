"""SHORT 2 (9:16). python short2.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(2, __file__, [('ALWAYS 4,600', YEL, 130, 0), ('CAN AI BEAT HIM?', CH, 105, .3)], ('BOSS VS AI', 'ALWAYS 4,600', 'worried'), 54, ('#e8503a', '#ffd166'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
