Blender test (real 3D). Python 3.11-3.13, then:
    pip install bpy numpy pillow
    python walkout_still.py hq.png 1280 720 64     (writes hq_raw.png)
    python post.py hq_raw.png walkout_blender.png  (bloom, grade, grain, letterbox, title)
Raise samples (128+) for a cleaner final; a GPU (set cycles.device = "GPU") is much faster.
