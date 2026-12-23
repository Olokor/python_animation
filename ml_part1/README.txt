MACHINE LEARNING, PART 1 - CARTOON EXPLAINER (The Code Artist)
==============================================================

Setup (once, in your venv):
  pip install pycairo numpy pillow edge-tts
  Fonts: if Caveat and Patrick Hand are not installed yet, double-click
  Caveat.ttf and PatrickHand.ttf in this folder and click Install.
  ffmpeg and ffprobe must be on PATH.

Make the voiced video:
  python video.py all

  1. Makes one Edge TTS file per line in .\audio (lines already made are skipped,
     so you can re-run it if the network drops).
  2. Measures every file and times all animations to the real voice.
  3. Renders on all CPU cores and writes ml_part1.mp4 (about 8 minutes).

Other commands:
  python video.py voice      only make the audio
  python video.py stills     check frames into .\stills
  python video.py render     render again without new audio
  python video.py chapters   print YouTube chapter timestamps

Voices (VOICES at the top of video.py):
  NARRATOR en-US-GuyNeural, MODEL (robot) en-US-AnaNeural, TEACHER en-NG-EzinneNeural

Pronunciation: the text sent to TTS spells tricky words by sound
(Luh-zhahn-druh for Legendre, Koh-shee for Cauchy, Ee-kay-jah for Ikeja,
"nan" for NaN, "I B M"). The on-screen text keeps the real spelling.
To fix a word, edit the 4th field of that line in L, delete its mp3 in
.\audio and run "python video.py all" again.

script.md has the full script, title, description, sources and thumbnail idea.
