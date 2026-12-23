MINDSCOPE - TESLA + SPACEX MERGER (about 11 min, 1920x1080)

Files
  video.py           the script (BEATS) + edit. One beat = one spoken sentence = one action scene.
  megamusk_scenes.py scenes for this video (car-rocket motif, committee door, pizza split, vote jar, Terafab...)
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

Output: megamusk_merger.mp4 (+ .srt captions)
Tip: run "python video.py stills" first and check the contact sheets before the full render.
Thumbnail: python thumb.py  -> megamusk_thumbnail.png (1280x720)
Before upload: re-check the deal status. As of 9 Dec 2026 no agreement had been reached.
