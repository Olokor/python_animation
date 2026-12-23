# MindScope: Rich Dad Poor Dad (Manim documentary)

Rendered at 1920x1080, 30 fps, plus a 1080x1920 Short. The picture is finished. One command on your machine adds the GuyNeural voice, locked to the picture beat by beat.

## Add the voice (what you'll run)

You need Python 3.9+ and ffmpeg (with ffprobe) on your PATH.

```bash
cd mindscope
pip install -r requirements.txt

python sync_voice.py            # main video  -> output/MindScope_RichDadPoorDad_1080p30.mp4
python sync_voice.py --shorts   # the Short   -> output/MindScope_RichDadPoorDad_Shorts_1080x1920.mp4
```

Optional:

```bash
python sync_voice.py --music bed.mp3 --music-db -24   # quiet music under the voice
python sync_voice.py --preset fast                    # quicker encode, slightly bigger file
```

Voice settings are fixed in `sync_voice.py`: `en-US-GuyNeural`, rate `+5%`, volume `+0%`. If Edge TTS fails, the script retries the same voice, then stops with a clear error. It never switches voices. Finished lines are cached in `.voice_cache/`, so a re-run after a network hiccup only fetches what's missing.

## How the sync stays tight

Each narrated moment in the video is a beat. When the video was rendered, every beat's start and end time and its exact narration text were written to `manifest/<Scene>.json`.

`sync_voice.py` then:

1. voices every beat with Edge TTS and trims leading and trailing silence,
2. starts each line exactly on the first frame of its beat (plus 0.1 s lead),
3. if a line is longer than its beat, holds the beat's final frame until the line ends (plus 0.3 s),
4. stitches the video parts and the voice track into one MP4.

The video is never sped up or cut and the voice is never stretched, so there's nothing to drift. Tested here with stand-in clips: every line started within 1 ms of its target, and every beat began on its exact source frame.

After a run, `output/*.sync_report.csv` lists every beat with its start time, the voice length, and any hold that was added.

## Folders

| Path | What it is |
| --- | --- |
| `video/` | Silent 1080p30 scene renders (and `Shorts.mp4` at 1080x1920) |
| `manifest/` | Beat timings and narration text per scene, written by the render |
| `sync_voice.py` | The voice sync script |
| `narration.py` | The full script, one line per beat |
| `scenes/` | One Manim scene class per chapter |
| `kit/` | Shared components: rigged characters, props, money flows, counters, beat timing |
| `assets/` | Channel logo |

## Editing narration or re-rendering

Change a line in `narration.py`, re-render that scene, then run `sync_voice.py` again. Beat lengths are planned from word count, so longer lines get longer beats automatically.

Re-rendering needs Manim Community 0.22.0 and these fonts installed: Montserrat, Inter, Liberation Mono, Caveat (all free on Google Fonts / your OS repos). LaTeX is not needed.

```bash
./render.sh s05_leverage:L05Leverage                              # one 16:9 scene -> media/videos/...
manim -r 1080,1920 --fps 30 scenes/s12_shorts.py Shorts           # the Short
```

Then copy the new MP4 into `video/` (named `<SceneClass>.mp4`). The scene writes its new manifest automatically. `sync_voice.py` refuses to run if a video and its manifest come from different renders, so they can't silently fall out of step.

All dollar figures in the film are hypothetical and labelled on screen.
