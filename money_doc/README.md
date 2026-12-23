# The Money Illusion · Part 1

A ~19 minute animated documentary on how money works, built with Manim Community Edition,
narrated by Edge TTS (`en-US-GuyNeural`, +5%), with procedurally generated transition sounds.

## Project structure

```
money_doc/
├── chapters/                     one Scene per chapter, each renders on its own
│   ├── ch01_question.py          Chapter01  cold open, particle burst, the big question
│   ├── ch02_yap.py               Chapter02  Yap island, rai stones, the sunken stone
│   ├── ch03_origins.py           Chapter03  barter story vs credit, Mesopotamia, Lydia
│   ├── ch04_measure.py           Chapter04  ruler, clock, nominal vs real
│   ├── ch05_paper.py             Chapter05  Song China, jiaozi, over-issuance
│   ├── ch06_goldsmith.py         Chapter06  London goldsmiths, the 100-coin vault, 1694
│   ├── ch07_gold_1971.py         Chapter07  Bretton Woods, 1971, the move to fiat
│   ├── ch08_bank_money.py        Chapter08  loans create deposits, the balance sheet, limits
│   ├── ch09_interest.py          Chapter09  amortization, where interest comes from
│   ├── ch10_inflation.py         Chapter10  CPI, real income, compounding at 2%
│   ├── ch11_savers_borrowers.py  Chapter11  split screen, it depends, three jars
│   └── ch12_final.py             Chapter12  the journey replayed, lessons, end card
├── common/
│   ├── style.py                  palette, fonts, text helpers
│   ├── voice.py                  EdgeTTSService (+ opt-in silent preview service)
│   ├── sfx.py                    synthesised sound effects (whoosh, snap, chime, ...)
│   ├── base.py                   DocScene: camera, voice, sound, chapter cards, counters
│   ├── characters.py             the recurring cast with moods, walking, nodding
│   └── props.py                  bills, coins, vaults, maps, buildings, charts, icons
├── docs/storyboard.md            the approved storyboard (with the fact-check sheet)
├── assets/sfx/                   generated WAVs (created on first render)
├── render_all.py                 renders every chapter and stitches the final video
└── requirements.txt
```

## Install

Python 3.10+ and FFmpeg are required. Manim also needs Cairo and Pango.

```bash
# Ubuntu / Debian
sudo apt install ffmpeg libcairo2-dev libpango1.0-dev pkg-config
# macOS
brew install ffmpeg cairo pango pkg-config
# Windows: install FFmpeg and add it to PATH; the manim wheels include Cairo/Pango

pip install -r requirements.txt
```

No LaTeX needed: every number, counter and formula is drawn with `Text`.
The font is Inter if installed, then Montserrat, then DejaVu Sans. Install Inter for the intended look.

## Render

```bash
# Whole film at 1080p60 with the real voice, stitched to output/the_money_illusion.mp4
python render_all.py

# Faster draft
python render_all.py -q l

# Offline layout check: silent clips paced like speech, sound effects still play
python render_all.py --preview -q l

# Some chapters only, or several at once
python render_all.py -c 7 8
python render_all.py -j 3
```

One chapter on its own:

```bash
manim -qh chapters/ch08_bank_money.py Chapter08
```

The first real render calls Edge TTS once per narration line (about 140 short clips) and caches them
in `media/voiceovers/<ChapterName>/`. Later renders reuse the cache, so editing an animation does not
re-synthesise the voice. Changing a line of narration re-synthesises only that line.

## Voice behaviour

`EdgeTTSService` follows the required interface. It caches every clip, returns word timings so
`<bookmark mark="..."/>` tags work, retries network hiccups with the same voice, and raises
`EdgeTTSError` if synthesis fails. It never switches to another voice.
`MONEY_TTS=preview` is an explicit opt-in for silent drafts; it is never used as a fallback.

## Sound design

`common/sfx.py` synthesises 19 sounds with numpy the first time they are needed, so there is nothing to
download or license. They are placed by `self.sfx(name)` and `self.play_sfx(name, *animations)`,
timed to start with the motion they accompany: whooshes on camera moves and wipes, reverse whooshes on
collapses, snaps on breaking chains, stamps on seals, ticks on counters, chimes on resolutions, a boom
on the biggest reveals. Default levels sit well under the narration. Tune them in the `GAIN` table.

## Sync approach

Narration is split into short blocks at each visual beat. Inside a block, `Beats(tracker)` turns
fractions of the measured clip length into run times, so animation always fills the line it belongs
to, and `self.drift(tracker)` uses any spare time for a slow camera push instead of a frozen frame.
Deliberate silences (after "Why?", the 1971 "It never came back", the closing question) are explicit waits.

## Before you publish

- Set your handle in `chapters/ch12_final.py` (`CHANNEL = "@YourChannel"`).
- The Part 2 frame on the end card is empty on purpose, ready for YouTube's end-screen element.
- Every factual claim and its basis is listed in `docs/storyboard.md` under "Fact check sheet".
