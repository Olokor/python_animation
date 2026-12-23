MINDSCOPE - NVIDIA TRIED LIFE WITHOUT JENSEN HUANG. IT LASTED 11 DAYS.   (16:9, about 14-15 minutes, LIVELY CUT v2)
==================================================================================================

1. Fonts: install the three .ttf files in fonts/ ("Install for all users").
2. Once, in your venv: pip install pycairo numpy pillow edge-tts   (ffmpeg + ffprobe on PATH)
3. Optional: python video.py audition   -> narrator voice samples in ./audition
             python video.py stills     -> check pictures in ./stills
4. python video.py all   -> nvidia_11_days.mp4 + nvidia_11_days.srt
5. python video.py chapters   -> the real chapter times for the YouTube description

Before publishing: the story is still developing (10-Q expected by Dec 9, investigations open).
Re-check the facts in the last two chapters (lines g4 and i5 in video.py) and edit if needed.
Files: video.py (beat sheet: every sentence + its scene + sound cues), lively.py (the scene library: bright sets and action scenes), toolkit.py (timeline, voices, lip sync, render, mix, subtitles),
sound.py (effects, ambience, music), engine.py (drawing engine).
