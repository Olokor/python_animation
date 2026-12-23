# The Careful Bet - MindScope documentary about Anthropic

Long form (about 8-9 min, 16:9) plus a 9:16 short (about 60 s). Original characters
(curve-built figures, robot, props, stages), synthesized royalty-free background beds
and effects, voice ducking. No sponsors, no codes, no subscribe lines, no teasers.
Nothing has been rendered by the author; layouts were checked with stills only.

## Run (on your PC)
    pip install -r requirements.txt
    python narrate.py            # voice-over + timings (needs internet, Edge TTS)
    python sfx.py                # generates beds and effects (numpy, offline)
    python render.py long --draft    # quick low-res check
    python render.py long            # final 1080p
    python render.py short           # 9:16 short with burned-in captions
    python mix.py                    # (render.py already calls sfx + mix; use --no-sound to skip)
    python check_originality.py path/to/videos.json   # overlap with the source transcript

## Originality
The script was rewritten from verified sources, not copied from the transcript.
check_originality.py reports runs of 5+ shared words; the remaining hits are technical
terms only (reinforcement learning from human feedback, supply chain risk).

## Fact-check table
| Claim | Source / status |
|---|---|
| IPO priced Nov 18 2026 at $83, trading on Nasdaq as ANT Nov 19 | news reports, verified |
| About $81B raised; about $1.8T first-day valuation | news reports, verified |
| Confidential filing June 1 2026; $65B raised at $965B | verified (transcript's "$2 trillion" corrected) |
| $580M round led by FTX / Bankman-Fried, spring 2022 | verified (Series B) |
| Boris Cherny built the first Claude Code prototype | verified (transcript said "Chen") |
| Founders left OpenAI at end of 2020; Anthropic founded 2021 as a PBC; $124M | verified |
| Context window 9k to 100k tokens, May 2023 | Anthropic announcement |
| Amazon up to $4B, Sept 2023 | verified |
| Claude 3 (Haiku/Sonnet/Opus), March 2024 | verified |
| Claude Code research preview Feb 2025 | verified |
| Pentagon contracts up to $200M each, July 2025; supply chain risk label Feb 2026 | news reports |
| Run rate $4B (summer 2025) to $50B+ | reported; "twelve times" is derived arithmetic, not spoken as a quote |
| Dario Amodei biography (father, Princeton, Baidu/Google/OpenAI) | his interviews and public bios |

Scenes are dramatized illustrations, not recreations of real events. The subject is
the maker of Claude; the script aims to stay neutral and reports both investor views.
