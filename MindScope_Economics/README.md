# MindScope: Economics, The Hidden Rules That Control Your World

## What's here

| File | What it is |
| --- | --- |
| `MindScope_Economics_silent_1080p30.mp4` | Full documentary, 1920x1080, 30 fps, no audio |
| `cues.json` | Every narration line with its exact slot in the video (start, animation end, hold end) |
| `sync_voiceover.py` | Generates the GuyNeural narration and retimes the video to it |
| `source/` | Manim project (scenes, narration, timing engine) if you want to tweak and re-render |

## Make the final video

```bash
pip install edge-tts          # ffmpeg/ffprobe must be on PATH
python sync_voiceover.py \
  --video MindScope_Economics_silent_1080p30.mp4 \
  --cues cues.json \
  --out MindScope_Economics_final.mp4
```

Add music under the voice (looped and auto-ducked):

```bash
python sync_voiceover.py ... --music bed.mp3 --music-db -22
```

Voice settings default to `en-US-GuyNeural`, rate `+5%`, volume `+0%`. If any line fails to synthesise after 3 tries, the script stops with an error naming the line. Nothing is silently skipped.

Generated speech is cached in `<out>_work/tts`, so a rerun after a failure only fetches the missing lines.

## How the sync works

Each line owns a slot: its animations play first, then a static hold. The script measures the real audio and stretches or trims only that static hold, so animations never speed up or get cut, and every line starts on the frame its visuals start. Unnarrated transitions stay as rendered.

You also get `<out>.cues_synced.json` (new timings) and `<out>.srt`, a caption file you can upload to YouTube as closed captions. Nothing is burned into the picture.

## Re-rendering a scene (optional)

```bash
cd source
manim -qh --fps 30 --disable_caching s04.py S04     # writes cues/s04.json too
```

Edit narration text in `narration.py`; the scenes pick it up automatically. Re-run `assemble.py` after re-rendering to rebuild the master and `cues.json`.
