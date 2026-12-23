# MindScope — The Psychology of Money (Manim documentary)

A ~40-minute cinematic documentary in Manim Community Edition, 1920×1080 @ 30 fps, built as ten independently renderable chapters.

```
narration.py          full narration script (segment IDs + text + emphasis pauses)  ← edit words here
engine.py             timing engine: DocScene, say()/cue()/play_to(), timeline export, camera + transitions
theme.py              palette, typography (Inter, Inter Display, TeX Gyre Pagella)
components.py         reusable characters, coins, icons, charts, panels, counters, particles
chapters/ch01..ch10   one Scene per chapter
render.sh             render one chapter:   ./render.sh ch04      (h = 1080p30, l = 480p15 preview)
render_all.sh         render all chapters (2 in parallel) and assemble build/mindscope_video_only.mp4
sync_voiceover.py     Edge TTS + sync + music/SFX bed + ducking + mux + captions
tools_check_cues.py   static check that every on-screen cue word exists in its narration line
YOUTUBE_DESCRIPTION.md chapters, disclaimers, full source list
```

## How sync works

Every scene runs inside narration slots:

```python
with self.say("c4_08"):                 # slot = speech + emphasis pause + 0.45 s breath
    self.play_to("hurt", FadeIn(scale))  # animation lands exactly as the narrator says "hurt"
    self.cue("twice")                    # wait until "twice"
```

Each render writes `timeline/chXX.json` with the start time and length of every slot plus SFX hits. `sync_voiceover.py` reads those files, so audio is placed against what was actually rendered rather than guessed.

Slot lengths come from `voice/timings.json` (real Edge TTS durations and word boundaries) when it exists, otherwise from an estimate calibrated for GuyNeural at +5%.

## Setup (Fedora)

```bash
sudo dnf install -y ffmpeg cairo-devel pango-devel texlive-scheme-basic texlive-dvisvgm \
     google-inter-fonts texlive-tex-gyre   # or install Inter + TeX Gyre Pagella any way you like
pip install manim edge-tts numpy
```

## Path A: use the rendered video, add the voice (fast)

```bash
cd mindscope
python sync_voiceover.py all --video C:\Users\Dev_0\Desktop\python_animation\mindscope physchology of money\MindScope_Psychology_of_Money_1080p30_music_preview.mp4MindScope_Psychology_of_Money_1080p30_music_preview.mp4
```

(`--video` takes the delivered MP4 and uses only its picture; the soundtrack is rebuilt from scratch. If you've rendered the chapters yourself, leave `--video` off and it assembles them.)

1. Generates all 144 lines with `en-US-GuyNeural`, rate `+5%`, volume `+0%` (cached in `voice/segments/`). A failed line retries three times, then stops with a clear error. Nothing is ever silently skipped.
2. Places each line at its slot. A line longer than its slot is time-compressed up to 1.15× with pitch preserved; a shorter line gets silence after it. Anything still overflowing is listed in the console and in `build/sync_report.json`.
3. Builds the music bed and SFX, ducks the music about 9 dB under the voice, loudness-normalises to −14 LUFS and muxes onto the video with the video stream copied (no re-encode).
4. Writes `build/captions.srt` for YouTube.

Output: `build/MindScope_Psychology_of_Money_1080p30.mp4`

The `timeline/` folder (per-chapter JSON plus `chapters.json`) describes this exact render. Keep it with the video; if you re-render, it's rewritten automatically.

## Path B: re-time to the real voice (frame-perfect)

```bash
python sync_voiceover.py measure   # real durations + word timings → voice/timings.json
./render_all.sh                    # every slot and every cue now uses the real voice timing
python sync_voiceover.py mix
python sync_voiceover.py srt
```

After this, every line plays at 1.00× and every animation cue lands on the word it points at. Rendering takes about 1–1.5× real time per worker on a modern 8-core machine (`./render_all.sh 4` to use four workers).

## Editing

- Change wording in `narration.py`, then run `python tools_check_cues.py` to make sure every cue word still exists. Then use Path B.
- Preview one chapter fast: `./render.sh ch05 l`.
- Music moods per chapter live in `MOOD` in `sync_voiceover.py`; swap `build_music()` for your own track by dropping a WAV in and mixing it the same way if you prefer licensed music.
