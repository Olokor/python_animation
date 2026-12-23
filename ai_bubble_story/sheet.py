"""sheet.py - contact sheet of a scene's stills.  python sheet.py M01Hook -> stills/M01Hook_sheet.png"""
import glob
import sys

from PIL import Image

d = sys.argv[1]
fs = sorted(glob.glob("stills/%s/*.png" % d))
ims = [Image.open(f).convert("RGB").resize((800, 450)) for f in fs]
cols = 2
rows = (len(ims) + 1) // 2
s = Image.new("RGB", (cols * 805, rows * 455), (40, 40, 40))
for i, im in enumerate(ims):
    s.paste(im, ((i % cols) * 805, (i // cols) * 455))
s.save("stills/%s_sheet.png" % d)
