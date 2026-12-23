"""shots_test.py i1:frac i2 ... - small check pictures at chosen lines -> look/sheet_N.png"""
import sys, os; ids = sys.argv[2:]; tag = sys.argv[1]; sys.argv = ['x']
import video as V, engine as E, motion as M, cairo
from PIL import Image
SH = V.SH; ims = []
os.makedirs('look', exist_ok=True)
for q in ids:
    i, f = (q.split(':') + ['.97'])[:2]; a, b = SH.T[i]; t = a + (b - a) * float(f); p = 'look/_%s.png' % tag
    M.stills_fx(V.SCENES, SH.END, [t], SH.TR, p); ims.append(Image.open(p).convert('RGB').resize((800, 450)))
n = 3; s = Image.new('RGB', (800 * n, 450 * ((len(ims) + n - 1) // n)))
for k, m in enumerate(ims): s.paste(m, (k % n * 800, k // n * 450))
s.save('look/sheet_%s.png' % tag); os.remove('look/_%s.png' % tag); print(tag, 'AUDIO', SH.AUDIO, 'END', round(SH.END / 60, 2))
