"""Build a contact sheet of frames from a video for visual QA.

Usage: python3 contact_sheet.py video.mp4 out.png t1 t2 t3 ...
"""
import subprocess
import sys
import tempfile
import os

from PIL import Image

video, out = sys.argv[1], sys.argv[2]
times = [float(x) for x in sys.argv[3:]]
tmp = tempfile.mkdtemp()
ims = []
for i, t in enumerate(times):
    p = os.path.join(tmp, "f%d.png" % i)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video,
                    "-frames:v", "1", "-vf", "scale=640:-1", p], check=True)
    ims.append(Image.open(p))
w, h = ims[0].size
cols = 3
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (w * cols, h * rows))
for i, im in enumerate(ims):
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out)
print("saved", out)
