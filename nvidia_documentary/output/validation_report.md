# Render validation report

File: `output\video\nvidia_documentary_silent_1080p30.mp4`
Size: 254.1 MB

- PASS: Runtime at least 24 minutes (1467.7s = 24.46 min)
- PASS: Resolution 1920x1080 (1920x1080)
- PASS: Frame rate 30 fps (avg 30/1, r 30/1)
- PASS: H.264 video (h264, yuv420p)
- PASS: No audio stream (0 audio streams)
- PASS: All 60 segment clips present with matching format (60 clips)
- PASS: Clip durations match the narration plan (within 0.75s) (all within tolerance)
- PASS: Sum of clips equals final duration (clips 1467.8s, final 1467.7s)
- PASS: All chapters present (chapters [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
- PASS: No black frames (pure black >= 0.4s) (none detected)
- PASS: No fully static stretch of 3s or longer (none detected)
- PASS: Preview frames generated for every chapter (33 frames in output/previews/frames)

Opening and closing frames are in `output/previews/frames/chapter00_*.jpg` and `chapter10_*.jpg`.
Overlapping text and out-of-frame elements were checked by eye on contact sheets (`output/previews/sheet_*.jpg`).

Overall: PASS
