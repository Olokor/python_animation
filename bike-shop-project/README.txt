MY AI EXPECTED 3763 RIDES AND GOT 22 - FULL BEGINNER PROJECT  |  The Code Artist
1 lesson (16:9, about 33 min) + 8 shorts (9:16, about 70 to 125 seconds each)

This is a NEW folder. Do not mix its files with any older folder.

1. Fonts: install the .ttf files in fonts/ (you already have them).
2. Once:  python -m pip install -r requirements.txt
3. Try ONE short first:   python short4.py all
4. All shorts (PowerShell):
   foreach ($n in 1,2,3,4,5,6,7,8) { python "short$n.py" all }
5. The lesson:            python video.py all
6. Chapters for YouTube:  python video.py chapters      (after the voices are made)

Results are in out\short1 ... out\short8 and out\lesson: mp4, srt and thumbnail, named after the title.
Stopped in the middle? Run the same command again. Finished parts are kept.
Do not edit, add or replace .py files while a render is unfinished.

THE NOTEBOOK FOR YOUR VIEWERS  (folder code_along)
   bike_project_empty.ipynb      steps and headings only: they type along with the video
   bike_project_finished.ipynb   the same notebook with all the code
   day.csv                 the data
   1. Put the three files in a public GitHub repository.
   2. The Colab link is:  https://colab.research.google.com/github/YOUR_NAME/YOUR_REPO/blob/main/bike_project_empty.ipynb
   3. Paste both notebook links and the data link in the description (POSTS.md has the places).
   The video says that the links are in the description, so do this before you publish.

WHERE THINGS ARE
   script.py      every word. The shorts reuse some lesson lines, so one fix repairs both.
   play.py        the acting: what happens in the story scenes, when the code is typed, moods, sounds, the boss's voice
   place.py       the places outside class, and the thumbnail pictures
   pages.py       the chalkboard
   cells.py       the real notebook. make_notebook.py ran it and kept the output in nb.json. You do not need to run it again.
