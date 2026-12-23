# The Math of the AI Bubble (MindScope) - Manim project

Source topic: an uploaded video transcript on the AI spending boom. We reworked it, did not copy it:
0 shared runs of 5+ words with the transcript (check_originality.py). Every number was re-checked.

## Run on your PC
    pip install -r requirements.txt
    python narrate.py            # voice-over (Edge TTS); needs internet
    python render.py long        # 16:9, ~9 min
    python render.py short       # 9:16, ~40 s
Watch out/ai_bubble_math_long_WITH_SOUND.mp4 and out/ai_bubble_math_short_WITH_SOUND.mp4
(the file without WITH_SOUND has narration only). Single scene: python render.py long --scene B04Power
Dev stills (no video): ./check.sh long B04Power b4_a b4_b

## The one tension
"Bubble or build-out?" The video says the answer hangs on four numbers: chip life, power, who pays, the index.
Short: "$100B of chips - 6 years or 3?" ends on a two-option question.

## Fact-check table (checked Dec 2, 2026)
| Claim on screen | Working / source | Status |
|---|---|---|
| Meta capex 2024 $39.2B, 2025 $72.2B, 2026 guide $125-145B | company reports via Fortune, Axios, Nasdaq | verified |
| Microsoft $37.5B capex, quarter to Dec 31 2025; ~2/3 chips | GeekWire, CIO Dive | verified |
| $408M per day | 37.5B / 92 days | computed |
| ~$100B a year on chips | 37.5 x 2/3 x 4 | computed, approximate |
| Break-even per $100B: $23.0B (6y), $31.5B (4y), $40.2B (3y), $11.0B (25y) | C r / (1-(1+r)^-L), r = 10% | computed |
| +75% going 6y to 3y; fiber hurdle 2.9x less than 4y chips | 40.21/22.96; 31.55/11.02 | computed |
| Expense $25.0B vs $16.7B a year; +$8.3B profit | 100/4, 100/6 | computed |
| Burry: $176B understated depreciation 2026-28; Oracle +26.9%, Meta +20.8% | Fortune, Nov 2025 | his claim, shown as contested |
| Alphabet 4y to 6y (2023); Amazon 6y to 5y (2025) | Motley Fool table of filings | verified |
| Nvidia, CoreWeave defend 4-6 year schedules | Yahoo Finance | verified |
| ERCOT record 85.5 GW (Aug 2023), 91.1 GW (Jul 22 2026) | S&P Global, GCN | verified |
| ERCOT queue >438 GW (June 2026) -> 4.8x record | ERCOT Trending Topic, 18 Jun 2026 | verified |
| 19.5% of queue = 85.5 GW | 85.5/438 | computed |
| Dominion: 25 GW with dates to 2031, +45 GW without | Dominion large-load report | verified |
| Dominion waits 4-7 years (2024) | Bloomberg, Axios | verified (2024 report) |
| Chip loses half its value every 2 years | none | ILLUSTRATIVE, labelled on screen |
| 50% margin | none | ILLUSTRATIVE, labelled on screen |
| Supplier-funded share f | none | ILLUSTRATIVE, labelled on screen |
| Top 7 stocks = 35% of S&P 500 (early June 2026) | FinanceBuzz citing index data | verified, one source; re-check |
| 7 stocks -30% -> index -10.5% | 0.35 x 30% | computed |
| Gain needed = 1/(1-loss) - 1; Nasdaq -78% needs +355% | arithmetic | computed |
| Nasdaq -78%, ~15 years to recover | well-known dot-com history | approximate |

## Transcript claims we did NOT use or corrected
- "25 GW ceiling vs 40 GW waiting" -> Dominion's own report: 25 GW dated, 45 GW more undated.
- "474 GW" in Texas -> ERCOT's published figure is 438 GW (June 2026).
- Texas emergency freeze, transformer, electrician, PJM, Hyperion, Oracle, Nvidia-OpenAI guarantee and
  pension claims: not verified here, so left out. Add them only after you check a source.
- "Burry says Big Tech will hide $176B" -> his estimate of understated depreciation, 2026-2028.

## Files
narration.py (all spoken lines), scenes_long.py (B01-B10), scenes_short.py (BShort), bubble_lib.py (bar charts,
break-even formula), plotlib.py, core.py, rscene.py, sfx.py, mix.py, render.py, ANGLE_GUIDE.md.
