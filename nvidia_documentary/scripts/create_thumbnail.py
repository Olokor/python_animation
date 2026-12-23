"""Render the 1280x720 YouTube thumbnail to output/thumbnail/thumbnail_1280x720.png.

    python scripts/create_thumbnail.py
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

if os.environ.get("DOC_QUALITY") == "thumb":
    from components.base import *
    from components.characters import jensen
    from components.props import chip, datacenter

    class Thumbnail(Scene):
        def construct(self):
            self.add(background())
            dc = datacenter(4, 7).scale(1.05).move_to([4.2, -1.8, 0]).fade(0.45)
            c = chip(2.3, "", GREEN, 10, 3).move_to([5.2, 2.0, 0]).rotate(-0.12)
            gl = glow(c[1], GREEN, 8, 90, 0.07)
            hl = halo(4.5, GREEN, 12, 0.03).move_to(c)
            j = jensen(1.65).stand([2.6, -4.7, 0])
            j.pose_arm(1, 115)
            t1 = T("HOW NVIDIA", 92, WHITE_, BOLD, font=FONT_DISPLAY)
            t2 = T("BUILT THE", 92, WHITE_, BOLD, font=FONT_DISPLAY)
            t3 = T("AI BOOM", 124, GREEN, BOLD, font=FONT_DISPLAY)
            blk = VGroup(t1, t2, t3).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to([-6.6, 0.9, 0], aligned_edge=LEFT)
            sub = VGroup(tag("$5M rescue", GOLD_, 30), T("to", 30, GREY_L, BOLD), tag("$5 TRILLION", GREEN, 30)).arrange(RIGHT, buff=0.25)
            sub.move_to([-6.6, -2.3, 0], aligned_edge=LEFT)
            wm = T("MINDscope", 26, WHITE_, BOLD, t2c={"scope": GREEN}).move_to([-6.6, 3.4, 0], aligned_edge=LEFT)
            self.add(hl, dc, gl, c, j, blk, sub, wm)

if __name__ == "__main__":
    media = ROOT / "media" / "thumb"
    shutil.rmtree(media, ignore_errors=True)
    env = dict(os.environ, PYTHONPATH=str(ROOT), DOC_QUALITY="thumb")
    subprocess.run([sys.executable, "-m", "manim", "render", "-v", "WARNING", "-s", "--disable_caching", "--media_dir", str(media),
                    "-o", "thumbnail", str(Path(__file__).resolve()), "Thumbnail"], cwd=ROOT, env=env, check=True)
    out = ROOT / "output" / "thumbnail" / "thumbnail_1280x720.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(next(media.rglob("thumbnail*.png"))), out)
    shutil.rmtree(media, ignore_errors=True)
    print("Wrote", out)
