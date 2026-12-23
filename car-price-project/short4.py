"""SHORT 4 (9:16). python short4.py all      words: script.py   acting: play.py   board: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(4, __file__, [('PERFECT...', PG.GRN, 140, 0), ('UNTIL TODAY', YEL, 130, .3)], ('PERFECT AI', 'UNTIL THIS CAR', 'shocked'), 68, ('#8a5fc0', '#ffd166'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
