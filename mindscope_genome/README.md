# Same Book, Different Readers (MindScope)

Documentary on DeepMind's AlphaGenome 2, plus a 40 second short. No promotions:
no subscribe lines, no sponsors, no next-video teasers. The only branding is a
small wordmark at the end of the long video.

Every figure comes from DeepMind's post of 11 Nov 2026
(deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease).
The transcript's 90% precision, Parkinson's (17% vs 41%) and HK1 claims are NOT
in the script because they are not in that post. Check the bioRxiv preprint
(doi 10.64898/2026.11.11.765857) before adding anything.
Visuals are schematic (dimmer levels, letters); only the quoted results are real.

## Run order (Windows, Python 3.10+, ffmpeg on PATH)

    pip install -r requirements.txt
    python narrate.py                    voice-over + timings
    python render.py long --draft        fast preview
    python render.py short --draft
    python render.py both                final: out/genome_long.mp4, out/genome_short.mp4

One scene only: `python render.py long --scene G05Machine`

## Files

narration.py (all spoken lines) | core.py | parts.py | dna_parts.py + illus.py (drawn cell, neuron, brain, skin, helix; DNA strip,
dimmers, gene rows, bar pairs) | scenes_long.py (8 scenes) | scenes_short.py

The theme defaults to MindScope (CA_CHANNEL=mindscope).

## Publishing ideas

Titles: Same Book, Different Readers | The AI That Reads Your DNA's Dimmer
Switches | One Letter Away: How AI Finds the Mutations That Matter
Thumbnail: open book of glowing letters, one red dimmer jammed at full, text "ONE LETTER".
Say in the description that the animation is illustrative.
