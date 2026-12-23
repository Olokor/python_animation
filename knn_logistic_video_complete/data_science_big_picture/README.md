# Data Science: The Big Picture

A cinematic, dark-theme Manim Community Edition animation explaining Data Science, Data Analytics, Machine Learning, Deep Learning, Transformers, and LLMs. Narration is generated during rendering by Microsoft Edge TTS through `manim-voiceover`, using `en-US-GuyNeural`, rate `+5%`, volume `+0%`.

## Project files

- `data_science_big_picture.py` — one continuous `VoiceoverScene` with the seven conceptual chapters.
- `edge_tts_service.py` — custom `SpeechService` for Edge TTS. It deliberately raises an error if synthesis fails; it never switches voices.
- `requirements.txt` — Python dependencies.

## Windows installation

Use Python 3.11 or 3.12 in a fresh virtual environment. Manim also needs FFmpeg and a LaTeX installation for full TeX support; this project mainly uses `Text`, but installing the system dependencies avoids common Manim issues.

1. Install FFmpeg and add its `bin` folder to `PATH`.
2. Install a LaTeX distribution such as MiKTeX (optional for this script's current `Text` usage, but useful for Manim projects using `MathTex`).
3. Open PowerShell in this project directory:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, either use `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` as an informed local policy choice, or invoke the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Test and render

Check Manim:

```powershell
manim --version
ffmpeg -version
```

Render a low-quality preview:

```powershell
manim -pql data_science_big_picture.py DataScienceBigPicture
```

Render final quality at 1080p / 30 FPS (the script sets 1920 × 1080 and 30 FPS):

```powershell
manim -pqh data_science_big_picture.py DataScienceBigPicture
```

Manim's `-qh` is high quality; the configured pixel dimensions set the final 16:9 resolution. The render is expected under `media/videos/data_science_big_picture/1080p30/`.

## Voice generation and cache

- First render requires internet access for uncached speech synthesis.
- `manim-voiceover` caches generated audio. Rerendering unchanged narration should reuse the cache.
- To regenerate a segment, change its narration text or clear only the relevant voiceover cache after backing it up.
- If Edge TTS fails, the custom service raises a `RuntimeError` and rendering stops. Check connectivity, package versions, and whether the Edge TTS endpoint is reachable, then rerender.
- Voice defaults are intentionally fixed to `en-US-GuyNeural`, `+5%`, `+0%`. No silent TTS fallback is included.

## Runtime and synchronization

Each narration block is wrapped in `with self.voiceover(text=...) as tracker:`. Related animations run inside that block and use `tracker.duration` through `safe_time()` for timing. This preserves the VoiceoverScene audio timing mechanism and keeps the visual actions connected to spoken concepts.

The requested nine-minute runtime is a target, not a guarantee: the actual synthesized duration depends on voice delivery and pauses, and this source is a substantial first implementation rather than a verified final edit. Render once, inspect the resulting MP4 duration, then adjust narration/visual-only holds. Do not concatenate the audio a second time; Manim Voiceover already includes the narration in the normal render.

## Troubleshooting

### `ffmpeg` not found
Install FFmpeg, add its `bin` directory to Windows `PATH`, restart the terminal, and verify `ffmpeg -version`.

### LaTeX / `latex` errors
The script currently uses Manim `Text`, not `MathTex`; install MiKTeX if you later add LaTeX-rendered formulas. Restart the terminal after installing.

### Edge TTS connection or synthesis errors
The render intentionally stops with a clear error. Check internet access and rerun. There is no silent fallback.

### `manim_voiceover` import or API errors
Confirm the virtual environment is active and `pip show manim manim-voiceover edge-tts` reports the installed versions. API compatibility can vary; this project has not been rendered in a live Manim environment here, so run the low-quality preview first.

### Layout or timing issues
Manim's geometry and font rendering can vary by installed fonts and versions. Preview at low quality, check that all labels fit, then adjust font sizes/positions. Audio segment durations are produced at render time; inspect the actual final MP4 length after the first render.
