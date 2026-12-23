MACHINE LEARNING, PART 2 (v3) - NEIGHBOURS, TREES AND FORESTS, STEP BY STEP (The Code Artist)
==========================================================================

1. FONTS: open the "fonts" folder, select all three .ttf files,
   right-click > "Install for all users". (A WARNING prints if one is missing.)
2. SETUP (once, in your venv):
   pip install pycairo numpy pillow edge-tts scikit-learn pandas
   ffmpeg and ffprobe on PATH.
3. OPTIONAL: python video.py audition   (pick the teacher's voice)
4. MAKE THE VIDEO:
   python video.py all
   -> ml_part2.mp4 and ml_part2.srt (subtitles to upload to YouTube)

Other commands: stills | render | mix (sound only) | chapters

What is new in v3
  - Teacher stands at the board's edge; her pointer swings to exactly what she
    is explaining, with a glowing ring on it. The robot walks up to the board
    for every hand calculation while she steps aside.
  - Every step is done by hand first, then shown in code with real output.
  - Voices are levelled and the music ducks under speech; robot and teacher
    speak a little slower so every word is clear.

Files: video.py (script, boards, sound cues), lesson.py (classroom, pointing,
robot moves, camera), toolkit.py (timeline, lip sync, render, mix, subtitles),
sound.py (all sound effects and backgrounds), engine.py (drawing engine).
