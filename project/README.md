# Why AI Needs GPUs - The Code Airtist (Manim CE documentary)

1920x1080, 30 fps, 16:9, 1080 s (18:00), 10 chapters, about 2,319 words of narration.
The rendered MP4 has NO audio track by design: voiceover is built locally with Edge TTS.

## Layout
- config.py            palette, fonts, chapter table (key, class, file, start, end)
- main.py              orchestrator: check | render | preview | concat | verify | all
- components/          shared helpers (base.py, processor.py, neural_network.py ...)
- scenes/              one file per chapter (introduction.py ... conclusion.py)
- scripts/narration_a.py, narration_b.py   narration source
- scripts/build_timing.py                  writes narration.txt + scene_timing.json
- scripts/sync_voiceover.py                Windows voiceover + mux
- assets/audio/        synthesised sentence clips (created on first run)

## Requirements
Python 3.10+, Manim Community 0.22.x, LaTeX (MiKTeX or TeX Live) with dvisvgm, ffmpeg + ffprobe on PATH,
fonts "Fira Sans" and "DejaVu Sans Mono" installed, and `pip install edge-tts` for the voiceover.

## Build
    python main.py check
    python main.py all            # render 10 chapters, concat, verify
    python scripts/sync_voiceover.py

Re-render one chapter: `python main.py render ch03`, then `python main.py concat`.
After editing narration: `python scripts/build_timing.py` (rewrites scene_timing.json).

## Voiceover
Voice en-US-GuyNeural, rate +5%, volume +0%. Each sentence is synthesised separately and placed at its cue time.
Late sentences push later ones back, never overlap them. Speech must end 0.8 s before each chapter end so it
never overlaps a transition. Failures raise a clear error and exit with code 1. There is no silent fallback.
Cues are estimated at 2.8 words/s; real audio may run slightly different. If a chapter overruns, trim its
narration and rerun build_timing.py.

## Facts used (NVIDIA Q3 FY2027 release, November 17, 2026)
Total revenue $115.8B (+103% year on year, prior $57.0B). Data Center $107.6B (+110%, prior $51.2B).
Revenue is not profit. Educational content only, not investment advice.

## Known limits
- Some visuals run up to about 1.6 s behind their narration cue in ch01, ch04, ch05, ch06, ch10.
- Dark chapter-boundary moments of 2 to 3 s (closing fade plus lead-in).

---
## Suggested YouTube title
Why AI Needs GPUs: How NVIDIA Became the Engine of the AI Revolution

## SEO description
Why does artificial intelligence run on GPUs instead of CPUs? In this animated documentary from The Code Airtist,
we explain CPUs, GPUs and massively parallel computing, prove with a matrix multiplication why AI maths splits
into thousands of small pieces, follow how neural networks train, and trace NVIDIA from 1993 through CUDA (2006)
and AlexNet (2012) to Blackwell and Vera Rubin. We also look at NVIDIA's Q3 FY2027 results (reported November 17,
2026: revenue $115.8B, Data Center $107.6B), plus the real challenges: energy, cooling, cost, competition,
software and supply chains. Educational only, not investment advice.
Chapters: 0:00 The AI revolution | 1:15 The CPU | 3:00 The GPU | 5:00 Matrix multiplication proof |
7:15 Neural networks and training | 9:15 NVIDIA history | 11:00 The business | 13:30 Blackwell and Vera Rubin |
15:30 Challenges and the future | 17:00 The big picture
Tags: AI, GPU, CPU, NVIDIA, CUDA, deep learning, Blackwell, Vera Rubin, Manim, explained

## Thumbnail concept
Dark near-black background. Left: a small blue CPU block with 4 cells. Right: a large NVIDIA-green GPU die
filled with hundreds of tiny glowing cells. Between them a glowing "VS". Big bold text, two lines:
"WHY AI NEEDS" (white) and "GPUs" (green, glow). Small corner tag "THE CODE AIRTIST" with the </> mark.
Keep text to 4 words or fewer, high contrast, readable at phone size.
