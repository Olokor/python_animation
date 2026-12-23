BUILD YOUR FIRST MACHINE LEARNING PROJECT WITH REAL DATA  |  The Code Artist
1 lesson (16:9, about 47 min) + 8 shorts (9:16, about 2 min each)

This is a NEW folder. Do not mix it with the old regression folder.

1. Fonts: install the .ttf files in fonts/ (you already have them).
2. Once:  python -m pip install -r requirements.txt
3. Try one short first:   python short5.py all
4. All shorts (PowerShell):
   foreach ($n in 1,2,3,4,5,6,7,8) { python "short$n.py" all }
5. The lesson:            python video.py all
   It is twice as long as the last lesson, so it needs about twice the time.
6. Chapters for YouTube:  python video.py chapters      (after the voices are made)

Results are in out\short1 ... out\short8 and out\lesson: mp4, srt and thumbnail, named after the title.
Stopped in the middle? Run the same command again. Finished parts are kept.
Do not edit, add or replace .py files while a render is unfinished.

FOR YOUR VIEWERS
   code_along\bike_project.py   the full project, 20 steps, same output as in the video
   code_along\day.csv           the data
   Upload both (for example to GitHub) and put the link in the description. The video says it is there.

WHERE THINGS ARE
   script.py         every word. The shorts reuse the lesson's lines, so one fix repairs both.
   pages.py          everything on the chalkboard
   sets.py           the bike shop, the desert, the airport, the prairie
   steps.py          the real project code shown in the video
   numbers.json      its results. Made by build_numbers.py. You do not need to run that again.
