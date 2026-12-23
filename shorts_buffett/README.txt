MINDSCOPE SHORTS 1-7 (Warren Buffett series)  -  9:16, 1080x1920, ~45-55 s each

Files
  shorts.py         the 7 short scripts (one beat = one sentence = one action scene) + titles
  vshorts.py        turns the landscape cartoon scenes into vertical shorts: hook banner, auto-fitted scene window,
                    big word-by-word captions, typed punch cards, COMMENT WAR ending
  qa_shorts.py      checks nothing overlaps and no label is cut off by the 9:16 window (should print 0)
  buffett_scenes.py, lively.py, engine.py, toolkit.py, sound.py   the same scene library and engine as the long video
  shorts_script.md  every script, title, hashtags, pinned comment question, sources
  s1..s7/cover.png  cover frame for each short
  fonts/            Caveat + Patrick Hand

Setup (once):  pip install pycairo numpy pillow edge-tts   and ffmpeg on PATH

Run
  python shorts.py all all       make all seven  -> s1/short1_12_cents.mp4 ... s7/short7_house.mp4 (+ .srt)
  python shorts.py s3 all        just one
  python shorts.py s3 stills     one picture per beat into s3/stills/ (check before rendering)
  python qa_shorts.py            overlap + crop check
Tip: after uploading, pin the COMMENT WAR question from shorts_script.md as the first comment.
