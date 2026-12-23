REGRESSION FOR ABSOLUTE BEGINNERS  |  The Code Artist  |  1 lesson (16:9, about 23 min) + 8 shorts (9:16, about 2 min each)

This is a NEW folder. Do not mix it with the old regression folder.

1. Fonts: install the .ttf files in fonts/ (you already have them).
2. Once:  python -m pip install pycairo numpy pillow edge-tts scikit-learn
3. Try one short first:   python short2.py all
4. All shorts (PowerShell):
   1..8 | ForEach-Object { python "short$_.py" all }
5. The lesson:            python video.py all

Results are in out\short1 ... out\short8 and out\lesson: mp4, srt and thumbnail, named after the title.
Stopped in the middle? Run the same command again. Finished parts are kept.

WHERE THINGS ARE
   script.py   every word. The shorts reuse the lesson's lines, so one fix repairs both.
   pages.py    everything on the chalkboard
   data.py     the numbers (all calculated, none typed by hand)
   toolkit.py  self.acted = False keeps the teacher's original drawing. Do not change it to True.
