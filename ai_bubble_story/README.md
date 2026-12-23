# AI bubble, story edition: "Alex and the Oven" (MindScope)

Same verified math as ai_bubble_math, retold as a story: Alex the baker buys a $100,000 oven.
Oven = chip, bank loan = capex, accountant = depreciation, power company = grid queue,
oven maker lending to Alex = circular financing, town market = index concentration.

## Run (on your PC)
    pip install -r requirements.txt
    python narrate.py            # Edge TTS (en-US-GuyNeural), also writes audio/timings_*.json
    python render.py long        # 8 scenes, then joined, then *_WITH_SOUND.mp4
    python render.py short
    python narrate.py --test     # listen to the pronunciation test words first (optional)
Watch the file named *_WITH_SOUND.mp4.

## Dev stills (no video)
    ./check.sh long S02OvenLife l_b l_d      (short: see scenes_short.py, CA_FORMAT=short)

## Scenes
S01Hook, S02OvenLife (Q1), S03Accountant, S04Power (Q2), S05WhoPays (Q3), S06Index (Q4),
S07History (fiber), S08Believe (close, two-option question). Short: SShort.
New code only: story_lib.py (SRS camera scene, Alex, Oven, bakery, bank, factory, pole, coin,
chip) and scenes_*.py + narration.py. Framework files are unchanged from ai_bubble_math.

## Fact check (all dated Dec 2026; see ai_bubble_math/README for the full table)
| claim | status |
| Meta capex $39.2B (2024), $72.2B (2025), up to $145B (2026 guide) | verified |
| Microsoft $37.5B in one quarter (Oct-Dec 2025) | verified |
| Break-even on $100B at 10%: 6 yr $23.0B, 3 yr $40.2B (+75%), 25 yr $11.0B | computed |
| Straight-line: $25.0K vs $16.7K a year (diff $8.3K) | computed |
| Burry $176B | his estimate, labelled as such |
| Alphabet 4 to 6 yr servers, Amazon 6 to 5, Nvidia 4-6 fair | reported, verified |
| Dominion 4 to 7 yr waits; ERCOT 438 GW queue; record about 91 GW | verified |
| 1 in 5 real = grid must double (438 x 0.2 = 88 vs 91) | computed, wording simplified |
| Chip value halves every 2 yr | ILLUSTRATIVE, labelled on screen |
| 35% x 30% = 10.5%; -50% needs +100%; Nasdaq -78%, ~15 yrs back | computed / verified |
| Revenue needed $46K / $80K at 50% margin; x1.75, x1.43, x2.5 | computed, illustrative margin |
Nothing here is investment advice. No promotions anywhere.
