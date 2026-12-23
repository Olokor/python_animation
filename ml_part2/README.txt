MACHINE LEARNING, PART 2 - NEIGHBOURS, TREES AND FORESTS (The Code Artist)
=========================================================================

Setup (once, in your venv):
  pip install pycairo numpy pillow edge-tts scikit-learn
  Fonts: Caveat.ttf and PatrickHand.ttf (in this folder) must be installed.
  Code panels use Consolas on Windows.
  ffmpeg and ffprobe must be on PATH.

Make the voiced video:
  python video.py all

  1. Makes the Edge TTS voice files in .\audio (skips any already made).
  2. Measures every file; all animation is timed to the real voice.
  3. Lip sync: mouths open and close with the loudness of each voice file
     (cached as .env.npy next to each mp3).
  4. Runs the real scikit-learn models (takes about a second); every score,
     map and curve on screen comes from these runs.
  5. Renders on all CPU cores, then builds the soundtrack: music + background
     sound per scene (fair crowd, classroom, tailor shop clock, forest wind
     and birds, living room) + action sounds (chalk, typing, burst, buttons,
     votes, snips, cash register...), mixes it with the voices and writes
     ml_part2.mp4.

Other commands:
  python video.py voice      only make the audio
  python video.py stills     check frames into .\stills
  python video.py render     render again without new audio
  python video.py mix        rebuild sound and mix only (no re-render)
  python video.py chapters   YouTube chapter timestamps

Voices (VOICES at the top of video.py):
  NARRATOR en-US-GuyNeural, MODEL (robot) en-GB-RyanNeural, TEACHER en-NG-EzinneNeural

Files: video.py (scenes, script, timeline), sound.py (lip sync, SFX, ambience),
engine.py (drawing engine), script.md (script, title, description, sources).
