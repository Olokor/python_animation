"""SHORT 5 (9:16). python short5.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(5, __file__, [('MY AI IS', CH, 120, 0), ('NEVER WRONG', YEL, 130, .3)], ('NEVER WRONG?', 'SUSPICIOUS...', 'happy'), 75, ('#8a5fc0', '#ffd166'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
