"""SHORT 8 (9:16). python short8.py all      words: script.py   pictures: pages.py"""
import os
os.environ['CA_VERTICAL'] = '1'                     # tall picture: must come first
from kit import *
Z = make_short(8, __file__, ([('2 TWINS', YEL, 130, 0), ('1 GOT FIRED', RED, 120, .4)], [('NOT PERSONAL.', CH, 90, 0), ('JUST MATHS', YEL, 120, .3)]), ('SAME SKILLS', '1 GOT FIRED?', 'worried'), 28, ('#8338ec', '#ffc8dd'))
SH, SC = Z['SH'], Z['SC']
if __name__ == '__main__': Z['main']()
