# How NVIDIA Built the AI Revolution

A 28-minute silent animated documentary for the MindScope channel, built with Manim Community Edition.
Voiceover is recorded separately and laid over the picture.

## What is here

| Path | Contents |
|---|---|
| `output/video/nvidia_documentary_silent_1080p30.mp4` | Final film: 1920x1080, 30 fps, H.264, no audio |
| `output/clips/` | One clip per narration segment (60 clips), same encoder settings |
| `output/thumbnail/thumbnail_1280x720.png` | YouTube thumbnail |
| `output/validation_report.md` | Automated render checks |
| `output/previews/` | Chapter frames and contact sheets used for visual QA |
| `narration/narration_master.md` | Full script, by chapter |
| `narration/narration_segments.json` | One entry per scene: `scene_id`, `chapter`, `text`, `estimated_seconds` |
| `narration/recording_script.txt` | Plain script for recording or TTS |
| `narration/segment_timings.json` | Actual start and end time of every segment in the final video |
| `SOURCES.md` | Historical sources and what was and was not re-verified |

## Reproduce

```bash
# system packages (Ubuntu): ffmpeg, cairo, pango, Inter font
sudo apt install ffmpeg libcairo2-dev libpango1.0-dev pkg-config fonts-inter
pip install -r requirements.txt

python main.py                                  # narration -> render -> concat -> thumbnail -> validate
python scripts/render_all.py --preview          # fast 854x480 drafts
python scripts/render_all.py CH05_SC03          # re-render one segment (then: --concat-only)
python scripts/render_all.py --concat-only      # rebuild the final file from existing clips
python scripts/contact_sheet.py --final CH05_SC03
python scripts/validate_render.py
```

A full render takes about 50 minutes on two CPU cores (about 1 minute per segment). LaTeX is not needed.

## Adding the voiceover

Each scene class is named after its `scene_id` and lasts exactly `estimated_seconds`. When the line has
been voiced, that is its measured Edge TTS length (en-US-GuyNeural +5%) plus a 0.35 s lead-in and a
1.5 s pause; otherwise it falls back to a 144 wpm estimate plus 2 s. Segments with empty `text` are
silent title cards.

```bash
python scripts/sync_voiceover.py --measure-only   # voice every line, record real durations
python scripts/build_narration.py                 # size scenes to those durations
python scripts/render_all.py --force              # re-render at the new lengths
python scripts/sync_voiceover.py                  # place each line at its scene start, mux
```

The narrated film is `output/video/nvidia_documentary_1080p30.mp4`. Each line is placed at its own
scene's `start` in `narration/segment_timings.json`; never lay the lines back to back, or they drift.

To change the script, edit `scripts/build_narration.py` and rerun it. Durations follow the word count,
and scenes pace themselves by fractions of their duration, so they stretch to fit.

## Architecture

- `config.py`: render settings, palette, fonts, segment timing table.
- `components/base.py`: `DocScene` base class (background, chapter label, ambient dust, camera moves with
  slow drift during holds, wipe transition, exact-duration finish), typography, chapter cards.
- `components/characters.py`: rigged vector characters (walk, talk, point, react) and the recurring cast.
- `components/props.py`: chips, graphics cards, monitors, racks, isometric data centers, offices.
- `components/diagrams.py`: timelines, line and bar charts, neural networks, pixel grids, meshes,
  flat-shaded rotating solids, particle flows, matrices, trees.
- `scenes/`: one file per chapter, one class per narration segment.

## Things to know

- The lead character is a stylized, fictionalized educational depiction of Jensen Huang.
- 3D objects are drawn as shaded projections inside Manim's 2D renderer rather than with `ThreeDScene`.
  It renders about ten times faster and keeps line quality consistent with the diagrams.
- Jensen Huang resigned as NVIDIA's CEO on 12 November 2026, five days before this film was built.
  Chapter 9 states this in one dated line. Review that segment (`CH09_SC04`) against the latest news
  before publishing.
- Four charts are schematic and say so on screen. See `SOURCES.md`.
