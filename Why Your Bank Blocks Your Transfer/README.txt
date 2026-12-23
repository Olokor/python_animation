WHY YOUR BANK BLOCKS YOUR TRANSFER  |  The Code Artist  |  16:9, about 17 min  |  teacher = your own voice

1. Fonts: install the .ttf files in fonts/ (you already have them).
2. Once:  python -m pip install pycairo numpy pillow edge-tts scikit-learn opencv-python-headless
3. Make the video:   python video.py all
   - Your voice: already cut into one file per line in voice\ (T00-01.flac ... T07-07.flac), 66 lines.
   - The robot: Edge TTS makes its 47 lines on your laptop (needs internet for that step only).
   - Takes long? Stop any time and run the same command again. Finished parts are kept.

Results in out\lesson, all named after the title:
   Why Your Bank Blocks Your Transfer.mp4 / .srt (subtitles) / - timeline.txt (YouTube chapters) / - thumbnail.png

WHAT IS NEW IN THIS VERSION
   - The script now follows what you actually said; subtitles are corrected by hand (not the raw speech recognition)
   - Robot lines you read aloud were cut from your takes; the robot says them instead
   - The board writes each word at the moment you say it (voice\words.json)
   - Chapter 1: a full-screen apartment scene (payment declined, furious landlord) and a bank-computer scene
     scanning millions of transfers; the board's boxes now sort transfers into HONEST and FRAUD
   - The robot says "Fit!" after "Then one line trains it."

Re-recorded a line later? Send me the file and I re-cut it and update words.json, so the board timing stays right.

WHERE THINGS ARE
   script.py   every word, ids match the recording plan     story.py   the two story scenes
   pages.py    everything on the chalkboard                  data.py    the numbers (calculated, checked)
   kit.py      voices: your recording first, then Edge TTS   toolkit.py the teacher is a man
