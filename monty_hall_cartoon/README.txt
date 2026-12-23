MONTY HALL - CARTOON DOCUMENTARY TEST (The Code Artist)
=======================================================

One-time setup (Windows, in this folder):
  pip install pycairo numpy pillow edge-tts
  Install the fonts: double-click Caveat.ttf and PatrickHand.ttf, then click Install.
    Caveat:      https://github.com/google/fonts/tree/main/ofl/caveat
    PatrickHand: https://github.com/google/fonts/tree/main/ofl/patrickhand
  ffmpeg and ffprobe must be on PATH (you already have them for Manim).

Make the voiced video:
  python video.py all

  This makes one Edge TTS file per line in .\audio, measures each one,
  times every animation to the real voice, renders on all CPU cores
  and writes monty_hall_test.mp4 (about 1.5 minutes long).

Other commands:
  python video.py voice    only make the audio
  python video.py stills   check frames into .\stills
  python video.py render   render again without making new audio

Pronunciation: the TTS text spells names by sound ("voss suh-vahnt",
"Air-dosh", "P H Ds"). The on-screen text stays correct. Change a line in
LINES inside video.py if a word still sounds wrong, then run "voice" again.

Voices are set in VOICES at the top of video.py.

Sources (figures as of December 2026):
- Parade "Ask Marilyn", 9 September 1990 (question from reader Craig Whitaker)
- John Tierney, New York Times, 1991 (about 10,000 letters)
- Wikipedia, "Monty Hall problem" (nearly 1,000 PhDs; Erdos and the simulation, citing Vazsonyi 1999)
- Utah State University, History of Statistics: Monty Hall
