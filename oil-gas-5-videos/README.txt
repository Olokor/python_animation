FIVE OIL AND GAS NEWS VIDEOS (9:16, about 2 minutes each)

SETUP (once)
  python -m pip install pycairo numpy pillow edge-tts opencv-python-headless
  ffmpeg on PATH, fonts Caveat and Patrick Hand installed (you already have them)
  If you already have opencv-python installed, skip opencv-python-headless.

TEST FIRST
  python ep08_hormuz_one_cent.py check

RENDER ONE
  python ep08_hormuz_one_cent.py all

RENDER ALL FIVE (PowerShell, in posting order)
  foreach ($e in "ep08_hormuz_one_cent","ep11_saudi_pipeline_target","ep10_nigeria_101_percent","ep07_libya_valve","ep09_mozambique_lng") { python "$e.py" all }

OUTPUT
  out\<episode>\<video title>.mp4, .srt and thumbnail

POSTING
  Text and hashtags for each video are in POSTS.md.
  Read the news again before posting Hormuz and Saudi Arabia. Both can change in hours.
