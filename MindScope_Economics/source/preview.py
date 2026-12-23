"""Render a scene at low quality and build a contact sheet of the frame at each cue's animation end."""
import json, subprocess, sys, os
from PIL import Image, ImageDraw

key = sys.argv[1]
q = sys.argv[2] if len(sys.argv) > 2 else "l"
root = os.path.dirname(os.path.abspath(__file__))
cls = key.upper()
subprocess.run(["manim", f"-q{q}", "--disable_caching", "--progress_bar", "none", f"{key}.py", cls], cwd=root, check=True)
res = {"l": "480p15", "m": "720p30", "h": "1080p30"}[q]
vid = os.path.join(root, "media", "videos", key, res, f"{cls}.mp4")
cues = json.load(open(os.path.join(root, "cues", f"{key}.json")))
os.makedirs(os.path.join(root, "previews"), exist_ok=True)
thumbs = []
for c in cues["cues"]:
    t = max(0, c["anim_end"] - 0.08)
    out = f"/tmp/_pv_{c['id']}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", vid, "-frames:v", "1", "-vf", "scale=427:240", out], check=True)
    thumbs.append((c["id"], out))
cols = 4
rows = (len(thumbs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 431, rows * 262), "black")
d = ImageDraw.Draw(sheet)
for i, (cid, p) in enumerate(thumbs):
    im = Image.open(p)
    x, y = (i % cols) * 431, (i // cols) * 262
    sheet.paste(im, (x, y + 18))
    d.text((x + 4, y + 2), cid, fill="yellow")
out = os.path.join(root, "previews", f"{key}.png")
sheet.save(out)
print(out, "duration", cues["duration"])
