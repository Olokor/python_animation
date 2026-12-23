# The Math Behind the Careful Bet - MindScope (business + math lens)

Long form (about 8-9 min, 16:9, 11 scenes) and a 9:16 short (about 45 s, hook-first).
Pure Manim: charts, equations, diagrams. No characters. Layered background sound.
No sponsors, no subscribe lines, no teasers. Nothing was rendered by the author (stills only).

## Run (on your PC)
    pip install -r requirements.txt
    python narrate.py              # voice-over + timings (needs internet, Edge TTS). RUN THIS FIRST
    python render.py long --draft  # quick 540p check
    python render.py long          # final 1080p
    python render.py short         # 9:16 short with burned-in captions
Sound is generated and mixed automatically. WATCH the file named
out/anthropic_math_long_WITH_SOUND.mp4 (and ..._short_WITH_SOUND.mp4). The plain
out/anthropic_math_long.mp4 is narration only. Tune loudness: python mix.py long --bed -14
Dev: ./check.sh long M02Scaling m2_a m2_b  -> still per line (no video); python sheet.py M02Scaling

## The math in the video (all checkable)
| Claim | Working | Status |
|---|---|---|
| Loss vs model size is a power law, exponent 0.076 | Kaplan et al. 2020 (alpha_N = 0.076) | verified (arXiv 2001.08361) |
| 10x model -> loss x 0.84 (-16%) | 10^-0.076 = 0.839 | derived |
| GPT-3 ~100x GPT-2 | 175B / 1.5B = 117 | derived from public sizes |
| Funding steps x4.7, x6.9, x16; total ~x524 | 580M/124M, 4B/580M, 65B/4B; 65B/124M | derived |
| 12.5x in a year = +23%/month, doubling ~3.3 months | 12.5^(1/12)=1.23; ln2/ln1.23 | derived (assumes 12 months, constant rate) |
| Success of n tries: 1 - 0.6^n; 5 tries = 92% | 1 - 0.6^5 = 0.922 | derived (assumes independent tries, reliable tests) |
| $200M = 0.4% of $50B | 0.2/50 | derived |
| $1.8T / $50B = 36x; 10x multiple needs $180B (3.6x) | arithmetic | derived, "what you must believe" framing, not advice |
| IPO priced Nov 18 2026 at $83, ANT, ~$1.8T day one, ~$81B raised | news reports | verified earlier in this project |
| $65B at $965B (June 2026), $580M FTX-led (2022), $124M (2021), Amazon up to $4B | reports | verified earlier |
| Run rate ~$4B (summer 2025) to $50B+ ; Claude Code ~$2.5B, ~4% of public GitHub commits | reported / analyst estimate | labelled as such on screen |
| Pentagon contracts up to $200M each (July 2025); supply chain risk label (Feb 2026) | news reports | verified earlier |
Sketches marked "illustrative" (capability vs understanding gap, cost curves, price shape, futures)
are NOT data and say so on screen. Re-check live numbers before publishing.
