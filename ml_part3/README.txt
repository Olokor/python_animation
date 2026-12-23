MACHINE LEARNING, PART 3 (v3) - HOW A NEURAL NETWORK WORKS, STEP BY STEP (The Code Artist)
=============================================================

1. FONTS (fixes the text overflowing boxes)
   Open the "fonts" folder. Select Caveat-Regular.ttf, Caveat-Bold.ttf and
   PatrickHand-Regular.ttf, right-click > "Install for all users".
   If a font is still missing, the script prints a WARNING at startup.
   All text now also shrinks to fit its box, so nothing spills out even
   with a fallback font.

2. SETUP (once, in your venv)
   pip install pycairo numpy pillow edge-tts scikit-learn
   ffmpeg and ffprobe on PATH.

3. PICK THE TEACHER'S VOICE (optional, 1 minute)
   python video.py audition
   Listen to the files in .\audition and copy the one you like into
   VOICES['TEACHER'] at the top of video.py. Default: en-US-EmmaNeural, +10% speed.

4. MAKE THE VIDEO
   python video.py all
   Voices -> real lip sync -> trains the numpy network -> renders on all cores
   -> music + scene backgrounds + action sounds -> ml_part3.mp4

Other commands: stills | render | mix (sound only, no re-render) | chapters

Files
  video.py    Part 3 script, scenes, camera plan, sound cues (concept -> board -> code)
  toolkit.py  shared pieces for all future videos: timeline, lip sync, robot,
              teacher, board plots, code panels, voice audition, render + mix
  sound.py    sound effects and scene backgrounds (all made in code)
  engine.py   drawing engine (now with text auto-fit and a font check)
  script.md   script, title, description, sources, thumbnail idea

New in v3
  - Voices: every line is levelled to the same loudness and the music ducks
    under speech, so words are easy to pick out. Robot and teacher talk slower.
  - ml_part3.srt is written next to the video: upload it to YouTube as subtitles.
  - About 13-14 minutes. Rendering takes roughly 30-45 minutes on a laptop.
