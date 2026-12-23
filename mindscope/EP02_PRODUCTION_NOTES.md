# Episode 2 · Production notes

## Runtime breakdown

### Main documentary (16:9, 1920 × 1080, 30 fps) · 15:45

| Scene class | Part | Start | End | Length | Lines | Words |
|---|---|---|---|---|---|---|
| E2S1_PowerOfANumber | The Power of a Number | 0:00 | 1:21 | 82.0 s | 11 | 187 |
| E2S2_Context | The Percentage Problem | 1:21 | 3:22 | 121.0 s | 16 | 277 |
| E2S3_Charts | When Charts Distort Reality | 3:22 | 5:46 | 143.4 s | 19 | 337 |
| E2S4_Averages | Averages Can Hide the Story | 5:46 | 8:17 | 151.1 s | 19 | 355 |
| E2S5_Denominator | The Missing Denominator | 8:17 | 9:54 | 96.6 s | 11 | 223 |
| E2S6_Correlation | Correlation, Coincidence, Causation | 9:54 | 11:35 | 101.3 s | 12 | 232 |
| E2S7_Selective | Selective Statistics | 11:35 | 13:08 | 93.5 s | 12 | 215 |
| E2S8_BetterReader | Become a Better Reader of Numbers | 13:08 | 14:40 | 91.4 s | 15 | 213 |
| E2S9_Revelation | The Final Revelation | 14:40 | 15:45 | 65.3 s | 10 | 137 |
| **Total** | | | | **945.5 s** | **125** | **2,176** |

### Vertical short (9:16, 1080 × 1920, 30 fps) · 2:42

| Beat | Lines | Content |
|---|---|---|
| Hook | sh_01–sh_03 | 97%, "technically correct / designed to mislead", people choose what to count |
| Trick 1 · The percentage | sh_04–sh_07 | +100% vs 1 → 2; $1,000 −50% +50% = $750 |
| Trick 2 · The chart | sh_08–sh_11 | 35% vs 39.6%, axis 34% → 0% (5.6× → 1.1×) |
| Trick 3 · The average | sh_12–sh_15 | room of nine: mean $33,222 vs median $100,000 |
| Trick 4 · The denominator | sh_16–sh_18 | 992 crash deaths inside the passenger field |
| Trick 5 · Moving together | sh_18b | ice cream, shorts, summer heat |
| Questions | sh_19 | compared with what, out of how many, which average, who was asked |
| Reveal + close | sh_20–sh_24 | 33 of 34 replies out of 2,000; Levitin credit; closing line; follow |

25 lines, 366 words.

## Sourcing: book vs. illustrative

From *Weaponized Lies*, Part One (Evaluating Numbers), credited in the narration and tagged **FROM THE BOOK** on screen:
statistics are interpretations (Plausibility) · 50% cut then 50% raise ($1,000 → $500 → $750) · 3% → 4% = 1 point = 33% · "200% reduction" and "12,000% decrease" claims · mean, median, mode, with the room of nine (−$500K outlier; mean $33,222, median $100,000, mode $101,000) · Town A / Town B and the ecological fallacy · 1850 life expectancy and the woman aged 50 → about 73 · Death Valley 77°F average, 15–134°F range · unlabeled axes ("another great year") · the 2012 TV graphic, 35% vs 39.6% · cumulative sales chart (fictional "frabezoids", Apple keynote) · 2014 plane crashes (22 accidents, 992 deaths, about 1 in 5 million per flight) · Los Angeles recycling street at 2.2× · C-SPAN "available in 100 million homes" · ice cream, shorts and the third factor x · the four interpretations of a correlation · Tyler Vigen's pool drownings and Nicolas Cage films · double y-axis rescaling · controlled experiments and logic · basketball court and unemployment office sampling · 1936 *Literary Digest* poll (Roosevelt backers less likely to participate) · alumni salary survey non-response · four out of five dentists (multiple brands allowed) · telemarketer 1,000 sales (5 + 5 + 10 + 40 s → 480 per day) · 16.39% precision vs accuracy.

My additions, introduced as illustrative in the narration and tagged **ILLUSTRATIVE** on screen:
the 97% hook and its 33-of-34 reveal · complaints 1 → 2 · +1 on baselines of 1, 10 and 1,000 · body-temperature chart (when zooming in is fine) · quarterly sales numbers · Death Valley thermometer drawing · life-expectancy curve shape · street residents and per-resident bars · ice cream and shorts monthly data · Vigen-style series (values are invented and labelled "not the real data") · 26 random series search · the data-field spotlight · crowd heights · alumni salaries · dentist ballots · precision/accuracy targets.

Facts outside the book: Roosevelt won 46 of 48 states in 1936. "Apple keynote, 2013" is the date Levitin's Verge citation gives for the Tim Cook chart.

One correction to the source: the book says a correlation of .91 "explains 91 percent" of the variation, but the variance explained is r², about 83%. The script avoids that claim.

## Verification checklist

### Mathematical accuracy (all checked numerically)
- [x] 33 ÷ 34 = 97.06%, so "97%" holds; 2,000 − 34 = 1,966 never answered
- [x] 1 → 2 = +100%; +1 on 10 = +10%; +1 on 1,000 = +0.1%
- [x] $1,000 × 0.5 = $500; $500 × 1.5 = $750; still $250 short
- [x] 3% → 4%: +1 point; 1 ÷ 3 = 33%
- [x] Tax bars: axis at 34%: (39.6 − 34) ÷ (35 − 34) = 5.6×; axis at 0: 39.6 ÷ 35 = 1.13×; 4.6 ÷ 35 = 13.1%
- [x] Quarterly 200 → 176 = −12%; cumulative totals are running sums of the plotted quarters
- [x] Room of nine: sum $299,000 ÷ 9 = $33,222; sorted middle (5th) value $100,000; mode $101,000
- [x] Town A mean: (99 × 80,000 + 5,000,000) ÷ 100 = $129,200; Town B mean = $120,000
- [x] Recycling per resident: 2.2 ÷ 240 × 100 = 0.92 vs 1.0 ÷ 100 × 100 = 1.0
- [x] Telemarketer: 60 s per sale → 60 per hour × 8 = 480
- [x] Every r shown on screen (ice cream vs shorts 0.99, spotlight 0.98, full field −0.03, best random pair 0.95) is computed from the plotted points at render time
- [x] Chart labels, ticks and plotted values come from the same arrays (LiveBars redraws ticks from the live axis minimum)

### Voice synchronization
- [x] Every narration line starts on a logged frame; offline test: all 150 lines start 30 ms after their timestamp (the intentional lead pad)
- [x] No animation runs past its line: scenes time animations to `tr.duration` / `get_remaining_duration()`
- [x] Statements and chapter titles are shown inside narrated lines
- [x] Estimated gaps with the real voice: main median 0.9 s, short median 0.8 s; short has none over 2 s; main has 7 transitions of 2.3–2.75 s (statement fades out, whoosh, next part starts with music)
- [ ] After running `merge_voiceover.py`, read the gap line it prints and `sync_report.csv` (`tempo` > 1.10 or `silence_after_s` > 2 flags a line to look at)

### Visual layout
- [x] Every frame of both masters reviewed on contact sheets; overlaps and off-frame text fixed and re-rendered
- [x] All text inside the 16:9 safe frame
- [x] Short: content kept inside x −4.0…3.3, y −4.4…6.3 (clear of the Shorts/TikTok top bar, caption and action rail)
- [x] Invented data labelled on screen; book examples tagged
- [x] No captions or subtitles over the content
