"""render_styles.py - render the four style stills (no video) and a contact sheet.
    python render_styles.py
Output: style_out/StyleA.png .. StyleD.png and style_out/contact_sheet.png
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "style_out"
OUT.mkdir(exist_ok=True)
env = dict(os.environ, CA_FORMAT="long", CA_QUALITY="final", CA_CHANNEL="mindscope")
names = ["StyleA", "StyleB", "StyleC", "StyleD"]
for n in names:
    subprocess.run([sys.executable, "-m", "manim", "-s", "-qh", "--disable_caching", "--media_dir", str(ROOT / "media_style"),
                    "style_samples.py", n], check=True, env=env, cwd=str(ROOT))
    hits = list((ROOT / "media_style" / "images").rglob(n + "*.png"))
    (OUT / (n + ".png")).write_bytes(hits[0].read_bytes())
from PIL import Image
ims = [Image.open(OUT / (n + ".png")).convert("RGB").resize((960, 540)) for n in names]
sheet = Image.new("RGB", (1920 + 10, 1080 + 10), (20, 20, 20))
for i, im in enumerate(ims):
    sheet.paste(im, ((i % 2) * 970, (i // 2) * 550))
sheet.save(OUT / "contact_sheet.png")
print("done", OUT)
