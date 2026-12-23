MINDSCOPE - WARREN BUFFETT'S WORST INVESTMENT (about 11 min, 1920x1080)

Files
  video.py           the script (BEATS) + edit. One beat = one spoken sentence = one action scene.
  buffett_scenes.py  scenes for this video (snowball motif, mill, letters, umbrella/float, candy, cola, doubling, age road...)
  lively.py          shared MindScope scene library (trading floor, living room, typed cards, calendar, stamps...)
  engine.py, toolkit.py, sound.py   the drawing engine, voice/timing toolkit and sound design
  qa_overlap.py      automatic check that no text/tag/stamp sits on top of another or on a face
  script.md          full script, title, description, thumbnail idea and sources
  fonts/             Caveat + Patrick Hand

Setup (once)
  pip install pycairo numpy pillow edge-tts
  ffmpeg must be on PATH

Run
  python video.py audition   (optional: hear 3 narrator voices)
  python video.py all        voices -> stills -> render -> mix -> final mp4
  python qa_overlap.py       should print "beats with overlaps: 0"
  python video.py chapters   prints YouTube chapter timestamps

Output: buffett_worst_investment.mp4 (+ .srt captions)
Tip: run "python video.py stills" first and check the contact sheets before the full render.
